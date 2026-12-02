#!/usr/bin/env python3
"""Hardy Omega: independent graph-level coloring-omega-v1 verifier.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
No solver imports. Replays singleton propagation, canonical peeling, proof
factor restrictions, implication paths and exhaustive palette splits.
"""
import argparse,hashlib,json
from pathlib import Path
FORMAT='coloring-omega-v1'
class Invalid(Exception):pass
def require(v):
    if not v:raise Invalid()
def verify(n,edges,cert,max_steps=10000000):
    steps=0
    def tick(k=1):
        nonlocal steps
        steps+=k;require(steps<=max_steps)
    try:
        require(type(n) is int and n>=0 and type(edges) in (list,tuple));e=set();adj=[set() for _ in range(n)]
        for edge in edges:
            require(type(edge) in (list,tuple) and len(edge)==2 and all(type(i) is int and 0<=i<n for i in edge))
            u,v=edge;require(u!=v);e.add(tuple(sorted((u,v))));adj[u].add(v);adj[v].add(u)
        sha=hashlib.sha256(json.dumps([n,sorted(e)],separators=(',',':')).encode()).hexdigest()
        require(type(cert) is dict and cert.get('format')==FORMAT and cert.get('sha256')==sha)
        if cert.get('verdict')=='SAT':
            require(set(cert)=={'format','sha256','verdict','colors'});x=cert['colors'];require(type(x) is list and len(x)==n and all(type(c) is int and 0<=c<3 for c in x));return all(x[u]!=x[v] for u,v in e)
        require(cert.get('verdict')=='UNSAT' and set(cert)=={'format','sha256','verdict','anchor','proof'})
        anchor=cert['anchor'];require(type(anchor) is list and len(anchor)==2 and all(type(i) is int for i in anchor) and tuple(sorted(anchor)) in e)
        domains={u:{0,1,2} for u in range(n)};domains[anchor[0]]={0};domains[anchor[1]]={1}
        def check(d,p):
            tick();require(type(p) is dict);kind=p.get('kind')
            # Independent fixed-point scan rather than the solver's queue.
            while True:
                changed=False
                for u in sorted(d):
                    tick()
                    if len(d[u])==1:
                        for v in adj[u]&d.keys():
                            tick();new=d[v]-d[u]
                            if not new:return p=={'kind':'conflict'}
                            if new!=d[v]:d[v]=new;changed=True
                if not changed:break
            if kind=='conflict':return False
            d={u:s for u,s in d.items() if len(s)>1}
            while d:
                tick(len(d));eligible=[u for u in d if len(adj[u]&d.keys())<len(d[u])]
                if not eligible:break
                del d[min(eligible)]
            require(bool(d))
            if kind=='factor':
                require(set(p)=={'kind','vertices','child'});vs=p['vertices'];require(type(vs) is list and vs and all(type(u) is int and u in d for u in vs) and len(set(vs))==len(vs) and len(vs)<len(d))
                # UNSAT of any induced subproblem is sufficient; do not trust solver factor labels.
                return check({u:d[u].copy() for u in vs},p['child'])
            if kind=='boolean':
                require(set(p) in ({'kind','paths'},{'kind','paths','vertices'}))
                if 'vertices' in p:
                    vs=p['vertices'];require(type(vs) is list and vs and all(type(u) is int and u in d for u in vs) and vs==sorted(set(vs)))
                else:vs=sorted(d)
                require(all(len(d[u])==2 for u in vs))
                opts=[sorted(d[u]) for u in vs];paths=p['paths'];require(type(paths) is list and len(paths)==2)
                for path in paths:
                    require(type(path) is list and len(path)>=2 and all(type(i) is int and 0<=i<2*len(vs) for i in path))
                    for l,r in zip(path,path[1:]):
                        tick();i,b=divmod(l,2);j,c=divmod(r,2)
                        require(vs[j] in adj[vs[i]] and opts[i][b]==opts[j][c^1])
                a,b=paths;return a[0]==(a[-1]^1) and b[0]==a[-1] and b[-1]==a[0]
            require(kind=='branch' and set(p)=={'kind','vertex','children'})
            u=p['vertex'];ch=p['children'];require(type(u) is int and u in d and type(ch) is list and len(ch)==len(d[u]))
            require(all(type(row) is list and len(row)==2 and type(row[0]) is int for row in ch))
            require(sorted(row[0] for row in ch)==sorted(d[u]))
            for c,child in ch:
                dd={v:s.copy() for v,s in d.items()};dd[u]={c}
                if not check(dd,child):return False
            return True
        return check(domains,cert['proof'])
    except (Invalid,KeyError,ValueError,TypeError,IndexError,RecursionError,OverflowError):return False

def load(path):
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d:raise ValueError('duplicate key')
            d[k]=v
        return d
    def bad(x):raise ValueError('nonfinite number')
    return json.loads(Path(path).read_text(),object_pairs_hook=unique,parse_constant=bad)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['verify']);p.add_argument('graph');p.add_argument('certificate');a=p.parse_args()
    try:g=load(a.graph);ok=verify(g['n'],g['edges'],load(a.certificate))
    except (ValueError,KeyError,OSError,RecursionError):ok=False
    print('VERIFIED' if ok else 'REJECTED');raise SystemExit(0 if ok else 1)
