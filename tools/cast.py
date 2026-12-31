import sys,json,io; from shot import *
from PIL import Image
# cast.py out W H world seed "[[i,back,wait,x,pitch,yaw],...]"
out,W,H,b_,seed,L=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]),json.loads(sys.argv[6])
JS="""async ([i,back,wait,x,pitch,yaw])=>{ const G=GAME,S=G.cur,c=S.casters[i]; S.danger=()=>null; const s={z:c.z+back,x,pitch,yaw}; c.state=0;c.t=.9; G.put(s); const n=Math.round(wait/.02); for(let k=0;k<n;k++){ G.step(.02); G.put(s);} G.hud(24); G.view(.3); S.group.updateMatrixWorld(); G.step(.001); G.put(s); G.view(.01); G.render(); return [c.x,c.y,c.z,c.state,S.shots.length]; }"""
with sync_playwright() as p:
    b,pg=open_page(p,W,H); pg.wait_for_function('window.READY',timeout=280000)
    pg.evaluate("async o=>{ await GAME.need(o.b); GAME.snap(o); }",dict(b=b_,seed=seed)); ims=[]
    for a in L:
        try: print(a,pg.evaluate(JS,a))
        except Exception as e: print('ERR',str(e)[:600]); continue
        ims.append(Image.open(io.BytesIO(pg.screenshot(timeout=200000))).convert('RGB'))
    b.close()
c=2 if len(ims)>1 else 1; r=-(-len(ims)//c); S=Image.new('RGB',(W*c,H*r)); [S.paste(im,(i%c*W,i//c*H)) for i,im in enumerate(ims)]; S.save(out,quality=88)
