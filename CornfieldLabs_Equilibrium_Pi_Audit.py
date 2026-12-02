#!/usr/bin/env python3
"""Reproducible audit for Coloring Equilibrium Pi.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse, copy, itertools, json, random, time
from pathlib import Path
from collections import Counter
from CornfieldLabs_Coloring_Equilibrium_Pi import solve
from CornfieldLabs_Hardy_Pi import verify,graph_data,load

def graph(n,e):return dict(n=n,edges=[list(x) for x in sorted({tuple(sorted(x)) for x in e})])
def oracle(g):
    # Fixed natural vertex order; independent of Pi's decomposition and DSATUR.
    n=g['n'];a=[[] for _ in range(n)]
    for u,v in g['edges']:a[max(u,v)].append(min(u,v))
    c=[-1]*n
    def f(i):
        if i==n:return True
        for x in range(3):
            if all(c[j]!=x for j in a[i]):
                c[i]=x
                if f(i+1):return True
        c[i]=-1;return False
    return f(0)
def mycielski():
    e=[(i,(i+1)%5) for i in range(5)]
    return graph(11,e+[(u,v+5) for u,v in e]+[(v,u+5) for u,v in e]+[(i+5,10) for i in range(5)])
def embedded(r,bad):
    # All K3,3 blocks share vertex 0, so the entire graph stays connected
    # and survives degree-two peeling. The optional Mycielski block meets it at 0.
    e=[]
    for j in range(r):
        b=1+5*j
        e.extend((u,v) for u in (0,b,b+1) for v in (b+2,b+3,b+4))
    n=1+5*r
    if bad:
        f=mycielski();mapping=[0]+list(range(n,n+10));e.extend((mapping[u],mapping[v]) for u,v in f['edges']);n+=10
    return graph(n,e)
def shuffled(g,rng):
    ids=list(range(g['n']));rng.shuffle(ids);e=[[ids[u],ids[v]] for u,v in g['edges']];rng.shuffle(e);return dict(n=g['n'],edges=e)
def run(seed,out,delta_dir=None,large=False):
    rng=random.Random(seed);out.mkdir(parents=True,exist_ok=True);counts=Counter();rows=[]
    def case(g,truth=None):
        p,s=solve(g)
        if p is None:counts['UNKNOWN']+=1;return p,s
        v=verify(g,p);assert v['verified'],v
        if truth is not None:assert (p['verdict']=='SAT')==truth,(g,p)
        counts[p['verdict']]+=1;counts['edge_minimal']+=int(v.get('edge_minimal',False));return p,s
    def save(name,g,p,s):
        v=verify(g,p) if p else {'verified':False};t=time.perf_counter();v=verify(g,p) if p else v;elapsed=time.perf_counter()-t
        row=dict(name=name,verdict=p['verdict'] if p else 'UNKNOWN',**s,verify_seconds=elapsed,certificate_bytes=len(json.dumps(p,separators=(',',':')).encode()) if p else 0,verification=v);rows.append(row)
        (out/(name+'.graph.json')).write_text(json.dumps(g,separators=(',',':'))+'\n')
        if p:(out/(name+'.proof.json')).write_text(json.dumps(p,separators=(',',':'))+'\n')
    for n in range(6):
        edges=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(edges)):
            g=graph(n,[e for i,e in enumerate(edges) if mask>>i&1]);case(g,oracle(g));counts['exhaustive']+=1
    for i in range(600):
        n=rng.randrange(6,15);density=rng.choice([.15,.25,.4,.55,.75]);g=graph(n,[e for e in itertools.combinations(range(n),2) if rng.random()<density]);case(g,oracle(g));counts['random']+=1
    for i in range(60):
        g=shuffled(mycielski(),rng);p,s=case(g,False);assert p and verify(g,p)['edge_minimal'];counts['relabeled_mycielski']+=1
        q=copy.deepcopy(p);q['tree'][1].pop();assert not verify(g,q)['verified'];counts['tamper']+=1
        q=copy.deepcopy(p);q['deletion_models'][0]=[0]*len(q['deletion_models'][0]);assert not verify(g,q)['verified'];counts['tamper']+=1
        q=copy.deepcopy(p);q['sha256']='0'*64;assert not verify(g,q)['verified'];counts['tamper']+=1
        # Delete a required premise but recompute input hash to test semantics.
        pair=p['core'][0];bad=graph(g['n'],[e for e in graph_data(g)[1] if list(e)!=pair]);q=copy.deepcopy(p);q['sha256']=graph_data(bad)[2];assert not verify(bad,q)['verified'];counts['tamper']+=1
    for i in range(30):
        g=shuffled(graph(4,itertools.combinations(range(4),2)),rng);p,s=case(g,False);assert p['rule']=='odd-wheel'
        q=copy.deepcopy(p);q['rim'][0]=q['hub'];assert not verify(g,q)['verified'];counts['tamper']+=1
        g2=graph(4,[(0,1),(0,2)]);q=copy.deepcopy(p);q['sha256']=graph_data(g2)[2];assert not verify(g2,q)['verified'];counts['tamper']+=1
        g3=shuffled(embedded(3,False),rng);p,s=case(g3,True);q=copy.deepcopy(p);q['colors']=[0]*g3['n'];assert not verify(g3,q)['verified'];counts['tamper']+=1
    for r in ([10,100,1000,10000] if large else [10,100,1000]):
        for bad in (False,True):
            g=shuffled(embedded(r,bad),rng);p,s=case(g,not bad);assert p;save(f'block-{r}-'+('unsat' if bad else 'sat'),g,p,s)
    g=mycielski();p,s=solve(g,max_core=0,max_scan=0);assert p is None;save('polynomial-only-control',g,p,s);counts['limit_controls']+=1
    p,s=case(g,False);save('mycielski-minimal',g,p,s)
    g=graph(11,mycielski()['edges']+[[0,2]]);p,s=case(g,False);v=verify(g,p);assert v['edge_minimal'] and v['core_edges']==20;save('mycielski-extra-edge',g,p,s)
    if delta_dir:
        for f in sorted((delta_dir/'frontier').glob('*.graph.json')):
            g=load(f);p,s=case(g,False);assert p;save('delta-'+f.name.removesuffix('.graph.json'),g,p,s);counts['delta_frontier']+=1
        for name in ('nested-one-edge','nested-1000-100'):
            g=load(delta_dir/'evidence'/(name+'.graph.json'));p,s=case(g,name=='nested-1000-100');assert p;save('delta-'+name,g,p,s);counts['delta_large']+=1
    print(json.dumps(dict(seed=seed,counts=counts,experiments=rows),indent=2))

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--seed',type=int,default=20261202);a.add_argument('--out',type=Path,default=Path('pi_evidence'));a.add_argument('--delta-dir',type=Path);a.add_argument('--large',action='store_true');x=a.parse_args();run(x.seed,x.out,x.delta_dir,x.large)
if __name__=='__main__':main()
