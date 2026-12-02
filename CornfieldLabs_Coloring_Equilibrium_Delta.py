#!/usr/bin/env python3
"""Coloring Equilibrium Delta | Computational Singularity.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact decision-only elimination with contextual erasure and factor splitting.
"""
import argparse
from collections import defaultdict
from functools import lru_cache
import heapq
import itertools
import json
from pathlib import Path
import time
from CornfieldLabs_Hardy_Delta import FORMAT,MAX_WIDTH,graph_data,load,verify


@lru_cache(maxsize=None)
def patterns(w):
    """Restricted growth strings with at most three blocks."""
    if w == 0:
        return ((),)
    return tuple(p+(c,) for p in patterns(w-1)
                 for c in range(min(3,max(p,default=-1)+2)))


def canon(seq):
    labels = [-1]*3
    k=0; result=[]
    for c in seq:
        if labels[c]<0:
            labels[c]=k;k+=1
        result.append(labels[c])
    return tuple(result)


def holds(f,z):
    s,a=f
    return canon(z[v] for v in s) in a


def project(bucket,boundary,context,u):
    """Compute exact relative existential relation using one orbit representative."""
    ambient=set(); good=set()
    for p in patterns(len(boundary)):
        z=dict(zip(boundary,p))
        if not all(holds(f,z) for f in context):
            continue
        ambient.add(p)
        # Colors absent from the boundary are interchangeable.
        for c in range(min(3,max(p,default=-1)+2)):
            z[u]=c
            if all(holds(f,z) for f in bucket):
                good.add(p);break
    return ambient,good


def minimize(boundary,ambient,good):
    """Exact factorization relative to retained boundary constraints.
    Try the join of all smaller projections; keep the original relation if
    they are insufficient. Tautological factors are not stored.
    """
    if not good:
        return [((),frozenset())]
    if good==ambient:
        return []
    w=len(boundary)
    survivors=set(ambient); fs=[]
    # Low-arity constraints first; omit projections that exclude nothing new.
    for k in range(2,w):
        for idx in itertools.combinations(range(w),k):
            scope=tuple(boundary[i] for i in idx)
            a=frozenset(canon(p[i] for i in idx) for p in good)
            new={p for p in survivors if canon(p[i] for i in idx) in a}
            if new != survivors:
                fs.append((scope,a));survivors=new
            if survivors==good:
                return fs
    return [(tuple(boundary),frozenset(good))]


class FactorStore:
    def __init__(self,n,edges):
        self.by_scope=defaultdict(set)
        self.inc=[set() for _ in range(n)]
        self.count=[defaultdict(int) for _ in range(n)]
        for e in edges:self.add((e,frozenset({(0,1)})))
        self.live=[True]*n
        self.heap=[(len(a),u) for u,a in enumerate(self.count)]
        heapq.heapify(self.heap)
        self.total=len(edges)
    def add(self,f):
        s,a=f
        if a in self.by_scope[s]:return 0
        if not self.by_scope[s]:
            for u in s:
                self.inc[u].add(s)
                for v in s:
                    if v!=u:self.count[u][v]+=1
        self.by_scope[s].add(a)
        return 1
    def remove(self,s):
        k=len(self.by_scope.pop(s))
        for u in s:
            self.inc[u].remove(s)
            for v in s:
                if v!=u:
                    self.count[u][v]-=1
                    if not self.count[u][v]:del self.count[u][v]
        return k
    def select(self):
        while self.heap:
            w,u=heapq.heappop(self.heap)
            if self.live[u] and w==len(self.count[u]):return u,w
        return None,0
    def eliminate(self,u,replacements):
        affected=set(self.count[u])
        for s in list(self.inc[u]):self.total-=self.remove(s)
        self.live[u]=False
        for f in replacements:self.total+=self.add(f)
        for v in affected:
            if self.live[v]:heapq.heappush(self.heap,(len(self.count[v]),v))
    def context(self,b):
        return [(s,a) for k in range(len(b)+1) for s in itertools.combinations(b,k)
                for a in self.by_scope.get(s,())]


def encode_factor(f):
    s,a=f
    return [list(s),[list(p) for p in sorted(a)]]


class Provenance:
    """Dependency DAG of derived factors; backward slice from contradiction."""
    def __init__(self,edges):
        self.edges=edges
        self.origin={(e,frozenset({(0,1)})):i for i,e in enumerate(edges)}
        self.source={};self.records=[];self.next_id=len(edges)
    def add(self,u,prem,new):
        outputs=[]
        for f in new:
            if f not in self.origin:
                i=self.next_id;self.next_id+=1;self.origin[f]=i
                self.source[i]=len(self.records);outputs.append((i,f))
        if outputs:self.records.append((u,sorted({self.origin[f] for f in prem}),outputs))
    def slice(self):
        stack=[self.origin[((),frozenset())]];seen=set();needed=set();edges=set()
        while stack:
            i=stack.pop()
            if i in seen:continue
            seen.add(i)
            if i<len(self.edges):edges.add(i);continue
            j=self.source[i]
            if j not in needed:
                needed.add(j);stack.extend(self.records[j][1])
        edge_ids=sorted(edges);index={i:j for j,i in enumerate(edge_ids)};steps=[]
        for j in sorted(needed):
            u,ids,outputs=self.records[j]
            steps.append([u,[index[i] for i in ids],[encode_factor(f) for i,f in outputs]])
            for i,f in outputs:index[i]=len(index)
        return dict(premises=[list(self.edges[i]) for i in edge_ids],derivation=steps)


