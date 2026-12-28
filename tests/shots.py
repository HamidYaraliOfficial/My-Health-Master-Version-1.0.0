"""Capture real app screens (demo data) for store images. Usage: python3 shots.py OUTDIR"""
import sys, threading, http.server, socketserver, functools, os, json
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]; ROOT = os.path.join(os.path.dirname(__file__), '..', 'web')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(('127.0.0.1', 8766), functools.partial(H, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
def run(lang, theme_map):
    os.makedirs(f'{OUT}/{lang}', exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width':393,'height':851}, device_scale_factor=2.5, is_mobile=True, has_touch=True, locale='fa-IR' if lang=='fa' else 'en-US')
        pg = ctx.new_page(); pg.goto('http://localhost:8766/index.html'); pg.wait_for_selector('.ob')
        def cfg(theme):
            pg.evaluate("([l,t])=>window.__ic.cfg(l,t)", [lang, theme]); pg.wait_for_selector('.nav')
        pg.evaluate("l=>{var s=JSON.parse(localStorage.getItem('mhm_v1')||'{\"v\":1}');}", lang)
        if lang=='fa': pg.click('[data-l=fa]')
        else: pg.click('[data-l=en]')
        pg.screenshot(path=f'{OUT}/{lang}/onboarding.png')
        pg.click('[data-act=obskip]'); pg.screenshot(path=f'{OUT}/{lang}/create.png'); pg.click('[data-act=obdemo]'); pg.wait_for_selector('.nav')
        def snap(name, theme, steps):
            cfg(theme); steps(); pg.wait_for_timeout(250); pg.screenshot(path=f'{OUT}/{lang}/{name}.png')
        nav = lambda i: pg.click(f'.nav button >> nth={i}')
        snap('home','light',lambda: None)
        snap('home_dark','dark',lambda: None)
        snap('records','light',lambda: nav(1))
        snap('care','light',lambda: nav(2))
        snap('insights','light',lambda: nav(3))
        snap('insights_dark','dark',lambda: nav(3))
        snap('profile','light',lambda: nav(4))
        snap('profile_dark','dark',lambda: nav(4))
        def vit():
            pg.click('.mc >> nth=0'); 
        snap('weight','light',vit)
        def labs(): nav(2); pg.click('[data-n=labs]')
        snap('labs','light',labs)
        def appts(): nav(2); pg.click('[data-n=appts]')
        snap('appts','light',appts)
        def fam(): nav(4); pg.click('[data-n=family]')
        snap('family','light',fam)
        def addv(): pg.click('.qa >> nth=1')
        snap('addmed','light',addv)
        def vsheet(): pg.click('.qa >> nth=0'); pg.click('[data-act=vpick][data-t=bp]')
        snap('addvital','light',vsheet)
        snap('weight_dark','dark',vit)
        b.close()
run('en', None); run('fa', None); srv.shutdown(); print('shots done')
