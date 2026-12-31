import sys,json; from shot import *
# findseed.py world kinds... -> which seeds hold which lanes
with sync_playwright() as p:
    b,pg=open_page(p,320,180); pg.wait_for_function('window.READY',timeout=280000)
    print(pg.evaluate("async ([w,n])=>{ await GAME.need(w); const o=[]; for(let s=1;s<=n;s++){ GAME.snap({b:w,seed:s}); const S=GAME.cur; const k={}; for(const l of S.lanes) k[l.kind+(l.type?':'+l.type:'')]=1; o.push(s+' '+Object.keys(k).filter(q=>!/ground|bridge/.test(q)).join(' ')); } return o.join('\\n'); }",[sys.argv[1],int(sys.argv[2])])); b.close()
