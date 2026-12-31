# The Endless Loom: the one who weaves, what it weaves with, and the ones it has finished.
import sys; from vol import *; from figures import hand, weather, drape, hood, sleeve
R=np.random.default_rng
def weaver(): # 96 tall. No feet: the robe simply becomes the forest. Faces +z
    V=Vol([-29,-1,-22],[29,122,27],.36); g=R(4); H=70
    drape(V,0,H,[(-1,0,-4,25,17),(10,0,-3,20,14),(26,0,-1.5,14.5,10.5),(42,0,0,11.5,8.6),(54,0,1,12.4,8.0),(61,0,1.5,10.2,7.0),(66,0,2.4,5.6,5.0)],[(9,.8),(15,.6),(27,.32)],3,k=1.2,amp=.13)
    V.tube([(-11,57.5,.6),(0,61,1),(11,57.5,.6)],[4.4,5.2,4.4],3.5)
    P=hood(V,(0,73.5,3.2),8.4,.30,.9,.10)
    # the mask: a plate with one great socket in it and a ring of lesser ones, and a mouth somebody sewed shut
    M=rot(.30); T=lambda x,y,z: np.array([0,73.2,5.2])+M@np.array([x,y,z],float); V.ell(T(0,.2,1.6),(5.0,7.6,2.4),M,.3); V.ell(T(0,2.2,4.1),(2.35,2.35,1.6),M,.25,1); V.torus(T(0,2.2,3.7),(2.55,.36,1),M,.2)
    for i in range(9):
        a=math.radians(-30+i*30); x,y=3.65*math.cos(a)*1.0,2.2+3.75*math.sin(a); V.ell(T(x,y,3.2-.45*abs(math.cos(a))),(.72,.52,.9),M@rot(0,0,a),.12,1)
    V.tube([T(x,-4.35+.22*math.sin(x*2),3.15-.06*x*x) for x in np.linspace(-2.6,2.6,14)],.20,.15,1)
    for i in range(9): x=-2.4+i*.6; V.tube([T(x-.12,-3.75,3.35-.06*x*x),T(x+.12,-4.95,3.10-.06*x*x)],.13,.05)
    for i in range(11): # needles through the cowl
        a=(i/10-.5)*2.5; L=30+9*math.cos(a*1.3)+(i%2)*6; c=np.array([0,77,-3.5]); d=np.array([math.sin(a),math.cos(a),-.10]); V.tube([c+d*6,c+d*L*.6,c+d*(L-2)],[.55,.50,.12],.4); V.ell(c+d*(L*.62),(1.25,1.25,1.25),k=.2) if i%2 else V.torus(c+d*(L*.60),(1.1,.32,1),rot(0,0,-a),.1)
    for i in range(46): # threads falling from the hood and shoulders
        a=g.uniform(-1.9,1.9); q=np.array([math.sin(a)*g.uniform(8,12.5),g.uniform(56,66),1+math.cos(a)*8.5]); L=g.uniform(10,34); V.tube(spline([q,q+[a*1.2,-L*.5,1.6],q+[a*2.0+g.uniform(-1,1),-L,.8]],9),np.linspace(.42,.16,9),.7)
    weather(V,9,.10,.06); V.bake('weaver',26000,12)
def warm(): # one of its many arms, reaching forward and down, a thread pinched between two fingers. Shoulder at the origin
    V=Vol([-9,-37,-6],[11,6.5,35],.215); P=[(0,0,0),(4.5,-5.5,9),(5.2,-12,18.5)]; g=R(6); V.tube(spline(P,14),np.linspace(2.5,1.9,14)); sleeve(V,(0,0,0),(4.0,-5.2,8.4),(5.1,-10.4,16.6),4.6,3,.70,.12)
    V.tube(spline([(4.4,-6.5,11),(5.2,-12,18.5)],8),np.linspace(1.35,1.20,8),.1); V.tube(spline([(5.2,-12,18.5),(3.0,-17.5,23.5),(0,-22.5,27.5)],14),np.linspace(1.25,.80,14),.5); V.ell((5.2,-12,18.4),(1.6,1.45,1.6),k=.6)
    for i in range(14): t=g.uniform(.1,.95); q=np.array([4.5*t,-10*t-1.5,16*t]); L=g.uniform(4,13); V.tube(spline([q,q+[g.uniform(-1,1),-L*.5,.3],q+[g.uniform(-1.5,1.5),-L,g.uniform(-1,1)]],8),np.linspace(.42,.07,8),.5)
    hand(V,rot(math.pi-.75,0,0),(0,-23.2,28.0),3.1,(.62,.95,.62,.30),.05,1.55,(.72,.62,.42),.12,.6,True)
    n=V.fbm(3.2,5,3,aniso=(.8,1.8,1.)); V.F+=n*.05; V.bake('warm',6400,4)
