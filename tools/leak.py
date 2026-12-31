import sys,json; from shot import *
world=sys.argv[1]; laps=int(sys.argv[2])
with sync_playwright() as p:
    b,pg=open_page(p,480,270); pg.wait_for_function('window.READY',timeout=280000)
    pg.evaluate("""async()=>{ const T=(await import('/src/core.js')).THREE, P=T.BufferGeometry.prototype, a=P.addEventListener, r=P.removeEventListener; window.LIVE=new Map(); let n=0;
      P.addEventListener=function(t,f){ if(t==='dispose'&&!LIVE.has(this)) LIVE.set(this,{lap:window.LAP||0,n:n++}); return a.call(this,t,f); }; P.removeEventListener=function(t,f){ if(t==='dispose') LIVE.delete(this); return r.call(this,t,f); }; }""")
    pg.evaluate("Promise.all(GAME.ORDER.map(w=>GAME.need(w)))")
    for lap in range(laps):
        r=pg.evaluate("""([w,lap])=>{ window.LAP=lap+1; for(let s=0;s<6;s++){ GAME.snap({b:w,seed:100+lap*6+s,fresh:1}); GAME.view(.1); GAME.render(); for(let k=1;k<4;k++){ GAME.p.z=GAME.cur.z0-(GAME.cur.len||130)*k/4; GAME.view(.1); GAME.render(); } }
          const re=new Set(); const seen=o=>o&&o.traverse&&o.traverse(m=>{ if(m.geometry) re.add(m.geometry); }); seen(GAME.cur.group); if(GAME.next) seen(GAME.next.group); seen(GAME.scene); const by={}; let orphan=0; for(const [g,i] of LIVE){ if(re.has(g)) continue; orphan++; const k=g.type+' v'+(g.attributes.position?.count)+' '+(g.name||'')+(g.isInstancedBufferGeometry?' inst':''); (by[k]??=[]).push(i.lap); } return {geo:GAME.renderer().info.memory.geometries,live:LIVE.size,orphan,by}; }""",[world,lap])
        print(lap,r['geo'],r['live'],r['orphan'],flush=True)
    for k,v in sorted(r['by'].items(),key=lambda e:-len(e[1])): 
        if len(v)>1: print(len(v),k,v[:24])
    b.close()
