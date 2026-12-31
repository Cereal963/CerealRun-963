# Things that stand close to the player: toppled columns, stumps, headstones, barrels, crates, a capsized boat.
import sys; from vol import *
R=np.random.default_rng
def wear(V,amp,seed,chip=.35,ch=.10,crack=.6,cw=.045,cd=2.2,rough=.010):
    n=V.noise(crack,seed+3)+.35*V.noise(crack*.3,seed+4); nr=lambda d: np.clip(1-np.abs(V.F)/d,0,1)
    V.F+=np.clip(cw-np.abs(n),0,1)*cd*nr(.10)*np.clip(V.noise(crack*2.2,seed+9)*.8+.4,0,1); V.F+=np.clip(V.noise(chip,seed+5)-1.15,0,1.2)*ch*nr(.25); V.F+=V.fbm(chip*.7,seed+6,3)*amp+V.noise(.045,seed+7)*rough*.35+np.clip(V.noise(.10,seed+8)-1.25,0,1)*rough*2.2
def flutes(x,y,z,R0,n=20,dep=.052):
    r=np.sqrt(y*y+z*z); a=np.arctan2(z,y); return (r-(R0-dep*np.abs(np.cos(a*n/2))**.9))*.88
def column():
    V=Vol([-3.12,-.86,-.86],[3.12,.86,.86],.0235); x,y,z=V.ax(); n1=V.noise(.8,2); d=flutes(x,y,z,.555-.012*x)
    for xj in(-1.32,.12,1.50): d=d+.040*np.exp(-((x-xj)/.026)**2)
    d=np.maximum(d,np.maximum(x-(2.80+.085*n1),-(x+2.55))); V.F=np.minimum(V.F,d).astype(np.float32); M=rot(0,0,math.pi/2)
    V.cyl((-2.58,0,0),(.565,.06),M,.03,rd=.03); V.cyl((-2.70,0,0),(.66,.085),M,.03,rd=.08); V.cyl((-2.86,0,0),(.60,.10),M,.03,rd=.03)
    V.ell((1.0,.55,.28),(.42,.16,.30),k=.05,op=1); V.ell((-.75,-.42,.45),(.30,.18,.22),k=.05,op=1); V.ell((2.75,.40,-.35),(.36,.32,.34),k=.05,op=1); V.ell((-2.75,.62,.2),(.22,.16,.3),k=.03,op=1); wear(V,.0085,20); V.bake('column',4800,.55,hard=50)
def pillar():
    V=Vol([-.98,-.34,-.98],[.98,3.05,.98],.0215); x,y,z=V.ax(); n1=V.noise(.7,5); V.box((0,-.04,0),(.86,.24,.86),rd=.05); V.box((0,.24,0),(.72,.10,.72),k=.02,rd=.04); V.cyl((0,.40,0),(.66,.085),k=.03,rd=.08); V.cyl((0,.52,0),(.60,.05),k=.03,rd=.03)
    d=flutes(y,x,z,.545-.02*y); d=d+.040*np.exp(-((y-1.46)/.026)**2); d=np.maximum(d,np.maximum(y-(2.42+.62*x-.30*z+.13*n1),-(y-.45))); V.F=np.minimum(V.F,d).astype(np.float32)
    M=rot(.35,.7,1.28); q=np.array([.60,.30,.58]); V.cyl(q,(.29,.21),M,.02,rd=.03); V.ell((-.62,.18,.70),(.20,.15,.17),k=.02); V.ell((.40,1.62,.38),(.22,.36,.22),k=.05,op=1); V.ell((-.86,.20,-.86),(.30,.34,.30),k=.03,op=1); wear(V,.009,40); V.F=np.maximum(V.F,-.30-y); V.bake('pillar',4400,.55,hard=50)
