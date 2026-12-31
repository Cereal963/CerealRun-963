import sys; from vol import *; from figures import hand, weather
R=np.random.default_rng
def ridged(V,size,seed,aniso=(1,1,1)): return 1-np.abs(V.noise(size,seed,aniso))*1.6
def skull():
    V=Vol([-29,-7,-44],[29,54,18],.30); r=R(3)
    V.ell((0,28,-18),(16.5,12.5,20),k=0); V.ell((0,22.5,-3),(14.5,8.5,15),k=7); V.ell((0,18.8,8.6),(11.2,5.6,6.2),k=5); V.ell((0,20,-22),(19,9,14),k=6)
    for s in(-1,1):
        V.tube(spline([(s*2.5,32,5),(s*8,32.6,1),(s*14.5,30,-5),(s*18.5,25,-14)],14),np.linspace(1.6,2.7,14),2.4)
        V.tube(spline([(s*12.5,18.5,3),(s*19.5,17.5,-4),(s*21.5,17,-13),(s*17,19,-24)],16),[2.0]*4+[1.5]*8+[2.2]*4,1.6)
        V.tube(spline([(s*4,23,12.5),(s*6.4,26,7),(s*8,30,1)],10),[1.0]*10,1.6)
        for a,b,c,q in(((s*7,38,-14),(s*15,49,-24),(s*19,50,-40),3.2),((s*12.5,34,-18),(s*23,40,-27),(s*26.5,37,-40),2.5),((s*15.5,28,-22),(s*25,28,-31),(s*27,22,-40),1.9)): P=spline([a,b,c],16); V.tube(P,np.linspace(q,.25,16)*(1+.10*np.sin(np.arange(16)*1.9)),1.8)
    V.ell((0,7.5,0),(11.8,9.6,30),k=2.5,op=1); V.ell((0,9,-34),(9,9,14),k=2,op=1)
    for s in(-1,1):
        V.ell((s*11.8,25.6,-3.2),(4.8,4.1,7.2),rot(0,s*.5),1.6,1); V.ell((s*5.4,28.3,4.2),(2.3,2.0,4.6),rot(-.2,s*.25),1.0,1); V.ell((s*16.8,22.4,-10.5),(2.6,2.3,4.6),rot(0,s*.9),1.0,1); V.ell((s*1.75,21.8,13.5),(1.35,3.4,5.5),rot(-.3,0,s*-.18),.7,1); V.ell((s*17.5,22,-19),(3.2,4,3.5),k=1.4,op=1)
        V.tube(spline([(s*19,16,-22),(s*18.4,6,-14),(s*16,-1,-3),(s*11.5,-4,10),(s*5,-6.5,15)],22),np.linspace(3.4,2.8,22),2.2)
    for i in range(9): V.ell((0,40-abs(i-3)*.9-(i>5)*1.4,-8-i*3.4),(1.0,1.9-i*.1,1.5),rot(-.4),1.4)
    n1=V.noise(7,5); crack=np.abs(V.noise(5.5,9,(1,1.7,1))+.35*V.noise(1.6,12)); V.F+=n1*.30+V.fbm(2.2,15,3)*.17; V.F+=np.clip(.075-crack,0,1)*9*np.clip(1-np.abs(V.F)/1.6,0,1); V.F+=np.clip(V.noise(.95,31)-1.35,0,1)*.42
    n=15
    for i in range(n): # upper teeth
        a=(i/(n-1)-.5)*2.75; x,z=12.0*math.sin(a),3.5+9.8*math.cos(a); L=r.uniform(5.6,8.6)*(1.32 if i in(3,11) else 1)*(.86 if abs(i-7)<2 else 1); b=1.55 if i in(3,11) else 1.18; V.tube(spline([(x,16.2,z),(x*1.03,14.6-L*.45,z+.6),(x*.97,14.6-L,z-.5)],8),b*np.linspace(1,0,8)**.62+.05,.45)
    for s in(-1,1):
        for i in range(7): t=i/6; x,z=s*(16.6-5.4*t**1.6),-6+16*t; L=r.uniform(6,9.5)*(1-.30*t); V.tube(spline([(x,-1.5-1.5*t,z),(x*1.05,1+L*.5,z),(x*.98,.5+L,z-.6)],8),1.5*np.linspace(1,0,8)**.62+.05,.6)
    V.F+=V.noise(.8,77)*.03
    V.bake('skull',34000,6)
