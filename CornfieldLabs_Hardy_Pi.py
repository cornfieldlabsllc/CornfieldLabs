#!/usr/bin/env python3
"""Hardy Pi: check graph-coloring models and essential obstruction certificates.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
No solver imports. Explicit proof-tree replay, not a search oracle.
"""
import argparse, hashlib, json
from pathlib import Path
FORMAT='coloring-pi-v1'

def require(ok,msg='invalid evidence'):
    if not ok: raise ValueError(msg)

def load(path):
    def unique(pairs):
        d={}
        for k,v in pairs:
            require(k not in d,'duplicate key');d[k]=v
        return d
    def bad(x): raise ValueError('nonfinite JSON')
    return json.loads(Path(path).read_text(),object_pairs_hook=unique,parse_constant=bad)

def graph_data(g):
    n=g['n']; raw=g['edges']; require(type(n) is int and n>=0 and type(raw) is list,'invalid graph')
    e=set()
    for pair in raw:
        require(type(pair) is list and len(pair)==2 and all(type(x) is int and 0<=x<n for x in pair) and pair[0]!=pair[1],'invalid edge')
        e.add(tuple(sorted(pair)))
    e=sorted(e)
    sha=hashlib.sha256(json.dumps([n,e],separators=(',',':')).encode()).hexdigest()
    return n,e,sha

def verify(g,p,max_nodes=200000):
    try:
        n,e,sha=graph_data(g); E=set(e)
        require(type(p) is dict and p.get('format')==FORMAT and p.get('sha256')==sha,'format/digest mismatch')
        if p.get('verdict')=='SAT':
            c=p['colors'];require(type(c) is list and len(c)==n and all(type(x) is int and 0<=x<3 for x in c),'invalid coloring')
            require(all(c[u]!=c[v] for u,v in e),'monochromatic edge')
            return dict(verified=True,verdict='SAT',format=FORMAT)
        require(p.get('verdict')=='UNSAT','unknown verdict')
        rule=p['rule']; nodes=0; minimal=False
        if rule=='odd-wheel':
            h=p['hub'];r=p['rim'];require(type(h) is int and 0<=h<n and type(r) is list and len(r)>=3 and len(r)%2==1,'invalid wheel')
            require(all(type(v) is int and 0<=v<n and v!=h for v in r) and len(set(r))==len(r),'invalid rim')
            core={tuple(sorted((h,v))) for v in r}|{tuple(sorted((v,r[(i+1)%len(r)]))) for i,v in enumerate(r)}
            require(core<=E,'missing wheel edge')
        elif rule=='tree':
            raw=p['core'];require(type(raw) is list and len(raw)>0,'empty core');core=set()
            for pair in raw:
                require(type(pair) is list and len(pair)==2 and all(type(v) is int for v in pair),'invalid core edge')
                uv=tuple(pair);require(uv in E and uv not in core,'absent/repeated core edge');core.add(uv)
            vs=sorted({v for uv in core for v in uv}); adj={v:set() for v in vs}
            for u,v in core:adj[u].add(v);adj[v].add(u)
            assigned={}
            def replay(t):
                nonlocal nodes
                nodes+=1;require(nodes<=max_nodes,'proof node limit')
                require(type(t) is list and len(t)==2,'bad proof node');v,children=t
                require(type(v) is int and v in adj and v not in assigned and type(children) is list,'bad branch vertex')
                allowed=sorted(set(range(3))-{assigned[u] for u in adj[v] if u in assigned})
                require(len(children)==len(allowed),'incomplete case split')
                for color,child in zip(allowed,children):
                    assigned[v]=color;replay(child);del assigned[v]
            replay(p['tree'])
            if 'deletion_models' in p:
                models=p['deletion_models'];ordered=sorted(core)
                require(type(models) is list and len(models)==len(ordered),'incomplete deletion witnesses')
                for removed,c in zip(ordered,models):
                    require(type(c) is list and len(c)==len(vs) and all(type(x) is int and 0<=x<3 for x in c),'bad deletion model')
                    z=dict(zip(vs,c));require(all(z[u]!=z[v] for u,v in ordered if (u,v)!=removed),'invalid deletion witness')
                minimal=True
        else:raise ValueError('unknown rule')
        return dict(verified=True,verdict='UNSAT',format=FORMAT,rule=rule,core_edges=len(core),proof_nodes=nodes,edge_minimal=minimal)
    except (ValueError,TypeError,KeyError,IndexError,RecursionError,OverflowError) as exc:
        return dict(verified=False,reason=str(exc))

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('command',choices=['verify']);a.add_argument('graph');a.add_argument('proof');x=a.parse_args()
    try:r=verify(load(x.graph),load(x.proof))
    except (ValueError,OSError,RecursionError) as exc:r=dict(verified=False,reason=str(exc))
    print(json.dumps(r,indent=2));return 0 if r['verified'] else 2
if __name__=='__main__':raise SystemExit(main())