def graves():
    # one: a round-shouldered slab with an eye and its rays
    V=Vol([-.68,-.32,-.40],[.68,1.72,.40],.0145); x,y,z=V.ax(); w=.47; top=np.where(y>.92,np.sqrt(x*x+((y-.92)*.80)**2)-w,np.abs(x)-w); d=np.maximum(np.maximum(top,np.abs(z)-.105),-(y+.3)); V.F=np.minimum(V.F,d*.95).astype(np.float32)
    inn=np.where(y>.92,np.sqrt(x*x+((y-.92)*.80)**2)-w+.075,np.abs(x)-w+.075); V.F=np.maximum(V.F,-np.maximum(np.maximum(inn,.082-z),.16-y)).astype(np.float32)
    V.torus((0,1.02,.075),(.17,.026,1),k=.012); V.ell((0,1.02,.075),(.085,.085,.05),k=.01)
    for i in range(11): a=(i/10-.5)*4.6+1.571; V.tube([(math.cos(a)*.235,1.02+math.sin(a)*.235,.078),(math.cos(a)*(.33+.03*(i%2)),1.02+math.sin(a)*(.33+.03*(i%2)),.078)],[.020,.008],.008)
    r=R(4)
    for j in range(5):
        u=-.31
        while u<.30: l=r.uniform(.04,.13); V.tube([(u,.70-j*.105,.088),(min(u+l,.33),.70-j*.105+r.uniform(-.008,.008),.088)],.0125,.004,1); u+=l+.045
    V.box((0,-.12,0),(.60,.13,.27),k=.015,rd=.04); V.ell((.50,1.30,.0),(.20,.26,.3),k=.03,op=1); wear(V,.0052,60,.22,.055,.38,.05,1.2,.006); V.bake('graveA',2600,.34,hard=48)
    # two: a leaning wheel cross
    V=Vol([-.72,-.32,-.36],[.72,2.02,.36],.0155); V.box((0,.80,0),(.125,1.10,.095),rd=.025); V.box((0,1.32,0),(.56,.125,.095),rd=.025); V.torus((0,1.32,0),(.36,.062,1.0),k=.012)
    for c in((-.56,1.32),(.56,1.32),(0,1.90)): V.box((c[0],c[1],0),(.155 if c[0]==0 else .06,.06 if c[0]==0 else .155,.105),k=.012,rd=.02)
    V.ell((0,1.32,.10),(.095,.095,.06),k=.012); V.box((0,.06,0),(.26,.18,.20),k=.02,rd=.04); V.box((0,-.14,0),(.44,.15,.30),k=.015,rd=.04)
    for i in range(6): V.tube([(-.06,.42+i*.115,.10),(0,.47+i*.115,.10),(.06,.42+i*.115,.10)],.014,.004,1)
    V.ell((-.60,1.48,0),(.16,.14,.2),k=.03,op=1); wear(V,.0052,80,.22,.055,.42,.05,1.2,.006); V.bake('graveB',2600,.34,hard=48)
    # three: a broken stele, its text worn to nothing
    V=Vol([-.62,-.32,-.42],[.78,1.62,.42],.0145); x,y,z=V.ax(); n1=V.noise(.30,9); d=np.maximum(np.maximum(np.abs(x)-.40+.05*y,np.abs(z)-.135+.02*y),y-(1.24+.42*x+.05*n1)); d=np.maximum(d,-(y+.3)); V.F=np.minimum(V.F,d*.95).astype(np.float32); r=R(7)
    V.box((0,.56,.155),(.30,.50,.045),k=.01,op=1,rd=.01)
    for j in range(8):
        u=-.25
        while u<.24: l=r.uniform(.03,.11); V.tube([(u,.98-j*.115,.112),(min(u+l,.26),.98-j*.115+r.uniform(-.008,.008),.112)],.0125,.004,1); u+=l+.04
    V.box((0,-.13,0),(.54,.14,.30),k=.015,rd=.04); M=rot(.3,.4,1.15); V.box((.56,.02,.20),(.26,.12,.12),M,.01,rd=.02); wear(V,.0055,100,.20,.06,.34,.05,1.2,.006); V.bake('graveC',2600,.34,hard=48)
