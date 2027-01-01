// The skies. Four wrong ones: a veiled ringed world, a black sun, a storm with no eye, and a planet that is not a planet.
import { THREE, U } from './core.js';
const c = (r, g, b) => new THREE.Color(r, g, b), v = (x, y, z) => new THREE.Vector3(x, y, z).normalize();

// Light and air for each world. Colours are linear and can go above 1.
export const ENV = {
  jungle: { mode: 0, sun: v(-.385, .41, -.83), sunCol: c(1.0, .92, .66), sunI: 4.6, zen: c(.020, .050, .046), hor: c(.20, .27, .19), glow: c(1.15, 1.18, .72), cloud: .6,
    fog: [.0135, .040, -1, .985], fogCol: c(.072, .118, .092), fogSun: c(.50, .56, .35), hemi: [c(.42, .60, .52), c(.20, .24, .15), 2.0], fill: [1.5, 1.75, 1.35], envI: 1.9, gobo: [.72, .040, .004], exposure: 1.18, wind: [.5, .2], grade: [c(.99, 1.03, .95), 1.13, .94], rays: .30, vol: .62, flame: [1.0, .46, .14] },
  desert: { mode: 1, sun: v(-.27, .31, -.91), sunCol: c(1.0, .60, .34), sunI: 5.4, zen: c(.020, .012, .022), hor: c(.62, .235, .095), glow: c(3.2, 1.35, .50), cloud: .5,
    fog: [.0058, .030, -1, .975], fogCol: c(.255, .098, .052), fogSun: c(1.05, .44, .17), hemi: [c(.52, .46, .58), c(.38, .22, .15), 2.0], fill: [1.05, 1.0, 1.1], envI: 1.3, gobo: [0, .02, .003], exposure: 1.12, wind: [1, .3], grade: [c(1.02, .99, .98), 1.13, .98], rays: .6, vol: 1.5, flame: [1.0, .30, .08] },
  ocean: { mode: 2, sun: v(-.46, .66, .42), sunCol: c(.60, .82, .96), sunI: 3.0, zen: c(.017, .026, .032), hor: c(.098, .136, .146), glow: c(0, 0, 0), cloud: .9,   // the light comes from behind you: there is nothing bright ahead but the lightning
    fog: [.00125, .012, -1.5, .93], fogCol: c(.072, .104, .112), fogSun: c(.076, .110, .118), hemi: [c(.44, .58, .64), c(.16, .22, .23), 3.6], fill: [1.8, 2.1, 2.2], envI: 3.2, gobo: [.25, .012, .008], exposure: 2.0, wind: [1.6, .7], grade: [c(.94, 1.01, 1.04), 1.10, .98], rays: 0, vol: .8, flame: [.30, 1.0, .55] },
  space: { mode: 3, sun: v(.80, .40, -.45), sunCol: c(1.0, .93, .84), sunI: 5.6, zen: c(.002, .003, .007), hor: c(.004, .005, .012), glow: c(.4, .36, .32), cloud: 0,
    fog: [0, 0, 0, 0], fogCol: c(.012, .016, .040), fogSun: c(.05, .05, .08), hemi: [c(.46, .50, .62), c(.62, .44, .32), 3.4], fill: [2.0, 1.95, 2.05], envI: 3.4, gobo: [0, 1, 0], exposure: 1.5, wind: [0, 0], grade: [c(.99, .99, 1.04), 1.14, 1.0], rays: .5, vol: 0, flame: [.45, .62, 1.0] },
};
export const PLANET = v(-.50, .115, -.86);   // the thing you orbit
const S = { mode: { value: 0 }, zen: { value: c(0, 0, 0) }, hor: { value: c(0, 0, 0) }, glow: { value: c(0, 0, 0) }, cov: { value: 0 }, eye: { value: 0 }, gaze: { value: new THREE.Vector2() }, bolt: { value: new THREE.Vector4(0, .3, -1, 0) }, glim: { value: [new THREE.Vector4(0, .3, -1, 0), new THREE.Vector4(0, .3, -1, 0)] },
  uSunDir: { value: v(0, 1, 0) }, uSunColor: { value: c(1, 1, 1) }, uFogColor: { value: c(0, 0, 0) }, uFogSun: { value: c(0, 0, 0) }, uTime: U.uTime, uNoise: U.uNoise };
