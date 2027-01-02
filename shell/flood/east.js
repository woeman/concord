// The three places added after the first six: Dhiban (Jordan), Palmyra (Syria) and Megiddo (Israel). Their shapes come from
// build/east.py. Here are their colours and weather (EAST), what their surfaces look like (REL, COLOUR), and their trees (leaf).
// Kinds 0 to 5 are the first six, 6 is the thing in the storm, 7 to 9 are these.
// n: the number of the match. fires: [x, y, z, size], burning on the shore. trees: [x, y, z, crown height, width, lean, blossom].
export const EAST = [
  { n: 8, file: 'dhiban', kind: 7, far: 61, tall: 4.4, turn: -.05, mid: [0, 9.5], home: [-6.6, 6.2, 22.5], palms: [], reeds: .35,
    top: [0.040, 0.030, 0.078], low: [0.120, 0.080, 0.135], glow: [0.56, 0.255, 0.105], sea: [.018, .044, .050], fog: [0.050, 0.036, 0.050], key: [1.10, 0.62, 0.32], from: .62, haze: 0.0052, wind: 1.28, fall: [17, 1.0, .9, .16], drops: [1.15, .86, .48], fires: [[.1, 16.3, 5.6, .55], [5.3, 16.3, 5.6, .55]] },
  { n: 9, file: 'palmyra', kind: 8, far: 57, tall: 4.1, turn: .20, mid: [-1, 8.5], home: [3.2, 5.5, 14], palms: [[-7.2, 9.0, 6.2], [12.2, 8.6, 7.5], [15.5, 6.2, 9], [18.8, 8.8, 6.6], [20.5, 3.5, 8.6], [-25.5, 3.5, 7.5]], reeds: .5,
    top: [0.060, 0.026, 0.084], low: [0.200, 0.084, 0.125], glow: [0.86, 0.37, 0.185], sea: [.010, .066, .068], fog: [0.056, 0.030, 0.042], key: [1.30, 0.68, 0.42], from: -.52, haze: 0.0046, wind: 1.02, fall: [9, .8, .8, .12], drops: [1.25, .78, .52], fires: [[-14.6, 1.2, -3.2, 1.1], [-7.6, 1.1, -3.6, 1.0], [-20.8, 1.2, -3.4, .9]] },
  { n: 10, file: 'megiddo', kind: 9, far: 59, tall: 4.2, turn: -.08, mid: [0, 9], home: [3.5, 6, 20], palms: [], reeds: .7,
    top: [0.016, 0.042, 0.062], low: [0.050, 0.120, 0.150], glow: [0.52, 0.385, 0.20], sea: [.010, .068, .066], fog: [0.026, 0.045, 0.045], key: [0.86, 0.66, 0.36], from: .46, haze: 0.0044, wind: .92, fall: [6, 1.5, .9, .11], drops: [1.7, 1.02, 1.16], fires: [],
    trees: [[-15.5, 1.1, 10.5, 4.6, 2.7, .5, 0], [-20.5, .9, 6.5, 4.2, 2.6, -.4, 1], [-3.2, 1.2, 13.4, 3.9, 2.3, .4, 0], [15.8, 1.6, 9.8, 4.5, 2.7, -.4, 1], [21.5, 1.4, 5.5, 4.4, 2.8, .3, 0], [-14.5, 3.6, 3.2, 3.9, 2.4, .2, 1], [5.2, 2, 11, 3.4, 2.1, -.3, 1], [19.5, 4, -.5, 3.8, 2.4, .2, 0]] },
];
// ---------------------------------------------------------------- the small relief of each surface (rel, in paint.js)
export const REL = `
#elif KIND==7
  if(P.x<-7.&&P.z>12.5&&P.y>.9)return .03*g.z+.012*g.w+pores*.008;
  if(P.y>10.9&&abs(P.x-2.)<15.5&&P.z>-13.){float b=brick(u,vec2(.58,.27),id);return b*.05*(.5+.7*id)+.05*g.y+.02*g.w+pores*.010;}
  float bed=g4(vec2(p.y*.12+g.x*.04,.37)).r,b2=g4(vec2(p.y*.43+g.x*.10,.71)).r;return (.62*bed+.34*b2)*(1.-.7*abs(n.y))+.24*g.y+.13*g.z+.03*g.w;
#elif KIND==8
  if(p.y>1.4&&p.z<-3.&&length(p.xz-vec2(-10.6,-9.4))<6.2)return .05*g4(vec2(u.x*2.3,u.y*.13)).r+.02*g.w;float b=P.z>3.&&abs(P.x-2.)>8.?.6:brick(u,vec2(1.15,.52),id);
  return b*.022*(.5+.7*id)+.05*g.y+.03*g.z+.014*g.w+pores*.008;
#elif KIND==9
  float turf=smoothstep(.34,.62,n.y)*step(p.y,9.);float b=brick(u,vec2(.60,.29),id);
  return mix(b*.050*(.5+.7*id)+.06*g.y+.02*g.w+pores*.009,.10*g.z+.13*g4(u*.62).r+.05*g4(u*2.1).r,turf);`;
