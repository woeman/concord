# The Lion's stand-in cards, icon and cut-out, from portrait.py's pictures (lc1..3.png, lps.png, lq3b.png in the work folder), until the paintings arrive.
from PIL import Image
import numpy as np,os
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../art/')
def ground(w,h,a,b,seed=1):
    y,x=np.mgrid[0:h,0:w];d=np.hypot((x/w-.5)*1.1,(y/h-.38));t=np.clip(d/.75,0,1)[...,None];n=np.asarray(Image.fromarray((np.random.default_rng(seed).random((9,9))*255).astype('u1')).resize((w,h),3))/255.-.5
    return Image.fromarray(np.clip(np.array(a)*(1-t)+np.array(b)*t+n[...,None]*14,0,255).astype('u1'))
C={1:((120,112,104),(32,30,32)),2:((96,116,128),(24,28,38)),3:((150,104,52),(34,20,22))}
def lay(g,m,x=0,y=0):g.paste(m,(x,y),m);return g
for i in (1,2,3):lay(ground(512,512,*C[i]),Image.open(f'lc{i}.png').resize((512,512),1)).save(O+f'tomblion-{i}.jpg',quality=88)
m=Image.open('lps.png');b=m.getbbox();s=b[2]-b[0];y=b[3]-s;lay(ground(256,256,(168,112,52),(34,18,20)),m.crop((b[0],y,b[2],b[3])).resize((256,256),1)).save(O+'tomblion-spell.webp',quality=86)
m=Image.open('lq3b.png');m=m.crop(m.getbbox());m.thumbnail((640,900));m.save(O+'tomblion.webp',quality=84)
