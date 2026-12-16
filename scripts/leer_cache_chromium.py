"""Lector de la caché de bloques de Chromium (blockfile: index, data_0..data_3, f_xxxxxx).

Uso (solo lectura; sobre la copia EXPORTADA de Cache_Data, nunca sobre la imagen):
    python -I -P scripts\\leer_cache_chromium.py <dir Cache_Data> --buscar <texto> [--volcar <dir>]

Para cada entrada de data_1 cuya clave (URL) contenga <texto> muestra:
  bloque, clave, hora de creación (UTC), estado, tamaños y direcciones de los streams,
  cabeceras HTTP (stream 0) y cuerpo (stream 1, descomprimido si es gzip).
Con --volcar guarda el cuerpo de cada entrada en <dir>\\entrada-<bloque>-cuerpo.bin.

Formato (Chromium net/disk_cache/blockfile/disk_format.h):
  - Cabecera de fichero de bloques: 8192 bytes; magic 0xC104CAC3.
  - EntryStore (256 bytes por bloque): hash@0, next@4, rankings@8, reuse@12, refetch@16,
    state@20, creation_time@24 (uint64, microsegundos desde 1601-01-01 UTC), key_len@32,
    long_key@36, data_size[4]@40, data_addr[4]@56, flags@72, self_hash@92, key@96.
  - CacheAddr: bit 31 inicializada; bits 28-30 tipo (0 externo f_xxxxxx, 1 rankings 36 B,
    2 bloques de 256 B, 3 de 1 KB, 4 de 4 KB); bits 24-25 nº de bloques - 1;
    bits 16-23 nº de fichero data_N; bits 0-15 primer bloque.
"""

import argparse
import datetime as dt
import gzip
import hashlib
import struct
import sys
from pathlib import Path

VERSION = "1.1"
CABECERA = 8192
MAGIC = 0xC104CAC3
TAM_BLOQUE = {1: 36, 2: 256, 3: 1024, 4: 4096}
ESTADOS = {0: "NORMAL", 1: "EVICTED", 2: "DOOMED"}
EPOCA_1601 = dt.datetime(1601, 1, 1, tzinfo=dt.timezone.utc)


def sha256(ruta: Path) -> str:
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def hora_chromium(us: int) -> str:
    if us <= 0:
        return "(vacía)"
    try:
        return (EPOCA_1601 + dt.timedelta(microseconds=us)).strftime("%Y-%m-%d %H:%M:%S.%f UTC")
    except OverflowError:
        return f"(fuera de rango: {us})"


class Cache:
    def __init__(self, carpeta: Path):
        self.carpeta = carpeta
        self.ficheros: dict[str, bytes] = {}

    def fichero(self, nombre: str) -> bytes:
        if nombre not in self.ficheros:
            self.ficheros[nombre] = (self.carpeta / nombre).read_bytes()
        return self.ficheros[nombre]

    def leer(self, addr: int, tam: int) -> tuple[str, bytes]:
        """Devuelve (descripción de la dirección, datos) de un stream."""
        if not addr & 0x80000000:
            return "(no inicializada)", b""
        tipo = (addr >> 28) & 7
        try:
            if tipo == 0:
                nombre = f"f_{addr & 0x0FFFFFFF:06x}"
                return nombre, self.fichero(nombre)[:tam]
            if tipo not in TAM_BLOQUE:
                return f"(tipo de dirección no válido: {tipo})", b""
            nbloques = ((addr >> 24) & 3) + 1
            num = (addr >> 16) & 0xFF
            bloque = addr & 0xFFFF
            tb = TAM_BLOQUE[tipo]
            nombre = f"data_{num}"
            ini = CABECERA + bloque * tb
            datos = self.fichero(nombre)[ini:ini + nbloques * tb]
            return f"{nombre} bloque {bloque} ({nbloques} x {tb} B)", datos[:tam]
        except FileNotFoundError as e:
            return f"(fichero no encontrado: {Path(e.filename).name})", b""


