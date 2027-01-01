import sys,io; import shot; from shot import *
from PIL import Image; import numpy as np
# title.py [name ...]: the title at many sizes. Are the real buttons on the painted ones, is the whole name in view, do the scan lines stay even, which copy of the painting was fetched. Pictures go in out/title_<name>.png
SIZES={'1440x900':(1440,900,1),'1920x1080':(1920,1080,1),'2560x1440':(2560,1440,1),'3840x2160':(3840,2160,1),'ultrawide':(3440,1440,1),'laptop':(1366,768,1),'retina':(1440,900,2),'tablet':(1180,820,2),'tablet-upright':(820,1180,2),'phone-upright':(390,844,3),'phone-sideways':(844,390,3),'small-upright':(360,640,2),'small-sideways':(667,375,2)}
BOX="""()=>{ document.activeElement.blur(); const q=devicePixelRatio, r=i=>{ const b=document.getElementById(i).getBoundingClientRect(); return [b.x*q,b.y*q,b.width*q,b.height*q]; }, a=r('art'), s=a[2]/2880, at=(x,y)=>[a[0]+x*s,a[1]+y*s]; return {inf:r('inf'),bio:r('bio'),art:a,s,big:document.getElementById('ways').className==='big',name:[...at(488,1160),...at(2420,1558)],view:[innerWidth*q,innerHeight*q],painted:[...at(774,1578),...at(2106,1738)]}; }"""
def edges(im,b): # how far the painted red frame is from each side of the button, in screen pixels
    x,y,w,h=b; red=np.clip(im[:,:,0]-(im[:,:,1]+im[:,:,2])/2,0,None); my,mx=int(y+h/2),int(x+w*.9); out=[]
    for line,at,d in ((red[my-5:my+6].max(0),x,1),(red[my-5:my+6].max(0),x+w,-1),(red[:,mx-5:mx+6].max(1),y,1),(red[:,mx-5:mx+6].max(1),y+h,-1)):
        o=None
        for k in range(-9,12): # from outside the frame inwards
            i=int(round(at))+k*d-(d<0)
            if 0<=i<len(line) and line[i]>140: o=k; break
        out.append(o)
    return out
def even(im,o): # down the blade of the sword: the weakest the scan lines get, against the strongest. Waves would bring it down
    s=o['s']; x=int(o['art'][0]+1434*s); v=im[int(o['art'][1]+770*s):int(o['art'][1]+1045*s),x].mean(1); n=max(3,int(np.ceil(12*s))); c=np.array([v[i:i+n].max()-v[i:i+n].min() for i in range(len(v)-n)]); m=np.convolve(c,np.ones(18)/18,'valid'); return m.min()/m.max()
with sync_playwright() as p:
    for n in sys.argv[1:] or SIZES:
        w,h,q=SIZES[n]; b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); t='phone' in n or 'tablet' in n or 'small' in n; pg=b.new_context(viewport={'width':w,'height':h},device_scale_factor=q,has_touch=t,is_mobile=t).new_page(); got=[]; pg.on('request',lambda r: got.append(r.url.split('-')[-1]) if '/ui/' in r.url else None)
        pg.add_init_script('window.TEST=1'); pg.goto(f'http://127.0.0.1:{port}/index.html'); pg.wait_for_function('window.READY',timeout=400000); pg.wait_for_timeout(1300); o=pg.evaluate(BOX); pg.wait_for_timeout(400); f=f'{HERE}/out/title_{n}.png'; pg.screenshot(path=f,timeout=200000); im=np.asarray(Image.open(f).convert('RGB')).astype(float); N,V,P,I=o['name'],o['view'],o['painted'],o['inf']
        whole=N[0]>=0 and N[1]>=0 and N[2]<=V[0]+.5 and N[3]<=V[1]+.5; m=min(I[2:]+o['bio'][2:])/q
        if o['big']: r='large buttons, the painted ones '+('covered' if P[1]>=I[1]-9*q and P[3]<=I[1]+I[3] and P[0]>=I[0]-9*q and P[2]<=I[0]+I[2]+9*q else 'below the screen' if P[1]>=V[1]-1 else 'IN VIEW')
        else: r='on the painted buttons, off by (left right top bottom) '+' and '.join(str(edges(im,o[k])) for k in ('inf','bio'))
        print(f"{n}: {r} | smallest side {m:.0f} px | name {'whole' if whole else 'CUT'} | one scan line {o['s']*6:.2f} px, {even(im,o)*100:.0f}% even | fetched {' '.join(got)}",flush=True); b.close()