def ribs():
    V=Vol([-2,-6,-3.4],[28,41,3.4],.17); P=spline([(0,37,0),(7,38.6,.3),(17,35,.8),(24,25,1.0),(24.5,12,.4),(20.5,1,-.6),(18.5,-6,-.8)],40); V.tube(P,np.interp(np.linspace(0,1,40),[0,.05,.2,.5,.85,1],[2.3,1.8,1.35,1.5,1.15,.95]),.6)
    V.tube(P+[.35,.35,0],np.linspace(.9,.5,40),.8); V.F+=V.fbm(3,3,3)*.12; c=np.abs(V.noise(3.2,8,(1,1,1.5))); V.F+=np.clip(.06-c,0,1)*4*np.clip(1-np.abs(V.F)/.7,0,1); V.F+=np.clip(V.noise(.7,31)-1.3,0,1)*.3; V.bake('rib',5200,4)
    V=Vol([-2,-6,-3.4],[28,41,3.4],.17); V.tube(P[:22],np.interp(np.linspace(0,1,22),[0,.1,.4,1],[2.3,1.8,1.35,1.4]),.6); V.ell(P[21]+[0.4,-.6,0],(2.4,1.5,2.4),rot(0,0,.6),.4,1); V.tube(P[29:],np.linspace(1.35,.95,11),.6); V.ell(P[29]+[0,.4,0],(2.2,1.3,2.2),rot(0,0,-.4),.4,1); V.F+=V.fbm(3,4,3)*.14; V.F+=np.clip(V.noise(.7,32)-1.2,0,1)*.35; V.bake('ribB',4200,4,keep=0)
    V=Vol([-9,-6,-4.6],[9,9.5,4.6],.13); V.cyl((0,0,0),(3.2,3.3),rot(math.pi/2),0,rd=.6); V.torus((0,0,2.9),(3.0,.62,1),k=.7); V.torus((0,0,-2.9),(3.0,.62,1),k=.7); V.cyl((0,3.9,0),(1.35,4.2),rot(math.pi/2),.3,1); V.tube(spline([(0,4.6,.6),(0,7,-.6),(0,8.6,-2.6)],8),np.linspace(1.5,.5,8),1.3); V.tube([(-2,3.2,0),(-2.4,5.2,0),(0,6,0),(2.4,5.2,0),(2,3.2,0)],[1.1,.9,1.1,.9,1.1],.9)
    for s in(-1,1): V.tube(spline([(s*2.4,1.6,0),(s*5.6,2.6,-.5),(s*7.8,1.8,-1.6)],8),np.linspace(1.35,.65,8),1.0)
    V.F+=V.fbm(1.6,5,3)*.10+np.clip(V.noise(.5,6)-1.2,0,1)*.25; V.bake('vert',5200,1.8)
def strands(V,P,rad,n,tw,seed,k,wob=.25,mn=.30,mx=.55): # rope of twisted roots following a path
    r=R(seed); P=np.asarray(P,float); rad=np.broadcast_to(rad,(len(P),)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); up=np.array([0,0,1.]) if abs(T[:,2]).mean()<.6 else np.array([0,1.,0]); A=np.cross(T,up); A/=np.linalg.norm(A,axis=1,keepdims=True); B=np.cross(T,A); t=np.linspace(0,1,len(P))
    for i in range(n):
        a=i/n*6.283+tw*t*6.283+r.uniform(-.3,.3)+wob*np.sin(t*r.uniform(5,12)+i); q=r.uniform(.55,.86); w=r.uniform(mn,mx); V.tube(P+(A*np.cos(a)[:,None]+B*np.sin(a)[:,None])*(rad*q)[:,None],rad*w*(1+.12*np.sin(t*21+i*2)),k)
