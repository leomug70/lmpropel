import sys
from playwright.sync_api import sync_playwright
pages = sys.argv[1].split(',')
w = int(sys.argv[2]) if len(sys.argv) > 2 else 1280
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = b.new_page(viewport={'width': w, 'height': (900 if w>500 else 844)})
    errs = []
    pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
    pg.on('pageerror', lambda e: errs.append(str(e)))
    for path in pages:
        pg.goto('http://127.0.0.1:8765/' + path, wait_until='domcontentloaded')
        pg.wait_for_timeout(2500)
        h = pg.evaluate('document.body.scrollHeight')
        for y in range(0, h, 500):
            pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(120)
        pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(1500)
        name = (path or 'index').replace('/', '_').split('?')[0]
        pg.screenshot(path=f'/tmp/shot_{name}_{w}.png', full_page=True)
    print('errors:', [e for e in errs if 'fonts' not in e])
    b.close()