// ---------------------------------------------------------------- their colours (main of stoneFS, in paint.js)
export const COLOUR = `
#elif KIND==7
  vec2 sq=P.xz-vec2(-11.2,16.6);sq=vec2(sq.x*.9872+sq.y*.1593,-sq.x*.1593+sq.y*.9872);
  if(abs(sq.x)<2.4&&abs(sq.y)<1.1&&P.y>1.3){ // Mesha's black stone, and what he had cut on it
    c=mix(vec3(.030,.031,.036),vec3(.085,.083,.088),mid*.6+sm*.5);gloss=.52;
    vec2 a=vec2((sq.x+1.62)/3.24,1.-(P.y-1.55)/5.55);if(n.z>.6&&a.x>0.&&a.x<1.&&a.y>0.&&a.y<1.){vec2 gx=dFdx(a)*.8,gy=dFdy(a)*.8;float h=textureGrad(beasts,a,gx,gy).r;float hx=textureGrad(beasts,a+vec2(.006,0.),gx,gy).r,hy=textureGrad(beasts,a+vec2(0.,.003),gx,gy).r;
      c=mix(c,vec3(.58,.51,.41),h*.9);nb=normalize(nb+vec3((hx-h),-(hy-h),0.)*.9);gloss=mix(gloss,.1,h);}
  }else if(P.y>10.9&&abs(P.x-2.)<15.5&&P.z>-13.){float b=brick(u,vec2(.58,.27),id);c=mix(vec3(.43,.33,.20),vec3(.66,.53,.34),mid)*(.70+.48*id)*mix(.44,1.,b);float pl=smoothstep(.45,.62,g4(u*.17+P.z*.05).r);if(P.z<3.)c=mix(c,vec3(.64,.50,.33)*(.8+.4*sm),pl*.75);win=step(P.z,3.2);}
  else{float bed=g4(vec2(P.y*.13+mid*.05,.37)).r;c=mix(vec3(.38,.25,.14),vec3(.74,.60,.40),bed);c=mix(c,vec3(.52,.29,.19),smoothstep(.56,.80,g4(vec2(P.y*.19,.11)).r)*.55);c=mix(c,vec3(.30,.27,.13),smoothstep(.55,.9,n.y)*smoothstep(.35,.75,mid+.3*sm)*.6);
    if(P.z>3.&&P.y>.4){ // the caravan on the road: pale camels, dyed packs
const vec3 rd[7]=vec3[7](vec3(25.,-.6,9.5),vec3(17.,1.2,11.2),vec3(8.,3.6,11.6),vec3(-1.,6.,10.6),vec3(-6.5,7.4,8.4),vec3(-4.,8.6,6.2),vec3(2.6,10.3,5.4));
      for(int i=0;i<8;i++){float t=(.20+float(i)*.128)*3.4;int k=int(t);vec3 e3=rd[k+1]-rd[k],at=rd[k]+e3*fract(t);vec2 f2=normalize(e3.xz),q=P.xz-at.xz;float u1=dot(q,f2),v1=abs(q.y*f2.x-q.x*f2.y),up=P.y-at.y-e3.y/length(e3.xz)*u1;
        if(abs(u1)<2.4&&v1<1.&&up>.10&&up<3.8){c=mix(vec3(.38,.255,.15),vec3(.66,.49,.32),sm*.5+.5*smoothstep(.4,2.2,up));gloss=.1;bool rides=i==2||i==5;
          if(i==7||rides&&up>2.55)c=vec3(.62,.55,.44)*(.7+.5*sm);else if(abs(u1)<.68&&up>1.28&&(v1>.36||up>1.98))c=(i%3==0?vec3(.30,.050,.038):i%3==1?vec3(.055,.085,.19):vec3(.40,.24,.075))*(.65+.7*sm);}}}}
#elif KIND==8
  vec2 ar=P.xz-vec2(2.,6.5);ar=vec2(ar.x*.995-ar.y*.0998,ar.x*.0998+ar.y*.995);vec2 tp=P.xz-vec2(12.5,-12.5);tp=vec2(tp.x*.9928-tp.y*.1197,tp.x*.1197+tp.y*.9928);
  float cut=(abs(ar.x)<8.&&abs(ar.y)<1.85)||(abs(tp.x)<7.6&&abs(tp.y)<4.5)||P.y>15.&&P.x>0.||P.z<-9.&&P.x<1.?1.:0.;float b=mix(1.,brick(u,vec2(1.15,.52),id),cut);id=mix(.5+.4*(sm-.5),id,cut);c=mix(vec3(.55,.375,.24),vec3(.80,.60,.41),mid*.8+.2*id)*(.84+.22*id)*mix(.68,1.,b);c=mix(c,vec3(.62,.36,.25),smoothstep(.55,.9,big)*.45);gloss=.22;
  vec2 sg=P.xz-vec2(-10.6,-9.4);float sd=length(sg);
  if(P.z<-10.&&P.y<11.&&P.x<-2.&&n.y>.0){c=mix(c,vec3(.44,.25,.17)*(.6+.6*sm),.7);}
  if(P.y<1.05&&n.y>.45){c=mix(vec3(.47,.29,.17),vec3(.66,.44,.27),mid)*(.75+.5*sm);}
  float ty=(P.y-.4)/1.4;if(sd<6.2&&P.y>1.4){float gr=g4(vec2(u.x*2.3,u.y*.13)).r;c=mix(vec3(.105,.062,.036),vec3(.30,.185,.105),gr)*(.7+.5*sm);gloss=.16;
    bool hide=(ty>4.4&&ty<7.3||ty>9.9&&ty<12.7)&&sd>2.2;if(hide){float h=g4(u*.31+.2).r;c=mix(vec3(.20,.105,.060),vec3(.44,.29,.185),smoothstep(.42,.62,h));}
    if(ty>12.85&&ty<14.3)c=vec3(.23,.145,.085)*(.6+.8*sm);if(ty>16.1)c=vec3(.52,.030,.034)*(.7+.5*sm);}
  // the cloths: purple in the arch for Zenobia, red on the Roman standard, red on the Roman tower, pale tents with red stripes
  vec2 au=P.xz-vec2(2.,6.5);au=vec2(au.x*.995-au.y*.0998,au.x*.0998+au.y*.995);if(abs(abs(au.x)-5.52)<.75&&au.y>2.02&&P.y>5.&&P.y<8.75){c=mix(vec3(.17,.020,.155),vec3(.34,.050,.29),sm*.7+.3*mid);if(P.y<5.75&&P.y>5.5||abs(abs(abs(au.x)-5.52)-.50)<.05)c=vec3(.74,.46,.14);gloss=.24;}
  if(P.y>.75&&P.y<2.6&&n.y>.2&&(length(P.xz-vec2(-17.6,-4.2))<2.4||length(P.xz-vec2(-4.6,-5.4))<2.4)){c=mix(vec3(.62,.53,.41),vec3(.42,.060,.050),step(.62,fract(P.z*.9+P.x*.35)))*(.75+.4*sm);}
#elif KIND==9
  float b=brick(u,vec2(.60,.29),id);c=mix(vec3(.50,.385,.235),vec3(.78,.645,.43),mid)*(.72+.44*id)*mix(.46,1.,b);
  vec2 pq=P.xz-vec2(1.6,-7.6);if(P.y>8.4&&abs(pq.x-.9)<6.&&abs(pq.y)<3.9)c=mix(vec3(.66,.61,.50),vec3(.86,.81,.69),mid)*(.86+.14*b)*(.8+.3*sm);win=step(P.y,18.6)*step(P.z,-.9)*step(12.5,P.y); // the white house
  bool trunk=false;
  float turf=smoothstep(.30,.60,n.y+.25*(sm-.5))*step(P.y,8.9);vec2 rmp=vec2(P.x-7.6-.045*pow(max(0.,P.z-4.6),1.6),P.z);if(abs(rmp.x)<2.15&&P.z>3.&&P.z<20.3&&P.y>1.2)turf=0.;
  vec3 grass=mix(vec3(.105,.155,.045),vec3(.29,.335,.115),sm*.65+.35*mid);grass=mix(grass,vec3(.34,.145,.075),smoothstep(.58,.80,big+.25*(mid-.5))*.75);
  float fl=g4(u*1.9+.3).r;grass=mix(grass,vec3(.62,.10,.07),smoothstep(.70,.78,fl)*.75*(1.-smoothstep(.04,.10,soft))*smoothstep(.45,.6,mid)); // anemones, after the rain
  c=mix(c,grass,turf);if(P.y<8.2&&n.y<.55&&turf<.5&&P.z>8.&&abs(rmp.x)>2.2&&P.y>1.5&&length(P.xz-vec2(-9.4,7.6))>6.)c=mix(vec3(.15,.115,.080),vec3(.33,.27,.20),sm);
  vec2 mm=P.xz-vec2(-9.4,7.6);float pool=exp(-dot(mm-vec2(.5,.6),mm-vec2(.5,.6))*.11)*smoothstep(5.5,.2,P.y);`;
