// The drawn hills and channels are design interpretations. The cell ownership is read-only.
// Compound relief, sun-facing rock strata and contour planting share the same height field.
#include <algorithm>
#include <numeric>
#include <cmath>
#include <iostream>
#include <fstream>
#include <cstdint>
#include <vector>
using namespace std;
constexpr int W=258,H=192,K=15,N=W*K,M=H*K,S=2;
using byte_t=unsigned char;
byte_t grid[H][W];
struct Mark{double x,z,r;};
struct Site{double x,z;int count;Mark a[2];} site[31];
struct RGB{
 double r,g,b;
 RGB operator+(const RGB& v)const{return {r+v.r,g+v.g,b+v.b};}
 RGB operator*(double k)const{return {r*k,g*k,b*k};}
};
double sat(double a){return min(1.,max(0.,a));}
double ease(double t){return t*t*(3-2*t);}
double sm(double a,double b,double x){return ease(sat((x-a)/(b-a)));}
double fract(double x){return x-floor(x);}
double sq(double x){return x*x;}
RGB mix(RGB a,RGB b,double t){t=sat(t);return a*(1-t)+b*t;}
double hash2(int i,int j){
 uint32_t h=uint32_t(i)*0x8da6b343u+uint32_t(j)*0xd8163841u;
 h^=h>>16;h*=0x7feb352du;h^=h>>15;h*=0x846ca68bu;h^=h>>16;
 return (h>>8)*(1./16777216.);
}
double n(double x,double z){
 int i=floor(x),j=floor(z);
 double a=ease(x-i),b=ease(z-j);
 return ((1-a)*hash2(i,j)+a*hash2(i+1,j))*(1-b)+((1-a)*hash2(i,j+1)+a*hash2(i+1,j+1))*b;
}
double fb(double x,double z){
 return .50*n(x,z)+.27*n(1.81*x+z,2.01*z-x+33)+.15*n(x*2.61-z*3.7,3.7*x+z*2.61)+.08*n(x*8.67,z*8.67);
}
double rock(double x,double z){
 double s=0,a=.49,c=1;
 for(int i=0;i<6;i++){
  double r=1.-abs(2*n(x,z)-1.);
  r*=r; s+=a*r*c; c=sat(.5+1.6*r);a*=.53;
  double u=x*1.8+z*.96;z=z*1.8-x*.96+17;x=u+3;
 }
 return s;
}
int land(double x,double z){return x<0||z<0||x>=W||z>=H?-1:int(grid[int(z)][int(x)])-1;}
double line(double x,double z,double a,double b,double u,double v){
 double s=sat(((x-a)*(u-a)+(z-b)*(v-b))/(sq(u-a)+sq(v-b)));
 return sqrt(sq(x-a-s*(u-a))+sq(z-b-s*(v-b)));
}
enum { Valley, Hill, Red, Green, Dune, Shore, Lava, Gorge };
constexpr int type[]={Red,Valley,Valley,Valley,Red,Hill,Dune,Hill,Green,Green,Hill,Green,Shore,Shore,Shore,Shore,Green,Green,Green,Lava,Hill,Red,Hill,Red,Dune,Dune,Red,Lava,Red,Gorge,Dune};
struct Mass{double x,z,w,d,s,slant;};
// Place shoulders on each side of the water, with the long escarpments running southwest.
const vector<Mass> ridges={
 {39,17,13,10,4,.2},{65,18,19,9,5,-.22},{84,11,9,7,3,0},
 {49,34,17,9,6,-.22},{64,35,12,8,5,0},{52,51,14,10,6,.35},
 {65,52,13,10,5,-.43},{40,60,11,11,6,-.6},{56,67,12,15,6,-.46},
 {44,80,16,11,5,.1},{54,88,13,12,6,.8},{56,101,13,8,6,.15},
 {74,74,9,16,3,-.8},{66,90,10,15,3,-.32},{82,87,10,13,4,-.42},
 {79,42,14,11,3,.4},{112,43,10,9,3,-.3},
 {88,57,14,11,4,-.53},{99,68,13,12,6,.46},{86,77,13,10,5,-.47},
 {93,82,12,8,4,-.6},{101,96,10,15,6,-.52},{101,87,11,8,4,-.24},
 {66,114,18,13,6,.5},{83,104,12,12,5,-.5},{81,121,10,14,5,-.4},
 {64,132,12,15,6,.3},{81,135,11,12,6,.35},{77,152,16,15,7,-.42},
 {61,159,11,18,6,.52},{68,173,10,11,4,.3},{89,160,12,12,4,-.35},
 {81,175,12,8,4,-.52},{106,161,17,9,5,-.33},{104,135,17,13,4,.57},
 {107,110,12,10,3,.54},{124,125,16,10,4,.38},{143,119,13,10,3,-.66},
 {158,102,15,11,4,-.42},{117,150,14,11,7,-.6},{139,135,19,14,7,-.45},
 {155,130,16,12,6,.28},{149,149,18,8,4,-.2},{162,145,15,9,6,-.34},
 {173,127,16,11,7,.25},{191,115,16,12,7,-.3},{196,128,13,10,5,.4},
 {202,97,15,14,6,.53},{220,81,16,9,6,.31},{236,98,19,11,6,-.15},
 {218,104,12,10,5,-.45},{233,120,14,12,4,-.8},{246,111,9,11,5,-.85}
};
vector<Mass> hills[31];
double room(int i,double x,double z){
 const Site &p=site[i];
 double X=x-p.x,Z=z-p.z;
 // Run the open ground out of each settlement along a saddle.
 double theta=-.39+.93*hash2(i,15);
 double u=X*cos(theta)+Z*sin(theta),v=Z*cos(theta)-X*sin(theta);
 double jitter=3.3*(fb(x*.17,z*.18)-.5);
 double a=hypot(u,v);
 double base=sm(4.5,10.1,hypot(.48*u,v)+min(0.,jitter));
 base*=.12+.88*sm(1.,6.,abs(v)+jitter);
 base*=sm(4.,6.,a);
 for(int j=0;j<p.count;j++){
  const Mark &m=p.a[j]; double d=hypot(x-m.x,z-m.z);
  double apron=sm(m.r*1.04+.32,m.r*1.17+4.7,d+min(0.,jitter));
  if(type[i]==Red||type[i]==Hill||type[i]==Lava)
    apron*=.26+.74*sm(.1,6.,hypot(.23*(x-m.x),(z-m.z)-.31*(x-m.x))+jitter);
  base=min(base,apron);
 }
 return base;
}
// Keep the full province bevel and the ownership ribbon. Distance is exact to the cell grid.
double edge(double x,double z,int i){
 double r=100;
 for(int v=int(z)-4;v<=int(z)+4;v++)for(int u=int(x)-4;u<=int(x)+4;u++){
  if(land(u,v)==i)continue;
  r=min(r,sq(max(0.,abs(x-u-.5)-.5))+sq(max(0.,abs(z-v-.5)-.5)));
 }
 return sqrt(r);
}
struct Sample{float h,ledges,grain;};
constexpr int U=6, A=W*U+1, B=H*U+1;
Sample field[A*B];
double spikes(double x,double z){return .63*rock(x*.21,z*.155)+.37*rock(.44*x+.09*z,.31*z-.11*x);}
Sample shape(double x,double z,int i){
 double e=edge(x,z,i),base=room(i,x,z),step=0;
 double rough=fb(.29*x,.28*z);
 double m=sm(1.38,4.92,e)*base,alt=0;
 int t=type[i];
 if(t==Dune){
  // Displaced crescent lips with a steep lee slope, fading into the flats.
  const double u=x+3.4*n(x*.08,z*.08),v=z+4*n(.055*x,.061*z+13);
  double a=.094*u+.048*v+.31*sin(.32*v-.12*u)+.57*fb(.13*x,.08*z);
  double s=fract(a+.044*(rough-.5));
  double crest=s<.27?s/.27:(1-s)/.73;
  alt=m*(.97+3.36*n(x*.037,z*.049))*(.12+.88*pow(max(0.,crest),1.42));
  step=crest;
 } else if(t==Gorge){
  double d=abs(z-60+.19*(x-221)+2.1*sin(x*.22)+1.6*rough);
  double ledge=sm(5.3,10.4,d+2.87*(rough-.5)+1.8*(fb(x*.75,.3*z)-.5));
  alt=m*ledge*(4.7+1.72*rock(.125*x,.17*z)+rough+1.15*sin(x*.19)+.52*sin(.31*z+rough));
  alt*=sm(1.1,4.4,min(line(x,z,190,72.1,211.4,62.85),line(x,z,211.4,62.85,229.4,62.85)));
  // Undercut the shoulders with fingers of deposited scree.
  double fingers=rock(.34*x+.052*z,.065*z+.032*x);
  // Broad benches on the far rim. Open a notch on the near side so the
  // foreground profile cannot eclipse the towers from the south.
  double south=sm(-3.,4.,z-60+.19*(x-221));
  double low=1.-south*(.30+.26*exp(-sq((x-235)/11.)));
  alt*=.86+.23*fingers+.071*sin(.54*x+rough);
  alt+=m*sm(3.8,8.4,d)*(.31+1.21*fingers);
  double bench=4.86+.46*sin(.17*x)+.41*rough+.29*sin(.31*z);
  alt=low*(min(bench,alt)+.29*max(0.,alt-bench));
  step=d;
 } else if(t!=Valley&&t!=Shore){
  double u=x+6*(fb(x*.12,z*.083)-.5),v=z+6*(fb(.12*z+.51,.094*x)-.5),h=0,h2=0;
  for(const auto &r:hills[i]){
   double d=sq((u-r.x)/r.w)+sq((v-r.z-r.slant*(u-r.x))/r.d);
   if(d<1.55){double a=r.s*pow(sat(1.-d/1.55),1.37);if(a>h){h2=h;h=a;}else h2=max(h2,a);}
  }
  double peak=spikes(x,z);
  h=(h+.18*h2)*(t==Green?.94+.24*peak:.43+1.39*peak);
  if(t==Green){
   // One narrow retaining wall between each pair of broad, cultivated treads.
   double grade=(h*.69+1.61*fb(x*.082,z*.11)+.12*peak)*1.12;
   step=grade;double tier=(floor(grade)+.08*fract(grade)+.92*sm(.74,.985,fract(grade)))/1.21;
   alt=m*(.31*h+1.19*tier);
  }else{
   if(t==Hill) h*=.83;
   if(i==0||i==4){
    double d=min(line(x,z,80.6,105.4,99,85),line(x,z,99,85,104.5,80.5));
    m*=sm(2.2,5.5,d);
   }
   if(i==4||i==5) m*=sm(1.3,3.8,line(x,z,81.5,57.3,100.3,53.6));
   // Read the escarpments as groups of overlapping spurs.
   double bands=rock(.28*u+.071*v,.185*v-.06*u),spine=rock(.108*x-.17*z,.033*z+.09*x);
   alt=m*(h+(.18+1.96*peak)*(.24+rough))*(.7+.75*spine+.31*bands);
   if(t==Red||t==Lava)alt+=m*sm(.2,1.6,h)*(.58*bands+.76*spine);
   if(i==0)alt*=.84;
   alt=min(6.4,alt)+.41*max(0.,alt-6.4);
   step=peak;
  }
 }
 // The tributaries always descend through passes, including the west side of the dam.
 if(x>60&&x<120&&z>40&&z<111){
  double north=min({line(x,z,68.1,72.1,82.4,57.3),line(x,z,82.4,57.3,100.45,53.6),line(x,z,100.45,53.6,118.3,55.45)});
  double south=min({line(x,z,80.6,105.4,91.4,96.12),line(x,z,91.4,96.12,99,85),line(x,z,99,85,104.5,80.5)});
  alt*=sm(.86,3.9,north)*sm(1.58,4.86,south);
 }
 if(t==Green){
  step=alt*1.24+.3*rough;
  double ledges=(floor(step)+sm(.74,1,fract(step))-.5)*.756;
  alt=alt+.73*sm(.3,1.,alt)*(ledges-alt);
 }
 if(i==0 || i==4){
  // Inner shoulders at the mouth of the gorge.
  double south=exp(-sq((x-104.5)/3.5)-sq((z-88.6)/2.61));
  double north=exp(-sq((x-99.4)/4.2)-sq((z-73.5)/3.25));
  alt+=base*sm(1.4,3,e)*(south+north)*6.3*(.51+spikes(x,z));
 }
 if(t==Red||t==Lava||t==Gorge||t==Hill){
  double fault=.89*alt+.43*fb(x*.49,z*.33)+.105*x-.078*z;
  double layer=fract(fault);
  alt+=sm(.49,1.9,alt)*(.26*(sm(.4,.8,layer)-layer)+.43*(rough-.48));
 }
 return {float(clamp(alt,0.,10.56)),float(step),float(rough)};
}
// Design study. Route rainfall into the steepest adjacent cell. Accumulation
// cuts the high rock and paints broken fans of silt below the gullies. The
// original watercourses, all flat bases and the ownership grid stay fixed.
float runoff[A*B]{};
void gutters(){
 vector<int> cells;
 for(int j=A+1;j<A*(B-1)-1;j++){
   int k=j%A;
   if(k==0||k==A-1||field[j].h<.015)continue;
   int id=land(k/double(U),floor(j/A)/double(U));
   if(id<0 || type[id]==Dune || type[id]==Green)continue;
   cells.push_back(j); runoff[j]=1;
 }
 sort(cells.begin(),cells.end(),[](int a,int b){
  return field[a].h==field[b].h?a<b:field[a].h>field[b].h;
 });
 const int dir[8]={1,A,-1,-A,A+1,A-1,-A+1,-A-1};
 for(int j:cells){
   double score=0; int out=-1;
   for(int k=0;k<8;k++){
    int at=j+dir[k];
    double slope=(field[j].h-field[at].h)*(k<4?1.:.7071);
    if(slope>score){score=slope;out=at;}
   }
   if(out>=0)runoff[out]+=runoff[j]*.965;
 }
 for(int j:cells){
  double v=.41*runoff[j]+.115*(runoff[j+1]+runoff[j-1]+runoff[j+A]+runoff[j-A])
    +.0325*(runoff[j+A+1]+runoff[j+A-1]+runoff[j-A+1]+runoff[j-A-1]);
  field[j].h-=min(.62,.12*log1p(v)) * sm(.47,1.86,field[j].h);
 }
}
Sample sample(double x,double z){
 x=clamp(x*U,0.,A-1.001);z=clamp(z*U,0.,B-1.001);
 int u=x,v=z;
 const auto *o=field+v*A+u;
 auto f=[&](float Sample::*m){return float((1-x+u)*((1-z+v)*(o[0].*m)+(z-v)*(o[A].*m))+(x-u)*((1-z+v)*(o[1].*m)+(z-v)*(o[A+1].*m)));};
 return {f(&Sample::h),f(&Sample::ledges),f(&Sample::grain)};
}
RGB fieldwork(double x,double z,double noise,double grain){
 // Irrigated strips follow local irrigation lines. Several patches share one head ditch.
 double u=x+.44*z+1.52*n(x*.19,z*.178)+3.85*n(x*.045,z*.076)+.28*noise;
 double v=z-.31*x+1.26*n(x*.17+12,z*.21)+2.93*n(x*.084,z*.054)-.26*noise;
 double bx=floor(u/6.9),bz=floor(v/6.2),h=hash2(bx,bz);
 double a=u/6.9-bx,b=v/6.2-bz;if(h>.54)swap(a,b);
 double w=a*(2+floor(4*h)),q=floor(w),f=hash2(7*bx+q,bz+657);
 double furrow=sin(62*b+f*3)*.045+.06*sin(153*b+f);
 RGB leaf=f<.24?RGB{128,152,49}:f<.52?RGB{63,107,49}:f<.83?RGB{89,136,52}:RGB{169,163,73};
 if(h<.32){
   double xx=fract(a*8+.55*grain)-.5,yy=fract(b*7-.50*grain)-.5;
   double d=hypot(xx,yy)+.16*(grain-.4);
   leaf=mix({116,123,61},{29,60,28},sm(.49,.30,d));
   leaf=mix(leaf,{96,128,47},sm(.32,.06,hypot(xx-.15,yy-.06)));
 }else{
   double turn=fract(w),rim=sm(.045,.19,turn)*sm(.967,.86,turn);
   leaf=mix(leaf,{174,137,68},sm(.77,.96,f)*.72);
   leaf=leaf*(.77+.31*rim+furrow*.82);
   leaf=mix(leaf,{34,70,32},sm(.61,.77,grain)*.81);
 }
 double m=min(min(a,1-a),min(b,1-b));
 leaf=mix(leaf,{165,158,98},sm(.063,.012,min(fract(w),1.-fract(w))));
 leaf=mix(leaf,{48,85,52},sm(.043,.021,m));
 leaf=mix(leaf,h<.59?RGB{173,168,100}:RGB{79,142,106},sm(.021,.006,m));
 return leaf*(.51+.52*noise+.48*grain);
}
RGB shade(int i,double x,double z){
 int t=type[i];const auto f=sample(x,z);
 double a=fb(x*.19+.48,z*.21),b=fb(x*1.09,z*1.21),v=n(x*3.9,z*4.4),d=hash2(x*K,z*K);
 double u=.52*a+.28*b+.2*v;
 double streak=rock(x*.42,z*.37);
 double detail=.40*(b-.5)+.28*(v-.5)+.17*(d-.5);
 double r=room(i,x,z),c=fb(.067*x,.079*z);
 RGB base={210,168,117};
 if(t==Dune){
  base=mix({185,127,66},{238,189,115},.45*c+.35*f.ledges+.25*a);
  double ripple=sin(16*(x*.72+z*.28)+11*a+9*c);
  detail=detail*.32+.019*ripple;
 }else if(t==Valley){
  double dry=i==3?sm(125.,141.,x+9*(a-.5)):0;
  double water=sm(.19,.45,c+.25*u);
  RGB plough=fieldwork(x,z,a,b);
  RGB patch=mix({55,85,39},plough,water);
  double grove=sm(.44,.76,v*.31+b*.49+.38*c-.03);
  patch=mix(patch,mix({32,56,29},{162,162,55},.41*d+.4*b+.38*(v-.5)),grove*.59);
  if(i==1||i==2){
   double bed=min(line(x,z,110.9,82.5,129,79.6),line(x,z,129,79.6,143.7,72.1));
   dry=max(dry,sm(4.5,1.5,bed+2.9*(b-.5))*.94);
   double periphery=sm(.7,.94,.61*c+.41*a+.19*b);
   dry=max(dry,periphery*.7);
  }
  dry=max(dry,sm(.63,.84,.63*c+.31*a+.16*b)*.67);
  base=mix(patch,mix({164,107,59},{238,194,139},u+.15*c),dry);
  detail*=.62;
 }else if(t==Shore){
  base=mix({155,103,60},{248,211,152},.52*a+.54*c);
  base=mix(base,{102,115,60},sm(.57,.75,.6*b+.4*c)*.75);
  detail*=.85;
  double puff=sm(.39,.73,a+.15*v);
  base=mix(base,{134,82,40},sm(.67,.86,c+.14*streak+.11*v)*.73);
  base=mix(base,mix({46,64,22},{194,174,82},min(1.,.54*v+.63*b)),sm(.69,.86,puff*.61+.39*b)*.81);
 }else{
  double strata=sin(3.8*f.h+z*1.21+x*.25+6.3*b+.66*v);
  double weight=.51*a+.29*b+.28*streak+.09*strata;
  if(t==Red||t==Lava){
   RGB soil=t==Red?mix({147,76,49},{217,142,86},weight):mix({43,37,45},{129,101,81},weight);
   RGB crag=t==Red?mix({90,41,36},{212,107,64},weight):mix({29,28,36},{113,84,70},weight);
   base=mix(soil,crag,sm(.04,1.9,f.h));
   if(i==28)base=mix(base,{129,135,63},.41*sm(.66,.83,c+.23*a)*(1-sm(.03,1.,f.h)));
   detail+=.1*(streak-.42);
  }else if(t==Hill){
   base=mix({128,74,46},{223,169,108},weight+.02);
   base=mix(base,{117,125,54},.58*sm(.59,.79,c+.17*b));
  }else if(t==Green){
   double treads=fract(f.ledges+.022*v),crop=hash2(int(f.ledges),floor(.1*z+.045*x+.19*a));
   double cut=sm(.66,.725,treads)-sm(.895,.98,treads);
   RGB green=mix({55,98,39},{176,181,74},.36*crop+.29*u+.28*c+.15*b);
   green=mix(green,{67,53,34},cut*.93);
   green=mix(green,{238,196,110},sm(.118,.015,abs(treads-.680))*.96);
   green=mix(green,{187,170,74},sm(.15,.009,abs(treads-.18))*.3);
   double stone=sm(.6,.75,streak*.53+.68*a)*.84;
   base=mix(green,mix({58,53,42},{176,133,82},weight),stone);
   base=mix(base,{42,75,38},.65*sm(.45,.69,b+.16*d)*sm(.64,.38,c));
  }else{
   double rim=sm(5.1,9.5,f.ledges+1.5*(a-.5));
   RGB grass=mix({105,122,46},fieldwork(x+57,z,a,b),.70);
   RGB ledge=mix({93,61,39},{226,172,102},weight+.10);
   ledge=mix(ledge,{139,143,65},sm(12.,25.,f.ledges)*.88);
   base=mix(grass,ledge,rim);
   detail+=.09*sin(6*x+8*a);
  }
 }
 // Morning rake across high-frequency detail and a small eight-sided sky occlusion.
 double l=sample(x-.15,z).h,ri=sample(x+.15,z).h,up=sample(x,z-.15).h,down=sample(x,z+.15).h;
 double dx=(l-ri)/.3,dz=(up-down)/.3,dl=sqrt(1+dx*dx+dz*dz);
 double sun=(.913*dx+.245*dz+.326)/dl;
 double oc=0;
 for(int j=0;j<8;j++){
   double e=cos(j*.78539816),g=sin(j*.78539816);
   oc+=sat(max((sample(x+e*.63,z+g*.63).h-f.h)/1.31,(sample(x+e*2.2,z+g*2.2).h-f.h)/3.05));
 }
 double light=1.+.29*(sun-.326)-.056*oc;
 double slope=sm(.32,1.6,hypot(dx,dz));
 if(t==Green){
  base=mix(base,{89,79,47},slope*.19);
  // Field walls at the foot of the ridge follow wider, less regular contour bands.
  double u0=fb(.073*x,.089*z);
  double shelf=2.5*sin(x*.14+u0*3.5)+1.84*sin(z*.24-.11*x+.48*a)+.23*x+.09*z+u0*2.41;
  double row=fract(shelf);
  RGB fieldsoil=mix({53,84,29},{141,156,52},.45*u0+.36*a+.24*(v-.5)+.24*hash2(floor(shelf),floor(z*.15)));
  fieldsoil=mix(fieldsoil,{61,57,39},sm(.12,.028,abs(row-.82))*.75);
  fieldsoil=mix(fieldsoil,{190,162,82},sm(.092,.01,abs(row-.69))*.77);
  fieldsoil=mix(fieldsoil,mix({54,80,31},{168,139,81},.26+.48*streak+.28*b),sm(.56,.83,c+.23*u)*.95);
  base=mix(base,fieldsoil,1-sm(.021,.63,f.h));
  double tuft=sm(.34,.75,b+.41*(v-.5))*sm(.4,.62,c+.35*(a-.5));
  base=mix(base,mix({25,54,32},{153,161,66},.34*v+.59*b),tuft*.95);
  detail+=.07*sin(4.1*x+3.7*z+24*a)+.21*(streak-.46)+.092*(d-.5);
 }
 if(t==Gorge||t==Red||t==Lava||t==Hill){
  double ridge=sin(4.33*f.h+4.4*streak+2.81*b+.79*z+.87*v),drape=rock(1.72*x+.21*f.h,.92*z-.36*f.h);
  double glint=sm(.65,.95,ridge);
  detail+=slope*(.51*(drape-.4)+.16*(glint-.25)+.27*(streak-.4));
  if(t==Gorge){
   double table=sm(10.,13.,f.ledges);
   base=mix(base,mix({95,73,51},{232,184,115},.6*drape+.43*b+.34*glint),slope*.76);
   base=mix(base,mix({121,103,58},{190,176,76},.6*c+.27*b),table*.59);
  }
 }
 if(t==Valley||t==Shore||t==Dune){
   double dust=sm(.55,.73,b+.12*(d-.5));
   double pebbles=sm(.73,.89,v+.18*(a-.4));
   detail+=.074*dust-.22*dust*pebbles;
 }
 if(t==Red||t==Lava||t==Hill)detail+=slope*.085*sin(7.4*f.h+1.7*z+3.*x+8.*b);
 double sand=0;
 if(t==Shore||t==Lava||t==Red){
   for(int j=0;j<8;j++){
     double ux=cos(j*.78539816),uz=sin(j*.78539816);
     if(land(x+ux*.87,z+uz*.87)==-1)sand=1;
     else if(land(x+ux*1.68,z+uz*1.68)==-1)sand=max(.44,sand);
   }
   base=mix(base,{238,203,142},sand*(t==Lava?.34:.77)*(.79+.34*v));
 }
 if(t==Red||t==Hill||t==Gorge||t==Lava){
   // Thin pale ledges strike across the darker rock. Warm deposited gravel
   // fans into shaded creases near the feet of the cliffs.
   double v0=f.h*1.74+.103*x-.088*z+.65*a+b*.21+.13*v;
   double q=fract(v0),band=hash2(int(floor(v0)),int(floor(v0))+32);
   RGB lip=t==Gorge?RGB{235,195,125}:t==Red?RGB{222,145,98}:t==Hill?RGB{203,160,109}:RGB{120,100,87};
   double stone=sm(.12,1.84,f.h)*(.4+.6*slope);
   base=mix(base,lip,stone*(.72*sm(.17,.022,abs(q-.78))+.17*band));
   detail+=stone*(.22*(band-.45)-.29*sm(.28,.06,abs(q-.43)));
   double flow=runoff[int(z*U)*A+int(x*U)];
   base=mix(base,mix(lip,{60,47,40},slope*.78),sm(6.,52.,flow)*(.17+.28*v));
   if(t==Red)base=mix(base,{171,113,78},.32*(1-slope));
   if(t==Gorge)base=mix(base,{162,109,69},sm(7.4,12.,f.ledges)*.46);
 }
 if(t==Dune) {
   detail+=.08*sm(.91,.99,f.ledges)-.043*sm(.61,.99,a);
   base=mix(base,{255,215,144},sm(.8,.995,f.ledges)*.34);
 }
 if(t==Valley){
   double damp=sm(.46,.77,.52*a+.29*c+.33*b);
   double straw=sm(.45,.76,.47*v+.53*b);
   base=mix(base,{39,77,29},.5*damp);
   base=mix(base,{188,165,78},straw*sm(.47,.78,c)*.36);
   detail+=.10*(v-.5)+.13*(d-.5);
 }
 if(t!=Valley&&t!=Dune){
   // Dirt on the outskirts ties each miniature base into the larger landscape.
   const Site &p=site[i];
   for(int j=0;j<p.count;j++){
      const auto &m=p.a[j]; double dist=hypot(x-m.x,z-m.z);
      double rim=sm(1.34*m.r,.62*m.r,dist+1.4*(a-.5)+.51*(b-.5));
      RGB dust=t==Green?RGB{142,130,65}:t==Lava?RGB{121,96,74}:RGB{190,144,94};
      base=mix(base,dust,.38*rim);
      detail-=.12*rim;
   }
 }
 base=base*(light+detail*(.81+.16*r));
 base=mix(base,{78,87,119},.13*sm(.31,-.55,sun));
 return base;
}
int main(){
 if(!ifstream("grid",ios::binary).read((char*)grid,W*H))return 1;
 for(int i=0;i<31;i++){
  Site &p=site[i];if(!(cin>>p.x>>p.z>>p.count)||p.count>2)return 2;
  for(int j=0;j<p.count;j++)cin>>p.a[j].x>>p.a[j].z>>p.a[j].r;
  for(auto r:ridges)if(abs(p.x-r.x)<r.w*2+41&&abs(p.z-r.z)<r.d*2+55)hills[i].push_back(r);
 }
 for(int j=0;j<B;j++)for(int k=0;k<A;k++){
   double x=double(k)/U,z=double(j)/U;int i=land(x,z);
   if(i>=0&&i<31)field[j*A+k]=shape(x,z,i);
 }
 gutters();
 ofstream height("ridges",ios::binary),out("colour",ios::binary);
 for(int z=0;z<=S*H;z++)for(int x=0;x<=S*W;x++)
   height.put(byte_t(clamp(round(24.*field[(z*U/S)*A+x*U/S].h),0.,255.)));
 vector<byte_t> row(3*N);
 for(int z=0;z<M;z++){
  for(int x=0;x<N;x++){
   int i=land(x/K,z/K);
   RGB a=i>=0&&i<31?shade(i,(x+.5)/K,(z+.5)/K):RGB{211,175,127};
   int q=x*3;for(double ch:{a.r,a.g,a.b})row[q++]=byte_t(clamp(ch,0.,255.));
  }
  out.write((char*)row.data(),row.size());
 }
}
