import sys, json, asyncio, threading, http.server, functools, os
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); os.makedirs(HERE+'/out',exist_ok=True)
class Hd(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=ROOT,**k)
    def log_message(s,*a): pass
    def do_GET(s):
        if s.path.split('?')[0]=='/index.html':
            import re
            d=open(ROOT+'/index.html').read().encode()
            s.send_response(200); s.send_header('Content-Type','text/html'); s.send_header('Content-Length',str(len(d))); s.end_headers(); s.wfile.write(d); return
        super().do_GET()
    def translate_path(s,p):
        p=p.split('?')[0]
        return super().translate_path(p)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Hd); port=srv.server_address[1]; threading.Thread(target=srv.serve_forever,daemon=True).start()
def open_page(p,w=1280,h=720,touch=False,dpr=1):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=dpr); pg=c.new_page()
    seen=set(); pg.on('console',lambda m: (seen.add(m.text[60:400]),print('LOG',m.type,m.text[:1500])) if m.type in('error','warning') and not any(k in m.text for k in('ERR_','GPU stall','KHR_par','useProgram')) and m.text[60:400] not in seen and len(seen)<14 else None); pg.on('pageerror',lambda e: print('PAGEERR',str(e)[:1200]))
    pg.add_init_script('window.TEST=1'); pg.goto(f'http://127.0.0.1:{port}/index.html'); return b,pg
