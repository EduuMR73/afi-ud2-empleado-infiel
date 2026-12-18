"""Relaciona el SecurityId de la $MFT con el SID propietario, leyendo una copia de $Secure:$SDS (v1.0).

Uso:
  python -I -P sds_propietarios.py <copia_de_$SDS> <mft.csv de MFTECmd> <texto_del_SID>

Imprime los SecurityId cuyo propietario contiene <texto_del_SID> y los ficheros de mft.csv que los usan.
Solo lee. Formato de $SDS: entradas alineadas a 16 bytes con cabecera de 20 bytes
(hash, SecurityId, desplazamiento, longitud) y un descriptor de seguridad autorrelativo detrás;
$SDS guarda cada bloque de 256 KiB duplicado, así que los SecurityId repetidos se cuentan una vez.
"""
import csv
import struct
import sys

sds = open(sys.argv[1], 'rb').read()
buscado = sys.argv[3].upper()


def sid(b, off):
    rev, n = b[off], b[off + 1]
    auth = int.from_bytes(b[off + 2:off + 8], 'big')
    subs = struct.unpack_from('<' + 'I' * n, b, off + 8)
    return 'S-%d-%d' % (rev, auth) + ''.join('-%d' % s for s in subs)


propietario = {}
pos = 0
while pos + 20 <= len(sds):
    h, sec_id, off, ln = struct.unpack_from('<IIQI', sds, pos)
    if ln >= 20 + 20 and off == pos and sec_id and sec_id not in propietario:
        d = pos + 20
        try:
            own_off, = struct.unpack_from('<I', sds, d + 4)
            if own_off:
                propietario[sec_id] = sid(sds, d + own_off)
        except (struct.error, IndexError):
            pass
    pos += ((ln + 15) // 16) * 16 if (off == pos and ln >= 20) else 16

ids = sorted(k for k, v in propietario.items() if buscado in v.upper())
print('SecurityId leídos:', len(propietario))
for k in ids:
    print('SecurityId', k, '->', propietario[k])

n = 0
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8-sig')):
    try:
        if int(r['SecurityId'] or 0) in ids:
            n += 1
            print(r['EntryNumber'], r['InUse'], r['ParentPath'] + '\\' + r['FileName'], r['FileSize'], r['Created0x10'], sep='\t')
    except ValueError:
        pass
print('Ficheros con ese propietario:', n)