// light of its own: the camp fires, and the water inside the hill at Megiddo
export const LIGHT = `
#if KIND>6
  for(int i=0;i<3;i++){vec3 B=camp[i].xyz-W;float q=dot(B,B);if(q>400.)continue;col+=c*FIRE*camp[i].w*max(0.,dot(nw,B/sqrt(q))*.85+.15)/(1.+q*.10)*3.4*ao;}
#endif
#if KIND==7||KIND==9
  { // a few windows with somebody at home
  vec2 wc=u/vec2(2.3,2.1),wi=floor(wc),wf=(fract(wc)-.5)*vec2(2.3,2.1);float wh=fract(sin(dot(wi,vec2(12.98,78.23))+floor(P.z*.4)*3.1)*4375.5);
  float on=win*step(.70,wh)*step(abs(n.y),.25)*smoothstep(.20,.14,abs(wf.x))*smoothstep(.31,.24,abs(wf.y));
  col+=vec3(1.,.44,.12)*on*(.62+.12*sin(T*(1.3+wh)+wh*40.));}
#endif
#if KIND==9
  col+=c*vec3(.16,.85,.74)*pool*(2.3+.16*sin(P.x*3.+P.y*4.+T*1.7)+.16*sin(P.z*4.-P.y*3.+T*1.25))*1.25*ao;
#endif
`;
// ---------------------------------------------------------------- leaves: one small spray of them on each card
export const leafVS = (HEAD, GUST) => HEAD + GUST + `
layout(location=0) in vec2 a;layout(location=1) in vec4 b;layout(location=2) in vec4 c;out vec3 W,N;out vec2 uv;out float sd,bl,dp; // b: where, and its size. c: which way it leans (two turns), seed, blossom; c.w holds depth in the crown too
void main(){uv=a;sd=c.z;bl=floor(c.w);dp=fract(c.w);float g=gust(b.xz)*wind;vec3 d=vec3(cos(c.x)*cos(c.y),sin(c.y),sin(c.x)*cos(c.y));vec3 s=normalize(cross(d,abs(d.y)>.9?vec3(1,0,0):vec3(0,1,0)));
  vec3 p=b.xyz+vec3(.80,0.,.60)*(g*.10+.05*sin(T*(2.1+c.z)+b.x*1.7+b.y))*(.4+dp)+vec3(0.,.035*sin(T*3.1+c.z*40.)*g,0.);float r=b.w;vec3 u=normalize(cross(s,d));s=s*cos(c.z*6.28+.12*sin(T*2.7+c.z*30.)*g)+u*sin(c.z*6.28);u=normalize(cross(s,d));
  p+=(s*(a.x-.5)+u*(a.y-.5))*2.*r;N=d;W=p;gl_Position=VP*vec4(p.x,p.y*flip,p.z,1.);}`;
