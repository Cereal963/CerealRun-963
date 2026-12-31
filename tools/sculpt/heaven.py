# The Crimson Ascent: guardians, their arms and faces, the ones who ascended, and the buildings that hold them.
import sys; from vol import *; from figures import hand, weather, drape, hood, sleeve
R=np.random.default_rng
def cracks(V,size,seed,w=.05,d=6,near=1.):
    c=np.abs(V.noise(size,seed)+.3*V.noise(size*.28,seed+1)); V.F+=np.clip(w-c,0,1)*d*np.clip(1-np.abs(V.F)/near,0,1)*np.clip(V.noise(size*1.6,seed+2)*.7+.55,0,1)
def petals(V,y,R0,n,sz,tilt,up,k=.05,ph=0):
    for i in range(n):
        a=(i+ph)/n*6.2832; M=rot(0,a,0)@rot(tilt*(1 if up else -1),0,0); c=(math.sin(a)*R0,y,math.cos(a)*R0); V.ell(c,(sz[0],sz[1],sz[2]),M,k); V.tube([np.array(c)+M@np.array([0,-sz[1]*.7,sz[2]*.9]),np.array(c)+M@np.array([0,sz[1]*.85,sz[2]*.55])],[sz[2]*.22,.01],.04)
def arhat(name='arhat',mouth=False):
    # a seated guardian, headless and with its extra arms missing: those move. 7.4 to the neck
    V=Vol([-4.9,-.1,-3.7],[4.9,8.3,4.7],.047); r=R(3)
    V.cyl((0,.22,.35),(3.95,.24),k=0,rd=.08); V.cyl((0,.62,.35),(3.35,.30),k=.05,rd=.06); petals(V,.60,3.42,22,(.50,.42,.24),.75,False); petals(V,1.10,3.30,22,(.55,.52,.24),.55,True,ph=.5); V.cyl((0,1.10,.35),(3.25,.38),k=.05,rd=.08)
    for s in(-1,1):
        V.tube(spline([(s*.8,2.35,-.6),(s*2.4,2.25,.3),(s*3.55,2.0,1.35)],12),np.linspace(1.12,.86,12),.5); V.tube(spline([(s*3.5,2.0,1.4),(s*2.0,1.88,2.55),(s*-.35,1.92,2.75)],12),np.linspace(.86,.60,12),.35)
        V.ell((s*1.55,2.55,2.05),(.78,.30,.42),rot(-.35,s*.55,s*.12),.18)
        for i in range(6): t=i/5; V.tube(spline([(s*(3.9-t*.6),2.55-.2*t,.9+t*.4),(s*(2.8-t*.8),2.75-.35*t,1.9+t*.5),(s*(1.2-t*.6),2.35-.5*t,2.9+t*.12)],10),[.085]*10,.10)
    V.ell((0,3.45,.15),(1.85,1.55,1.42),k=.6); V.ell((0,5.35,.02),(2.15,1.55,1.22),k=.7); V.tube([(-2.2,6.32,-.08),(-1.0,6.85,-.10),(0,7.0,-.10),(1.0,6.85,-.10),(2.2,6.32,-.08)],[.78,.72,.80,.72,.78],.4); V.tube([(0,6.6,-.05),(0,8.2,.02)],[.80,.72],.25)
    for q in(7.25,7.50,7.75): V.torus((0,q,.0),(.76,.07,1),rot(math.pi/2-.08),.06)
    for s in(-1,1): V.ell((s*.95,5.55,.98),(.86,.62,.42),k=.35)
    # the robe: over one shoulder, gathered at the hip
    for i in range(9): t=i/8; V.tube(spline([(1.55+t*.9,6.75-t*.35,-.2),(1.1+t*.7,5.7-t*.45,1.25+t*.02),(-.2+t*.4,4.2-t*.55,1.62-t*.02),(-1.6-t*.05,3.1-t*.35,.95)],14),[.115+.04*(i%2)]*14,.13)
    for i in range(3): V.torus((0,2.72+i*.20,.10),(1.86,.13,1),rot(math.pi/2+.05),.10)
    for s in(-1,1): # praying arms
        V.tube(spline([(s*2.25,6.25,-.05),(s*2.72,5.1,.35),(s*2.58,4.05,1.10)],10),np.linspace(.66,.52,10),.35); V.tube(spline([(s*2.58,4.05,1.10),(s*1.5,4.35,1.95),(s*.42,4.95,2.30)],10),np.linspace(.52,.30,10),.20)
        V.torus((s*2.70,5.35,.30),(.60,.085,1),rot(math.pi/2-.2,0,s*.15),.04); V.torus((s*.95,4.68,2.14),(.40,.07,1),rot(0,s*1.05,0)@rot(0,0,0),.04); hand(V,rot(0,-s*math.pi/2,0)@rot(-.05,0,0),(s*.17,4.98,2.34),.80,(.04,.06,.05,.03),.03,1.05,(.10,.12,.10),.10,.25,True,side=s)
    n=25
    for i in range(n): a=(i/(n-1)-.5)*3.0; x=1.75*math.sin(a); y=6.55-2.35*math.cos(a)**1.3; z=1.02+.52*math.cos(a); V.ell((x,y,z),(.215,)*3,k=.012)
    V.ell((0,3.98,1.66),(.40,.46,.36),k=.05); [V.ell((s*.15,4.02,1.96),(.095,.11,.12),k=.01,op=1) for s in(-1,1)]; V.box((0,3.72,1.94),(.16,.03,.08),k=.01,op=1)
    if mouth: # the belly has its own opinion
        V.ell((0,3.18,1.30),(1.42,.62,1.10),k=.20,op=1); V.tube([(1.42*math.cos(a),3.20+.60*math.sin(a),1.32-.55*abs(math.cos(a))) for a in np.linspace(0,6.283,34)],.15,.12)
        for i in range(17):
            a=(i/16-.5)*2.5; x=1.16*math.sin(a); z=1.42-.45*(1-math.cos(a)); V.tube([(x,3.68-.20*abs(a),z),(x*.98,3.68-.20*abs(a)-r.uniform(.30,.44),z+.03)],[.095,.05],.02); V.tube([(x,2.70+.18*abs(a),z),(x*.98,2.70+.18*abs(a)+r.uniform(.24,.38),z+.03)],[.090,.05],.02)
        V.ell((0,2.88,1.05),(.72,.22,.62),rot(-.15),.12)
    th=np.abs(V.noise(1.0,8,(1,1.6,1))); V.F+=np.where(V.ax()[1]<3.1,np.clip(.35-th,0,1)*.10,0).astype(np.float32); cracks(V,2.6,11,.05,2.6,.35); weather(V,31,.010,.008,.10); V.cut_below(0); V.bake(name,11000,1.6)