def barrel():
    V=Vol([-.52,-.05,-.52],[.52,1.22,.52],.0115); x,y,z=V.ax(); r=np.sqrt(x*x+z*z); a=np.arctan2(z,x); g=R(3); n=15; k=np.floor((a/6.2832+.5)*n).astype(int)%n; o=np.array([g.uniform(-.007,.009) for _ in range(n)],np.float32)[k]; e=np.abs(((a/6.2832+.5)*n)%1-.5); R0=.355+.092*np.sin(np.clip(y/1.15,0,1)*math.pi)+o-.016*np.clip((e-.43)/.07,0,1)
    d=np.maximum(r-R0,np.maximum(y-1.15-o*1.6,-y)); lid=np.maximum(r-.318,-(y-1.095)); d=np.maximum(d,-lid); lid=np.maximum(r-.318,-(.055-y)); d=np.maximum(d,-lid); b=np.abs(((x/.108)+.5)%1-.5); d=d+np.where((r<.31),.012*np.clip((b-.42)/.08,0,1),0); V.F=np.minimum(V.F,d*.9).astype(np.float32)
    V.cyl((.0,.62,.44),(.034,.05),rot(math.pi/2),.004,1); V.F+=V.noise(.16,5,(1,4,1))*.0030+np.clip(.05-np.abs(V.noise(.13,8,(1,5,1))),0,1)*.16*np.clip(1-np.abs(V.F)/.03,0,1); V.bake('barrel',2200,.24,hard=44)
def crate():
    g=R(5); w=lambda a: g.uniform(-a,a); B=[((0,.52,0),(.436,.436,.436),None,.004,.5)]; E=.478
    for ax in(0,2):
        for s in(-1,1):
            for i in range(5):
                c=[0,.52-.392+i*.196,0]; r=[.45,.0935,.45]; c[ax]=s*(E-.016+w(.006)); r[ax]=.020; B.append((c,r,rot(w(.012),w(.008),w(.012)),.006,.24))
    for s in(-1,1):
        for i in range(5): B.append(((-.392+i*.196,.52+s*(E-.016+w(.006)),0),(.0935,.020,.45),rot(w(.008),w(.012),w(.012)),.006,.24))
    for sx in(-1,1):
        for sz in(-1,1): B.append(((sx*.482,.52,sz*.482),(.042,.508+w(.008),.042),rot(0,w(.02),0),.008,.26))
        for y0 in(.055,.985): B.append(((sx*.497,y0,w(.006)),(.024,.054,.440),rot(w(.008),0,0),.007,.24)); B.append(((w(.006),y0,sx*.497),(.440,.054,.024),rot(0,0,w(.008)),.007,.24))
        B.append(((0,.52,sx*.494),(.56,.048,.020),rot(0,0,.78*sx),.007,.24)); B.append(((sx*.494,.52,0),(.020,.048,.56),rot(.78*sx,0,0),.007,.24))
        for sz in(-1,1):
            for y0 in(.055,.985):
                for q in(.40,.31): B.append(((sx*.523,y0+w(.015),sz*q),(.006,.011,.011),rot(.78,0,0),.003,.1)); B.append(((sz*q,y0+w(.015),sx*.523),(.011,.011,.006),rot(0,0,.78),.003,.1))
    boards('crate',B,.0125,.26)
def raftbox(): # the great floating crate, half sunk
    g=R(9); w=lambda a: g.uniform(-a,a); B=[((0,-.35,0),(1.10,.50,1.00),None,.004,.8)]
    for i in range(8): B.append(((-1.0+i*.286,.165+w(.008),w(.02)),(.136,.030,1.03+w(.02)),rot(w(.006),w(.006),w(.008)),.008,.36))
    for s in(-1,1):
        for i in range(4): B.append(((w(.02),-.76+i*.27,s*1.02),(1.12,.128,.028),rot(0,0,w(.008)),.008,.36)); B.append(((s*1.12,-.76+i*.27,w(.02)),(.028,.128,1.02),rot(w(.008),0,0),.008,.36))
        B.append(((0,.215,s*.80),(1.19,.034,.085),rot(0,w(.01),0),.010,.36)); B.append(((0,.10,s*1.07),(1.21,.080,.036),rot(0,0,w(.006)),.010,.36)); B.append(((s*1.17,.10,0),(.036,.080,1.08),rot(w(.006),0,0),.010,.36))
        for q in(-1,1): B.append(((s*1.16,-.35,q*1.06),(.062,.56,.062),rot(0,w(.03),0),.010,.3)); B.append(((s*.62,-.35,q*1.07),(.10,.50,.030),rot(0,0,.30*s*q),.008,.3))
        for q in range(8): B.append(((-1.0+q*.286+w(.02),.253,s*.80+w(.03)),(.014,.006,.014),rot(0,.78,0),.004,.1))
    boards('raftbox',B,.021,.42)
