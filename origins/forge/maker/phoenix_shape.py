# The measures of the phoenix, shared by its maker and its movements.
import copy,numpy as np,bird as bd
def spec(STAR):
    S=copy.deepcopy(bd.EAGLE);S['wing']['scale']={1:1.0,2:1.16,3:1.46}[STAR]
    if STAR==1:S['wing'].update(at=(.180,1.085,.015),scale=1.10)
    if STAR==1:S['tail'].update(L=.62,fan=13,w=.13,dir=(0,-.55,-.83))
    if STAR==2:S['tail'].update(L=.70,fan=20,dir=(0,-.42,-.90))
    if STAR==3:S['tail'].update(L=.62,fan=40);S['wing'].update(w=.130,root=1.05,arm=.60)
    return S
# at three stars: where each stream of the tail goes (degrees out to the side), how long, how thick
STREAMS=((0,1.35,.070,0),(24,1.30,.062,1),(-24,1.30,.062,2),(50,1.12,.054,3),(-50,1.12,.054,4),(12,1.05,.050,5),(-14,1.0,.050,6))
def stream(i,n):
    a,L,w,k=STREAMS[i];a=np.radians(a);t=np.linspace(0,1,n);at=np.array([.05*np.sin(a),.715,-.495-.02*(i>4)]);d=np.array([np.sin(a)*.62,-.66,-.62*np.cos(a)-.15]);d/=np.linalg.norm(d);out=np.array([np.sin(a),.30,-np.cos(a)*.75]);sd=np.array([np.cos(a),0,np.sin(a)])
    return at+d*(L*t)[:,None]+out*(L*.34*t**2.2)[:,None]+sd*(.055*np.sin(t*6.3+i*1.7)*t)[:,None]
