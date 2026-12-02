#!/usr/bin/env python3
"""Coloring Equilibrium Pi | Essential Geometry.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Peel, separate, discover an obstruction, and certify its actual premises.
"""
import argparse, json, time
from collections import deque, defaultdict
from pathlib import Path
from CornfieldLabs_Hardy_Pi import FORMAT,graph_data,load,verify

class Limit(Exception):pass

def peel(n,edges):
    a=[set() for _ in range(n)]
    for u,v in edges:a[u].add(v);a[v].add(u)
    q=deque(u for u in range(n) if len(a[u])<3);live=[True]*n;history=[]
    while q:
        u=q.popleft()
        if not live[u]:continue
        live[u]=False;vs=sorted(a[u]);history.append((u,vs))
        for v in vs:
            a[v].remove(u)
            if len(a[v])==2:q.append(v)
        a[u].clear()
    return a,live,history

def blocks(a,live):
    """Iterative Tarjan edge-block decomposition, no recursion on large graphs."""
    n=len(a);disc=[-1]*n;low=[0]*n;par=[-1]*n;t=0;stack=[];out=[]
    for root in range(n):
        if not live[root] or disc[root]>=0:continue
        disc[root]=low[root]=t;t+=1;dfs=[(root,iter(sorted(a[root])))]
        while dfs:
            u,it=dfs[-1];v=next(it,None)
            if v is None:
                dfs.pop();p=par[u]
                if p>=0:
                    low[p]=min(low[p],low[u])
                    if low[u]>=disc[p]:
                        b=[]
                        while True:
                            x,y=stack.pop();b.append(tuple(sorted((x,y))))
                            if (x,y)==(p,u):break
                        out.append(sorted(b))
            elif disc[v]<0:
                par[v]=u;stack.append((u,v));disc[v]=low[v]=t;t+=1;dfs.append((v,iter(sorted(a[v]))))
            elif v!=par[u] and disc[v]<disc[u]:
                stack.append((u,v));low[u]=min(low[u],disc[v])
    return out

def adjacency(edges):
    a=defaultdict(set)
    for u,v in edges:a[u].add(v);a[v].add(u)
    return dict(a)

def odd_wheel(a,tick):
    """An odd cycle in a hub's induced neighborhood is a 4-color obstruction."""
    for h in sorted(a,key=lambda v:(len(a[v]),v)):
        N=a[h];color={};parent={}
        for s in sorted(N):
            tick()
            if s in color:continue
            color[s]=0;parent[s]=None;q=deque([s])
            while q:
                u=q.popleft()
                for v in sorted(a[u]):
                    tick()
                    if v not in N:continue
                    if v not in color:
                        color[v]=1-color[u];parent[v]=u;q.append(v)
                    elif color[v]==color[u]:
                        path=[];x=u
                        while x is not None:path.append(x);x=parent[x]
                        where={x:i for i,x in enumerate(path)};tail=[];x=v
                        while x not in where:tail.append(x);x=parent[x]
                        rim=path[:where[x]+1]+tail[::-1]
                        return h,rim
    return None

def greedy(a):
    z={}
    for u in sorted(a,key=lambda v:(-len(a[v]),v)):
        opts=set(range(3))-{z[v] for v in a[u] if v in z}
        if not opts:return None
        z[u]=min(opts)
    return z

def bipartite(a):
    z={}
    for s in a:
        if s in z:continue
        z[s]=0;q=deque([s])
        while q:
            u=q.popleft()
            for v in a[u]:
                if v not in z:z[v]=1-z[u];q.append(v)
                elif z[v]==z[u]:return None
    return z

def search(edges,tick):
    """Complete DSATUR branching on a small block, with explicit refutation tree."""
    a=adjacency(edges);z={}
    def rec():
        tick()
        if len(z)==len(a):return dict(z),None
        opts={v: sorted(set(range(3))-{z[u] for u in a[v] if u in z}) for v in a if v not in z}
        v=min(opts,key=lambda v:(len(opts[v]),-len(a[v]),v));children=[]
        for c in opts[v]:
            z[v]=c;model,tree=rec();del z[v]
            if model is not None:return model,None
            children.append(tree)
        return None,[v,children]
    return rec()

