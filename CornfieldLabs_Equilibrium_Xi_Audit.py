#!/usr/bin/env python3
"""Independent labeled oracle and recursive scaling experiments.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse, copy, heapq, itertools, json, random, time
from pathlib import Path
from collections import Counter
from CornfieldLabs_Coloring_Equilibrium_Xi import solve
from CornfieldLabs_Hardy_Xi import Geometry, verify, load

def oracle(g):
    # Independent, labeled assignment enumeration + threshold connectivity.
    n=g['n'];edges=g['edges'];s=tuple(g['initial']);states=list(itertools.product(range(3),repeat=n));energy={z:sum(z[u]==z[v] for u,v in edges) for z in states};low=min(energy.values());
    if low:return low,None
    def flood(h):
        seen={s};stack=[s]
        while stack:
            z=stack.pop()
            if energy[z]==0:return True
            for i in range(n):
                for c in range(3):
                    if c==z[i]:continue
                    y=z[:i]+(c,)+z[i+1:]
                    if y not in seen and energy[y]<=h:seen.add(y);stack.append(y)
        return False
    lo=energy[s];hi=len(edges)
    while lo<hi:
        mid=(lo+hi)//2
        if flood(mid):hi=mid
        else:lo=mid+1
    return 0,lo

def nested(r,s):
    # root, r identical triangle fans; each fan has s leaves.
    p=[-1];e=[];x=[0]
    for _ in range(r):
        u=len(p);p.append(0);e.append([0,u]);x.append(0)
        for j in range(s):
            v=len(p);p.append(u);e.extend(([0,v],[u,v]));x.append(1+j%2)
    return dict(n=len(p),edges=e,initial=x,parent=p)

def relabel(g,rng):
    n=g['n'];p=list(range(n));rng.shuffle(p);x=[0]*n;parent=[-1]*n
    for u in range(n):
        x[p[u]]=g['initial'][u]
        if g['parent'][u]>=0:parent[p[u]]=p[g['parent'][u]]
    e=[[p[u],p[v]] for u,v in g['edges']];rng.shuffle(e)
    return dict(n=n,edges=e,initial=x,parent=parent)

def save(out,name,g,c):
    for suffix,value in [('graph',g),('proof',c)]: (out/f'{name}.{suffix}.json').write_text(json.dumps(value,separators=(',',':'))+'\n')

def run(seed,out,large=False,archive=None):
    rng=random.Random(seed);out.mkdir(parents=True,exist_ok=True);stats=Counter();rows=[]
    def check(g,tag):
        low,h=oracle(g);c,s=solve(g,force_search=True);v=verify(g,c) if c else None
        assert v,(tag,s)
        assert v['verdict']==('UNSAT' if low else 'SAT'),(g,v,low,h)
        if low:assert v['minimum']==low
        else:assert v['peak']==h and v['optimal']
        stats['oracle']+=1;stats[v['verdict']]+=1;stats['mode_'+c['mode']]+=1
        if not low and h>sum(g['initial'][u]==g['initial'][v0] for u,v0 in g['edges']):stats['uphill']+=1
        if stats['oracle']%11==0:
            bad=copy.deepcopy(c);bad['sha256']='0'*64;assert verify(g,bad) is None;stats['rejected']+=1
            bad=copy.deepcopy(c)
            if c['mode']=='minimum':bad['minimum']+=1
            else:bad['peak']+=1
            assert verify(g,bad) is None;stats['rejected']+=1
        return c,v
    for n in range(1,6):
        es=list(itertools.combinations(range(n),2))
        for bits in range(1<<len(es)):
            g=dict(n=n,edges=[list(e) for i,e in enumerate(es) if bits>>i&1],initial=[rng.randrange(3) for _ in range(n)])
            check(g,'exhaustive')
    for _ in range(100):
        n=rng.randrange(6,9);p=[-1]+[rng.randrange(-1,i) for i in range(1,n)];e=[]
        for u in range(n):
            v=p[u]
            while v>=0:
                if rng.random()<.7:e.append([u,v])
                v=p[v]
        g=dict(n=n,edges=e,initial=[rng.randrange(3) for _ in range(n)],parent=p)
        check(relabel(g,rng),'nested randomized')
    # Explicit quotient size, energy, neighbor and lifting checks by labeled states.
    for r,s in [(2,1),(2,2),(3,0)]:
        g=nested(r,s);q=Geometry(g);representatives={}
        # compute the quotient of each labeled state through independent graph rebuilding
        for z in itertools.product(range(3),repeat=g['n']):
            qz=Geometry(dict(g,initial=list(z)));state=qz.start
            assert q.energy(state)==sum(z[u]==z[v] for u,v in g['edges']);stats['energy_identity']+=1
            representatives.setdefault(state,z)
            if stats['energy_identity']%17==0:
                expected=set()
                for i in range(g['n']):
                    for c in range(3):
                        if c!=z[i]:expected.add(Geometry(dict(g,initial=list(z[:i]+(c,)+z[i+1:]))).start)
                assert set(q.neighbors(state))==expected;stats['neighbor_identity']+=1
        assert q.count()==len(representatives);stats['count_identity']+=1
    # Repeated recursive geometries; compare with one-level width limit.
    for r,s in ([(10,10),(100,10),(100,100),(1000,100)] if large else [(10,10),(100,10),(100,100)]):
        g=nested(r,s);t=time.perf_counter();c,info=solve(g);solve_time=time.perf_counter()-t;t=time.perf_counter();v=verify(g,c);verify_time=time.perf_counter()-t
        assert v and v['optimal'] and v['peak']==r;assert v['verdict']=='SAT'
        # Add an edge between two sibling leaves? Not legal for this forest.
        # Instead use a K4 in a nested ancestor chain, verified below.
        row=dict(branches=r,leaves_per_branch=s,vertices=g['n'],edges=len(g['edges']),depth=info['depth'],templates=info['templates'],dp_calls=info['dp_calls'],quotient_count=info['quotient_states'],mode=c['mode'],moves=v['moves'],peak=v['peak'],certificate_bytes=len(json.dumps(c,separators=(',',':')).encode()),solve_seconds=solve_time,verify_seconds=verify_time)
        rows.append(row);save(out,f'nested-{r}-{s}',g,c);print('SCALE',json.dumps({k:v for k,v in row.items() if k!='quotient_count'}),flush=True)
    g=nested(1000,100) if large else nested(100,10)
    g['edges'].append([2,3]);g['parent'][3]=2  # one extra edge closes a K4
    t=time.perf_counter();c,info=solve(g);st=time.perf_counter()-t;t=time.perf_counter();v=verify(g,c);vt=time.perf_counter()-t
    assert v and v['verdict']=='UNSAT' and v['minimum']==1
    negative=dict(vertices=g['n'],edges=len(g['edges']),minimum=v['minimum'],dp_calls=info['dp_calls'],certificate_bytes=len(json.dumps(c,separators=(',',':')).encode()),solve_seconds=st,verify_seconds=vt)
    save(out,'nested-one-extra-edge',g,c);print('NEGATIVE',json.dumps(negative),flush=True)
    g=dict(n=4,edges=[list(e) for e in itertools.combinations(range(4),2)],initial=[0]*4,parent=[-1,0,1,2]);c,v=check(g,'K4');save(out,'k4',g,c)
    # Integrity and failure controls.
    g=nested(2,2);c,_=solve(g);bad=copy.deepcopy(g);bad['edges'].append([2,3]);assert verify(bad,c) is None;stats['rejected']+=1
    bad=copy.deepcopy(c);bad['order']=[0,0,2];assert verify(g,bad) is None;stats['rejected']+=1
    bad=copy.deepcopy(g);bad['parent'][0]=0;assert solve(bad)[0] is None;stats['limits']+=1
    assert solve(g,max_dp=1)[0] is None;stats['limits']+=1
    assert solve(g,max_states=0,force_search=True)[0] is None;stats['limits']+=1
    archived=[]
    if archive:
        for name in ('lambda_interval','uphill','uphill_shared','k4'):
            path=Path(archive)/f'{name}.graph.json'
            if not path.exists():continue
            g=load(path);c,s=solve(g,force_search=True);v=verify(g,c) if c else None
            # Cross-check against existing Theta proof peak, if present.
            old=load(Path(archive)/f'{name}.proof.json')
            if v:
                assert v['verdict']==old['verdict'] and (v['verdict']=='UNSAT' or v['peak']==old['peak'])
                save(out,'archived-'+name,g,c)
                if c['mode']=='quotient' and c['path']:
                    bad=copy.deepcopy(c);bad['path'][-1]=bad['path'][0] if len(bad['path'])>1 else c['path'][0];
                    if len(bad['path'])>1:assert verify(g,bad) is None;stats['rejected']+=1
                    if c['basin']:
                        bad=copy.deepcopy(c);bad['basin']=[];assert verify(g,bad) is None;stats['rejected']+=1
                        upper,_=solve(g,max_states=0);uv=verify(g,upper);assert uv and uv['lower']<=old['peak']<=uv['peak'];stats['interval_controls']+=1
            archived.append(dict(name=name,verdict=v['verdict'] if v else 'UNKNOWN',peak=v.get('peak') if v else None,expected=old['verdict'],expected_peak=old.get('peak'),stats=s))
    report=dict(seed=seed,checks=dict(stats),scaling=rows,negative=negative,archived=archived)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print('CHECKS',json.dumps(stats,sort_keys=True));print('ARCHIVED',json.dumps(archived));return report

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seed',type=int,default=20261202);p.add_argument('--out',default='xi_evidence');p.add_argument('--large',action='store_true');p.add_argument('--theta-evidence');a=p.parse_args();run(a.seed,Path(a.out),a.large,a.theta_evidence)
if __name__=='__main__':main()
