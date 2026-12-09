import sys,hashlib,json
from playwright.sync_api import sync_playwright
URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8765/index.html'
res=[]
def ok(n,c,i=''):
    res.append(bool(c));print(('PASS ' if c else 'FAIL ')+n+(' | '+str(i) if i!='' else ''))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1400,'height':900});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(URL);pg.wait_for_timeout(700);pg.click('.proj-card[data-project=starter]');pg.wait_for_timeout(700)
    names=pg.evaluate("[...document.querySelectorAll('#tracks .clip')].map(e=>e.innerText.split('\\n')[0])")
    for i,n in enumerate(names):
        if 'HALO' in n:continue
        pg.locator('#tracks .clip').nth(i).click();pg.click('#btnHide');pg.wait_for_timeout(80)
    pg.locator('#tracks .clip',has_text='HALO').click();pg.wait_for_timeout(150)
    pg.locator('#view-editor b:has-text("Keyframe & Curve")').first.click();pg.wait_for_timeout(150)
    def seek(t):
        box=pg.eval_on_selector('#ruler',"e=>{const r=e.getBoundingClientRect();return [r.left,r.top+r.height/2]}");zoom=pg.evaluate("+document.getElementById('zoomRange').value")
        pg.mouse.click(box[0]+t*zoom,box[1]);pg.wait_for_timeout(120)
    def hsh():return hashlib.md5(pg.evaluate("(()=>{const c=document.querySelector('canvas');return c.getContext('2d')?c.toDataURL():''})()").encode()).hexdigest()[:10]
    pg.locator('#inspector select').first.select_option('linear');pg.wait_for_timeout(100)
    seek(0);h0=hsh();seek(0.3);hl=hsh();seek(0.7);h7=hsh()
    ok('linear: titik tengah berbeda dari awal (interpolasi tampil)',hl!=h0,(h0,hl))
    pg.click('text=Pilih semua');pg.locator('select[aria-label="Easing keyframe terpilih"]').select_option('hold');pg.wait_for_timeout(150)
    seek(0.3);hh=hsh();seek(0.55);hh2=hsh();seek(0);hh0=hsh();seek(0.7);hh7=hsh()
    ok('hold: t=0.3 identik dengan t=0 (tidak ada interpolasi)',hh==hh0,(hh,hh0))
    ok('hold: t=0.55 masih identik dengan t=0',hh2==hh0)
    ok('hold: setelah keyframe terakhir tampil keadaan akhir (sama dengan linear)',hh7==h7,(hh7,h7))
    ok('hold berbeda dari linear di titik tengah',hh!=hl)
    pg.locator('select[aria-label="Easing keyframe terpilih"]').select_option('overshoot');pg.wait_for_timeout(150)
    seek(0.3);ho=hsh();ok('overshoot per-keyframe: tampilan di t=0.3 berbeda dari linear dan hold',ho!=hl and ho!=hh,(ho,hl,hh))
    pg.locator('select[aria-label="Easing keyframe terpilih"]').select_option('__clip');pg.wait_for_timeout(150)
    seek(0.3);hc=hsh();ok('"Ikuti easing klip" mengembalikan hasil linear semula',hc==hl,(hc,hl))
    # IndexedDB berisi marker (bukan hanya localStorage)
    pg.click('#tcCur');pg.wait_for_timeout(1500)
    row=pg.evaluate("""()=>new Promise(r=>{const q=indexedDB.open('smotion-v2');q.onsuccess=()=>{const db=q.result;const t=db.transaction('projects').objectStore('projects').getAll();t.onsuccess=()=>r(t.result.map(x=>({id:x.id,m:(x.data&&x.data.markers||[]).length})))}})""")
    ok('IndexedDB menyimpan marker proyek',any(x['id']=='starter' and x['m']==1 for x in row),row)
    ok('tanpa pageerror',not errs,errs[:3])
    b.close()
print('TOTAL',sum(res),'/',len(res));sys.exit(0 if all(res) else 1)
