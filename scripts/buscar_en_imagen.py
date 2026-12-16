"""Busca un texto (ASCII y UTF-16LE) en una imagen raw, por bloques, y guarda el contexto.

Uso: python -I -P buscar_en_imagen.py imagen.img texto salida.txt [contexto_bytes]

Abre la imagen en solo lectura. Por cada aparición escribe el desplazamiento en bytes
(y el sector de 512 B) y el contexto alrededor, decodificado en latin-1 o en UTF-16.
"""
import sys

img, texto, salida = sys.argv[1], sys.argv[2], sys.argv[3]
ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 600
pats = [(texto.encode('latin-1'), 'latin-1'), (texto.encode('utf-16le'), 'utf-16le')]
BLOQUE = 64 * 1024 * 1024
solape = max(len(p) for p, _ in pats) + ctx
n = 0
with open(img, 'rb') as f, open(salida, 'w', encoding='utf-8') as out:
    base = 0
    previo = b''
    while True:
        datos = f.read(BLOQUE)
        if not datos:
            break
        buf = previo + datos
        inicio_buf = base - len(previo)
        for p, enc in pats:
            k = buf.find(p)
            while k != -1:
                abs_off = inicio_buf + k
                # evita duplicados: lo que cabe entero en el solape ya se vio en la vuelta anterior
                if k + len(p) > len(previo):
                    a = max(0, k - ctx)
                    trozo = buf[a:k + len(p) + ctx]
                    if enc == 'utf-16le' and (k - a) % 2:
                        trozo = trozo[1:]
                    out.write(f'=== offset {abs_off} (sector {abs_off // 512}) {enc}\n')
                    out.write(trozo.decode(enc, 'replace') + '\n\n')
                    n += 1
                k = buf.find(p, k + 1)
        previo = buf[-solape:]
        base += len(datos)
        if base % (4 * 1024 ** 3) < BLOQUE:
            print(f'{base / 1024 ** 3:.1f} GiB leídos, {n} apariciones', flush=True)
print(f'FIN: {base} bytes, {n} apariciones')