def face(V,o=1.,eyes='half',mouth='smile',seed=0):
    # origin at the neck; the head is about 2.7 tall
    V.ell((0,1.52,-.05),(1.02,1.18,1.12)); V.ell((0,1.02,.20),(.88,.84,.86),k=.35); V.ell((0,.46,.62),(.36,.26,.34),k=.25); V.tube([(0,-.55,-.05),(0,.7,-.10)],[.74,.70],.25)
    V.tube(spline([(0,1.80,1.00),(0,1.45,1.20),(0,1.16,1.36)],8),np.linspace(.085,.125,8),.13); V.ell((0,1.14,1.27),(.135,.10,.135),k=.05); [V.ell((s*.145,1.115,1.18),(.092,.080,.11),k=.05) for s in(-1,1)]; [V.ell((s*.085,1.045,1.33),(.050,.035,.07),k=.01,op=1) for s in(-1,1)]
    for s in(-1,1):
        V.ell((s*.62,1.18,.72),(.36,.30,.30),k=.22)
        V.tube(spline([(s*.10,1.74,1.075),(s*.36,1.93,1.02),(s*.68,1.86,.82),(s*.90,1.62,.58)],12),np.linspace(.055,.030,12),.05)
        if eyes=='half': # heavy lids, lowered, with a sliver of dark left between them
            V.ell((s*.43,1.54,.80),(.40,.26,.30),k=.08,op=1); V.ell((s*.43,1.54,.84),(.31,.225,.27),k=.02); V.tube(spline([(s*.10,1.50,1.02),(s*.27,1.44,1.115),(s*.46,1.415,1.125),(s*.64,1.45,1.02),(s*.79,1.54,.84)],16),np.interp(np.linspace(0,1,16),[0,.5,1],[.018,.036,.014]),.006,1)
            V.tube(spline([(s*.10,1.535,1.03),(s*.27,1.50,1.13),(s*.46,1.48,1.145),(s*.64,1.51,1.04),(s*.80,1.58,.85)],16),[.026]*16,.018); V.tube(spline([(s*.12,1.40,1.04),(s*.30,1.35,1.105),(s*.48,1.335,1.10),(s*.66,1.385,1.0),(s*.80,1.50,.84)],16),[.024]*16,.02); V.tube(spline([(s*.12,1.68,1.03),(s*.42,1.80,1.045),(s*.78,1.69,.82)],12),[.018]*12,.02,1)
        elif eyes=='wide':
            V.ell((s*.43,1.55,.86),(.36,.30,.20),k=.06,op=1); V.ell((s*.43,1.55,.90),(.25,.25,.20),k=.01); V.ell((s*.40,1.53,1.10),(.075,.075,.06),k=.005,op=1); V.tube([(s*.43+.36*math.cos(a),1.55+.29*math.sin(a),.99-.13*abs(math.cos(a))) for a in np.linspace(0,6.283,24)],.055,.05); V.ell((s*.40,1.98,.96),(.40,.13,.20),rot(0,0,s*.42),.10)
        V.tube(spline([(s*1.02,1.80,-.02),(s*1.17,1.62,-.10),(s*1.15,1.10,-.02),(s*1.07,.52,.10),(s*1.05,.12,.12)],14),[.10,.13,.15,.15,.14,.13,.12,.12,.13,.14,.15,.15,.14,.10],.08); V.ell((s*1.10,1.45,.02),(.12,.36,.24),k=.06); V.ell((s*1.17,1.45,.08),(.07,.24,.14),k=.03,op=1); V.ell((s*1.06,.30,.12),(.20,.13,.05),k=.01,op=1)
    if mouth=='smile':
        V.tube(spline([(-.44,.86,.91),(-.22,.80,1.08),(0,.83,1.135),(.22,.80,1.08),(.44,.86,.91)],14),np.r_[np.linspace(.03,.075,7),np.linspace(.075,.03,7)],.04); V.tube(spline([(-.38,.80,.93),(0,.70,1.115),(.38,.80,.93)],14),np.r_[np.linspace(.03,.095,7),np.linspace(.095,.03,7)],.05); V.tube(spline([(-.50,.88,.88),(-.2,.765,1.13),(0,.775,1.19),(.2,.765,1.13),(.50,.88,.88)],14),[.017]*14,.01,1)
    elif mouth=='roar':
        V.ell((0,.70,1.02),(.56,.44,.55),k=.10,op=1); V.tube([(.60*math.cos(a),.72+.46*math.sin(a),1.02-.18*abs(math.cos(a))) for a in np.linspace(0,6.283,28)],.080,.07)
        for i in range(9): x=(i/8-.5)*.86; L=.26 if i in(1,7) else .13; V.tube([(x,1.10-.10*abs(x),1.06-.25*x*x),(x,1.10-.10*abs(x)-L,1.10-.25*x*x)],[.055,.012 if i in(1,7) else .035],.01); L=.24 if i in(2,6) else .11; V.tube([(x*.9,.34+.12*abs(x),.98-.25*x*x),(x*.9,.34+.12*abs(x)+L,1.03-.25*x*x)],[.052,.012 if i in(2,6) else .035],.01)
        V.ell((0,.52,.92),(.26,.09,.34),rot(.25),.05)
def curls(V,y0=1.80,step=.205,r0=.125): # tight snail curls over the skull and the knot on top
    n=0; ga=2.39996
    for (c,rad,m) in(((0,1.52,-.05),(1.05,1.21,1.15),150),((0,2.66,-.16),(.50,.40,.50),46)):
        for i in range(m):
            y=1-2*(i+.5)/m; q=math.sqrt(1-y*y); d=np.array([math.cos(i*ga)*q,y,math.sin(i*ga)*q]); p=np.array(c)+d*np.array(rad)
            if m==150 and (p[1]<y0-(.95 if p[2]<-.15 else 0)+(.38*abs(p[0])*0) or (p[2]>.55 and p[1]<2.12-.32*abs(p[0]))): continue
            V.ell(p,(r0,)*3,k=.02); V.ell(p+d*r0*.9,(r0*.34,)*3,k=.02,op=1); n+=1
def headA(): # serene. Look at the brow
    V=Vol([-1.5,-.75,-1.45],[1.5,3.2,1.65],.0175); V.ell((0,2.66,-.16),(.50,.40,.50)); face(V); curls(V); V.ell((0,1.98,1.08),(.085,.16,.08),k=.03,op=1); V.ell((0,1.98,1.05),(.055,.055,.055),k=.004); V.tube([(.10*math.cos(a),1.98+.17*math.sin(a),1.075) for a in np.linspace(0,6.283,18)],.022,.02)
    cracks(V,1.3,5,.035,1.3,.10); V.F+=V.noise(.22,41)*.0035+np.clip(V.noise(.10,42)-1.3,0,1)*.010; V.bake('headA',12000,.55)
def headB(): # wrath
    V=Vol([-1.75,-.75,-1.45],[1.75,3.65,1.75],.0225); face(V,eyes='wide',mouth='roar'); r=R(8)
    for i in range(9): a=(i/8-.5)*2.7; x,z=1.06*math.sin(a),.98*math.cos(a)-.05; V.tube([(x,2.02,z),(x*1.03,2.32,z*1.03)],[.13,.15],.06); V.tube(spline([(x,2.25,z),(x*1.10,2.70+.22*math.cos(a*2),z*1.05),(x*.96,3.02+.34*math.cos(a),z*.86)],7),np.linspace(.18,.015,7),.05); V.ell((x*1.10,2.28,z*1.10),(.085,)*3,k=.02)
    V.torus((0,2.06,-.05),(1.05,.085,1),rot(math.pi/2+.06),.04)
    for i in range(30): a=r.uniform(-2.6,2.6)+math.pi; p=np.array([math.sin(a)*.9,r.uniform(1.9,2.5),math.cos(a)*.9-.05]); d=np.array([math.sin(a)*.5,1.0,math.cos(a)*.5]); V.tube(spline([p,p+d*.45+r.normal(0,.08,3),p+d*.95+r.normal(0,.16,3)],7),np.linspace(.15,.015,7),.08)
    cracks(V,1.2,15,.040,1.4,.10); V.F+=V.noise(.22,43)*.004+np.clip(V.noise(.10,44)-1.3,0,1)*.010; V.bake('headB',11000,.55)