def trunks():
    for vi,(nm,sd,R0) in enumerate((('trunkA',3,9.5),('trunkB',11,7.5))):
        V=Vol([-34,-7,-34],[34,150,34],.52); r=R(sd); lean=r.uniform(-6,6,2); t=np.linspace(0,1,40); P=np.stack([lean[0]*t**2+1.5*np.sin(t*5),-8+t*165,lean[1]*t**2+1.2*np.cos(t*4)],1); rad=R0*(1-.38*t)+2.5*np.exp(-t*14); V.tube(P,rad*.86,0); strands(V,P,rad,11,.55*(1 if vi else -1),sd,2.2,.3)
        for i in range(9): # buttress roots, forking as they run out
            a=i/9*6.283+r.uniform(-.25,.25); L=r.uniform(19,31); d=np.array([math.cos(a),0,math.sin(a)]); s=np.array([-d[2],0,d[0]])*r.uniform(-5,5); h0=r.uniform(16,34); Q=spline([d*R0*.75+[0,h0,0],d*R0*1.18+[0,h0*.42,0],d*(R0+L*.38)+s*.4+[0,3.2,0],d*(R0+L)+s+[0,-3.5,0]],18); V.tube(Q,np.linspace(2.9,1.1,18)*r.uniform(.8,1.15),2.6)
            e=Q[9]; V.tube(spline([e,e+d*6+s*-.6+[0,-1.6,0],e+d*13-s*1.5+[0,-7,0]],8),np.linspace(1.5,.6,8),1.4)
        for i in range(5): a=r.uniform(0,6.28); y=r.uniform(18,110); d=np.array([math.cos(a),0,math.sin(a)]); V.ell(d*R0*.95+[0,y,0],(3.0,r.uniform(3,6.5),3.0),k=1.6,op=1)
        for i in range(26): # shelf fungus, each as wide as a room
            a=r.uniform(0,6.28); y=r.uniform(9,95); d=np.array([math.cos(a),0,math.sin(a)]); rr=np.interp(y,P[:,1],rad); c=np.array([np.interp(y,P[:,1],P[:,0]),y,np.interp(y,P[:,1],P[:,2])]); 
            for j in range(r.integers(1,4)): w=r.uniform(1.8,4.6); V.ell(c+d*(rr+w*.15)+[r.uniform(-2,2),-j*r.uniform(1.8,3),r.uniform(-2,2)],(w,.62,w),k=.5)
        for i in range(7): # broken limbs
            a=r.uniform(0,6.28); y=r.uniform(50,140); d=np.array([math.cos(a),.35,math.sin(a)]); rr=np.interp(y,P[:,1],rad); c=np.array([np.interp(y,P[:,1],P[:,0]),y,np.interp(y,P[:,1],P[:,2])]); L=r.uniform(8,20); V.tube(spline([c,c+d*(rr+L*.5)+[0,2,0],c+d*(rr+L)+[r.uniform(-4,4),r.uniform(-3,7),r.uniform(-4,4)]],10),np.linspace(3.2,.7,10),2.2)
        V.F+=V.noise(6,sd+1,(1,3.4,1))*.42+np.abs(V.noise(2.3,sd+2,(1,4,1)))*.42; V.cut_below(-6.5); V.bake(nm,15000,9)
def arches():
    for nm,sd,A in(('archA',5,[(-37,-6,2),(-29,10,1),(-14,25,-2),(3,28,1),(18,22,2),(31,8,0),(38,-6,-2)]),('archB',9,[(-39,-6,-3),(-33,16,-1),(-20,33,2),(-3,31,1),(9,20,-2),(17,21,-1),(28,12,2),(35,-6,3)])):
        V=Vol([-45,-6,-13],[45,41,13],.30); r=R(sd); P=spline(A,54); t=np.linspace(0,1,54); rad=2.9+1.2*np.abs(t-.5)*2; V.tube(P,rad*.62,0); strands(V,P,rad,8,2.4,sd,1.0,.5,.26,.50)
        for i in range(30): u=r.uniform(.12,.88); p=P[int(u*53)]; L=r.uniform(3,15); q=r.uniform(-1.3,1.3,3); V.tube(spline([p+q*[1,0,1]-[0,1.5,0],p+q*[1.4,0,1.4]+[r.uniform(-1,1),-L*.5,0],p+q*[1.2,0,1.2]+[r.uniform(-1.5,1.5),-L,r.uniform(-1,1)]],9),np.linspace(.42,.07,9),.5)
        for e in(0,-1):
            for i in range(6): p=P[4 if e==0 else -5]; a=r.uniform(-1.2,1.2); d=np.array([(-1 if e==0 else 1)*math.cos(a),0,math.sin(a)]); V.tube(spline([p,p+d*5+[0,-4.5,0],p+d*r.uniform(7,11)*[1,0,1]+[0,-14,0]],8),np.linspace(1.6,.6,8),1.2)
        for i in range(12): u=r.uniform(.1,.9); p=P[int(u*53)]; w=r.uniform(.9,2.0); V.ell(p+[0,-1.0,r.choice([-1,1])*rad[int(u*53)]],(w,.30,w),k=.25)
        V.F+=V.noise(2.6,sd+1)*.18+np.abs(V.noise(1.0,sd+2,(2.4,1,1)))*.18; V.bake(nm,13000,4)
