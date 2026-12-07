import csv, sys
B = chr(92)
for x in csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')):
    n = x['FileName'].lower(); p = x['ParentPath']
    if (p.endswith('Prefetch') and (n.startswith(('7z', 'winrar', 'opera', 'robocopy', 'xcopy', 'peazip', 'bandizip', 'explorer.exe')))) or n.endswith('.7z') or n.startswith('7-zip') or n == '7z.exe' or n == '7zfm.exe' or n == '7zg.exe':
        print(x['Created0x10'][:19], '|M', x['LastModified0x10'][:19], '|', x['InUse'], '|', x['FileSize'], '|', p + B + x['FileName'])
