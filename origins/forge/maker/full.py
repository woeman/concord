# python full.py script prefix id Name : the finished build of all three stars, their movements, packed and copied to where the game reads them
import sys,subprocess as sp,os,shutil,time
M=os.path.dirname(os.path.abspath(__file__))+'/';n,pre,i,name=sys.argv[1:5];only=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [1,2,3];E=dict(os.environ,PYTHONWARNINGS='ignore');E.pop('QUICK',None);t=time.time()
def go(cmds):
    p=[sp.Popen(['bash','-c',c],env=E) for c in cmds];return [q.wait() for q in p]
print(go([f'python3 {M}{n}.py {s} > b{s}.log 2>&1 && python3 {M}{n}_moves.py {s} > m{s}.log 2>&1 && node {M}build.mjs {pre}{s} {pre}{s}.glb "{name}" {[70000,85000,100000][s-1]} > g{s}.log 2>&1' for s in only]),round(time.time()-t))
for s in only:
    print(open(f'b{s}.log').read()[-300:],open(f'm{s}.log').read()[-500:],open(f'g{s}.log').read()[-500:])
    shutil.copy(f'{pre}{s}.glb',M+'../../'+(f'models/{i}.glb' if s==1 else f'ranks/{i}-{s}.glb'))