export const leafFS = (HEAD, AIR) => HEAD + AIR + `in vec3 W,N;in vec2 uv;in float sd,bl,dp;out vec4 o;void main(){if(flip<0.&&W.y<0.)discard;vec2 q=uv*2.-1.;float in_=0.,k=0.,tip=0.;
  if(bl>.5){for(int i=0;i<4;i++){float j=float(i);vec2 m=.50*vec2(cos(j*2.1+sd*9.),sin(j*2.7+sd*5.)),z=q-m;float r=length(z),t=atan(z.y,z.x);float pet=.37*(.72+.28*abs(cos(t*2.5+sd*6.)));if(r<pet){in_=1.;k=fract(sd*7.+j*.37);tip=r/pet;}}}
  else{for(int i=0;i<5;i++){float j=float(i)-2.,y=j*.34+.1*sin(sd*20.);vec2 z=q-vec2((mod(float(i),2.)*2.-1.)*.36,y);float an=(mod(float(i),2.)*2.-1.)*.62;z=mat2(cos(an),-sin(an),sin(an),cos(an))*z;if(abs(z.y)<.115*(1.-z.x*z.x*4.4)){in_=1.;k=fract(sd*7.+j*.37);}}if(abs(q.x)<.035&&abs(q.y)<.8)in_=1.;}
  if(in_<.5)discard;vec3 v=eye-W;float t=length(v);v/=t;vec3 n=normalize(N);if(dot(n,v)<0.)n=-n;
  vec3 c=bl>.5?mix(vec3(.80,.50,.56),vec3(.95,.80,.82),tip)*(.78+.3*k):mix(vec3(.105,.135,.072),vec3(.36,.40,.275),k);c*=mix(.40,1.,dp);
  vec3 L=lamp-W;float d2=dot(L,L);L/=sqrt(d2);float th=max(0.,dot(n,L))*.8+.5*max(0.,-dot(n,L))+.12;
  vec3 col=c*(cTop*1.1+cLow*.55+cFog*.2)*(.6+.4*dp)+c*cKey*.42*(max(0.,dot(n,keyDir))*.7+.4*max(0.,-dot(v,keyDir))+.1)*dp+c*FIRE*lampOn*4.6*th/(1.+d2*.032)+c*vec3(.66,.78,1.)*bolt.w*.55;
  o=vec4(air(col,W,t),1.);}`;