def rootgod():
    V=Vol([-168,-10,-78],[168,232,132],1.22); r=R(8); rg=lambda *a: r.uniform(*a)
    V.ell((0,140,-20),(58,45,44)); V.ell((0,92,-26),(66,58,44),k=26); V.ell((0,45,-30),(72,60,42),k=26); V.ell((-24,165,-16),(27,20,26),k=12); V.ell((28,160,-22),(30,21,25),k=12); V.ell((2,172,-24),(24,17,24),k=12)
    fold=np.abs(V.noise(22,3)+.4*V.noise(9,4)); x,y,z=V.ax(); V.F+=np.where(y>118,np.clip(.32-fold,0,1)*17*np.clip((y-118)/20,0,1),0).astype(np.float32)
    for i in range(78): # the curtain of roots
        a=rg(-2.0,2.0) if i<62 else rg(2.0,4.28); d=np.array([math.sin(a),0,math.cos(a)]); y0=rg(96,140); R0=np.interp(y0,[90,115,140],[58,58,52]); p=d*[R0,0,R0*.72]+[0,y0,-20]; o=rg(4,46); s=np.array([d[2],0,-d[0]])*rg(-16,16)
        free=abs(a)<.42; e=(p*[1,0,1]+d*o+s+[0,-12,0]) if not free else p+s*.4+[0,-rg(30,78),rg(4,14)]
        P=spline([p-d*8+[0,8,0],p+d*rg(3,9),(p+e)/2+d*rg(-2,12)+s*.3,e],20); w=rg(2.6,6.2) if not free else rg(1.2,2.4); V.tube(P,np.linspace(w,w*(.62 if not free else .2),20)*(1+.12*np.sin(np.arange(20)*1.3+i)),4.5)
    V.ell((0,96,26),(11,33,30),k=7,op=1)
    for i in range(22): s=r.choice([-1,1]); yy=rg(70,126); xx=s*11*math.sqrt(max(0,1-((yy-96)/34)**2)); V.tube(spline([(xx*1.25,yy+3,26),(xx*.62,yy-rg(2,8),34),(xx*.28,yy-rg(9,22),31)],8),np.linspace(2.0,.25,8),1.6)
    def br(p,d,l,w,n):
        q=p+d*l; V.tube(spline([p,p+d*l*.5+r.normal(0,l*.07,3),q],7),np.linspace(w,w*.68,7),2.0)
        if n:
            for _ in range(r.integers(2,4)): e=d+r.normal(0,.5,3)+[0,.16,0]; br(q,e/np.linalg.norm(e),l*rg(.6,.85),w*.64,n-1)
    for i in range(11): a=rg(0,6.28); d=np.array([math.cos(a)*.75,rg(.6,1.1),math.sin(a)*.5]); d/=np.linalg.norm(d); br(np.array([0,150,-20])+d*[42,24,32],d,rg(15,24),3.8,3)
    for s in(-1,1): # arms resting on the hills either side of the path
        A=spline([(s*50,112,-18),(s*96,120,8),(s*136,92,42),(s*128,50,78),(s*104,24,98)],40); t=np.linspace(0,1,40); rad=np.interp(t,[0,.3,.6,1],[19,14.5,12,9]); V.tube(A,rad*.7,14); strands(V,A,rad,8,.9*s,20+s,3.5,.5)
        d=np.array([-s*.62,-.30,.72]); d/=np.linalg.norm(d); n=np.array([-s*.10,-.93,-.35]); n-=d*np.dot(n,d); n/=np.linalg.norm(n); M=np.stack([np.cross(d,n),d,n],1); hand(V,M,(s*103,23,99),22,(.20,.40,.45,.40),.34,1.7,(.3,.5,.4),.18,.6,True,side=s)
        for i in range(12): p=A[int(rg(6,36))]; L=rg(10,34); V.tube(spline([p,p+[rg(-3,3),-L*.6,rg(-3,3)],p+[rg(-6,6),-L,rg(-4,4)]],8),np.linspace(2.4,.35,8),2.4)
    eyes=[]; G=lambda p: float(ndi.map_coordinates(V.F,((np.array(p)-V.lo)/V.h).reshape(3,1),order=1,mode='nearest')[0]); F0=V.F
    for (ex,ey,er) in [(-24,121,8.6),(25,117,9.4),(-41,103,5.2),(43,99,4.6),(-19,142,5.0),(16,144,6.0),(0,135,3.6),(-34,133,3.4),(37,133,3.8),(-29,88,3.6),(30,82,4.2),(-47,122,2.8),(5,157,3.0),(-9,160,2.4),(51,117,2.6),(-22,72,2.6)]:
        z=125.; 
        while z>-60 and G((ex,ey,z))>.6: z-=max(.6,.6*G((ex,ey,z))) if G((ex,ey,z))<900 else 1.2
        c=np.array([ex,ey,z]); g=np.array([G(c+np.eye(3)[i]*5)-G(c-np.eye(3)[i]*5) for i in range(3)]); g/=np.linalg.norm(g)+1e-9; g=g*.5+[0,-.10,.9]; g/=np.linalg.norm(g); eyes.append((c,g,er))
    for c,g,er in eyes:
        M=np.stack([np.cross([0,1,0],g)/np.linalg.norm(np.cross([0,1,0],g)),np.cross(g,np.cross([0,1,0],g))/np.linalg.norm(np.cross([0,1,0],g)),g],1); V.ell(c-g*er*.3,(er*1.28,er*1.02,er*1.1),M,er*.55); V.ell(c+g*er*.62,(er*1.0,er*.72,er*1.05),M,er*.16,1); V.tube([c+M@np.array([er*1.12*math.cos(a),er*.80*math.sin(a),er*.42]) for a in np.linspace(0,6.283,22)],er*.17,er*.18)
    V.F+=V.noise(9,31,(1,2.6,1))*.75+np.abs(V.noise(4,32,(1,3,1)))*.8; V.cut_below(-9); V.bake('rootgod',46000,22); json.dump([[*map(lambda v:round(float(v),2),(*(c+g*er*.12),*g)),er] for c,g,er in eyes],open(OUT+'rootgod_eyes.json','w'))
