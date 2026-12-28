# How she stands: world turns for each bone, away from the pose she was modelled in (lying level, wings out, bones square to the world).
import numpy as np
from scipy.spatial.transform import Rotation as R
D=np.pi/180
def turn(x=0,y=0,z=0,order='xyz'):return R.from_euler(order,[x,y,z] if order=='xyz' else [dict(x=x,y=y,z=z)[k] for k in order],degrees=True)
def mirror(r):v=r.as_rotvec();return R.from_rotvec(v*[1,-1,-1])
def wing(o,parts,fan,lean):
  # parts: for each of the four wing bones (raise, back, pitch): pitch lays the feathers down, back swings the arm behind her, raise lifts it
  for i,(up,back,pitch) in enumerate(parts):
    r=R.from_euler('y',back,degrees=True)*R.from_euler('z',up,degrees=True)*R.from_euler('x',pitch,degrees=True);o[f'wing_L_{i+1}']=r;o[f'wing_R_{i+1}']=mirror(r)
  up,back,pitch=parts[3]
  for k in range(7):
    r=R.from_euler('y',back,degrees=True)*R.from_euler('z',up+fan*(3-k)/3+lean,degrees=True)*R.from_euler('x',pitch,degrees=True);o[f'primary_L_0{k+1}']=r;o[f'primary_R_0{k+1}']=mirror(r)