def headC(): # someone took the face away, and something moved in
    V=Vol([-1.5,-.75,-1.45],[1.5,3.2,2.45],.0235); V.ell((0,2.66,-.16),(.50,.40,.50)); face(V); curls(V); n=V.noise(.35,4); x,y,z=V.ax(); hole=(np.sqrt((x/.74)**2+((y-1.28)/.86)**2+((z-1.12)/.98)**2)-1)*.7+.05*n; V.F=np.maximum(V.F,-hole).astype(np.float32); r=R(12)
    for i,(px,py,a,b,s) in enumerate(((-.30,1.55,.2,-.25,.33),(.34,1.62,.3,.30,.31),(.02,1.12,-.15,.05,.36),(-.40,.92,-.35,-.35,.29),(.42,1.00,-.3,.38,.30),(.05,1.78,.55,.02,.27))):
        M=rot(math.pi/2-a,b*1.1,0); o=np.array([px*.75,py,.55]); d=M@np.array([0,1.,0]); V.tube([o-d*.25,o+d*.55],[.13,.085],.03); hand(V,M@rot(0,r.uniform(-1.4,1.4),0),o+d*.55,s,(.30,.45,.5,.4),.26,1.35,(.35,.5,.4),.10,.5,True,side=1 if i%2 else -1)
    cracks(V,1.0,25,.045,1.5,.10); V.F+=V.noise(.22,45)*.004+np.clip(V.noise(.10,46)-1.3,0,1)*.010; V.bake('headC',11000,.6)
def arm(): # one of many. Shoulder at the origin, reaching up; an eye in the palm
    V=Vol([-1.0,-.45,-.9],[1.1,5.6,1.0],.027); V.tube(spline([(0,-.1,0),(.10,1.0,.10),(.16,1.95,.22)],10),np.linspace(.42,.33,10)); V.tube(spline([(.16,1.95,.22),(.08,2.8,.12),(0,3.62,.02)],10),np.linspace(.33,.185,10),.12); V.ell((.17,1.95,.12),(.30,.28,.30),k=.12)
    for y,q in((.85,.42),(3.18,.265),(3.36,.255)): V.torus((.07 if y<1 else .03,y,.08),(q,.055,1),rot(math.pi/2),.03)
    hand(V,rot(-.10,0,0),(0,3.72,.02),.88,(.10,.18,.22,.18),.20,1.30,(.25,.25,.2),.10,.40,True); V.ell((0,4.32,.20),(.17,.115,.07),k=.02,op=1); V.ell((0,4.32,.17),(.095,.095,.075),k=.004); V.tube([(.19*math.cos(a),4.32+.125*math.sin(a),.235) for a in np.linspace(0,6.283,20)],.022,.02)
    cracks(V,.8,6,.045,1.4,.10); weather(V,44,.006,.004,.03); V.bake('arm',2600,.45)
def immortal(): # ascended, technically. 4.4 tall, trailing cloth instead of legs
    V=Vol([-2.75,-1.75,-1.75],[2.75,5.2,2.35],.0305); r=R(9)
    drape(V,0,4,[(-1.1,0,-.75,.30,.24),(0,0,-.50,.58,.46),(1.0,0,-.22,.60,.48),(2.0,0,-.02,.50,.36),(2.75,0,.02,.56,.36),(3.2,0,.05,.66,.36),(3.5,0,.08,.36,.27)],[(5,.9),(9,.6),(15,.35)],3,k=.05,amp=.16)
    V.tube([(-.55,3.28,.0),(0,3.52,.02),(.55,3.28,.0)],[.21,.27,.21],.14); P=hood(V,(0,4.02,.20),.50,.38,.42,.10)
    for i in range(34): a=r.uniform(0,6.28); y=r.uniform(-1.0,1.4); q=np.interp(y,[-1.1,0,1.4],[.24,.5,.52]); p=np.array([math.sin(a)*q,y,math.cos(a)*q*.8-.75+(y+1.1)*.28]); L=r.uniform(.5,1.6); V.tube(spline([p,p+[r.uniform(-.1,.1),-L*.5,-.12],p+[r.uniform(-.28,.28),-L*.85,-.45*L]],8),np.linspace(.055,.010,8),.06)
    sleeve(V,(-.60,3.22,0),(-1.30,2.85,.55),(-1.72,3.42,1.15),.46,5,.60,.12); hand(V,rot(.35,-.25,.18),(-1.76,3.50,1.22),.34,(.12,.18,.2,.16),.24,1.35,(.2,.2,.2),.10,.5,True,side=-1) # palm out
    sleeve(V,(.60,3.22,0),(1.42,2.72,.35),(2.02,2.50,1.05),.46,6,.60,.12); hand(V,rot(1.35,.35,0),(2.06,2.50,1.12),.34,(.35,.5,.4,.3),.18,1.35,(.4,.5,.4),.10,.5,True,side=1)
    for s in(-1,1): # and the ones it grew on the way up
        V.tube(spline([(s*.35,3.05,-.18),(s*1.15,3.55,-.50),(s*1.62,4.30,-.25)],12),np.linspace(.13,.075,12),.06); hand(V,rot(.15,0,-s*.25),(s*1.64,4.36,-.24),.29,(.15,.25,.3,.25),.28,1.45,(.3,.3,.2),.10,.6,True,side=s)
        V.tube(spline([(s*.32,2.65,-.20),(s*1.10,2.20,-.55),(s*1.80,1.72,-.15)],12),np.linspace(.12,.07,12),.06); hand(V,rot(2.35,0,-s*.3),(s*1.84,1.68,-.10),.28,(.2,.3,.35,.3),.28,1.45,(.3,.3,.2),.10,.6,True,side=s)
    for i in range(21): a=(i/20-.5)*3.4; V.ell((.44*math.sin(a),3.22-.72*math.cos(a)**1.2 if math.cos(a)>0 else 3.22,.20+.26*math.cos(a)),(.068,)*3,k=.01)
    V.box((0,1.72,.50),(.13,.62,.03),rot(-.10),.02,rd=.015); weather(V,45,.008,.005); V.bake('immortal',8200,.8)
