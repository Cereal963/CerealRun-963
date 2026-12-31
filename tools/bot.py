import sys,time,json; from shot import *
# bot.py seeds biomes [d]
seeds=[int(x) for x in sys.argv[1].split(',')]; bs=sys.argv[2].split(','); d=float(sys.argv[3]) if len(sys.argv)>3 else 0
with sync_playwright() as p:
    b,pg=open_page(p,320,180); pg.wait_for_function('window.READY',timeout=280000); pg.evaluate("import('/src/fx.js').then(m=>{window.FX=m.fx})"); pg.wait_for_timeout(300); pg.add_script_tag(content=open(HERE+'/bot.js').read())
    for bi in bs:
        for s in seeds:
            t=time.time(); 
            try: r=pg.evaluate("async o=>{ await GAME.need(o.b); GAME.snap(o); GAME.laser.on=true; return BOT(o); }",dict(b=bi,seed=s,d=d,time=110)); r=json.loads(r); print(bi,s,'DONE' if r['done'] else 'no',r['t'],'s',r['m'],'m',r['mps'],'m/s gap',r['minGap'],'deaths',r['deaths'],r['log'],round(time.time()-t),'s real',flush=True)
            except Exception as e: print(bi,s,'ERR',str(e)[:700],flush=True)
    b.close()
