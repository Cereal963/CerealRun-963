import sys; from vol import *; from figures import hand, weather
from env import strands
R=np.random.default_rng
def cathedral():
    V=Vol([-46,-58,-34],[46,128,30],.50); r=R(2); G=rot
    V.box((0,22,-6),(17,30,24),rd=.4); V.prim(1,(0,52,-6),(12.2,12.2,23.6),rot(0,0,math.pi/4),.3,0,.3); V.box((0,14,-6),(25,22,22),rd=.4)
    for s in(-1,1):
        V.box((s*25,34,8),(9.2,44,9.6),rd=.4); V.box((s*25,72,8),(7.8,9,8.2),rd=.3)
        for q in range(3): V.box((s*25,-8+q*29,8),(10.2,1.2,10.6),rd=.3)
        V.box((s*25,81.5,8),(9.0,1.3,9.4),rd=.3)
        V.tube([(s*25,80,8),(s*25,121,8)],[8.0,.35],.4)
        for a in range(4): cx,cz=s*25+(7.6 if a%2 else -7.6),8+(8 if a//2 else -8); V.tube([(cx,72,cz),(cx,90,cz),(cx,99,cz)],[1.5,1.3,.12],.4)
        for q in range(5): # flying buttresses
            z=-25+q*8.4; V.box((s*33,12,z),(1.7,24-q*.4,1.7),rd=.2); V.tube([(s*33,36,z),(s*33,43,z)],[1.5,.1],.3); V.tube(spline([(s*33,32,z),(s*27,38.5,z),(s*17,42,z)],10),[1.0]*10,.4); V.tube(spline([(s*33,20,z),(s*27,26,z),(s*17,30,z)],10),[.9]*10,.4)
        for q in range(6): V.tube([(s*(2.2+q*2.9),67.5-q*2.95,18.4),(s*(2.2+q*2.9),73-q*2.95,18.4)],[.9,.1],.3)
    V.box((0,24,17.6),(16,34,2),rd=.3)
    for x,w,h in((0,5.2,13),(-10.6,3.0,9),(10.6,3.0,9)):
        for i in range(3): V.gothic((x,-8,20),(w-i*.75,h-i*.3,2.4+(2-i)*1.0),k=.1,op=1)
    V.gothic((0,-8,16),(3.0,12,8),k=.1,op=1)
    V.cyl((0,46,19),(10.4,3),rot(math.pi/2),.15,1); V.torus((0,46,18.2),(9.7,.62,1),k=.2); V.torus((0,46,18.2),(5.4,.42,1),k=.2); V.torus((0,46,18.2),(2.0,.42,1),k=.2)
    for i in range(16): a=i/16*6.283; V.tube([(math.cos(a)*2,46+math.sin(a)*2,18.2),(math.cos(a)*9.8,46+math.sin(a)*9.8,18.2)],.33,.2)
    for i in range(16): a=(i+.5)/16*6.283; V.torus((math.cos(a)*7.6,46+math.sin(a)*7.6,18.2),(1.35,.26,1),k=.15)
    for s in(-1,1):
        for y,h in((2,13),(32,13),(60,12)):
            for dx in(-3.4,3.4): V.gothic((s*25+dx,y,18),(1.75,h,4.2),k=.1,op=1); V.gothic((s*25+dx,y,-2),(1.75,h,4),k=.1,op=1)
            V.gothic((s*34.6,y,8),(1.8,h,4),rot(0,math.pi/2),.1,1)
        for q in range(4): V.gothic((s*24,-2,-21+q*8.4),(2.1,14,3),rot(0,math.pi/2),.1,1); V.gothic((s*16.8,30,-21+q*8.4),(2.0,8,3),rot(0,math.pi/2),.1,1)
    for i in range(80): # torn foundations
        x,z=r.uniform(-34,34),r.uniform(-28,17); L=r.uniform(8,30)*(1-abs(x)/48)*1.35; V.tube([(x,-7,z),(x+r.uniform(-3,3),-9-L*.6,z+r.uniform(-3,3)),(x*.8+r.uniform(-3,3),-9-L,z*.8)],[r.uniform(4,7.5),r.uniform(2,4),.3],2.5)
    for i in range(16): c=(r.choice([-1,1])*r.uniform(14,38),r.uniform(18,104),r.uniform(-28,18)); V.ell(c,(r.uniform(3,8),r.uniform(3,9),r.uniform(3,8)),rot(*r.uniform(0,3,3)),.5,1)
    V.F+=V.noise(9,3)*.10+V.fbm(2.6,7,2)*.13; c=np.abs(V.noise(7,17)); V.F+=np.clip(.05-c,0,1)*8*np.clip(1-np.abs(V.F)/1.2,0,1); V.bake('cathedral',44000,9)
def strider():
    V=Vol([-27,-62,-46],[27,24,46],.62); r=R(5)
    V.ell((0,0,-4),(15,11,28)); V.ell((0,6,-14),(12,11,17),k=6); V.ell((0,-3,20),(9.5,8,13),k=8); V.tube(spline([(0,-2,26),(0,-9,35),(0,-20,38)],10),np.linspace(7,4.6,10),5); V.ell((0,-25,38),(6.2,9.5,5.6),k=4)
    for i in range(9): V.tube(spline([(0,9-abs(i-3)*.5,-30+i*6.5),(0,15-abs(i-3)*.9,-33+i*6.5),(0,18-abs(i-3)*1.3,-39+i*6.5)],7),np.linspace(2.6,.2,7),2.2)
    for sx in(-1,1):
        for z in(-22,-7,8,20): V.ell((sx*13.5,1,z),(6.5,6.2,6.0),k=4)
        for i in range(7): V.tube(spline([(sx*5,9,-24+i*7),(sx*13,5,-24+i*7),(sx*16,-4,-23+i*7)],9),np.linspace(1.4,1.0,9),1.2)
    for i in range(46): x,z=r.uniform(-9,9),r.uniform(-28,26); L=r.uniform(12,50)*(1-abs(z)/60); V.tube(spline([(x,-6,z),(x+r.uniform(-2,2),-8-L*.5,z+r.uniform(-3,3)),(x+r.uniform(-4,4),-8-L,z+r.uniform(-4,4))],9),np.linspace(1.5,.32,9),1.4)
    for x,y,rr in((-2.6,-21,1.7),(2.6,-21,1.7),(0,-25.5,2.1),(-3,-28.5,1.2),(3,-28.5,1.2),(0,-31.5,1.1)): V.ell((x,y,43),(rr,rr,2.4),k=.8,op=1)
    V.F+=V.noise(5,3)*.42+np.abs(V.noise(2.2,4))*.45; V.bake('strider',9000,12)
def ray(): # swims along -x
    V=Vol([-3.1,-1.3,-2.5],[5.2,1.7,2.5],.040); r=R(3); x,y,z=V.ax()
    V.ell((0,0,0),(1.9,.42,.62)); V.ell((-1.35,.02,0),(.95,.34,.55),k=.3)
    span=2.2; t=np.clip(np.abs(z)/span,0,1); c0=-1.25+1.9*t**1.35; c1=1.55-.35*t+.35*np.sin(np.abs(z)*4.2)*t; mid=(c0+c1)/2; hw=(c1-c0)/2; th=.20*(1-t)**.8+.028; yy=y-.34*t**1.7; d=np.maximum(np.maximum(np.abs(x-mid)-hw,np.abs(yy)-th*np.sqrt(np.clip(1-((x-mid)/np.maximum(hw,.05))**2,.02,1))),np.abs(z)-span); h=np.maximum(.22-np.abs(V.F-d*.7),0)/.22; V.F=(np.minimum(V.F,d*.7)-h*h*.22*.25).astype(np.float32)
    V.tube(spline([(1.2,0,0),(2.6,.12,.1),(3.9,.02,-.12),(5.0,.2,.05)],16),np.linspace(.26,.025,16),.25)
    for s in(-1,1): V.tube(spline([(-1.9,.02,s*.34),(-2.5,-.06,s*.40),(-2.85,-.22,s*.20)],8),np.linspace(.13,.03,8),.12); [V.tube(spline([(-.6+i*.32,.10,s*.2),(-.35+i*.36,.24+.0*i,s*1.1),(.1+i*.30,.42,s*1.95)],9),np.linspace(.055,.02,9),.09) for i in range(5)]
    for i in range(8): V.tube([(-1.2+i*.36,.30,0),(-1.0+i*.38,.56-.02*i,0)],[.075,.012],.10)
    V.ell((-2.15,-.12,0),(.55,.13,.30),k=.06,op=1)
    for s in(-1,1): 
        for i in range(3): V.ell((-1.95+i*.36,.24+i*.02,s*(.30+i*.05)),(.10-.015*i,.08,.09),k=.03,op=1)
    V.F+=V.noise(.35,3)*.012; V.bake('ray',6000,.8)
def small():
    r=R(6); V=Vol([-1.45,-1.45,-.75],[1.45,1.45,.75],.024) # wheel of fused bones
    for z in(-.34,.34): V.torus((0,0,z),(1.08,.085,1),k=.02); 
    for i in range(18): a=i/18*6.283+r.uniform(-.05,.05); c=np.array([math.cos(a),math.sin(a),0])*1.10; V.tube([c+[0,0,-.50],c+[0,0,-.30],c+[0,0,.30],c+[0,0,.50]],[.115,.062,.062,.115],.05); V.tube([c*1.02,c*1.24],[.055,.008],.04)
    for i in range(9): a=i/9*6.283; d=np.array([math.cos(a),math.sin(a),0]); z=.2*(-1)**i; V.tube([d*.16+[0,0,z],d*.55+[0,0,z*1.2],d*1.04+[0,0,z*1.5]],[.10,.055,.10],.05)
    V.cyl((0,0,0),(.24,.52),rot(math.pi/2),.05,rd=.05)
    for i in range(4): a=i*1.571+.4; c=np.array([math.cos(a)*.70,math.sin(a)*.70,.0]); V.ell(c,(.20,.24,.20),rot(0,0,a-1.57),.05); [V.ell(c+rot(0,0,a-1.57)@np.array([s*.075,.02,z*.17]),(.055,.06,.08),k=.01,op=1) for s in(-1,1) for z in(-1,1)]
    V.F+=V.noise(.22,3)*.010; V.bake('wheel',8000,.5)
    V=Vol([-2.15,-1.05,-1.2],[2.15,.35,1.2],.030); V.box((0,-.48,0),(1.92,.48,.95),k=0,rd=.06); V.box((0,-.90,0),(1.72,.12,.80),k=.05,rd=.05); V.box((0,-.03,0),(2.0,.10,1.03),k=.02,rd=.05) # coffin with a sleeper on the lid
    V.ell((-1.35,.10,0),(.27,.17,.23),k=.08); V.ell((-.45,.09,0),(.72,.15,.40),k=.12); V.ell((.75,.08,0),(1.0,.12,.33),k=.14); V.tube([(-.95,.12,.33),(-.45,.2,.30),(-.35,.24,.02)],[.10,.09,.08],.08); V.tube([(-.95,.12,-.33),(-.45,.2,-.30),(-.35,.24,-.02)],[.10,.09,.08],.08); V.tube([(-.5,.27,0),(1.15,.22,0)],[.045,.03],.03); V.tube([(-.28,.27,-.2),(-.28,.27,.2)],.035,.02)
    for s in(-1,1):
        for i in range(7): V.gothic((-1.55+i*.52,-.85,s*.98),(.17,.40,.09),k=.02,op=1)
    V.F+=V.fbm(.35,3,2)*.012; V.bake('coffin',6500,.5)
    V=Vol([-3.3,-3.3,-1.0],[3.3,3.6,1.0],.055); V.tube([(0,3.0,0),(0,-2.1,0)],[.26,.38],0); V.tube(spline([(-2.75,-.55,0),(-2.2,-1.75,0),(0,-2.55,0),(2.2,-1.75,0),(2.75,-.55,0)],24),np.interp(np.linspace(-1,1,24),[-1,0,1],[.24,.46,.24]),.25) # anchor
    for s in(-1,1): V.prim(1,(s*2.62,-.72,0),(.62,.62,.13),rot(0,0,math.pi/4+s*.25),.08,0,.05)
    V.box((0,2.35,0),(.16,.16,.02),k=0); V.tube([(-1.35,2.3,0),(1.35,2.3,0)],[.17,.17],.1); [V.ell((s*1.42,2.3,0),(.26,.26,.26),k=.06) for s in(-1,1)]; V.torus((0,3.1,0),(.36,.10,1),k=.05)
    for i in range(70): a=r.uniform(-2.6,2.6); p=(a,-2.45+abs(a)**2*.24+r.uniform(-.3,.3),r.uniform(-.36,.36)); V.ell(p,[r.uniform(.07,.17)]*3,k=.05)
    V.F+=V.fbm(.7,4,2)*.03; V.bake('anchor',5000,1)
    for i in range(3): # broken floor slabs
        V=Vol([-1.45,-.75,-2.05],[1.45,.2,2.05],.042); n=V.noise(1.4,30+i); V.box((0,-.28,0),(1.20,.28,1.76),rd=.05); V.F+=np.clip(n*.10,-.02,.30)*np.clip((-V.ax()[1])*3+.25,0,1)+V.fbm(.5,40+i,2)*.018; c=np.abs(V.noise(1.8,50+i)); V.F+=np.clip(.05-c,0,1)*1.2*np.clip(1-np.abs(V.F)/.2,0,1); V.bake(f'slab{i}',1700,.6)
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
