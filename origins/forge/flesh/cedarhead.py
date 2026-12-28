# Humbaba's head from his cards: coiled cheeks and brows, broad nose, heavy jaw. Local units: half a head is 1.
from sculpt import *
def head(gape):
    B=curve([(.06,.17,1.04),(.20,.25,1.09),(.42,.32,1.01),(.66,.36,.80),(.87,.50,.60),(.88,.70,.52),(.75,.74,.55),(.70,.64,.58)],26);Br=np.interp(np.linspace(0,1,26),[0,.25,.6,1],[.085,.135,.105,.03]);B2=B*[1,1,1]+np.array([0,.17,-.09])*np.linspace(1,.3,26)[:,None];B2=B2[:17];B2r=np.interp(np.linspace(0,1,17),[0,.4,1],[.05,.095,.045])
    N1=curve([(.0,.24,.98),(.0,.08,1.10),(.0,-.04,1.16)],5)
    lipU=curve([(0,-.27-.0*gape,1.09),(.16,-.275,1.05),(.30,-.33-.03*gape,.93),(.36,-.42-.08*gape,.80)],7);lipL=curve([(0,-.37-.30*gape,1.10),(.17,-.36-.29*gape,1.06),(.31,-.38-.18*gape,.92),(.36,-.42-.08*gape,.80)],7)
    def sdf(p):
        x=np.abs(p[...,0:1]);q=np.concatenate([x,p[...,1:]],-1)
        d=ell(q,(0,.30,.05),(.86,.72,.80));d=join(d,ell(q,(0,-.28,.10),(.88,.60,.72)),.25)
        c=ell(q,(.62,-.10,.52),(.50,.50,.44));h,m=coil(q,(.62,-.10,.52),(.52,.02,.85),.52,.135,-1,.6);c=c-(h-.55)*m*.062;d=join(d,c,.05)
        h,m=coil(q,(.29,.60,.72),(.26,.46,.85),.34,.105,1,2.4);d=join(d,ell(q,(.29,.60,.56),(.36,.32,.28)),.07);d=d-(h-.5)*m*.055
        d=join(d,ell(q,(0,-.70-.20*gape,.60),(.51,.36+.02*gape,.47)),.16)                                    # chin
        d=join(d,ell(q,(0,-.12,.80),(.38,.36,.30)),.12)                                          # muzzle
        d=join(d,path(q,N1,[.085,.12,.14,.170,.185]),.07);d=join(d,ell(q,(.150,-.045,1.05),(.140,.118,.14)),.045)     # nose
        d=cut(d,ell(q,(.080,-.115,1.18),(.052,.045,.085)),.03);d=cut(d,cap(q,(.24,.0,1.09),(.31,-.12,1.0),.012,.016),.03)
        d=cut(d,ell(q,(.285,.125,1.02),(.165,.085,.20)),.05);d=join(d,ell(q,(.290,.125,.810),(.165,.115,.135)),.02)               # eye hollow, lids
        d=cut(d,ell(q,(.290,.120,.955),(.125,.036,.075)),.012)
        d=join(d,path(q,B2,B2r),.03);d=join(d,path(q,B,Br),.022);d=join(d,path(q,[(0,.20,1.06),(0,.36,1.00),(0,.55,.93)],[.06,.075,.03]),.05);d=cut(d,path(q,[(.19,-.02,1.02),(.33,-.10,.98),(.44,-.34,.90),(.42,-.52,.84)],[.014,.022,.022,.010]),.05)
        d=join(d,path(q,lipU,np.linspace(.058,.034,7)),.09);d=join(d,path(q,lipL,np.linspace(.085,.04,7)),.12)
        d=cut(d,ell(q,(0,-.325-.165*gape,1.0),(.335,.022+.185*gape,.46)),.035)
        d=cut(d,path(q,[(0,-.60-.33*gape,1.12),(.20,-.58-.31*gape,1.06),(.38,-.56-.2*gape,.92)],[.02,.02,.01]),.06);return d
    return sdf
if __name__=='__main__':
    import bpy,sys,time;t=time.time();s=head(float(sys.argv[1]));v,f=mesh(s,(-1.2,-1.35,-.85),(1.2,1.15,1.4),.0135,30000);print(len(v),len(f),time.time()-t)
    bpy.ops.wm.read_factory_settings(use_empty=True);m=bpy.data.meshes.new('h');m.from_pydata([(x,-z,y) for x,y,z in v],[],f.tolist());o=bpy.data.objects.new('h',m);bpy.context.scene.collection.objects.link(o)
    for p in m.polygons:p.use_smooth=True
    bpy.ops.wm.save_as_mainfile(filepath='/tmp/h.blend')
