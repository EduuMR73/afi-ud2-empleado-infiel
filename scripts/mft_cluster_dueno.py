"""Dice qué fichero ocupa cada clúster, leyendo los data runs ($DATA no residente) de una $MFT exportada.

Uso: python -I -P mft_cluster_dueno.py $MFT clúster [clúster ...]

Recorre los registros de 1024 B (aplica el fixup), busca atributos $DATA (0x80) no
residentes y decodifica sus data runs. Solo biblioteca estándar. No toca la entrada.
"""
import sys, struct

mft_path = sys.argv[1]
objetivos = [int(c) for c in sys.argv[2:]]
REG = 1024


def fixup(r):
    off, n = struct.unpack_from('<HH', r, 4)
    r = bytearray(r)
    for i in range(1, n):
        p = i * 512 - 2
        if p + 2 <= len(r):
            r[p:p + 2] = r[off + 2 * i:off + 2 * i + 2]
    return bytes(r)


def runs(r, off):
    i, lcn, out = off, 0, []
    while r[i] != 0:
        h = r[i]; nl, no = h & 0xF, h >> 4; i += 1
        ln = int.from_bytes(r[i:i + nl], 'little'); i += nl
        if no:
            d = int.from_bytes(r[i:i + no], 'little', signed=True); i += no
            lcn += d
            out.append((lcn, ln))
        else:
            out.append((None, ln))  # disperso
    return out


def nombre(r):
    off = struct.unpack_from('<H', r, 20)[0]
    best = None
    while off + 8 < len(r):
        t, ln = struct.unpack_from('<II', r, off)
        if t == 0xFFFFFFFF or ln == 0:
            break
        if t == 0x30 and r[off + 8] == 0:
            c = off + struct.unpack_from('<H', r, off + 20)[0]
            nlen, ns = r[c + 64], r[c + 65]
            nm = r[c + 66:c + 66 + 2 * nlen].decode('utf-16le', 'replace')
            if best is None or ns != 2:
                best = nm
        off += ln
    return best


with open(mft_path, 'rb') as f:
    n = 0
    while True:
        r = f.read(REG)
        if len(r) < REG:
            break
        if r[:4] == b'FILE':
            r = fixup(r)
            flags = struct.unpack_from('<H', r, 22)[0]
            off = struct.unpack_from('<H', r, 20)[0]
            while off + 16 < REG:
                t, ln = struct.unpack_from('<II', r, off)
                if t == 0xFFFFFFFF or ln == 0 or off + ln > REG:
                    break
                if t == 0x80 and r[off + 8] == 1:
                    vcn0 = struct.unpack_from('<Q', r, off + 16)[0]
                    ro = off + struct.unpack_from('<H', r, off + 32)[0]
                    nlen = r[off + 9]
                    stream = r[off + struct.unpack_from('<H', r, off + 10)[0]:][:2 * nlen].decode('utf-16le') if nlen else ''
                    vcn = vcn0
                    for lcn, l in runs(r, ro):
                        if lcn is not None:
                            for c in objetivos:
                                if lcn <= c < lcn + l:
                                    print(f'clúster {c}: entrada {n}, «{nombre(r)}»{":" + stream if stream else ""}, '
                                          f'en uso={bool(flags & 1)}, VCN {vcn + c - lcn}, tramo {lcn}+{l}')
                        vcn += l
                off += ln
        n += 1
print('fin', n, 'registros')