def corpse(): # stands very still, arms out, a charm over its face to keep it that way. 2.6 tall
    V=Vol([-1.15,-.05,-.85],[1.15,3.35,1.75],.0195); r=R(4)
    drape(V,0,2,[(0,0,0,.52,.42),(.5,0,0,.46,.37),(1.2,0,0,.40,.29),(1.75,0,.02,.47,.28),(2.02,0,.03,.27,.20)],[(6,.8),(11,.5),(17,.3)],5,k=.04,amp=.10); V.tube([(-.36,1.86,0),(0,2.0,.02),(.36,1.86,0)],[.16,.19,.16],.10); V.tube([(0,1.95,.02),(0,2.18,.05)],[.12,.11],.05); V.ell((0,2.36,.07),(.185,.235,.205),k=.04); V.ell((0,2.24,.14),(.14,.13,.13),k=.04)
    [V.ell((s*.075,2.38,.235),(.052,.034,.05),k=.01,op=1) for s in(-1,1)]; V.box((0,2.20,.262),(.066,.017,.04),k=.008,op=1); V.tube([(0,2.36,.26),(0,2.29,.295)],[.02,.032],.02)
    V.cyl((0,2.60,.03),(.285,.030),rot(.03),.01,rd=.012); V.prim(1,(0,2.86,.01),(.175,.26,.165),rot(.03,.0,0),.02,0,.04); V.cyl((0,3.12,.0),(.10,.05),k=.02,rd=.02); V.tube([(0,3.14,0),(.02,3.27,-.02)],[.035,.012],.01) # official's hat
    for s in(-1,1): V.tube(spline([(s*.24,2.6,-.02),(s*.40,2.62,-.05),(s*.62,2.52,-.02),(s*.72,2.40,.05)],8),[.016]*8,.01); V.ell((s*.72,2.38,.05),(.05,.07,.02),k=.01)
    for s in(-1,1): sleeve(V,(s*.38,1.80,.02),(s*.36,1.80,.55),(s*.33,1.80,1.08),.27,3+s,.62,.06); hand(V,rot(math.pi/2+.10,0,0)@rot(0,math.pi,0),(s*.33,1.80,1.12),.215,(.25,.30,.35,.35),.16,1.5,(.3,.3,.2),.08,.6,True,side=-s)
    V.box((0,1.15,.31),(.15,.44,.02),rot(-.05),.01,rd=.01); weather(V,46,.005,.003); V.bake('corpse',6200,.45)
def roofF(V,x,y,z,y0,a,b,h,lift,th=.17,out=.35,pw=1.55):
    # four-sided roof with a hollow slope and corners that turn up. a: half width at the eaves, b: at the top
    ax,az=np.abs(x),np.abs(z); m=np.maximum(ax,az); c=np.minimum(ax,az)/np.maximum(m,1e-3); t=np.clip((m-b)/(a-b),0,1.4); yc=y0+h*np.clip(1-t,0,1)**pw+lift*t**2.2*c**4.5; d=np.maximum(np.abs(y-yc)-th,m-a-out*c**6)*.72; return np.maximum(d,b*.55-m).astype(np.float32)
def ridges(V,y0,a,b,h,lift,r0=.20,out=.35,pw=1.55,horn=True):
    for sx in(-1,1):
        for sz in(-1,1):
            t=np.linspace(0,1.04,16); m=b+(a-b)*t; e=out*np.clip(t,0,1)**3; P=np.stack([sx*(m+e*.7),y0+h*np.clip(1-t,0,1)**pw+lift*t**2.2+.16,sz*(m+e*.7)],1); V.tube(P,np.linspace(r0*1.05,r0*.80,16),.05)
            if horn: q=P[-1]; V.tube(spline([q-[sx*.25,.02,sz*.25],q+[sx*.20,.10,sz*.20],q+[sx*.42,.46,sz*.42],q+[sx*.38,.80,sz*.38]],8),np.linspace(r0*.85,.03,8),.05); [V.ell(q-np.array([sx*(.55+i*.42),-.10+i*.02,sz*(.55+i*.42)]),(.12,.20,.12),k=.04) for i in range(3)]
def roof(): # one storey of a pagoda: the lid. Eaves 5 out, 2.7 tall
    V=Vol([-6.2,-1.35,-6.2],[6.2,3.75,6.2],.062); x,y,z=V.ax(); V.F=np.minimum(V.F,roofF(V,x,y,z,0,5.0,2.5,2.25,1.35)); ridges(V,0,5.0,2.5,2.25,1.35); V.box((0,2.35,0),(2.62,.22,2.62),k=.08,rd=.08); V.box((0,2.62,0),(2.40,.16,2.40),k=.05,rd=.06)
    for s in(-1,1):
        for i in range(17): # rafter ends under the eaves
            u=(i/16-.5)*8.6; q=abs(u)/5.; yy=-.34+1.35*q**4.5*.72
            V.box((u,yy,s*4.05),(.11,.12,1.05),rot(s*.05,0,0),.01,rd=.02); V.box((s*4.05,yy,u),(1.05,.12,.11),rot(0,0,-s*.05),.01,rd=.02)
    V.box((0,-.55,0),(3.7,.18,3.7),k=.03,rd=.05); V.F+=V.noise(1.1,3)*.018+np.clip(V.noise(.6,4)-1.4,0,1)*.07; V.bake('roof',4600,1.6,hard=48)
def wall(): # and the room beneath it. 3.2 half width, 4 tall; windows go deep so they can be lit
    V=Vol([-4.5,-.5,-4.5],[4.5,4.75,4.5],.046); V.box((0,2.0,0),(3.05,2.05,3.05),rd=.03); V.box((0,.02,0),(3.95,.20,3.95),k=.02,rd=.05); V.box((0,4.05,0),(3.45,.20,3.45),k=.02,rd=.04); V.box((0,3.62,0),(3.24,.12,3.24),k=.01,rd=.03)
    for a in range(4):
        M=rot(0,a*math.pi/2,0); T=lambda p: tuple(M@np.array(p,float)); B=lambda c,r,k=.01,op=0,rd=.02,Q=None: V.prim(1,T(c),r,M if Q is None else M@Q,k,op,rd)
        for x in(-3.05,-1.05,1.05): V.cyl(T((x,1.95,3.08)),(.20,1.95),k=.02,rd=.03); V.cyl(T((x,.30,3.08)),(.27,.12),k=.02,rd=.03)
        for x in(-2.05,0,2.05): # lattice windows
            B((x,2.05,3.05),(.70,1.02,.62),.02,1); [B((x+q*.35,2.05,3.03),(.035,1.02,.04),0) for q in(-1.45,-.5,.5,1.45)]; [B((x,2.05+q*.40,3.03),(.70,.035,.04),0) for q in(-2,-1,0,1,2)]; B((x,.98,3.12),(.80,.08,.10)); B((x,3.12,3.12),(.80,.08,.10))
        for x in(-3.05,-1.05,1.05,3.05): # brackets
            for q in range(3): B((x,3.72+q*.20,3.22+q*.17),(.16+q*.13,.075,.18+q*.12),.01); B((x,3.80+q*.20,3.36+q*.20),(.09,.09,.09),.01)
        for i in range(12): B((-3.72+i*.677,.62,3.78),(.05,.42,.05),.005)
        B((0,1.02,3.78),(3.86,.06,.085),.01); B((0,.42,3.78),(3.86,.045,.05),.01)
    V.F+=V.noise(.8,5)*.008+np.clip(V.noise(.5,6)-1.5,0,1)*.05; V.bake('wall',6400,1.15,hard=46)
