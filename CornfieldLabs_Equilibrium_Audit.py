#!/usr/bin/env python3
"""Reproducible audit for Coloring Equilibrium. Exponential oracle in tests only.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse, copy, itertools, json, random, time
from collections import Counter
from pathlib import Path
import CornfieldLabs_Coloring_Equilibrium as E


def oracle(n,edges):
    a,_=E.graph(n,edges); x=[-1]*n
    def rec(left):
        if not left: return True
        u=max(left,key=lambda v:(len({x[w] for w in a[v] if x[w]>=0}),len(a[v]),-v))
        for c in E.COLORS:
            if any(x[v]==c for v in a[u]):continue
            x[u]=c
            if rec(left-{u}):return True
        x[u]=-1;return False
    return rec(set(range(n)))


def triangle_free(seed, count):
    rng=random.Random(seed)
    for _ in range(count):
        n=rng.randint(18,30); es=list(itertools.combinations(range(n),2));rng.shuffle(es)
        a=[set() for _ in range(n)];e=[]
        for u,v in es:
            if not a[u]&a[v] and rng.random()<.55:
                a[u].add(v);a[v].add(u);e.append((u,v))
        yield n,e


def run(out, archived=None, portfolio=False):
    out.mkdir(parents=True,exist_ok=True); t=time.perf_counter(); counts=Counter(); rng=random.Random(20261203); records=[]
    import CornfieldLabs_Hardy as H
    def test(n,e,tag,width=8,repair=False,truth=None,portable=False):
        if truth is None:truth=oracle(n,e)
        t0=time.perf_counter();r,stats=E.solve(n,e,width,use_repair=repair);elapsed=time.perf_counter()-t0
        if r:
            assert E.verify(n,e,r) and (r['verdict']=='SAT')==truth,(n,e,r)
            counts[tag+'_'+r['verdict']]+=1
            if portable:
                cs,ev=E.export_rup(n,e,r);assert H.check_portable(cs,3*n,ev)
                counts['hardy_'+r['verdict']]+=1
        else:counts[tag+'_UNKNOWN_'+('SAT' if truth else 'UNSAT')]+=1
        if tag!='exhaustive':records.append(dict(tag=tag,n=n,edges=len(e),truth='SAT' if truth else 'UNSAT',verdict=r['verdict'] if r else 'UNKNOWN',seconds=elapsed,stats=stats))
        return r,stats
    for n in range(0,6):
        es=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(es)):
            test(n,[e for j,e in enumerate(es) if mask>>j&1],'exhaustive',portable=True)
    for _ in range(250):
        n=rng.randint(6,12); p=rng.uniform(.1,.7);e=[e for e in itertools.combinations(range(n),2) if rng.random()<p]
        test(n,e,'random',portable=False)
    for seed,count,name in [(20261202,40,'previous_holdout'),(20261203,60,'fresh_holdout')]:
        for n,e in triangle_free(seed,count):
            truth=oracle(n,e)
            test(n,e,name+'_exact',truth=truth)
            test(n,e,name+'_combined',repair=True,truth=truth)
            if portfolio:
                r,stats=E.solve_portfolio(n,e)
                route=stats['route']
                if r:
                    assert E.verify_portfolio(n,e,r) and (r['verdict']=='SAT')==truth
                    counts[name+'_portfolio_'+r['verdict']]+=1
                    counts[name+'_route_'+route]+=1
                else:counts[name+'_portfolio_UNKNOWN_'+('SAT' if truth else 'UNSAT')]+=1
    if archived:
        g=E.load(archived); n,e=g['n'],g['edges']; assert E.model_ok(n,E.graph(n,e)[1],g['model'])
        r,stats=test(n,e,'archived_gap',truth=True,portable=True); assert r
        (out/'archived_sat_certificate.json').write_text(json.dumps(r,indent=2)+'\n')
        (out/'archived_sat_graph.json').write_text(json.dumps(g,indent=2)+'\n')
        for bad in [dict(r,sha256='0'*64),dict(r,colors=[0]*n),dict(r,colors=[True]+r['colors'][1:])]:
            assert not E.verify(n,e,bad);counts['forgery_rejected']+=1
    # Known bounded-width family: chain of overlapping triangles.
    for n in (100,1000):
        e=[(u,v) for u in range(n) for v in range(u+1,min(n,u+3))]
        r,stats=test(n,e,'triangle_chain',width=2,truth=True,portable=True);assert r
        e.append((0,3));r,stats=test(n,e,'triangle_chain_obstruction',width=3,truth=False,portable=True);assert r
    # Reproducible width barrier: blow up the 11-vertex Mycielskian of C5.
    # The original graph is a subgraph, so the blowup is not 3-colorable.
    base=[(u,(u+1)%5) for u in range(5)]; es=base+[(u,v+5) for u,v in base]+[(v,u+5) for u,v in base]+[(u+5,10) for u in range(5)]
    r,_=test(11,es,'mycielski',truth=False,portable=True); assert r
    (out/'mycielski_graph.json').write_text(json.dumps(dict(n=11,edges=es),indent=2)+'\n')
    (out/'mycielski_certificate.json').write_text(json.dumps(r,indent=2)+'\n')
    for bad in [dict(r,order=r['order'][:-1]),dict(r,order=[0,0]),dict(r,sha256='0'*64),dict(r,order=[True])]:
        assert not E.verify(11,es,bad);counts['forgery_rejected']+=1
    k=4; blow=[(u*k+i,v*k+j) for u,v in es for i in range(k) for j in range(k)]
    r,stats=test(11*k,blow,'width_barrier',repair=True,truth=False);assert r is None
    (out/'width_barrier_graph.json').write_text(json.dumps(dict(n=11*k,edges=blow),indent=2)+'\n')
    report=dict(counts=dict(counts),seconds=time.perf_counter()-t,incorrect_verdicts=0,records=records)
    (out/'equilibrium_results.txt').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='records'},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='equilibrium_evidence');p.add_argument('--archived',default='archived_sat_graph.json');p.add_argument('--portfolio',action='store_true');a=p.parse_args();run(Path(a.out),a.archived if Path(a.archived).exists() else None,a.portfolio)
