# The Karkadann's flesh: a one-horned rhinoceros, carved as one solid. World units are Agora's own.
from sculpt import *
from kit import smooth,n_,Noise
nz0=Noise(31);nz1=Noise(32)
G0=-.69
JN=dict(root=(-.24,.06,-.42),spine_01=(-.24,-.0,-.46),spine_02=(-.23,.06,.13),neck_01=(-.23,.12,.55),neck_02=(-.205,.12,.76),head=(-.150,.09,.92),
 hind_leg_L_01=(-.045,-.12,-.60),hind_leg_L_02=(-.005,-.40,-.545),hind_leg_L_03=(-.005,-.585,-.635),hind_leg_R_01=(-.435,-.12,-.44),hind_leg_R_02=(-.475,-.40,-.345),hind_leg_R_03=(-.48,-.585,-.42),
 front_leg_L_01=(-.02,-.12,.40),front_leg_L_02=(.025,-.40,.43),front_leg_L_03=(.035,-.585,.40),front_leg_R_01=(-.435,-.12,.50),front_leg_R_02=(-.475,-.385,.665),front_leg_R_03=(-.48,-.575,.70),
 tail_01=(-.225,.13,-.93),tail_02=(-.20,-.09,-1.055),tail_03=(-.10,-.27,-1.12))
YAW,PITCH=.33,{1:.20,2:.34,3:.40}
HS=.355
def frame_(star):
    p=PITCH[star];f=np.array([np.sin(YAW)*np.cos(p),-np.sin(p),np.cos(YAW)*np.cos(p)]);x=n_(np.cross([0,1.,0],f));y=np.cross(f,x);return np.array([-.135,.10+.02*(star==1),.925]),np.array([x,y,f])       # rows: left, up, forward
def fold(d,s,m,dep,w):s=s/w;return d+m*dep*(np.exp(-s*s)-.55*np.exp(-((s-2.2)/1.3)**2)-.35*np.exp(-((s+2.4)/1.5)**2))
def headsdf(q,ragged):
    s=q[...,0];x=np.abs(q[...,0:1]);q=np.concatenate([x,q[...,1:]],-1);X,Y,Z=q[...,0],q[...,1],q[...,2]
    d=ell(q,(0,.20,-.12),(.60,.55,.62));d=join(d,ell(q,(0,-.25,.12),(.60,.60,.68)),.25);d=join(d,cap(q,(0,.17,.35),(0,.02,1.20),.47,.37),.22)
    d=join(d,cap(q,(0,-.42,.15),(0,-.46,1.20),.40,.22),.18);d=join(d,ell(q,(0,-.10,1.36),(.42,.36,.38)),.16)
    d=join(d,ell(q,(0,-.27,1.56),(.31,.19,.23)),.12);d=join(d,ell(q,(0,-.36,1.72),(.13,.12,.12)),.10)                  # upper lip and its grasping point
    d=join(d,ell(q,(0,-.52,1.40),(.25,.12,.22)),.08)                                                                      # lower lip
    d=join(d,ell(q,(0,.30,1.20),(.31,.24,.36)),.14);d=join(d,ell(q,(0,.60,.10),(.36,.17,.34)),.15)                          # horn seat, crown
    d=join(d,ell(q,(.46,-.08,.42),(.19,.17,.44)),.12)                                                                     # cheekbone
    d=join(d,path(q,[(.30,.50,.16),(.46,.46,.36),(.50,.36,.60),(.42,.20,.80)],[.07,.115,.105,.05]),.10)                    # brow
    d=join(d,ell(q,(.33,-.08,1.50),(.15,.19,.20)),.09)                                                                    # nostril wing
    d=cut(d,ell(q,(.52,.21,.60),(.17,.115,.16)),.07);e=np.array((.455,.205,.60),f4);d=join(d,ell(q,e,(.128,.108,.140)),.02);r=np.sqrt((q[...,0]-e[0])**2*.3+((q[...,1]-e[1])*1.25)**2+(q[...,2]-e[2])**2)
    d=cut(d,ell(q,(.595,.200,.60),(.095,.027,.088)),.010)                                                             # the slit the eye looks out of
    d=d+.013*np.sin(r*62)*smooth(r,.13,.18)*smooth(.42-r,0,.2)*smooth(X,.2,.4)                                              # rings of loose skin round the eye
    d=cut(d,path(q,[(.36,-.13,1.68),(.40,-.02,1.62),(.36,.06,1.50)],[.055,.075,.045]),.05)                                 # nostrils
    d=cut(d,path(q,[(0,-.42,1.84),(.20,-.43,1.64),(.33,-.40,1.36),(.44,-.36,1.02),(.50,-.40,.88)],[.018,.026,.026,.022,.010]),.045)       # mouth
    w=.05*nz0(np.stack([X,Y,Z],-1),2.2,2)
    for a,k,dp in ((1.00,.35,.022),(.90,.45,.018),(1.30,-.6,.018)):d=fold(d,Z-a+k*(Y-.1)+w,smooth(X,.12,.30)*smooth(Y,-.42,-.20)*smooth(.42-Y,0,.2),dp,.028)
    for a in (-.62,-.76,-.90):d=fold(d,Y-a-.25*(Z-.3)+w,smooth(Z,-.35,-.1)*smooth(1.2-Z,0,.3),.030,.035)                   # under the jaw
    for a in (.12,-.06,-.26):d=fold(d,Z-a+.45*Y+w*1.4,smooth(X,.25,.5)*smooth(.42-Y,0,.2),.026,.036)                      # the jowl
    # ears: open trumpets on stalks
    u=n_(np.array([.42,1.,-.12]));c0=np.array([.36,.56,-.20]);k=q-c0.astype(f4);a=k@u.astype(f4);fw=n_(np.array([.55,-.10,.85]));fw=n_(fw-u*(fw@u));sd=np.cross(u,fw);b=k@fw.astype(f4);c=k@sd.astype(f4);t=np.clip(a/.66,0,1);R=np.interp(t,[0,.15,.45,.75,1.],[.10,.105,.185,.165,.02]).astype(f4);ear=(np.hypot(b*1.1,c)-R)*.8;ear=np.maximum(ear,a-.66);hol=np.hypot((b-.085)*1.0,c)-(R-.030);ear=cut(ear,np.maximum(hol*.8,.10-a),.02)
    if ragged:
        for A,C,rr in ((.50,.15,.075),(.36,-.19,.05),(.62,-.05,.06)):ear=cut(ear,np.where(s*C>-9,np.hypot(a-A,c-C*np.sign(s+1e-6))-rr,9.)*.8,.012)
    return join(d,ear,.05)
