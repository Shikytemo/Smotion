import json, sys, io, hashlib
from playwright.sync_api import sync_playwright
from PIL import Image
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8766/index.html'
res = []; errs = []
def ok(n, c, info=''):
    res.append(bool(c)); print(('PASS ' if c else 'FAIL ') + n + (' | ' + str(info) if info != '' else ''))
def stored(pg, pid='starter'):
    pg.wait_for_timeout(1300)
    return json.loads(pg.evaluate("localStorage.getItem('smotion.projects.v1')"))[pid]
def tap(pg, sel, idx, shift=False):
    pg.evaluate("""([sel,idx,shift])=>{const e=document.querySelectorAll(sel)[idx];const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
      e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y,shiftKey:shift}));
      window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y}))}""", [sel, idx, shift]); pg.wait_for_timeout(150)
def drag(pg, sel, idx, dx, dy=0):
    pg.evaluate("""([sel,idx,dx,dy])=>{const e=document.querySelectorAll(sel)[idx];const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
      e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y}));
      for(let i=1;i<=6;i++)window.dispatchEvent(new PointerEvent('pointermove',{bubbles:true,pointerType:'mouse',clientX:x+dx*i/6,clientY:y+dy*i/6}));
      window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,button:0,pointerType:'mouse',clientX:x+dx,clientY:y+dy}))}""", [sel, idx, dx, dy]); pg.wait_for_timeout(150)
def shot_hash(pg):
    b = pg.locator('#stage').screenshot()
    return hashlib.sha256(b).hexdigest(), b
def px(pg, shot, fx, fy):
    im = Image.open(io.BytesIO(shot)).convert('RGB')
    w, h = im.size
    cw, ch = pg.evaluate("[document.getElementById('stage').width, document.getElementById('stage').height]")
    x = int((fx + cw / 2) / cw * w); y = int((fy + ch / 2) / ch * h)
    return im.getpixel((max(0, min(w - 1, x)), max(0, min(h - 1, y))))
def seek(pg, t):
    box = pg.eval_on_selector('#ruler', "e=>{const r=e.getBoundingClientRect();return [r.left,r.top+r.height/2]}")
    zoom = pg.evaluate("+document.getElementById('zoomRange').value")
    pg.mouse.click(box[0] + t * zoom, box[1]); pg.wait_for_timeout(150)