def solve(g,max_core=40,max_nodes=20000,max_scan=2000000,minimize=True):
    if any(type(x) is not int or x<0 for x in (max_core,max_nodes,max_scan)) or max_core>80:raise ValueError('invalid limits')
    t=time.perf_counter();n,e,sha=graph_data(g);base=dict(format=FORMAT,sha256=sha)
    stats=dict(vertices=n,edges=len(e),peeled=0,blocks=0,scan=0,search_nodes=0,shrink_calls=0,unknown_blocks=0)
    def finish(p,why):return p,dict(stats,reason=why,seconds=time.perf_counter()-t)
    def scan():
        if stats['scan']>=max_scan:raise Limit()
        stats['scan']+=1
    def tick():
        if stats['search_nodes']>=max_nodes:raise Limit()
        stats['search_nodes']+=1
    a,live,history=peel(n,e);bs=blocks(a,live);stats.update(peeled=len(history),blocks=len(bs),max_block_edges=max(map(len,bs),default=0))
    models=[]
    for block in sorted(bs,key=lambda b:(len(b),b[0])):
        A=adjacency(block);z=bipartite(A)
        if z is None:
            try:w=odd_wheel(A,scan)
            except Limit:w=None
            if w is not None:
                h,r=w;return finish(dict(base,verdict='UNSAT',rule='odd-wheel',hub=h,rim=r),'direct odd-wheel obstruction')
            z=greedy(A)
        if z is None and len(A)<=max_core:
            try:z,tree=search(block,tick)
            except Limit:tree=None
            if z is None and tree is not None:
                core=block;proof=tree;minimal_models=None
                # Every accepted deletion carries a complete new proof. A failed budget
                # never invalidates the previously known contradiction.
                if minimize and len(core)<=120:
                    for edge in list(core):
                        candidate=[uv for uv in core if uv!=edge];stats['shrink_calls']+=1
                        try:cm,ct=search(candidate,tick)
                        except Limit:break
                        if cm is None:core,proof=candidate,ct
                    # Explicit witnesses establish inclusion-minimality, not minimum cardinality.
                    vs=sorted({v for uv in core for v in uv});witnesses=[]
                    for edge in core:
                        stats['shrink_calls']+=1
                        try:cm,_=search([uv for uv in core if uv!=edge],tick)
                        except Limit:break
                        if cm is None:break
                        witnesses.append([cm.get(v,0) for v in vs])
                    if len(witnesses)==len(core):minimal_models=witnesses
                p=dict(base,verdict='UNSAT',rule='tree',core=[list(x) for x in core],tree=proof)
                if minimal_models is not None:p['deletion_models']=minimal_models
                return finish(p,'bounded core refutation')
        if z is None:stats['unknown_blocks']+=1
        else:models.append(z)
    if stats['unknown_blocks']:return finish(None,'unresolved block under budgets')
    # Blocks share at most one vertex; align local color permutations along the block-cut forest.
    incidence=defaultdict(list)
    for i,z in enumerate(models):
        for v in z:incidence[v].append(i)
    result=[-1]*n;seen=set()
    for i in range(len(models)):
        if i in seen:continue
        seen.add(i);q=deque([(i,None)])
        while q:
            j,anchor=q.popleft();z=models[j];perm=list(range(3))
            if anchor is not None:
                x,y=z[anchor],result[anchor];perm[x],perm[y]=perm[y],perm[x]
            for v,c in z.items():
                c=perm[c]
                if result[v] not in (-1,c):raise RuntimeError('block alignment invariant')
                result[v]=c
            for v in z:
                for k in incidence.pop(v,[]):
                    if k not in seen:seen.add(k);q.append((k,v))
    for v,N in reversed(history):result[v]=min(set(range(3))-{result[u] for u in N})
    result=[max(0,c) for c in result]
    return finish(dict(base,verdict='SAT',colors=result),'constructive core and block recovery')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['solve']);p.add_argument('graph');p.add_argument('proof');p.add_argument('--max-core',type=int,default=40);p.add_argument('--max-nodes',type=int,default=20000);p.add_argument('--max-scan',type=int,default=2000000);p.add_argument('--no-minimize',action='store_true');a=p.parse_args()
    g=load(a.graph);cert,stats=solve(g,a.max_core,a.max_nodes,a.max_scan,not a.no_minimize);v=verify(g,cert) if cert else dict(verified=False)
    if v['verified']:Path(a.proof).write_text(json.dumps(cert,separators=(',',':'))+'\n')
    print(json.dumps(dict(status=cert['verdict'] if v['verified'] else 'UNKNOWN',stats=stats,verification=v),indent=2));return 0 if v['verified'] else 2
if __name__=='__main__':raise SystemExit(main())
