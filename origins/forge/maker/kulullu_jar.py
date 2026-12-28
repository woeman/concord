# The jar he pours from. Run by kulullu.py. Its own up is +y; kulullu_moves.py tips it.
s_={1:1.,2:1.18}[STAR];PR=np.array([(-.150,.0),(-.150,.050),(-.142,.066),(-.120,.092),(-.075,.126),(-.020,.146),(.030,.142),(.072,.118),(.100,.086),(.118,.066),(.140,.060),(.156,.066),(.166,.082),(.172,.086),(.178,.080),(.174,.066),(.150,.050),(.110,.050),(.080,.040),(.076,.0)])*s_
fine=curve(np.c_[PR,0*PR[:,0]],64)[:,:2];fine[:,1]=np.maximum(fine[:,1],0);n=33;a=np.linspace(0,TAU,n);nz=Noise(9);X=np.array([[np.sin(b)*r_,y,np.cos(b)*r_] for y,r_ in fine for b in a]);o=n_(X*[1,0,1]);inside=np.repeat(np.arange(64)>50,n);X=X+o*(.0035*nz(X,9.,2)+.0012*np.sin(X[:,1]*300+2*nz(X,5)))[:,None]*(~inside)[:,None]
F=np.array([z for i in range(63) for j in range(n-1) for q in [i*n+j] for z in ((q,q+n,q+1),(q+1,q+n,q+n+1))]);N=normals(X,F);m=np.repeat(np.arange(64)<35,n)
if (N[m]*(X[m]*[1,.2,1])).sum()<0:F=F[:,::-1];N=-N
for i in range(64):N[i*n]=N[i*n+n-1]=n_(N[i*n]+N[i*n+n-1])
y=X[:,1]/s_;g=smooth(nz(X,5.,3),-.6,1.2);c=CLAY*(.72+.42*g)[:,None]*(1-.30*smooth(nz(X+3,8.,2),.5,1.5))[:,None]
for q in (.052,.060,-.030):c=c*(1-.45*np.exp(-((y-q)/.0032)**2))[:,None]      # lines cut round it while it turned on the wheel
if STAR==2:w_=np.exp(-((y-.012-.014*np.sin(np.arctan2(X[:,0],X[:,2])*9))/.0045)**2);c=c*(1-.6*w_[:,None])+G_(54,84,88)*.6*w_[:,None]      # a painted wave
low=smooth(-y,.05,.15);c=c*(1-.30*low[:,None]);c=c*np.where(inside,.30,1.)[:,None];FG.put('silk|grain',X+JAR,F,np.c_[np.tile(a/TAU*3,64),X[:,1]*4],'jar',np.clip(c,0,1),N);now('jar')
