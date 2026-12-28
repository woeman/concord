# Adds up what run.sh wrote to trial-out/.
import glob,json,re,collections,sys
D=collections.defaultdict(lambda:collections.Counter());P=collections.defaultdict(list);bm=collections.defaultdict(dict);lit=collections.defaultdict(collections.Counter)
for f in glob.glob('trial-out/*.txt'):
    t=open(f).read()
    if '{' not in t or 'wins ' not in t: continue
    l,m,s=re.search(r'/(\w+)-m(\d)-s(\d+)',f).groups();j=json.loads(t.splitlines()[0])
    for k,v in j.items():
        if isinstance(v,(int,float)):D[l][k]+=v
    a=bm[l].setdefault(m,[0,0]);a[0]+=j['wins'];a[1]+=j['games'];P[l].append(float(re.search(r'place ([\d.]+)',t)[1]));lit[l].update(j['lit'])
for l in ('old','four','six','open4','open3'):
    d=D[l];g=d['games'] or 1;print(l,g,'win%.1f'%(100*d['wins']/g),'place%.2f'%(sum(P[l])/max(1,len(P[l]))),'3star/game%.3f'%(d['three']/g),'2star%.2f'%(d['two']/g),'origins lit%.2f'%(d['origins']/g),'2nd step+%.2f'%(d['four']/g),'3rd+%.2f'%(d['six']/g),{m:round(100*a/b) for m,(a,b) in sorted(bm[l].items())},{k:round(v/g,2) for k,v in lit[l].items()})