def bell(): # rung by swinging it at people. Hangs from the origin of its loop at y=4.5
    V=Vol([-1.75,-.45,-1.75],[1.75,4.85,1.75],.0275); x,y,z=V.ax(); r=np.sqrt(x*x+z*z); prof=np.interp(y.ravel(),[-.5,0,.12,.55,1.4,2.4,3.0,3.35,3.6],[1.52,1.52,1.44,1.27,1.16,1.08,.93,.62,.05]).reshape(y.shape); a=np.arctan2(z,x); prof=prof-.030*np.cos(a*8)*np.clip((.35-y)/.35,0,1); d=np.maximum((r-prof)*.9,np.maximum(-y,y-3.55)); inn=np.interp(y.ravel(),[-.5,0,.55,1.4,2.4,3.0,3.2],[1.34,1.34,1.10,.99,.90,.70,.02]).reshape(y.shape); d=np.maximum(d,-np.maximum((r-inn)*.9,y-3.15)); V.F=np.minimum(V.F,d).astype(np.float32)
    for yy,q in((.14,1.50),(.62,1.275),(1.28,1.19),(1.95,1.135),(2.86,1.00)): V.torus((0,yy,0),(q,.050,1),rot(math.pi/2),.015)
    for i in range(4):
        b=i*math.pi/2+math.pi/4
        for yy in(.95,1.62,2.4): [V.tube([(math.cos(b+dx)*1.24,yy-.27,math.sin(b+dx)*1.24),(math.cos(b+dx)*1.15,yy+.27,math.sin(b+dx)*1.15)],.028,.01) for dx in(-.12,.12)]
        for j in range(3):
            for q in range(3): c=i*math.pi/2+(q-1)*.33; yy=2.12+j*.24; rr=float(np.interp(yy,[1.4,2.4,3.0],[1.16,1.08,.93])); V.ell((math.cos(c)*rr,yy,math.sin(c)*rr),(.085,.085,.085),k=.01); V.ell((math.cos(c)*(rr+.08),yy,math.sin(c)*(rr+.08)),(.045,.045,.045),k=.01)
        c=i*math.pi/2; V.torus((math.cos(c)*1.21,.92,math.sin(c)*1.21),(.21,.035,1),rot(0,math.pi/2-c,0),.012); V.ell((math.cos(c)*1.18,.92,math.sin(c)*1.18),(.11,.11,.11),k=.02)
    for s in(-1,1): V.tube(spline([(s*.62,3.42,0),(s*.60,3.95,.05),(s*.28,4.30,0),(0,4.12,0)],12),np.linspace(.17,.12,12),.05); V.ell((s*.66,3.52,0),(.17,.15,.15),k=.05); V.tube(spline([(s*.66,3.60,0),(s*.84,3.82,.04),(s*.80,4.02,0)],6),np.linspace(.06,.015,6),.03)
    V.torus((0,4.35,0),(.28,.105,1),rot(0,math.pi/2),.05); V.ell((0,.55,0),(.24,.30,.24),k=.02); V.tube([(0,.7,0),(0,3.2,0)],.05,.02); V.F+=V.noise(.35,8)*.004+np.clip(V.noise(.22,9)-1.4,0,1)*.022; c=np.abs(V.noise(1.4,12)); V.F+=np.clip(.035-c,0,1)*2.*np.clip(1-np.abs(V.F)/.10,0,1)*(y<1.8); V.bake('bell',6400,.6,hard=48)
def lantern(): # 2.5 tall; the fire box is hollow
    V=Vol([-.86,-.06,-.86],[.86,2.72,.86],.0165); x,y,z=V.ax(); V.box((0,.09,0),(.52,.10,.52),rd=.03); V.box((0,.26,0),(.40,.08,.40),k=.02,rd=.03); V.cyl((0,.72,0),(.17,.42),k=.05,rd=.02); V.torus((0,.72,0),(.175,.035,1),rot(math.pi/2),.02); V.box((0,1.17,0),(.42,.07,.42),k=.03,rd=.02); V.box((0,1.27,0),(.48,.05,.48),k=.01,rd=.02); V.box((0,1.56,0),(.35,.26,.35),k=.01,rd=.02)
    V.box((0,1.56,0),(.27,.20,.27),k=0,op=1)
    for a in range(4):
        M=rot(0,a*math.pi/2,0); V.prim(1,tuple(M@np.array([0,1.56,.33])),(.215,.185,.12),M,.01,1,.01); [V.prim(1,tuple(M@np.array([q*.105,1.56,.33])),(.014,.19,.016),M,0,0,.005) for q in(-1,0,1)]; V.prim(1,tuple(M@np.array([0,1.56,.33])),(.22,.014,.016),M,0,0,.005)
    V.F=np.minimum(V.F,roofF(V,x,y,z,1.86,.66,.13,.40,.17,.050,.05,1.5)); ridges(V,1.86,.66,.13,.40,.17,.048,.05,1.5,False); [V.tube(spline([(sx*.66,2.03,sz*.66),(sx*.76,2.10,sz*.76),(sx*.77,2.24,sz*.77)],6),np.linspace(.05,.014,6),.02) for sx in(-1,1) for sz in(-1,1)]
    V.box((0,1.83,0),(.42,.035,.42),k=.01,rd=.01); V.cyl((0,2.33,0),(.13,.05),k=.03,rd=.02); V.ell((0,2.47,0),(.105,.12,.105),k=.03); V.tube([(0,2.52,0),(0,2.70,0)],[.05,.008],.02); V.F+=V.noise(.25,4)*.004+np.clip(V.noise(.16,5)-1.35,0,1)*.022; V.bake('lantern',3400,.42,hard=46)
def rail(): # one lane of balustrade, along z, 3.6 long
    V=Vol([-.40,-.65,-1.90],[.40,1.62,1.90],.0185); V.box((0,-.28,0),(.30,.34,1.80),rd=.04); V.box((0,.10,0),(.23,.07,1.80),k=.01,rd=.03); V.box((0,.50,0),(.085,.36,1.62),k=.01,rd=.02); V.box((0,.94,0),(.145,.075,1.62),k=.01,rd=.05)
    for i in range(4): z0=-1.18+i*.80; V.prim(1,(0,.52,z0),(.3,.17,.27),None,.03,1,.05); V.ell((0,.52,z0),(.055,.10,.055),k=.02); V.tube([(0,.32,z0),(0,.72,z0)],.035,.03)
    for z0 in(-1.62,): 
        V.box((0,.52,z0),(.20,.62,.20),k=.01,rd=.03); V.box((0,1.16,z0),(.235,.05,.235),k=.01,rd=.03); V.ell((0,1.30,z0),(.19,.15,.19),k=.03); V.ell((0,1.43,z0),(.115,.13,.115),k=.04)
        for i in range(8): a=i/8*6.283; V.ell((math.sin(a)*.165,1.28,z0+math.cos(a)*.165),(.07,.105,.035),rot(0,a,0)@rot(.35),.015)
    V.F+=V.noise(.35,4)*.006+np.clip(V.noise(.24,5)-1.3,0,1)*.045; n=V.noise(.9,8); V.F=np.maximum(V.F,(n-1.9)*.12*np.clip(1-np.abs(V.F)/.2,0,1)+V.F); V.bake('rail',2200,.42,hard=46)
