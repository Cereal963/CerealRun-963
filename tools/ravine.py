import sys,time; from shot import *
# ravine.py [levels] [crossings]: the ravine in The Drowned Wood. Exactly one in every level, always a way over, every jump possible for the real player, both ways to die. Exits with 1 if not
n=int(sys.argv[1]) if len(sys.argv)>1 else 240; c=int(sys.argv[2]) if len(sys.argv)>2 else 20; D=[0,.3,.6,.9,1.2,1.5,1.8,2.1,2.2]; bad=0; t0=time.time()
def say(ok,*a):
    global bad; bad|=not ok; print('  ' if ok else '  WRONG:',*a,flush=True)
with sync_playwright() as p:
    b,pg=open_page(p,320,180); pg.wait_for_function('window.READY',timeout=280000); pg.evaluate("GAME.snap({b:'jungle',seed:1})"); pg.add_script_tag(content=open(HERE+'/ravine.js').read()); pg.evaluate("RAVINE().then(()=>1)")
    r=pg.evaluate("([n,D])=>{ const o=[]; for(let s=1;s<=n;s++) for(const d of D){ const q=RV.plan(s,d); o.push([s,d,q.bad,q.at,q.n,q.long]); } return o; }",[n,D]); w=[x for x in r if x[2]]; print('ONE IN EVERY LEVEL'); say(not w,f'{len(r)} levels planned, {len(w)} without exactly one good ravine',w[:4]); print('   starts at lane',min(x[3] for x in r),'to',max(x[3] for x in r),f'of {min(x[5] for x in r)}-{max(x[5] for x in r)} | width in lanes:',{k:sum(x[4]==k for x in r) for k in(4,5,6)})
    print('A WAY OVER, BY DIFFICULTY'); J=dict(tries=0,made=0,far=0,bad=[]); X=[]; E=dict(eaten=0,early=0,other=[],mouth=0,mouths=0); soon=99; fell=set()
    for d in D:
        W=[]; m=n//len(D)+1 if d not in(0,1.8) else max(c,n//len(D)+1)
        for s in range(1,m+1):
            pg.evaluate("([s,d])=>RV.open(s,d)",[s,d]); q=pg.evaluate("()=>RV.ways()"); q['laser']=pg.evaluate("t=>RV.laser(t)",q['run']); q['worst']=pg.evaluate("t=>RV.laser(t)",q['time']); W.append(q)
            if s<=6 or (d in(0,1.8) and s<=c):
                j=pg.evaluate("()=>RV.jumps()"); J['tries']+=j['tries']; J['made']+=j['made']; J['far']=max(J['far'],j['far']); J['bad']+=[[s,d]+x for x in j['bad']]
            if d in(0,1.8) and s<=c:
                X+=[(s,d,pg.evaluate("t=>RV.cross(t)",20+k*1.37)) for k in range(3)]
            if s<=6:
                e=pg.evaluate("()=>RV.deaths()"); [E.__setitem__(k,E[k]+e[k]) for k in('eaten','early','other','mouth','mouths')]; soon=min(soon,e['soonest']); fell.add(e['fell'])
            pg.evaluate("()=>RV.close()")
        f=lambda k,g: g(x[k] for x in W); say(not f('none',sum) and f('far',max)<2.95 and f('warn',min)>=.9 and f('laser',min)>3,f"d {d}: {len(W)} ravines built, {f('none',sum)} moments without a way over | pads {f('pads',min)}-{f('pads',max)}, {min(x['R'][0] for x in W)*2:.1f}-{max(x['R'][1] for x in W)*2:.1f} m wide, gaps {f('near',min):.2f}-{f('far',max):.2f} m | safe {f('safe',min):.2f} s, warning {f('warn',min):.2f} s | longest wait {f('wait',max):.1f} s, slowest way over {f('run',max):.1f} s | laser still {f('laser',min):.0f} m behind if he first waits a whole turn, {f('worst',min):.0f} if he then has to wait again")
    print('THE REAL PLAYER'); say(J['made']==J['tries'],f"{J['made']} of {J['tries']} jumps made, gaps up to {J['far']:.2f} m",J['bad'][:5]); k=[x for x in X if x[2]['dead']]; say(not k,f"{len(X)-len(k)} of {len(X)} crossings survived ({c} levels, easy and hard), {min(x[2].get('t',99) for x in X):.1f}-{max(x[2].get('t',0) for x in X):.1f} s",k[:4])
    print('DYING THERE'); say(E['eaten'] and not E['other'] and not E['early'],f"stayed on a pad: swallowed {E['eaten']} times, never sooner than {soon:.2f} s after the warning began",E['other'][:5]); say(E['mouth']==E['mouths'],f"jumped into a shut one: swallowed {E['mouth']} of {E['mouths']}"); say(fell=={'fell'},'stepped off the ledge:',fell)
    b.close()
print('OK' if not bad else 'NOT OK',round(time.time()-t0),'s'); sys.exit(1 if bad else 0)