def doll(): # it hangs from its strings and waits to be moved. 2.3 tall, feet just off the floor
    V=Vol([-1.0,-.05,-.75],[1.0,2.62,.95],.0145); g=R(12); x,y,z=V.ax()
    drape(V,0,1.6,[(.42,0,0,.50,.40),(.70,0,0,.42,.33),(1.05,0,0,.27,.21),(1.35,0,.01,.29,.19),(1.52,0,.01,.18,.14)],[(6,.8),(10,.5),(16,.3)],7,k=.04,amp=.13)
    V.tube([(-.22,1.44,0),(0,1.50,.0),(.22,1.44,0)],[.10,.12,.10],.06); V.tube([(0,1.48,0),(.02,1.66,.01)],[.075,.065],.03)
    M=rot(.12,.05,.16); T=lambda a,b,c: np.array([.04,1.93,.03])+M@np.array([a,b,c],float); V.ell(T(0,0,0),(.30,.315,.275),M,.03); V.ell(T(0,-.13,.05),(.235,.20,.225),M,.10)
    for s in(-1,1): # buttons
        c=T(s*.118,.035,.238); V.cyl(c,(.078,.020),M@rot(math.pi/2-.10,0,-s*.42),.006,rd=.010); [V.cyl(c+M@np.array([a,b,.018]),(.0135,.05),M@rot(math.pi/2,0,0),.002,1) for a in(-.024,.024) for b in(-.024,.024)]
    V.tube(spline([T(-.15,-.12,.235),T(-.05,-.155,.268),T(.06,-.150,.268),T(.16,-.105,.232)],10),.011,.008,1)
    for i in range(7): a=-.135+i*.045; V.tube([T(a-.008,-.10-.01*math.cos(a*14),.262-.9*a*a),T(a+.008,-.185-.01*math.cos(a*14),.250-.9*a*a)],.0085,.004)
    V.tube([T(.02,-.02,.27),T(-.005,-.07,.292)],[.022,.028],.02)
    for i in range(64): # hair of wool
        a=g.uniform(0,6.28); q=math.sqrt(g.uniform(0,1))*.9; p=T(math.cos(a)*.27*q,.24+.08*(1-q)-.05*q,math.sin(a)*.25*q-.05); L=g.uniform(.25,.62); o=np.array([math.cos(a)*.16,-L,math.sin(a)*.13-.04])
        if math.sin(a)>.35: L*=.28; o=np.array([math.cos(a)*.10,-L*.6,.04])
        V.tube(spline([p,p+[o[0]*.8,.03-L*.22,o[2]*.8],p+o],7),np.linspace(.030,.020,7),.018)
    for s,(e,w) in((-1,((-.52,1.22,.10),(-.58,1.62,.36))),(1,((.50,1.05,.16),(.44,1.02,.56)))): # arms, held up by nothing you can see
        A=np.array([s*.24,1.42,0]); e=np.array(e); w=np.array(w); V.tube([A,(A+e)/2,e],[.075,.062,.055],.03); V.tube([e,(e+w)/2,w],[.055,.060,.075],.02); V.torus(e,(.060,.014,1),rot(math.pi/2,0,s*.3),.01); d=(w-e)/np.linalg.norm(w-e); V.ell(w+d*.05,(.062,.062,.062),k=.03); [V.tube([w+d*.05,w+d*.15+np.array([(q-1)*.045,-.02,.02])],[.030,.020],.02) for q in range(3)]
        for q in range(9): a=q*.698; V.tube([w-d*.02+.075*np.array([math.cos(a),math.sin(a)*.5,-math.sin(a)*.5]),w-d*.02+.13*np.array([math.cos(a),math.sin(a)*.5-.10,-math.sin(a)*.5])],[.014,.004],.006)
    for s in(-1,1): V.tube(spline([(s*.13,.62,.02),(s*.14,.36,.05+.03*s),(s*.15,.14,.02)],8),[.070,.064,.056,.056,.052,.050,.050,.050],.03); V.ell((s*.155,.085,.055),(.062,.055,.115),rot(.62,0,0),.03); V.torus((s*.145,.33,.04),(.066,.010,1),rot(math.pi/2),.006)
    for a0,b0 in(((-.18,1.20,.19),(-.10,.78,.30)),((.10,1.30,.17),(.24,.62,.34))): # seams that were closed in a hurry
        a0,b0=np.array(a0),np.array(b0); [V.tube([a0+(b0-a0)*t+[-.035,.008,.02],a0+(b0-a0)*t+[.035,-.008,.02]],.0085,.005) for t in np.linspace(0,1,8)]
    V.F+=np.abs(np.sin(y*150)*np.sin((x+z)*150)).astype(np.float32)*.0016; V.bake('doll',8600,.34)