def solve(g,max_width=6,max_rows=2_000_000,split=True,contextual=True,full_trace=False):
    start=time.perf_counter()
    stats=dict(eliminated=0,canonical_rows=0,labeled_rows_equivalent=0,max_boundary=0,
               erased=0,context_erased=0,split_steps=0,split_factors=0,
               projected=0,peak_factors=0,peak_arity=0,global_branches=0)
    def finish(p,reason):
        return p,dict(stats,reason=reason,seconds=time.perf_counter()-start)
    try:
        n,edges,sha=graph_data(g)
        if type(max_width) is not int or not 0<=max_width<=MAX_WIDTH or type(max_rows) is not int or max_rows<0:
            raise ValueError('invalid limits')
        store=FactorStore(n,edges)
        stats.update(vertices=n,edges=len(edges),peak_factors=len(edges),peak_arity=2 if edges else 0)
        history=[]; trace=[]; provenance=Provenance(edges)
        base=dict(format=FORMAT,sha256=sha)
        while store.total:
            u,w=store.select()
            if u is None:return finish(None,'internal factor invariant')
            if w>max_width:return finish(None,'live semantic boundary exceeds width limit')
            rows=len(patterns(w))
            if stats['canonical_rows']+rows>max_rows:return finish(None,'canonical row budget')
            b=sorted(store.count[u]); scopes=sorted(store.inc[u])
            bucket=[(s,a) for s in scopes for a in sorted(store.by_scope[s],key=lambda a:sorted(a))]
            context=store.context(b) if contextual else []
            ambient,good=project(bucket,b,context,u)
            stats['canonical_rows']+=rows;stats['labeled_rows_equivalent']+=3**w
            stats['max_boundary']=max(stats['max_boundary'],w);stats['eliminated']+=1
            if split:
                new=minimize(b,ambient,good)
            elif not good:new=[((),frozenset())]
            elif good==ambient:new=[]
            else:new=[(tuple(b),frozenset(good))]
            if not new:
                stats['erased']+=1
                if len(good)<rows:stats['context_erased']+=1
            elif new[0][0]==():pass
            elif len(new)>1 or len(new[0][0])<w:
                stats['split_steps']+=1;stats['split_factors']+=len(new)
            else:stats['projected']+=1
            if full_trace:trace.append([u,[encode_factor(f) for f in new]])
            else:provenance.add(u,bucket+context,new)
            if new==[((),frozenset())]:
                evidence=dict(steps=trace) if full_trace else provenance.slice()
                if not full_trace:stats.update(proof_premises=len(evidence['premises']),proof_steps=len(evidence['derivation']))
                return finish(dict(base,verdict='UNSAT',**evidence),'empty relative projection')
            history.append((u,bucket));store.eliminate(u,new)
            stats['peak_factors']=max(stats['peak_factors'],store.total)
            stats['peak_arity']=max([stats['peak_arity']]+[len(s) for s,a in new])
        colors=[0]*n
        for u,bucket in reversed(history):
            for c in range(3):
                colors[u]=c
                if all(holds(f,colors) for f in bucket):break
            else:return finish(None,'witness reconstruction failed')
        if not all(colors[u]!=colors[v] for u,v in edges):return finish(None,'model validation failed')
        return finish(dict(base,verdict='SAT',colors=colors),'exact reverse witness recovery')
    except (ValueError,KeyError,TypeError,IndexError,OverflowError,RecursionError) as exc:
        return finish(None,str(exc))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['solve']);p.add_argument('graph');p.add_argument('proof')
    p.add_argument('--max-width',type=int,default=6);p.add_argument('--max-rows',type=int,default=2_000_000)
    p.add_argument('--no-split',action='store_true');p.add_argument('--no-context',action='store_true');p.add_argument('--full-trace',action='store_true')
    a=p.parse_args()
    g=load(a.graph);c,s=solve(g,a.max_width,a.max_rows,not a.no_split,not a.no_context,a.full_trace)
    v=verify(g,c) if c else {'verified':False}
    if v['verified']:
        Path(a.proof).write_text(json.dumps(c,separators=(',',':'))+'\n')
    print(json.dumps(dict(status=c['verdict'] if v['verified'] else 'UNKNOWN',stats=s,verification=v),indent=2))
    return 0 if v['verified'] else 2

if __name__=='__main__':raise SystemExit(main())
