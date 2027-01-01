import sys,time,json,io; from shot import *
from PIL import Image
# scenes.py out.jpg cols W H  '{"b":"jungle","k":0.1,...}' ...   keys: b k x y yaw pitch gap steps seed js menu tier (menu: 1 is the Biomes screen, 2 the title)
out,cols,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); sc=[json.loads(a) for a in sys.argv[5:]]
JS="""async s=>{ const G=GAME; if(s.b) await G.need(s.b); if(s.b&&(s.b!==window._b||s.fresh)){ G.snap(s); window._b=s.b; } if(s.menu){ s.menu===2?G.title():G.menu(); return G.render(); } const S=G.cur, d=S.danger; S.danger=()=>null; if(s.find){ const l=S.lanes.filter(l=>l.kind===s.find||(l.set&&l.set.type===s.find))[s.nth||0]; if(!l) return; s.z=l.z+(s.back??8); } const n=s.steps||30; G.put(s); const z=G.p.z,x=G.p.x; for(let i=0;i<n;i++){ G.step(.033); if(!s.run){ G.put({...s,z,x}); } } if(s.until){ const l=S.lanes.filter(l=>l.kind===s.find||(l.set&&l.set.type===s.find))[s.nth||0]; const f=eval('(l,S)=>'+s.until); for(let i=0;i<400;i++){ G.step(.02); G.put({...s,z,x}); if(f(l,S)) break; } for(let i=0;i<(s.after||0);i++){ G.step(.02); G.put({...s,z,x}); } } if(s.js) eval(s.js); if(!s.run) G.put({...s,z,x}); S.group.updateMatrixWorld(); G.step(.001); if(!s.run) G.put({...s,z,x}); G.hud(G.laser.z-G.p.z); G.view(.3); if(s.cam){ const c=G.cam(); c.position.set(s.cam[0],s.cam[1],G.p.z+s.cam[2]); c.rotation.set(s.cam[4],s.cam[3],0,'YXZ'); G.p.hands.visible=false; } G.render(); G.p.hands.visible=true; S.danger=d; if(!s.card) document.getElementById('card').classList.remove('on'); }"""
with sync_playwright() as p:
    t=time.time(); b,pg=open_page(p,W,H); 
    try: pg.wait_for_function('window.READY',timeout=280000)
    except Exception as e: print('NOT READY',pg.evaluate("document.getElementById('lmsg')?.textContent")); raise SystemExit
    print('boot',round(time.time()-t,1)); ims=[]
    for s in sc:
        t=time.time()
        try: pg.evaluate(JS,s)
        except Exception as e: print('ERR',str(e)[:900]); continue
        im=Image.open(io.BytesIO(pg.screenshot(timeout=200000))).convert('RGB'); ims.append(im); print({k:v for k,v in s.items() if k!='js'},round(time.time()-t,1),pg.evaluate('JSON.stringify([GAME.state,GAME.p.dead,+GAME.p.y.toFixed(2),GAME.cur.lanes.map(l=>l.kind[0]+(l.set?l.set.type[0]:"")).join(" ")])'))
    b.close()
if ims:
    rows=-(-len(ims)//cols); S=Image.new('RGB',(W*cols,H*rows)); [S.paste(im,(i%cols*W,i//cols*H)) for i,im in enumerate(ims)]; S.save(out,quality=88)
