#!/usr/bin/env python3
"""Hardy Lambda: dynamic separator response and traversal verification.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
No solver imports. Exact local response enumeration is explicitly budgeted.
"""
import argparse, hashlib, itertools, json
from pathlib import Path
FORMAT='coloring-lambda-v1'


def load(path):
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('duplicate JSON key')
            d[k]=v
        return d
    def bad(v): raise ValueError('nonfinite JSON')
    return json.loads(Path(path).read_text(),object_pairs_hook=unique,parse_constant=bad)


def require(x):
    if not x: raise ValueError('invalid evidence or resource budget')


def normalize(g):
    n,x,raw,B=(g[k] for k in ('n','initial','edges','boundary'))
    require(type(n) is int and n>=0 and type(x) is list and len(x)==n)
    require(all(type(c) is int and 0<=c<3 for c in x))
    require(type(B) is list and all(type(u) is int and 0<=u<n for u in B) and len(set(B))==len(B))
    require(type(raw) is list)
    edges=set(); adj=[set() for _ in range(n)]
    for edge in raw:
        require(type(edge) is list and len(edge)==2 and all(type(v) is int and 0<=v<n for v in edge) and edge[0]!=edge[1])
        u,v=edge;edges.add(tuple(sorted(edge)));adj[u].add(v);adj[v].add(u)
    return n,sorted(edges),x,sorted(B),adj


def digest(n,e,x,B):
    return hashlib.sha256(json.dumps([n,e,x,B],separators=(',',':')).encode()).hexdigest()


def partition(n,edges,x,B,adj):
    bi={u:i for i,u in enumerate(B)}; left=set(range(n))-set(B); groups={}
    boundary_edges=[(bi[u],bi[v]) for u,v in edges if u in bi and v in bi]
    for root in range(n):
        if root not in left:continue
        left.remove(root); stack=[root];block=[root]
        while stack:
            for v in adj[stack.pop()]:
                if v in left:left.remove(v);stack.append(v);block.append(v)
        block.sort();ix={v:i for i,v in enumerate(block)};local=[];links=[]
        for u in block:
            for v in adj[u]:
                if v in bi:links.append((ix[u],bi[v]))
                elif ix[u]<ix[v]:local.append((ix[u],ix[v]))
        key=(tuple(sorted(local)),tuple(sorted(links)),tuple(x[u] for u in block))
        groups.setdefault(key,[]).append(block)
    return boundary_edges,list(groups.items())


def energy(z,a,local,links):
    return sum(z[u]==z[v] for u,v in local)+sum(z[u]==a[j] for u,j in links)


def boundary_energy(a,be):return sum(a[u]==a[v] for u,v in be)


def neighbors(a):
    for i,old in enumerate(a):
        for c in range(3):
            if c!=old:yield a[:i]+(c,)+a[i+1:]


def projected_bound(table,start,E0):
    """Independent threshold flood: every global path projects to this graph."""
    if min(table.values())>0:return None
    thresholds=sorted({max(E0,e) for e in table.values()})
    # Binary search connectivity is monotone in threshold.
    lo=0;hi=len(thresholds)-1
    while lo<hi:
        mid=(lo+hi)//2;h=thresholds[mid];seen={start};stack=[start];found=False
        while stack:
            a=stack.pop()
            if table[a]==0:found=True;break
            for b in neighbors(a):
                if b not in seen and table[b]<=h:seen.add(b);stack.append(b)
        if found:hi=mid
        else:lo=mid+1
    return thresholds[lo]


