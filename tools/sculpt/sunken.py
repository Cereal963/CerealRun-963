# The Temple Below: a congregation, two kings, what lives between them, and the thing with the light.
import sys; from vol import *; from figures import hand, weather, drape, hood, sleeve
from heaven import cracks
R=np.random.default_rng
def skin(V,n,seed,lo=None,hi=None): # points on the surface that is there now, with their normals
    I=np.argwhere(np.abs(V.F)<V.h*.75); P=I*V.h+V.lo
    if lo is not None: P=P[((P>np.array(lo))&(P<np.array(hi))).all(1)]
    g=R(seed); P=P[g.integers(0,len(P),n)]; S=lambda p: ndi.map_coordinates(V.F,((p-V.lo)/V.h).T,order=1,mode='nearest'); e=V.h*1.5; N=np.stack([S(P+np.eye(3)[i]*e)-S(P-np.eye(3)[i]*e) for i in range(3)],1); return P,N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
def barn(V,n,seed,r=(.03,.08),lo=None,hi=None,k=.6): # barnacles, in colonies
    g=R(seed); P,N=skin(V,max(2,n//9),seed,lo,hi)
    for p,q in zip(P,N):
        for i in range(9):
            t=np.cross(q,g.normal(0,1,3)); s=g.uniform(*r); c=p+t*g.uniform(.4,3.4)*r[1]; V.tube([c-q*s*.7,c+q*s*g.uniform(.5,1.0)],[s*1.1,s*.62],s*k); V.ell(c+q*s*1.25,(s*.42,)*3,k=s*.15,op=1)
def branch(V,g,p,d,l,rad,n,up=(.0,.35,.0),wob=.42,taper=.70,k=.06,split=(2,3),flat=None):
    q=p+d*l; V.tube(spline([p,p+d*l*.5+g.normal(0,.07*l,3),q],6),np.linspace(rad,rad*taper,6),k)
    if n<=0: V.ell(q,(rad*taper*1.15,)*3,k=k*.5); return
    for _ in range(g.integers(split[0],split[1]+1)):
        e=d+g.normal(0,wob,3)+np.array(up)
        if flat is not None: e[2]=e[2]*flat
        branch(V,g,q,e/np.linalg.norm(e),l*g.uniform(.62,.90),rad*taper,n-1,up,wob,taper,k,split,flat)
def pface(V,c,s,M,open_=.5): # a plain worn face turned up to the light, mouth open
    P=lambda x,y,z: np.array(c)+M@(np.array([x,y,z],float)*s)
    V.ell(P(0,0,0),np.array([.80,1.05,.95])*s,M,.05*s); V.ell(P(0,-.45,.22),np.array([.56,.55,.62])*s,M,.25*s)
    V.tube([P(0,.18,.86),P(0,-.12,1.02)],[.075*s,.12*s],.10*s); V.tube(spline([P(-.62,.30,.66),P(-.25,.36,.90),P(.25,.36,.90),P(.62,.30,.66)],10),[.09*s]*10,.12*s)
    for q in(-1,1): V.ell(P(q*.31,.10,.86),np.array([.21,.15,.20])*s,M,.05*s,1); V.ell(P(q*.31,.08,.74),np.array([.15,.12,.15])*s,M,.01*s)
    V.ell(P(0,-.52,.80),np.array([.22,.20*open_*2+.02,.30])*s,M,.05*s,1); return P
def pilgA(): # stands with its hands together, looking up. 2.4 tall
    V=Vol([-.95,-.05,-.85],[.95,3.0,.95],.0150); g=R(3)
    drape(V,0,2,[(0,0,0,.52,.44),(.45,0,0,.42,.36),(1.05,0,0,.33,.25),(1.45,0,.02,.38,.24),(1.68,0,.02,.24,.18)],[(6,.8),(10,.55),(17,.3)],5,k=.04,amp=.12); V.tube([(-.28,1.56,0),(0,1.68,.02),(.28,1.56,0)],[.14,.17,.14],.09); V.tube([(0,1.62,.01),(0,1.86,-.02)],[.105,.095],.05); pface(V,(0,2.05,.02),.235,rot(-.62),.8)
    V.tube(spline([(.17,2.14,-.12),(.22,1.9,-.14),(.26,1.62,-.10)],8),[.07,.08,.09,.09,.09,.09,.09,.08],.07); V.tube(spline([(-.17,2.14,-.12),(-.22,1.9,-.14),(-.26,1.62,-.10)],8),[.07,.08,.09,.09,.09,.09,.09,.08],.07); V.ell((0,2.10,-.10),(.20,.20,.16),k=.08)
    for s in(-1,1): sleeve(V,(s*.31,1.52,.02),(s*.40,1.16,.22),(s*.10,1.28,.46),.24,3+s,.62,.05); hand(V,rot(0,-s*math.pi/2,0)@rot(-.10,0,0),(s*.025,1.32,.50),.175,(.05,.08,.06,.04),.03,1.25,(.12,.14,.10),.06,.3,False,side=s)
    for p,d in(((.22,1.66,-.04),(.45,.85,-.15)),((-.10,2.22,-.10),(-.25,1.,-.35)),((-.30,1.60,-.05),(-.7,.6,-.1))): branch(V,g,np.array(p),np.array(d)/np.linalg.norm(d),.20,.034,3,wob=.40,k=.02)
    cracks(V,.8,6,.035,.7,.04); weather(V,45,.004,.002); barn(V,130,8,(.016,.034),(-.9,.02,-.9),(.9,1.3,.9)); V.bake('pilgA',9000,.40)
def pilgB(): # on its knees with its arms held up. 2.5 to the fingertips
    V=Vol([-1.0,-.05,-1.15],[1.0,2.75,1.05],.0155); g=R(7)
    drape(V,0,1.4,[(0,0,-.05,.62,.70),(.25,0,-.05,.54,.60),(.55,0,-.02,.38,.36),(.95,0,.06,.33,.24),(1.18,0,.10,.22,.17)],[(6,.8),(10,.55),(17,.3)],9,k=.05,amp=.12); V.tube([(-.27,1.08,.08),(0,1.20,.10),(.27,1.08,.08)],[.135,.165,.135],.09); V.tube([(0,1.14,.10),(0,1.36,.06)],[.10,.09],.05); pface(V,(0,1.55,.08),.225,rot(-.80),1.); [V.tube(spline([(s*.12,1.72,-.02),(s*.24,1.50,-.10),(s*.28,1.18,-.08)],8),[.07,.09,.10,.10,.10,.10,.09,.08],.07) for s in(-1,1)]; V.ell((0,1.58,-.05),(.21,.22,.18),k=.08)
    for s in(-1,1): sleeve(V,(s*.29,1.06,.10),(s*.50,1.32,.30),(s*.40,1.72,.46),.23,13+s,.60,.05); hand(V,rot(.25,0,-s*.10),(s*.40,1.78,.49),.185,(.10,.16,.18,.14),.20,1.35,(.2,.2,.2),.06,.4,False,side=s)
    for p,d in(((-.26,1.14,-.06),(-.45,.9,-.25)),((.12,1.66,-.12),(.35,1.,-.3))): branch(V,g,np.array(p),np.array(d)/np.linalg.norm(d),.21,.034,3,wob=.42,k=.02)
    cracks(V,.8,16,.035,.7,.04); weather(V,46,.004,.002); barn(V,130,9,(.016,.034),(-.95,.02,-1.1),(.95,.9,1.0)); V.bake('pilgB',9000,.40)
def regent(): # a king who drowned on his throne and went on ruling. 44 tall
    V=Vol([-12.5,-.4,-13.5],[12.5,46,14.5],.150); g=R(5); Z=lambda *a: a
    V.box((0,6.4,-5.6),(8.2,6.5,6.0),k=0,rd=.3); V.box((0,1.0,2.0),(10.8,1.05,11.4),k=0,rd=.2); V.box((0,2.2,3.0),(9.6,.6,9.6),k=0,rd=.15); V.box((0,17,-10.9),(8.0,17.5,1.5),k=.2,rd=.4); V.ell((0,34.2,-10.9),(8.0,5.6,1.5),k=.4)
    for s in(-1,1):
        V.box((s*7.4,14.6,-4.2),(1.35,2.3,6.6),k=.3,rd=.5); V.cyl((s*8.0,17.5,-10.9),(1.2,20.5),k=.2,rd=.2); V.ell((s*8.0,38.4,-10.9),(1.7,2.1,1.7),k=.3)
        V.tube(spline([(s*2.5,14.2,-6.0),(s*3.1,14.6,0),(s*3.5,14.2,4.6)],10),np.linspace(2.75,2.25,10),.8); V.tube(spline([(s*3.5,14.0,4.7),(s*3.6,8.5,5.5),(s*3.5,3.6,5.2)],10),np.linspace(2.2,1.55,10),.6); V.ell((s*3.5,3.2,7.0),(1.5,.95,3.2),k=.6)
        V.tube(spline([(s*4.4,25.8,-5.6),(s*7.0,21.4,-5.4),(s*6.9,17.6,-3.4)],12),np.linspace(2.05,1.40,12),.7); V.tube(spline([(s*6.9,17.5,-3.4),(s*5.4,17.1,.6),(s*3.9,16.9,3.6)],10),np.linspace(1.40,.90,10),.5); hand(V,rot(1.62,0,0)@rot(0,math.pi,0),(s*3.8,16.95,3.7),2.15,(.10,.45,.55,.40),.16,1.2,(.3,.4,.3),.12,.4,True,side=-s)
        for q in range(5): V.torus((s*6.95,18.4+q*.75,-4.1+q*-.12),(1.62,.16,1),rot(math.pi/2-.25,0,s*.05),.1)
    V.ell((0,16.4,-6.0),(4.8,3.0,3.6),k=1.0); V.ell((0,21.4,-6.0),(4.7,5.6,3.3),k=1.2); V.tube([(-4.4,26.1,-5.8),(0,27.4,-5.8),(4.4,26.1,-5.8)],[2.0,2.1,2.0],1.0)
    x,y,z=V.ax(); lap=np.abs(np.sin(x*2.3+np.sin(y*.5)*.4)); V.box((0,8.6,3.9),(3.1,6.0,1.2),k=.9,rd=.6); V.F+=(lap*.22*np.clip(1-np.abs(V.F)/1.2,0,1)*((np.abs(x)<3.4)&(y<14.5)&(z>2))).astype(np.float32) # the robe over his knees
    V.tube([(0,26.6,-5.6),(0,29.6,-5.0)],[1.7,1.7],.6); V.ell((0,32.2,-4.6),(3.05,3.5,3.1),k=.6); V.ell((0,35.6,-6.2),(3.3,3.6,3.5),k=1.4) # the head, and the soft part behind it
    for s in(-1,1): V.tube(spline([(s*.5,33.0,-1.7),(s*1.6,33.5,-1.95),(s*2.7,32.6,-3.1)],10),np.linspace(.42,.24,10),.35); V.ell((s*1.42,31.9,-1.9),(.85,.42,.80),rot(0,0,s*.22),.15,1); V.ell((s*2.95,31.0,-4.6),(.6,1.3,1.1),rot(0,s*.5,0),.4)
    for i in range(15): # the beard
        a=(i/14-.5)*2.2; p=np.array([2.0*math.sin(a),30.4-.5*math.cos(a),-4.0+2.35*math.cos(a)]); L=g.uniform(6.5,12.5)*(1-.25*abs(a)); w=g.uniform(-1.3,1.3); q=p+[a*1.5,-L*.45,1.6]; e=p+[a*2.2+w,-L*.86,1.2+g.uniform(-.3,.5)]; V.tube(spline([p,q,e,e+[g.choice([-1,1])*1.3,-.2,.9],e+[g.choice([-1,1])*.7,.9,1.2]],20),np.linspace(.72,.10,20),.28)
    for i in range(11): a=(i/10-.5)*3.6; p=np.array([3.05*math.sin(a),35.0,-5.6+3.1*math.cos(a)]); h=3.4+2.6*math.cos(a*.9)+(i%2)*1.2; V.tube(spline([p-[0,1.2,0],p+[.25*math.sin(a),h*.5,.12],p+[.75*math.sin(a),h,.15]],7),np.linspace(.62,.05,7),.2)
    V.torus((0,34.5,-5.5),(3.2,.42,1),rot(math.pi/2+.10),.2)
    for i in range(16): # growth on the shoulders and lap
        P,N=skin(V,1,60+i,(-9,13,-12),(9,30,6)); branch(V,g,P[0],N[0]*.5+np.array([0,.8,0]),g.uniform(.9,1.6),.24,3,wob=.42,k=.12)
    cracks(V,6.5,21,.05,9,1.6); weather(V,51,.055,.030,.55); V.cut_below(0); V.bake('regent',26000,6)
def maw(): # the light was never the way out. You run in between the lower teeth. Opening 23 wide, 20 high
    V=Vol([-27,-7.5,-27],[27,35,12],.158); g=R(9); x,y,z=V.ax()
    V.ell((0,10.5,-17),(22,18.5,17.5)); V.ell((0,22,-15),(15,11,13),k=6); V.ell((0,2,-14),(23,10,15),k=6)
    for s in(-1,1): V.ell((s*17.5,20.5,-10),(5.6,5.0,6.0),k=4); V.ell((s*20,6,-12),(6,9,9),k=4)
    ring=lambda a,rx=13.2,ru=18.6,rl=9.5,z0=0.: (rx*math.cos(a), 3.2+(ru if math.sin(a)>0 else rl)*math.sin(a), z0-4.0*abs(math.cos(a))**2+1.2*math.sin(a))
    V.tube([ring(a) for a in np.linspace(0,6.2832,64)],[2.5+.5*math.sin(a)+.35*math.sin(a*7) for a in np.linspace(0,6.2832,64)],2.6)
    d=(np.sqrt((x/11.9)**2+((y-3.0)/np.where(y>3,16.8,8.6))**2)-1)*8.5; V.F=np.maximum(V.F,-np.maximum(d,-(z+15.5))).astype(np.float32) # the throat
    for q in range(5): a=np.linspace(.12,3.02,30); V.tube([(11.9*math.cos(t)*(1-.02*q),3.0+16.8*math.sin(t)*(1-.02*q),-5.0-q*2.1) for t in a],.42,.8)
    for s in(-1,1): # eyes that have not needed to see for a long time
        V.ell((s*17.2,23.2,-5.2),(3.3,2.9,2.8),k=.8,op=1); V.ell((s*17.0,23.0,-6.0),(2.75,2.55,2.6),k=.1); [V.tube(spline([(s*13.4,22.4-q*.2,-4.6),(s*16.4,26.2+q*.9,-3.3-q*.3),(s*20.6,23.0+q*.4,-7.2)],12),np.linspace(.45,.9,12)*(.8-.12*q),.5) for q in range(3)]; V.tube(spline([(s*13.4,22.2,-4.6),(s*17.0,19.6,-2.9),(s*20.4,22.0,-7.0)],12),[.75]*12,.6)
        for q in range(7): a=.2+q*.30; V.tube(spline([(s*20,5,-13),(s*(24+1.6*math.cos(a)),5+6*math.sin(a)-2,-15-q*.5),(s*(26.2),5+10*math.sin(a)-4,-17-q*.8)],8),np.linspace(.9,.18,8),.5) # fins
    # folds, warts, and loose skin under the chin
    f=V.fbm(9,3,4,aniso=(1.4,.55,1.2)); V.F+=(1-np.abs(f)).clip(0,1)*.55-.2+V.fbm(2.2,8,2)*.10
    P,N=skin(V,240,5,(-26,4,-22),(26,34,6))
    for p,n in zip(P,N):
        s=g.uniform(.16,.62)
        if abs(p[0])<12.5 and p[1]<21 and p[2]>-6: continue
        V.ell(p,(s,)*3,k=s*.6)
    for i in range(20): a=g.uniform(.05,3.09); q=ring(a,15.4,20.6); L=g.uniform(1.2,4.2); V.tube(spline([q,np.array(q)+[g.uniform(-.5,.5),-L*.5,1.2],np.array(q)+[g.uniform(-1.2,1.2),-L,1.6]],8),np.linspace(.36,.05,8),.4)
    # needles
    for i in range(27):
        a=math.pi*(.045+.91*i/26); L=(6.6 if i%2 else 10.4)*g.uniform(.78,1.15); p=np.array(ring(a,12.6,17.9))+[0,0,1.5]; n=np.array([-math.cos(a)*.62,-.55-.45*math.sin(a),-.12]); n/=np.linalg.norm(n); V.tube(spline([p-n*1.0,p+n*L*.55+[0,0,.9],p+n*L+[0,0,-.6]],10),np.linspace(.66,.03,10),.20)
    for s in(-1,1):
        for i in range(7): t=i/6; a0=-(.10+t*.62); q=np.array(ring(a0,12.6,18,8.6)); q[0]*=s; q[2]+=.8; L=(12.4 if i%2 else 8.0)*g.uniform(.85,1.12); V.tube(spline([q-[0,1.6,0],q+[-s*.5,L*.55,1.0],q+[-s*1.5,L,-.6]],10),np.linspace(.80,.03,10),.2)
    V.tube(spline([(0,26.5,-10),(0,31,-6),(0,33.6,-1.5)],9),np.linspace(1.5,.62,9),1.2) # root of the rod
    V.bake('maw',34000,5)
def levi(): # ninety metres of it once scaled. Swims toward +x
    V=Vol([-36,-8.5,-15],[31,9.5,15],.165); g=R(12); x,y,z=V.ax(); n=60; t=np.linspace(0,1,n); X=27-t*60; rad=np.interp(t,[0,.05,.14,.30,.5,.72,.9,1],[1.4,2.9,3.9,4.3,3.5,2.0,.9,.25]); V.tube(np.stack([X,np.interp(t,[0,.3,1],[-.2,.2,0]),0*X],1),rad)
    V.ell((22,.6,0),(7.4,2.8,3.6),k=1.4); V.ell((20.5,-2.0,0),(8.8,2.0,3.9),k=.8); V.tube(spline([(29.6,-.9,0),(28.2,-.95,2.6),(22,-.75,4.1),(14.5,-.2,4.0)],16),[.34]*16,.12,1); V.tube(spline([(29.6,-.9,0),(28.2,-.95,-2.6),(22,-.75,-4.1),(14.5,-.2,-4.0)],16),[.34]*16,.12,1)
    pl=np.abs(np.sin(z*3.1)); V.F+=(pl*.26*((y<-1.2)&(x>2)&(x<26))*np.clip(1-np.abs(V.F)/1.5,0,1)).astype(np.float32) # pleats of the throat
    for s in(-1,1):
        for i,(px,L,sw) in enumerate(((13,11,-5.5),(4.5,8.6,-4.6),(-3,6.8,-3.8),(-10,5.2,-3.0),(-16,3.8,-2.4))):
            r0=np.interp(px,X[::-1],rad[::-1]); a=np.array([px,-1.0,s*r0*.75]); b=a+[sw*.45,-1.2,s*L*.55]; c=a+[sw,-1.9,s*L]
            for q in(-1,-.33,.33,1): V.tube(spline([a+[q*1.5,0,0],b+[q*1.15,0,0],c+[q*.25,0,0]],10),np.linspace(.62,.10,10)*(1-.05*i),.75)
        for q in(-1,-.3,.4,1): V.tube(spline([(-31,0,0),(-34,.2,s*(3.2+q)),(-35.4-q*.2,.4,s*(6.0+q*.6))],8),np.linspace(.5,.08,8),.5)
        for i,(ex,ey) in enumerate(((23.6,1.4),(20.8,2.0),(18.0,2.3))): V.ell((ex,ey,s*(3.05+.18*i)),(.52,.40,.5),k=.12,op=1); V.ell((ex,ey,s*(2.85+.18*i)),(.36,.30,.40),k=.05)
    for i in range(34): px=16-i*1.42; r0=np.interp(px,X[::-1],rad[::-1]); h=(1.5+.8*math.sin(i*.9))*(1-i/46); V.tube(spline([(px,r0*.75,0),(px-.7,r0+h*.6,0),(px-1.9,r0+h,0)],6),np.linspace(.42,.04,6),.35)
    V.F+=V.fbm(3.2,3,3,aniso=(1.8,1,1))*.10+np.clip(V.noise(1.1,7)-1.2,0,1)*.16; V.bake('levi',15000,4)
def manta(): # its back is flat enough to stand on. Swims toward -x, back at y=0
    V=Vol([-3.4,-1.3,-3.3],[5.2,.55,3.3],.030); x,y,z=V.ax(); az=np.abs(z); s=np.clip(az/3.05,0,1); hc=2.05*np.clip(1-s**1.55,0,1)**.62+.02; xc=.50*s**1.35; u=(x-xc)/hc; th=(.34*np.exp(-(z/.75)**2)+.105*np.clip(1-s,0,1)**.8+.012)*np.clip(1-u*u,0,1)**.55; yc=-.34-.10*s**2; d=np.maximum((np.abs(y-yc)-th),(np.sqrt(((x-xc)/hc)**2)-1)*hc*.8); d=np.maximum(d,az-3.05); V.F=np.minimum(V.F,d*.75).astype(np.float32)
    V.ell((-.1,-.36,0),(1.75,.36,.85),k=.25); V.F=np.maximum(V.F,-V.F*0+(y-.0)*1.0-np.where(np.sqrt((x/1.9)**2+(z/1.25)**2)<1,0,.2)).astype(np.float32)
    for q in(-1,1): V.tube(spline([(-1.72,-.34,q*.52),(-2.35,-.36,q*.62),(-2.95,-.50,q*.44)],9),np.linspace(.17,.05,9),.12); V.ell((-1.55,-.32,q*.80),(.13,.11,.10),k=.05); V.ell((-1.60,-.32,q*.90),(.07,.06,.05),k=.02,op=1); [V.tube(spline([(-.95+i*.26,-.66,q*.30),(-.90+i*.26,-.68,q*.52),(-.98+i*.26,-.60,q*.72)],6),[.022]*6,.02,1) for i in range(5)]
    V.tube([(-1.80,-.42,-.40),(-1.86,-.44,0),(-1.80,-.42,.40)],[.09,.12,.09],.05,1); V.tube(spline([(1.6,-.34,0),(2.9,-.36,.10),(4.0,-.44,-.05),(5.0,-.38,.12)],16),np.linspace(.10,.018,16),.15)
    for i in range(9): V.ell((1.15-i*.30,.0,0),(.10,.035+.012*(i%2),.075),k=.06)
    V.F+=V.fbm(.8,3,2)*.012; V.bake('manta',5200,.6)
def turtle(): # older than the temple. Deck at y=0, swims toward -x
    V=Vol([-3.9,-1.45,-3.0],[2.9,.35,3.0],.032); g=R(4); x,y,z=V.ax(); V.ell((0,-.52,0),(2.15,.86,1.62)); V.F=np.maximum(V.F,y+.0+.02*V.noise(.5,3)).astype(np.float32); V.torus((0,-.62,0),(1.0,.1,1),None,.01) if 0 else None
    rim=np.sqrt((x/2.28)**2+(z/1.74)**2); V.F=np.minimum(V.F,np.maximum(np.abs(rim-.95)*1.6-.16,np.abs(y+.60)-.10)*.8).astype(np.float32)
    # plates
    C=[(-1.25,0),(-.40,0),(.45,0),(1.25,0)]+[(-.85+i*.85,s*.85) for i in range(3) for s in(-1,1)]+[(-1.62,s*.72) for s in(-1,1)]+[(1.65,s*.66) for s in(-1,1)]; D=np.sort(np.stack([np.sqrt((x-a)**2+(z-b)**2) for a,b in C]),0); g1=(D[1]-D[0]); V.F+=(np.clip(.07-g1,0,1)*1.0*(y>-.75)).astype(np.float32); V.F-=(np.clip(.5-D[0],0,1)*.05*(y>-.4)).astype(np.float32)
    V.tube(spline([(-1.75,-.62,0),(-2.35,-.60,0),(-2.85,-.42,0)],8),np.linspace(.42,.34,8),.18); V.ell((-3.10,-.40,0),(.50,.36,.36),k=.14); V.ell((-3.45,-.52,0),(.22,.20,.24),k=.10); V.tube([(-3.62,-.50,-.18),(-3.30,-.56,-.36),(-3.0,-.55,-.36)],[.03]*3,.02,1); V.tube([(-3.62,-.50,.18),(-3.30,-.56,.36),(-3.0,-.55,.36)],[.03]*3,.02,1)
    for s in(-1,1):
        V.ell((-3.28,-.30,s*.30),(.11,.09,.07),k=.04); V.ell((-3.30,-.30,s*.36),(.055,.045,.05),k=.01,op=1)
        P=spline([(-1.35,-.70,s*1.25),(-1.45,-.78,s*2.10),(-.85,-.92,s*2.80)],10); [V.ell(p,(.42-.028*i,.11-.006*i,.34),rot(0,-s*.35*i/9,0),.12) for i,p in enumerate(P)]; P=spline([(1.45,-.72,s*1.05),(1.95,-.80,s*1.60),(2.45,-.86,s*1.90)],7); [V.ell(p,(.32-.025*i,.09,.26),None,.10) for i,p in enumerate(P)]
    V.tube([(2.0,-.66,0),(2.7,-.72,0)],[.14,.03],.1); weather(V,33,.010,.006); barn(V,140,6,(.025,.060),(-2,-.7,-1.6),(2,.0,1.6)); V.F=np.maximum(V.F,(y-.055)).astype(np.float32); V.bake('turtle',7000,.7)
def clam(): # one valve, hinge along x at the origin, opening toward +z. 3.4 wide
    V=Vol([-2.05,-.42,-.50],[2.05,1.55,2.85],.0235); x,y,z=V.ax(); th=np.arctan2(x,z+.42); r=np.sqrt(x*x+(z+.42)**2); fl=np.cos(th*6.2); q=np.abs(th)/1.36; Rr=(2.72-.62*q**2)+.30*fl*(1-.3*q); u=np.clip(r/Rr,0,1.25); dome=1.02*(1-np.clip((u-.30)/.95,0,1)**2.0)*np.clip(u/.30,0,1)**.6*np.clip(1-q**5,0,1); h=dome+.27*fl*np.clip(u,0,1.1)**1.6+.02; d=np.maximum((np.abs(y-h)-(.085+.055*u))*.62,(r-Rr)*.7); d=np.maximum(d,(np.abs(th)-1.42)*r*.8); V.F=np.minimum(V.F,d).astype(np.float32)
    V.tube([(-.95,.06,-.10),(0,.20,-.26),(.95,.06,-.10)],[.15,.30,.15],.16); g1=np.abs(((u*7.5)%1)-.5); V.F-=(np.clip(g1-.30,0,1)*.16*(y>h)*u).astype(np.float32); V.F+=V.fbm(.5,4,2)*.010; barn(V,110,5,(.025,.055),(-1.6,.3,0),(1.6,1.6,2.4)); V.bake('clam',4200,.7)
def isopod(): # it eats what the temple leaves. 3 long, walks toward -x
    V=Vol([-2.35,-.02,-1.25],[2.05,1.25,1.25],.0215)
    for i in range(11): t=i/10; px=-1.35+t*2.75; w=.80*math.sqrt(max(.05,1-((t-.45)/.72)**2)); h=.62*math.sqrt(max(.05,1-((t-.42)/.75)**2)); V.ell((px,.34,0),(.23,h,w),rot(0,0,.22),.012); V.ell((px+.10,.20,0),(.16,h*.60,w*1.08),rot(0,0,.22),.02)
    V.F=np.maximum(V.F,.17-V.ax()[1]).astype(np.float32); V.ell((-1.52,.36,0),(.34,.27,.52),k=.05)
    for s in(-1,1):
        V.ell((-1.62,.46,s*.36),(.15,.13,.13),rot(0,s*.4,0),.02); V.tube(spline([(-1.75,.30,s*.18),(-2.05,.42,s*.42),(-2.30,.26,s*.75)],9),np.linspace(.045,.012,9),.02)
        for i in range(7): px=-1.10+i*.33; V.tube(spline([(px,.22,s*.50),(px-.03,.34,s*.92),(px-.06,.02,s*(1.10-.03*abs(i-3)))],8),np.linspace(.065,.022,8),.02)
        V.ell((1.52,.22,s*.22),(.30,.05,.16),rot(0,s*.45,0),.03); V.tube([(1.45,.2,s*.40),(1.95,.16,s*.52)],[.05,.015],.02)
    V.F+=V.fbm(.5,3,2)*.008+np.clip(V.noise(.16,5)-1.3,0,1)*.02; V.bake('isopod',5600,.5,hard=62)
def eel(): # mostly mouth. Faces +x, neck joins at the origin
    V=Vol([-1.4,-2.1,-1.35],[3.7,1.45,1.35],.0265); g=R(6); V.tube(spline([(-1.4,0,0),(0,0,0),(1.0,.18,0),(2.0,.34,0),(3.05,.30,0)],16),np.linspace(.78,.34,16)); V.ell((1.35,.42,0),(1.35,.62,.80),k=.25)
    V.tube(spline([(.2,-.35,0),(1.0,-1.15,0),(2.1,-1.55,0),(3.25,-1.42,0)],16),np.linspace(.62,.24,16),.35); x,y,z=V.ax(); V.ell((2.05,-.52,0),(1.62,.66,.56),rot(0,0,-.10),.15,1); V.ell((.75,-.46,0),(.70,.42,.46),k=.2,op=1)
    for s in(-1,1):
        V.ell((2.30,.62,s*.44),(.20,.18,.14),k=.05); V.ell((2.34,.63,s*.55),(.11,.10,.08),k=.02,op=1)
        for i in range(12): t=i/11; px=1.15+t*1.95; w=.50-.24*t; V.tube([(px,.06+.02*t,s*w),(px+.10,-.26-.20*(i%2)-.05,s*(w*.86))],[.062,.010],.02); V.tube([(px+.05,-1.12-.18*math.sin(t*3.),s*w*.95),(px+.02,-.80-.12*(i%2),s*(w*.80))],[.058,.010],.02)
        V.tube(spline([(.35,.30,s*.62),(.10,.05,s*.95),(-.5,-.05,s*1.25)],8),np.linspace(.22,.04,8),.12)
    V.F+=V.fbm(.9,3,3,aniso=(1.6,1,1))*.022+np.clip(V.noise(.20,8)-1.2,0,1)*.03; V.bake('eel',5600,.8)
def hook(): # something up there is fishing. Shank up to y=6.2, bend at the bottom
    V=Vol([-2.1,-.35,-.75],[2.1,6.9,.75],.0265); P=[(-1.05,6.1,0),(-1.05,4.4,0),(-1.05,2.2,0)]+[(-1.05*math.cos(a)*1.0+.18*(1-math.cos(a)),1.75-1.55*math.sin(a),0) for a in np.linspace(.25,2.95,12)]+[(1.42,2.45,0),(1.38,3.05,0)]; V.tube(spline(P,44),np.interp(np.linspace(0,1,44),[0,.6,.86,1],[.17,.22,.20,.02]))
    V.tube([(1.40,2.55,0),(.78,1.95,0)],[.15,.02],.10); V.torus((-1.05,6.42,0),(.27,.10,1),None,.06); g=R(3)
    for i in range(9): V.torus((-1.05,5.75-i*.13,0),(.21,.055,1),rot(math.pi/2+g.uniform(-.1,.1)),.02)
    for i in range(8): a=g.uniform(.4,2.6); p=np.array([-1.05*math.cos(a)+.2,1.75-1.5*math.sin(a),0]); L=g.uniform(.3,.9); V.tube(spline([p,p+[g.uniform(-.1,.1),-L*.5,g.uniform(-.2,.2)],p+[g.uniform(-.2,.2),-L,g.uniform(-.3,.3)]],7),np.linspace(.06,.012,7),.04)
    V.F+=V.fbm(.35,3,2)*.012+np.clip(V.noise(.18,7)-1.1,0,1)*.03; V.bake('hook',3200,.5)
def moon(): # a standing ring of stone. Outer radius 13.5, middle of the opening at the origin
    V=Vol([-14.2,-14.2,-1.45],[14.2,14.2,1.45],.088); x,y,z=V.ax(); r=np.sqrt(x*x+y*y); a=np.arctan2(y,x); d=np.maximum(np.abs(r-12.45)-1.0,np.abs(z)-1.05); d=np.minimum(d,np.maximum(np.abs(r-13.45)-.28,np.abs(z)-1.28)); d=np.minimum(d,np.maximum(np.abs(r-11.45)-.20,np.abs(z)-1.22)); V.F=np.minimum(V.F,d).astype(np.float32)
    j=np.abs(((a/6.28318*30)%1)-.5)*2*r*.209; V.F+=(np.clip(.085-np.abs(.5*r*.209*0+np.abs(j-r*.209)),0,1)*1.6*((np.abs(r-12.45)<1.02))).astype(np.float32)
    w=np.abs(((a/6.28318*30+.55*np.sin(r*3.0))%1)-.5); V.F+=(np.clip(.17-np.abs(r-12.45-.42*np.sin(a*30)),0,1)*.9*(np.abs(z)>.80)*(np.abs(r-12.45)<.8)).astype(np.float32) # a wave that never closes
    for i in range(10): t=i/10*6.2832+.31; V.ell((12.45*math.cos(t),12.45*math.sin(t),1.02),(.42,.42,.16),k=.02); V.ell((12.45*math.cos(t),12.45*math.sin(t),1.16),(.20,.20,.12),k=.01,op=1)
    cracks(V,3.2,7,.06,4.5,.9); weather(V,19,.020,.018,.40); barn(V,160,3,(.06,.16)); V.bake('moon',9000,1.6,hard=52)
def pylon(): # 20 tall
    V=Vol([-2.7,-.05,-2.7],[2.7,20.4,2.7],.063); x,y,z=V.ax(); r=np.sqrt(x*x+z*z); a=np.arctan2(z,x); R0=np.interp(y.ravel(),[0,1.6,8,16.2,17.2,18.6,19.2],[1.62,1.52,1.50,1.26,1.34,2.10,2.30]).reshape(y.shape); fl=.085*np.abs(np.cos(a*9)); d=np.maximum((r-R0+fl)*.9,np.maximum(.4-y,y-19.2)); V.F=np.minimum(V.F,d).astype(np.float32); V.box((0,.40,0),(2.35,.42,2.35),k=0,rd=.08); V.torus((0,1.15,0),(1.62,.26,1),rot(math.pi/2),.05); V.torus((0,16.7,0),(1.32,.17,1),rot(math.pi/2),.05); V.box((0,19.7,0),(2.45,.55,2.45),k=0,rd=.08)
    for q in(4.6,8.4,12.3): V.F+=(np.clip(.06-np.abs(y-q-.02*np.sin(a*3)),0,1)*2.2).astype(np.float32)
    cracks(V,3.0,9,.06,3.5,.6); weather(V,20,.016,.012,.35); barn(V,220,4,(.05,.13),(-2.5,.2,-2.5),(2.5,9,2.5)); V.bake('pylon',4200,1.4,hard=54)
def corals():
    V=Vol([-1.0,-.05,-1.0],[1.0,1.95,1.0],.0170); g=R(5); [branch(V,g,np.array([math.cos(i*1.25)*.16,0,math.sin(i*1.25)*.16]),np.array([math.cos(i*1.25)*.55,1.,math.sin(i*1.25)*.55])/1.15,.44,.085,3,wob=.44,taper=.74,k=.03) for i in range(5)]; V.F+=V.noise(.06,3)*.005; V.bake('coralA',3400,.35)
    V=Vol([-.95,-.05,-.95],[.95,1.05,.95],.0165); V.ell((0,.22,0),(.80,.70,.76)); V.ell((.42,.12,.32),(.40,.38,.40),k=.08); w=np.abs(V.noise(.16,4)+.4*V.noise(.09,9)); V.F+=np.clip(.34-w,0,1)*.13; V.cut_below(0); V.bake('coralB',2800,.35)
    V=Vol([-1.0,-.05,-1.0],[1.0,2.15,1.0],.0185); g=R(8)
    for i in range(11): a=i*2.4; q=.10+.42*math.sqrt(i/11); H=g.uniform(.7,1.95)*(1.1-.5*q); p=np.array([math.cos(a)*q,0,math.sin(a)*q]); e=p*1.55+[0,H,0]; rr=g.uniform(.10,.155); V.tube(spline([p,(p+e)/2+g.normal(0,.03,3),e],8),np.linspace(rr*.8,rr*1.25,8),.06); V.tube([e-(e-p)*.35,e+(e-p)*.1],[rr*.55,rr*.95],.02,1)
    V.F+=V.noise(.11,5)*.010; V.bake('coralC',3000,.35)
    V=Vol([-1.35,-.05,-.22],[1.35,2.35,.22],.0165); g=R(15); [branch(V,g,np.array([.0,.0,0]),np.array([d,1.,0])/math.hypot(d,1),.40,.052,5,up=(0,.30,0),wob=.50,taper=.80,k=.02,split=(2,2),flat=.12) for d in(-.75,-.25,.25,.75)]; V.bake('coralD',3800,.3)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
