// How everything in the flood is painted: the shaders for the sky, the sea, the stone and what the wind moves.
// All light is worked out in plain linear light and turned into screen colour once, at the end (LENS).
import { REL, COLOUR, LIGHT, leafVS as leafV, leafFS as leafF } from './east.js';
const HEAD = `#version 300 es
precision highp float;precision highp sampler3D;
uniform mat4 VP;uniform vec3 eye;uniform float T,flip,titleLook;uniform vec2 px;
uniform vec3 cTop,cLow,cGlow,cSea,cFog,cKey;uniform vec3 keyDir;uniform vec4 bolt;   // bolt: where the lightning is, and how bright
uniform vec3 lamp;uniform float lampOn;uniform vec4 bowls[3];uniform float haze,wind;
uniform sampler2D grain;
const vec3 FIRE=vec3(1.,.52,.2);
vec4 g4(vec2 p){return texture(grain,p);}
`;
// The sky turns slowly about the middle of the ring that the places stand in.
const SKY = `
vec3 sky(vec3 d,float fine){
  float y=max(d.y,0.)+.15;vec2 p=eye.xz+d.xz*(330./y);float r=length(p),a=.62*log(r*.004+.25)-T*mix(.010,.007,titleLook);
  mat2 R=mat2(cos(a),-sin(a),sin(a),cos(a));vec2 q=R*p*.00021;q*=mix(vec2(1.),vec2(.72,1.18),titleLook);
  // Higher clouds drift slowly; the lower, ragged deck moves faster across them.
  vec2 upper=vec2(T*.0009,0.)+titleLook*vec2(T*.0015,-T*.00065);
  vec2 lower=vec2(.3,T*.0018)+titleLook*vec2(T*.0062,-T*.0023);
  vec2 wisps=vec2(T*.003,0.)+titleLook*vec2(T*.007,-T*.004);
  float n=g4(q+upper).r;vec2 wr=vec2(n,g4(q*1.3+.37).r)*.16;float m=g4(q*2.3+wr+lower).r,k=fine>.5?g4(q*6.1+wr*1.7-wisps).r:.5;
  vec2 s=normalize(R*vec2(-.6,.8))*.020;float c=n*.50+m*.33+k*.17,u=g4(q+s+upper).r*.50+g4(q*2.3+wr+s*2.3+lower).r*.33+k*.17;
  float thick=smoothstep(.30,.72,c),edge=clamp((c-u)*4.2+.30,0.,1.9);
  float low=exp(-max(d.y,0.)*9.),mid=exp(-max(d.y,0.)*3.);
  float side=.25+.75*pow(max(0.,dot(normalize(d.xz+1e-4),keyDir.xz)),2.);
  vec3 col=mix(cTop,cLow,mid)*(.10+1.05*edge*edge)*mix(1.2,.30,thick);
  col+=cGlow*low*side*(1.35-1.2*smoothstep(.25,.8,m*.65+k*.35))+cGlow*mid*edge*edge*side*.10;
  // A colder upper cloud mass, with the dying light breaking through only low down.
  float bank=smoothstep(.12,.79,d.y)*smoothstep(.33,.68,c);
  col*=mix(1.,1.-bank*.42,titleLook);
  col+=cLow*titleLook*mid*(1.-side)*(.08+.08*edge)*(1.-smoothstep(.28,.62,c));
  float b=max(0.,dot(d,normalize(bolt.xyz-eye)));
  // A flash lights the cloud mass from within, not a uniform blue screen flash.
  vec3 sheet=vec3(.62,.74,1.)*bolt.w*(pow(b,9.)*.75+pow(b,70.)*1.0+.035)*(.12+1.3*edge)*mix(1.,.4,thick);
  vec3 within=vec3(.72,.81,.96)*bolt.w*(pow(b,7.)*.36+pow(b,30.)*.64)*(.28+edge*.76)*mix(.35,1.,thick);
  col+=mix(sheet,within,titleLook);
  return col;}
`;
// Haze between here and there, lit by whatever burns inside it.
const AIR = `
float along(vec3 o,vec3 d,float t,vec3 l){vec3 q=o-l;float b=dot(d,q),h=sqrt(max(dot(q,q)-b*b,.02));return (atan((t+b)/h)-atan(b/h))/h;}
vec3 air(vec3 col,vec3 w,float t){
  vec3 d=(w-eye)/t;float hh=exp(-max(0.,w.y)*.035),wisp=g4(w.xz*.006+vec2(T*.006,T*.002)+w.y*.004).r;
  float f=1.-exp(-t*haze*(.55+.9*wisp)*(.45+.55*hh+titleLook*.23*(hh*hh*hh)*(hh*hh*hh*hh)));

  vec3 fc=mix(cFog,cGlow,.32*pow(max(0.,dot(normalize(d.xz+1e-4),keyDir.xz)),3.))+vec3(.5,.62,.9)*bolt.w*.16;
  col=mix(col,fc,f);
  col+=FIRE*lampOn*along(eye,d,t,lamp)*.034*min(1.,distance(lamp,eye)/36.);
  for(int i=0;i<3;i++)col+=FIRE*bowls[i].w*along(eye,d,t,bowls[i].xyz)*.0045;
  return col;}
`;
// ---------------------------------------------------------------- what stands in the water
export const stoneVS = HEAD + `
layout(location=0) in vec3 aP;layout(location=1) in vec4 aN;uniform mat4 M;uniform float S;uniform float sink;
out vec3 P,W,N;out float ao;
void main(){P=aP*32767.*S;N=aN.xyz;ao=aN.w;vec4 w=M*vec4(P,1.);W=w.xyz;W.y=(W.y-sink)*flip;gl_Position=VP*vec4(W.x,W.y,W.z,1.);W.y*=flip;}`;
export const stoneFS = kind => HEAD + `#define KIND ${kind}
in vec3 P,W,N;in float ao;out vec4 o;uniform mat4 M;uniform vec3 lampL;uniform sampler3D field;uniform vec3 f0,f1;uniform sampler2D beasts;uniform float near;uniform vec4 camp[3];
` + SKY + AIR + `
vec2 wall(vec3 p,vec3 n){vec3 a=abs(n);return a.y>.72?p.xz:a.x>a.z?p.zy:p.xy;}
float soft=0.; // how much of the wall one dot of the screen covers: far courses melt together instead of shimmering
float brick(vec2 u,vec2 s,out float id){u/=s;float r=floor(u.y);u.x+=mod(r,2.)*.5+.13*sin(r*17.);vec2 c=floor(u),f=fract(u);id=fract(sin(dot(c,vec2(12.98,78.23)))*4375.5);
  vec2 e=min(f,1.-f)*s;return mix(smoothstep(.0,.045+soft,min(e.x,e.y)),.8,smoothstep(.05,.13,soft));}
// the small relief of each surface: height, in metres or near enough
float rel(vec3 p,vec3 n){vec2 u=wall(p,n);float id;vec4 fine_=g4(u*.9);vec4 g=vec4(g4(u*.045).r,g4(u*.11+.3).r,g4(u*.23).r,fine_.r);
  float pores=titleLook*(fine_.a-.5);
#if KIND==0
  float b=brick(u,vec2(.62,.19),id);float worn=smoothstep(.45,.8,g.x);return b*.045*(1.-.8*worn)*(.5+.7*id)+.13*g.y+.06*g.z+.018*g.w + pores*.012;
#elif KIND==1
  float c=1.-abs(2.*g4(u*vec2(.06,.028)).r-1.);float e=1.-abs(2.*g4(u*vec2(.19,.09)+g.x*.1).r-1.);return .55*c*c+.26*e*e+.10*g.z+.03*g.w;
#elif KIND==2
  float bed=g4(vec2(p.y*.09+g.x*.05,.37)).r,b2=g4(vec2(p.y*.31+g.x*.12,.71)).r,flat_=smoothstep(.86,.97,n.z)*step(abs(p.x),7.2);return (.34*bed+.17*b2)*(1.-.75*flat_)+.10*g.y+.05*g.z+.02*g.w;
#elif KIND==3
  float h=.10*g.y+.05*g.z+.014*g.w;if(p.y>.9&&p.y<13.4&&abs(n.y)<.5){vec2 q=mod(p.xz-vec2(-15.,-7.)+3.,6.)-3.;if(length(q)<1.25)h+=.075*abs(sin(atan(q.y,q.x)*12.));}else h+=.05*brick(u,vec2(2.6,1.3),id);return h;
#elif KIND==4
  float b=brick(u,vec2(.44,.145),id);return b*.045*(.5+.7*id)+.05*g.y+.02*g.w+pores*.009;
#elif KIND==5
  float s=abs(n.y)>.5?p.x*.7+p.z:p.y;float t=g4(vec2(s*.9,p.x*.05+p.z*.05)).r;return .09*abs(sin(s*9.+2.*g.y))+.10*t+.05*g.y;${REL}
#else
  vec2 q=u*.22;q.x+=mod(floor(q.y*2.),2.)*.5;vec2 f=vec2(fract(q.x)-.5,fract(q.y*2.)-.2);return .9*smoothstep(.62,.1,length(f))+.6*g.x;
#endif
}
float shade(vec3 a,vec3 b){ // is there stone between this point and the lamp? Softer the further it is
  if(near<.5)return 1.;vec3 d=b-a;float L=length(d),t=.7,s=1.;d/=L;for(int i=0;i<11;i++){vec3 q=(a+d*t-f0)/(f1-f0);if(any(lessThan(q,vec3(0.)))||any(greaterThan(q,vec3(1.))))break;
    float h=texture(field,q).r*8.-2.;s=min(s,.5+.5*(h+.12)/(.10*t+.12));if(s<=0.)return 0.;t+=clamp(h,.45,3.);if(t>L-.6)break;}return s*s*(3.-2.*s);}
void main(){
  if(flip<0.&&W.y<-.15)discard;
  vec3 n=normalize(N+vec3(0.,1e-4,0.)),t1=normalize(abs(n.y)<.9?cross(vec3(0,1,0),n):vec3(1,0,0)),t2=cross(n,t1);float dist=length(W-eye);soft=dist*px.y*.31;float e=max(.035,dist*.0011);
  float r0=rel(P,n);vec3 nb=normalize(n-(t1*(rel(P+t1*e,n)-r0)+t2*(rel(P+t2*e,n)-r0))/e*${kind === 6 ? '1.' : '.85'});
  vec2 u=wall(P,n);vec4 detail_=g4(u*.4);float big=g4(u*.021).r,mid=g4(u*.083+.4).r,sm=detail_.r,id=0.,win=0.;vec3 c;float gloss=.12,snow=0.,glaze=0.;
#if KIND==0
  float b=brick(u,vec2(.62,.19),id);c=mix(vec3(.33,.215,.13),vec3(.52,.37,.235),mid)*(.72+.45*id);c=mix(c,vec3(.44,.36,.27),smoothstep(.5,.85,big));c*=mix(.42,1.,b);
  vec2 h=mod(u+vec2(0.,.6),vec2(3.9,2.35))-vec2(1.95,1.17);if(abs(n.y)<.4&&P.y<6.)c*=1.-.93*smoothstep(.23,.17,max(abs(h.x)*1.5,abs(h.y)*.72)); // its weep holes
#elif KIND==1
  c=mix(vec3(.17,.185,.205),vec3(.38,.385,.39),mid);c=mix(c,vec3(.30,.255,.205),smoothstep(.6,.9,big)*.6);if(P.x<-4.6&&P.z>9.2&&P.y<11.5&&abs(P.z-11.5-.12*(P.x+17.5))<2.4){c=vec3(.40,.375,.335)*(.6+.55*mid)*(.45+.55*brick(u,vec2(.95,.38),id))*(.75+.4*id);}
  else snow=smoothstep(.40,.66,n.y+.32*(mid-.5)+.22*(sm-.5)+.012*(P.y-7.))*smoothstep(1.5,5.,P.y);
#elif KIND==2
  float bed=g4(vec2(P.y*.07+mid*.05,.37)).r;c=mix(vec3(.40,.135,.06),vec3(.68,.32,.155),bed);c=mix(c,vec3(.56,.30,.19),mid*.5);c=mix(c,vec3(.14,.055,.04),smoothstep(.62,.95,g4(vec2(u.x*.12,u.y*.012)).r)*.65);
#elif KIND==3
  c=mix(vec3(.36,.335,.29),vec3(.62,.575,.49),mid);c=mix(c,vec3(.40,.27,.15),smoothstep(.62,.95,big)*.5);c*=1.-.35*smoothstep(.55,.9,g4(u*vec2(.3,.03)).r);gloss=.3;
#elif KIND==4
  float b=brick(u,vec2(.44,.145),id);float az=abs(P.x);bool gate=(P.z>-1.&&az<7.6)||(az<9.9&&P.z<-1.&&P.z>-11.&&P.y>7.2);bool mud=!gate;
  if(mud){b=brick(u,vec2(.56,.17),id);c=mix(vec3(.33,.22,.135),vec3(.50,.37,.24),mid)*(.7+.5*id)*mix(.45,1.,b);}
  else{float lost=smoothstep(.66,.74,g4(u*.05+vec2(.13,.52)).r*.75+sm*.25);
    vec3 blue=mix(vec3(.012,.050,.20),vec3(.022,.16,.40),id*.6+.4*sm);c=blue;glaze=1.;
    if(P.z>-1.&&n.z>.7&&az>2.6&&P.y<12.){ // the beasts, row over row: bulls and dragons, turned towards the arch
      vec2 q=vec2((az-5.)/4.0,(P.y-.55)/2.30);float row=floor(q.y);q.y=fract(q.y);vec2 a=vec2(q.x+.5,1.08-q.y*1.16);
      if(a.x>0.&&a.x<1.&&a.y>0.&&a.y<1.&&row>=0.&&row<5.){a.x=clamp(a.x,.01,.99);float dr=mod(row,2.);float h=textureGrad(beasts,vec2(a.x,(a.y*.97+.015+dr)*.5),dFdx(u)*.25,dFdy(u)*.25).r,hx=textureLod(beasts,vec2(a.x+.016,(a.y*.97+.015+dr)*.5),1.).r,hy=textureLod(beasts,vec2(a.x,(a.y*.97+.015+dr)*.5+.014),1.).r;float k=smoothstep(.06,.2,h);
        c=mix(c,mix(vec3(.62,.37,.10),vec3(.62,.54,.40),dr)*(.55+.6*h),k);nb=normalize(nb+vec3(-(hx-h)*sign(P.x)*1.6,(hy-h)*1.6,0.)*k);}}
    float yy=P.z>-1.?P.y-12.75:P.y-18.55;float zone=smoothstep(.62,.56,abs(yy)); // a belt of rosettes between two gold lines
    if(abs(n.y)<.5){vec2 q=vec2(mod(u.x,1.06)-.53,yy);float r=length(q),an=atan(q.y,q.x),pet=smoothstep(.40+.055*cos(an*8.),.35+.055*cos(an*8.),r);c=mix(c,vec3(.70,.66,.55),pet*zone);c=mix(c,vec3(.70,.42,.10),smoothstep(.13,.09,r)*zone);c=mix(c,vec3(.72,.44,.12),smoothstep(.10,.05,abs(abs(yy)-.72)));}
    c*=mix(.38,1.,b);c=mix(c,vec3(.42,.30,.19)*(.6+.5*id)*mix(.5,1.,b),lost);glaze*=1.-lost;gloss=mix(.2,.85,glaze);}
#elif KIND==5
  float land_=smoothstep(1.1,.7,P.y);c=mix(vec3(.30,.225,.105),vec3(.60,.49,.27),mid*.6+.4*sm);c*=.65+.5*smoothstep(-.02,.12,rel(P,n)-.1);c=mix(c,vec3(.17,.17,.07)*(.6+.8*sm),land_*.85);${COLOUR}
#else
  c=vec3(.016,.022,.026);gloss=.55;
#endif
  // wet from the waves below and the rain above; weed where the water has stood
  float line=1.5+1.6*mid+.4*sin(T*.8+W.x*.2);float wet=smoothstep(line+.9,line-.5,W.y);
#if KIND!=6
  c=mix(c,vec3(.055,.075,.035)*(.5+sm),smoothstep(2.2,.2,W.y+1.6*(sm-.5))*.72*(1.-.6*glaze));
#endif
  // Rather than smooth plastic stone, restrained patchy mineral albedo and pooling.
  float patina=detail_.a-.5;
  c*=1.+titleLook*patina*.48*(1.-.86*glaze);
  c*=mix(1.,mix(.42,.50+.14*patina,titleLook),wet);
  gloss=mix(gloss,mix(.75,.60+.26*detail_.a,titleLook),wet*.8);float run=smoothstep(.55,.8,g4(vec2(u.x*.35,u.y*.02+T*.018)).r)*(1.-abs(n.y));gloss=mix(gloss,.6,run*.5);
  if(snow>0.){c=mix(c,vec3(.72,.79,.90),snow);nb=normalize(mix(nb,n,snow*.75));gloss=mix(gloss,.2,snow);}
  vec3 nw=normalize(mat3(M)*nb),v=normalize(eye-W);float occ=ao*ao*(.55+.45*ao);
  vec3 amb=mix(cFog*.30,cTop*.75+cLow*.28,nw.y*.5+.5);vec3 col=c*amb*occ;
  float rim=max(0.,dot(nw,keyDir));col+=c*cKey*rim*ao*.8;
  vec3 bd=normalize(bolt.xyz-W);col+=c*vec3(.66,.78,1.)*bolt.w*1.15*max(0.,dot(nw,bd)*.94+.06)*ao;
  // the lamp
  vec3 L=lamp-W;float d2=dot(L,L);L/=sqrt(d2);float nl=max(0.,dot(nw,L)),fall=lampOn/(1.+d2*.030);float sh=nl>0.?shade(P+n*.5,lampL):0.;vec3 hv=normalize(L+v);
  float sp=pow(max(0.,dot(nw,hv)),mix(12.,90.,gloss))*gloss*gloss;col+=FIRE*fall*sh*(c*nl*5.2+sp*nl*mix(.5,2.2,glaze))*(.35+.65*ao);
  for(int i=0;i<3;i++){vec3 B=bowls[i].xyz-W;float q=dot(B,B);col+=c*FIRE*bowls[i].w*max(0.,dot(nw,B/sqrt(q)))/(1.+q*.05)*1.2*ao;}
${LIGHT}  // the sky on wet stone
  float fr=pow(1.-max(0.,dot(nw,v)),4.);col+=sky(reflect(-v,nw),0.)*fr*gloss*.55*ao;
  o=vec4(air(col,W,dist),1.);}`;