// Where each leaf of a tree is. put([x, y, z]) gives its place in the world; r() is the same every time.
export function leaves(trees, put, r) {
  const b = [], c = [];
  for (const [x, y, z, h, w, lean, blossom] of trees) {
    const lumps = Array.from({ length: 9 }, (_, i) => { const t = i * 2.4 + r(), q = i ? w * (.38 + .34 * r()) : 0; return [x + lean + Math.cos(t) * q, y + h * (.80 + .26 * r()) - q * .16, z + Math.sin(t) * q, w * (.36 + .18 * r())]; });
    for (const [a, e, f, s] of lumps) for (let k = 0; k < (blossom ? 105 : 115); k++) {
      const t = r() * 6.2832, v = r() * 2 - 1, q = Math.sqrt(1 - v * v), d = Math.cbrt(.25 + .75 * r()), p = put([a + Math.cos(t) * q * s * d * 1.12, e + v * s * d * .78, f + Math.sin(t) * q * s * d * 1.12]);
      b.push(...p, (blossom ? .175 : .245) * (.75 + .5 * r())); c.push(t + (r() - .5) * 1.5, Math.asin(v) * .7 + (r() - .5) * 1.1, r(), (blossom && r() < .93 ? 1 : 0) + Math.min(.98, .15 + .5 * d * d + .33 * (v * .5 + .5)));
    }
  }
  return [new Float32Array(b), new Float32Array(c)];
}
