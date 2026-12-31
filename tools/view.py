import sys,io,json; import shot; from shot import *
from PIL import Image
# view.py out.jpg W H name[:d[:ty]] ...
out,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); A=[[0,.05],[.7,.12],[-1.5,.1],[3.1,.15]]
def tr(s,p):
    p=p.split('?')[0]
    return HERE+'/view.html' if p=='/view.html' else http.server.SimpleHTTPRequestHandler.translate_path(s,p)
shot.Hd.translate_path=tr
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':W*4,'height':H}); pg.on('pageerror',lambda e:print('ERR',e)); pg.goto(f'http://127.0.0.1:{port}/view.html'); pg.wait_for_function('window.READY'); ims=[]
    for n in sys.argv[4:]:
        q=n.split(':'); o={}; 
        if len(q)>1: o['d']=float(q[1])
        if len(q)>2: o['ty']=float(q[2])
        pg.evaluate('([n,W,H,A,o])=>VIEW(n,W,H,A,o)',[q[0],W,H,A,o]); ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    S=Image.new('RGB',(W*4,H*len(ims))); [S.paste(i,(0,k*H)) for k,i in enumerate(ims)]; S.save(out,quality=88); b.close()