// ---------------------------------------------------------------- the sea
const WAVES = `
const vec4 WV[6]=vec4[6](vec4(.80,.60,43.,.46),vec4(.26,.97,27.,.30),vec4(.98,-.17,17.,.19),vec4(-.42,.91,11.,.115),vec4(.71,-.70,7.1,.065),vec4(-.9,.43,4.7,.036));
vec3 swell(vec2 p,out vec3 n,out float crest){vec3 o=vec3(0.);n=vec3(0.,1.,0.);crest=0.;for(int i=0;i<6;i++){vec4 w=WV[i];float k=6.2832/w.z,c=sqrt(9.8/k)*.62,f=k*(dot(w.xy,p)-c*T)+float(i)*1.7,a=w.w*wind,s=sin(f),q=cos(f);
  o+=vec3(w.x*a*q*.85,a*s,w.y*a*q*.85);n-=vec3(w.x*k*a*q,k*a*s*.85,w.y*k*a*q);crest+=k*a*s;}return o;}
`;
export const seaVS = HEAD + WAVES + `
layout(location=0) in vec2 a;uniform vec3 rig;uniform vec2 look;out vec3 W;out vec2 p0;
void main(){float r=1.6*pow(420.,a.y),an=(a.x-.5)*2.3;vec2 d=vec2(sin(an),cos(an));vec2 f=vec2(look.x,look.y);p0=rig.xz+r*vec2(d.y*f.x+d.x*f.y,d.y*f.y-d.x*f.x);vec3 n;float c;vec3 o=swell(p0,n,c);W=vec3(p0.x+o.x,o.y*smoothstep(400.,120.,r),p0.y+o.z);gl_Position=VP*vec4(W,1.);}`;
export const seaFS = HEAD + SKY + AIR + WAVES + `
in vec3 W;in vec2 p0;out vec4 o;uniform sampler2D mirror;uniform sampler3D field;uniform vec3 f0,f1;uniform mat4 I;uniform float near;uniform vec2 res;
vec2 rip(vec2 p,float s,vec2 v){vec2 q=p*s+v*T;float e=.006;float a=g4(q).r;return vec2(g4(q+vec2(e,0.)).r-a,g4(q+vec2(0.,e)).r-a);}
void main(){
  vec3 n;float cr;swell(p0,n,cr);float t=length(W-eye);vec3 v=(eye-W)/t;float far=1./(1.+t*.018);
  vec2 r=rip(p0,.021,vec2(.006,.009))*2.6+rip(p0,.071,vec2(-.013,.016))*2.0+rip(p0,.23,vec2(.03,.022))*1.25*far+rip(p0,.62,vec2(-.05,.06))*.55*far*far;r*=wind;
  n=normalize(vec3(n.x-r.x*1.9,n.y,n.z-r.y*1.9));vec3 nf=normalize(mix(n,vec3(0.,1.,0.),clamp(t/420.,0.,.6)));
  float ndv=max(.02,dot(nf,v)),F=.025+.975*pow(1.-ndv,5.);
  vec3 R=reflect(-v,nf);R.y=abs(R.y);vec2 uv=gl_FragCoord.xy/res;uv+=vec2(dot(nf.xz,vec2(v.z,-v.x)),-(nf.x*v.x+nf.z*v.z))*mix(vec2(.32,.62),vec2(.27,.54),titleLook)*(.35+far);
  vec4 mr=texture(mirror,clamp(uv,.002,.998));vec3 rf=mix(sky(R,0.),mr.rgb,.86);
  float up=clamp(W.y*.55+.42,0.,1.);vec3 body=cSea*(.35+1.5*up*up)*(cLow*1.6+cTop*.8+.01)+cSea*vec3(.7,.85,1.)*bolt.w*(.25+up);
  // the lamp shines into the water as well as off it
  vec3 L=lamp-W;float d2=dot(L,L);L/=sqrt(d2);body+=cSea*FIRE*lampOn*7./(1.+d2*.035)*(.35+.65*max(0.,dot(n,L)))*(.6+up);
  vec3 col=mix(body,rf,F);
  vec3 h=normalize(L+v);float s=max(0.,dot(nf,h));col+=FIRE*lampOn*(pow(s,mix(260.,205.,titleLook))*mix(26.,19.,titleLook)+pow(s,42.)*mix(1.5,1.05,titleLook))/(1.+d2*.012);
  for(int i=0;i<3;i++){vec3 B=bowls[i].xyz-W;float q=dot(B,B);B/=sqrt(q);float z=max(0.,dot(nf,normalize(B+v)));col+=FIRE*bowls[i].w*((pow(z,300.)*mix(7.,4.2,titleLook)+pow(z,50.)*mix(.5,.17,titleLook))/(1.+q*.05)+cSea*mix(1.6,.75,titleLook)/(1.+q*.5));}
  float bs=max(0.,dot(nf,normalize(normalize(bolt.xyz-W)+v)));col+=vec3(.7,.8,1.)*bolt.w*pow(bs,60.)*.6;
  // foam: torn from the crests by the wind, and wherever the sea meets something
  float g1=g4(p0*.052+vec2(T*.010,T*.006)).g,g2=g4(p0*.19-vec2(T*.02,0.)).b,g3=g4(p0*vec2(.5,.45)).r;float fo=smoothstep(.30,.62,cr*wind*.62+(g1-.5)*.40)*smoothstep(.45,.95,g1*.45+g3*.35+g4(p0*1.3).r*.35)*(.35+.65*far);
  if(near>.5){vec3 q=(I*vec4(W,1.)).xyz;q.y=clamp(q.y,-.5,1.5);q=(q-f0)/(f1-f0);if(all(greaterThan(q,vec3(0.)))&&all(lessThan(q,vec3(1.)))){float d=texture(field,q).r*8.-2.;
    float lap=.5+.5*sin(d*2.6+T*1.5+g1*5.);fo+=smoothstep(3.6,.1,d)*(.30+.7*lap)*smoothstep(.30,.75,g2*.55+g3*.35+.28*smoothstep(1.6,0.,d));col*=mix(.55,1.,smoothstep(-.1,1.6,d));}}
  fo=clamp(fo,0.,1.);vec3 fc=vec3(.62,.68,.70)*(cTop*.9+cLow*.5+cFog*.3+cKey*.05+vec3(.66,.78,1.)*bolt.w*.7+FIRE*lampOn*3.4/(1.+d2*.045)*(.4+.6*max(0.,dot(n,L))));
  col=mix(col,fc,fo*mix(.82,.68+.08*far,titleLook));
  o=vec4(air(col,W,t),1.);}`;