EYE=(.455,.205,.60)
def bodysdf(star):
    Hc,R=frame_(star);J={k:np.array(v) for k,v in JN.items()};R4=R.astype(f4);N0=np.array([-.23,.13,.56]);N1=Hc+R.T@np.array([0,-.05,-.1])*HS;na=n_(N1-N0);rag=star==1
    def sdf(p):
        x,y,z=p[...,0],p[...,1],p[...,2]
        d=ell(p,(-.24,-.03,-.12),(.385,.375,.66));d=join(d,ell(p,(-.24,.08,-.58),(.345,.355,.40)),.14);d=join(d,ell(p,(-.235,.17,.34),(.33,.375,.42)),.16);d=join(d,ell(p,(-.23,-.08,.52),(.29,.33,.32)),.12)
        d=join(d,cap(p,(-.24,.36,-.45),(-.235,.44,.30),.055,.075),.16)                                                   # the ridge of the back
        d=join(d,cap(p,N0,N1,.305,.215),.10);d=join(d,ell(p,(-.18,-.17,.78),(.12,.20,.24)),.10)                            # neck, dewlap
        w=.035*nz0(p,3.1,2);tn=(p-N0.astype(f4))@na.astype(f4);up=p[...,1]
        for a,dp in ((-.02,.030),(.085,.034),(.175,.030),(.255,.022)):d=fold(d,tn-a+w+.10*(y-.1),smooth(.40-y,0,.12)*smooth(tn,-.12,-.02)*np.clip(1-smooth(np.abs(x+.2),.40,.5),0,1),dp,.017)
        d=fold(d,z-.10+.35*(y+.05)+w,smooth(.33-y,0,.15)*smooth(y,-.36,-.2),.030,.020);d=fold(d,z+.23-.42*(y+.05)+w,smooth(.20-y,0,.2)*smooth(y,-.38,-.25),.032,.020);d=fold(d,z+.60+.30*(y-.1)+w,smooth(.35-y,0,.15)*smooth(y,-.12,.0)*.8,.020,.018)
        d=fold(d,y-.05+.25*(z+.6)+w,smooth(-z,.62,.76)*.6,.016,.022);d=fold(d,y+.26-.2*z+w,smooth(z,-.22,-.10)*smooth(.12-z,0,.1)*.7,.018,.02)
        side=smooth(np.abs(x+.24),.2,.33)*smooth(.25-y,0,.2)*smooth(y,-.3,-.1)*smooth(z,-.26,-.12)*smooth(.08-z,0,.1);d=d-.007*np.sin((z+.3*y)*78)*side            # ribs
        for s,(a,b,c,ft) in enumerate((('hind_leg_L_01','hind_leg_L_02','hind_leg_L_03',.055),('hind_leg_R_01','hind_leg_R_02','hind_leg_R_03',.055),('front_leg_L_01','front_leg_L_02','front_leg_L_03',.05),('front_leg_R_01','front_leg_R_02','front_leg_R_03',.05))):
            A,B,C=J[a],J[b],J[c];o=np.array([.045 if A[0]>-.24 else -.045,0,0]);hind=s<2;T=np.array([C[0],G0+.055,C[2]+ft])
            if hind:l=join(ell(p,A+o*1.15+[0,.02,.04],(.180,.31,.245)),path(p,[A+o*.5,B+[0,.02,.03],C+[0,.03,0]],[.18,.128,.098]),.07);l=join(l,ell(p,B+[0,.02,-.045],(.085,.12,.085)),.05)
            else:l=join(ell(p,A+o*1.35+[0,.07,.02],(.150,.30,.200)),path(p,[A+o*.5,B+[0,.02,0],C+[0,.03,0]],[.165,.122,.102]),.07);l=join(l,ell(p,B+[0,.01,.05],(.085,.085,.07)),.05)
            l=join(l,ell(p,T+[0,.012,-.02],(.120,.085,.135)),.05)
            for dx,dz,r in ((-.072,.055,.050),(0,.085,.060),(.072,.055,.050)):l=join(l,ell(p,T+[dx,-.004,dz],(r,.062,.056)),.018)
            w=.018*nz0(p,7)
            for yy,dp in ((-.29,.010),(-.345,.011),(-.44,.010),(-.485,.009),(-.53,.008),(-.575,.007)):l=fold(l,y-yy+w+.25*(z-B[2])*(yy>-.4),smooth(-y,.2,.28),dp,.011)
            l=np.maximum(l,G0+.004-y);d=join(d,l,.032)
        d=d-.007*nz1(p,6,2)
        h=headsdf(((p-Hc.astype(f4))@R4.T)/HS,rag)*HS
        return join(d,h,.055)
    return sdf,Hc,R,N0,N1,na
