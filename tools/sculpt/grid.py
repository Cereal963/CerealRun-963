# The Dead Signal: the face that is still logged in, the ones it is logged in through, and its eyes.
import sys; from vol import *; from figures import hand, weather
R=np.random.default_rng
def visage(): # 62 tall. Drawn only as lines, so the form has to be clean. Faces +z
    V=Vol([-29,-30,-27],[29,41,27],.27); x,y,z=V.ax(); g=R(3)
    V.ell((0,15,-3),(18.5,22,21)); V.ell((0,2,4),(14.0,16.5,14.5),k=8); V.ell((0,-9.5,9.5),(8.0,6.2,7.4),k=6); V.tube([(0,-6,-5),(0,-32,-7)],[10.5,9.0],6)
    V.tube(spline([(-15,14.5,10),(-7,16.6,17.2),(0,15.2,18.6),(7,16.6,17.2),(15,14.5,10)],18),[2.4]*18,3.5) # brow
    for s in(-1,1): V.ell((s*11.2,1.5,9.0),(4.6,3.6,5.0),rot(0,0,-s*.35),4); V.ell((s*7.3,9.2,15.4),(5.3,4.5,6.4),rot(0,0,s*.10),2.2,1); V.ell((s*17.6,3,-3),(1.8,6.4,3.8),rot(0,s*.35,0),2.2); V.tube(spline([(s*13.5,-1,4),(s*12.5,-9,5.5),(s*7,-14,10.5)],10),np.linspace(3.0,2.2,10),4)
    V.tube(spline([(0,13.0,17.4),(0,6.5,20.6),(0,1.6,23.2)],10),np.linspace(1.5,2.2,10),2.2); V.ell((0,1.2,21.6),(3.0,1.7,2.6),k=1.4); [V.ell((s*1.35,.1,23.0),(.75,.65,1.3),k=.3,op=1) for s in(-1,1)]
    V.ell((0,-6.4,17.5),(7.2,3.9,7.0),k=1.6,op=1) # the mouth has been open since the line went dead
    for i in range(12): a=(i/11-.5)*2.15; X=6.6*math.sin(a); Z=9.6+7.0*math.cos(a); V.box((X,-3.6-.2*abs(a),Z),(.50,1.15,.34),rot(0,a,0),.10,rd=.22); V.box((X*.93,-9.6+.35*abs(a),Z-.7),(.48,1.05,.34),rot(0,a,0),.10,rd=.22)
    for s in(-1,1): V.tube(spline([(s*6.8,2.0,17.6),(s*8.9,-3.5,14.8),(s*8.2,-8.5,12.6)],10),[.55]*10,1.2,1)
    for i in range(40): # what it speaks through
        a=g.uniform(0,6.283); q=np.array([math.cos(a)*g.uniform(4,8.5),-22,-7+math.sin(a)*g.uniform(4,8)]); V.tube(spline([q+[0,6,0],q,q+[g.uniform(-2,2),-7.5,g.uniform(-2,2)]],6),np.linspace(1.3,.9,6),.6)
    for i in range(26): a=g.uniform(-2.2,2.2); h=g.uniform(.1,1.25); d=np.array([math.sin(a)*math.cos(h),math.sin(h),-math.cos(a)*math.cos(h)]); p=np.array([0,15,-3])+d*[18,21.5,20.5]; V.tube(spline([p,p+d*3.2,p+d*5+[0,-3.5,-2.5]],8),np.linspace(.95,.65,8),.5); V.torus(p+d*.6,(1.5,.42,1),None,.3)
    V.bake('visage',15000,8)
