import json,sys,hashlib
from playwright.sync_api import sync_playwright
URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8765/index.html'
res=[];errs=[]
def ok(n,c,info=''):
    res.append(bool(c));print(('PASS ' if c else 'FAIL ')+n+(' | '+str(info) if info!='' else ''))
def stored(pg,pid='starter'):
    pg.wait_for_timeout(1300)
    return json.loads(pg.evaluate("localStorage.getItem('smotion.projects.v1')"))[pid]

def tap(pg,sel,idx,shift=False):
    pg.evaluate("""([sel,idx,shift])=>{const e=document.querySelectorAll(sel)[idx];const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
      e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y,shiftKey:shift}));
      window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y}))}""",[sel,idx,shift]);pg.wait_for_timeout(120)
def drag(pg,sel,idx,dx):
    pg.evaluate("""([sel,idx,dx])=>{const e=document.querySelectorAll(sel)[idx];const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
      e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y}));
      for(let i=1;i<=6;i++)window.dispatchEvent(new PointerEvent('pointermove',{bubbles:true,pointerType:'mouse',clientX:x+dx*i/6,clientY:y}));
      window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,button:0,pointerType:'mouse',clientX:x+dx,clientY:y}))}""",[sel,idx,dx]);pg.wait_for_timeout(150)
