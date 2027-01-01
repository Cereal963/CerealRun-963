import sys,time; from shot import *
# The limits: wood that does not hold, 10 cm. Holding beyond the wood, 16 cm, which is how far the game lets a heel hang over any edge
# logs.py 1-20 [landings per log]: does every log in The Drowned Wood hold you wherever there is wood to see, and nowhere else? Exits with 1 if not
a=sys.argv[1] if len(sys.argv)>1 else '1-20'; seeds=range(int(a.split('-')[0]),int(a.split('-')[-1])+1) if '-' in a else [int(x) for x in a.split(',')]; n=int(sys.argv[2]) if len(sys.argv)>2 else 12
S={}; R={'looks':0,'harmless':0,'tall':0}; P={}
with sync_playwright() as p:
    b,pg=open_page(p,320,180); pg.wait_for_function('window.READY',timeout=280000); pg.add_script_tag(content=open(HERE+'/logs.js').read())
    for s in seeds:
        t=time.time(); r=pg.evaluate("async o=>{ GAME.snap({b:'jungle',seed:o.seed,d:o.d}); return LOGS(o); }",dict(seed=s,n=n,d=(s%4)*.6))
        for k,v in r['sum'].items():
            e=S.setdefault(k,dict.fromkeys(v,0)); [e.__setitem__(q,max(e[q],v[q]) if q in('hole','far','off') else e[q]+v[q]) for q in v]
        for q in R: R[q]=max(R[q],r['roll'][q]) if q=='tall' else R[q]+r['roll'][q]
        for k,v in r['land'].items():
            e=P.setdefault(k,dict(tries=0,held=0,fell=0,at=[])); [e.__setitem__(q,e[q]+v[q]) for q in('tries','held','fell')]; e['at']+=[[s]+x for x in v['at']]
        print('seed',s,round(time.time()-t,1),'s',flush=True)
    b.close()
bad=0
print('\nWHAT YOU SEE AGAINST WHAT HOLDS YOU');
for k,e in sorted(S.items()):
    m=100*e['missing']/max(1,e['seen']); w=e['hole']>.101 or e['far']>.161; bad|=w; print(f"  {k:11} {e['pieces']:4} pieces | wood that does not hold: {m:5.2f}% (up to {e['hole']:.2f} m from anything that does) | holds where there is no wood: up to {e['far']:.2f} m out | height off by at most {e['off']:.2f} m {'  <-- WRONG' if w else ''}")
w=R['harmless']>0; bad|=w; print(f"  rolling     {R['looks']:4} looks  | seen but harmless: {R['harmless']} (standing up to {R['tall']:.2f} m out of the ground) {'  <-- WRONG' if w else ''}")
print('ARRIVING ON THEM')
for k,e in sorted(P.items()): w=e['fell']>0; bad|=w; print(f"  {k:14} {e['tries']:5} tries, {e['held']:5} held, {e['fell']:4} went through the wood {'  <-- WRONG '+str(e['at'][:3]) if w else ''}")
print('OK' if not bad else 'NOT OK'); sys.exit(1 if bad else 0)
