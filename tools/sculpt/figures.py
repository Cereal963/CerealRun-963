import sys; from vol import *
def drape(V,cy,H,sec,folds,seed,k=.1,amp=.09,tilt=0.):
    # robe: stacked elliptical sections (y, cx, cz, rx, rz) with deep hanging folds
    x,y,z=V.ax(); s=np.array(sec,float); f=lambda i: np.interp(y,s[:,0],ndi.gaussian_filter1d(s[:,i],0.01)).astype(np.float32) if 0 else np.interp(y.ravel(),s[:,0],s[:,i]).reshape(y.shape).astype(np.float32)
    sm=lambda a: ndi.gaussian_filter1d(a,H/V.h*.035,axis=1,mode='nearest'); cx,cz,rx,rz=[sm(f(i)) for i in(1,2,3,4)]
    th=np.arctan2((x-cx)/rx,(z-cz)/rz); r=np.random.default_rng(seed); w=0
    for n,a in folds: ph=r.uniform(0,6.28); u=np.sin(th*n+ph+.35*np.sin(y*1.7/H*10+n)+.5*np.sin(th*2+ph)); w=w+a*(1-np.abs(u)**.8*1.6)
    low=np.clip((s[-1,0]-y)/(s[-1,0]-s[0,0]),0,1)**.7; R=np.sqrt(((x-cx)/rx)**2+((z-cz)/rz)**2); d=(R-1-amp*w*low)*np.minimum(rx,rz)*.72; d=np.maximum(d,y-s[-1,0]); d=np.maximum(d,s[0,0]-y)
    h=np.maximum(k-np.abs(V.F-d),0)/k; V.F=(np.minimum(V.F,d)-h*h*k*.25).astype(np.float32)
def hood(V,c,s,bow=.35,peak=.55,k=.12):
    # deep cowl around an empty face, opening toward +z and down
    M=rot(bow); c=np.array(c,float); P=lambda x,y,z: c+M@(np.array([x,y,z],float)*s)
    V.ell(P(0,0,-.10),np.array([.86,1.10,1.02])*s,M,k*s); V.tube([P(0,.75,-.25),P(0,1.12,-.55),P(0,1.25,-.95-peak*.4),P(0,1.12,-1.25-peak)],np.array([.62,.46,.28,.10])*s,.35*s)
    V.ell(P(0,-.72,-.10),np.array([1.05,.75,.98])*s,M,.35*s)
    rim=[P(.66*math.sin(a),.98*math.cos(a)-.06,.66-.16*math.cos(a)) for a in np.linspace(-2.5,2.5,30)]; V.tube(rim,.115*s,.16*s)
    for q,w in ((.86,.045),(1.0,.04)): V.tube([P(q*.80*math.sin(a),q*1.06*math.cos(a)-.04,.36-.2*math.cos(a)-(q-.86)*2.2) for a in np.linspace(-2.2,2.2,30)],w*s,.12*s)
    V.ell(P(0,-.10,.52),np.array([.56,.88,.86])*s,M,.10*s,1); V.ell(P(0,-.02,.12),np.array([.50,.76,.62])*s,M,.10*s,1); return P
def sleeve(V,A,B,Cc,s,seed,flare=.62,k=.25):
    A,B,Cc=[np.array(p,float) for p in(A,B,Cc)]; P,R=spline([A,B,Cc],14,[.42*s,.40*s,flare*s]); V.tube(P,R,k*s)
    d=(Cc-B)/np.linalg.norm(Cc-B); r=np.random.default_rng(seed) # hanging cloth under the forearm, then hollow the cuff
    for q in np.linspace(.35,1,7): p=B+(Cc-B)*q; l=(.4+1.5*q*q)*s; V.tube([p,p+np.array([r.uniform(-.06,.06)*s,-l*.6,0]),p+np.array([r.uniform(-.12,.12)*s,-l,r.uniform(-.1,.1)*s])],[.30*s,.17*s,.05*s],.22*s)
    V.tube([Cc-d*.35*s,Cc+d*.5*s],[flare*.62*s,flare*.80*s],.08*s,1)
def weather(V,seed,a=.03,b=.012,ch=.0): # erosion, pitting, chips
    V.F+=V.fbm(V.size.max()*.045,seed,3)*a+np.abs(V.noise(V.size.max()*.012,seed+5))*b
    if ch: n=V.noise(V.size.max()*.05,seed+9); V.F=np.maximum(V.F,(n-2.0)*ch*4*np.clip(1-np.abs(V.F)/ch,0,1)+V.F)

def mourner(name='mourner',faces=20000):  # stone sentinel leaning on a greatsword; 10 units tall
    V=Vol([-3.4,-.2,-3.2],[3.4,11.2,3.6],.036); H=10
    drape(V,0,H,[(0,0,0,2.55,2.2),(1.2,0,0,2.25,1.95),(3.6,0,.02,1.72,1.45),(5.6,0,.06,1.50,1.18),(7.0,0,.10,1.62,1.10),(7.9,0,.12,1.38,.98),(8.5,0,.16,.75,.72)],[(7,.8),(11,.55),(17,.28)],3,amp=.10)
    V.tube([(-1.35,7.55,.05),(0,7.95,.05),(1.35,7.55,.05)],[.52,.62,.52],.5); hood(V,(0,8.95,.55),.92,.42)
    for sd in(-1,1): sleeve(V,(sd*1.45,7.4,.15),(sd*1.72,5.9,1.0),(sd*.42,5.35,2.0),1.0,5+sd,.50)
    for sd in(-1,1): hand(V,rot(-1.9,0,sd*.75)@np.diag([1,1,1]),(sd*.36,5.35,2.0),.62,(1.0,1.1,.7,.4),.02,1.0,(.6,.8,.5),.08,.4,False,side=sd)
    V.box((0,5.55,2.42),(1.30,.13,.15),k=.05,rd=.06); V.tube([(0,5.5,2.42),(0,6.45,2.42)],[.13,.12],.03); V.ell((0,6.62,2.42),(.22,.22,.22),k=.05); V.box((0,2.9,2.42),(.30,2.75,.085),k=.03,rd=.05); V.box((0,3.3,2.42),(.07,2.0,.13),k=.03,op=1)
    V.box((0,.12,.25),(2.9,.32,2.95),k=.02,rd=.08); weather(V,11,.012,.010); return V.bake(name,faces,1.6)