def user(): # hangs upright in the tube, feet off the floor, wired in at the skull. 2.0 tall
    V=Vol([-.62,-.05,-.62],[.62,2.62,.52],.0130); g=R(5); T=V.tube
    T(spline([(0,1.02,-.02),(0,1.22,.01),(0,1.42,-.03),(0,1.56,-.05)],10),[.125,.12,.118,.125,.135,.145,.15,.14,.11,.07],.05); V.ell((0,1.40,.01),(.165,.17,.105),k=.06); V.ell((0,1.00,-.01),(.135,.10,.10),k=.05); [V.ell((s*.075,1.44,.085),(.075,.06,.035),k=.03) for s in(-1,1)]
    for q in range(5): [V.tube(spline([(0,1.36-q*.045,.112),(s*.085,1.35-q*.047,.098),(s*.145,1.38-q*.045,.03)],7),[.010]*7,.012) for s in(-1,1)]
    T([(0,1.55,-.04),(0,1.66,.02)],[.052,.050],.03); M=rot(.55,.0,.10); P=lambda a,b,c: np.array([.0,1.74,.06])+M@np.array([a,b,c],float); V.ell(P(0,0,0),(.082,.112,.100),M,.02); V.ell(P(0,-.055,.035),(.060,.062,.060),M,.03); [V.ell(P(s*.032,.004,.088),(.020,.014,.018),M,.008,1) for s in(-1,1)]; V.ell(P(0,-.068,.092),(.020,.016,.02),M,.006,1); T([P(0,.01,.095),P(0,-.026,.110)],[.010,.013],.01)
    for s in(-1,1):
        T(spline([(s*.17,1.49,-.03),(s*.235,1.24,-.05),(s*.25,1.05,.02)],9),np.linspace(.050,.036,9),.03); T(spline([(s*.25,1.05,.02),(s*.235,.90,.09),(s*.20,.78,.13)],8),np.linspace(.036,.022,8),.02); hand(V,rot(math.pi-.35,0,s*.12),(s*.198,.765,.135),.088,(.30,.40,.40,.30),.10,1.35,(.3,.3,.2),.05,.3,False,side=s)
        T(spline([(s*.070,.98,-.01),(s*.088,.72,.05),(s*.082,.50,.03)],9),np.linspace(.082,.052,9),.04); T(spline([(s*.082,.50,.03),(s*.082,.30,-.04),(s*.078,.12,-.05)],8),np.linspace(.050,.028,8),.02); V.ell((s*.080,.055,.0),(.032,.030,.085),rot(.85,0,0),.03)
    for i in range(9): a=math.pi+(i/8-.5)*2.4; p=P(math.sin(a)*.06,.055+.02*(i%2),math.cos(a)*.085); V.tube(spline([p,p+[math.sin(a)*.10,.12,-.10],[math.sin(a)*.22,2.25,-.16+math.cos(a)*.10],[math.sin(a)*.26,2.62,-.10+math.cos(a)*.14]],14),[.016]*14,.012)
    for i in range(7): yy=1.02+i*.075; V.tube(spline([(0,yy,-.125),(.03*(-1)**i,yy+.05,-.30),(.12*(-1)**i,yy+.55,-.42),(.16*(-1)**i,2.62,-.38)],12),[.014]*12,.01)
    V.bake('user',5600,.28)
def sentry(): # an eye on a stalk. Lens toward +z, neck at the origin
    V=Vol([-.62,-.30,-.70],[.62,1.12,.78],.0125); V.ell((0,.48,0),(.40,.40,.42)); V.torus((0,.48,.22),(.305,.075,1),None,.03); V.cyl((0,.48,.33),(.255,.12),rot(math.pi/2),.01,rd=.02); V.cyl((0,.48,.47),(.205,.10),rot(math.pi/2),.0,1); V.ell((0,.48,.33),(.185,.185,.10),k=.0)
    for a in range(3): V.torus((0,.48,-.02),(.415,.014,1),rot(0,math.pi/2,0)@rot(0,0,0),.0,1) if a==0 else None
    for s in(-1,1): V.box((s*.43,.50,-.03),(.045,.20,.17),k=.03,rd=.03); V.tube([(s*.30,.78,-.12),(s*.40,1.04,-.26)],[.020,.010],.01); V.box((s*.20,.80,.12),(.13,.028,.19),rot(-.22,s*.15,s*.25),.01,rd=.012)
    V.tube(spline([(0,-.28,-.02),(0,-.05,-.05),(0,.16,-.05)],8),[.075,.07,.065,.065,.07,.08,.10,.12],.05); [V.torus((0,-.22+i*.075,-.03),(.085,.020,1),rot(math.pi/2),.01) for i in range(5)]; [V.tube(spline([(q*.10,.20,-.34),(q*.17,.0,-.50),(q*.05,-.26,-.10)],9),[.022]*9,.01) for q in(-1,0,1)]
    V.bake('sentry',3000,.25,hard=52)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
