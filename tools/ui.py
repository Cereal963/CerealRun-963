import sys,io; from shot import *
from PIL import Image
# every screen, on a computer (out/ui.jpg) and on a phone held both ways (out/ph.jpg)
out=[]
def snap(pg): return Image.open(io.BytesIO(pg.screenshot(timeout=200000))).convert('RGB')
DIE="GAME.p.die('axe',GAME.cur); for(let i=0;i<75;i++){GAME.step(.03)};GAME.view(.1);GAME.render()"; RUN="for(let i=0;i<%d;i++){GAME.step(.03)};GAME.hud(30);GAME.view(.1);GAME.render()"
with sync_playwright() as p:
    b,pg=open_page(p,1200,675); pg.wait_for_function('window.READY',timeout=280000); pg.wait_for_timeout(1200); out.append(snap(pg)); pg.click('#bio'); pg.evaluate("GAME.cur.update(0.5,.01,0);GAME.view(.1);GAME.render()"); out.append(snap(pg)); pg.click('#opt'); pg.evaluate('GAME.render()'); out.append(snap(pg))
    pg.evaluate("GAME.play()"); pg.evaluate(RUN%20); pg.wait_for_timeout(1300); out.append(snap(pg))
    pg.evaluate(DIE); pg.wait_for_timeout(3000); out.append(snap(pg)); res="[GAME.mode,GAME.state,document.getElementById('res').textContent]"; print(pg.evaluate(res)); pg.click('#home'); pg.click('#inf'); pg.evaluate(RUN%20); pg.evaluate(DIE); pg.wait_for_timeout(3000); out.append(snap(pg)); print(pg.evaluate(res)); b.close()
    ph=[]
    for w,h in ((390,844),(844,390)):
        b,pg=open_page(p,w,h,True); pg.wait_for_function('window.READY',timeout=280000); pg.wait_for_timeout(1200); ph.append(snap(pg)); pg.click('#bio'); pg.evaluate("GAME.view(.1);GAME.render()"); ph.append(snap(pg)); pg.evaluate("GAME.play()"); pg.evaluate(RUN%30); pg.wait_for_timeout(1300)
        pg.evaluate("""()=>{const c=document.getElementById('c'),e=(t,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:5,pointerType:'touch',clientX:x,clientY:y,bubbles:true}));e('pointerdown',90,innerHeight-120);e('pointermove',96,innerHeight-190);}"""); pg.evaluate(RUN%30); print('stick',pg.evaluate("[GAME.stick.x,GAME.stick.y,GAME.stick.run,GAME.p.z]")); ph.append(snap(pg)); b.close()
S=Image.new('RGB',(2400,2025)); [S.paste(i,(k%2*1200,k//2*675)) for k,i in enumerate(out)]; S.save(HERE+'/out/ui.jpg',quality=86)
S=Image.new('RGB',(400*3+844,390*3+40),(60,60,60)); [S.paste(i,(k*400,0)) for k,i in enumerate(ph[:3])]; [S.paste(i,(1200,k*410)) for k,i in enumerate(ph[3:])]; S.save(HERE+'/out/ph.jpg',quality=86)