const VERT = `varying vec3 d; void main(){ d=position; vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); gl_Position=p.xyww; }`;
const COMMON_SKY = `varying vec3 d; uniform int mode; uniform vec3 zen,hor,glow,uSunDir,uSunColor,uFogColor,uFogSun; uniform vec4 bolt,glim[2]; uniform vec2 gaze; uniform float uTime,cov,eye; uniform sampler2D uNoise;
  float tn(vec2 p){ return texture2D(uNoise,p).r; } float tg(vec2 p){ return texture2D(uNoise,p).g; } float tb(vec2 p){ return texture2D(uNoise,p).b; }
  float cl(vec2 p){ float t=uTime*.0014; return tn(p*.11+t)*.55+tn(p*.31+t*1.8)*.27+tg(p*.93-t)*.13+tg(p*2.7+t*3.)*.05; }
  float h3(vec3 p){ p=fract(p*.3183+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
  vec3 stars(vec3 r,float s,float th){ vec3 p=r*s,i=floor(p),f=fract(p)-.5; float h=h3(i); if(h<th) return vec3(0.); vec3 o=(vec3(h3(i+3.),h3(i+7.),h3(i+11.))-.5)*.6; float m=exp(-dot(f-o,f-o)*90.); float t=h3(i+19.); return m*mix(vec3(1.,.66,.42),vec3(.55,.75,1.),t)*(pow(h3(i+5.),6.)*9.+.35); }
  vec3 air(vec3 r){ return mix(uFogColor,uFogSun,pow(max(dot(r,uSunDir),0.),5.)*.9); }
  // something long swims above the cloud
  float swim(vec2 p,float ph,float sz){ float t=uTime*.018+ph; float x=mod(t,9.)-4.5; vec2 q=(p-vec2(x*1.4,-1.7+.5*sin(t*1.7)))/sz; q.y-=.16*sin(q.x*3.-uTime*.22)*smoothstep(-1.2,1.2,q.x); float u=clamp((q.x+1.3)/2.6,0.,1.); float w=.17*sqrt(max(0.,sin(3.1416*pow(u,.62))))+.02; float b=smoothstep(w+.07,w-.03,abs(q.y))*step(abs(q.x),1.3);
    float f=smoothstep(.05,.0,abs(q.y-.0)-.30*smoothstep(.30,.0,abs(q.x-.55+abs(q.y)*.7))); return max(b,f*step(abs(q.y),.42)); }
  void frame(vec3 a,out vec3 t1,out vec3 t2){ t1=normalize(cross(vec3(0.,1.,0.),a)); t2=cross(a,t1); }`;
