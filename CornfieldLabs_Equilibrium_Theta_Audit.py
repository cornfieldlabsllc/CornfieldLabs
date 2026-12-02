#!/usr/bin/env python3
"""Independent labeled-state threshold oracle and adversarial transition audit.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse,copy,itertools,json,random,time
from collections import deque
from pathlib import Path
from CornfieldLabs_Coloring_Equilibrium_Theta import solve
from CornfieldLabs_Hardy_Theta import verify,load,Quotient

def oracle(g):
    """No quotient, no minimax heap: full labeled-state threshold connectivity."""
    n=g['n'];edges=set(tuple(sorted(e)) for e in g['edges']);start=tuple(g['initial'])
    def E(s):return sum(s[u]==s[v] for u,v in edges)
    # First determine whether a zero-energy target exists, independently.
    if not any(E(s)==0 for s in itertools.product(range(3),repeat=n)):return None
    for h in range(E(start),len(edges)+1):
        seen={start};stack=deque([start])
        while stack:
            s=stack.popleft()
            if E(s)==0:return h
            for u in range(n):
                for c in range(3):
                    if c==s[u]:continue
                    y=s[:u]+(c,)+s[u+1:]
                    if y not in seen and E(y)<=h:seen.add(y);stack.append(y)
    raise AssertionError('configuration graph must be connected')

def fan(r):return {'n':r+2,'edges':[[0,1]]+[[j,i] for i in range(2,r+2) for j in (0,1)],'initial':[0,0]+[1+i%2 for i in range(r)],'boundary':[0,1]}

def write(p,g):p.write_text(json.dumps(g,separators=(',',':'))+'\n')

ARCHIVED = {'lambda_interval': {'n': 5, 'edges': [[0, 1], [0, 3], [1, 2], [1, 4], [2, 3]], 'initial': [1, 0, 1, 2, 0], 'boundary': [3]}, 'uphill': {'n': 12, 'edges': [[0, 2], [0, 4], [0, 8], [0, 9], [0, 10], [1, 5], [1, 7], [1, 8], [1, 9], [1, 11], [2, 5], [2, 6], [2, 7], [2, 9], [2, 10], [3, 6], [3, 9], [3, 10], [4, 5], [4, 7], [4, 8], [4, 9], [4, 11], [5, 8], [5, 10], [6, 7], [7, 8], [10, 11]], 'initial': [1, 2, 0, 0, 2, 1, 2, 1, 0, 1, 2, 1], 'boundary': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]}}
ARCHIVED['uphill_shared'] = {'n': 12, 'edges': [[0, 2], [0, 4], [0, 8], [0, 9], [0, 10], [1, 5], [1, 7], [1, 8], [1, 9], [1, 11], [2, 5], [2, 6], [2, 7], [2, 9], [2, 10], [3, 6], [3, 9], [3, 10], [4, 5], [4, 7], [4, 8], [4, 9], [4, 11], [5, 8], [5, 10], [6, 7], [7, 8], [10, 11]], 'initial': [1, 2, 0, 0, 2, 1, 2, 1, 0, 1, 2, 1], 'boundary': [0, 2, 3, 4, 5, 6, 11]}

def run(seed,out,large=False):
    out.mkdir(parents=True,exist_ok=True);rng=random.Random(seed)
    counts={'SAT':0,'UNSAT':0,'UNKNOWN':0,'positive_barrier':0};rows=[]
    def check(g):
        ref=oracle(g);c,s=solve(g);assert c,s;v=verify(g,c);assert v
        assert (ref is None)==(v['verdict']=='UNSAT'),(g,ref,v)
        if ref is not None:
            assert v['peak']==ref and v['optimal'];counts['positive_barrier']+=bool(v['basin_states'])
        counts[v['verdict']]+=1
        return c,v
    for n in range(5):
        es=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(es)):
            check({'n':n,'edges':[list(e) for j,e in enumerate(es) if mask>>j&1],'initial':[rng.randrange(3) for _ in range(n)],'boundary':rng.sample(range(n),rng.randrange(n+1))})
    for _ in range(250):
        n=rng.randrange(1,8);p=rng.uniform(.1,.95)
        check({'n':n,'edges':[[u,v] for u in range(n) for v in range(u+1,n) if rng.random()<p],'initial':[rng.randrange(3) for _ in range(n)],'boundary':rng.sample(range(n),rng.randrange(1,n+1))})
    # Structured repeated components with heterogeneous starting colors.
    for r in range(1,6):check(fan(r))
    # Check quotient energy and exact one-move neighbor image for every labeled
    # configuration on a small graph with exchangeable regions.
    g=fan(3);Q=Quotient(g);identities=0
    def project(x):
        s=[x[u] for u in Q.B]
        for _,colors,_,_,_,blocks in Q.groups:
            z=[tuple(x[u] for u in block) for block in blocks];s.extend(z.count(y) for y in colors)
        return tuple(s)
    for x in itertools.product(range(3),repeat=g['n']):
        s=project(x);assert Q.energy(s)==sum(x[u]==x[v] for u,v in g['edges'])
        labeled={project(x[:u]+(c,)+x[u+1:]) for u in range(g['n']) for c in range(3) if x[u]!=c}
        assert labeled=={y for y,_ in Q.neighbors(s)};identities+=1
    for name in ('lambda_interval','uphill','uphill_shared'):
        g=copy.deepcopy(ARCHIVED[name]);c,s=solve(g);assert c;v=verify(g,c);assert v and v['peak']==(1 if name=='lambda_interval' else 2)
        if name=='lambda_interval':assert oracle(g)==1
        else:assert v['basin_states']==2 and oracle(g)==2
        write(out/(name+'.proof.json'),c);write(out/(name+'.graph.json'),g)
        rows.append({'name':name,'peak':v['peak'],'bytes':(out/(name+'.proof.json')).stat().st_size,**s})
    for r in ((10,100,1000,10000,100000) if large else (10,100,1000,10000)):
        g=fan(r);budget=400000 if r>10000 else 50000;c,s=solve(g,max_states=budget);assert c,s
        t=time.perf_counter();v=verify(g,c,max_states=budget);dt=time.perf_counter()-t
        assert v and v['peak']==1 and v['literal_moves']==r//2+1 and s['templates']==1 and s['path_runs']==2
        name=f'fan-{r}';write(out/(name+'.graph.json'),g);write(out/(name+'.proof.json'),c)
        rows.append({'name':name,'peak':v['peak'],'bytes':(out/(name+'.proof.json')).stat().st_size,'verify_seconds':dt,**s})
    # A complete no-target basin is an UNSAT proof.
    k4={'n':4,'edges':[list(e) for e in itertools.combinations(range(4),2)],'initial':[0,0,1,2],'boundary':[0,1]}
    c,s=solve(k4);assert c and verify(k4,c)['verdict']=='UNSAT';write(out/'k4.graph.json',k4);write(out/'k4.proof.json',c)
    rejected=0
    for i in range(100):
        g=fan(rng.randrange(2,20));p,_=solve(g);assert p and verify(g,p)
        mode=i%5
        if mode==0:p['peak']+=1
        elif mode==1:p['sha256']='0'*64
        elif mode==2:p['path'][0][4]=10**9
        elif mode==3:p['path']=[]
        else:p['basin']=[list(Quotient(g).start)]
        assert verify(g,p) is None;rejected+=1
    for name in ('uphill','k4'):
        g=load(out/(name+'.graph.json'));p=load(out/(name+'.proof.json'));p['basin'].pop();assert verify(g,p) is None;rejected+=1
    g=fan(10);p,_=solve(g);controls=[solve(g,0)[0] is None,solve(g,max_steps=0)[0] is None,verify(g,p,max_states=0) is None,verify(g,p,max_steps=0) is None];assert all(controls)
    report={'seed':seed,'oracle':counts,'quotient_identity_configurations':identities,'scaling':rows,'rejected':rejected,'resource_controls':len(controls),'k4_basin_states':len(c['basin'])}
    write(out/'report.json',report);print(json.dumps(report,indent=2));return report

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seed',type=int,default=20261202);p.add_argument('--out',default='theta_evidence');p.add_argument('--large',action='store_true');a=p.parse_args();run(a.seed,Path(a.out),a.large)
if __name__=='__main__':main()
