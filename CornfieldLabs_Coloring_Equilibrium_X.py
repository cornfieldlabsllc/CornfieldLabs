#!/usr/bin/env python3
"""CornfieldLabs Coloring Equilibrium X: adaptive boundary geometry.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

Exact three-color projection through reduced ordered ternary decision diagrams.
False-twin quotient, symbolic factor elimination and reverse witness recovery.
Bounded resources yield UNKNOWN, not a universal polynomial-time theorem.
The separate certificate checker validates local diagram identities, not search.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path

FORMAT = 'coloring-equilibrium-x-v1'
COLORS = range(3)
DEFAULT_NODES = 100_000
DEFAULT_WORK = 2_000_000

class Budget(Exception):
    pass


def graph(n, edges):
    if type(n) is not int or n < 0 or type(edges) not in (list, tuple):
        raise ValueError('invalid graph')
    a = [set() for _ in range(n)]
    for e in edges:
        if type(e) not in (list, tuple) or len(e) != 2:
            raise ValueError('invalid edge')
        u, v = e
        if any(type(x) is not int or not 0 <= x < n for x in (u,v)) or u == v:
            raise ValueError('invalid endpoint')
        a[u].add(v); a[v].add(u)
    return a, [(u,v) for u in range(n) for v in sorted(a[u]) if u < v]


def digest(n, es):
    return hashlib.sha256(json.dumps([n,es],separators=(',',':')).encode()).hexdigest()


def model_ok(n, es, colors):
    return (type(colors) is list and len(colors)==n and
            all(type(c) is int and 0 <= c < 3 for c in colors) and
            all(colors[u]!=colors[v] for u,v in es))


def quotient(a, es, compress=True):
    """False twins have identical open neighborhoods; no edge within a class."""
    reps=[]; mapping=[]; classes={}
    for u, ns in enumerate(a):
        key=frozenset(ns) if compress else u
        if key not in classes:
            classes[key]=len(reps); reps.append(u)
        mapping.append(classes[key])
    qe=sorted({tuple(sorted((mapping[u],mapping[v]))) for u,v in es})
    return reps,mapping,qe


def bits(mask):
    while mask:
        b=mask & -mask; yield b.bit_length()-1; mask ^= b


class Diagram:
    def __init__(self,n,max_nodes,max_work):
        self.n=n; self.nodes=[None,None]; self.support=[0,0]
        self.unique={}; self.memo={}; self.restrict_cache={}
        self.max_nodes=max_nodes; self.max_work=max_work; self.work=0

    def tick(self, cost=1):
        self.work+=cost
        if self.work>self.max_work: raise Budget('work budget')

    def level(self,a):
        return self.nodes[a][0] if a>1 else self.n

    def children(self,a,v):
        return self.nodes[a][1:] if self.level(a)==v and a>1 else (a,a,a)

    def mk(self,v,children):
        self.tick(); a,b,c=children
        if a==b==c:return a
        key=(v,a,b,c)
        if key in self.unique:return self.unique[key]
        if len(self.nodes)-2>=self.max_nodes:raise Budget('node budget')
        if any(self.level(x)<=v for x in children):raise RuntimeError('unordered diagram')
        i=len(self.nodes);self.unique[key]=i;self.nodes.append(key)
        self.support.append((1<<v)|self.support[a]|self.support[b]|self.support[c])
        return i

    def edge(self,u,v):
        return self.mk(u,tuple(self.mk(v,tuple(int(i!=j) for j in COLORS)) for i in COLORS))

    def apply(self,op,a,b):
        self.tick();a,b=sorted((a,b))
        if a==b:return a
        if op=='and':
            if a==0:return 0
            if a==1:return b
        else:
            if a==0:return b
            if a==1:return 1
        key=(op,a,b)
        if key in self.memo:return self.memo[key]
        v=min(self.level(a),self.level(b))
        r=self.mk(v,tuple(self.apply(op,x,y) for x,y in zip(self.children(a,v),self.children(b,v))))
        self.memo[key]=r;return r

    def restrict(self,a,u,c):
        self.tick()
        if not self.support[a]&(1<<u):return a
        v,*ch=self.nodes[a]
        if v==u:return ch[c]
        key=(a,u,c)
        if key in self.restrict_cache:return self.restrict_cache[key]
        r=self.mk(v,tuple(self.restrict(x,u,c) for x in ch));self.restrict_cache[key]=r
        return r

    def evaluate(self,a,colors):
        while a>1:
            self.tick();v,*ch=self.nodes[a];c=colors[v]
            if c not in COLORS:raise RuntimeError('missing boundary witness')
            a=ch[c]
        return a==1


def solve(n,edges,max_nodes=DEFAULT_NODES,max_work=DEFAULT_WORK,compress=True,ordering='min-boundary'):
    """Exact symbolic route. No global branching or color-repair heuristic."""
    if any(type(x) is not int or x<1 for x in (max_nodes,max_work)):
        raise ValueError('budgets must be positive integers')
    if ordering not in ('min-boundary','natural'):raise ValueError('invalid ordering')
    a,es=graph(n,edges);reps,mapping,qe=quotient(a,es,compress)
    q=len(reps);d=Diagram(q,max_nodes,max_work);trace=[];history=[]
    peak=0;peak_factors=0;projected=0
    base=dict(format=FORMAT,sha256=digest(n,es))
    def stats():
        return dict(vertices=n,quotient_vertices=q,quotient_edges=len(qe),
                    eliminated=projected,peak_boundary=peak,diagram_nodes=len(d.nodes)-2,
                    diagram_work=d.work,peak_factors=peak_factors,ordering=ordering,
                    twin_compression=compress,max_nodes=max_nodes,max_work=max_work)
    try:
        factors={d.edge(u,v) for u,v in qe};peak_factors=len(factors)
        while factors:
            scopes={}
            for r in factors:
                s=d.support[r]
                for u in bits(s):
                    d.tick();scopes[u]=scopes.get(u,0)|s
            u=(min(scopes,key=lambda v:(scopes[v].bit_count(),v)) if ordering=='min-boundary' else min(scopes))
            peak=max(peak,scopes[u].bit_count()-1)
            bucket=sorted(r for r in factors if d.support[r]&(1<<u));d.tick(len(factors))
            factors.difference_update(bucket)
            r=1;merges=[]
            for f in bucket:
                r=d.apply('and',r,f);merges.append(r)
            cof=[d.restrict(r,u,c) for c in COLORS]
            mid=d.apply('or',cof[0],cof[1]);new=d.apply('or',mid,cof[2]);projected+=1
            trace.append([u,merges,cof,mid,new]);history.append((u,r))
            if new==0:
                cert=dict(base,verdict='UNSAT',representatives=reps,mapping=mapping,
                          nodes=[list(t) for t in d.nodes[2:]],trace=trace)
                return cert,stats()
            if new!=1:factors.add(new)
            peak_factors=max(peak_factors,len(factors))
        colors=[0]*q
        for u,r in reversed(history):
            for c in COLORS:
                colors[u]=c
                if d.evaluate(r,colors):break
            else:raise RuntimeError('no reverse witness')
        x=[colors[v] for v in mapping]
        if not model_ok(n,es,x):raise RuntimeError('invalid reconstructed coloring')
        return dict(base,verdict='SAT',colors=x),stats()
    except (Budget,RecursionError) as exc:
        return None,dict(stats(),reason=str(exc) or 'recursion limit')


def load(path):
    def unique(pairs):
        result={}
        for k,v in pairs:
            if k in result:raise ValueError('duplicate JSON key')
            result[k]=v
        return result
    def nonfinite(x):raise ValueError('nonfinite JSON number')
    return json.loads(Path(path).read_text(),object_pairs_hook=unique,parse_constant=nonfinite)


def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    q=s.add_parser('solve');q.add_argument('graph');q.add_argument('certificate');q.add_argument('--nodes',type=int,default=DEFAULT_NODES);q.add_argument('--work',type=int,default=DEFAULT_WORK);q.add_argument('--no-twins',action='store_true');q.add_argument('--ordering',choices=['min-boundary','natural'],default='min-boundary')
    q=s.add_parser('verify');q.add_argument('graph');q.add_argument('certificate')
    args=p.parse_args();g=load(args.graph);n,e=g['n'],g['edges']
    from CornfieldLabs_Hardy_Boundary import verify
    if args.cmd=='verify':
        ok=verify(n,e,load(args.certificate));print('VERIFIED' if ok else 'REJECTED');return 0 if ok else 1
    t=time.perf_counter();cert,stats=solve(n,e,args.nodes,args.work,not args.no_twins,args.ordering);elapsed=time.perf_counter()-t
    if cert is None:
        print(json.dumps(dict(verdict='UNKNOWN',stats=stats,solve_seconds=elapsed),indent=2));return 2
    t=time.perf_counter();ok=verify(n,e,cert);vt=time.perf_counter()-t
    if not ok:raise RuntimeError('independent checker rejected candidate')
    Path(args.certificate).write_text(json.dumps(cert,separators=(',',':'))+'\n')
    print(json.dumps(dict(verdict=cert['verdict'],verified=True,stats=stats,solve_seconds=elapsed,verify_seconds=vt),indent=2));return 0

if __name__=='__main__':raise SystemExit(main())