// ---------------------------------------------------------------- the sky, behind everything
export const skyVS = HEAD + `out vec2 q;void main(){q=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);gl_Position=vec4(q,.99999,1.);}`;
export const skyFS = HEAD + SKY + AIR + `in vec2 q;out vec4 o;uniform mat4 IV;uniform float fine,urNight;
// Ur alone sees the celestial river between moving storm clouds. Stable angular stars,
 // a textured tilted band of dust and a low horizon extinction keep the effect photographic.
float starHash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float stars(vec2 uv,float density,float cutoff){
  vec2 cell=floor(uv*density), f=fract(uv*density)-.5;
  float z=starHash(cell),z2=starHash(cell+17.);
  f-=(vec2(z,z2)-.5)*.62;
  float rad=mix(.075,.21,pow(z2,6.));
  float aa=max(.06,length(fwidth(uv*density))*.38);
  return (1.-smoothstep(max(.001,rad-aa),rad+aa,length(f)))*smoothstep(cutoff,1.,z)*mix(.48,1.8,pow(z2,4.));
}
vec3 celestial(vec3 d){
  vec2 uv=vec2(atan(d.x,-d.z),asin(clamp(d.y,-1.,1.)));
  uv.x+=T*.00009;
  float dust=uv.y-.23-.32*uv.x-.10*sin(uv.x*2.4);
  vec2 p=vec2(uv.x,dust);
  float n=g4(p*vec2(.31,1.2)+.19).r, m=g4(p*vec2(1.2,3.4)+.52).r;
  float k=g4(p*vec2(3.9,7.4)).r;
  float ribbon=exp(-pow(dust/.14,2.))*smoothstep(.18,.69,n*.63+m*.37);
  float lane=exp(-pow((dust+.027+(.5-n)*.065)/.033,2.))*smoothstep(.28,.72,m);
  float glow=(ribbon*.40)*(1.-lane*.74)*(.33+.67*k);
  float rich=stars(uv,220.,.934)+stars(uv+vec2(.015,.047),420.,.958)*.66*(.5+2.6*ribbon);
  vec3 c=vec3(.009,.017,.043)+glow*mix(vec3(.48,.65,1.08),vec3(.92,.76,.59),n);
  c+=rich*mix(vec3(.57,.72,1.04),vec3(1.,.81,.62),m)*.69;
  return c;}
void main(){vec4 a=IV*vec4(q,1.,1.);vec3 d=normalize(a.xyz/a.w-eye);if(flip<0.)d.y=-d.y;d.y=max(d.y,-.02);vec3 c=sky(d,fine);if(urNight>.001){vec2 cloud=d.xz*(.22/(max(d.y,0.)+.20));float n=g4(cloud+vec2(T*.0015,-T*.00065)).r,m=g4(cloud*2.3+vec2(.3+T*.0062,-T*.0023)).r;float opening=1.-smoothstep(.48,.80,n*.62+m*.38);float veil=smoothstep(.018,.22,d.y)*opening*urNight;c=mix(c,celestial(d),veil*.88);}
  float t=mix(700.,90.,smoothstep(0.,.5,d.y));float f=exp(-max(0.,d.y)*13.)*clamp(haze*95.,0.,.96);c=mix(c,cFog+cGlow*.32*pow(max(0.,dot(normalize(d.xz),keyDir.xz)),3.)+vec3(.5,.62,.9)*bolt.w*.16,f);c+=FIRE*lampOn*along(eye,d,t,lamp)*.034*min(1.,distance(lamp,eye)/36.);for(int i=0;i<3;i++)c+=FIRE*bowls[i].w*along(eye,d,t,bowls[i].xyz)*.0045;o=vec4(c,1.);}`;
