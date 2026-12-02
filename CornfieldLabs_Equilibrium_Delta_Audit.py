#!/usr/bin/env python3
"""Delta audit. Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse
from collections import Counter
from copy import deepcopy
from itertools import combinations, product
import json
from pathlib import Path
import random
import time
from CornfieldLabs_Coloring_Equilibrium_Delta import solve, patterns, project, minimize
from CornfieldLabs_Hardy_Delta import verify, graph_data, accepts, load, FORMAT

def graph(n,edges):return {'n':n,'edges':[list(e) for e in edges]}

def oracle(g):
    n,edges,_=graph_data(g);a=[set() for _ in range(n)]
    for u,v in edges:a[u].add(v);a[v].add(u)
    order=sorted(range(n),key=lambda u:-len(a[u]));x=[-1]*n
    def visit(i):
        if i==n:return True
        u=order[i];bad={x[v] for v in a[u]}
        for c in range(3):
            if c not in bad:
                x[u]=c
                if visit(i+1):return True
        x[u]=-1;return False
    return 'SAT' if visit(0) else 'UNSAT'

def relabel(g,rng):
    p=list(range(g['n']));rng.shuffle(p)
    e=[[p[u],p[v]] for u,v in g['edges']];rng.shuffle(e)
    return graph(g['n'],e)

def subdivided_clique(p):
    # 2-degenerate, non-bipartite, with a K_p minor.
    e=[];n=p
    for u,v in combinations(range(p),2):
        e.extend([(u,n),(v,n)]);n+=1
    for u in range(p):
        e.extend([(u,n),(u,n+1),(n,n+1)]);n+=2
    return graph(n,e)

def nested(r,s,extra=False):
    e=[];n=1;first=[]
    for i in range(r):
        u=n;n+=1;e.append((0,u))
        for j in range(s):
            v=n;n+=1;e.extend([(0,v),(u,v)])
            if i==0:first.append(v)
    if extra:e.append(tuple(first[:2]))
    return graph(n,e)

def run(seed,out,large=False,archive=None):
    rng=random.Random(seed);out.mkdir(parents=True,exist_ok=True);counts=Counter();rows=[];bad_cases=[]
    def save(name,g,c):
        (out/f'{name}.graph.json').write_text(json.dumps(g,separators=(',',':'))+'\n')
        if c:(out/f'{name}.proof.json').write_text(json.dumps(c,separators=(',',':'))+'\n')
    def check(g,truth):
        c,s=solve(g)
        if c:
            v=verify(g,c);assert v['verified'],(g,c,v)
            assert c['verdict']==truth,(g,c,truth)
            counts[c['verdict']]+=1
            if c['verdict']=='UNSAT':
                full,_=solve(g,full_trace=True)
                assert full and full['verdict']=='UNSAT' and verify(g,full)['verified']
                counts['full_trace_replays']+=1
                if len(bad_cases)<100:bad_cases.append((g,c))
        else:counts['UNKNOWN']+=1;counts['unknown_'+truth]+=1
        counts['cases']+=1
    for n in range(6):
        edges=list(combinations(range(n),2))
        for bits in range(1<<len(edges)):
            g=graph(n,[e for j,e in enumerate(edges) if bits>>j&1]);check(g,oracle(g))
    for _ in range(1000):
        n=rng.randint(6,13);p=rng.uniform(.08,.75)
        g=graph(n,[e for e in combinations(range(n),2) if rng.random()<p]);check(g,oracle(g))
    local=Counter()
    for _ in range(600):
        w=rng.randint(1,6);b=list(range(w));u=w;bucket=[];context=[]
        for dest,must_contain in ((bucket,True),(context,False)):
            for j in range(rng.randint(1,5)):
                s=sorted(rng.sample(b,rng.randint(1,min(w,3))))
                if must_contain:s.append(u)
                a=frozenset(p for p in patterns(len(s)) if rng.random()<.65)
                dest.append((tuple(s),a))
        ambient,good=project(bucket,b,context,u);new=minimize(b,ambient,good)
        for x in product(range(3),repeat=w):
            z=dict(zip(b,x))
            if not all(accepts(f,z) for f in context):continue
            before=any(all(accepts(f,z|{u:c}) for f in bucket) for c in range(3))
            after=all(accepts(f,z) for f in new)
            assert before==after,(bucket,context,new,x)
            local['labeled_context_rows']+=1
        local['local_systems']+=1
        if len(new)>1:local['multi_factor_systems']+=1
    # Three-neighbor star: all binary projections are universal but the
    # ternary projected relation forbids three distinct colors.
    b=[0,1,2];u=3
    a,good=project([((v,u),frozenset({(0,1)})) for v in b],b,[],u)
    assert good==set(patterns(3))-{(0,1,2)}
    assert len(minimize(b,a,good))==1 and minimize(b,a,good)[0][0]==tuple(b)
    local['irreducible_ternary_control']=1
    reject=Counter()
    for g,c in bad_cases:
        q=deepcopy(c);q['derivation'][-1][2]=[]
        assert not verify(g,q)['verified'];reject['missing_contradiction']+=1
        q=deepcopy(c);q['derivation'][-1][1]=[]
        assert not verify(g,q)['verified'];reject['missing_premise_refs']+=1
        q=deepcopy(c);q['sha256']='0'*64
        assert not verify(g,q)['verified'];reject['bad_digest']+=1
        sat=graph(g['n'],[]);q=deepcopy(c);q['sha256']=graph_data(sat)[2]
        assert not verify(sat,q)['verified'];reject['rebound_sat_graph']+=1
    g=graph(3,[(0,1),(1,2),(0,2)]);c,_=solve(g)
    q=deepcopy(c);q['colors']=[0]*3;assert not verify(g,q)['verified'];reject['invalid_model']+=1
    q=dict(format=FORMAT,sha256=graph_data(g)[2],verdict='UNSAT',steps=[[0,[[[],[]]]]])
    assert not verify(g,q)['verified'];reject['forged_local_contradiction']+=1
    e=[[1,4],[2,4],[0,6],[4,6],[4,7],[7,8],[3,9],[5,9],[3,10],[4,10],[5,10],[6,10],[7,10],[9,10],[1,11],[3,11],[7,11],[7,12],[10,12],[8,13],[6,14],[7,14],[9,15],[11,15],[0,17],[2,17],[6,17],[11,17],[15,17],[6,18],[8,18],[13,18],[14,18],[5,19],[11,19],[5,20],[9,20],[14,20],[15,20]]
    def measured(name,g,expected=None,**kw):
        c,s=solve(g,**kw);t=time.perf_counter();v=verify(g,c) if c else {'verified':False};vt=time.perf_counter()-t
        if c:assert v['verified']
        status=c['verdict'] if c else 'UNKNOWN'
        if expected is not None:assert status==expected,(name,status,s)
        r=dict(name=name,status=status,verified=v['verified'],verify_seconds=vt,certificate_bytes=len(json.dumps(c,separators=(',',':')).encode()) if c else 0,**s)
        rows.append(r);print(json.dumps(r),flush=True);save(name,g,c)
        return c,s
    measured('split-example',graph(21,e),'SAT',max_width=3)
    measured('split-disabled',graph(21,e),'UNKNOWN',max_width=3,split=False)
    measured('path-13',graph(13,[(i,i+1) for i in range(12)]),'SAT',max_width=1)
    measured('path-10000',graph(10000,[(i,i+1) for i in range(9999)]),'SAT',max_width=1)
    for p in ([20,100,300] if large else [20,100]):
        measured(f'clique-minor-{p}',relabel(subdivided_clique(p),rng),'SAT',max_width=2)
    for r,s in ([(10,10),(100,10),(100,100),(1000,100)] if large else [(10,10),(100,10)]):
        measured(f'nested-{r}-{s}',nested(r,s),'SAT',max_width=2)
    extra=nested(1000 if large else 100,100 if large else 10,True)
    measured('nested-one-edge',extra,'UNSAT',max_width=3)
    measured('nested-one-edge-full-trace',extra,'UNSAT',max_width=3,full_trace=True)
    measured('wide-sat',graph(18,[(u,v) for u in range(9) for v in range(9,18)]),'UNKNOWN',max_width=8)
    measured('wide-unsat',graph(10,combinations(range(10),2)),'UNKNOWN',max_width=8)
    measured('zero-row-budget',graph(3,[(0,1),(1,2)]),'UNKNOWN',max_rows=0)
    if archive:
        for file in sorted(archive.glob('*.graph.json')):
            if file.stat().st_size>5_000_000:continue
            measured('archived-'+file.stem.replace('.graph',''),load(file))
    report=dict(seed=seed,small_graphs=dict(counts),local=dict(local),rejections=dict(reject),scaling=rows)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='scaling'},indent=2),flush=True)
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seed',type=int,default=20261202);p.add_argument('--out',type=Path,default=Path('delta_evidence'));p.add_argument('--large',action='store_true');p.add_argument('--archive',type=Path);a=p.parse_args()
    run(a.seed,a.out,a.large,a.archive)

if __name__=='__main__':main()