def choir(name,pose,faces=11000,seed=0): # drowned colossi: tall, thin, crowned with coral; 10 units tall
    V=Vol([-4.6,-.3,-3.0],[4.6,14.6,4.4],.048); H=10; r=np.random.default_rng(seed+40)
    drape(V,0,H,[(-.3,0,-.1,2.35,1.9),(2,0,-.05,1.85,1.5),(4.5,0,0,1.42,1.10),(6.8,0,.10,1.22,.88),(8.3,0,.22,1.30,.84),(9.0,0,.34,1.02,.76),(9.5,0,.45,.5,.55)],[(5,.8),(9,.6),(15,.35)],seed+3,amp=.13)
    V.tube([(-1.15,8.65,.2),(0,9.0,.25),(1.15,8.65,.2)],[.40,.55,.40],.5); P=hood(V,(0,10.15,.80),.98,.46 if pose!='reach' else .28,.9)
    for q in range(26): # kelp and torn cloth hanging from the arms and cowl
        a=r.uniform(-2.3,2.3); y=r.uniform(6.2,9.2); R0=1.25; p=np.array([math.sin(a)*R0,y,.2+math.cos(a)*R0*.75]); l=r.uniform(1.2,3.6); V.tube(spline([p,p+[r.uniform(-.12,.12),-l*.5,.12],p+[r.uniform(-.25,.25),-l,.05]],8),np.linspace(.11,.02,8),.14)
    for sd in(-1,1): # coral crown
        def br(p,d,l,rad,n):
            q=p+d*l; V.tube(spline([p,p+d*l*.5+r.normal(0,.06*l,3),q],6),np.linspace(rad,rad*.72,6),.10)
            if n: 
                for _ in range(2 if r.random()<.7 else 3): e=d+r.normal(0,.55,3)+[sd*.12,.30,0]; br(q,e/np.linalg.norm(e),l*r.uniform(.62,.86),rad*.70,n-1)
        d=np.array([sd*.62,.72,-.30]); br(P(sd*.42,.92,-.35),d/np.linalg.norm(d),1.15,.17,4)
    if pose=='down': J=[((sd*1.15,8.4,.2),(sd*1.75,6.0,.55),(sd*1.85,3.9,1.15)) for sd in(-1,1)]; HM=[(rot(math.pi-.25,0,0),(sd*1.87,3.7,1.2),sd) for sd in(-1,1)]
    elif pose=='reach': J=[((-1.15,8.4,.2),(-1.95,6.4,.9),(-1.75,4.6,1.7)),((1.15,8.4,.2),(2.45,8.1,1.7),(2.9,8.7,3.2))]; HM=[(rot(math.pi-.4,0,0),(-1.74,4.4,1.8),-1),(rot(1.05,.25,0),(2.95,8.8,3.35),1)]
    else: J=[((sd*1.15,8.4,.2),(sd*1.85,6.9,1.35),(sd*.62,8.2,2.25)) for sd in(-1,1)]; HM=[(rot(.35,math.pi,sd*.35),(sd*.55,8.35,2.35),-sd) for sd in(-1,1)]
    for i,j in enumerate(J): sleeve(V,*j,.86,seed+i,.62)
    for M,o,sd in HM: hand(V,M,o,.80,(.25,.35,.35,.3) if pose!='weep' else (.2,.3,.3,.2),.20,1.75,(.3,.3,.3),.08,.5,True,side=sd)
    weather(V,seed+21,.02,.012); return V.bake(name,faces,2.2)
def handm(name,pose,faces=13000): # colossal hands. ~10 units long
    if pose=='reach': V=Vol([-5.2,-2.6,-3.2],[5.6,9.6,4.8],.045); hand(V,rot(.12,.0,.08),(0,1.0,0),2.75,(.18,.42,.55,.5),.34,1.45,(.35,.55,.4),.14,.55,True,1.4)
    elif pose=='slam': V=Vol([-4.4,-14,-2.6],[5.4,8.6,3.4],.055); hand(V,rot(0,0,0),(0,0,0),2.6,(.10,.16,.20,.16),.30,1.4,(.25,.2,.2),.14,.5,True,5.0)
    else: V=Vol([-4.4,-9,-2.6],[5.2,7.2,5.6],.05); hand(V,rot(0,0,0),(0,0,0),2.7,(.55,.80,.65,.45),.26,1.45,(.4,.6,.5),.14,.5,True,3.2)
    n=V.fbm(1.1,5,3,aniso=(.7,2.2,.7)); V.F+=n*.045+np.abs(V.noise(.22,8,(1,2.4,1)))*.022; return V.bake(name,faces,1.6)
if __name__=='__main__':
    w=sys.argv[1:]
    if 'mourner' in w: mourner()
    if 'choir' in w: choir('choirA','down',seed=0); choir('choirB','reach',seed=7); choir('choirC','weep',seed=13)
    if 'hands' in w: handm('handReach','reach'); handm('handSlam','slam'); handm('handGrip','grip')
