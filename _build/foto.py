import sys
from playwright.sync_api import sync_playwright
url,out,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); ys=[float(a) for a in sys.argv[5:]] or [0]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':w,'height':h})
    err=[]; g.on('pageerror',lambda e:err.append(str(e))); g.on('requestfailed',lambda r:err.append('FAIL '+r.url[:90]))
    g.goto(url,wait_until='load'); g.wait_for_timeout(900)
    H=g.evaluate('document.documentElement.scrollHeight')
    for i,y in enumerate(ys):
        g.evaluate(f"window.scrollTo({{top:{y if y>1 else y*H},behavior:'instant'}})"); g.wait_for_timeout(1500); g.screenshot(path=f'{out}-{i}.jpg',type='jpeg',quality=70)
    print('výška',H,'šířka',g.evaluate('document.documentElement.scrollWidth'),set(err))
    b.close()