def gate():
    V=Vol([-21,-3,-8],[21,52,8],.19); r=R(4)
    V.box((0,18,0),(17.6,21,4.2),rd=.3); V.prim(1,(0,38.6,0),(10.6,10.6,3.7),rot(0,0,math.pi/4),.4,0,.3)
    for s in(-1,1):
        V.box((s*14.6,16,0),(4.3,19,5.6),k=.2,rd=.3); V.box((s*14.6,-.2,0),(5.6,2.6,7.2),k=.1,rd=.3); V.box((s*14.6,3.4,0),(5.0,1.2,6.4),k=.1,rd=.3); V.box((s*14.6,35.6,0),(4.9,.9,6.2),k=.1,rd=.3)
        for q in range(4): V.prim(1,(s*14.6,37.6+q*2.5,0),(3.2-q*.75,1.7,3.6-q*.8),rot(0,.78 if q%2 else 0),.2,0,.2)
        V.tube([(s*14.6,45,0),(s*14.6,51,0)],[.9,.12],.4)
        for zz in(-5.6,5.6):
            for xx in(-3.4,0,3.4): V.cyl((s*14.6+xx,18,zz),(.62,15.5),k=.12); V.ell((s*14.6+xx,33.6,zz),(1.0,.8,1.0),k=.25); V.ell((s*14.6+xx,5.2,zz),(.95,.6,.95),k=.25)
    for i,(w,d) in enumerate(((13.6,5.2),(12.5,4.6),(11.5,3.9))): V.gothic((0,-3,0),(w,24,d),k=.12); V.gothic((0,-3,0),(w-.62,24,d+2),k=.12,op=1); V.gothic((0,-3,0),(w-.6,24,d-.85),k=.05)
    V.gothic((0,-6,0),(10.6,27,12),k=.10,op=1)
    for z0 in(-4.75,4.75):
        for i in range(27): # bosses along the arch
            a=i/26*2-1; yy=21+15.5*(1-abs(a)**1.55); xx=12.05*np.sign(a)*min(1,abs(a)**.62); V.ell((xx,yy,z0),(.52,.52,.52),k=.12)
        V.ell((0,43.4,z0*.86),(3.6,2.3,1.5),k=.5); V.ell((0,43.4,z0*1.1),(2.7,1.35,1.5),k=.15,op=1); V.ell((0,43.4,z0*.86),(1.5,1.4,1.3),k=.1); V.tube([(3.3*math.cos(a),43.4+1.95*math.sin(a),z0*1.02) for a in np.linspace(0,6.28,24)],.32,.2)
    n=V.noise(6,3); V.F+=V.fbm(1.7,7,3)*.075; blk=np.abs(V.noise(3.4,17)); V.F+=np.clip(.05-blk,0,1)*5*np.clip(1-np.abs(V.F)/.7,0,1); V.F=np.maximum(V.F,(n-1.75)*1.3*np.clip(1-np.abs(V.F)/1.5,0,1)+V.F); V.bake('gate',32000,4.5)
