import sys; from shot import *
# order.py 200: the random orders of that many Infinite runs, three rounds each. Is every world in every round once, does none follow itself, does a seed repeat its order, and is none lost when some arrive late
n=int(sys.argv[1]) if len(sys.argv)>1 else 200
with sync_playwright() as p:
    b,pg=open_page(p,320,180); pg.wait_for_function('window.READY',timeout=280000)
    print(pg.evaluate("""n=>{ const O=GAME.ORDER, L=O.length, deal=(sd,here)=>{ const d=new GAME.Deal(O,sd), q=[]; for(let i=0;i<L*3;i++) q.push((d.turn(i),d.turn(i,here?w=>here(w,i):undefined))); return q; }; let rounds=0, bad=0, twice=0, changed=0, late=0, lost=0; const orders=new Set(), first={};
      for(let sd=0;sd<n;sd++){ const q=deal(sd); orders.add(q.slice(0,L).join()); first[q[0]]=(first[q[0]]||0)+1; if(q.join()!==deal(sd).join()) changed++; for(let k=0;k<3;k++,rounds++) if(new Set(q.slice(k*L,k*L+L)).size!==L) bad++; twice+=q.filter((w,i)=>w===q[i-1]).length;
        const at={}; O.forEach((w,i)=>at[w]=i<4?0:Math.random()*L*1.5); const z=deal(sd,(w,i)=>at[w]<=i); twice+=z.filter((w,i)=>w===z[i-1]).length; late+=z.filter((w,i)=>at[w]>i).length; lost+=O.filter(w=>!z.includes(w)).length; }
      return `${rounds} rounds | without all ${L} worlds: ${bad} | a world twice in a row: ${twice} | a seed that changed its order: ${changed} | different orders: ${orders.size} of ${n} | worlds played before they arrived: ${late}, never played: ${lost} | first worlds: ${JSON.stringify(first)}`; }""",n)); b.close()
