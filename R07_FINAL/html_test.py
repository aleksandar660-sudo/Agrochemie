"""Offline provera lokalnog HTML. Playwright + Edge."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile,shutil,os,json
os.chdir(Path(__file__).parent)
dest=Path('Slike');dest.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp,sync_playwright() as pw:
 f=Path(tmp)/'R07.html'
 shutil.copyfile('DC001_R07_Pregled.html',f)
 browser=pw.chromium.launch(channel='msedge',headless=True)
 page=browser.new_page(viewport={'width':1550,'height':1080},offline=True)
 errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
 page.goto(f.as_uri());page.set_default_timeout(4500)
 def click(sel):page.locator(sel).first.click()
 def shot(name):
  page.wait_for_timeout(320)
  assert not errors,errors
  page.locator('#cv').screenshot(path=str(dest/(name+'.png')))
 def state():return page.evaluate('get()')
 page.locator('#can').uncheck()
 shot('Iso')
 for side in ['f','s','t']:click('[data-v="'+side+'"]');shot(side)
 for d in [-10,0,250,500,510]:
  click('[data-d="'+str(d)+'"]');assert state()['tip']==1332-d
 click('[data-d="500"]')
 page.locator('#tabs button').nth(3).click()
 for z in [0,2,50,130,620]:
  click('[data-z="'+str(z)+'"]')
  for h in [0,10,12]:
   click('[data-h="'+str(h)+'"]')
   assert state()['tip']==832+z-h
  shot('z'+str(z))
 click('[data-z="0"]')
 page.locator('#tabs button').nth(5).click();shot('Ventil')
 click('#reset');page.select_option('#head',label='DC01')
 page.locator('#pos').fill('350')
 assert state()['x']==350 and 'R40' in page.inner_text('#risk')
 page.select_option('#head',label='DC02');assert state()['x']==500
 page.select_option('#head',label='DC01');assert state()['x']==350
 page.select_option('#pitch','200');assert state()['x']==450
 page.locator('#e').fill('205');assert 'Y ispod' in page.inner_text('#risk')
 page.locator('#tabs button').nth(2).click();click('[data-v="s"]');shot('Sedlo')
 page.mouse.move(460,400);page.mouse.down();page.mouse.move(580,458,steps=4);page.mouse.up()
 assert page.evaluate("view==='custom'") and not errors,errors
 print(browser.version,'OK d5 z5 x h3, X1/X2, E, pitch, side, section, rotation, offline')
 browser.close()