def cabeceras_http(stream0: bytes) -> list[str]:
    """El stream 0 es un HttpResponseInfo serializado; las cabeceras van separadas por \\0."""
    ini = stream0.find(b"HTTP/")
    if ini < 0:
        return ["(sin cabeceras HTTP reconocibles)"]
    fin = stream0.find(b"\0\0", ini)
    bruto = stream0[ini:fin if fin > 0 else len(stream0)]
    return [c.decode("latin-1") for c in bruto.split(b"\0") if c]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("carpeta", type=Path, help="carpeta Cache_Data exportada")
    ap.add_argument("--buscar", required=True, help="texto que debe contener la clave (URL)")
    ap.add_argument("--volcar", type=Path, help="carpeta donde guardar los cuerpos")
    ap.add_argument("--vista", type=int, default=400, help="caracteres del cuerpo que se muestran")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    cache = Cache(a.carpeta)
    print(f"leer_cache_chromium.py {VERSION} · Python {sys.version.split()[0]}")
    for n in ("index", "data_0", "data_1", "data_2", "data_3"):
        r = a.carpeta / n
        if r.exists():
            print(f"  {n}: {r.stat().st_size} B · SHA-256 {sha256(r)}")

    d1 = cache.fichero("data_1")
    magic, _ver, _this, _next, tam_entrada = struct.unpack_from("<IIhhi", d1, 0)
    if magic != MAGIC or tam_entrada != 256:
        print(f"data_1 no es un fichero de bloques de 256 B (magic {magic:#x}, entrada {tam_entrada})")
        return 1

    aguja = a.buscar.encode("latin-1")
    total = (len(d1) - CABECERA) // 256
    halladas = 0
    for b in range(total):
        off = CABECERA + b * 256
        key_len, long_key = struct.unpack_from("<iI", d1, off + 32)
        if key_len <= 0 or key_len > 8192:
            continue
        if long_key:
            _, clave = cache.leer(long_key, key_len)
        else:
            clave = d1[off + 96:off + 96 + key_len]
        if aguja not in clave:
            continue
        halladas += 1
        state = struct.unpack_from("<i", d1, off + 20)[0]
        creacion = struct.unpack_from("<Q", d1, off + 24)[0]
        tams = struct.unpack_from("<4i", d1, off + 40)
        addrs = struct.unpack_from("<4I", d1, off + 56)

        print(f"\n=== Entrada en data_1, bloque {b} (desplazamiento {off}) ===")
        print(f"Clave: {clave.decode('latin-1')}")
        print(f"Creación: {hora_chromium(creacion)}  (valor bruto {creacion})")
        print(f"Estado: {ESTADOS.get(state, state)}")
        for i in range(4):
            if addrs[i]:
                print(f"Stream {i}: {tams[i]} B en {cache.leer(addrs[i], 0)[0]}  (addr {addrs[i]:#010x})")

        _, s0 = cache.leer(addrs[0], tams[0])
        print("Cabeceras HTTP:")
        for c in cabeceras_http(s0):
            print(f"  {c}")

        _, cuerpo = cache.leer(addrs[1], tams[1])
        nota = "sin comprimir"
        if cuerpo[:2] == b"\x1f\x8b":
            try:
                cuerpo = gzip.decompress(cuerpo)
                nota = "gzip descomprimido"
            except (OSError, EOFError) as e:
                nota = f"gzip que no se pudo descomprimir: {e}"
        print(f"Cuerpo: {len(cuerpo)} B ({nota}) · SHA-256 {hashlib.sha256(cuerpo).hexdigest()}")
        print(f"  {cuerpo[:a.vista].decode('utf-8', 'replace')}")
        if a.volcar:
            a.volcar.mkdir(parents=True, exist_ok=True)
            dest = a.volcar / f"entrada-{b}-cuerpo.bin"
            dest.write_bytes(cuerpo)
            print(f"  -> guardado en {dest}")

    print(f"\nEntradas con «{a.buscar}» en la clave: {halladas}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