// ---------------------------------------------------------------- what the wind moves
const GUST = `float gust(vec2 p){float t=T*mix(1.,.83,titleLook);return .35+1.15*g4(p*.006-vec2(t*.021,t*.013)).r+mix(.22,.15,titleLook)*sin(t*2.3+p.x*.7+p.y*.4);}`;
export const reedVS = HEAD + GUST + `
layout(location=0) in vec2 a;layout(location=1) in vec4 b;layout(location=2) in vec4 c;out vec3 W,N;out vec2 uv;out float sd,plume; // b: foot and height. c: lean, width, seed, plume
void main(){uv=a;sd=c.z;plume=c.w;float t=a.y,H=b.w,g=gust(b.xz)*wind;vec2 wd=vec2(.80,.60);float an=c.z*6.28;vec2 lean=vec2(cos(an),sin(an))*c.x+wd*g*(.30+.25*c.x)+vec2(sin(T*(3.1+c.z*2.)+c.z*40.),cos(T*(2.7+c.z)+c.z*30.))*mix(.035,.024,titleLook)*g;
  vec3 p=vec3(b.x,b.y,b.z)+vec3(lean.x*t*t*H*.62,t*H*(1.-.17*dot(lean,lean)*t),lean.y*t*t*H*.62);vec3 d=normalize(vec3(lean.x*t*1.3,1.,lean.y*t*1.3)),s=normalize(cross(d,eye-p));
  float w=c.y*(plume>.5?(t>.80?2.9*sin((t-.80)/.20*3.14):.30):(1.-t)*(.55+1.6*t));p+=s*(a.x-.5)*w;N=normalize(cross(s,d)+s*(a.x-.5)*1.2);W=p;gl_Position=VP*vec4(p.x,p.y*flip,p.z,1.);}`;
