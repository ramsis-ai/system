import subprocess,time
from playwright.sync_api import sync_playwright
p=subprocess.Popen(['python3','-m','http.server','8124','-d','/home/claude/w/seite'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
    with sync_playwright() as pw:
        b=pw.chromium.launch();s=b.new_page(viewport=dict(width=390,height=844));F=[];s.on('pageerror',lambda e:F.append(str(e)));s.route('**/fonts.g*',lambda r:r.abort());s.goto('http://localhost:8124/');s.wait_for_selector('figure');s.wait_for_timeout(300)
        z=lambda:s.evaluate("[...document.querySelectorAll('figure')].filter(f=>f.offsetParent).length+' / '+[...document.querySelectorAll('section')].filter(f=>f.offsetParent).map(x=>x.querySelector('h2').textContent).join(', ')+' / '+nn.textContent")
        print(z());s.locator('#nn').click();print(z());s.screenshot(path='/home/claude/w/t_neu.png')
        s.locator('figure:not([hidden]) .gr').first.click();A=[]
        for _ in range(13):A.append(s.evaluate('gb.alt'));s.locator('#nach').click()
        print(A);s.locator('#vor').click();s.locator('#vor').click();print(s.evaluate('gb.alt'));s.locator('#zu').click();s.locator('#nn').click();print(z(),F);b.close()
finally:p.kill()