def boat():
    # upturned: gunwale down, keel to the sky. Length on x, 5.4 m; overlapping strakes; one side stove in
    V=Vol([-2.86,-.42,-1.42],[2.86,.86,1.42],.0225); x,y,z=V.ax(); u=np.clip(np.abs(x)/2.72,0,1); W=1.27*(1-u**2.5)**.62+.02; Hh=.62*(1-u**4.0)**.5*.98+.03; yb=y+.30; H=Hh+.30
    a=np.arctan2(np.clip(yb,0,9)/H,np.abs(z)/W); q=a/(math.pi/2); n=8.; f=(q*n)%1; r=((np.abs(z)/W)**2.25+(np.clip(yb,0,9)/H)**2.25)**(1/2.25); m=np.minimum(W,H); d=(r-1)*m*.80; d=d-(.034*(1-f)-.010)*np.clip(1-q*.15,0,1)+np.where(f<.05,.010,0); inner=(r-1)*m*.80+.085
    g=R(2); st=np.floor(q*n).astype(int).clip(0,7); off=np.array([g.uniform(-1.4,1.4) for _ in range(16)],np.float32)[st+(z>0)*8]; jx=np.abs(((x-off)/1.9+.5)%1-.5)*1.9; d=d+.018*np.exp(-(jx/.011)**2)
    d=np.maximum(np.maximum(d,-inner),-(y+.36)); V.F=np.minimum(V.F,d).astype(np.float32); V.F=np.maximum(V.F,np.abs(x)-2.74)
    hole=np.sqrt(((x-1.02)/.62)**2+((z-.92)/.42)**2+((y-.26)/.42)**2)-1+.22*V.noise(.26,8); V.F=np.maximum(V.F,-hole*.35).astype(np.float32)
    for i in range(13): # ribs, seen through the hole
        c=-2.1+i*.35; uu=abs(c)/2.72; w=1.27*(1-uu**2.5)**.62; h=(.62*(1-uu**4)**.5+.30); P=[(c,-.30+(h-.10)*math.sin(t)**.89,(w-.10)*math.copysign(abs(math.cos(t))**.89,math.cos(t))) for t in np.linspace(.02,3.12,22)]; V.tube(P,.034,.006)
    kx=np.sin(np.linspace(-1,1,60)*math.pi/2)*2.735; ky=.62*np.clip(1-(np.abs(kx)/2.74)**4,0,1)**.5*.98+.035
    for dy in(0,.035,.07): V.tube(np.stack([kx*(1+dy*.12),ky+dy,0*kx],1),.040,.004)
    for s in(-1,1): V.tube([(s*2.735,.05,0),(s*2.76,-.34,0)],.050,.01)
    for i in range(60): # barnacles
        xx=g.uniform(-2.2,2.2); zz=g.uniform(-1,1); uu=abs(xx)/2.72; w=1.27*(1-uu**2.5)**.62; h=.62*(1-uu**4)**.5+.30; t=g.uniform(.25,1.2); s=g.choice([-1,1]); cx,cy,cz=xx,-.30+h*math.sin(t)**.89,s*w*math.cos(t)**.89; V.ell((cx,cy,cz),(.030+g.random()*.022,)*3,k=.012)
    V.F+=V.noise(.20,12,(5,1,1))*.0042+np.clip(V.noise(.16,14)-1.3,0,1)*.035; V.bake('boat',6000,.50,hard=46)
