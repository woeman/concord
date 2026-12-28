# Three stars: three more of him, turned to the sides and the back, sharing the first one's hips and chest (run by gallu.py)
WHO=[(62,(.33,.0,-.13)),(-62,(-.33,.0,-.13)),(180,(.0,.035,-.36))]      # which way each looks, and where from the first he stands
def moved(k,p):
    a,o=WHO[k];a=np.radians(a);c,s=np.cos(a),np.sin(a);p=np.asarray(p,float);return np.stack([p[...,0]*c+p[...,2]*s,p[...,1],-p[...,0]*s+p[...,2]*c],-1)+np.array(o)*[1,0,1]
def upper(k,p):a,o=WHO[k];return moved(k,p)*1.+np.array([-np.sign(o[0])*.055,o[1],.03 if k<2 else .05])      # heads sit closer than feet
for k in range(3):
    P.add(f'neck_{k+2}','spine_03',upper(k,J['neck_01']));P.add(f'head_{k+2}',f'neck_{k+2}',upper(k,J['head']))
    for S in 'LR':
        for i in (1,2,3):P.add(f'leg{k+2}_{S}_{i}','hips' if i==1 else f'leg{k+2}_{S}_{i-1}',moved(k,J[f'leg_{S}_0{i}']))
NC=12;CZ=-.14
def cloak(a,t):      # the feather cloak as a surface: a round him (0 in front), t from collar to hem
    a,t=np.broadcast_arrays(np.asarray(a,float),np.asarray(t,float));y=np.interp(t,[0,.10,.22,.6,1],[1.475,1.435,1.33,.93,.38]);rx=np.interp(t,[0,.10,.22,.6,1],[.23,.40,.545,.76,1.02]);rz=np.interp(t,[0,.10,.22,.6,1],[.20,.33,.42,.54,.70]);s,c=np.sin(a),np.cos(a);return np.stack([s*rx,y+.05*(np.abs(s)-.5)*smooth(t,.0,.2)*(1-t)-.03*np.cos(2*a)*t,CZ+.03+c*rz],-1)
for i in range(NC):
    a=i/NC*2*np.pi;P.add(f'cloak_{i}_1','spine_03',cloak(a,.17));P.add(f'cloak_{i}_2',f'cloak_{i}_1',cloak(a,.58))
