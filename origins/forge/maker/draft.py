# python go.py script prefix res view1 view2 view3 : build the three stars side by side, draft shading, and one sheet of pictures
import sys,subprocess as sp,os
from PIL import Image as I
M=os.path.dirname(os.path.abspath(__file__))+'/';n,pre,res=sys.argv[1:4];V=sys.argv[4:7];E=dict(os.environ,QUICK=os.environ.get('Q','1'),PYTHONWARNINGS='ignore')
def one(s):return sp.Popen(['bash','-c',f'python3 {M}{n}.py {s} > b{s}.log 2>&1 && python3 {M}peek.py {pre}{s} p{s}.jpg "{V[s-1]}" {res} > k{s}.log 2>&1'],env=E)
for p in [one(s) for s in (1,2,3)]:p.wait()
for s in (1,2,3):print(''.join(open(f'b{s}.log').readlines()[-2:])[-600:])
m=[I.open(f'p{i}.jpg') for i in (1,2,3)];o=I.new('RGB',(max(x.width for x in m),sum(x.height for x in m)));y=0
for x in m:o.paste(x,(0,y));y+=x.height
o.save('p.jpg',quality=90)