def stump():
    V=Vol([-1.22,-.42,-1.22],[1.22,1.55,1.22],.0215); r=R(6); x,y,z=V.ax(); V.tube([(0,-.4,0),(.03,.5,0),(.05,1.25,.03)],[.60,.50,.47])
    for i in range(8):
        a=i/8*6.283+r.uniform(-.2,.2); d=np.array([math.cos(a),0,math.sin(a)]); s=np.array([-d[2],0,d[0]])*r.uniform(-.25,.25); L=r.uniform(.62,.98); P=spline([d*.34+[0,.78,0],d*.52+[0,.30,0],d*(.52+L*.35)+s*.5+[0,.05,0],d*(.35+L)+s+[0,-.26,0]],12); V.tube(P,np.linspace(.17,.075,12)*r.uniform(.8,1.2),.16)
    a=np.arctan2(z,x); jag=.92+.26*V.noise(.16,4,(1,2.5,1))+.22*np.sin(a*2+1.)+.10*np.sin(a*5); V.F=np.maximum(V.F,y-jag).astype(np.float32); rr=np.sqrt((x-.04)**2+(z-.02)**2); V.F=np.maximum(V.F,-(rr-.30+.06*V.noise(.2,9)+np.clip(.75-y,0,1)*.6)).astype(np.float32)
    V.F+=np.abs(V.noise(.10,2,(1,5.5,1)))*.030+V.noise(.28,3,(1,2.5,1))*.022
    for i in range(6): aa=r.uniform(0,6.28); yy=r.uniform(.25,.8); w=r.uniform(.10,.19); V.ell((math.cos(aa)*.56,yy,math.sin(aa)*.56),(w,.028,w),k=.02)
    V.bake('stump',4200,.6)
def bollard():
    V=Vol([-.68,-.06,-.68],[.68,1.36,.68],.0145); V.box((0,.05,0),(.60,.075,.60),rd=.03); V.cyl((0,.55,0),(.285,.56),k=.10,rd=.02); V.cyl((0,.14,0),(.40,.05),k=.05,rd=.04); V.ell((0,1.10,0),(.43,.13,.43),k=.05); V.cyl((0,1.19,0),(.30,.055),k=.05,rd=.05); V.torus((0,.93,0),(.30,.035,1),rot(math.pi/2),.02)
    for sx in(-1,1):
        for sz in(-1,1): V.cyl((sx*.46,.145,sz*.46),(.062,.045),k=.006,rd=.012); V.ell((sx*.46,.19,sz*.46),(.040,.022,.040),k=.004)
    V.F+=V.noise(.12,4)*.0045+np.clip(V.noise(.07,5)-1.1,0,1)*.014; V.bake('bollard',2400,.34,hard=50)
def rope():
    V=Vol([-.62,-.02,-.62],[.62,.92,.62],.0125); r=R(5)
    for c in range(4):
        y0=.235+c*.118; R0=.395+(.02 if c%2 else 0); ph=r.uniform(0,6.28); tx,tz=r.uniform(-.05,.05,2); n=110; t=np.linspace(0,6.2832,n); w=round(2*math.pi*R0/.30)
        for s in range(3): b=t*w+s*2.0944+ph; rr=R0+.030*np.cos(b); V.tube(np.stack([rr*np.cos(t),y0+.030*np.sin(b)+tx*np.cos(t)+tz*np.sin(t),rr*np.sin(t)],1),.036,.004)
    for s in range(3): # the loose end
        t=np.linspace(0,1,60); b=t*22+s*2.0944; P=np.stack([.42*np.cos(t*1.2),.23-.16*np.clip(t*3,0,1),.42*np.sin(t*1.2)+t*.10],1); V.tube(P+np.stack([.028*np.cos(b)*np.cos(t*1.2),.028*np.sin(b),.028*np.cos(b)*np.sin(t*1.2)],1),.034,.004)
    V.bake('rope',3400,.16)