const mat = new THREE.ShaderMaterial({
  uniforms: S, side: THREE.BackSide, depthWrite: false, depthTest: true, vertexShader: VERT,
  fragmentShader: `${COMMON_SKY}
  vec3 wood(vec3 r){ float y=r.y; float ang=acos(clamp(dot(r,uSunDir),-1.,1.)); vec3 a,b; frame(uSunDir,a,b); const float R=.40; vec2 q=vec2(dot(r,a),dot(r,b))/sin(R); float e=length(q); if(dot(r,uSunDir)<0.) e=9.;
    vec3 col=mix(hor,zen,smoothstep(-.02,.72,y)); col+=glow*(.30*exp(-max(e-1.,0.)*1.7)+.05*exp(-e*.35));
    float body=smoothstep(1.,.975,e); float lim=sqrt(max(0.,1.-e*e)); vec2 sp=q/(.55+.45*lim); float band=tn(vec2(sp.x*.05+.3,sp.y*.34+tn(sp*.12)*.10)); float mar=tg(sp*.21+.4)*.5+tb(sp*.32)*.35; vec3 w=glow*(.46+.42*lim)*(.52+.62*band)*(.72+.45*mar); 
    vec2 z=mat2(.94,.34,-.34,.94)*q; float rr=length(vec2(z.x,z.y*5.2)); float ring=smoothstep(1.32,1.36,rr)*smoothstep(2.35,2.2,rr)*(.35+.65*smoothstep(.30,.62,tn(vec2(rr*.55,.11)))); float front=step(z.y,0.);
    float sh=smoothstep(.12,.0,abs(z.y+.16)-.05)*body*step(rr,2.4); w*=1.-.55*smoothstep(.10,.0,abs(z.y*5.2-(-1.65))*.12)*smoothstep(1.,.8,abs(z.x));
    col=mix(col,w,body); col+=glow*ring*.42*(front>.5?1.:1.-body);
    vec2 p=r.xz/(max(y,0.)+.22); float n=cl(p*.9); float murk=smoothstep(.40,.72,n); col*=1.-.62*murk*smoothstep(.0,.25,y); col+=air(r)*murk*.30; float s=max(swim(p,0.,1.5),swim(p*1.25+vec2(.4,1.1),4.6,1.2)*.7); col*=1.-s*.62*smoothstep(.02,.16,y);
    return mix(col,air(r),exp(-max(y,0.)*5.2)*.985); }
  vec3 waste(vec3 r){ float y=r.y; float ang=acos(clamp(dot(r,uSunDir),-1.,1.)); vec3 a,b; frame(uSunDir,a,b); vec2 q=vec2(dot(r,a),dot(r,b)); float az=atan(q.y,q.x); const float R=.118; float e=ang/R;
    vec3 col=mix(hor,zen,pow(smoothstep(-.03,.70,y),.55)); col+=(stars(r,120.,.955)+stars(r,60.,.982))*smoothstep(.10,.55,y)*.6;
    float f1=tn(vec2(az*.4775,uTime*.0022)), f2=tg(vec2(az*.955+.3,-uTime*.0031+e*.006)); float k=mix(2.6,.22,smoothstep(.36,.74,f1*.66+f2*.34)); float cor=exp(-max(e-1.,0.)*k)*(1.05-.35*f2); col+=glow*(cor*.62*step(1.,e)+.20*exp(-e*.16)); 
    float dark=smoothstep(.56,.74,tn(vec2(az*.7958+.17,.33+uTime*.001)))*exp(-e*.055)*smoothstep(1.2,3.,e); col*=1.-dark*.42;
    vec2 p=r.xz/(max(y,0.)+.10); vec2 st=vec2(p.x*.55+p.y*.2,p.y*1.6-p.x*.3); float n=cl(st), c2=smoothstep(.50,.78,n+.10*exp(-y*4.)); float li=clamp((n-cl(st+vec2(.10,.16)))*5.+.5,0.,1.); vec3 ash=mix(vec3(.030,.016,.018),glow*.30,li*.55*exp(-e*.055)+.10*exp(-e*.12)); col=mix(col,ash,c2*.86*smoothstep(.0,.12,y)*smoothstep(1.3,2.2,e)); 
    float s=swim(p*vec2(1.,1.1),2.,1.3); col*=1.-.45*s*smoothstep(.02,.12,y)*smoothstep(1.5,3.,e);
    col=mix(col,air(r),exp(-max(y,0.)*7.)*.97); float rim=exp(-abs(e-1.)*(e<1.?60.:15.)); col+=glow*rim*(3.4+3.*f2); col=mix(col,vec3(.0015,.001,.002),smoothstep(1.0,.955,e)); return col; }
  // no sun in this one. A roof of cloud, low and quick, turning over the hole in the sea
  float roof(vec2 p,out float up){ vec2 q=p-vec2(0.,-2.2); float r=length(q), a=1.9/(r+.75)+uTime*.012/(r*.35+.6), c=cos(a), s=sin(a); q=mat2(c,s,-s,c)*q; vec2 w=vec2(-.026,-.011)*uTime; vec2 k=vec2(tn(q*.045+w*.2),tg(q*.05-w*.15))-.5; float f=tg(q*.47+w*1.0+k*.2)*.17+tg(q*1.13+w*1.4)*.10+tn(q*2.7+w*2.1)*.07-.02, n=tn(q*.070+w*.30+k*.07)*.42+tn(q*.165+w*.55+k*.10)*.28+f; up=tn((q+vec2(.35,.9))*.070+w*.30+k*.07)*.42+tn((q+vec2(.35,.9))*.165+w*.55+k*.10)*.28+tg((q+vec2(.12,.3))*.47+w*1.0+k*.2)*.17+f-tg(q*.47+w*1.0+k*.2)*.17; return n; }
  vec3 tide(vec3 r){ float y=max(r.y,0.); vec2 p=r.xz/(y+.16); float up, n=roof(p,up), lump=smoothstep(.30,.70,n), edge=smoothstep(-.17,.20,n-up); float az=atan(r.x,-r.z);
    vec3 col=mix(hor*1.10,zen,smoothstep(.0,.55,y)); col*=mix(1.30,.42,lump); col+=hor*edge*(1.-lump*.5)*.42*exp(-y*1.6);
    float shelf=tn(vec2(az*.32+uTime*.0011,y*1.5))*.6+tg(vec2(az*.80-uTime*.0017,y*3.1+.4))*.4; col*=1.-.50*smoothstep(.44,.66,shelf)*smoothstep(.02,.10,y)*smoothstep(.42,.16,y);   // long rolls of it near the horizon
    float veil=tn(vec2(az*.55+y*.30-uTime*.002,.31+y*.02))*.7+tn(vec2(az*2.1+y*1.1,.77))*.3; col=mix(col,hor*.62,smoothstep(.46,.68,veil)*smoothstep(.34,.02,y)*.60);   // rain, a long way off
    vec3 L=normalize(bolt.xyz); float bd=max(dot(r,L),0.), bw=min(bolt.w,3.4); col+=vec3(.50,.70,1.0)*bw*(pow(bd,7.)*(.05+.95*n*n)+pow(bd,60.)*.9*n+.050*n)*mix(.55,1.25,edge);
    for(int i=0;i<2;i++){ float g=max(dot(r,normalize(glim[i].xyz)),0.); col+=vec3(.42,.52,.95)*glim[i].w*(pow(g,42.)*1.5+pow(g,9.)*.16)*smoothstep(.30,.72,n)*(.35+edge); }   // light shut inside the cloud
    return mix(col,air(r)*(1.+bw*.55),exp(-y*26.)*.90); }
  vec3 orbit(vec3 r){ vec3 col=vec3(0.); vec2 w0=vec2(tn(r.xy*.21+r.z*.1),tn(r.yz*.19-r.x*.13))-.5; vec2 nb=vec2(dot(r,vec3(.80,-.10,-.58)),dot(r,vec3(.33,.62,-.70)))*2.; float n1=cl(nb*3.1+w0*5.), n2=cl(nb.yx*4.3-w0*6.+4.), n3=cl(nb*9.+w0*9.)*.6+tg(nb*2.6+w0*2.)*.4; float bq=dot(r,normalize(vec3(.42,.74,.30)))*2.+(n1-.5)*1.3, bd=exp(-bq*bq*2.2);
    col+=stars(r,90.,.93)+stars(r,210.,.965)*.6+stars(r.zxy,34.,.985)*2.4; col+=bd*(pow(smoothstep(.25,.80,n1),2.)*vec3(.05,.10,.20)+pow(smoothstep(.30,.85,n2),2.4)*vec3(.34,.075,.10)+pow(smoothstep(.40,.8,n1*n2*2.),2.)*vec3(.36,.22,.09))*(.25+1.1*n3); col*=1.-bd*.6*smoothstep(.50,.68,n3*.6+n2*.4);
    { // a hole in the sky, and what is falling into it
      vec3 bh=normalize(vec3(.40,.46,-.79)),a,b; frame(bh,a,b); vec2 q=vec2(dot(r,a),dot(r,b))/.034; if(dot(r,bh)>0.){ q=mat2(.92,-.39,.39,.92)*q; float rho=length(q); float defl=1.+5.2/(rho*rho+.8); float er=length(vec2(q.x,q.y*4.6)); float an=atan(q.y*4.6,q.x);
        float ds=smoothstep(3.0,3.8,er)*exp(-(er-3.4)*.30); float sw=tn(vec2(an*.3183+uTime*.010-er*.05,er*.10-uTime*.012))*.7+tg(vec2(an*.6366,er*.35+uTime*.02))*.5; float dop=1.+.78*q.x/max(er,1.); vec3 hot=mix(vec3(1.0,.26,.06),vec3(1.2,.95,.72),exp(-(er-3.2)*.42)); 
        float back=smoothstep(2.55,2.75,rho)*exp(-abs(rho-3.05)*1.5)*(.55+.45*smoothstep(-1.,1.5,q.y)); float hole=smoothstep(2.62,2.5,rho); col*=(1.-hole)*smoothstep(2.4,5.,rho); col+=hot*back*1.5*dop*(.5+sw); float fr=ds*step(q.y,0.)+ds*step(0.,q.y)*(1.-hole); col=mix(col,vec3(0.),hole*(1.-step(q.y,0.)*min(ds*2.,1.))); col+=hot*fr*2.3*dop*(.25+sw*sw*1.6); col+=vec3(1.,.8,.55)*exp(-abs(rho-2.66)*13.)*1.6; col+=vec3(.5,.22,.08)*exp(-rho*.22)*.22; } }
    { // the thing you are orbiting. dd must not fall below zero, not even by a hair at its very centre: the sky lights this world, and one pixel that is not a number turns all of it black
      vec3 pc=vec3(${PLANET.x.toFixed(4)},${PLANET.y.toFixed(4)},${PLANET.z.toFixed(4)}); const float pr=.47; float cb=dot(r,pc), dd=max(0.,1.-cb*cb); vec3 sd=normalize(vec3(.74,.46,.16)); if(cb>0.){ float e=sqrt(dd)/pr; if(e<1.){ float tt=cb-sqrt(max(0.,pr*pr-dd)); vec3 n=normalize(r*tt-pc); float mu=dot(n,sd), day=smoothstep(-.12,.42,mu);
        vec3 e0=normalize(-pc+vec3(.05,-.03,0.)),eu,ev; frame(e0,eu,ev); eu=-eu; float u=dot(n,eu),w=dot(n,ev),fc=dot(n,e0); vec2 m=vec2(u,w); float dist=length(m*vec2(1.,1.5));
        float g1=tn(n.xy*.9+n.z*.4),g2=tg(n.yz*2.1-n.x),g3=tb(m*1.9+.3),g4=tb(m*4.7); vec3 cr=mix(vec3(.030,.024,.030),vec3(.155,.105,.085),g1*.75+g2*.35); cr*=.45+.9*g2; float fis=smoothstep(.055,.0,g3)*smoothstep(1.15,.15,dist)+.5*smoothstep(.05,.0,g4)*smoothstep(.75,.2,dist); 
        vec3 su=cr*day*uSunColor*.36+vec3(1.0,.20,.04)*fis*(.05+1.15*eye)*fc; su*=1.-.55*smoothstep(.25,.0,abs(abs(w)-(.16+.05*sin(u*7.)))*3.)*smoothstep(.9,.3,abs(u));
        float jag=(tg(vec2(u*1.3,.2))-.5)*.10+(tb(vec2(u*3.1,.6))-.3)*.03; float hgt=(.012+eye*.40)*pow(max(0.,1.-u*u/.62),.75)*(1.+jag*2.); float in_=smoothstep(.0,.012,hgt-abs(w-jag*.4)); float lid=smoothstep(.10,.0,abs(w-jag*.4)-hgt)*(1.-in_)*step(abs(u),.80); su=mix(su,vec3(.20,.035,.030)*(.25+day),lid*.8);
        vec2 gz=m-gaze*.22*eye; float id=length(gz); float ia=atan(gz.y,gz.x); float fib=tn(vec2(ia*.9549,id*.7))*.6+tg(vec2(ia*2.8648,id*1.6))*.5; const float IR=.335; vec3 scl=vec3(.52,.40,.30)*(.55+.5*g1)-vec3(.05,.22,.20)*smoothstep(.10,.0,tb(m*2.6+.1))*1.3-vec3(.0,.16,.17)*smoothstep(.12,.0,tb(m*6.1)); vec3 iri=mix(vec3(1.25,.62,.10),vec3(.32,.42,.12),smoothstep(.12,.30,id))*(.30+1.25*fib*fib); iri*=1.-.75*smoothstep(IR-.07,IR,id); iri=mix(iri,vec3(1.9,1.15,.35),.55*smoothstep(.075,.0,abs(id-.155-.03*fib)));
        float pup=smoothstep(1.,.90,length(gz*vec2(4.2+1.5*sin(uTime*.23),1.))/.245+.10*(fib-.5)); iri*=1.-pup; vec3 ey=mix(scl*(.10+day*.95),iri*(.55+.6*day),smoothstep(IR+.012,IR-.004,id)); ey*=.35+.65*smoothstep(0.,.12,hgt-abs(w-jag*.4)); vec3 hv=normalize(sd-r); ey+=pow(max(dot(n,hv),0.),260.)*4.*uSunColor*(1.-pup*.2)+pow(max(dot(n,hv),0.),30.)*.10; su=mix(su,ey,in_*smoothstep(.0,.10,eye+.02));
        float cy=cl(n.xz*1.8+vec2(cl(n.xy*4.)*.7,uTime*.0012)); su=mix(su,vec3(.42,.33,.29)*(day*.9+.02),smoothstep(.52,.78,cy)*.62*(1.-in_*.8)*(1.-.5*eye*smoothstep(1.,.3,dist)));
        float rim=pow(clamp(1.-dot(n,-r),0.,1.),3.2); col=su+rim*vec3(.62,.26,.12)*(.05+1.0*day); }
        else { float h=exp(-(e-1.)*30.); vec3 lim=normalize(r-pc*cb); float day=smoothstep(-.35,.5,dot(lim,sd)); col+=h*vec3(.80,.32,.13)*(.05+.75*day); } } }
    float s=max(dot(r,uSunDir),0.); col+=uSunColor*(smoothstep(.99965,.9998,s)*60.+pow(s,1400.)*3.+pow(s,90.)*.05); return col; }
  void main(){ vec3 r=normalize(d); vec3 col=mode==0?wood(r):mode==1?waste(r):mode==2?tide(r):orbit(r); gl_FragColor=vec4(max(col,0.),1.); }`,
});
const mats = {}; export function addSky(k, env, glsl) { ENV[k] = { mode: 0, cloud: 0, ...env }; mats[k] = new THREE.ShaderMaterial({ uniforms: S, side: THREE.BackSide, depthWrite: false, depthTest: true, vertexShader: VERT, fragmentShader: `${COMMON_SKY}\n${glsl}\nvoid main(){ gl_FragColor=vec4(max(world(normalize(d)),0.),1.); }` }); }
export const dome = new THREE.Mesh(new THREE.IcosahedronGeometry(10, 4), mat); dome.frustumCulled = false; dome.renderOrder = -10;

