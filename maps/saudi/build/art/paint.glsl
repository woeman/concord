#version 300 es
// The finish: tone, then a Kuwahara filter, which gathers colour into strokes the way a brush does, then a little canvas.
precision highp float; out vec4 O; uniform sampler2D T; uniform vec2 R; uniform float Rad, Vig;
vec3 g(vec2 p){ return texture(T,p/R).rgb; }
float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
void main(){
  vec2 p=gl_FragCoord.xy; vec3 best=vec3(0); float W=0.; int N=8; vec3 sum=vec3(0);
  for(int s=0;s<N;s++){ float a=float(s)/float(N)*6.2832; vec3 m=vec3(0),v=vec3(0); float w=0.; for(int i=0;i<4;i++) for(int j=-1;j<=1;j++){ float r=(float(i)+.4)/3.4*Rad,b=a+float(j)*.26; vec3 c=g(p+vec2(cos(b),sin(b))*r); float k=1.-float(i)*.14; m+=c*k; v+=c*c*k; w+=k; } m/=w; v=abs(v/w-m*m); float q=1./(1e-5+pow(v.r+v.g+v.b,1.6)*900.+.0002); sum+=m*q; W+=q; }
  vec3 c=mix(sum/W,g(p),.22); vec2 u=p/R-.5; c*=1.-Vig*dot(u,u)*1.3; float cv=(h(floor(p))-.5)*.018+(sin(p.x*2.1)*sin(p.y*2.1))*.006; c+=cv; O=vec4(c,1.); }