def axe():
    # a pendulum blade as wide as the bridge: crescent, engraved, chipped along the edge
    V=Vol([-2.72,-1.62,-.62],[2.72,4.42,.62],.0235); x,y,z=V.ax(); C=1.05; r=np.sqrt(x*x+(y-C)**2); a=np.arctan2(x,-(y-C)); n1=V.noise(.34,3); n2=V.noise(.11,4); R0=2.50-np.clip(n1-.95,0,1)*.16-np.clip(n2-1.5,0,1)*.05
    th=.020+.125*np.clip((R0-r)/.62,0,1)**.75+.045*np.clip((1.5-r)/1.1,0,1); d=np.maximum(r-R0,(np.abs(z)-th)*.92)
    for s in(-1,1): d=np.maximum(d,1.60-np.sqrt((x-s*1.86)**2+(y-2.02)**2)) # what makes it a crescent
    d=np.maximum(d,y-1.75-.0*x); V.F=np.minimum(V.F,d).astype(np.float32)
    for rr,w in((2.02,.030),(1.90,.016)): V.F=np.maximum(V.F,-np.maximum(np.maximum(np.abs(r-rr)-w,(th-.030)-np.abs(z)),np.abs(a)-1.16)).astype(np.float32)
    for s in(-1,1): # letters nobody taught you
        for i in range(17):
            t=(i-8)*.132; g=R(i*3+1); c=np.array([math.sin(t),-math.cos(t)]); u=np.array([math.cos(t),math.sin(t)]); q=lambda e,f:(c[0]*(1.62+f)+u[0]*e,C+c[1]*(1.62+f)+u[1]*e,s*.158)
            for _ in range(3): V.tube([q(g.uniform(-.05,.05),g.choice([-.11,0,.11])),q(g.uniform(-.05,.05),g.choice([-.11,.04,.11]))],.0165,.004,1)
    V.ell((0,1.12,0),(.60,.60,.25),k=.06); V.torus((0,1.12,.19),(.36,.045,1),k=.02); V.torus((0,1.12,-.19),(.36,.045,1),k=.02); V.ell((0,1.12,0),(.25,.17,.33),k=.02); V.box((0,1.12,0),(.030,.135,.42),k=.008,op=1,rd=.01)
    for i in range(12): b=i/12*6.283; V.ell((math.cos(b)*.50,1.12+math.sin(b)*.50,0),(.036,.036,.235),k=.01)
    V.cyl((0,2.40,0),(.150,1.02),k=.05,rd=.02)
    for i in range(9): V.torus((0,1.80+i*.135,0),(.150,.036,1),rot(math.pi/2+.10,0,0),.02)
    V.cyl((0,3.22,0),(.265,.13),k=.03,rd=.05); V.cyl((0,3.05,0),(.215,.05),k=.02,rd=.03); V.torus((0,3.75,0),(.40,.120,1),k=.05); V.F+=V.noise(.20,8)*.0045+np.clip(V.noise(.13,9)-1.25,0,1)*.018; V.bake('axe',6200,.55,hard=42)
