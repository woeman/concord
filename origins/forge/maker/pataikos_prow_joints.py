# The warship's bows under him: what moves of it. Two sweeps a side, a mast, and a sail hung in three breadths
DK=DECK[1];MAST=np.array([0,DK,-.50]);YARD=3.10;SAILW=1.02;SB=1.66
P.add('ship','root',[0,.30,-.10])
for S_,m in (('R',-1),('L',1)):
    for k,z in ((1,.12),(2,-.42)):P.add(f'oar_{S_}_{k}','ship',[m*.94,.74,z])
P.add('mast','ship',MAST)
def sail(u,v):      # the cloth: u across -1 to 1, v from the yard down 0 to 1. The wind is behind it
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float));w=SAILW*(1-.16*v**1.5);return np.stack([u*w,YARD-.07-(YARD-.07-SB)*v*(1-.05*(1-u*u)*v)-.02*np.cos(u*np.pi*2)*v,MAST[2]+.07+.30*np.sin(np.pi*np.clip(v*.86+.06,0,1))*(1-.55*u*u)-.02*v],-1)
SU=(-.72,0,.72)
for c,u in enumerate(SU):
    for r_,v in enumerate((.0,.36,.70)):P.add(f'sail_{c}_{r_}','mast' if r_==0 else f'sail_{c}_{r_-1}',sail(u,v))