def torii(): # stands over the path. 10 half width, 16 tall
    V=Vol([-14.6,-.6,-1.9],[14.6,18.8,1.9],.086); 
    for s in(-1,1): V.tube([(s*10.15,-.5,0),(s*9.75,8,0),(s*9.45,16.2,0)],[.86,.76,.70],0); V.cyl((s*10.1,.35,0),(1.25,.75),k=.06,rd=.12); V.cyl((s*10.05,1.35,0),(1.05,.30),k=.06,rd=.10); [V.torus((s*(9.98-.0*i),3.2+i*4.4,0),(.84,.10,1),rot(math.pi/2),.05) for i in range(3)]; V.box((s*9.45,16.0,0),(1.05,.22,1.0),k=.04,rd=.06)
    V.box((0,13.2,0),(11.9,.46,.40),k=.05,rd=.08); [V.box((s*11.2,13.2,0),(.20,.72,.56),k=.03,rd=.05) for s in(-1,1)]; V.box((0,14.7,0),(.95,1.25,.22),k=.04,rd=.08); V.box((0,14.7,.22),(.72,1.02,.10),k=.02,op=1,rd=.03)
    t=np.linspace(-1,1,33); V.tube(np.stack([t*13.3,16.45+1.35*np.abs(t)**3.2,0*t],1),.44,.05); 
    for q in range(33): V.box((t[q]*13.3,17.05+1.45*abs(t[q])**3.2,0),(.50,.20,1.22),rot(0,0,1.45*3.2*np.sign(t[q])*abs(t[q])**2.2/13.3),.02,rd=.05)
    V.tube(np.stack([t*13.6,17.42+1.55*np.abs(t)**3.2,0*t],1),.26,.10); [V.tube(spline([(s*13.4,18.7,0),(s*14.0,18.95,0),(s*14.25,18.55,0)],6),np.linspace(.26,.06,6),.06) for s in()]
    r=R(5); tt=np.linspace(-1,1,40); P=np.stack([tt*9.2,12.5-1.15*(1-tt**2),.52+0*tt],1); [V.tube(P+np.stack([0*tt,.20*np.cos(tt*46+q*2.09),.20*np.sin(tt*46+q*2.09)],1),.20,.03) for q in range(3)]
    V.F+=V.noise(2.2,5)*.028+np.clip(V.noise(1.1,6)-1.35,0,1)*.13; V.bake('torii',7600,2.6,hard=46)
def paifang(): # the gate at the end: four posts, three roofs. Opening 21 wide, 21 tall
    V=Vol([-24,-1.5,-6.4],[24,41,6.4],.165); x,y,z=V.ax()
    for s in(-1,1):
        V.box((s*12.6,11.5,0),(1.75,13,1.75),rd=.25); V.box((s*12.6,1.2,0),(2.6,2.2,3.0),k=.1,rd=.3); V.box((s*20.4,7.5,0),(1.25,9.2,1.35),k=.1,rd=.2); V.box((s*20.4,.8,0),(1.9,1.8,2.3),k=.1,rd=.25)
        for q in range(4): V.box((s*12.6,4.6+q*4.4,0),(2.0,.22,2.0),k=.06,rd=.1)
        V.box((s*16.6,13.4,0),(4.4,.95,.95),k=.08,rd=.15); V.box((s*16.6,16.2,0),(4.6,.55,.8),k=.08,rd=.12); V.box((s*16.6,14.8,0),(3.1,.65,.30),k=.05,rd=.08)
    V.box((0,22.8,0),(14.2,1.35,1.25),k=.1,rd=.2); V.box((0,26.6,0),(12.8,.85,1.05),k=.1,rd=.15); V.box((0,24.7,0),(3.4,1.6,.75),k=.05,rd=.15); V.box((0,24.7,.80),(2.7,1.15,.35),k=.04,op=1,rd=.08); [V.box((s*8,24.7,0),(3.6,.95,.30),k=.05,rd=.1) for s in(-1,1)]
    def rf(cx,y0,hw,hd,h,lift):
        X=(x-cx); ax=np.abs(X); az=np.abs(z); t=np.clip(az/hd,0,1.3); e=np.clip(ax/hw,0,1.2); yc=y0+h*np.clip(1-t,0,1)**1.4+lift*e**4*(.35+.65*t**1.5); d=np.maximum(np.maximum(np.abs(y-yc)-.34,ax-hw-.5*t*e**6),az-hd-.3*e**6)*.7; V.F=np.minimum(V.F,d).astype(np.float32); u=np.linspace(-1,1,25); V.tube(np.stack([cx+u*hw*1.0,y0+h+.35+lift*.35*np.abs(u)**4,0*u],1),.55,.15)
        for sx in(-1,1):
            q=np.array([cx+sx*hw,y0+h+lift*.35+.5,0]); V.tube(spline([q-[sx*.6,.3,0],q+[sx*.4,.5,0],q+[sx*.5,1.6,0],q+[-sx*.3,2.3,0]],9),np.linspace(.62,.10,9),.2)
            for sz in(-1,1): w=np.linspace(0,1.03,12); V.tube(np.stack([cx+sx*(hw*.985+.45*w*1),y0+h*np.clip(1-w,0,1)**1.4+lift*(.35+.65*w**1.5)+.25,sz*w*(hd+.25)],1),np.linspace(.34,.26,12),.1); q=np.array([cx+sx*(hw+.5),y0+lift+.3,sz*(hd+.3)]); V.tube(spline([q-[sx*.3,.1,sz*.3],q+[sx*.35,.35,sz*.25],q+[sx*.55,1.25,sz*.3]],7),np.linspace(.32,.05,7),.1)
        for i in range(int(hw*2.2)): u=(i+.5)/int(hw*2.2)*2-1; [V.box((cx+u*hw*.95,y0-.62+lift*.8*abs(u)**4,s*hd*.62),(.20,.22,hd*.42),k=.03,rd=.04) for s in(-1,1)]
    rf(0,28.6,15.6,4.6,3.6,2.4); rf(-19.4,17.7,6.4,3.4,2.4,1.5); rf(19.4,17.7,6.4,3.4,2.4,1.5); V.box((0,33.6,0),(4.6,1.7,1.0),k=.1,rd=.2); rf(0,35.2,6.6,3.0,2.4,1.4)
    for s in(-1,1):
        for q in range(5): a=q/4*1.3; V.ell((s*(10.9-1.9*math.sin(a)),21.4-1.9*math.cos(a)*1.0+1.2,0),(.75,.75,.5),k=.4)
    V.F+=V.noise(4,3)*.07+V.fbm(1.6,7,2)*.035+np.clip(V.noise(1.8,9)-1.5,0,1)*.28; V.bake('paifang',17000,4.0,hard=48)
def flysword(): # nine metres, flat side up, and someone's name filed off it. Points along -x
    V=Vol([-5.3,-.42,-1.35],[5.6,.42,1.35],.0245); x,y,z=V.ax(); w=np.where(x<-3.6,.70*np.clip((x+5.1)/1.5,0,1)**.62,.70-.012*(x+3.6)); th=.085*np.clip(1-(np.abs(z)/np.maximum(w,.02)),0,1)**.8+.012; d=np.maximum(np.maximum(np.abs(y)-th,np.abs(z)-w)*.8,x-2.9); d=np.maximum(d,-5.1-x); V.F=np.minimum(V.F,d).astype(np.float32); V.box((-.9,.10,0),(3.0,.035,.055),k=.02,op=1); V.box((-.9,-.10,0),(3.0,.035,.055),k=.02,op=1)
    V.box((2.95,0,0),(.22,.17,.95),k=.05,rd=.08)
    for s in(-1,1): V.tube(spline([(2.95,0,s*.85),(2.72,0,s*1.15),(2.95,0,s*1.27),(3.18,0,s*1.08)],10),np.linspace(.15,.06,10),.06)
    V.cyl((3.95,0,0),(.145,.88),rot(0,0,math.pi/2),.05,rd=.04); [V.torus((3.35+i*.20,0,0),(.150,.032,1),rot(0,math.pi/2),.01) for i in range(7)]; V.ell((4.95,0,0),(.24,.20,.30),k=.06); V.torus((5.28,0,0),(.15,.05,1),rot(math.pi/2),.03); V.F+=V.noise(.5,6)*.0035+np.clip(V.noise(.22,7)-1.35,0,1)*.016*(np.abs(z)>.42); V.bake('flysword',3000,.5,hard=30)
