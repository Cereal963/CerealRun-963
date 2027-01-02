import sys,time; from collections import Counter; from shot import *
# crossings.py [levels] [seeds] [worlds] [tries] [who]: the two long crossings of every level. levels: how many are only planned, in each world; seeds: how many are built and crossed, at the lowest, a middle and the highest difficulty. Exits with 1 if anything is wrong
ALL='jungle desert ocean space heaven sunken loom grid'.split()
n=int(sys.argv[1]) if len(sys.argv)>1 else 200; c=int(sys.argv[2]) if len(sys.argv)>2 else 4; W=sys.argv[3].split(',') if len(sys.argv)>3 and sys.argv[3]!='all' else ALL; m=int(sys.argv[4]) if len(sys.argv)>4 else 6
# three players. see: seconds before what they see reaches their thumbs; aim: how far off they are, in metres; time: and in seconds; calm: how likely they are to wait for the platform they can trust
WHO={'average':dict(n=1,see=.27,aim=.38,time=.10,calm=1.0),'slow':dict(n=2,see=.45,aim=.55,time=.17,calm=1.6),'good':dict(n=3,see=.18,aim=.22,time=.05,calm=.5)}; who=sys.argv[5].split(',') if len(sys.argv)>5 else list(WHO)
D=[0,.3,.6,.9,1.2,1.5,1.8,2.1,2.2]; bad=0; t0=time.time()
def say(ok,*a):
    global bad; bad|=not ok; print('  ' if ok else '  WRONG:',*a,flush=True)
with sync_playwright() as p:
    b,pg=open_page(p,320,180); pg.wait_for_function('window.READY',timeout=280000); pg.add_script_tag(content=open(HERE+'/crossings.js').read()); pg.evaluate("GAME.render=()=>{}; CROSS().then(()=>1)")
    for w in W:
        print(w.upper()); pg.evaluate("b=>GAME.need(b).then(()=>{ GAME.snap({b,seed:1}); return 1; })",w)
        r=pg.evaluate("([b,n,D])=>{ const o=[]; for(let s=1;s<=n;s++){ const d=D[s%D.length], q=CR.plan(b,s*17+3,d); o.push([s,d,q.bad,q.n,q.great,q.medium,q.apart]); } return o; }",[w,n,D]); x=[q for q in r if q[2]]
        say(not x,f'{len(r)} levels planned: {len(x)} without exactly one good great and one good medium crossing, or with anything else changed',x[:3]); print('     lanes, by difficulty:',', '.join(f'{d}: {min(q[3] for q in r if q[1]==d)}-{max(q[3] for q in r if q[1]==d)}' for d in sorted({q[1] for q in r})),f'| great one starts at lane {min(q[4] for q in r if not q[2])}-{max(q[4] for q in r if not q[2])}, medium at {min(q[5] for q in r if not q[2])}-{max(q[5] for q in r if not q[2])}, at least {min(q[6] for q in r if not q[2])} lanes between')
        if not c: continue
        for d in (0,1.1,2.2):
            G={t:dict(ways=[],seen=[],**{k:[] for k in who}) for t in('great','medium')}
            for s in range(1,c+1):
                pg.evaluate("([b,s,d])=>CR.open(b,s,d)",[w,s*131+5,d])
                for t,g in G.items():
                    g['ways'].append(pg.evaluate("t=>CR.ways(t)",t)); g['seen'].append(pg.evaluate("t=>CR.seen(t)",t))
                    for k in who: g[k]+=pg.evaluate("([t,w,n,s])=>{ const o=[]; for(let i=0;i<n;i++) o.push(CR.player(t,w,40+s*3.7+i*7.31,{laser:20})); return o; }",[t,WHO[k],m,s])
            for t,g in G.items():
                f=lambda k,h: h(x[k] for x in g['ways']); un=sum((x['unseen'] for x in g['seen']),[]); gh=sum((x['ghosts'] for x in g['seen']),[]); waits=max(x['wait'][0] for x in g['ways']); P=[q for k in who for q in g[k]]; caught=sum(q.get('dead')=='laser' for q in P)
                say(not f('none',sum) and not f('lost',sum) and waits<3 and not un and not gh and not caught,f"d {d} {t:6}: {f('none',sum)} of {f('n',sum)} moments without a way over, slowest {f('slowest',max):.1f} s | longest wait {waits:.1f} s, 99 of 100 under {f('w99',max):.1f} s | rows with two kinds {f('two',min)} of {g['ways'][0]['rows']} | {sum(x['looked'] for x in g['seen'])} platforms looked at, {len(un)} unseen, {len(gh)} that only look solid | got across: "+', '.join(f"{k} {100*sum(q['ok'] for q in g[k])/len(g[k]):.0f}%" for k in who)+f" of {len(g[who[0]])} | caught by the laser {caught}, never nearer than {min(q['minGap'] for q in P):.0f} m",(un+gh)[:3])
        pg.evaluate("()=>CR.close()")
    b.close()
print('OK' if not bad else 'NOT OK',round(time.time()-t0),'s'); sys.exit(1 if bad else 0)