export const reedFS = HEAD + AIR + `in vec3 W,N;in vec2 uv;in float sd,plume;out vec4 o;void main(){if(flip<0.&&W.y<0.)discard;vec3 c=mix(vec3(.10,.115,.045),vec3(.34,.27,.13),fract(sd*7.3));if(plume>.5&&uv.y>.80){c=vec3(.42,.34,.25);if(g4(uv*vec2(.5,2.3)+sd).r<.36+.3*abs(uv.x-.5))discard;}
  vec3 v=eye-W;float t=length(v);v/=t;vec3 n=normalize(N);if(dot(n,v)<0.)n=-n;vec3 L=lamp-W;float d2=dot(L,L);L/=sqrt(d2);float th=max(0.,dot(n,L))+.55*max(0.,dot(-n,L));
  vec3 col=c*(cTop*.6+cLow*.35+cFog*.15)*(.35+.65*uv.y)+c*cKey*.55*(.3+.7*uv.y)*max(0.,dot(-v,keyDir)*.6+.5)+c*FIRE*lampOn*4.6*th/(1.+d2*.045)+c*vec3(.66,.78,1.)*bolt.w*.45;for(int i=0;i<3;i++){vec3 B=bowls[i].xyz-W;float q=dot(B,B);col+=c*FIRE*bowls[i].w*1.3/(1.+q*.22);}
  o=vec4(air(col,W,t),1.);}`;
