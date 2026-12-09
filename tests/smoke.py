from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parents[1]
import os, tempfile
shots=Path(os.environ.get('SCREENSHOT_DIR') or tempfile.mkdtemp(prefix='cafeflow-demo-test-'))
html=(root/'docs/index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'docs/style.css').read_text()+'</style>').replace('<link rel="icon" href="icon.svg" type="image/svg+xml">','').replace('<script src="app.js" defer></script>','')
js=(root/'docs/app.js').read_text()
def load(page):
    page.set_content(html)
    page.add_script_tag(content=js)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE') or None,headless=True,args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':1440,'height':1000},device_scale_factor=1)
    page=ctx.new_page(); page.set_default_timeout(3000); errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    load(page)
    assert page.locator('.table-card').count()==45
    page.screenshot(path=str(shots/'desktop-tables.png'),full_page=False)
    page.get_by_role('button',name='Masa 2',exact=True).click()
    page.screenshot(path=str(shots/'desktop-order.png'))
    page.get_by_role('button',name='Masa ekranına dön').click()
    page.get_by_role('button',name='Masa 1',exact=True).click()
    page.get_by_role('button',name='Americano ekle',exact=True).click()
    page.get_by_role('button',name='Çay ekle',exact=True).click()
    assert '160,00' in page.locator('.remaining').inner_text()
    page.get_by_role('button',name='Ürüne göre hesap böl',exact=True).click()
    page.get_by_label('Americano seçilen adet',exact=True).fill('1')
    page.get_by_role('button',name='Onayla',exact=True).click()
    assert '35,00' in page.locator('.remaining').inner_text()
    page.locator('.receipt .actions [data-action=payment]').click()
    page.locator('select[name=method]').select_option('card')
    page.get_by_role('button',name='Onayla',exact=True).click()
    assert '0,00' in page.locator('.remaining').inner_text()
    page.locator('.receipt .actions [data-action=close]').click()
    page.get_by_role('button',name='Raporlar',exact=True).click()
    assert '160,00' in page.locator('.metrics').inner_text()
    assert 'Masa 1' in page.locator('.report-table').first.inner_text()
    page.screenshot(path=str(shots/'desktop-reports.png'))
    page.get_by_role('button',name='Masalar',exact=True).click()
    page.get_by_role('button',name='Masa 5',exact=True).click()
    page.locator('[data-action=split]').click()
    page.locator('select[name=target]').select_option('m4')
    page.get_by_label('Çay seçilen adet',exact=True).fill('1')
    page.get_by_role('button',name='Onayla',exact=True).click()
    page.get_by_role('button',name='Masa ekranına dön').click()
    page.get_by_role('button',name='Masa 4',exact=True).click()
    assert '35,00' in page.locator('.remaining').inner_text()
    page.locator('[data-action=move]').click();page.locator('select[name=target]').select_option('m6');page.get_by_role('button',name='Onayla',exact=True).click()
    assert page.locator('h1').inner_text()=='Masa 6'
    page.locator('[data-action=merge]').click();page.locator('select[name=target]').select_option('m5');page.get_by_role('button',name='Onayla',exact=True).click()
    assert page.locator('h1').inner_text()=='Masa 5'
    page.locator('.receipt .actions [data-action=send]').click()
    page.get_by_role('button',name='Mutfak',exact=True).click()
    assert page.locator('.ticket').count()>0
    page.locator('.ticket button').first.click()
    # Mobile device widths, no horizontal overflow and separated fixed action/nav bars.
    for w in [320,360,390,430,720]:
        mobile=browser.new_context(viewport={'width':w,'height':844},is_mobile=True,has_touch=True,device_scale_factor=1)
        mp=mobile.new_page(); mp.set_default_timeout(3000); mp.on('pageerror',lambda e:errors.append(str(e)))
        load(mp)
        assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'tables overflow {w}'
        if w==390:mp.screenshot(path=str(shots/'mobile-tables.png'))
        mp.get_by_role('button',name='Masa 2',exact=True).click()
        assert mp.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'order overflow {w}'
        if w<=700:
            assert mp.locator('.receipt').is_visible()
            assert not mp.locator('.catalog').is_visible()
            assert mp.evaluate("document.querySelector('.mobile-actions').getBoundingClientRect().bottom < document.querySelector('.nav').getBoundingClientRect().top")
            if w==390:mp.screenshot(path=str(shots/'mobile-receipt.png'))
            mp.locator('[data-action=tab][data-value=products]').click()
            assert mp.locator('.catalog').is_visible()
            if w==390:mp.screenshot(path=str(shots/'mobile-products.png'))
        mobile.close()
    assert not errors,errors
    assert not requests,requests
    print('PASS: 45 tables; add products; item payment; partial card payment; close and report; split/move/merge; kitchen; 5 viewport widths; zero browser errors; no external requests.')
    browser.close()
