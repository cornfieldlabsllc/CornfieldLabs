#!/usr/bin/env python3
"""Reproduce the Omega representation experiments; exhaustive oracle for small graphs.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse,copy,itertools,json,random,time
from collections import Counter
from pathlib import Path
import CornfieldLabs_Coloring_Equilibrium_Omega as O
import CornfieldLabs_Hardy_Omega as H

def oracle(n,e):
    # Independent plain enumeration, not a copy of the solver's inference rules.
    return any(all(x[u]!=x[v] for u,v in e) for x in itertools.product(range(3),repeat=n))

def oracle_small(n,e):
    # Independent sequential coloring oracle for larger small cases.
    a=[[] for _ in range(n)]
    for u,v in e:a[max(u,v)].append(min(u,v))
    def f(x):
        u=len(x)
        if u==n:return True
        return any(f(x+[c]) for c in range(3) if all(x[v]!=c for v in a[u]))
    return f([])

def wheel_pair(lengths):
    # Anchor 0 and 1. Leaves make their edge the unique maximum-degree-sum
    # choice. The remaining disjoint cycles all have exactly two colors.
    e=[(0,1)];n=2
    for k in lengths:
        e.extend((0,i) for i in range(n,n+k));e.extend((n+i,n+(i+1)%k) for i in range(k));n+=k
    e.extend((1,i) for i in range(n,n+8));return n+8,e

def run(out,prior):
    out.mkdir(parents=True,exist_ok=True);rng=random.Random(20261202);counts=Counter();records=[];start=time.perf_counter()
    def test(n,e,truth,tag,save=False,**kw):
        c,s=O.solve(n,e,**kw);v=c['verdict'] if c else 'UNKNOWN';counts[tag+'_'+v]+=1
        vt=time.perf_counter();ok=H.verify(n,e,c) if c else None;vt=time.perf_counter()-vt
        if c:
            assert ok,(tag,n,e,c)
            if truth is not None:assert (v=='SAT')==truth,(tag,n,e,c)
            counts['verified']+=1;counts['boolean_switches']+=s.get('boolean_switches',0);counts['factor_splits']+=s.get('factor_splits',0)
        if tag not in ('exhaustive','random_small'):
            row=dict(tag=tag,n=n,edges=len(e),verdict=v,verified=ok,verify_seconds=vt,stats=s,certificate_bytes=len(json.dumps(c,separators=(',',':')).encode()) if c else 0);records.append(row);print(json.dumps(row),flush=True)
        if save:
            stem=tag+'-'+str(n)+'-'+str(len(e));(out/(stem+'.graph.json')).write_text(json.dumps(dict(n=n,edges=e))+'\n')
            if c:(out/(stem+'.proof.json')).write_text(json.dumps(c,separators=(',',':'))+'\n')
        return c,s
    for n in range(6):
        universe=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(universe)):
            e=[edge for j,edge in enumerate(universe) if mask>>j&1];c,_=test(n,e,oracle(n,e),'exhaustive');assert c
    for _ in range(500):
        n=rng.randint(6,13);p=rng.uniform(.05,.85);e=[edge for edge in itertools.combinations(range(n),2) if rng.random()<p];c,_=test(n,e,oracle_small(n,e),'random_small');assert c
    for name,lengths,truth in [('odd_boolean',[101],False),('even_boolean',[100],True),('factor_boolean',[40,41],False),('factor_sat',[60,62],True)]:
        n,e=wheel_pair(lengths);c,s=test(n,e,truth,name,True);assert c and s.get('boolean_switches',0)>0
        if len(lengths)>1:assert s.get('factor_splits',0)>0
    # Mixed representation: odd two-palette cycle linked to a full-palette K4.
    n,e=wheel_pair([9]);e=e+list(itertools.combinations(range(n,n+4),2))+[(2,n)];n+=4
    c,s=test(n,e,False,'mixed_core',True);assert c and s.get('mixed_core_refutations',0)>0
    assert c['proof']['kind']=='boolean' and 'vertices' in c['proof']
    bad=copy.deepcopy(c);bad['proof']['vertices'].append(n-1);assert not H.verify(n,e,bad);counts['forgeries_rejected']+=1
    n,e=wheel_pair([1001]);c,s=test(n,e,False,'large_boolean',True);assert c and s.get('branch_nodes',0)==0
    for n in (100,200,400):
        p=8/n;e=[(u,v) for u,v in itertools.combinations(range(n),2) if u%3!=v%3 and rng.random()<p]
        test(n,e,True,'planted',True)
    # New sparse random graphs; unknown truth is not assumed from the generator.
    for n in (40,60,80,100,150):
        for p in (3/n,4.7/n,6/n):
            e=[edge for edge in itertools.combinations(range(n),2) if rng.random()<p];test(n,e,None,'fresh_frontier',True)
    if prior:
        for f in sorted(prior.glob('frontier-*.graph.json')):
            g=json.loads(f.read_text());test(g['n'],g['edges'],None,'archived_'+f.stem,True)
    # Explicit resource cap, and an actual proof containing two implication paths.
    n,e=wheel_pair([9]);c,_=O.solve(n,e);assert c and H.verify(n,e,c) and c['proof']['kind']=='boolean'
    bads=[dict(c,sha256='0'*64),dict(c,anchor=[0,0]),dict(c,proof={'kind':'conflict'}),dict(c,proof={'kind':'boolean','paths':[[0,1],[1,0]]})]
    for i in range(2):
        bad=copy.deepcopy(c);bad['proof']['paths'][i]=bad['proof']['paths'][i][:-1];bads.append(bad)
    for _ in range(60):
        bad=copy.deepcopy(c);i=rng.randrange(2);path=bad['proof']['paths'][i];j=rng.randrange(len(path));path[j]=2*n+rng.randrange(100);bads.append(bad)
    for bad in bads:assert not H.verify(n,e,bad);counts['forgeries_rejected']+=1
    # Remove each edge of the odd cycle, recomputing digest so the mathematical proof must fail.
    for edge in e:
        if min(edge)>=2 and max(edge)<11:
            altered=[x for x in e if x!=edge];bad=dict(c,sha256=O.digest(n,O.graph(n,altered)[1]));assert not H.verify(n,altered,bad);counts['forgeries_rejected']+=1
    n,e=wheel_pair([8]);c,_=O.solve(n,e);assert c and c['verdict']=='SAT'
    for x in ([0]*n,[True]*n,[3]*n,[]):assert not H.verify(n,e,dict(c,colors=x));counts['forgeries_rejected']+=1
    for kwargs in (dict(max_work=1),dict(max_states=1)):
        # K4 with anchor propagation solves at state 1, so choose a branch-requiring graph.
        r=random.Random(20261202);n=100;e=[edge for edge in itertools.combinations(range(n),2) if r.random()<.05];c,_=test(n,e,None,'budget_control',**kwargs);assert c is None
    # Tamper with genuine branch and factor evidence, not merely input hashes.
    r=random.Random(20261202);n=100;e=[edge for edge in itertools.combinations(range(n),2) if r.random()<.05];c,_=O.solve(n,e);assert c['proof']['kind']=='branch'
    bad=copy.deepcopy(c);bad['proof']['children'].pop();assert not H.verify(n,e,bad);counts['forgeries_rejected']+=1
    bad=copy.deepcopy(c);bad['proof']['children'][1][0]=bad['proof']['children'][0][0];assert not H.verify(n,e,bad);counts['forgeries_rejected']+=1
    n,e=wheel_pair([40,41]);c,_=O.solve(n,e);assert c['proof']['kind']=='factor'
    bad=copy.deepcopy(c);bad['proof']['vertices']=[0];assert not H.verify(n,e,bad);counts['forgeries_rejected']+=1
    summary=dict(counts=dict(counts),records=records,seconds=time.perf_counter()-start,incorrect_verdicts_detected=0)
    (out/'omega_results.txt').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps({k:v for k,v in summary.items() if k!='records'},indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='omega_evidence');p.add_argument('--prior',type=Path);a=p.parse_args();run(Path(a.out),a.prior)
