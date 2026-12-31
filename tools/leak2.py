import sys,json; from shot import *
n0=int(sys.argv[1])
with sync_playwright() as p:
    b,pg=open_page(p,320,180); pg.wait_for_function('window.READY',timeout=280000)
    pg.evaluate("""async()=>{ const T=(await import('/src/core.js')).THREE, P=T.BufferGeometry.prototype, a=P.addEventListener, r=P.removeEventListener; window.LIVE=new Map(); 
      P.addEventListener=function(t,f){ if(t==='dispose'&&!LIVE.has(this)) LIVE.set(this,window.SEG||0); return a.call(this,t,f); }; P.removeEventListener=function(t,f){ if(t==='dispose') LIVE.delete(this); return r.call(this,t,f); }; window.FX=(await import('/src/fx.js')).fx; }""")
    pg.add_script_tag(content=open(HERE+'/bot.js').read()); pg.evaluate("async()=>{ await Promise.all(GAME.ORDER.map(w=>GAME.need(w))); GAME.snap({b:'jungle',seed:77}); GAME.laser.on=true; }")
    for n in range(n0):
        r=json.loads(pg.evaluate("n=>{ window.SEG=n; return BOT({time:140,maxDeaths:40}); }",n)); pg.wait_for_timeout(200)
        m=pg.evaluate("""()=>{ for(let i=0;i<20;i++) GAME.step(.03); if(GAME.next&&!GAME.next.ready) GAME.next.finish(); GAME.view(.1); GAME.render(); GAME.render(); if(GAME.p.dead) GAME.p.dead=null;
          const re=new Set(); const seen=o=>o&&o.traverse&&o.traverse(m=>{ if(m.geometry) re.add(m.geometry); }); seen(GAME.cur.group); if(GAME.next) seen(GAME.next.group); const by={}; for(const [g,i] of LIVE){ if(re.has(g)) continue; const k=g.type+' v'+(g.attributes.position?.count)+' i'+(g.index?.count||0)+(g.isInstancedBufferGeometry?' inst':'')+' '+Object.keys(g.attributes).join(','); (by[k]??=[]).push(i); } return [GAME.cur.biome,GAME.renderer().info.memory.geometries,by]; }"""); print(n,r['b'],r['done'],m[0],m[1],flush=True)
    for k,v in sorted(m[2].items(),key=lambda e:-len(e[1])):
        late=[x for x in v if x>=9]
        if len(v)>2 or late: print(len(v),k,v[:30])
    b.close()
