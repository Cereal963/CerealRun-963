import sys,time,json; from shot import *
with sync_playwright() as p:
    b,pg=open_page(p,960,540); pg.wait_for_function('window.READY',timeout=280000)
    for t in ('high','low'):
        pg.evaluate("t=>GAME.setTier(t)",t)
        for bi in ('jungle','desert','ocean','space'):
            r=pg.evaluate("""b=>{ GAME.snap({b,seed:3}); GAME.cur.danger=()=>null; const out=[]; for(const k of [0.02,.5]){ GAME.put({k}); for(let i=0;i<4;i++) GAME.step(.03); GAME.put({k}); GAME.view(.1); GAME.render(); const R=GAME.renderer(); R.info.autoReset=false; R.info.reset(); GAME.view(.016); GAME.render(); out.push([R.info.render.calls,Math.round(R.info.render.triangles/1000)+'k']); R.info.autoReset=true; } let t=performance.now(); for(let i=0;i<120;i++) GAME.step(.0166); const st=((performance.now()-t)/120).toFixed(2); return JSON.stringify([out,'step ms',st,'geos',GAME.renderer().info.memory.geometries,'tex',GAME.renderer().info.memory.textures,'progs',GAME.renderer().info.programs.length]); }""",bi); print(t,bi,r,flush=True)
    b.close()