def palmup(): # offers itself to be stood on. Palm at y=0
    V=Vol([-2.6,-7.5,-3.2],[2.6,1.9,3.0],.046); M=rot(-math.pi/2,0,0); hand(V,M,(0,-.62,1.62),2.35,(.10,.26,.34,.30),.22,1.12,(.35,.35,.3),.10,.35,True); V.tube(spline([(0,-.60,1.7),(0,-1.05,2.15),(0,-3.4,1.85),(0,-7.6,1.6)],16),np.linspace(.78,1.02,16),.5); V.box((0,.35,.10),(.95,.42,1.15),k=.30,op=1,rd=.3)
    V.torus((0,-1.7,2.1),(.95,.12,1),rot(math.pi/2-.1),.05); V.torus((0,-2.1,2.05),(.96,.12,1),rot(math.pi/2-.1),.05); cracks(V,1.5,7,.05,2.0,.2); weather(V,52,.010,.006,.06); V.bake('palmup',5200,.9)
def bead(): # from a rosary for something much larger. Radius 1.1
    V=Vol([-1.3,-1.3,-1.3],[1.3,1.3,1.3],.0235); V.ell((0,0,0),(1.1,1.05,1.1)); V.cyl((0,0,0),(.20,1.4),k=.05,op=1); V.torus((0,1.0,0),(.30,.08,1),rot(math.pi/2),.03); V.torus((0,-1.0,0),(.30,.08,1),rot(math.pi/2),.03)
    for i in range(3): # a face, three times
        M=rot(0,i*2.0944,0); T=lambda p: tuple(M@np.array(p,float)); [V.ell(T((s*.33,.18,.94)),(.20,.15,.16),M@rot(0,0,s*.25),.04,1) for s in(-1,1)]; V.ell(T((0,-.08,1.06)),(.09,.16,.08),M,.04); V.ell(T((0,-.44,.93)),(.40,.17,.20),M,.04,1); [V.tube([T((-.28+q*.14,-.33,1.01)),T((-.28+q*.14,-.53,.99))],.045,.01) for q in range(5)]; V.tube([T((-.55,.42,.86)),T((0,.34,1.06)),T((.55,.42,.86))],.05,.05)
    V.F+=V.noise(.4,3)*.006+np.clip(V.noise(.25,4)-1.3,0,1)*.02; V.bake('bead',2600,.45,hard=52)
def isle(): # a piece of mountain that kept its shrine. 12 across
    V=Vol([-8.5,-17,-8.5],[8.5,9.5,8.5],.125); x,y,z=V.ax(); r=np.sqrt(x*x+z*z); n=V.fbm(5,3,3,aniso=(1,2.4,1)); lim=np.interp(y.ravel(),[-17,-12,-6,-2,0,.6],[.2,1.9,4.4,6.2,6.6,6.0]).reshape(y.shape); V.F=np.minimum(V.F,np.maximum((r-lim)*.7+n*.75,y-.2+V.noise(3,8)*.12)).astype(np.float32); led=np.abs(((y+V.noise(4,9)*.5)/1.9)%1-.5); V.F+=np.clip(.16-led,0,1)*1.3*(y<-.6)
    q=R(4)
    for i in range(26): a=q.uniform(0,6.28); rr=q.uniform(1,5); y0=-3-q.uniform(0,8); V.tube([(math.cos(a)*rr,y0,math.sin(a)*rr),(math.cos(a)*rr*.95,y0-q.uniform(2,6),math.sin(a)*rr*.95)],[q.uniform(.5,1.1),.06],.5)
    V.box((0,.5,0),(3.0,.5,3.0),k=.1,rd=.1); V.box((0,2.2,0),(1.75,1.5,1.75),k=.05,rd=.05); V.F=np.minimum(V.F,roofF(V,x,y,z,3.55,3.3,1.35,1.3,.85,.15,.2)); ridges(V,3.55,3.3,1.35,1.3,.85,.15,.2); V.box((0,5.4,0),(1.15,.85,1.15),k=.05,rd=.05); V.F=np.minimum(V.F,roofF(V,x,y,z,6.15,2.4,.25,1.35,.65,.13,.15)); ridges(V,6.15,2.4,.25,1.35,.65,.13,.15); V.tube([(0,7.3,0),(0,9.3,0)],[.28,.04],.1)
    for a in range(4): M=rot(0,a*math.pi/2,0); [V.prim(1,tuple(M@np.array([u,2.3,1.7])),(.36,.75,.55),M,.02,1,.03) for u in(-.95,0,.95)]; V.prim(1,tuple(M@np.array([0,5.4,1.1])),(.42,.45,.45),M,.02,1,.03)
    V.F+=V.fbm(1.2,12,3)*.035*(y<0); V.bake('isle',9000,2.4)
