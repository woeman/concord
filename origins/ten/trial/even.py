# Evens the champions out: measures all 64 (trial/even.mjs), nudges numbers.js, and again. python3 trial/even.py [rounds]
import subprocess,os,re,json,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
def measure():
    ps=[subprocess.Popen(['node','--import','./trial/hook.mjs','trial/even.mjs'],env={**os.environ,'PART':str(i)},stdout=subprocess.PIPE,text=True) for i in range(4)]
    return {a:float(b) for p in ps for a,b in (l.split() for l in p.communicate()[0].splitlines())}
def write(n):
    open('numbers.js','w').write("// Written by trial/even.py: how much stronger or weaker each champion is made, so that none of its cost stands far above the rest.\nexport const NUMBERS = "+json.dumps({k:round(v,2) for k,v in n.items() if round(v,2)!=1},indent=1).replace('"','')+";\n")
t=open('numbers.js').read();n={a:float(b) for a,b in re.findall(r'^ (\w+): ([\d.]+)',t,re.M)}
for r in range(int(sys.argv[1]) if len(sys.argv)>1 else 4):
    m=measure();v=list(m.values());print('round',r,'lowest',min(v),'highest',max(v),'outside 42-58:',sorted((x,k) for k,x in m.items() if abs(x-50)>8),flush=True)
    for k,x in m.items(): n[k]=min(2.2,max(.4,n.get(k,1)*(1-(x-50)*.009)))
    write(n)
m=measure();print('end',min(m.values()),max(m.values()),sorted((x,k) for k,x in m.items() if abs(x-50)>7))