def bridges():
    for nm,sd in(('bridgeA',7),('bridgeB',14),('bridgeC',21)):
        g=R(sd); w=lambda a: g.uniform(-a,a); B=[((0,-.62,0),(.93,.40,1.80),None,.01,2.)]
        for k in range(3): # paving
            z0=-1.2+k*1.2; xs=np.cumsum([g.uniform(.6,1.1) for _ in range(3)]); xs=np.concatenate([[0],xs])/xs[-1]*2.44-1.22
            for a,b in zip(xs[:-1],xs[1:]): B.append((((a+b)/2,-.125+w(.012),z0+w(.01)),((b-a)/2-.012,.135,.588),rot(w(.012),w(.008),w(.012)),.028,.5))
        for s in(-1,1): # what is left of the parapet, and two courses of wall
            z0=-1.8
            while z0<1.75:
                l=min(g.uniform(.5,1.0),1.8-z0)
                if g.random()<.52 and l>.35: hh=g.uniform(.06,.22); B.append(((s*1.105+w(.012),hh+.005,z0+l/2),(.115,hh,l/2-.018),rot(w(.02),w(.03),w(.02)),.026,.4))
                z0+=l
            for c in range(2):
                z0=-1.8-(.3 if c else 0)
                while z0<1.78:
                    l=g.uniform(.55,.95); a,b=max(z0,-1.8),min(z0+l,1.8); z0+=l
                    if b-a>.08: B.append(((s*(.955+g.uniform(0,.022)),-.43-c*.335,(a+b)/2),(.055,.158,(b-a)/2-.010),rot(w(.010),w(.010),w(.010)),.022,.5))
        n=13
        for i in range(n): # arch ring
            t=(i+.5)/n*math.pi; zc,yc=1.50*math.cos(t),-3.35+2.48*math.sin(t); tn=math.atan2(2.48*math.cos(t),-1.50*math.sin(t)); L=math.hypot(1.50*math.sin(t),2.48*math.cos(t))*math.pi/n/2; B.append(((w(.012),yc,zc),(1.0+g.uniform(0,.02),.185,L-.014),rot(-tn+math.pi,0,0) if False else rot(-tn,0,0),.026,.6))
        for i in range(n): # what fills the corners between arch and pier
            t=(i+.5)/n*math.pi; zc,yc=1.50*math.cos(t),-3.35+2.48*math.sin(t); o=abs(zc)+.10
            if o<1.72: B.append(((0,(yc+(-.9))/2 if yc>-1.3 else yc+.22,math.copysign((o+1.79)/2,zc)),(.90,max(.30,(-.9-yc)/2 if yc>-1.3 else .40),(1.79-o)/2),None,.008,1.2))
        for s in(-1,1): # piers, coursed for as far down as anyone will see
            y0=-3.45
            for j in range(9): hh=g.uniform(.24,.33); B.append(((w(.012),y0-hh,s*1.62),(.985+w(.02),hh-.010,.20),rot(0,w(.010),w(.008)),.026,.7)); y0-=2*hh
            B.append(((0,(y0-30)/2,s*1.62),(.96,(-30-y0)/-2 if False else (y0+30)/2,.19),None,.02,40.)); B.append(((0,-2.2,s*1.72),(.90,1.5,.085),None,.01,2.))
        boards(nm,B,.034,.75,.25)
