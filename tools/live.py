import sys,time; import shot
from shot import *
# the real frame loop, no test hooks
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); pg=b.new_page(viewport={'width':360,'height':200}); errs=[]
    pg.on('console',lambda m: errs.append(m.text[:300]) if m.type=='error' and 'ERR_' not in m.text else None); pg.on('pageerror',lambda e: errs.append('PAGE '+str(e)[:400]))
    W=sys.argv[1] if len(sys.argv)>1 else 'jungle'; pg.goto(f'http://127.0.0.1:{port}/index.html'); pg.evaluate("w=>{ try{ const k='oblivion'; for(const i in localStorage) ; }catch(e){} }",W); t0=time.time(); pg.wait_for_function('window.READY',timeout=280000); print('ready in',round(time.time()-t0,1),pg.evaluate('JSON.stringify(GAME.fit)')); pg.wait_for_timeout(1500); I=W=='infinite'; I or (pg.click('#bio'), pg.wait_for_timeout(700)); I or W=='jungle' or (pg.click('#w-'+W), pg.wait_for_timeout(9000)); print('menu', pg.evaluate("document.getElementById('wait')?.textContent+'|'+GAME.cur.biome+'|'+GAME.state")); pg.click('#inf' if I else '#play'); pg.wait_for_timeout(500); print(pg.evaluate("[GAME.mode,...GAME.order].join(' ')")); pg.keyboard.down('KeyW'); pg.keyboard.down('ShiftLeft'); t=time.time(); log=[]
    while time.time()-t<70:
        pg.wait_for_timeout(2500); pg.keyboard.press('Space'); s=pg.evaluate("JSON.stringify([GAME.state,+GAME.p.z.toFixed(1),GAME.p.dead,+GAME.p.st.toFixed(0),!!(GAME.next&&GAME.next.ready),+GAME.T.toFixed(1),document.getElementById('c').width,GAME.fit])"); log.append(s)
        if '"over"' in s: pg.wait_for_timeout(1200); pg.keyboard.up('KeyW'); pg.click('#again'); pg.wait_for_timeout(300); pg.keyboard.down('KeyW')
    print('\n'.join(log)); print('ERRORS',errs); b.close()
