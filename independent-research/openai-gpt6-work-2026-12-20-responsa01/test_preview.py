"""Run with Playwright and Chromium installed."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
 for width in (390,1280):
  page=browser.new_page(viewport=dict(width=width,height=900))
  errors=[];requests=[]
  page.on('pageerror',lambda e: errors.append(str(e)))
  page.on('request',lambda r:requests.append(r.url))
  page.goto(Path(__file__).with_name('Responsacapades.html').resolve().as_uri())
  page.set_default_timeout(2500)
  answer=page.locator('article select').first
  def brief():return page.locator('#brief').inner_text()
  def context(c):page.click(f'button[data-key="{c}"]')
  def topic(i):page.select_option('#topics',f'xra{i:04}')
  for c in ['counseling','research','instruction','creative','everyday']:
   context(c)
   assert page.evaluate("""() => {
    for (let i=0;i<menu.length;i++){
     menu.selectedIndex=i;draw();
     if (document.body.scrollWidth>innerWidth || document.querySelectorAll('article select').length!==4) return false
    }return true
   }""")
  context('research');topic(19);answer.select_option(index=5)
  assert 'Strongly welcome' in brief()
  context('counseling');topic(19);assert 'No positions' in brief()
  answer.select_option(index=3);assert 'Neutral' in brief()
  page.click('#override');assert 'set aside' in brief()
  page.click('#override');assert 'Neutral' in brief()
  page.click('#skip');topic(19);assert 'No positions' in brief()
  context('research');topic(19);assert 'Strongly welcome' in brief()
  page.click('#reset');context('research');assert 'No positions' in brief()
  answer.select_option(index=2);page.reload();context('research');assert 'No positions' in brief()
  assert not errors and all(r.startswith('file:') for r in requests),(errors,requests)
  print(width,'PASS')
  page.close()
 browser.close()