def croc():
    # something crocodilian that has been lying in the lake for a very long time. Head toward -x
    V=Vol([-2.98,-.78,-1.18],[2.98,.80,1.18],.0195); r=R(5)
    V.ell((.10,-.10,0),(1.25,.47,.64)); V.ell((-.62,-.09,0),(.75,.38,.54),k=.18); V.ell((.95,-.10,0),(.85,.40,.52),k=.2)
    tx=np.linspace(1.3,2.86,18); V.tube(np.stack([tx,-.10+.05*np.sin((tx-1.3)*2.2),.16*np.sin((tx-1.3)*2.4)],1),np.interp(tx,[1.3,2.1,2.86],[.34,.18,.035]),.16)
    V.ell((-1.42,-.02,0),(.52,.27,.40),k=.16); V.box((-2.10,-.045,0),(.66,.125,.205),k=.12,rd=.10); V.ell((-1.75,.0,0),(.34,.18,.28),k=.12); V.ell((-2.62,.075,0),(.15,.095,.15),k=.05); V.ell((-1.90,.095,0),(.42,.055,.055),k=.05)
    for s in(-1,1):
        V.ell((-1.46,.235,s*.215),(.19,.115,.105),k=.05); V.ell((-1.20,.215,s*.27),(.13,.085,.08),k=.04); V.ell((-1.70,.150,s*.180),(.10,.065,.06),k=.04)
        for c,q in(((-1.485,.275,s*.265),.070),((-1.215,.245,s*.318),.050),((-1.715,.175,s*.214),.040)): V.ell(c,(q,)*3,k=.008,op=1)
        V.ell((-1.33,-.10,s*.30),(.32,.13,.13),k=.06); V.tube([(-2.70,.135,s*.055),(-2.66,.06,s*.06)],[.028,.02],.01,1)
        for x0,l in((-.72,.36),(.82,.44)): # legs folded against the flanks
            V.tube(spline([(x0,-.12,s*.46),(x0+.16,-.20,s*.80),(x0-.12,-.36,s*.98),(x0-.34,-.46,s*.90)],10),[.17,.16,.14,.13,.12,.11,.10,.09,.085,.08],.08)
            for q in(-1,0,1): V.tube([(x0-.32,-.46,s*.90),(x0-.52,-.50+.02*abs(q),s*(.90+q*.09)),(x0-.62,-.54,s*(.90+q*.13))],[.045,.032,.006],.03)
    V.box((-2.16,-.098,0),(.74,.014,.40),k=.02,op=1)
    for s in(-1,1): # teeth that do not quite fit
        for i in range(15):
            x=-2.70+i*.078; w=.165+.050*min(1,i/9); L=r.uniform(.055,.12); V.tube([(x,-.075,s*w),(x+.004,-.075-L,s*(w+.022))],[.021,.003],.006)
            if i%2: V.tube([(x+.04,-.125,s*(w-.004)),(x+.04,-.125+r.uniform(.05,.10),s*(w+.026))],[.019,.003],.006)
    G=lambda q: float(ndi.map_coordinates(V.F,((np.array(q)-V.lo)/V.h).reshape(3,1),order=1,mode='nearest')[0])
    for w,h,st in((0,.085,.150),(.15,.105,.165),(-.15,.105,.165),(.33,.075,.175),(-.33,.075,.175),(.48,.05,.19),(-.48,.05,.19)): # keeled plates down the back, set into the surface wherever it is
        x=-1.02+abs(w)*.2
        while x<2.70:
            f=np.interp(x,[-1,-.2,1.2,2.0,2.7],[.62,1,.86,.40,.12]); z=w*f+(.16*math.sin((x-1.3)*2.4) if x>1.3 else 0); y=.72
            while y>-.4 and G((x,y,z))>.004: y-=max(.006,.8*G((x,y,z)))
            if y>-.2: q=h*(.55+.6*f)*r.uniform(.8,1.15); V.tube([(x-.075,y-.03,z),(x+.045,y+q*.62,z*1.02),(x+.085,y-.01,z)],[.030,.012,.020],.030)
            x+=st*(.72+.42*f)
    V.F+=np.clip(V.noise(.060,31),-1.2,1.6)*.0052+V.noise(.22,32)*.007+np.clip(.045-np.abs(V.noise(.16,33)),0,1)*.16*np.clip(1-np.abs(V.F)/.05,0,1); V.F=np.maximum(V.F,-.60-V.ax()[1]); V.bake('croc',6400,.42)
def altar():
    V=Vol([-1.46,-1.02,-1.46],[1.46,.20,1.46],.0235); x,y,z=V.ax(); r=np.sqrt(x*x+z*z); a=np.arctan2(z,x); V.cyl((0,-.48,0),(1.17,.54),rd=.03); V.cyl((0,-.085,0),(1.33,.135),k=.02,rd=.045); V.cyl((0,-.95,0),(1.30,.12),k=.03,rd=.05)
    for i in range(18): t=i/18*6.283; M=rot(0,-t+math.pi/2,0); V.box((math.cos(t)*1.20,-.50,math.sin(t)*1.20),(.135,.20,.085),M,.02,1,.02); V.ell((math.cos(t)*1.13,-.50,math.sin(t)*1.13),(.060,.13,.060),k=.02)
    V.ell((1.18,.02,.62),(.24,.20,.26),k=.05,op=1); V.ell((-.70,.02,-1.16),(.30,.16,.20),k=.05,op=1); wear(V,.0060,140,.34,.09,.75,.045,2.0,.005); V.bake('altar',3800,.40,hard=50)
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