if __name__=='__main__':
    import bpy,sys,time;t=time.time();st=int(sys.argv[1]);S,Hc,R,N0,N1,na=bodysdf(st);v,f=mesh(S,(-.80,-.70,-1.10),(.36,.75,1.60),.0125,60000);print(len(v),len(f),time.time()-t)
    v2,f2=mesh(S,(-.60,-.45,.70),(.45,.50,1.58),.0065,60000);print(len(v2),time.time()-t)
    def clay(v,f,name,cam,sc):
        bpy.ops.wm.read_factory_settings(use_empty=True);m=bpy.data.meshes.new('h');m.from_pydata([(a,-c,b) for a,b,c in v],[],f.tolist());o=bpy.data.objects.new('h',m);s=bpy.context.scene;s.collection.objects.link(o)
        for p in m.polygons:p.use_smooth=True
        ma=bpy.data.materials.new('m');ma.use_nodes=True;ma.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.4,.36,.32,1);ma.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.55;m.materials.append(ma)
        import mathutils as mu
        c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=sc;co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co
        for e,(d,en) in enumerate((((-1,-1,1.6),3.2),((1.5,-.3,.6),1.2),((0,1.5,.8),1.5))):l=bpy.data.lights.new('l%d'%e,'SUN');l.energy=en;l.angle=.2;lo=bpy.data.objects.new('l%d'%e,l);s.collection.objects.link(lo);lo.rotation_euler=mu.Vector(d).to_track_quat('Z','Y').to_euler()
        s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.use_denoising=False;s.world=bpy.data.worlds.new('w');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.3,.33,.38,1);s.render.resolution_x=s.render.resolution_y=700;s.view_settings.view_transform='Standard'
        ims=[]
        for i,(az,el,cx,cy,cz) in enumerate(cam):
            a,e=np.radians(az),np.radians(el);dr=mu.Vector((np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)));t_=mu.Vector((cx,-cz,cy));co.location=t_+dr*6;co.rotation_euler=dr.to_track_quat('Z','Y').to_euler();s.render.filepath=f'/tmp/{name}{i}.png';bpy.ops.render.render(write_still=True);ims.append(s.render.filepath)
        return ims
    I=clay(v,f,'ka',((-78,8,-.24,.05,.2),(28,10,-.2,.05,.2)),2.75)+clay(v2,f2,'kb',((-60,6,-.05,.02,1.1),(20,14,-.05,.02,1.1)),1.05)
    from PIL import Image
    o=Image.new('RGB',(1400,1400));[o.paste(Image.open(q),(700*(i%2),700*(i//2))) for i,q in enumerate(I)];o.save('/tmp/o.jpg',quality=90);print(time.time()-t)
