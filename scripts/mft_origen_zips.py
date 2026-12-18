"""Comprobaciones sobre el origen de selenium-master.zip (P4, 07/12).

Uso: python -I -X utf8 mft_origen_selenium.py <mft.csv de MFTECmd>
1. Ficheros de Downloads y Proyectos de Richard: ¿llevan Zone.Identifier?
2. Cuándo se instalaron las Guest Additions de VirtualBox (carpetas compartidas, arrastrar y soltar).
"""
import csv
import sys

DOWNLOADS = r".\Users\Richard\Downloads"
PROYECTOS = r".\Users\Richard\Proyectos"
VBOX = ("virtualbox guest additions", "vboxsf.sys", "vboxtray", "vboxguest", "virtualbox dropped files")

with open(sys.argv[1], encoding="utf-8-sig", newline="") as fh:
    rows = list(csv.DictReader(fh))

print("== 1. Downloads y Proyectos (nivel superior): flujos y Zone.Identifier")
for r in rows:
    if r["ParentPath"] in (DOWNLOADS, PROYECTOS):
        zone = r["ZoneIdContents"].replace("\r", " ").replace("\n", " ")[:90]
        print(f'{r["ParentPath"]:30} | {r["FileName"]:45} | {r["FileSize"]:>10} | Ads={r["HasAds"]:5} IsAds={r["IsAds"]:5} '
              f'| C={r["Created0x10"]} | C30={r["Created0x30"]} | Zone={zone}')

print("\n== 2. Rastros de VirtualBox Guest Additions (creación SI y FN)")
for r in rows:
    full = (r["ParentPath"] + "\\" + r["FileName"]).lower()
    if any(v in full for v in VBOX) and (r["IsDirectory"] == "True" or r["FileName"].lower().endswith((".sys", ".exe", ".pf"))):
        print(f'{r["ParentPath"]}\\{r["FileName"]} | C10={r["Created0x10"]} | C30={r["Created0x30"]} | M10={r["LastModified0x10"]} | RC10={r["LastRecordChange0x10"]}')
