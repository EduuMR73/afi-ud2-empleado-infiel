"""Lee un mbox de Thunderbird y muestra cabeceras, texto y nombres de adjuntos de los mensajes desde una fecha.
Uso: python -I -X utf8 leer_mbox.py <mbox> [AAAA]   (no extrae ni abre adjuntos)"""
import mailbox, sys, email.utils
from datetime import timezone
from email.header import decode_header, make_header
def h(v):
    try: return str(make_header(decode_header(v or '')))
    except Exception: return v or ''
anio = sys.argv[2] if len(sys.argv) > 2 else '2023'
for m in mailbox.mbox(sys.argv[1]):
    d = email.utils.parsedate_to_datetime(m['Date']) if m['Date'] else None
    if not d or str(d.year) < anio: continue
    frm = h(m['From'])
    if 'google.com' in frm or 'accounts.google' in frm: continue
    print('=' * 90)
    print('Date:', m['Date'], '| UTC:', d.astimezone(timezone.utc) if d.tzinfo else d)
    print('From:', frm, '| To:', h(m['To']), '| Cc:', h(m['Cc']))
    print('Subject:', h(m['Subject']), '| Message-ID:', m['Message-ID'])
    for part in m.walk():
        fn = part.get_filename()
        if fn:
            payload = part.get_payload(decode=True) or b''
            print('  ADJUNTO:', h(fn), '|', part.get_content_type(), '|', len(payload), 'B')
        elif part.get_content_type() == 'text/plain':
            t = part.get_payload(decode=True)
            if t: print(t.decode(part.get_content_charset() or 'utf-8', 'replace').strip())
