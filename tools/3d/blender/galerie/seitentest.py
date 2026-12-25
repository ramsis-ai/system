import subprocess,time
from playwright.sync_api import sync_playwright
p=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/w/seite'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        for n,(w,h) in dict(handy=(390,844),laptop=(1280,800)).items():
            s=b.new_page(viewport=dict(width=w,height=h));F=[];s.on('pageerror',lambda e:F.append(str(e)));s.route('**/fonts.g*',lambda r:r.abort());s.goto('http://localhost:8123/');s.wait_for_selector('figure');s.wait_for_timeout(500);fi=s.locator('figure').nth(6);fi.locator('button[data-q=neu]').click();fi.locator('input').fill('Augen zu hell');s.locator('figure').nth(0).locator('button[data-q=ja]').click();print(n,s.evaluate('[document.documentElement.scrollWidth,innerWidth,z.textContent]'),F);fi.scroll_into_view_if_needed();s.wait_for_timeout(600);s.screenshot(path=f'/home/claude/w/t_{n}.png');s.locator('.gr').nth(5).click();s.wait_for_timeout(500);s.screenshot(path=f'/home/claude/w/t_{n}_gross.png');s.locator('#nach').click();s.locator('#zu').click();s.reload();s.wait_for_selector('figure');print(s.locator('figure').nth(6).locator('input').input_value(),s.evaluate('z.textContent'));s.close()
        b.close()
finally:p.kill()
