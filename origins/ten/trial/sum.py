import glob,json,re,sys,collections
out,ways=sys.argv[1],sys.argv[2:]
for w in ways:
    T=collections.Counter();by={};bad=0;D={k:collections.Counter() for k in('pairs','rank','seen','names','cls','clsAt')}
    for f in glob.glob(f'{out}/{w}-h*.txt'):
        t=open(f).read();h=int(re.search(r'-h(\d+)',f)[1])
        if not t.startswith('{'): bad+=1;print('FAILED',f,t[-200:][:150].replace(chr(10),' '));continue
        j=json.loads(t.splitlines()[0]);a=by.setdefault(h,[0,0]);a[0]+=j['wins'];a[1]+=j['games']
        for k,v in j.items():
            if isinstance(v,(int,float)):T[k]+=v
            elif k in D:D[k].update(v)
    g=T['games'] or 1
    print(f"{w} open: {g} matches, win {100*T['wins']/g:.0f}%, three-star {T['three']/g:.3f} a match, two-star {T['two']/g:.2f}, origins lit {T['origins']/g:.2f}, at 4+ {T['four']/g:.2f}, at 6 {T['six']/g:.2f}, rounds {T['rounds']/g:.1f}, gold {T['gold']/g:.1f}")
    print('  by match',{h:round(100*a/b) for h,(a,b) in sorted(by.items())})
    if D['seen']:print('  rivals with four or more: average place of 3',{k:f"{D['rank'][k]/n:.2f} ({n})" for k,n in D['seen'].most_common()});print('  pairs a match',{k:round(v/g,2) for k,v in D['pairs'].most_common()})
    if D['cls']:print('  classes a match',{k:round(v/g,2) for k,v in D['cls'].most_common()},'by step',{k:round(v/g,2) for k,v in sorted(D['clsAt'].items())})
