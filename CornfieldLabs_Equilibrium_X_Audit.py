#!/usr/bin/env python3
"""Reproducible Equilibrium X tests. Exhaustive search is an audit oracle only.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse
import copy
import itertools
import json
import random
import time
from collections import Counter
from pathlib import Path
import CornfieldLabs_Coloring_Equilibrium_X as X
import CornfieldLabs_Hardy_Boundary as H


def oracle(n,edges):
    a=[set() for _ in range(n)]
    for u,v in edges:a[u].add(v);a[v].add(u)
    colors=[-1]*n
    def search(left):
        if not left:return True
        u=max(left,key=lambda v:(len({colors[w] for w in a[v] if colors[w]>=0}),len(a[v]),-v))
        used={colors[v] for v in a[u]}
        for c in range(3):
            if c in used:continue
            colors[u]=c
            if search(left-{u}):return True
        colors[u]=-1;return False
    return search(set(range(n)))


def mycielski():
    e=[(i,(i+1)%5) for i in range(5)]
    return e+[(u,v+5) for u,v in e]+[(v,u+5) for u,v in e]+[(i+5,10) for i in range(5)]


def blowup(k):
    return 11*k,[(u*k+i,v*k+j) for u,v in mycielski() for i in range(k) for j in range(k)]


def crown(k):return 2*k,[(i,k+j) for i in range(k) for j in range(k) if i!=j]


def planted(n):
    rng=random.Random(826+n)
    return [(u,v) for u,v in itertools.combinations(range(n),2) if u%3!=v%3 and rng.random()<.4]


def run(out):
    out.mkdir(parents=True,exist_ok=True);rng=random.Random(20261204);counts=Counter();records=[];start=time.perf_counter()
    def test(n,e,truth,tag,compress=True,save=False,**kwargs):
        t=time.perf_counter();c,s=X.solve(n,e,compress=compress,**kwargs);dt=time.perf_counter()-t
        t=time.perf_counter();ok=H.verify(n,e,c) if c is not None else None;vt=time.perf_counter()-t
        v=c['verdict'] if c else 'UNKNOWN';counts[tag+'_'+v]+=1
        if c:
            assert ok,(tag,n,e,c)
            if truth is not None:assert (v=='SAT')==truth,(tag,n,e,c)
        row=dict(tag=tag,n=n,edges=len(e),truth=('SAT' if truth else 'UNSAT') if truth is not None else 'NOT_ESTABLISHED',verdict=v,verified=ok,solve_seconds=dt,verify_seconds=vt,stats=s)
        if c:row['certificate_bytes']=len(json.dumps(c,separators=(',',':')).encode())
        if tag not in ('exhaustive','exhaustive_no_twins','random'):records.append(row);print(json.dumps(row),flush=True)
        if save:
            stem=tag+'-'+str(n)+'-'+str(len(e))
            (out/(stem+'.graph.json')).write_text(json.dumps(dict(n=n,edges=e),separators=(',',':'))+'\n')
            if c:(out/(stem+'.proof.json')).write_text(json.dumps(c,separators=(',',':'))+'\n')
        return c,s
    for n in range(6):
        es=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(es)):
            e=[edge for j,edge in enumerate(es) if mask>>j&1];truth=oracle(n,e)
            for compress in (True,False):
                c,_=test(n,e,truth,'exhaustive' if compress else 'exhaustive_no_twins',compress)
                assert c is not None
    for i in range(400):
        n=rng.randint(6,12);p=rng.uniform(.12,.8);e=[edge for edge in itertools.combinations(range(n),2) if rng.random()<p]
        c,_=test(n,e,oracle(n,e),'random',bool(i%2));assert c is not None
    # Larger controls whose truth follows from a known coloring or subgraph.
    n,e=blowup(4);c,s=test(n,e,False,'width_barrier',save=True);assert c and s['quotient_vertices']==11
    c,_=test(n,e,False,'width_barrier_no_twins',False,True);assert c
    for k in (20,100):
        n,e=blowup(k);c,_=test(n,e,False,'blowup',save=k==20);assert c
    for k in (15,30,50):
        n,e=crown(k);c,_=test(n,e,True,'crown',False,k==50);assert c
    for n in (30,60,80):
        c,_=test(n,planted(n),True,'planted',False,n==80);assert c
    n=40;e=list(itertools.combinations(range(n),2));c,_=test(n,e,False,'clique',False,True);assert c
    # Challenge the exact projection route on unseen random graphs. No labels
    # are inferred for UNKNOWN instances; certificate checking establishes only
    # the completed decisions here, not independent oracle labels.
    for n,p in ((60,.08),(80,.06),(100,.05),(100,.1)):
        r=random.Random(20261202);e=[edge for edge in itertools.combinations(range(n),2) if r.random()<p]
        test(n,e,None,'frontier',save=True)
    # Explicit resource-limit controls.
    for kw in (dict(max_nodes=1),dict(max_work=1)):
        c,_=test(4,list(itertools.combinations(range(4),2)),False,'budget_control',**kw);assert c is None
    # Proof corruption (not just hash mismatch). Valid controls interleaved.
    n=11;e=mycielski();cert,_=X.solve(n,e,compress=False);assert cert and H.verify(n,e,cert)
    corruptions=[]
    for key,value in [('sha256','0'*64),('trace',[]),('mapping',[0]*n),('representatives',[0]*n),('nodes',[]),('verdict','SAT')]:
        bad=copy.deepcopy(cert);bad[key]=value;corruptions.append(bad)
    bad=copy.deepcopy(cert);bad['trace']=bad['trace'][:-1];corruptions.append(bad)
    for _ in range(80):
        bad=copy.deepcopy(cert);i=rng.randrange(len(bad['trace']));row=bad['trace'][i]
        kind=rng.randrange(3)
        if kind==0:
            j=rng.randrange(len(row[1]));row[1][j]=1 if row[1][j]!=1 else 0
        elif kind==1:
            j=rng.randrange(3);row[2][j]=1 if row[2][j]!=1 else 0
        else:row[4]=1 if row[4]!=1 else 0
        corruptions.append(bad)
    for bad in corruptions:assert not H.verify(n,e,bad);counts['forgeries_rejected']+=1
    for u,v in e:
        changed=[edge for edge in e if edge!=(u,v)];bad=copy.deepcopy(cert);bad['sha256']=X.digest(n,X.graph(n,changed)[1]);assert not H.verify(n,changed,bad);counts['missing_edge_rejected']+=1
    sat,_=X.solve(3,[(0,1),(1,2),(0,2)]);assert H.verify(3,[(0,1),(1,2),(0,2)],sat)
    for colors in ([0,0,0],[True,1,2],[0,1,3],[],[0,1,2,0]):
        assert not H.verify(3,[(0,1),(1,2),(0,2)],dict(sat,colors=colors));counts['forgeries_rejected']+=1
    report=dict(counts=dict(counts),seconds=time.perf_counter()-start,incorrect_verdicts_detected=0,records=records)
    (out/'equilibrium_x_results.txt').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='records'},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='equilibrium_x_evidence');a=p.parse_args();run(Path(a.out))