def grub(): # a silkworm that was never told to stop. Faces +x, neck at the origin
    V=Vol([-1.5,-1.25,-1.25],[2.3,1.35,1.25],.0245); g=R(7)
    for i in range(4): V.ell((-1.2+i*.52,0,0),(.48,.92+.03*i,.90),k=.10)
    V.ell((.95,.06,0),(.92,.86,.82),k=.14); V.ell((1.55,-.22,0),(.45,.50,.52),k=.20)
    for s in(-1,1):
        V.tube(spline([(1.55,-.40,s*.34),(2.05,-.36,s*.44),(2.22,-.46,s*.08)],9),np.linspace(.17,.02,9),.06); V.tube(spline([(1.40,-.60,s*.20),(1.85,-.72,s*.30),(1.98,-.72,s*.06)],8),np.linspace(.12,.02,8),.05)
        for i,(a,b,r) in enumerate(((.30,.72,.20),(.62,.60,.155),(.05,.60,.14),(.46,1.02,.13),(.80,.92,.10),(-.20,.86,.11))): d=np.array([math.cos(b)*math.cos(a),math.sin(a)+.05,math.sin(b)*math.cos(a)*s]); d/=np.linalg.norm(d); c=np.array([.95,.06,0])+d*[.92,.86,.82]; V.ell(c-d*.03,(r*1.25,)*3,k=.05); V.ell(c+d*r*.75,(r*.92,)*3,k=.02,op=1); V.ell(c+d*r*.30,(r*.72,)*3,k=.01)
    for i in range(130): a=g.uniform(0,6.28); px=g.uniform(-1.4,1.1); d=np.array([-.25,math.sin(a),math.cos(a)]); r0=.90; p=np.array([px,0,0])+d*[1,r0,r0*.97]; L=g.uniform(.12,.34); V.tube([p-d*.05,p+d*L*.6+[-.03,0,0],p+d*L+[-.12,-.02,0]],[.035,.022,.008],.03)
    V.F+=V.fbm(.5,3,2)*.012; V.bake('grub',4800,.6)
def shears(): # one half. Pivot at the origin, blade 15.4 down, ring 8 up
    V=Vol([-3.2,-15.9,-.62],[4.3,9.6,.62],.052); x,y,z=V.ax(); t=np.clip(-y/15.4,0,1); w=np.interp(t.ravel(),[0,.05,.5,.92,1],[1.15,1.25,1.02,.42,.03]).reshape(t.shape); c=.20-.55*t; edge=(x-(c-w)); thick=np.minimum(.30*np.clip(edge/(w*1.3),0,1)**.8+.015,.30)*(1-.35*t); d=np.maximum(np.maximum(np.abs(x-c)-w,np.abs(z)-thick)*.8,np.maximum(y-.6,-y-15.45)); V.F=np.minimum(V.F,d).astype(np.float32)
    V.cyl((0,0,0),(1.42,.36),rot(math.pi/2),.10,rd=.08); V.cyl((0,0,0),(.62,.52),rot(math.pi/2),.02,rd=.06); V.box((0,0,.52),(.46,.08,.08),k=0,op=1)
    V.tube(spline([(.1,.6,0),(.75,2.2,0),(1.25,3.8,0)],10),np.linspace(.62,.42,10),.35); V.torus((1.55,6.2,0),(2.05,.42,1.0),None,.35); V.torus((1.55,6.2,0),(1.62,.10,1),None,.05)
    for q in(-6.5,-9.5): V.ell((c.mean()*0+.05-.55*(-q/15.4),q,.30),(.34,.72,.10),k=.02,op=1); V.ell((.05-.55*(-q/15.4),q,-.30),(.34,.72,.10),k=.02,op=1)
    V.bake('shears',2800,1.2,hard=42)