def arhatM(): arhat('arhatM',True)
def qilin(): # the auspicious beast. It still comes when a great one is born, or dies. Faces +x, 130 tall
    V=Vol([-128,-12,-52],[96,172,52],.92); r=R(11); T=lambda P,a,b,k,n=14: V.tube(spline(P,n),np.linspace(a,b,n),k)
    V.ell((16,44,0),(26,26,20)); V.ell((-14,43,0),(32,19,16),k=9); V.ell((-42,43,0),(20,19.5,14),k=9)
    for s in(-1,1): V.ell((20,42,s*10),(13,15,8),k=6); V.ell((-42,42,s*9),(15,17,8),k=6)
    T([(22,34,10),(31,15,11),(25,3,11),(28,-11,11)],8.5,4.0,4); T([(22,36,-10),(43,31,-12),(47,16,-12),(41,6,-12)],8.5,3.8,4); T([(-44,34,10),(-33,16,12),(-49,4,12),(-46,-11,12)],9.5,4.0,4); T([(-44,34,-10),(-36,14,-12),(-54,3,-12),(-52,-11,-12)],9.5,4.0,4)
    for p in((29,-10,11),(42,5,-12),(-45,-10,12),(-51,-10,-12)): V.ell(np.array(p)+[2,0,0],(6.0,3.6,5.0),k=2)
    T([(24,50,0),(39,69,0),(43,87,0),(53,101,0)],20,10.0,8,20); V.ell((57,104,0),(11.5,9,8),k=5); T([(62,103,0),(73,100.0,0),(84,95.5,0)],7.0,4.2,3); V.ell((85,97.5,0),(4.2,3.4,4.8),k=2); [T([(74,103,s*1.6),(82,103.5,s*2.4),(80,108,s*2.6)],1.4,.2,.9,7) for s in(-1,1)]; T([(58,97,0),(68,90,0),(77,85.5,0)],5.0,2.6,2.5)
    V.ell((71,93.5,0),(10.5,2.6,3.6),rot(0,0,-.42),1.2,1); T([(60,95,0),(68,92.2,0),(74,89.5,0)],2.2,1.0,.8)
    for s in(-1,1):
        V.ell((83.5,99.5,s*2.5),(1.7,1.2,1.2),k=.5,op=1); T([(53,110,s*5.0),(64,112.5,s*6.6),(71,108.5,s*5.4),(75,104,s*3.6)],2.9,1.1,2.2); V.ell((66.5,106.2,s*6.4),(3.7,2.5,2.4),k=.6,op=1); V.ell((66.0,106.0,s*5.3),(2.3,2.2,2.1),k=.1); T([(59,102,s*7.2),(66,101.5,s*7.2),(73,99,s*5.4)],1.9,.8,1.6)
        for i in range(9): x=66+i*1.75; yy=101.2-i*.62; L=5.4 if i==6 else r.uniform(1.6,2.8); V.tube([(x,yy-3.0,s*(4.6-i*.14)),(x+.5,yy-3.0-L,s*(4.9-i*.12))],[.85,.10],.3); L=4.6 if i==7 else r.uniform(1.4,2.4); V.tube([(x-2.2,yy-9.0+i*.10,s*(3.4-i*.14)),(x-2.0,yy-9.0+i*.10+L,s*(3.8-i*.14))],[.75,.10],.3)
        A=[(54,111,s*4),(43,126,s*10),(25,138,s*18),(4,156,s*21)]; T(A,3.8,.5,1.6,20); T([(46,122,s*8.4),(52,138,s*15),(47,156,s*20)],2.7,.3,1.4,11); T([(33,133,s*15),(36,150,s*23),(28,166,s*28)],2.3,.3,1.3,11); T([(16,146,s*20),(16,158,s*25),(8,169,s*27)],1.8,.25,1.2,9); T([(50,117,s*6.4),(62,127,s*11),(66,140,s*15)],2.1,.25,1.2,10)
        T([(50,107,s*7.5),(42,109,s*12),(31,107,s*15)],3.3,.6,1.6,9); T([(80,95.5,s*3.4),(88,97,s*10),(84,88,s*17),(90,78,s*22)],.75,.16,.3,16)
    for i in range(150): # the mane burns backward off the neck and jaw
        t=r.uniform(0,1); b=spline([(22,58,0),(35,74,0),(40,90,0),(50,107,0)],20)[int(t*19)]; a=r.uniform(-1.9,1.9); rr=np.interp(t,[0,1],[15,7.5]); p=b+np.array([-math.cos(a)*rr*.72,math.cos(a)*rr*.30,math.sin(a)*rr*.95]); L=r.uniform(20,66)*(1.15-.35*abs(a)/1.9); w=r.uniform(-1,1)*8; up=r.uniform(-.16,.80); z=math.sin(a)*L*.42
        T([p,p+[-L*.34,L*up*.30+w*.3,z*.4],p+[-L*.70,L*up*.62-w*.45,z*.8],p+[-L,L*up*1.05+w*.5,z*.9]],r.uniform(2.6,5.0),.22,1.7,14)
    for i in range(26): a=(i/25-.5)*2; p=np.array([62+r.uniform(-6,12),92+r.uniform(-4,0),a*5.5]); L=r.uniform(12,34); T([p,p+[-L*.25,-L*.5,a*2],p+[-L*.75,-L*.8,a*4],p+[-L*1.15,-L*.7,a*6]],1.9,.2,1.0,10)
    for i in range(34): p=np.array([-58+r.uniform(-3,4),50+r.uniform(-5,6),r.uniform(-4,4)]); L=r.uniform(20,44); u=r.uniform(.1,1.0); z=r.uniform(-.35,.35)*L; T([p,p+[-L*.35,L*u*.55,z*.3],p+[-L*.75,L*u*.7,z*.8],p+[-L,L*u*1.15,z]],r.uniform(2.4,4),.2,1.6,12)
    for x,y,zz in((20,30,15),(20,32,-15),(-44,26,17),(-44,26,-17)):
        for i in range(8): p=np.array([x+r.uniform(-4,4),y+r.uniform(-7,5),zz*.95]); L=r.uniform(9,19); T([p,p+[-L*.5,L*.12,np.sign(zz)*2.5],p+[-L,L*r.uniform(.2,.7),np.sign(zz)*3.5]],1.9,.18,1.0,9)
    for i in range(13): t=i/12; T([(33+t*9,38+t*40,-8.6),(41+t*9.5,36+t*40,0),(33+t*9,38+t*40,8.6)],1.5,1.5,.8,11) # plates down the chest
    for i in range(15): x=14-i*5.2; T([(x+2,61-abs(i-7)*.35,0),(x-2,67-abs(i-7)*.45,0),(x-7,71-abs(i-7)*.5,0)],1.9,.2,1.4,7)
    sc=np.abs(V.noise(4.2,31)); V.F+=np.clip(.42-sc,0,1)*.85*np.clip(1-np.abs(V.F)/2.4,0,1)+V.noise(9,32)*.30+np.abs(V.noise(2.1,33))*.16; V.bake('qilin',36000,13)
def mount(): # a mountain that has been a temple for so long nobody can say which came first. 170 tall
    V=Vol([-118,-14,-74],[118,214,74],1.05); x,y,z=V.ax(); r=R(5); n1=V.noise(26,2,(1,1.5,1)); n2=V.noise(9,3,(1,1.7,1)); q=np.maximum(np.abs(x)*.90,np.abs(z)*1.35)*.72+np.sqrt(x*x+(z*1.4)**2)*.28
    for y0,y1,rr in((-14,20,104),(14,46,82),(40,72,62),(66,98,45),(92,122,31)): d=np.maximum(q-rr-(y1-y)*.16+n1*3.4+n2*1.6,np.maximum(y-y1+n2*.8,y0-y))*.8; V.F=np.minimum(V.F,d).astype(np.float32)
    def pag(px,py,pz,s,n,sh=.80):
        for i in range(n):
            w=s*.60; hh=s*.62; V.box((px,py+hh*.5,pz),(w,hh*.62,w)); V.box((px,py+.06*s,pz),(w*1.32,.07*s,w*1.32))
            for a in range(4): M=rot(0,a*math.pi/2,0); [V.prim(1,tuple(np.array([px,py+hh*.52,pz])+M@np.array([u*w*.55,0,w])),(w*.19,hh*.27,w*.42),M,0,1) for u in(-1,0,1)]
            V.F=np.minimum(V.F,roofF(V,x-px,y,z-pz,py+hh*1.02,s,s*.50,s*.42,s*.30,s*.045+.35,s*.08)); py+=hh*1.02+s*.36; s*=sh
        V.tube([(px,py-.2*s,pz),(px,py+s*1.7,pz)],[s*.20,.25],.5)
    pag(0,120,0,27,5,.80)
    for rr,yy,m,s in((40,98,6,9.0),(56,72,9,10.5),(75,46,11,12),(96,20,13,13.5)):
        for i in range(m): a=(i/(m-1)-.5)*3.5; px=math.sin(a)*rr*.98; pz=math.cos(a)*rr*.62; pag(px,yy-1,pz,s*r.uniform(.78,1.12),int(r.integers(2,4)),.76)
    for i in range(44): t=i/43; V.box((0,-10+t*130,72-t*66),(6.2,2.0,3.0)) # the stair
    V.F+=np.abs(n2)*.35; V.bake('mount',34000,10)
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
