// Where the sun stands over the yard and how its air looks. The keys are explained in docs/YEW-SHORT.md.
export const LAND = {
  // Low in the west, so it rakes along the glazed wall and throws the towers' shadows across the yard.
  sun: [-.86, .40, .50], weather: [.44, 1.2, .8, .6], sheen: .35, calm: .75,
  finish: { haze: [.0012, 14, .7], glow: .30, shafts: .16, contrast: 1.13, colour: 1.0, dark: [.94, .97, 1.08], light: [1.05, 1.0, .91], exposure: 1.15 },
  // Close to, the road is slab by slab, and the yard is trodden clay with straw in it, cracked where it dried.
  close: `
    void closeUp(vec2 p,float far,inout vec3 colour,inout vec2 slope,inout float wet,float rise_){
      float on=smoothstep(150.,40.,far), n1=cloud_(p*1.7), n2=cloud_(p*8.+7.), n3=cloud_(p*35.+3.); if(on<.01) return;
      float road=smoothstep(8.6,8.4,abs(p.x)); vec2 slab=vec2(1.32,1.02), q=vec2(p.x,p.y+step(.5,fract(floor(p.x/slab.x)*.5))*.5), id=floor(q/slab), f=(fract(q/slab)-.5)*slab; float v=hash_(id+3.);
      vec2 e=slab*.5-abs(f)+.03*(n2-.5); float m=min(e.x,e.y), jo=smoothstep(.035,.008,m), rim=smoothstep(.12,.04,m)*(1.-jo), sand=smoothstep(.44,.64,cloud_(p*.2+9.)*.55+n1*.30+n2*.15);
      vec3 s=colour*(.74+.46*v)*(.84+.32*n2)*(1.-.62*jo)*(1.+.22*rim); s=mix(s,vec3(.40,.29,.175)*(.8+.4*n3),sand*.40);
      // dried clay: plates with dark edges, and chopped straw
      vec2 g=p/.62+(vec2(n1,cloud_(p*1.7+40.))-.5)*1.1, c=floor(g), who=c; float a=9., b=9.; for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++){ vec2 k=c+vec2(i,j); float l=length(k+.5+(vec2(hash_(k+3.),hash_(k+71.))-.5)*.8-g); if(l<a){ b=a; a=l; who=k; } else if(l<b) b=l; }
      float dry=smoothstep(.46,.62,cloud_(p*.11+50.)), crack=smoothstep(.09,.02,b-a)*dry; vec3 y=colour*(.88+.24*n2)*(.93+.14*n3)*mix(1.,.90+.20*hash_(who+9.),dry)*(1.-.42*crack);
      vec2 h=vec2(p.x*.8+p.y*.6,p.y*.8-p.x*.6)*vec2(5.,26.); h.x+=hash_(vec2(floor(h.y),2.))*9.; vec2 u=abs(fract(h)-.5); float straw_=step(.86,hash_(floor(h)+5.))*step(u.x,.36)*smoothstep(.34,.16,u.y)*smoothstep(.40,.62,n1); y=mix(y,vec3(.50,.375,.165)*(.7+.5*n3),straw_*.45);
      colour=mix(colour,mix(y,s,road),on); wet=max(wet,road*(1.-sand)*.55*(1.-jo)*on);
      slope+=on*mix((vec2(n3,cloud_(p*35.+50.))-.5)*.26+(vec2(n2,cloud_(p*8.+50.))-.5)*.30,(vec2(v,hash_(id+8.))-.5)*.10+vec2(e.x<e.y?-sign(f.x):0.,e.x<e.y?0.:-sign(f.y))*rim*-.6+(vec2(n3,cloud_(p*35.+50.))-.5)*.30,road);
    }`,
};