export const palmVS = HEAD + GUST + `
layout(location=0) in vec2 a;layout(location=1) in vec4 b;layout(location=2) in vec4 c;out vec3 W,N;out vec2 uv;out float tr; // b: the crown, and the height of its trunk. c: which way, droop, length, trunk or frond
void main(){uv=a;tr=c.w;float g=gust(b.xz)*wind,sw=sin(T*1.7+b.x)*mix(.16,.11,titleLook);vec2 wd=vec2(.80,.60);vec3 top=b.xyz+vec3(wd.x,0.,wd.y)*(g*.9+sw)*.9;vec3 p;
  if(c.w>.5){float t=a.y;vec3 f=vec3(b.x-wd.x*1.2*c.x,b.y-b.w,b.z-wd.y*1.2*c.x);p=mix(f,top,t);p.xz+=wd*sin(t*3.14)*-.5*c.x;vec3 s=normalize(cross(vec3(0,1,0),eye-p));p+=s*(a.x-.5)*mix(.50,.30,t);N=normalize(normalize(eye-p)*.7+s*(a.x-.5)*2.);}
  else{float t=a.x,L=c.z;vec2 d=vec2(cos(c.x),sin(c.x));float w=dot(d,wd);d=normalize(d+wd*g*.75*t);float lift=c.y+.28*g*w,fl=sin(T*(5.+c.x)+t*4.+c.x*9.)*mix(.09,.065,titleLook)*g*t;
    vec3 dir=vec3(d.x,0.,d.y);p=top+dir*L*(t-.12*t*t)+vec3(0.,L*(lift*t-(.62+.34*c.y)*t*t+fl),0.);vec3 along_=normalize(dir+vec3(0.,lift-2.*(.62+.34*c.y)*t,0.)),s=normalize(cross(along_,vec3(0.,1.,0.)));float wide=1.25*sin(3.14*pow(t*.93+.05,.62))*(L/4.2);
    p+=s*(a.y-.5)*2.*wide*.62-vec3(0.,1.,0.)*abs(a.y-.5)*wide*.85;N=normalize(cross(s,along_)+s*(a.y-.5)*1.3);}
  W=p;gl_Position=VP*vec4(p.x,p.y*flip,p.z,1.);}`;
export const palmFS = HEAD + AIR + `in vec3 W,N;in vec2 uv;in float tr;out vec4 o;void main(){if(flip<0.&&W.y<0.)discard;vec3 c;
  if(tr>.5){float r=fract(uv.y*26.+abs(uv.x-.5)*.9);c=mix(vec3(.10,.070,.045),vec3(.27,.19,.12),r)*(1.-1.1*abs(uv.x-.5));}
  else{float s=abs(uv.y-.5)*2.,k=fract(uv.x*30.-s*2.6);if(s>.05&&k>mix(.74,.30,s))discard;c=mix(vec3(.050,.085,.030),vec3(.19,.20,.07),k*.6+uv.x*.4);}
  vec3 v=eye-W;float t=length(v);v/=t;vec3 n=normalize(N);if(dot(n,v)<0.)n=-n;vec3 L=lamp-W;float d2=dot(L,L);L/=sqrt(d2);float th=max(0.,dot(n,L))+.5*max(0.,-dot(n,L));
  vec3 col=c*(cTop*.8+cLow*.35+cFog*.15)*(.55+.45*n.y)+c*cKey*.5*max(0.,dot(n,keyDir)*.6+.5)+c*FIRE*lampOn*5.*th/(1.+d2*.035)+c*vec3(.66,.78,1.)*bolt.w*.5;o=vec4(air(col,W,t),1.);}`;