with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 1400, 'height': 900}); pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)))
    pg.on('console', lambda m: errs.append('console ' + m.text) if m.type == 'error' else None)
    pg.goto(URL); pg.wait_for_timeout(700)
    pg.click('.proj-card[data-project=starter]'); pg.wait_for_timeout(600)
    ok('tombol Grup ada di tl-tools', pg.locator('#btnGroup').count() == 1)
    ok('tombol Pintasan ada', pg.locator('#btnShortcuts').count() == 1)
    # ---------- GRUP: buat grup netral, piksel identik ----------
    pg.click('#fabBtn'); pg.wait_for_timeout(150); pg.click('#fabMenu [data-add=rect]'); pg.wait_for_timeout(250)
    pg.click('#fabBtn'); pg.wait_for_timeout(150); pg.click('#fabMenu [data-add=rect]'); pg.wait_for_timeout(250)
    d0 = stored(pg); ok('2 rect ditambah', len(d0['clips']) == 8, len(d0['clips']))
    pg.locator('#tracks .clip').first.click(); pg.wait_for_timeout(200)
    h_before, _ = shot_hash(pg)
    tap(pg, '#tracks .clip', 0, True); tap(pg, '#tracks .clip', 1, True)
    ok('multi-seleksi 2 klip', pg.locator('#btnGroup').inner_text().strip() == '▣ Grup (2)')
    pg.click('#btnGroup'); pg.wait_for_timeout(200)
    ok('dialog Buat Grup terbuka', pg.evaluate("document.getElementById('groupModal')&&document.getElementById('groupModal').classList.contains('open')"))
    pg.click('#groupModal .dialog-foot .btn-mint'); pg.wait_for_timeout(300)
    d = stored(pg)
    g = [c for c in d['clips'] if c.get('type') == 'group']
    ok('1 klip grup dibuat', len(g) == 1, len(g))
    gid = g[0]['id'] if g else None
    members = [c for c in d['clips'] if c.get('groupId') == gid]
    ok('2 anggota punya groupId', len(members) == 2, len(members))
    ok('grup mode group', g[0].get('groupMode') == 'group')
    ok('durasi tetap 10 (grup kontrol tidak memperpanjang)', d['duration'] == 10, d['duration'])
    pg.locator('#tracks .clip').first.click(); pg.wait_for_timeout(200)
    h_after, _ = shot_hash(pg)
    ok('grup netral: piksel canvas identik', h_before == h_after)
    # ---------- WORKSPACE GRUP + MARKER PER-GRUP ----------
    pg.locator('#tracks .clip', has_text='Grup 1').click(); pg.wait_for_timeout(200)
    pg.click('#btnEnterGroup'); pg.wait_for_timeout(250)
    ok('breadcrumb workspace grup tampil', pg.locator('#groupCrumb').count() == 1)
    ok('workspace hanya menampilkan isi grup', pg.locator('#tracks .clip').count() == 3, pg.locator('#tracks .clip').count())
    seek(pg, 1); pg.click('#tcCur'); pg.wait_for_timeout(200)
    ok('marker di dalam grup dibuat', pg.locator('.marker-pin').count() == 1)
    d = stored(pg); mk = d.get('markers', [])
    ok('marker tersimpan dengan groupId grup', len(mk) == 1 and mk[0].get('groupId') == gid, mk)
    pg.click('#groupCrumb button:has-text("Semua Layer")'); pg.wait_for_timeout(250)
    ok('keluar grup: breadcrumb hilang', pg.locator('#groupCrumb').count() == 0)
    ok('di root: pin marker grup tidak tampil', pg.locator('.marker-pin').count() == 0)
    # masuk lagi lewat dblclick (dispatch langsung: dblclick asli kalah oleh rebuild DOM di antara 2 klik)
    pg.evaluate("""()=>{const el=[...document.querySelectorAll('#tracks .clip')].find(e=>e.textContent.includes('Grup 1'));el.dispatchEvent(new MouseEvent('dblclick',{bubbles:true}))}""")
    pg.wait_for_timeout(250)
    ok('dblclick baris grup masuk workspace', pg.locator('#groupCrumb').count() == 1)
    pg.click('#groupCrumb button:has-text("Semua Layer")'); pg.wait_for_timeout(250)
    # ---------- UNDO / REDO GRUP (undo 1 = marker, undo 2 = grup) ----------
    pg.click('#btnUndo'); pg.wait_for_timeout(250)
    d = stored(pg); ok('undo 1: marker grup hilang, grup masih ada', len(d.get('markers', [])) == 0 and any(c.get('type') == 'group' for c in d['clips']))
    pg.click('#btnUndo'); pg.wait_for_timeout(250)
    d = stored(pg)
    ok('undo 2: klip grup hilang', not any(c.get('type') == 'group' for c in d['clips']))
    pg.click('#btnRedo'); pg.wait_for_timeout(250)
    d = stored(pg); ok('redo 1: grup kembali', any(c.get('type') == 'group' for c in d['clips']))
    pg.click('#btnRedo'); pg.wait_for_timeout(250)
    d = stored(pg)
    ok('redo 2: marker grup kembali', len(d.get('markers', [])) == 1)
    # ---------- UNGROUP (bake) ----------
    pg.locator('#tracks .clip', has_text='Grup').click(); pg.wait_for_timeout(200)
    pg.click('#btnUngroup'); pg.wait_for_timeout(300)
    d = stored(pg)
    ok('ungroup: klip grup hilang', not any(c.get('type') == 'group' for c in d['clips']))
    ok('ungroup: anggota groupId null', all(c.get('groupId') in (None, 0) for c in d['clips'] if c.get('type') == 'shape' and 'rect' in (c.get('name') or '')), [c.get('groupId') for c in d['clips']])
    ok('ungroup: marker grup tetap tersimpan (groupId yatim)', len(d.get('markers', [])) == 1, d.get('markers'))
    # ---------- CLIPBOARD LAYER ----------
    pg.locator('#tracks .clip', has_text='HALO').click(); pg.wait_for_timeout(200)
    pg.keyboard.press('Control+c'); pg.wait_for_timeout(150)
    seek(pg, 5); pg.keyboard.press('Control+v'); pg.wait_for_timeout(300)
    d = stored(pg)
    pasted = [c for c in d['clips'] if (c.get('name') or '').endswith('salinan') and 'HALO' in (c.get('text') or '')]
    ok('tempel layer di playhead', len(pasted) == 1 and abs(pasted[0]['start'] - 5) < 0.05, pasted[0]['start'] if pasted else None)
    ok('tempel layer membawa keyframe', len(pasted[0].get('keyframes', [])) == 2 if pasted else False)
    pg.click('#btnUndo'); pg.wait_for_timeout(250)
    ok('undo tempel layer', not any((c.get('name') or '').endswith('salinan') for c in stored(pg)['clips']))
    # clipboard lintas proyek: reload, tempel lagi tanpa salin ulang
    pg.reload(); pg.wait_for_timeout(900); pg.click('.proj-card[data-project=starter]'); pg.wait_for_timeout(600)
    seek(pg, 6); pg.keyboard.press('Control+v'); pg.wait_for_timeout(300)
    d = stored(pg)
    pasted = [c for c in d['clips'] if (c.get('name') or '').endswith('salinan')]
    ok('clipboard layer bertahan setelah reload (localStorage)', len(pasted) == 1 and abs(pasted[0]['start'] - 6) < 0.05, pasted[0]['start'] if pasted else None)
    pg.click('#btnUndo'); pg.wait_for_timeout(250)
    # ---------- PINTASAN: modal, remap, reset, Home/End, Shift+panah ----------
    pg.keyboard.press('F1'); pg.wait_for_timeout(250)
    ok('F1 membuka modal pintasan', pg.evaluate("document.getElementById('shortcutModal')&&document.getElementById('shortcutModal').classList.contains('open')"))
    rows = pg.locator('#shortcutBody .mini-btn')
    ok('20 aksi pintasan terdaftar (13 OM + 7 Smotion)', rows.count() == 20, rows.count())
    # remap Mundur 10 Frame -> J
    idx = pg.evaluate("""()=>{const bs=[...document.querySelectorAll('#shortcutBody .mini-btn')];return bs.findIndex(b=>b.previousElementSibling&&b.previousElementSibling.textContent==='Mundur 10 Frame')}""")
    pg.locator('#shortcutBody .mini-btn').nth(idx).click(); pg.wait_for_timeout(150)
    pg.keyboard.press('j'); pg.wait_for_timeout(200)
    sc = json.loads(pg.evaluate("localStorage.getItem('smotion_shortcuts_v1')"))
    ok('remap tersimpan', sc['stepBack10']['code'] == 'KeyJ', sc['stepBack10'])
    pg.click('#shortcutModal .dialog-foot .btn-white'); pg.wait_for_timeout(200)
    sc = json.loads(pg.evaluate("localStorage.getItem('smotion_shortcuts_v1')"))
    ok('reset ke bawaan', sc['stepBack10']['code'] == 'ArrowLeft' and sc['stepBack10']['shift'] is True, sc['stepBack10'])
    pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
    ok('Escape menutup modal pintasan', not pg.evaluate("document.getElementById('shortcutModal').classList.contains('open')"))
    pg.keyboard.press('End'); pg.wait_for_timeout(150)
    ok('End -> akhir proyek', pg.inner_text('#tcCur').startswith('00:10'))
    pg.keyboard.press('Home'); pg.wait_for_timeout(150)
    ok('Home -> awal proyek', pg.inner_text('#tcCur').startswith('00:00'))
    pg.keyboard.press('Shift+ArrowRight'); pg.wait_for_timeout(150)
    ok('Shift+Panah = 10 frame', pg.inner_text('#tcCur').startswith('00:00.3'), pg.inner_text('#tcCur'))
    # ---------- RULER: snap ke frame & wheel zoom ----------
    box = pg.eval_on_selector('#ruler', "e=>{const r=e.getBoundingClientRect();return [r.left,r.top+r.height/2]}")
    zoom = pg.evaluate("+document.getElementById('zoomRange').value")
    pg.mouse.click(box[0] + 2.17 * zoom, box[1]); pg.wait_for_timeout(150)
    tval = pg.evaluate("(()=>{const ph=document.getElementById('playhead');const z=+document.getElementById('zoomRange').value;return parseFloat(ph.style.left)/z})()")
    ok('seek ruler snap ke frame (2.17 -> 2.1667)', abs(tval - 2.1667) < 0.006, tval)
    z0 = pg.evaluate("+document.getElementById('zoomRange').value")
    pg.evaluate("""()=>{document.getElementById('ruler').dispatchEvent(new WheelEvent('wheel',{bubbles:true,cancelable:true,deltaY:-120}))}""")
    pg.wait_for_timeout(150)
    z1 = pg.evaluate("+document.getElementById('zoomRange').value")
    ok('wheel di ruler mengubah zoom', z1 > z0, (z0, z1))
    # ---------- DIAMOND: warna per properti ----------
    pg.locator('#tracks .clip', has_text='HALO').click(); pg.wait_for_timeout(200)
    pg.click('#btnLanes'); pg.wait_for_timeout(200)
    colx = pg.evaluate("""(()=>{const ds=[...document.querySelectorAll('#kfLanes .kf-track[data-prop=scaleX] .kf-diamond')];return ds.length?getComputedStyle(ds[0]).backgroundColor:''})()""")
    ok('diamond X SCALE berwarna #ff7aa8', colx == 'rgb(255, 122, 168)', colx)
    # ---------- BEZIER PER-KEYFRAME ----------
    pg.locator('#view-editor b:has-text("Keyframe & Curve")').first.click(); pg.wait_for_timeout(200)
    titles = pg.evaluate("[...document.querySelectorAll('#kfLanes .kf-diamond')].map(e=>e.title)")
    i6 = [i for i, t in enumerate(titles) if '@ 00:00.6' in t][0]
    tap(pg, '#kfLanes .kf-diamond', i6)
    cap = pg.evaluate("""(()=>{const c=document.querySelector('#inspector .curve-box div');return c?c.textContent:''})()""")
    ok('kurva menarget keyframe terpilih', 'Keyframe @ 00:00.6' in cap, cap)
    sel = pg.locator('#inspector .field select').first
    sel.select_option('bezier'); pg.wait_for_timeout(250)
    d = stored(pg); halo = [c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    ok('easing bezier tersimpan di keyframe', halo['keyframes'][1].get('easing') == 'bezier', halo['keyframes'][1])
    # seret handle bezier pertama +30px
    pg.evaluate("""()=>{const h=document.querySelector('svg circle[data-handle="1"]');const r=h.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
      h.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y}));
      window.dispatchEvent(new PointerEvent('pointermove',{bubbles:true,pointerType:'mouse',clientX:x+30,clientY:y}));
      window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,button:0,pointerType:'mouse',clientX:x+30,clientY:y}))}""")
    pg.wait_for_timeout(250)
    d = stored(pg); halo = [c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    bz = halo['keyframes'][1].get('bezier')
    ok('seret handle mengubah bezier keyframe', bz is not None and abs(bz[0] - 0.42) > 0.02, bz)
    pg.click('#btnUndo'); pg.wait_for_timeout(250)
    d = stored(pg); halo = [c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    ok('undo bezier keyframe', halo['keyframes'][1].get('bezier') is None or halo['keyframes'][1].get('bezier') == [0.42, 0, 0.58, 1], halo['keyframes'][1])
    # koreksi riset Task C: handle y boleh overshoot [-1.5, 2.5] gaya OM (easeBezierRange), grafik diskala ulang
    # (undo di atas melepas seleksi keyframe, jadi pilih lagi baris keyframe 00:00.6 agar kurva menarget keyframe)
    pg.locator('#inspector span:has-text("◆ 00:00.6")').first.click(); pg.wait_for_timeout(250)
    cap = pg.evaluate("""(()=>{const c=document.querySelector('#inspector .curve-box div');return c?c.textContent:''})()""")
    ok('kurva menarget keyframe lagi setelah undo', 'Keyframe @ 00:00.6' in cap, cap)
    sel.select_option('bezier'); pg.wait_for_timeout(250)
    pg.evaluate("""()=>{const h=document.querySelector('svg circle[data-handle="2"]');const r=h.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
      h.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y}));
      window.dispatchEvent(new PointerEvent('pointermove',{bubbles:true,pointerType:'mouse',clientX:x,clientY:y-50}));
      window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,button:0,pointerType:'mouse',clientX:x,clientY:y-50}))}""")
    pg.wait_for_timeout(250)
    d = stored(pg); halo = [c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    bz = halo['keyframes'][1].get('bezier')
    ok('handle bezier y boleh overshoot >1.3', bz is not None and bz[3] is not None and bz[3] > 1.3, bz)
    ys = pg.evaluate("""()=>{const d=document.querySelector('#view-editor #curvePath').getAttribute('d');const n=d.match(/-?\\d+\\.\\d+/g).map(Number);const yy=[];for(let i=1;i<n.length;i+=2)yy.push(n[i]);return {min:Math.min(...yy),max:Math.max(...yy)}}""")
    ok('kurva overshoot tetap di dalam viewBox (rescale)', ys['min'] >= 9 and ys['max'] <= 91, ys)
    # ---------- EFX KEYFRAME: easing per-keyframe (hold) ----------
    seek(pg, 1)
    pg.locator('#tracks .clip', has_text='HALO').click(); pg.wait_for_timeout(200)
    pg.locator('#view-editor b:has-text("Efek")').first.click(); pg.wait_for_timeout(200)
    pg.locator('#inspector button:has-text("Gaussian Blur")').click(); pg.wait_for_timeout(250)
    pg.locator('#inspector button:has-text("◆ KF (0)")').click(); pg.wait_for_timeout(250)
    ok('select easing keyframe efek muncul', pg.locator('select[aria-label="Easing keyframe efek"]').count() == 1)
    pg.locator('select[aria-label="Easing keyframe efek"]').select_option('hold'); pg.wait_for_timeout(250)
    d = stored(pg); halo = [c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    efx = halo['effects'][0] if halo.get('effects') else None
    ok('easing hold tersimpan di keyframe efek', efx is not None and len(efx.get('keyframes', [])) == 1 and efx['keyframes'][0].get('easing') == 'hold', efx)
    pg.click('#btnUndo'); pg.wait_for_timeout(250)
    d = stored(pg); halo = [c for c in d['clips'] if 'HALO' in (c.get('text') or '')][0]
    efx = halo['effects'][0] if halo.get('effects') else None
    ok('undo easing keyframe efek', efx is not None and efx['keyframes'][0].get('easing') is None, efx)
    # ---------- MASK GROUP: piksel ----------
    # bersihkan rect lama dari tes grup pertama agar tidak mengotori sampel piksel
    for _ in range(4):
        if pg.locator('#tracks .clip', has_text='Shape — rect').count() == 0:
            break
        pg.locator('#tracks .clip', has_text='Shape — rect').first.click(); pg.wait_for_timeout(150)
        pg.click('#btnDelete'); pg.wait_for_timeout(250)
    pg.keyboard.press('Home'); pg.wait_for_timeout(150)
    pg.click('#fabBtn'); pg.wait_for_timeout(150); pg.click('#fabMenu [data-add=rect]'); pg.wait_for_timeout(250)
    pg.click('#fabBtn'); pg.wait_for_timeout(150); pg.click('#fabMenu [data-add=rect]'); pg.wait_for_timeout(250)
    # rect teratas (clip pertama) digeser +150px X lewat slider Posisi X
    pg.locator('#tracks .clip').first.click(); pg.wait_for_timeout(200)
    pg.locator('#view-editor b:has-text("Move & Transform")').first.click(); pg.wait_for_timeout(200)
    pg.evaluate("""()=>{const f=[...document.querySelectorAll('#inspector .field')].find(e=>e.textContent.includes('Posisi X'));const inp=f&&f.querySelector('input[type=range]');if(inp){inp.value='150';inp.dispatchEvent(new Event('input',{bubbles:true}));inp.dispatchEvent(new Event('change',{bubbles:true}))}}""")
    pg.wait_for_timeout(250)
    tap(pg, '#tracks .clip', 0, True); tap(pg, '#tracks .clip', 1, True)
    pg.click('#btnGroup'); pg.wait_for_timeout(200)
    pg.click('#groupModal button:has-text("Grup dan Mask")'); pg.wait_for_timeout(150)
    pg.click('#groupModal .dialog-foot .btn-mint'); pg.wait_for_timeout(300)
    d = stored(pg); g = [c for c in d['clips'] if c.get('type') == 'group']
    ok('grup mask dibuat', len(g) == 1 and g[0].get('groupMode') == 'mask', g[0].get('groupMode') if g else None)
    _, shot = shot_hash(pg)
    p1 = px(pg, shot, -100, -80); p2 = px(pg, shot, 50, -80)
    ok('mask: di luar matte = latar', p1[0] < 60 and p1[1] < 60 and p1[2] < 80, p1)
    ok('mask: di dalam matte = rect bawah', abs(p2[0] - 124) < 25 and abs(p2[1] - 92) < 25 and abs(p2[2] - 255) < 25, p2)
    # ---------- DURASI OTOMATIS ----------
    pg.locator('#tracks .clip', has_text='Latar').click(); pg.wait_for_timeout(200)
    pg.click('#btnDelete'); pg.wait_for_timeout(300)
    ok('hapus klip latar -> durasi 9.3 (kamera diabaikan)', pg.inner_text('#durLabel').startswith('9.3'), pg.inner_text('#durLabel'))
    pg.click('#btnUndo'); pg.wait_for_timeout(250)
    ok('undo hapus -> durasi 10 lagi', pg.inner_text('#durLabel').startswith('10'), pg.inner_text('#durLabel'))
    # ---------- EKSPOR STILL PNG (grup aktif) ----------
    pg.click('#btnExportOpen'); pg.wait_for_timeout(200)
    pg.click('#expFormat [data-v=png]'); pg.wait_for_timeout(150)
    pg.click('#btnDoExport'); pg.wait_for_timeout(1500)
    ok('ekspor PNG selesai', pg.evaluate("document.getElementById('expDone').style.display") != 'none')
    png = pg.evaluate("""async()=>{const a=document.getElementById('expDownload');const b=await (await fetch(a.href)).blob();const ab=await b.arrayBuffer();const u=new Uint8Array(ab);return {size:b.size,sig:[...u.slice(0,8)]}}""")
    ok('PNG valid (signature + ukuran)', png['sig'] == [137, 80, 78, 71, 13, 10, 26, 10] and png['size'] > 5000, png)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
    # ---------- KOMPATIBILITAS DATA LAMA ----------
    ctx2 = b.new_context(viewport={'width': 1400, 'height': 900}); p2 = ctx2.new_page(); e2 = []
    p2.on('pageerror', lambda e: e2.append(str(e))); p2.on('console', lambda m: e2.append(m.text) if m.type == 'error' else None)
    legacy = stored(pg)
    for c in legacy['clips']:
        c.pop('groupId', None); c.pop('groupMode', None)
        for ef in c.get('effects', []):
            for k in ef.get('keyframes', []): k.pop('easing', None); k.pop('bezier', None); k.pop('spring', None)
    legacy.pop('markers', None)
    p2.add_init_script("localStorage.setItem('smotion.projects.v1', JSON.stringify({starter: " + json.dumps(legacy) + "}))")
    p2.goto(URL); p2.wait_for_timeout(700)
    p2.click('.proj-card[data-project=starter]'); p2.wait_for_timeout(600)
    ok('proyek lama (tanpa grup/efx-easing) terbuka', p2.locator('#tracks .clip').count() >= 6, p2.locator('#tracks .clip').count())
    ok('proyek lama: tanpa error konsol', len(e2) == 0, e2[:3])
    ok('konsol bersih (konteks utama)', len(errs) == 0, errs[:5])
    print('TOTAL %d / %d' % (sum(res), len(res)))
    sys.exit(0 if all(res) and not errs else 1)
