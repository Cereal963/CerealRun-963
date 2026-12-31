import sys,json; from shot import *
# q.py world seed js
with sync_playwright() as p:
    b,pg=open_page(p,640,360); pg.wait_for_function('window.READY',timeout=280000)
    print(json.dumps(pg.evaluate("async ([b,seed,js])=>{ await GAME.need(b); GAME.snap({b,seed}); const S=GAME.cur; for(let i=0;i<20;i++) GAME.step(.03); GAME.render(); return await eval('(async()=>{'+js+'})()'); }",[sys.argv[1],int(sys.argv[2]),sys.argv[3]]),indent=0)[:4000]); b.close()
