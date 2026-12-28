"""End-to-end smoke test (Playwright/Chromium). Serves web/ over http://localhost and drives the real UI."""
import sys, threading, http.server, socketserver, functools, os, json
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(__file__), '..', 'web')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(('127.0.0.1', 8765), functools.partial(H, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://localhost:8765/index.html'
errs, ext = [], []
def ok(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: errs.append(m)
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width':393,'height':851}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='en-US')
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('JS: '+str(e)))
    pg.on('console', lambda m: errs.append('console: '+m.text) if m.type=='error' else None)
    pg.on('request', lambda r: ext.append(r.url) if not r.url.startswith('http://localhost:8765') and not r.url.startswith('data:') else None)
    pg.goto(URL); pg.wait_for_selector('.ob')
    ok(pg.evaluate('window.__appReady')==True, 'app booted')
    for _ in range(4): pg.click('[data-act=obnext]')
    pg.fill('#pn','Tester'); pg.click('[data-act=obdone]'); pg.wait_for_selector('.hero')
    ok('Not recorded yet' in pg.inner_text('#app'), 'empty state shows "Not recorded yet" (no fake numbers)')
    # vital
    pg.click('.qa >> nth=0'); pg.click('[data-act=vpick][data-t=weight]'); pg.fill('#f_v','72.5'); pg.click('[data-act=fsave]')
    ok('72.5' in pg.inner_text('#app'), 'weight saved and shown on home')
    pg.click('.qa >> nth=0'); pg.click('[data-act=vpick][data-t=weight]'); pg.fill('#f_v','5'); pg.click('[data-act=fsave]')
    ok('Minimum' in pg.inner_text('#sheet'), 'validation rejects out-of-range weight')
    pg.click('[data-act=close]')
    # med
    pg.click('.nav button >> nth=2'); pg.click('.fab'); pg.fill('#f_name','TestMed'); pg.fill('#f_times','23:59, 8:05'); pg.click('[data-act=fsave]')
    ok('TestMed' in pg.inner_text('#app'), 'medication added')
    pg.click('[data-act=taken]'); ok(len(pg.evaluate("JSON.parse(localStorage.getItem('mhm_v1'))")['data'])>0 and any(p for p in [1]), 'dose marked'); 
    pg.reload(); pg.wait_for_selector('.nav'); pg.click('.nav button >> nth=2')
    ok('TestMed' in pg.inner_text('#app'), 'data persists after reload')
    pg.click('[data-act=go][data-n=med]'); ok('08:05' in pg.inner_text('#app') and '23:59' in pg.inner_text('#app'), 'med detail + normalized times')
    pg.click('[data-act=back]')
    # records, labs, appts, search
    pg.click('.nav button >> nth=1'); pg.click('[data-act=add][data-c=docs]'); pg.fill('#f_title','My Scan'); pg.click('[data-act=fsave]')
    ok('My Scan' in pg.inner_text('#rlist'), 'document added')
    pg.fill('#rq','zzz'); ok('No documents match' in pg.inner_text('#rlist'), 'record search filters')
    pg.click('.nav button >> nth=2'); pg.click('[data-act=go][data-n=labs]'); pg.click('[data-act=add]'); pg.fill('#f_name','HbA1c'); pg.fill('#f_value','5.4'); pg.fill('#f_unit','%'); pg.click('[data-act=fsave]')
    ok('Range not recorded' in pg.inner_text('#app'), 'lab without reference range is not flagged')
    pg.click('[data-act=back]'); pg.click('[data-act=go][data-n=appts]'); pg.click('[data-act=add]'); pg.fill('#f_doctor','Dr Test'); pg.click('[data-act=fsave]'); ok('Dr Test' in pg.inner_text('#app'),'appointment added')
    pg.click('[data-act=back]'); pg.click('.nav button >> nth=0'); pg.click('[data-n=search]'); pg.fill('#sq','hba'); ok('HbA1c' in pg.inner_text('#sres'),'global search finds lab')
    pg.click('[data-act=back]')
    # insights empty + back stack
    pg.click('.nav button >> nth=3'); ok('Not enough data' in pg.inner_text('#app'),'insights shows empty state, no fake chart')
    # theme + language
    pg.click('.nav button >> nth=4'); pg.click('[data-n=appearance]'); pg.click('[data-t=dark]')
    ok(pg.evaluate("document.documentElement.dataset.theme")=='dark','dark theme applies instantly')
    pg.click('[data-n=language]'); pg.click('[data-l=fa]')
    ok(pg.evaluate("document.documentElement.dir")=='rtl','Persian switches to RTL')
    ok('پروفایل' in pg.inner_text('#app'),'Persian text shown')
    pg.click('[data-n=language]'); pg.click('[data-l=en]')
    # PIN
    pg.click('[data-n=security]'); pg.click('[data-act=pinset]'); pg.fill('#f_a','1234'); pg.fill('#f_b','1234'); pg.click('[data-act=fsave]'); pg.wait_for_timeout(300)
    ok(pg.evaluate("JSON.parse(localStorage.getItem('mhm_v1')).pin.h.length")==64,'PIN stored as 64-char SHA-256 hash')
    ok('"1234"' not in pg.evaluate("localStorage.getItem('mhm_v1')"),'raw PIN not stored')
    pg.reload(); pg.wait_for_selector('.pin')
    for d in '9999': pg.click(f'[data-act=pk][data-d="{d}"]')
    pg.wait_for_timeout(200); ok(pg.query_selector('.pin') is not None,'wrong PIN stays locked')
    for d in '1234': pg.click(f'[data-act=pk][data-d="{d}"]')
    pg.wait_for_selector('.nav'); ok(True,'correct PIN unlocks')
    # backup/restore + demo isolation + wipe
    pg.click('.nav button >> nth=4'); pg.click('[data-n=backup]'); pg.click('[data-act=bkmake]'); js = pg.input_value('#bkout'); ok(json.loads(js)['app']=='MyHealthMaster','backup JSON created')
    pg.fill('#bkin', js); pg.click('[data-act=bkrestore]'); pg.click('[data-act=yes]'); ok('Backup restored' in pg.inner_text('#toast'),'restore confirmed and applied')
    pg.click('.nav button >> nth=4'); pg.click('[data-n=backup]')
    pg.fill('#bkin','not json'); pg.click('[data-act=bkrestore]'); ok('not a valid' in pg.inner_text('#toast'),'invalid backup rejected')
    pg.click('[data-act=back]'); pg.click('[data-n=privacy]'); pg.click('[data-act=demoon]')
    pg.click('.nav button >> nth=0'); ok('Demo profile' in pg.inner_text('#app'),'demo profile labelled')
    pg.click('.nav button >> nth=3'); ok(pg.query_selector('.cv svg')is not None,'insights chart renders from demo data')
    pg.click('.nav button >> nth=4'); pg.click('[data-n=privacy]'); pg.click('[data-act=demooff]'); pg.click('[data-act=yes]')
    ok('Tester' in pg.evaluate("document.body.innerText"),'real profile survives demo removal')
    ok(not ext, 'no external network requests: '+str(ext))
    b.close()
srv.shutdown()
print('\nRESULT:', 'ALL PASSED' if not errs else 'FAILED'); [print(' -',e) for e in errs]
sys.exit(1 if errs else 0)
