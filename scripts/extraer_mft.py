"""Calcula MD5 y SHA-256 del contenido de ficheros NTFS de una imagen raw, por número de entrada de la $MFT.

Uso:
  python -I -P extraer_mft.py <imagen.img> <lba_inicio_particion> <entrada> [<entrada> ...] [--volcar dir]

Solo lectura: abre la imagen en modo 'rb' y nunca escribe en ella.
Lee el registro de la $MFT (con la corrección de fixups), toma el atributo $DATA sin nombre
(residente o no residente, siguiendo la lista de runs) y recorta al tamaño real del fichero.
v1.1: lo que queda entre el tamaño inicializado y el real se devuelve como ceros, como hace NTFS.
v1.2: --flujo NOMBRE lee un $DATA con nombre (p. ej. --flujo '$SDS' en la entrada 9, $Secure).
No admite ficheros comprimidos ni cifrados: en ese caso lo dice y no da hash. Desde v1.2 sigue $ATTRIBUTE_LIST.
"""
import hashlib
import struct
import sys
import os

args = [a for a in sys.argv[1:]]
volcar = None
flujo = ''
if '--flujo' in args:
    i = args.index('--flujo')
    flujo = args[i + 1]
    del args[i:i + 2]
if '--volcar' in args:
    i = args.index('--volcar')
    volcar = args[i + 1]
    del args[i:i + 2]
img, lba = args[0], int(args[1])
entradas = [int(x) for x in args[2:]]

f = open(img, 'rb')
base = lba * 512
f.seek(base)
bs = f.read(512)
assert bs[3:11] == b'NTFS    ', 'la partición no es NTFS'
bps = struct.unpack_from('<H', bs, 11)[0]
spc = bs[13]
cluster = bps * spc
mft_lcn = struct.unpack_from('<Q', bs, 48)[0]
c = struct.unpack_from('<b', bs, 64)[0]
rec_size = 2 ** (-c) if c < 0 else c * cluster


def leer(off, n):
    f.seek(off)
    return f.read(n)


def fixup(rec):
    rec = bytearray(rec)
    uo, un = struct.unpack_from('<HH', rec, 4)
    usn = rec[uo:uo + 2]
    for k in range(1, un):
        p = k * bps - 2
        if rec[p:p + 2] != usn:
            raise ValueError('fixup no coincide')
        rec[p:p + 2] = rec[uo + 2 * k:uo + 2 * k + 2]
    return bytes(rec)


def runs(data):
    out, i, lcn = [], 0, 0
    while i < len(data) and data[i] != 0:
        h = data[i]
        nl, no = h & 0xF, h >> 4
        i += 1
        length = int.from_bytes(data[i:i + nl], 'little')
        i += nl
        if no:
            delta = int.from_bytes(data[i:i + no], 'little', signed=True)
            lcn += delta
            out.append((lcn, length))
        else:
            out.append((None, length))  # hueco (sparse)
        i += no
    return out


def atributos(rec):
    off = struct.unpack_from('<H', rec, 20)[0]
    while off + 8 <= len(rec):
        t, ln = struct.unpack_from('<II', rec, off)
        if t == 0xFFFFFFFF or ln == 0:
            break
        yield t, rec[off:off + ln]
        off += ln


def contenido_no_residente(a):
    start_vcn, = struct.unpack_from('<Q', a, 16)
    ro, = struct.unpack_from('<H', a, 32)
    real, init = struct.unpack_from('<QQ', a, 48)
    flags, = struct.unpack_from('<H', a, 12)
    if flags & 0x0001 or flags & 0x4000 or flags & 0x8000:
        raise ValueError('comprimido o cifrado')
    return real, init, runs(a[ro:])


def registro(n, mft_runs=None):
    if mft_runs is None:
        return fixup(leer(base + mft_lcn * cluster + n * rec_size, rec_size))
    off_b = n * rec_size
    vcn_off = 0
    for lcn_, ln in mft_runs:
        tam = ln * cluster
        if off_b < vcn_off + tam:
            return fixup(leer(base + lcn_ * cluster + (off_b - vcn_off), rec_size))
        vcn_off += tam
    raise ValueError('entrada fuera de la $MFT')


# runs de la propia $MFT (entrada 0), por si está fragmentada
r0 = registro(0)
mft_runs = None
for t, a in atributos(r0):
    if t == 0x80 and a[8] == 1 and a[9] == 0:
        _, _, mft_runs = contenido_no_residente(a)