def verify(g,cert,max_rows=1_000_000,max_checks=30_000_000):
    """Return checked SAT path interval or exact separator UNSAT; None rejects."""
    try:
        require(type(max_rows) is int and max_rows>=0 and type(max_checks) is int and max_checks>=0)
        n,e,x,B,adj=normalize(g);be,groups=partition(n,e,x,B,adj)
        require(type(cert) is dict and cert.get('format')==FORMAT and cert.get('sha256')==digest(n,e,x,B))
        verdict=cert.get('verdict'); require(verdict in ('SAT','UNSAT'))
        fields={'format','sha256','verdict','profile'}
        require(set(cert)==(fields if verdict=='UNSAT' else fields|{'lower','upper','stages'}))
        # Guard exponentiation and computation before enumerating.
        require(len(B)<=12 and all(len(k[2])<=16 for k,_ in groups))
        rows=3**len(B); work=rows*(1+sum(3**len(k[2]) for k,_ in groups))
        require(work<=max_rows)
        cost=0
        def charge(v=1):
            nonlocal cost
            cost+=v;require(cost<=max_checks)
        table={}; profile=cert['profile']; require(type(profile) is list and len(profile)==rows and all(type(v) is int and v>=0 for v in profile))
        # Independently enumerate minima, rather than trusting witnesses.
        for ai,a in enumerate(itertools.product(range(3),repeat=len(B))):
            total=boundary_energy(a,be);charge(1+len(be))
            for (local,links,start),blocks in groups:
                best=len(local)+len(links)+1
                for z in itertools.product(range(3),repeat=len(start)):
                    charge(1+len(local)+len(links));best=min(best,energy(z,a,local,links))
                    if best==0:break
                total+=len(blocks)*best
            require(profile[ai]==total);table[a]=total
        if verdict=='UNSAT':
            require(min(table.values())>0)
            return {'verified':True,'verdict':'UNSAT','minimum_energy':min(table.values()),'rows_bound':work,'checks':cost}
        a=tuple(x[u] for u in B); states=[k[2] for k,_ in groups]
        def full_energy():
            return boundary_energy(a,be)+sum(len(blocks)*energy(z,a,k[0],k[1]) for (k,blocks),z in zip(groups,states))
        E=full_energy();peak=E;initial=E;lower=projected_bound(table,a,E)
        require(lower is not None and type(cert['lower']) is int and cert['lower']==lower and type(cert['upper']) is int)
        stages=cert['stages'];require(type(stages) is list and len(stages)<=rows+1)
        moves=0;switches=0
        for stage in stages:
            require(type(stage) is dict and set(stage)=={'switch','first','paths','order'})
            sw=stage['switch'];first=stage['first'];require(type(first) is bool)
            if sw is not None:
                require(type(sw) is list and len(sw)==2 and all(type(v) is int for v in sw))
                j,c=sw;require(0<=j<len(B) and 0<=c<3 and c!=a[j])
            def switch():
                nonlocal a,E,peak,moves,switches
                if sw is not None:
                    a=a[:j]+(c,)+a[j+1:];E=full_energy();peak=max(peak,E);moves+=1;switches+=1
                    charge(1+len(be)+sum(len(k[0])+len(k[1])+1 for k,_ in groups))
            if first:switch()
            paths,order=stage['paths'],stage['order'];m=len(groups)
            require(type(paths) is list and len(paths)==m and type(order) is list and len(order)==m and all(type(i) is int for i in order) and sorted(order)==list(range(m)))
            for i in order:
                (local,links,_),blocks=groups[i];z=states[i];path=paths[i];require(type(path) is list)
                old=energy(z,a,local,links);top=old;v=old
                for move in path:
                    charge(1+len(local)+len(links));require(type(move) is list and len(move)==2 and all(type(t) is int for t in move))
                    u,c2=move;require(0<=u<len(z) and 0<=c2<3 and c2!=z[u])
                    z=z[:u]+(c2,)+z[u+1:];v=energy(z,a,local,links);top=max(top,v)
                r=len(blocks);delta=v-old
                # Each copy executes the same literal path, one copy at a time.
                peak=max(peak,E+top-old+max(0,(r-1)*delta));E+=r*delta
                states[i]=z;moves+=r*len(path)
            if not first:switch()
            require(E==full_energy())
        require(E==0 and peak==cert['upper'] and lower<=peak)
        model=x[:]
        for u,c in zip(B,a):model[u]=c
        for (_,blocks),z in zip(groups,states):
            for block in blocks:
                for u,c in zip(block,z):model[u]=c
        require(all(model[u]!=model[v] for u,v in e))
        return {'verified':True,'verdict':'SAT','lower':lower,'upper':peak,'optimal':lower==peak,'initial_energy':initial,'boundary_moves':switches,'literal_moves':moves,'rows_bound':work,'checks':cost,'colors':model}
    except (ValueError,KeyError,TypeError,IndexError,OverflowError,RecursionError):return None


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['verify']);p.add_argument('graph');p.add_argument('certificate');p.add_argument('--model');p.add_argument('--omega-model');p.add_argument('--max-rows',type=int,default=1_000_000);p.add_argument('--max-checks',type=int,default=30_000_000);a=p.parse_args()
    try:g=load(a.graph);r=verify(g,load(a.certificate),a.max_rows,a.max_checks)
    except (OSError,ValueError,RecursionError):r=None
    if r is None:print('REJECTED');return 1
    if a.model and r['verdict']=='SAT':Path(a.model).write_text(json.dumps(r['colors'])+'\n')
    if a.omega_model and r['verdict']=='SAT':
        n,e,_,_,_=normalize(g);sha=hashlib.sha256(json.dumps([n,e],separators=(',',':')).encode()).hexdigest()
        Path(a.omega_model).write_text(json.dumps({'format':'coloring-omega-v1','sha256':sha,'verdict':'SAT','colors':r['colors']},separators=(',',':'))+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='colors'},indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
