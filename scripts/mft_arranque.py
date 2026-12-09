"""Lista ficheros de las carpetas Inicio (Startup) y de las tareas programadas desde el CSV de MFTECmd."""
import csv, sys
B = chr(92)
for x in csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')):
    p = x['ParentPath']
    if ('Start Menu' + B + 'Programs' + B + 'Startup') in p or p.endswith('System32' + B + 'Tasks') or ('System32' + B + 'Tasks' + B) in p:
        if x['IsDirectory'] == 'True': continue
        print(x['InUse'], '|', x['Created0x10'][:19], '|', x['FileSize'], '|', p + B + x['FileName'])