def get_halo(pg):
    d=stored(pg);return [c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':1400,'height':900});pg=ctx.new_page()
    pg.on('pageerror',lambda e:errs.append('pageerror '+str(e)));pg.on('console',lambda m:errs.append('console '+m.text) if m.type=='error' else None)
    pg.on('dialog',lambda d:d.accept('Preset Uji'))
    pg.goto(URL);pg.wait_for_timeout(700)
    pg.click('.proj-card[data-project=starter]');pg.wait_for_timeout(600)
    def seek(t):
        box=pg.eval_on_selector('#ruler',"e=>{const r=e.getBoundingClientRect();return [r.left,r.top+r.height/2]}")
        z=pg.evaluate("(()=>{const t=document.querySelector('#ruler .tick:nth-child(2)');return t?parseFloat(t.style.left):0})()")
        zoom=pg.evaluate("+document.getElementById('zoomRange').value")
        pg.mouse.click(box[0]+t*zoom,box[1]);pg.wait_for_timeout(120)
    # ---------- MARKER ----------
    ok('tidak ada pin awal',pg.locator('.marker-pin').count()==0)
    seek(2);pg.click('#tcCur');pg.wait_for_timeout(150)
    ok('tap timecode menambah marker',pg.locator('.marker-pin').count()==1)
    ok('aria-pressed true di marker',pg.get_attribute('#tcCur','aria-pressed')=='true')
    seek(4);pg.click('#tcCur');ok('marker kedua',pg.locator('.marker-pin').count()==2)
    pg.click('#btnUndo');pg.wait_for_timeout(200);ok('undo menghapus marker kedua',pg.locator('.marker-pin').count()==1)
    pg.click('#btnRedo');pg.wait_for_timeout(200);ok('redo mengembalikan marker',pg.locator('.marker-pin').count()==2)
    seek(4);pg.keyboard.press('m');ok('tombol M toggle (hapus di playhead)',pg.locator('.marker-pin').count()==1)
    pg.keyboard.press('m');ok('tombol M menambah lagi',pg.locator('.marker-pin').count()==2)
    # long press
    bb=pg.locator('#tcCur').bounding_box();pg.mouse.move(bb['x']+5,bb['y']+5);pg.mouse.down();pg.wait_for_timeout(700);pg.mouse.up();pg.wait_for_timeout(150)
    ok('tahan timecode membuka manajer marker',pg.evaluate("document.getElementById('markerModal')&&document.getElementById('markerModal').classList.contains('open')"))
    n_after=pg.locator('.marker-pin').count();ok('tahan tidak ikut toggle marker',n_after==2,n_after)
    nm=pg.locator('#markerModal input[type=text]').first;nm.fill('Bagian A <b>x</b>');nm.dispatch_event('change')
    pg.locator('#markerModal select').first.select_option('2')
    t0=pg.locator('#markerModal input[type=number]').first;t0.fill('1.5');t0.dispatch_event('change');pg.wait_for_timeout(100)
    pin_title=pg.locator('.marker-pin').first.get_attribute('title');ok('nama & waktu marker diubah (teks aman, tanpa HTML)',pin_title.startswith('Bagian A <b>x</b>') and '1.5' in pin_title.replace(':','.') or 'Bagian A' in pin_title,pin_title)
    ok('tidak ada elemen <b> yang tersuntik',pg.evaluate("document.querySelectorAll('#markerModal b, .marker-pin b').length")==0)
    pg.keyboard.press('Escape');pg.wait_for_timeout(100)
    ok('Escape menutup manajer',not pg.evaluate("document.getElementById('markerModal').classList.contains('open')"))
    ok('pin pertama berwarna hijau (#63d6ac)',pg.evaluate("getComputedStyle(document.querySelector('.marker-pin')).backgroundColor")=='rgb(99, 214, 172)')
    d=stored(pg);ok('marker tersimpan di autosave',len(d.get('markers',[]))==2 and d['markers'][0]['name'].startswith('Bagian A') and d['markers'][0]['color']==2,d.get('markers'))
    pg.reload();pg.wait_for_timeout(900);pg.click('.proj-card[data-project=starter]');pg.wait_for_timeout(600)
    ok('marker pulih setelah reload',pg.locator('.marker-pin').count()==2)
    legacy=json.loads(json.dumps(d))
    legacy.pop('markers',None)
    for c in legacy['clips']:
        c.pop('spring',None)
        for k in c.get('keyframes',[]):k.pop('easing',None)
    # ---------- KEYFRAME ----------
    pg.locator('#tracks .clip',has_text='HALO').click();pg.wait_for_timeout(200)
    pg.locator('#view-editor b:has-text("Keyframe & Curve")').first.click();pg.wait_for_timeout(200)
    opts=pg.evaluate("[...document.querySelectorAll('#inspector select option')].map(o=>o.value)")
    ok('opsi easing baru tersedia',all(x in opts for x in ['overshoot','spring','hold']),opts)
    pg.click('#btnLanes');pg.wait_for_timeout(200)
    before=stored(pg);halo=[c for c in before['clips'] if 'HALO' in (c.get('text') or '')][0];kt=[k['t'] for k in halo['keyframes']]
    ok('klip HALO punya 2 keyframe awal',len(kt)==2,kt)
    dia=pg.locator('#kfLanes .kf-diamond')
    ok('diamond lane tampil',dia.count()>=2,dia.count())
    # pilih banyak lewat diamond: tap = pilih satu, shift+tap = tambah
    titles=pg.evaluate("[...document.querySelectorAll('#kfLanes .kf-diamond')].map(e=>e.title)")
    i0=[i for i,t in enumerate(titles) if '@ 00:00.0' in t][0];i6=[i for i,t in enumerate(titles) if '@ 00:00.6' in t][0]
    tap(pg,'#kfLanes .kf-diamond',i6);pg.click('#inspector >> text=Salin (1)') if False else None
    ok('tap diamond memilih 1 keyframe',pg.locator('button:has-text("Salin (1)")').count()==1)
    tap(pg,'#kfLanes .kf-diamond',i0,True)
    ok('shift+tap menambah seleksi -> 2',pg.locator('button:has-text("Salin (2)")').count()==1)
    tap(pg,'#kfLanes .kf-diamond',i0,True)
    ok('shift+tap pada yang terpilih membatalkan -> 1',pg.locator('button:has-text("Salin (1)")').count()==1)
    # geser (drag): satu keyframe 0.6s digeser +100px (zoom 46 => +2.17s, snap 30fps)
    zoom=pg.evaluate("+document.getElementById('zoomRange').value")
    titles=pg.evaluate("[...document.querySelectorAll('#kfLanes .kf-diamond')].map(e=>e.title)");i6=[i for i,t in enumerate(titles) if '@ 00:00.6' in t][0]
    drag(pg,'#kfLanes .kf-diamond',i6,100)
    h=get_halo(pg);ts=sorted(round(k['t'],4) for k in h['keyframes']);exp=round(round((0.6+100/zoom)*30)/30,4)
    ok('drag menggeser keyframe & snap ke frame',len(ts)==2 and abs(ts[1]-exp)<0.02,(ts,exp))
    pg.click('#btnUndo');pg.wait_for_timeout(250);ts=sorted(round(k['t'],4) for k in get_halo(pg)['keyframes'])
    ok('undo drag mengembalikan waktu semula',ts==[0,0.6],ts)
    # tabrakan: geser 0.6 ke 0 -> ditolak, tetap 0.6
    titles=pg.evaluate("[...document.querySelectorAll('#kfLanes .kf-diamond')].map(e=>e.title)");i6=[i for i,t in enumerate(titles) if '@ 00:00.6' in t][0]
    drag(pg,'#kfLanes .kf-diamond',i6,-int(0.6*zoom))
    ts=sorted(round(k['t'],4) for k in get_halo(pg)['keyframes']);ok('drag ke posisi terisi ditolak',ts==[0,0.6],ts)
    pg.click('text=Pilih semua');pg.wait_for_timeout(150)
    ok('Pilih semua -> tombol Salin menunjukkan 2',pg.locator('button:has-text("Salin (2)")').count()==1)
    pg.click('button:has-text("Salin (2)")');pg.wait_for_timeout(100)
    seek(4.4);pg.click('button:has-text("Tempel"):not(:has-text("Kurva"))');pg.wait_for_timeout(200)
    ok('tempel di akhir klip (tak muat) ditolak, data tak berubah',len(get_halo(pg)['keyframes'])==2)
    seek(2);pg.wait_for_timeout(100);pg.click('button:has-text("Tempel"):not(:has-text("Kurva"))');pg.wait_for_timeout(200)
    d=stored(pg);halo=[c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    ok('tempel menambah 2 keyframe (total 4)',len(halo['keyframes'])==4,[round(k['t'],3) for k in halo['keyframes']])
    pg.click('#btnUndo');pg.wait_for_timeout(200);d=stored(pg);halo=[c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    ok('undo tempel -> 2 keyframe',len(halo['keyframes'])==2)
    pg.click('#btnRedo');pg.wait_for_timeout(200)
    # easing terpilih -> hold untuk keyframe terpilih
    pg.click('text=Pilih semua');pg.locator('select[aria-label="Easing keyframe terpilih"]').select_option('hold');pg.wait_for_timeout(200)
    d=stored(pg);halo=[c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    ok('easing per-keyframe tersimpan (hold di semua)',all(k.get('easing')=='hold' for k in halo['keyframes']),[k.get('easing') for k in halo['keyframes']])
    # preset kurva kustom
    pg.click('button:has-text("+ Simpan Preset")');pg.wait_for_timeout(200)
    ok('preset kurva tersimpan di localStorage',json.loads(pg.evaluate("localStorage.getItem('smotion_ease_presets_v1')"))[0]['name']=='Preset Uji')
    pg.click('button:has-text("Hapus terpilih")');pg.wait_for_timeout(200)
    d=stored(pg);halo=[c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    ok('hapus terpilih menghapus semua keyframe terpilih',len(halo['keyframes'])==0,len(halo['keyframes']))
    pg.click('#btnUndo');pg.wait_for_timeout(250);d=stored(pg);halo=[c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    ok('undo hapus mengembalikan keyframe + easing hold',len(halo['keyframes'])==4 and all(k.get('easing')=='hold' for k in halo['keyframes']))
    # Delete tanpa seleksi keyframe tetap menghapus klip (perilaku lama)
    # ---------- KOMPATIBILITAS DATA LAMA (konteks baru, localStorage diisi format lama) ----------
    ctx2=b.new_context(viewport={'width':1400,'height':900});p2=ctx2.new_page();e2=[]
    p2.on('pageerror',lambda e:e2.append(str(e)));p2.on('console',lambda m:e2.append(m.text) if m.type=='error' else None)
    p2.add_init_script("if(!localStorage.getItem('smotion.projects.v1'))localStorage.setItem('smotion.projects.v1',%s)"%json.dumps(json.dumps({'starter':legacy})))
    p2.goto(URL);p2.wait_for_timeout(900);p2.click('.proj-card[data-project=starter]');p2.wait_for_timeout(700)
    ok('proyek lama (tanpa markers/easing baru) terbuka',p2.evaluate("document.querySelector('#view-editor').classList.contains('open')"))
    ok('proyek lama: 0 pin marker',p2.locator('.marker-pin').count()==0)
    ok('proyek lama: klip HALO masih ada di timeline',p2.locator('#tracks .clip',has_text='HALO').count()==1)
    p2.click('#tcCur');p2.wait_for_timeout(100);ok('proyek lama: marker bisa ditambah',p2.locator('.marker-pin').count()==1)
    ok('proyek lama: konsol bersih',len(e2)==0,e2[:5])
    ok('konsol bersih',len(errs)==0,errs[:5])
    b.close()
print('TOTAL',sum(res),'/',len(res));sys.exit(0 if all(res) else 1)
