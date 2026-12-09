#!/usr/bin/env python3
"""Hasilkan docs/PORTING-INVENTORY.md dengan menghitung simbol Open Motion lewat skrip.
Pakai: python3 gen_inventory.py <Open-Motion/index.html> <Smotion/index.html> <out.md>"""
import re,sys,json
om_html,sm_html,out=sys.argv[1:4]
h=open(om_html,encoding='utf8').read(); sm=open(sm_html,encoding='utf8').read()
main=max((m.group(2) for m in re.finditer(r'<script([^>]*)>(.*?)</script>',h,re.S)),key=len)
def line(pos): return main.count('\n',0,pos)+1
STAGE={'timeline':2,'text':3,'vector':4,'render':5,'impexp':6,'app':7,'model':2}
def stage(n):
    l=n.lower()
    if re.search(r'timeline|keyframe|group|marker|easing|history|duration|clipboard|shortcut|transform|camera(policy)?|viewport',l): return 2
    if re.search(r'text|expression',l): return 3
    if re.search(r'freehand|morph|repeat|path|parts|geometry|matte|border|shadow|mask|blend',l): return 4
    if re.search(r'render|webgl|gpu|effect|blur|shatter|tiles|bounds|texture|am(legacy|color|time)',l): return 5
    if re.search(r'export|import|xml|scene|link|bundle|session',l): return 6
    return 7
def have(n):
    """Padanan di Smotion: cari kata kunci sederhana pada index.html Smotion."""
    keys={'HistoryManager':'snapshot','OMSPersistentStore':'smStore','OMSAutoSave':'smIdbSave','MediaAssetRegistry':'smAssets',
      'EventBus':None,'ProjectModel':'serializeProject','Exporter':'startExport','AnimationEngine':'animTransform',
      'Renderer':'function draw','omsI18n':None}
    k=keys.get(n,None)
    if k and k in sm: return 'sebagian'
    return 'tidak ada'
import os
STAT=json.load(open(os.path.join(os.path.dirname(os.path.abspath(out)),'inventory-status.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(out)),'inventory-status.json')) else {}
rows=[]
def add(kind,name,loc,typ,eq=None,st=None):
    base=name.split('#')[0]
    rows.append((kind,name,loc,typ,('sebagian' if base in STAT else (eq or have(name))),st or stage(name),STAT.get(base,'belum')))
seen=set()
for m in re.finditer(r'^\s*class\s+(\w+)',main,re.M):
    n=m.group(1); 
    add('class',n+('#%d'%list(1 for x in rows if x[1]==n).__len__() if n in seen else ''),'L%d'%line(m.start()),'kode GPL'); seen.add(n)
mods=sorted(set(re.findall(r'window\.(oms\w+)\s*=',main)))
for n in mods:
    mm=re.search(r'window\.'+n+r'\s*=',main);p=mm.start() if mm else 0
    typ='kode GPL'
    if re.match(r'omsAM(Effect|Native|GPU|Script|WebGL|EffectsGraph)|omsAMEffectXML|omsAMLegacyLuma',n): typ='terkait definisi efek Alight (tulis ulang, jangan salin)'
    add('window.oms*',n,'L%d'%line(p),typ)
ids=sorted(set(re.findall(r'[\'"](am_[a-z0-9_]+)[\'"]',h)))
for n in ids: add('ID efek',n,'-','definisi efek Alight (TULIS ULANG, nama Smotion sendiri)',st=5)
i=main.find('const APP_UI_MESSAGES={'); j=main.find('\n};',i); d=json.loads(main[i+len('const APP_UI_MESSAGES='):j+2])
for lang,v in d.items():
    for k in v: pass
keys=sorted(set(k for v in d.values() for k in v))
sh=main.find('OMS_DEFAULT_SHORTCUTS = {'); shb=main[sh:main.find('\n};',sh)]
shortcuts=re.findall(r'^\s{2}(\w+):\s+\{',shb,re.M)
types=sorted(set(re.findall(r"layer\.type\s*===?\s*'(\w+)'",main)))
fmts=['.omproj','.amproj','AM Link (QR/jsQR)','XML AM','scene native','webm (VP9/MediaRecorder)','mp4','png still','json proyek','zip bundle']
with open(out,'w',encoding='utf8') as f:
    f.write('# PORTING-INVENTORY (dibuat otomatis oleh docs/tools/gen_inventory.py)\n\n')
    f.write('Status per baris: `belum` -> `terdaftar` -> `preview` -> `export` (atau `deviasi` bila perilaku setara dicatat). Tahap target diperkirakan dari nama simbol dan diperiksa saat tahap berjalan.\n\n')
    f.write('## Hitungan (dari skrip)\n\n| Kategori | Jumlah |\n|---|---|\n')
    cnt={'class (deklarasi, termasuk duplikat nama)':len([r for r in rows if r[0]=='class']),'window.oms* modul':len(mods),'ID efek am_* (definisi Alight)':len(ids),
         'kunci i18n unik':len(keys),'bahasa i18n':len(d),'pintasan keyboard bawaan':len(shortcuts),'tipe layer terdeteksi (layer.type===)':len(types),'format import/ekspor didaftar':len(fmts)}
    for k,v in cnt.items(): f.write(f'| {k} | {v} |\n')
    f.write('\nBahasa: '+', '.join(f'{k}({len(v)} kunci)' for k,v in d.items())+'\n')
    f.write('\nTipe layer: '+', '.join(types)+'\n\nPintasan: '+', '.join(shortcuts)+'\n\nFormat: '+'; '.join(fmts)+'\n\n')
    f.write('## Tabel simbol\n\n| Jenis | Nama | Lokasi (baris skrip utama) | Tipe | Padanan Smotion | Tahap | Status |\n|---|---|---|---|---|---|---|\n')
    for r in rows: f.write('| '+' | '.join(str(x) for x in r)+' |\n')
    f.write('\n## Kunci i18n\n\nDiporting dengan mekanisme pesan (omsI18n.addMessages) pada tahap 7: '+str(len(keys))+' kunci; daftar penuh diturunkan ulang oleh skrip.\n')
print(cnt)