for n in entradas:
    try:
        rec = registro(n, mft_runs)
        if rec[:4] != b'FILE':
            raise ValueError('registro sin firma FILE')
        nombre = '?'
        datos = None
        trozos = []  # (VCN inicial, registro) del atributo pedido, si hay $ATTRIBUTE_LIST
        for t, a in atributos(rec):
            if t == 0x20:  # $ATTRIBUTE_LIST: el atributo pedido puede estar repartido en otros registros
                if a[8] == 0:
                    cl, co = struct.unpack_from('<IH', a, 16)
                    al = a[co:co + cl]
                else:
                    real_al, _, rl_al = contenido_no_residente(a)
                    al = b''.join(leer(base + l * cluster, ln * cluster) for l, ln in rl_al if l is not None)[:real_al]
                p = 0
                while p + 26 <= len(al):
                    at, rl_len, an_len, an_off = struct.unpack_from('<IHBB', al, p)
                    if rl_len == 0:
                        break
                    svcn, ref = struct.unpack_from('<QQ', al, p + 8)
                    an = al[p + an_off:p + an_off + 2 * an_len].decode('utf-16le') if an_len else ''
                    if at == 0x80 and an == flujo:
                        trozos.append((svcn, ref & 0xFFFFFFFFFFFF))
                    p += rl_len
            if t == 0x30:
                co, = struct.unpack_from('<H', a, 20)
                fn = a[co:]
                nl = fn[64]
                if fn[65] != 2 or nombre == '?':
                    nombre = fn[66:66 + 2 * nl].decode('utf-16le')
            if t == 0x80:
                nlen = a[9]
                noff, = struct.unpack_from('<H', a, 10)
                anom = a[noff:noff + 2 * nlen].decode('utf-16le') if nlen else ''
                if anom == flujo:  # '' = $DATA sin nombre; --flujo elige uno con nombre (p. ej. $SDS)
                    datos = a
        combinado = None
        if trozos:
            # Une los trozos del atributo, en orden de VCN; el de VCN 0 da el tamaño real e inicializado.
            rl_tot, real_t, init_t, vcn_esperado = [], None, None, 0
            for svcn, ref in sorted(set(trozos)):
                r2 = rec if ref == n else registro(ref, mft_runs)
                pieza = None
                for t2, a2 in atributos(r2):
                    if t2 == 0x80 and a2[8] == 1:
                        nl2 = a2[9]; no2, = struct.unpack_from('<H', a2, 10)
                        if (a2[no2:no2 + 2 * nl2].decode('utf-16le') if nl2 else '') == flujo \
                                and struct.unpack_from('<Q', a2, 16)[0] == svcn:
                            pieza = a2
                if pieza is None or svcn != vcn_esperado:
                    raise ValueError(f'trozo del atributo no encontrado o fuera de orden (VCN {svcn})')
                r_, i_, rl_ = contenido_no_residente(pieza)
                if svcn == 0:
                    real_t, init_t = r_, i_
                rl_tot += rl_
                vcn_esperado = svcn + sum(ln for _, ln in rl_)
            combinado = (real_t, init_t, rl_tot)
        elif datos is None:
            raise ValueError('sin $DATA')
        md5, sha = hashlib.md5(), hashlib.sha256()
        dump = open(os.path.join(volcar, f'{n}-{nombre}'), 'wb') if volcar else None
        if combinado is None and datos[8] == 0:
            cl, co = struct.unpack_from('<IH', datos, 16)
            trozo = datos[co:co + cl]
            md5.update(trozo); sha.update(trozo)
            if dump: dump.write(trozo)
            real = cl
        else:
            real, init, rl = combinado if combinado else contenido_no_residente(datos)
            quedan = real
            leidos = 0  # bytes ya entregados; desde el tamaño inicializado, NTFS da ceros
            for lcn_, ln in rl:
                tam = ln * cluster
                pos = 0
                while pos < tam and quedan > 0:
                    k = min(8 * 1024 * 1024, tam - pos, quedan)
                    trozo = b'\0' * k if lcn_ is None else leer(base + lcn_ * cluster + pos, k)
                    if leidos + k > init:
                        validos = max(0, init - leidos)
                        trozo = trozo[:validos] + b'\0' * (k - validos)
                    leidos += k
                    md5.update(trozo); sha.update(trozo)
                    if dump: dump.write(trozo)
                    pos += k
                    quedan -= k
        if dump: dump.close()
        print(f'{n}\t{nombre}\t{real}\tMD5 {md5.hexdigest()}\tSHA-256 {sha.hexdigest()}')
    except Exception as e:
        print(f'{n}\tERROR\t{e}')