def spires():
    for nm,sd in(('spireA',4),('spireB',12)):
        V=Vol([-17,-12,-17],[17,104,17],.33); r=R(sd); x,y,z=V.ax(); H=r.uniform(86,96); tw=r.uniform(.017,.023)*r.choice([-1,1]); lx,lz=r.uniform(.07,.15)*r.choice([-1,1]),r.uniform(-.10,.10)
        a=y*tw; X=(x-lx*y)*np.cos(a)+(z-lz*y)*np.sin(a); Z=-(x-lx*y)*np.sin(a)+(z-lz*y)*np.cos(a); step=np.floor(y/19); w=10.6*(1-np.clip(y,0,200)/(H*1.28))+.9*np.sin(step*2.4+sd); w2=w*(.72+.12*np.sin(step*1.7)); d=np.maximum(np.maximum(np.abs(X)-w,np.abs(Z)-w2),(np.abs(X)+np.abs(Z)*1.25)-(w+w2)*.93); led=np.abs((y/19)%1-.5)*19; d=np.minimum(d,np.maximum(np.maximum(np.abs(X)-w-.95,np.abs(Z)-w2-.95),led*-1+8.15)) ; d=np.maximum(d,y-H-3*np.sin(x*.5)-2.5*np.cos(z*.7)); 
        win=np.maximum(np.maximum(np.abs(((X/3.5+.5)%1)-.5)*3.5-.62,np.abs(((y/6.75)%1)-.5)*6.75-1.75),0); face=np.maximum(np.abs(X)-w+1.3,np.abs(Z)-w2+1.3); hole=np.where((y>6)&(V.noise(9,sd+4)>-.35),np.maximum(np.maximum(np.abs(((X/3.5+.5)%1)-.5)*3.5-.62,np.abs(((y/6.75)%1)-.5)*6.75-1.75),-face),9.); d=np.maximum(d,-np.where(np.abs(Z)>w2-1.6,hole,9.)); V.F=np.minimum(V.F,d*.8).astype(np.float32)
        for i in range(7): t=i/6; aa=r.uniform(0,6.28); yy=8+t*70; V.prim(1,(lx*yy+math.cos(aa)*9*(1-t*.6),yy,lz*yy+math.sin(aa)*9*(1-t*.6)),(r.uniform(1.4,3.2),r.uniform(3,9),r.uniform(1.4,3)),rot(r.uniform(-.2,.2),r.uniform(0,3),r.uniform(-.25,.25)),.3,0,.2)
        V.F+=V.noise(8,sd+1)*.22+V.fbm(2.4,sd+2,3)*.14; c=np.abs(V.noise(5,sd+7)); V.F+=np.clip(.05-c,0,1)*6*np.clip(1-np.abs(V.F)/1.2,0,1); V.bake(nm,13000,7)
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
