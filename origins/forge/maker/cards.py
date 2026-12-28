# Stand-in cards, icon and cut-out from portrait.py's pictures (q1..3.png, ps.png in the work folder), until the paintings arrive.
from PIL import Image,ImageFilter
import numpy as np,sys
import os
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../art/')
def ground(w,h,a,b,seed=1):
    y,x=np.mgrid[0:h,0:w];d=np.hypot((x/w-.5)*1.1,(y/h-.38));t=np.clip(d/.75,0,1)[...,None];r=np.random.default_rng(seed);n=np.asarray(Image.fromarray((r.random((9,9))*255).astype('u1')).resize((w,h),3))/255.-.5
    return Image.fromarray(np.clip(np.array(a)*(1-t)+np.array(b)*t+n[...,None]*14,0,255).astype('u1'))
C={1:((112,104,94),(30,29,31)),2:((124,92,66),(30,24,26)),3:((92,112,146),(20,24,38))}
for i in (1,2,3):
    m=Image.open(f'q{i}.png');bb=m.getbbox();print(i,bb);cx=500;top=max(0,bb[1]-30);s=min(820,1000);c=m.crop((cx-s//2,top,cx+s//2,top+s)).resize((512,512),1);g=ground(512,512,*C[i]);g.paste(c,(0,0),c);g.save(O+f'watcher-{i}.jpg',quality=88)
m=Image.open('ps.png').crop((180,60,660,540)).resize((256,256),1);g=ground(256,256,(96,130,180),(16,20,36));g.paste(m,(0,0),m);g.save(O+'watcher-spell.webp',quality=86)
m=Image.open('q3.png');m=m.crop(m.getbbox());m.thumbnail((640,900));m.save(O+'watcher.webp',quality=84)
