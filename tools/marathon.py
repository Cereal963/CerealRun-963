import sys,time,json; from shot import *
# marathon.py world count, or marathon.py infinite count [seed]
W=sys.argv[1] if len(sys.argv)>1 else 'jungle'; START="GAME.infinite(%d)"%int(sys.argv[3] if len(sys.argv)>3 else 77) if W=='infinite' else "await GAME.need('"+W+"'); GAME.snap({b:'"+W+"',seed:77})"
with sync_playwright() as p:
    b,pg=open_page(p,480,270); pg.wait_for_function('window.READY',timeout=280000); pg.evaluate("import('/src/fx.js').then(m=>{window.FX=m.fx})"); pg.wait_for_timeout(300); pg.add_script_tag(content=open(HERE+'/bot.js').read()); pg.evaluate("Promise.all(GAME.ORDER.map(w=>GAME.need(w).catch(e=>console.log('need',w,e+''))))"); pg.evaluate("async()=>{ "+START+"; GAME.laser.on=true; }"); print(pg.evaluate("[GAME.mode,GAME.seed,...GAME.order].join(' ')"))
    for n in range(int(sys.argv[2]) if len(sys.argv)>2 else 6):
        r=json.loads(pg.evaluate("()=>BOT({time:140,maxDeaths:40})")); pg.wait_for_timeout(200)
        m=pg.evaluate("""()=>{ for(let i=0;i<20;i++) GAME.step(.03); if(GAME.next&&!GAME.next.ready) GAME.next.finish(); GAME.view(.1); GAME.render(); GAME.render(); const i=GAME.renderer().info; return [GAME.cur.biome,GAME.state,GAME.p.dead,Math.round(GAME.p.dist),'geo',i.memory.geometries,'tex',i.memory.textures,'prog',i.programs.length,'heap',Math.round((performance.memory||{}).usedJSHeapSize/1e6)]; }"""); print(n,r['b'],'done' if r['done'] else 'NO',r['t'],'s deaths',r['deaths'],r['log'],'->',m,flush=True)
        if m[2]: pg.evaluate("GAME.p.dead=null")
    b.close()
