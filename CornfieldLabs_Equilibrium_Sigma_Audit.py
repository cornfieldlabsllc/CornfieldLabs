#!/usr/bin/env python3
"""Reproducible Sigma benchmark and independent minimax audit.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse
import copy
import heapq
import itertools
import json
from pathlib import Path
import random
import time
from CornfieldLabs_Coloring_Equilibrium_Sigma import solve
from CornfieldLabs_Hardy_Sigma import verify, load, digest

# Archived uphill Psi trap, embedded to make the demo reproducible on a fresh clone.
TRAP_EDGES=[[0,2],[0,4],[0,8],[0,9],[0,10],[1,5],[1,7],[1,8],[1,9],[1,11],[2,5],[2,6],[2,7],[2,9],[2,10],[3,6],[3,9],[3,10],[4,5],[4,7],[4,8],[4,9],[4,11],[5,8],[5,10],[6,7],[7,8],[10,11]]
TRAP_INITIAL=[1,2,0,0,2,1,2,1,0,1,2,1]


def connected(traps,easy=0):
    # Every block touches vertex zero, the fixed shared interface.
    x=[0];edges=[]
    for _ in range(traps):
        off=len(x);x.extend(TRAP_INITIAL)
        edges.extend([[u+off,v+off] for u,v in TRAP_EDGES]);edges.append([0,off])
    for _ in range(easy):
        edges.append([0,len(x)]);x.append(0)
    return {'n':len(x),'initial':x,'edges':edges,'boundary':[0]}


def oracle(g):
    # Independent full product-space minimax Dijkstra; no local factorization.
    n=g['n']; e=g['edges']; B=set(g['boundary']);start=tuple(g['initial'])
    def E(x):return sum(x[u]==x[v] for u,v in e)
    heap=[(E(start),start)];best={start:E(start)}
    while heap:
        h,x=heapq.heappop(heap)
        if best[x]!=h:continue
        if E(x)==0:return h
        for u in range(n):
            if u in B:continue
            for c in range(3):
                if c==x[u]:continue
                z=x[:u]+(c,)+x[u+1:];v=max(h,E(z))
                if v<best.get(z,float('inf')):best[z]=v;heapq.heappush(heap,(v,z))
    return None


def write(path,obj):path.write_text(json.dumps(obj,separators=(',',':'))+'\n')


def run(seed,out):
    rng=random.Random(seed);out.mkdir(parents=True,exist_ok=True)
    results={'seed':seed,'oracle':{'cases':0,'optimal':0,'interval':0,'no_target':0,'unknown_with_target':0},'scheduling':0,'rejected':0,'scaling':[],'controls':{}}
    for i in range(320):
        n=rng.randrange(1,8);boundary=sorted(rng.sample(range(n),rng.randrange(min(n,3)+1)))
        density=rng.uniform(.1,.8);edges=[[u,v] for u in range(n) for v in range(u+1,n) if rng.random()<density]
        g={'n':n,'initial':[rng.randrange(3) for _ in range(n)],'boundary':boundary,'edges':edges}
        ref=oracle(g);p,s=solve(g);r=results['oracle'];r['cases']+=1
        if p is None:
            r['no_target' if ref is None else 'unknown_with_target']+=1;continue
        v=verify(g,p);assert v and ref is not None and v['lower']<=ref<=v['upper']
        r['optimal' if v['optimal'] else 'interval']+=1
        if not v['optimal'] and not (out/'interval.graph.json').exists():write(out/'interval.graph.json',g);write(out/'interval.proof.json',p)
    # Exhaustively verify the scheduling interchange rule on random job sets.
    for _ in range(240):
        jobs=[(rng.randrange(1,8),rng.randrange(0,8)) for _ in range(rng.randrange(1,7))]
        def cost(order):
            remaining=sum(e for e,d in order);peak=remaining
            for e,d in order:peak=max(peak,remaining+d);remaining-=e
            return peak
        assert cost(sorted(jobs,key=lambda p:p[1]))==min(map(cost,itertools.permutations(jobs)))
        results['scheduling']+=1
    for traps,easy in [(1,0),(10,0),(100,0),(1000,0),(5000,0),(1000,1000)]:
        g=connected(traps,easy);p,s=solve(g);assert p
        t=time.perf_counter();v=verify(g,p);verify_seconds=time.perf_counter()-t
        assert v and v['optimal'] and v['lower']==traps+easy+(0 if easy else 1)
        tag=f'connected-{traps}-{easy}';write(out/(tag+'.graph.json'),g);write(out/(tag+'.proof.json'),p)
        sha=__import__('hashlib').sha256(json.dumps([g['n'],sorted(map(tuple,g['edges']))],separators=(',',':')).encode()).hexdigest()
        write(out/(tag+'.omega.json'),{'format':'coloring-omega-v1','sha256':sha,'verdict':'SAT','colors':v['colors']})
        row={'traps':traps,'easy':easy,'vertices':g['n'],'edges':len(g['edges']),'barrier':v['lower'],'certificate_bytes':(out/(tag+'.proof.json')).stat().st_size,'verify_seconds':verify_seconds,**s}
        results['scaling'].append(row);print(json.dumps(row),flush=True)
    # Adversarial corruption including a re-bound graph that gains an
    # inter-block edge, and altered fixed-boundary values / memberships.
    g=connected(3,2);p,_=solve(g);assert verify(g,p)
    for i in range(100):
        a=copy.deepcopy(g);b=copy.deepcopy(p);mode=i%10
        if mode==0:b['lower']+=1
        elif mode==1:b['upper']+=1
        elif mode==2:b['groups'][0]['path'][-1]=b['groups'][0]['path'][0]
        elif mode==3:b['groups'][-1]['cut']=[]
        elif mode==4:b['groups'][-1]['first_peak']+=1
        elif mode==5:b['groups'][-1]['blocks'][0][0]=0
        elif mode==6:b['groups'][-1]['blocks'].pop()
        elif mode==7:a['edges'].append([1,13])
        elif mode==8:a['initial'][0]=1
        elif mode==9:a['boundary']=[]
        if mode>=7:b['sha256']=digest(a['n'],sorted({tuple(sorted(e)) for e in a['edges']}),a['initial'],sorted(a['boundary']))
        assert verify(a,b) is None,mode
        results['rejected']+=1
    assert solve(connected(1),max_states=0)[0] is None
    assert solve(connected(1),max_moves=0)[0] is None
    assert solve(connected(1),max_checks=0)[0] is None
    assert verify(g,p,max_checks=0) is None
    results['controls']['resource_limits']=4
    # A boundary conflict can be fixed when its vertices are allowed to move.
    a={'n':2,'edges':[[0,1]],'initial':[0,0],'boundary':[0,1]}
    assert solve(a)[0] is None and oracle(a) is None and oracle(dict(a,boundary=[]))==1
    results['controls']['boundary_scope']=1
    # Deliberately weaken a genuine lower witness; the interval must remain
    # valid but cannot be promoted to an optimality claim.
    a=connected(1);b,_=solve(a);b['groups'][0]['first_peak']=1;b['groups'][0]['cut']=[];b['lower']=1
    q=verify(a,b);assert q and not q['optimal'] and (q['lower'],q['upper'])==(1,2)
    write(out/'weakened.graph.json',a);write(out/'weakened.proof.json',b)
    results['controls']['nonoptimal_interval']=1
    write(out/'summary.json',results)
    print(json.dumps(results,indent=2));return results

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seed',type=int,default=20261202);p.add_argument('--out',type=Path,default=Path('sigma_evidence'));a=p.parse_args();run(a.seed,a.out)