function apply(e) { S.mode.value = e.mode; S.zen.value.copy(e.zen); S.hor.value.copy(e.hor); S.glow.value.copy(e.glow); S.cov.value = e.cloud; S.uSunDir.value.copy(e.sun); S.uSunColor.value.copy(e.sunCol); S.uFogColor.value.copy(e.fogCol); S.uFogSun.value.copy(e.fogSun); }
const cubes = {}, envs = {};
export function bakeSkies(renderer) { // reflections and haze in every world come from its own sky
  const sc = new THREE.Scene(), d = new THREE.Mesh(dome.geometry, mat); d.frustumCulled = false; sc.add(d); const pm = new THREE.PMREMGenerator(renderer);
  for (const k in ENV) { apply(ENV[k]); d.material = mats[k] || mat; const rt = new THREE.WebGLCubeRenderTarget(256, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }); const cam = new THREE.CubeCamera(.1, 100, rt); cam.update(renderer, sc); cubes[k] = rt.texture; envs[k] = pm.fromCubemap(rt.texture).texture; }
}
export const skyCube = k => cubes[k];
export const bolt = S.bolt.value, glim = S.glim.value, skyEye = S.eye, skyGaze = S.gaze.value;
export function setSky(k, scene, sun, hemi) {
  const e = ENV[k]; apply(e); dome.material = mats[k] || mat; skyEye.value = 0; scene.environment = envs[k]; scene.environmentIntensity = e.envI; U.uSkyCube.value = cubes[k];
  sun.color.copy(e.sunCol); sun.intensity = e.sunI; hemi.color.copy(e.hemi[0]); hemi.groundColor.copy(e.hemi[1]); hemi.intensity = e.hemi[2];
  U.uFill.value.setRGB(...e.fill); U.uSunDir.value.copy(e.sun); U.uSunColor.value.copy(e.sunCol).multiplyScalar(e.sunI); U.uFog.value.set(...e.fog); U.uFogColor.value.copy(e.fogCol); U.uFogSun.value.copy(e.fogSun); U.uGobo.value.set(...e.gobo); U.uWind.value.set(...e.wind);
}
