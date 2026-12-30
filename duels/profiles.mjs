// Ground motion is presentation only. Units keep native logical positions and attack schedules.
export const groundProfiles={
 damrat:{air:false,omega:2.7,minRadius:.80,radiusScale:.56,speed:3.65,arc:.54,faceRate:10,bob:.008,near:2.10,socketGround:true},
 tyredog:{air:false,omega:1.9,minRadius:.90,radiusScale:.59,speed:4.10,arc:.72,faceRate:9,bob:.012,near:2.35,socketGround:true},
 timnasnake:{air:false,omega:1.35,minRadius:1.05,radiusScale:.60,speed:2.65,arc:.43,faceRate:7,bob:0,near:2.65,socketGround:true,contactSpacing:.53}
};
export function groundProfileFor(f){
 const p=groundProfiles[f.cid]; if(!p||f.air)return null;
 const star=f.unit?.star||f.star||1;
 if(f.cid==='timnasnake'&&star>=3)return null; // stationary smelter form remains native
 if(f.cid==='damrat'&&star>=3)return {...p,omega:1.0,speed:1.8,arc:.23,bob:0};
 return p;
}
export function profileFor(f){
 if(f.cid==='peri')return {air:true,omega:1.1,minRadius:.78,radiusScale:.56,speed:5.6,faceRate:8};
 if(f.cid==='mushussu')return {air:false,omega:.78,minRadius:.82,radiusScale:.58,speed:4.0,faceRate:8};
 return groundProfileFor(f);
}
