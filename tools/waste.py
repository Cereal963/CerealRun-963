import sys,json; from shot import *
# waste.py 50 [d] [v] [high|med|low] [-v]: The Bone Waste on that many levels. Who is on the ribs and how high, feet, bellies and kinks, who comes near whom while somebody runs past at v metres a second, whether there is always a centipede in view, and a skull for every dart. -v prints every number, and [3,8] in place of 50 picks the levels. Ends with OK or NOT OK
A=[x for x in sys.argv[1:] if x!='-v']; full='-v' in sys.argv; A+=['50','0','6.5','high'][len(A):]; sel=json.loads(A[0]) if A[0][0]=='[' else list(range(1,int(A[0])+1)); d,v,tier=float(A[1]),float(A[2]),A[3]
with sync_playwright() as p:
    b,pg=open_page(p,480,270); pg.wait_for_function('window.READY',timeout=280000); pg.evaluate("async t=>{ GAME.setTier(t); await GAME.need('desert'); GAME.render=()=>{}; }",tier); pg.add_script_tag(content=open(HERE+'/waste.js').read()); R=[]
    for s in sel:
        r=pg.evaluate("a=>WASTE(...a)",[s,1,d,v]); R+=r
        for q in r: print(json.dumps({k:x for k,x in q.items() if k!='bad'}) if full else q['seed'],[q['bad'],q['at']] if q['bad'] else 'ok',flush=True)
    b.close()
n=lambda k:[q[k] for q in R]; cnt=lambda k:{x:n(k).count(x) for x in sorted(set(n(k)))}
print('climbers',cnt('n'),'| scorpions on the ribs',cnt('perch'),'| in the sand',cnt('sand'),'| dart lanes',sum(n('darts')))
print('closest: each other',min(n('gap')),'scorpion',min(n('scorp')),'floating giant',min(n('giant')),'lifted front to a rib',min(n('bone')),'| lowest over the path',min(n('lowest')),'| worst foot',max(n('foot')),'worst belly',min(n('belly')),'tightest bend',min(n('bend')),'| out of view',sum(n('bare')),'of',sum(n('seen')))
print('OK' if not any(n('bad')) else 'NOT OK')
