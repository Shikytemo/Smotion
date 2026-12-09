import sys,hashlib
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
A,B=sys.argv[1],sys.argv[2]
def shots(url,tag):
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch()
        for vp in [(1400,900),(390,844)]:
            ctx=b.new_context(viewport={'width':vp[0],'height':vp[1]});pg=ctx.new_page()
            pg.goto(url);pg.wait_for_timeout(900);f=f'/tmp/{tag}_home_{vp[0]}.png';pg.screenshot(path=f);out.append(f)
            pg.click('.proj-card[data-project=judul]');pg.wait_for_timeout(900);f=f'/tmp/{tag}_ed_{vp[0]}.png';pg.screenshot(path=f);out.append(f)
            ctx.close()
        b.close()
    return out
a=shots(A,'a');b=shots(B,'b');ok=True
for x,y in zip(a,b):
    d=ImageChops.difference(Image.open(x).convert('RGB'),Image.open(y).convert('RGB')).getbbox()
    print(('IDENTIK ' if d is None else 'BEDA ')+x.split('/')[-1][2:],d or '');ok&=d is None
sys.exit(0 if ok else 1)