export const leafVS = leafV(HEAD, GUST), leafFS = leafF(HEAD, AIR);
// Clay bowls with a wick in them, afloat. One for each game.
export const bowlVS = HEAD + WAVES + `
layout(location=0) in vec3 a;layout(location=1) in vec3 b;uniform vec4 at;out vec3 W,N,P;void main(){float c=cos(at.w),s=sin(at.w);P=a;vec3 q=a,n;float cr;vec3 o_=swell(at.xz,n,cr);n=normalize(vec3(n.x,1.6,n.z));vec3 r=normalize(cross(n,vec3(0.,0.,1.)));vec3 f=cross(r,n);q=vec3(q.x*c-q.z*s,q.y,q.x*s+q.z*c);vec3 m=vec3(b.x*c-b.z*s,b.y,b.x*s+b.z*c);
  // Shallow saucer, fitting a hand rather than a person. Imperfect thrown clay rim.
  float rim=smoothstep(.10,.30,P.y)*sin(atan(P.z,P.x)*5.+.7)*.019;
  q*=mix(vec3(1.),vec3(.76,.68,.76),titleLook);
  q.y+=titleLook*rim;
  m=normalize(m*mix(vec3(1.),vec3(.68,.76,.68),titleLook));
  W=at.xyz+r*q.x+n*q.y+f*q.z;N=r*m.x+n*m.y+f*m.z;gl_Position=VP*vec4(W.x,W.y*flip,W.z,1.);}`;
export const bowlFS = HEAD + SKY + AIR + `in vec3 W,N,P;out vec4 o;uniform float lit;void main(){if(flip<0.&&W.y<-.1)discard;vec3 n=normalize(N),v=eye-W;float t=length(v);v/=t;float g=g4(P.xz*.35+P.y*.3).r,rr=length(P.xz);vec3 c=mix(vec3(.17,.085,.048),vec3(.36,.19,.105),g);c*=1.-.45*smoothstep(.03,.0,abs(P.y-.20))-.35*smoothstep(.02,.0,abs(P.y-.28));
  vec3 col=c*(cTop*1.2+cLow*.8+cFog*.3)+c*cKey*.4*max(0.,dot(n,keyDir))+c*vec3(.66,.78,1.)*bolt.w;vec3 F=vec3(0.,.52,0.)-P;float d2=dot(F,F);bool in_=dot(n.xz,P.xz)<0.;if(in_||P.y>.30)col+=c*FIRE*lit*2.2/(.12+d2);col+=c*FIRE*lit*.16*(P.y>.2?1.:.35);
  vec3 L=lamp-W;float q=dot(L,L);L/=sqrt(q);col+=c*FIRE*lampOn*4.5*max(0.,dot(n,L))/(1.+q*.04);float f=pow(1.-max(0.,dot(n,v)),4.);col+=sky(reflect(-v,n),0.)*f*.5;
  if(titleLook>.5){
    // Waterlogged terracotta, irregular kiln flecks, wheel toolmarks, an oil-darkened basin.
    float pits=g4(P.xz*2.7+P.y*vec2(1.9,-2.1)).a, speck=g4(P.xz*8.7+P.y*vec2(11.,-7.)).r;
    float wheel=.5+.5*sin(P.y*102.+pits*5.);
    vec3 clay=mix(vec3(.075,.038,.021),vec3(.24,.126,.072),g*.60+pits*.40);
    clay*=mix(.69,1.08,speck)*mix(.86,1.,wheel);
    float basin=float(in_)*(1.-smoothstep(.08,.21,P.y)), wet=(1.-smoothstep(-.02,.13,P.y));
    clay=mix(clay,vec3(.026,.017,.011),max(basin*.79,wet*.45));
    // Close, low warm light spills over the inner rim; a dark wet body catches sky.
    vec3 warm=vec3(1.,.49,.16);vec3 toWick=vec3(0.,.34,0.)-P;float a=dot(toWick,toWick);
    float wickLit=float(in_||P.y>.27)*max(.15,dot(normalize(toWick),n));
    col=clay*(cTop*1.35+cLow*.90+cFog*.40)+clay*cKey*.50*max(0.,dot(n,keyDir));
    col+=clay*warm*lit*wickLit*1.45/(.11+a);
    float sheen=pow(max(0.,dot(n,normalize(v+normalize(toWick)))),mix(22.,62.,basin));
    col+=warm*lit*sheen*(.026+basin*.12)+sky(reflect(-v,n),0.)*f*mix(.09,.30,max(basin,wet));
    col+=clay*warm*lampOn*3.8*max(0.,dot(n,L))/(1.+q*.04)+clay*vec3(.70,.79,.92)*bolt.w*.65;
  }
  o=vec4(air(col,W,t),1.);}`;
// Flames and their glow, rain, lightning: light alone, added to what is there.
export const fireVS = HEAD + `uniform vec4 at;uniform vec3 size;out vec2 q;void main(){q=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;vec3 p=vec3(at.x,at.y,at.z);vec3 f=normalize(eye-p),r=normalize(cross(vec3(0.,1.,0.),f)),u=cross(f,r);p+=r*q.x*size.x+u*q.y*size.y+f*.3;gl_Position=VP*vec4(p.x,p.y*flip,p.z,1.);}`;
export const fireFS = HEAD + `in vec2 q;out vec4 o;uniform vec4 at;uniform vec3 size;uniform float amt;void main(){float r=length(q);vec3 c;
  if(size.z>.5){vec2 p=q;p.y+=.55;p.x+=(g4(vec2(at.w*.37+q.y*.035-T*.11,at.w)).r-.5)*.85*max(0.,p.y)+.10*wind*max(0.,p.y)*p.y;float w=.30*pow(max(0.,1.-p.y/1.42),.75)*smoothstep(-.22,.12,p.y);
    float k=smoothstep(1.,.15,abs(p.x)/max(w,.001))*step(p.y,1.42)*step(-.22,p.y);c=mix(vec3(2.6,.62,.10),vec3(5.2,3.1,1.25),k*k)*k*(1.-.45*smoothstep(.5,1.4,p.y));c*=1.-.6*smoothstep(.10,-.12,p.y);}
  else c=FIRE*(exp(-r*r*7.)*.34+exp(-r*r*46.)*.9)*smoothstep(1.,.6,r);
  if(titleLook>.5&&size.z>.5){
    // An oil wick in wind: uneven tapered tongue, bright core, faint blue base;
    // the soft tip fluctuates rather than tracing a cartoon orange outline.
    float h=(q.y+.83)/1.62;
    float wav=g4(vec2(at.w*.23+q.y*.071-T*.18,at.w+T*.024)).r-.5;
    float wobble=(sin(T*9.7+at.w*13.)*.055+wav*.38)*h*h;
    float bend=wind*.16*h*h+wobble;
    float width=.35*pow(max(0.,1.-h),.65)*smoothstep(-.06,.14,h);
    float body=exp(-pow((q.x-bend)/max(.025,width),2.)*2.3);
    float top=1.-smoothstep(.79,.99,h+wav*.10);
    float foot=smoothstep(-.02,.08,h),core=exp(-pow((q.x-bend*.74)/max(.012,width*.52),2.)*2.0);
    vec3 amber=vec3(1.62,.52,.11),white_=vec3(4.3,2.6,1.25);
    c=(amber*body+white_*core*.74)*top*foot*(1.-smoothstep(1.,1.12,h));
    c+=vec3(.20,.28,.58)*body*(1.-smoothstep(.05,.18,h))*foot*.35;
  }
  o=vec4(c*amt,0.);}`;
