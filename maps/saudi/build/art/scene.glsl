#version 300 es
// One valley, many hours: every picture of the Saudi Arabia map is this scene with different numbers (scenes.mjs).
precision highp float;
out vec4 O;
uniform vec2 R, At; uniform int Mode;            // Mode 0 the picture (alpha is distance), 1 the ground's height at At
uniform vec3 Eye, Look, Sun, SunCol, SkyHi, SkyLo, Fog, Sand, Rock; uniform float Fov, FogK, Storm, Night, Time;
uniform float Ridge, Dune, Cliff, Gorge, Tomb, Sea, Pool, Town, Fire, Cloud; uniform vec4 TombAt; uniform vec3 PoolAt;
#define sat(x) clamp(x,0.,1.)
float h1(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
float h3(vec3 p){ p=fract(p*.1031); p+=dot(p,p.zyx+31.32); return fract((p.x+p.y)*p.z); }
float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*f*(f*(f*6.-15.)+10.); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y); }
float n3(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm(vec2 p){ float a=.5,s=0.; for(int i=0;i<5;i++){ s+=a*n2(p); p=mat2(1.6,1.2,-1.2,1.6)*p+3.1; a*=.5; } return s; }
float fb3(vec3 p){ return n3(p)*.55+n3(p*2.1+4.)*.28+n3(p*4.3+9.)*.17; }

// a dune: a long climb, a sharp crest, a short fall
float crest(float x){ float f=fract(x); return f<.7 ? pow(f/.7,1.35) : pow(1.-(f-.7)/.3,1.15); }
float dunes(vec2 p){
  float w=n2(p/38.)*1.9+n2(p/13.+7.)*.28;
  float a=crest((p.x*.8+p.y*.42)/34.+w)*(.35+.9*n2(p/52.+11.));
  float b=crest((p.x*.5-p.y*.75)/15.+w*1.4+.3)*.25*n2(p/24.+5.);
  return (a+b)*7.;
}
// sandstone tables and towers, standing back from the road
float cliffs(vec2 p){
  float d=fbm(p/62.+2.7), far=smoothstep(60.,125.,p.y+abs(p.x)*.55), side=smoothstep(26.,60.,abs(p.x)-p.y*.1);
  float m=max(far*.95,side*.8)*Cliff;
  float t=smoothstep(.47,.53,d)*.55+smoothstep(.56,.6,d)*.3+smoothstep(.64,.67,d)*.2;
  t+=smoothstep(.62,.7,n2(p/17.+4.))*.32;
  return t*m*44.*(.8+.4*n2(p/90.));
}
float gorge(vec2 p){ float c=sin(p.y*.045)*9.+sin(p.y*.021+1.)*8., x=abs(p.x-c)-7.-3.*n2(p/9.); float k=smoothstep(0.,5.,x)*.55+smoothstep(7.,11.,x)*.3+smoothstep(15.,20.,x)*.3; return k*(34.+12.*n2(p/30.))+n2(p*.35)*.9*sat(x*.2+.3); }
float ground(vec2 p){
  float h=0.;
  if(Dune>0.) h+=dunes(p)*Dune*mix(1.,smoothstep(3.,40.,length(p-vec2(0.,10.))),Tomb*.7+Pool*.9);
  if(Ridge>0.){ // one great dune across the way, its crest wandering, for a caravan to walk
    float c=p.y-(37.+p.x*.3+6.*sin(p.x*.055+.6)); h*=.3+.7*smoothstep(46.,80.,p.y); h+=Ridge*(.86+.22*sin(p.x*.05-.8))*(c<0.?pow(sat(1.+c/27.),1.7):pow(sat(1.-c/15.),1.2)); }
  if(Cliff>0.) h+=cliffs(p);
  if(Gorge>0.) h+=gorge(p)-1.2;
  if(Tomb>0.) h*=smoothstep(8.,26.,length(p-TombAt.xz));
  if(Pool>0.) h*=smoothstep(PoolAt.z*1.3,PoolAt.z*3.2,length(p-PoolAt.xy));
  if(Fire>0.) h+=fbm(p/9.)*2.2*smoothstep(4.,20.,p.y)+smoothstep(66.,120.,p.y)*(5.+16.*fbm(p/30.));
  if(Sea>0.){ float s=p.y-14.-6.*n2(vec2(p.x/22.,3.)); h=mix(h*.4+.7,-1.6,smoothstep(-3.,3.,Sea>1.5?6.:s)); if(Sea<1.5) h=mix(h,1.2,smoothstep(58.,64.,p.y+3.*n2(p/9.))); }
  return h;
}
float box(vec3 p,vec3 b){ vec3 q=abs(p)-b; return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.); }
float smin(float a,float b,float k){ float h=sat(.5+.5*(b-a)/k); return mix(b,a,h)-k*h*(1.-h); }
float ell(vec3 p,vec3 r){ float k=length(p/r); return (k-1.)*min(r.x,min(r.y,r.z)); }
// a tomb in one rock: a tall flat face with four pillars, a doorway, two bands and the double crow-step, left rough at the foot
vec2 tomb(vec3 p){
  p-=TombAt.xyz; float c=cos(TombAt.w),s=sin(TombAt.w); p.xz=mat2(c,-s,s,c)*p.xz;
  float bd=length(p-vec3(0,9,2))-17.; if(bd>4.) return vec2(bd,3.);
  float r=ell(p-vec3(.3,8.,3.),vec3(8.4,12.6,7.2)); r=smin(r,ell(p-vec3(-5.,4.5,4.),vec3(6.,7.5,6.)),3.); r=smin(r,ell(p-vec3(5.4,5.,3.6),vec3(5.8,8.6,6.)),3.); r=smin(r,ell(p-vec3(-1.5,16.5,3.),vec3(5.2,5.,5.)),2.5);
  r+=(fb3(p*.38)-.5)*2.4+(n3(p*vec3(.7,2.6,.7))-.5)*.55;
  float face=-3.4; // the plane of the carving
  float cut=box(p-vec3(0,9.1,face-4.2),vec3(5.1,7.9,4.6)); r=max(r,-cut);
  float d=1e9; vec3 q=p; q.x=abs(q.x);
  float body=box(p-vec3(0,7.4,face+.9),vec3(4.7,5.6,1.)); d=body;
  float y0=1.7;
  for(int i=0;i<2;i++){ float x=i==0?1.55:4.2; d=min(d,box(q-vec3(x,6.6,face-.18),vec3(.42,4.6,.25))); d=min(d,box(q-vec3(x,11.35,face-.26),vec3(.62,.28,.36))); }
  d=min(d,box(p-vec3(0,12.1,face-.1),vec3(4.85,.22,.42))); d=min(d,box(p-vec3(0,13.35,face-.1),vec3(4.95,.26,.55))); d=min(d,box(p-vec3(0,12.7,face+.3),vec3(4.7,.7,.6)));
  for(int i=0;i<5;i++){ float k=float(i),x0=.3+k*.88; d=min(d,box(q-vec3((x0+4.75)*.5,13.85+k*.56,face+.25),vec3((4.75-x0)*.5,.3,.45))); } // the crow-step, rising outward from the middle
  float door=box(p-vec3(0,4.3,face-.6),vec3(.95,2.6,1.9)); d=max(d,-door);
  d=min(d,box(p-vec3(0,7.25,face-.2),vec3(1.5,.2,.35))); d=min(d,max(box(p-vec3(0,7.9,face-.15),vec3(1.5,.6,.25)),(q.x*.4+(p.y-7.45))*.9-.62));
  float foot=smoothstep(3.4,1.2,p.y); d=min(d,box(p-vec3(0,1.2,face+.5),vec3(4.9,1.2,1.1))-(fb3(p*1.1)-.4)*.9*foot);
  return r<d ? vec2(r,2.) : vec2(d,3.);
}
// a stone-lined well with steps down to the water
vec2 pool(vec3 p){ vec2 q=vec2(length(p.xz-PoolAt.xy),p.y); float r=PoolAt.z, d=1e9; for(int i=0;i<4;i++){ float k=float(i); d=min(d,max(abs(q.x-r*(1.-k*.05))-r*.035,abs(q.y-.1-(.55-k*.2)*.5)-(.55-k*.2)*.5)); } return vec2(d,4.); }
// tall white houses along a waterfront, with carved wooden bays
float townH(vec2 c){ return 6.9+floor(h1(c+3.)*4.)*3.2; }
vec2 town(vec3 p){
  if(p.z<62.) return vec2(max(64.-p.z,.5)*.9,5.); float w=9.; vec2 c=floor(vec2(p.x,p.z-66.)/vec2(w,11.)); if(c.y>2.) return vec2(3.,5.);
  c.y=clamp(c.y,0.,2.); vec3 q=p-vec3((c.x+.5)*w,0.,66.+(c.y+.5)*11.); float h=townH(c), b=box(q-vec3((h1(c)-.5)*1.2,h*.5,0),vec3(3.7+h1(c+9.)*.6,h*.5,4.2));
  float id=5., cx=(h1(c)-.5)*1.2; b=min(b,box(q-vec3(cx,h+.25,-4.),vec3(3.2,.5,.12))); // a parapet
  for(int k=0;k<2;k++){ float hx=k==0?cx-1.5:cx+1.9, w2=k==0?1.25:.7; float fy=mod(q.y-3.,3.2)-1.6; vec3 bq=vec3(q.x-hx,fy,q.z+4.35); float bay=max(min(box(bq,vec3(w2,1.15,.5)),box(bq-vec3(0,1.2,-.1),vec3(w2+.16,.1,.66))),max(q.y-h+.7,3.1-q.y)); if(bay<b){ b=bay; id=6.; } }
  return vec2(min(b,1.8),id);
}
vec2 map(vec3 p){
  vec2 r=vec2((p.y-ground(p.xz))*(Cliff+Gorge>0.?.42:.62),1.);
  if(Tomb>0.){ vec2 t=tomb(p); t.x*=.8; if(t.x<r.x) r=t; }
  if(Pool>0.){ vec2 t=pool(p); if(t.x<r.x) r=t; }
  if(Town>0.){ vec2 t=town(p); if(t.x<r.x) r=t; }
  return r;
}
vec3 normal(vec3 p,float t){ vec2 e=vec2(max(.012,t*.0011),0); return normalize(vec3(map(p+e.xyy).x-map(p-e.xyy).x,map(p+e.yxy).x-map(p-e.yxy).x,map(p+e.yyx).x-map(p-e.yyx).x)); }
float shadow(vec3 p){ float t=.15,s=1.; for(int i=0;i<60;i++){ float d=map(p+Sun*t).x; s=min(s,9.*d/t); if(s<.01||t>90.) break; t+=clamp(d,.1,4.); } return sat(s); }
float ao(vec3 p,vec3 n){ float s=0.,k=1.; for(int i=1;i<5;i++){ float h=.35*float(i*i)*.5; s+=(h-map(p+n*h).x*1.4)*k; k*=.55; } return sat(1.-s*.55); }
vec3 sky(vec3 d){
  float y=max(d.y,0.); vec3 c=mix(SkyLo,SkyHi,1.-exp(-y*3.6)); float s=max(dot(d,Sun),0.);
  c+=SunCol*(pow(s,6.)*.16+pow(s,60.)*.35)*(1.-Night*.6)*(1.-Storm*.5);
  if(Night>.5){ vec2 g=vec2(atan(d.x,d.z),asin(d.y)); float band=exp(-pow((g.y-.62-g.x*.55)*3.4,2.)); c+=vec3(.42,.46,.62)*band*(.12+.5*pow(fbm(g*5.+3.),2.2)); c-=vec3(.06)*band*smoothstep(.5,.75,fbm(g*8.+9.));
    for(int k=0;k<3;k++){ float z=70.*pow(1.9,float(k)); vec2 u=g*z,i=floor(u); float r=h1(i+float(k)*17.); vec2 o=vec2(h1(i+3.),h1(i+7.))*.7+.15; float b=smoothstep(.985-band*.05,1.,r); c+=mix(vec3(1,.85,.7),vec3(.75,.85,1),h1(i+1.))*b*smoothstep(.16+.1*b,0.,length(fract(u)-o))*1.5; } }
  else { float disc=smoothstep(.99955,.9997,s); c+=SunCol*disc*3.*(1.-Storm); }
  if(Cloud>0.){ vec2 q=d.xz/(d.y+.12); float f=fbm(q*vec2(.5,1.7)+vec2(Time,2.)), g=fbm(q*vec2(1.6,4.)+5.); float k=smoothstep(.46,.78,f*.75+g*.3)*smoothstep(.0,.12,d.y)*Cloud; vec3 lit=mix(mix(SkyLo,SkyHi,.4)*.85,SunCol*.8+SkyLo*.35,sat(.35+.65*pow(s,1.5)+(.5-f)*.8)); c=mix(c,lit,k*.75); }
  return c;
}
vec3 fogged(vec3 c,vec3 d,float t,vec3 p){ float k=1.-exp(-t*FogK*(1.+2.5*exp(-max(p.y,0.)*.16))); vec3 f=Fog+SunCol*pow(max(dot(d,Sun),0.),5.)*.3; if(Storm>0.){ float n=fbm(d.xy*vec2(5.,9.)+vec2(Time,0.))*.8+fbm(d.xy*vec2(14.,30.))*.3; k=sat(k+Storm*(n-.35)*.7*smoothstep(4.,40.,t)); } return mix(c,f,k); }
vec3 strata(vec3 p){ float b=n2(vec2(p.y*1.1+fb3(p*.12)*3.,1.)), f=n2(vec2(p.y*5.+fb3(p*.3)*3.,7.)); vec3 c=Rock*mix(.72,1.2,b); c=mix(c,Rock*vec3(1.15,1.12,1.1),f*.35); c*=.82+.36*fb3(p*vec3(1.3,.5,1.3)); return c; }
void main(){
  if(Mode==1){ O=vec4(ground(At)); return; }
  vec2 u=(gl_FragCoord.xy+At-.5*R)/R.y; vec3 f=normalize(Look-Eye),r=normalize(cross(vec3(0,1,0),f)),v=cross(f,r); vec3 d=normalize(f*Fov+r*u.x+v*u.y);
  float t=.4,far=420.; vec2 m=vec2(0); bool hit=false; float cap=Cliff+Gorge>0.?1.:0., pt=t; for(int i=0;i<420;i++){ vec3 p=Eye+d*t; m=map(p); if(m.x<.0009*t+.002){ hit=true; if(m.x<0.){ float a=pt,b=t; for(int j=0;j<9;j++){ t=.5*(a+b); m=map(Eye+d*t); if(m.x<.001*t) b=t; else a=t; } t=b; m=map(Eye+d*t); } break; } pt=t; t+=cap>0.&&p.y<62.?min(m.x,.5+t*.011):m.x; if(t>far||(d.y>0.&&p.y>70.)) break; } // the cliffs are steep, so step short beside them
  float wy=Sea>0.?0.:Gorge>0.?.35:-9.; float tw=(wy-Eye.y)/d.y; bool sea=wy>-5.&&tw>0.&&(!hit||tw<t); if(Pool>0.){ float tp=(.42-Eye.y)/d.y; vec3 p=Eye+d*tp; if(tp>0.&&length(p.xz-PoolAt.xy)<PoolAt.z*.84&&(!hit||tp<t)){ sea=true; tw=tp; } }
  vec3 c;
  if(sea){
    vec3 p=Eye+d*tw; t=tw; float k=Pool>0.?.012:Gorge>0.?.16:.05; vec2 q=p.xz*vec2(.9,2.2); vec2 g=vec2(n2(q*1.3+Time*9.)-.5,n2(q*1.7-4.)-.5)+.5*vec2(n2(q*4.+3.)-.5,n2(q*5.+8.)-.5); vec3 n=normalize(vec3(g.x*k,1.,g.y*k*1.8));
    vec3 e=reflect(d,n); e.y=abs(e.y); vec3 rc=sky(e); float tt=.3; bool rh=false; vec2 mm; for(int i=0;i<90;i++){ mm=map(p+e*tt); if(mm.x<.01*tt*.3+.01){ rh=true; break; } tt+=mm.x; if(tt>160.) break; }
    if(rh){ vec3 rp=p+e*tt,nn=normal(rp,tt); vec3 a=mm.y>4.5?vec3(.86,.8,.68):strata(rp); rc=a*(SunCol*max(dot(nn,Sun),0.)*1.4+mix(SkyLo,SkyHi,.5)*.7); rc=fogged(rc,e,tt+t,rp); }
    float fr=.03+.97*pow(1.-max(dot(-d,n),0.),5.); vec3 deep=Gorge>0.?vec3(.34,.2,.1):Night>.5?vec3(.006,.014,.024):vec3(.03,.17,.2);
    if(Gorge>0.){ float w=fbm(p.xz*vec2(.7,.16)+vec2(0,Time)), z=smoothstep(.52,.72,w+.16*n2(p.xz*3.)); c=deep*(.7+.9*w)*(SunCol*.8+SkyLo*.7); c=mix(c,rc,fr*.6); c=mix(c,vec3(.86,.74,.58)*(SunCol*.6+SkyLo*.6),z*.75); }
    else { c=mix(deep*(SunCol*.45+SkyHi*.6),rc,sat(fr*1.15+.06)); float sh=smoothstep(3.5,0.,-ground(p.xz)*2.2); if(Sea>0.) c=mix(c,vec3(.2,.55,.52)*(SunCol*.5+SkyLo*.4),sh*.45*(1.-fr)); c+=SunCol*pow(max(dot(reflect(d,n),Sun),0.),180.)*1.6*(1.-Night*.5); }
    c=fogged(c,d,t,p);
  } else if(!hit){ c=sky(d); t=far; if(Storm>0.) c=fogged(c,d,far*.5,Eye); }
  else {
    vec3 p=Eye+d*t,n=normal(p,t),a; float slope=n.y;
    if(m.y<1.5){ float rk=(Cliff>0.||Gorge>0.)?smoothstep(.86,.68,slope):0.; a=Sand*(.86+.28*n2(p.xz*.4))*(.95+.1*h1(floor(p.xz*60.)));
      if(rk<.5&&Fire<.5){ float w=sin((p.x*.75+p.z*.5)*7.+n2(p.xz*.9)*7.); vec3 rp=vec3(.75,0,.5)*w*.2*exp(-t*.035)*Dune; n=normalize(n+rp); }
      a=mix(a,strata(p),rk); if(Fire>0.){ a=vec3(.07,.055,.05)*(.6+.9*fbm(p.xz*2.)); } }
    else if(m.y<2.5) a=strata(p*vec3(1,1.,1)); else if(m.y<3.5) a=mix(Rock*vec3(1.2,1.17,1.12),strata(p),.35)*(.9+.2*fb3(p*3.)); else if(m.y<4.5) a=vec3(.62,.5,.36)*(.7+.5*n2(vec2(atan(p.x-PoolAt.x,p.z-PoolAt.y)*14.,p.y*7.)));
    else if(m.y<5.5){ a=vec3(.88,.82,.7)*(.85+.2*fb3(p*.9)); float wy2=fract((p.y-3.)/3.2); a*=1.-.12*smoothstep(.06,.0,abs(wy2-.02)); vec2 w3=vec2(mod(p.x,3.)-1.5,p.y-1.3); if(p.y<3.) a*=1.-.8*step(abs(w3.x),.55)*step(w3.y,.9)*step(length(vec2(w3.x,max(w3.y-.4,0.))),.62); } else { a=mix(vec3(.3,.17,.09),vec3(.13,.29,.27),step(.6,h1(vec2(floor(p.x/9.),2.)))); a*=.75+.5*step(.4,fract(p.x*3.4))*step(.35,fract(p.y*2.6)); }
    float df=max(dot(n,Sun),0.),sh=df>0.?shadow(p+n*.05):0.,oc=ao(p,n); vec3 amb=mix(SkyLo*.75,SkyHi*1.05,.5+.5*n.y)*.62, bounce=Sand*SunCol*.16*sat(.5-.5*n.y+.25)*sat(Sun.y*2.+.3);
    c=a*(SunCol*df*sh*2.1+(amb*vec3(.8,.86,1.02)+bounce)*oc); 
    if(Fire>0.){ float L=0.; for(int i=0;i<6;i++){ vec2 q=vec2(-30.+float(i)*11.5,72.+float(i)*4.5); L+=26./(20.+dot(p.xz-q,p.xz-q)); } c+=a*vec3(4.,1.25,.28)*L*(.4+.6*sat(dot(n,normalize(vec3(0.,.35,1.)))));
      float v=fbm(vec2(p.x*.16+fbm(p.xz*.2)*1.2,p.z*.05)), river=smoothstep(.055,.0,abs(v-.5))*smoothstep(75.,60.,p.z)*smoothstep(12.,26.,p.z); float cr=smoothstep(.35,.62,fbm(p.xz*1.4)); c+=vec3(2.6,.62,.09)*river*(.25+1.5*cr); }
    c=fogged(c,d,t,p);
  }
  O=vec4(c,sea?-t:t); // water says so with a minus, so that reflections stay on it
}
