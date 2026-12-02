#!/usr/bin/env python3
"""Reproducible Phi audit. Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse, itertools, json, random, time, copy
from collections import Counter
from pathlib import Path
import CornfieldLabs_Coloring_Equilibrium_Phi as P
import CornfieldLabs_Coloring_Equilibrium_Omega as O
import CornfieldLabs_Hardy_Omega as H


def oracle(n,e):
    a=[[] for _ in range(n)]
    for u,v in e:a[max(u,v)].append(min(u,v))
    def rec(x):
        if len(x)==n:return True
        return any(rec(x+[c]) for c in range(3) if all(x[v]!=c for v in a[len(x)]))
    return rec([])


def run(out,prior):
    out.mkdir(parents=True,exist_ok=True); rng=random.Random(20261209); counts=Counter(); rows=[]; start=time.perf_counter()
    def test(n,e,truth,tag,**kw):
        c,s=P.solve(n,e,**kw);v=c['verdict'] if c else 'UNKNOWN'
        counts[tag+'_'+v]+=1
        if c:
            assert H.verify(n,e,c)
            if truth is not None:assert (v=='SAT')==truth
            counts['verified']+=1
        return c,s
    for n in range(6):
        universe=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(universe)):
            e=[edge for j,edge in enumerate(universe) if mask>>j&1]
            c,_=test(n,e,oracle(n,e),'exhaustive',restarts=2,moves=100);assert c
    for _ in range(300):
        n=rng.randint(6,12);p=rng.uniform(.05,.85)
        e=[edge for edge in itertools.combinations(range(n),2) if rng.random()<p]
        c,_=test(n,e,oracle(n,e),'random_small',restarts=2,moves=200);assert c
    # Independent checks of the exact energy-decrease identity for block repair.
    for _ in range(1000):
        n=rng.randrange(1,50);p=rng.random()*.5
        a,e=P.graph(n,[edge for edge in itertools.combinations(range(n),2) if rng.random()<p])
        x=[rng.randrange(3) for _ in range(n)];before=P.energy(e,x)
        b,ch,gain=P.bipartite_repair(a,x,rng);assert P.energy(e,x)==before-gain and gain>=0
        counts['block_identity_checks']+=1;counts['blocks_repaired']+=b
    # Explicit global repair: alternating coloring of a 1000-vertex path.
    n=1000;e=[(i,i+1) for i in range(n-1)];a,e=P.graph(n,e);x=[0]*n
    b,ch,gain=P.bipartite_repair(a,x,rng);assert P.energy(e,x)==0 and gain==999
    rows.append(dict(tag='path_block',n=n,edges=len(e),initial_energy=999,final_energy=0,blocks=b,changed=ch));counts['block_identity_checks']+=1
    # Exact checker and local-only fail-closed behavior on K4.
    n=4;e=list(itertools.combinations(range(n),2));c,_=test(n,e,False,'local_unsat_control',exact_work=0,restarts=2,moves=500);assert c is None
    c,_=test(n,e,False,'hybrid_unsat_control');assert c and c['verdict']=='UNSAT'
    c,_=test(2,[(0,1)],True,'zero_budget_control',exact_work=0,restarts=0,moves=0);assert c is None
    def compare(g,tag,seed):
        n,e=g['n'],g['edges']; record=dict(tag=tag,n=n,edges=len(e),seed=seed)
        stem=tag+'-'+str(seed);(out/(stem+'.graph.json')).write_text(json.dumps(g)+'\n')
        for blocks in (True,False):
            c,s=test(n,e,True,'planted_blocks' if blocks else 'planted_plain',seed=seed,restarts=4,moves=12000,exact_work=0,use_blocks=blocks)
            st=s['phi'];key='blocks' if blocks else 'plain'
            record[key]=dict(verdict=c['verdict'] if c else 'UNKNOWN',**st)
            if c:
                (out/(stem+'.'+key+'.proof.json')).write_text(json.dumps(c,separators=(',',':'))+'\n')
            if c and blocks:
                for bad in (dict(c,sha256='0'*64),dict(c,colors=[0]*n),dict(c,colors=[True]*n),dict(c,colors=c['colors'][:-1])):
                    assert not H.verify(n,e,bad);counts['forgeries_rejected']+=1
        rows.append(record);print(tag,n,len(e),seed,[(k,record[k]['verdict'],record[k].get('moves',0),round(record[k]['seconds'],4)) for k in ('blocks','plain')],flush=True)
    if prior:
        g=json.loads(prior.read_text());n,e=g['n'],g['edges'];c,s=O.solve(n,e);rows.append(dict(tag='archived_omega_baseline',verdict=c['verdict'] if c else 'UNKNOWN',stats=s))
        for seed in (20261202,20261203,20261204):compare(g,'archived',seed)
    for n in (100,200,400):
        for avg in (4.0,5.3,6.5):
            labels=[i%3 for i in range(n)];rng.shuffle(labels);p=avg/(n*2/3)
            e=[(u,v) for u,v in itertools.combinations(range(n),2) if labels[u]!=labels[v] and rng.random()<p]
            compare(dict(n=n,edges=e),'fresh-'+str(n)+'-'+str(avg),rng.randrange(1<<30))
    # Separate fresh holdout for the default two-arm policy. Neither the
    # generator's planted labels nor oracle models are passed to the solver.
    hold=random.Random(20261210)
    for n in (100,200,400):
        for avg in (4.0,5.3,6.5):
            labels=[i%3 for i in range(n)];hold.shuffle(labels);p=avg/(n*2/3)
            e=[(u,v) for u,v in itertools.combinations(range(n),2) if labels[u]!=labels[v] and hold.random()<p]
            seed=hold.randrange(1<<30);c,s=test(n,e,True,'portfolio_holdout',seed=seed,restarts=8,moves=12000,exact_work=0)
            stem=f'portfolio-{n}-{avg}';(out/(stem+'.graph.json')).write_text(json.dumps(dict(n=n,edges=e))+'\n')
            if c:(out/(stem+'.proof.json')).write_text(json.dumps(c,separators=(',',':'))+'\n')
            rows.append(dict(tag='portfolio_holdout',n=n,edges=len(e),seed=seed,verdict=c['verdict'] if c else 'UNKNOWN',stats=s))
            print(stem,c['verdict'] if c else 'UNKNOWN',round(s['seconds'],4),flush=True)
    # A fixed satisfiable counterexample to strict descent using either move type.
    n=9;e=[(0,1),(0,3),(0,7),(1,4),(2,3),(2,4),(2,5),(2,7),(3,4),(3,7),(3,8),(5,6),(5,7),(6,8)]
    x=[2,0,0,0,2,2,1,1,2];valid=[1,2,1,2,0,2,0,0,1];a,e=P.graph(n,e)
    delta=[[sum(x[v]==c for v in a[u])-sum(x[v]==x[u] for v in a[u]) for c in range(3)] for u in range(n)]
    assert P.energy(e,x)==1 and P.energy(e,valid)==0 and all(z>=0 for row in delta for z in row)
    trial=x.copy();assert P.bipartite_repair(a,trial,random.Random(0))[2]==0
    recovered,stats=P.repair(a,e,seed=8471,restarts=1,moves=100,initial=x)
    assert recovered is not None and P.energy(e,recovered)==0
    trap=dict(n=n,edges=e,initial=x,valid_coloring=valid,energy=1,move_deltas=delta,escape_stats=stats)
    (out/'positive_energy_trap.json').write_text(json.dumps(trap,indent=2)+'\n');rows.append(dict(tag='positive_energy_trap',**trap));counts['strict_descent_counterexamples']=1
    # Persist even UNKNOWN records; note full per-run trajectories are evidence, not proofs.
    summary=dict(counts=dict(counts),records=rows,seconds=time.perf_counter()-start,incorrect_verdicts_detected=0)
    (out/'phi_results.txt').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(dict(counts),indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,default=Path('phi_evidence'));p.add_argument('--prior',type=Path);a=p.parse_args();run(a.out,a.prior)
