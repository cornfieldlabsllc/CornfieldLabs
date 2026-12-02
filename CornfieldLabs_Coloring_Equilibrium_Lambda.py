#!/usr/bin/env python3
"""Coloring Equilibrium Lambda | Living Boundaries.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact separator feasibility and certified dynamic-boundary traversal bounds.
Only local response enumeration is exact; path upper bounds are constructive.
"""
import argparse,heapq,itertools,json,time
from pathlib import Path
from CornfieldLabs_Hardy_Lambda import (FORMAT,load,normalize,digest,partition,energy,boundary_energy,neighbors,verify)


def direct_path(z,target,a,local,links):
    """Greedy direct recoloring; no global exponential path search."""
    start=energy(z,a,local,links);top=start;path=[]
    remaining={i for i in range(len(z)) if z[i]!=target[i]}
    while remaining:
        options=[]
        for i in remaining:
            y=z[:i]+(target[i],)+z[i+1:];options.append((energy(y,a,local,links),i,y))
        v,i,z=min(options);remaining.remove(i);path.append([i,target[i]]);top=max(top,v)
    return path,start,energy(z,a,local,links),top


def solve(g,max_rows=1_000_000,max_checks=30_000_000):
    t=time.perf_counter();n,e,x,B,adj=normalize(g);be,groups=partition(n,e,x,B,adj)
    stats={'boundary':len(B),'blocks':sum(len(b) for _,b in groups),'templates':len(groups),'local_rows':0,'boundary_rows':0,'largest_block':max((len(k[2]) for k,_ in groups),default=0)}
    def finish(c,why):return c,dict(stats,reason=why,seconds=time.perf_counter()-t)
    if type(max_rows) is not int or max_rows<0 or len(B)>12 or stats['largest_block']>16:return finish(None,'representation limit')
    rows=3**len(B);work=rows*(1+sum(3**len(k[2]) for k,_ in groups));stats['rows_bound']=work
    if work>max_rows:return finish(None,'response budget')
    # Budget a conservative upper estimate for local energy evaluations.
    effort=rows*(1+len(be)+sum((1+3**len(k[2]))*(1+len(k[0])+len(k[1])) for k,_ in groups))
    if effort>max_checks:return finish(None,'response work budget')
    table={};witness={}
    for a in itertools.product(range(3),repeat=len(B)):
        val=boundary_energy(a,be);ws=[];stats['boundary_rows']+=1
        for (local,links,start),blocks in groups:
            # Prefer initial coloring for ties to reduce path length.
            best=(energy(start,a,local,links),0,start);stats['local_rows']+=1
            if best[0]!=0:
                for z in itertools.product(range(3),repeat=len(start)):
                    stats['local_rows']+=1;candidate=(energy(z,a,local,links),sum(u!=v for u,v in zip(z,start)),z)
                    if candidate<best:best=candidate
                    if best[0]==0:break
            val+=len(blocks)*best[0];ws.append(best[2])
        table[a]=val;witness[a]=ws
    c={'format':FORMAT,'sha256':digest(n,e,x,B),'verdict':'UNSAT','profile':list(table.values())}
    if min(table.values())>0:
        return finish(c,'exact positive minimum energy') if verify(g,c,max_rows,max_checks) else finish(None,'verification rejected')
    start=tuple(x[u] for u in B);states=[k[2] for k,_ in groups]
    E=sum(x[u]==x[v] for u,v in e);initial=E
    # Minimax search on exact minimum-energy boundary profiles.
    best={start:(E,0)};parent={start:None};q=[(E,0,start)]
    while q:
        h,d,a=heapq.heappop(q)
        if best[a]!=(h,d):continue
        if table[a]==0:goal=a;lower=h;break
        for b in neighbors(a):
            v=(max(h,table[b]),d+1)
            if v<best.get(b,(float('inf'),float('inf'))):best[b]=v;parent[b]=a;heapq.heappush(q,(*v,b))
    seq=[];a=goal
    while a is not None:seq.append(a);a=parent[a]
    seq.reverse();a=start;peak=E;stages=[]
    def total(a,zz):return boundary_energy(a,be)+sum(len(blocks)*energy(z,a,k[0],k[1]) for (k,blocks),z in zip(groups,zz))
    def plan(b,first):
        nonlocal a,states,E
        target=witness[b];fixed=b if first else a;running=total(fixed,states);top=max(E,running)
        paths=[];metrics=[]
        for (k,blocks),z,y in zip(groups,states,target):
            path,old,new,p=direct_path(z,y,fixed,k[0],k[1]);paths.append(path);metrics.append((old,new,p,len(blocks)))
        # Decreasing groups before increasing groups; prefer low overhead
        # for releases and high post-completion overhead for increases.
        def rank(i):
            old,new,p,r=metrics[i]
            return (0,p-old,i) if new<=old else (1,-(p-new),i)
        order=sorted(range(len(groups)),key=rank)
        for i in order:
            old,new,p,r=metrics[i];delta=new-old
            top=max(top,running+p-old+max(0,(r-1)*delta));running+=r*delta
        end=total(b,target);top=max(top,end)
        sw=next(([i,y] for i,(x,y) in enumerate(zip(a,b)) if x!=y),None)
        return top,end,{'switch':sw,'first':first,'paths':paths,'order':order},target
    for b in (seq[1:] if len(seq)>1 else [start]):
        top,end,stage,target=min((plan(b,False),plan(b,True)),key=lambda z:z[0])
        peak=max(peak,top);E=end;stages.append(stage);states=target;a=b
    c.update(verdict='SAT',lower=lower,upper=peak,stages=stages)
    v=verify(g,c,max_rows,max_checks)
    if not v:return finish(None,'verification rejected or budget')
    stats.update(boundary_moves=v['boundary_moves'],literal_moves=v['literal_moves'],optimal=v['optimal'],initial_energy=initial)
    return finish(c,'optimal dynamic barrier' if lower==peak else 'verified dynamic interval')


def auto_boundary(g,k):
    """Optional deterministic degree-based heuristic, not a separator theorem."""
    gg=dict(g,boundary=[]);n,_,_,_,adj=normalize(gg)
    gg['boundary']=sorted(sorted(range(n),key=lambda u:(-len(adj[u]),u))[:k]);return gg


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['solve']);p.add_argument('graph');p.add_argument('certificate');p.add_argument('--max-rows',type=int,default=1_000_000);p.add_argument('--max-checks',type=int,default=30_000_000);p.add_argument('--auto-boundary',type=int);p.add_argument('--resolved-graph');a=p.parse_args()
    g=load(a.graph)
    if a.auto_boundary is not None:
        if not 0<=a.auto_boundary<=12 or not a.resolved_graph:p.error('auto boundary requires --resolved-graph and size 0..12')
        g=auto_boundary(g,a.auto_boundary);Path(a.resolved_graph).write_text(json.dumps(g,separators=(',',':'))+'\n')
    cert,s=solve(g,a.max_rows,a.max_checks);print(json.dumps({'status':cert['verdict'] if cert else 'UNKNOWN','lower':cert.get('lower') if cert else None,'upper':cert.get('upper') if cert else None,'stats':s},indent=2))
    if cert is None:return 2
    Path(a.certificate).write_text(json.dumps(cert,separators=(',',':'))+'\n');return 0
if __name__=='__main__':raise SystemExit(main())