def needleeye(): # the gate. The eye of a needle, buried to just under its widest point. 22 wide at the floor, 44 high inside
    V=Vol([-18.5,-3.6,-4.4],[18.5,70,4.4],.175); x,y,z=V.ax()
    for s in(-1,1): V.tube(spline([(s*11.6,-6,0),(s*13.6,4,0),(s*14.6,13,0),(s*13.6,24,0),(s*10.2,35,0),(s*5.4,45,0),(s*1.6,52.5,0)],40),np.interp(np.linspace(0,1,40),[0,.3,.7,1],[2.0,2.15,2.5,3.0]),1.6)
    V.tube([(0,50,0),(0,58,0),(0,71,0)],[3.6,4.3,3.9],3.2); fz=np.abs(z)-2.55; V.F=np.maximum(V.F,-(-fz)*1.0 if 0 else fz*.9).astype(np.float32) # flattened a little on both faces
    for q in(-1,1): V.tube(spline([(0,53.5,q*2.75),(0,60,q*2.7),(0,69,q*2.95)],10),np.interp(np.linspace(0,1,10),[0,.3,1],[.2,1.35,.9]),.5,1)
    for i in range(6): V.torus((.0,51.2+.0*i,0),(3.3,.0,1)) if 0 else None
    for q in(-1,1): # where the thread has run, over and over
        for i,yy in enumerate((40.5,43.2,45.6)): V.tube([(q*(7.6-.95*(i+0)*1.1),yy-1.2,-4),(q*(7.6-.95*(i+0)*1.1)-q*.2,yy-1.0,4)],[.55,.55],.35,1)
    V.F+=V.fbm(7,3,2)*.045+np.clip(V.noise(1.4,8)-1.7,0,1)*.06; V.bake('needleeye',8000,6)
def moth(): # just the body. Faces -x
    V=Vol([-1.55,-.55,-.85],[1.35,.95,.85],.0185); g=R(8); V.tube(spline([(1.2,-.12,0),(.5,0,0),(-.1,.06,0)],12),np.linspace(.10,.27,12)); V.ell((-.42,.08,0),(.42,.33,.34),k=.10); V.ell((-.92,.04,0),(.21,.20,.22),k=.05); [V.ell((-1.0,.09,s*.15),(.115,.115,.10),k=.01) for s in(-1,1)]
    for i in range(7): V.torus((.95-i*.17,-.09+.018*i,0),(.105+.024*i,.030,1),rot(0,math.pi/2,0),.03)
    for i in range(240): a=g.uniform(0,6.28); px=g.uniform(-.78,.10); d=np.array([.35,math.sin(a),math.cos(a)]); p=np.array([px,.08,0])+d*[0,.28,.29]; L=g.uniform(.08,.20); V.tube([p-d*.03,p+d*L],[.024,.006],.02)
    for s in(-1,1):
        P=spline([(-1.02,.20,s*.08),(-1.25,.50,s*.30),(-1.42,.62,s*.72)],12); V.tube(P,np.linspace(.022,.008,12),.01)
        for i in range(2,12): V.tube([P[i],P[i]+np.array([-.10,-.02,s*.02])*(1.3-i*.06)],[.010,.003],.004); V.tube([P[i],P[i]+np.array([.08,.03,s*.06])*(1.3-i*.06)],[.010,.003],.004)
        for i in range(3): V.tube(spline([(-.55+i*.20,-.15,s*.18),(-.55+i*.26,-.32,s*.46),(-.60+i*.36,-.50,s*.52)],7),np.linspace(.035,.012,7),.01)
    V.bake('moth',3600,.35)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