export const rainVS = HEAD + `
layout(location=0) in vec4 b;uniform vec4 fall;out float k,x;void main(){ // fall: how it is blown, how fast it drops, and how long each streak is
  vec3 B=vec3(34.,20.,34.);vec3 v=vec3(fall.x*.80,-fall.y,fall.x*.60);vec3 p=mod(b.xyz*B+v*T*(.8+.4*b.w)-eye+B*.5,B)-B*.5+eye;float e=float(gl_VertexID>>1),s=float(gl_VertexID&1)-.5;
  p.xz+=fall.z*vec2(sin(T*1.3+b.w*40.),cos(T*1.1+b.w*30.));vec3 q=p+normalize(v)*fall.w*(e-.5)*(.6+.8*b.w);float t=length(p-eye);vec3 d=normalize(cross(v,p-eye));float w=max(.0085+.012*fall.z*2.,t*px.y*.55);q+=d*s*w*(fall.w<.15?2.6:1.);
  x=s*2.;vec3 L=lamp-p;float a=(.010+.05*length(cFog))+.42*lampOn/(1.+dot(L,L)*.05)*.55+bolt.w*.10;k=a*smoothstep(1.2,4.,t)*smoothstep(19.,9.,t)*clamp(.012/w*1.6,.25,1.)*step(.12,p.y);gl_Position=VP*vec4(q,1.);}`;
export const rainFS = HEAD + `in float k,x;uniform vec3 tint;out vec4 o;void main(){o=vec4(mix(tint,FIRE*1.4,mix(.35,.22,titleLook))*k*(1.-x*x)*mix(1.,.84,titleLook),0.);}`;
export const boltVS = HEAD + `layout(location=0) in vec4 a;out float s,k;void main(){s=a.w>0.?1.:-1.;k=abs(a.w);vec4 p=VP*vec4(a.xyz,1.);p.x+=s*px.x*p.w*mix(1.2+2.6*k,.45+1.10*k,titleLook);gl_Position=p;}`;
export const boltFS = HEAD + `in float s,k;out vec4 o;void main(){float a=1.-abs(s);vec3 old=vec3(.72,.82,1.)*(pow(a,2.)*7.+a)*bolt.w*k;
  // Thin warm-white ionised channel inside a softer blue edge. Distant strands
  // fade with altitude and cloud opacity, not a neon tube with a hard end.
  vec3 core=mix(vec3(.45,.61,.84),vec3(.91,.94,1.),pow(a,3.))*(pow(a,5.)*3.2+a*.45)*bolt.w*pow(k,.82);
  o=vec4(mix(old,core,titleLook),0.);}`;
// ---------------------------------------------------------------- the lens
const QUAD = `#version 300 es
precision highp float;out vec2 uv;void main(){vec2 q=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);uv=q*.5+.5;gl_Position=vec4(q,0.,1.);}`;
export const quadVS = QUAD;
export const blurFS = `#version 300 es
precision highp float;in vec2 uv;out vec4 o;uniform sampler2D a;uniform vec3 d;void main(){vec3 c=vec3(0.);if(d.z>0.){for(int i=0;i<4;i++){vec3 s=texture(a,uv+(vec2(i&1,i>>1)-.5)*2.*d.xy).rgb;float l=max(s.r,max(s.g,s.b));c+=min(s,vec3(6.))*smoothstep(d.z,d.z*2.4,l)*.25;}}
  else{float w[5]=float[5](.227,.194,.121,.054,.016);c=texture(a,uv).rgb*w[0];for(int i=1;i<5;i++)c+=(texture(a,uv+d.xy*float(i)).rgb+texture(a,uv-d.xy*float(i)).rgb)*w[i];}o=vec4(c,1.);}`;
export const lensFS = `#version 300 es
precision highp float;in vec2 uv;out vec4 o;uniform sampler2D a,b1,b2;uniform vec3 tint;uniform float T,open,titleLook;uniform vec2 px;
vec3 film(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 direct=texture(a,uv).rgb;
  // Title-only optical softness: two subpixel taps in the existing composite,
  // not another blur pass, framebuffer or temporal trail.
  if(titleLook>.5){vec2 d=px*.65;direct=mix(direct,(texture(a,uv+d).rgb+texture(a,uv-d).rgb)*.5,.24);}
  vec3 c=direct+texture(b1,uv).rgb*mix(.55,.54,titleLook)+texture(b2,uv).rgb*mix(.75,.65,titleLook);vec2 q=uv-.5;c*=1.-.85*dot(q,q)*1.3;c*=1.18*open;float l=dot(c,vec3(.25,.6,.15));c=mix(vec3(l),c,mix(1.08,1.025,titleLook));c=film(c);c=pow(c,vec3(.4545));
  float n=fract(sin(dot(floor(uv/px),vec2(12.9898,78.233))+T)*43758.5453)-.5;c+=n*mix(.022,.014,titleLook);o=vec4(c,1.);}`;
