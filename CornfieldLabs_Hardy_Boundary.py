#!/usr/bin/env python3
"""Hardy Boundary | independent checker of coloring-equilibrium-x-v1.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Does not import the solver or discover an elimination order. It checks supplied
retraction, ordered diagram nodes and local Boolean/cofactor identities.
"""
import argparse
import hashlib
import json
from pathlib import Path

FORMAT='coloring-equilibrium-x-v1'

class Invalid(Exception):pass

def require(x):
    if not x:raise Invalid('invalid premise')


def verify(n,edges,cert):
    try:
        require(type(n) is int and n>=0 and type(edges) in (tuple,list))
        es=set()
        for e in edges:
            require(type(e) in (tuple,list) and len(e)==2)
            a,b=e;require(all(type(v) is int and 0<=v<n for v in e) and a!=b)
            es.add(tuple(sorted((a,b))))
        sha=hashlib.sha256(json.dumps([n,sorted(es)],separators=(',',':')).encode()).hexdigest()
        require(type(cert) is dict and cert.get('format')==FORMAT and cert.get('sha256')==sha)
        if cert.get('verdict')=='SAT':
            require(set(cert)=={'format','sha256','verdict','colors'})
            x=cert['colors'];require(type(x) is list and len(x)==n)
            require(all(type(c) is int and 0<=c<3 for c in x))
            return all(x[u]!=x[v] for u,v in es)
        require(cert.get('verdict')=='UNSAT' and set(cert)=={'format','sha256','verdict','representatives','mapping','nodes','trace'})
        reps,mp=cert['representatives'],cert['mapping'];require(type(reps) is list and type(mp) is list)
        q=len(reps);require(1<=q<=n and len(mp)==n)
        require(all(type(v) is int and 0<=v<n for v in reps) and len(set(reps))==q)
        require(all(type(v) is int and 0<=v<q for v in mp))
        require(all(mp[v]==i for i,v in enumerate(reps)))
        qe={tuple(sorted((mp[u],mp[v]))) for u,v in es}
        # Retraction: every source edge maps to an edge, and representative
        # vertices realize all quotient edges in the source graph.
        require(all(u!=v and tuple(sorted((reps[u],reps[v]))) in es for u,v in qe))
        raw=cert['nodes'];require(type(raw) is list)
        nodes=[None,None];sup=[0,0];unique={}
        def level(a):return nodes[a][0] if a>1 else q
        for row in raw:
            require(type(row) is list and len(row)==4 and all(type(i) is int for i in row))
            v,a,b,c=row;require(0<=v<q and all(0<=i<len(nodes) for i in (a,b,c)))
            require(not a==b==c and all(level(i)>v for i in (a,b,c)))
            key=tuple(row);require(key not in unique);unique[key]=len(nodes);nodes.append(key)
            sup.append((1<<v)|sup[a]|sup[b]|sup[c])
        def ref(a):return type(a) is int and 0<=a<len(nodes)
        def cof(a,v,c):return nodes[a][1+c] if a>1 and level(a)==v else a
        # Validate equality of functions by local Shannon expansion, using the
        # supplied result diagram. Never construct an AND/OR result diagram.
        checked=set()
        def binary(op,a,b,r):
            require(all(ref(i) for i in (a,b,r)))
            if a>b:a,b=b,a
            if a==b:require(r==a);return
            if a<=1:
                expected=(0 if a==0 else b) if op=='and' else (b if a==0 else 1)
                require(r==expected);return
            key=(op,a,b,r)
            if key in checked:return
            v=min(level(a),level(b),level(r))
            for c in range(3):binary(op,cof(a,v,c),cof(b,v,c),cof(r,v,c))
            checked.add(key)
        restrictions=set()
        def restricted(a,u,c,r):
            require(ref(a) and ref(r))
            if not sup[a]&(1<<u):require(a==r);return
            v=level(a)
            if v==u:require(r==cof(a,u,c));return
            require(level(r)>=v)
            key=(a,u,c,r)
            if key in restrictions:return
            for k in range(3):restricted(cof(a,v,k),u,c,cof(r,v,k))
            restrictions.add(key)
        # Build the required edge roots by lookup, not by trusting a supplied list.
        factors=set()
        for u,v in sorted(qe):
            ch=tuple(unique[(v,)+tuple(int(i!=j) for j in range(3))] for i in range(3))
            factors.add(unique[(u,)+ch])
        trace=cert['trace'];require(type(trace) is list and 1<=len(trace)<=q)
        seen=set()
        for step,row in enumerate(trace):
            require(type(row) is list and len(row)==5)
            u,merges,cs,mid,new=row
            require(type(u) is int and 0<=u<q and u not in seen);seen.add(u)
            bucket=sorted(r for r in factors if sup[r]&(1<<u));require(bool(bucket))
            require(type(merges) is list and len(merges)==len(bucket) and all(ref(r) for r in merges))
            require(type(cs) is list and len(cs)==3 and all(ref(r) for r in cs) and ref(mid) and ref(new))
            r=1
            for f,z in zip(bucket,merges):binary('and',r,f,z);r=z
            for c,z in enumerate(cs):restricted(r,u,c,z)
            binary('or',cs[0],cs[1],mid);binary('or',mid,cs[2],new)
            factors.difference_update(bucket)
            if new==0:return step==len(trace)-1
            require(not sup[new]&(1<<u))
            if new!=1:factors.add(new)
        return False
    except (Invalid,KeyError,TypeError,ValueError,IndexError,RecursionError,OverflowError):
        return False


def load(path):
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d:raise ValueError('duplicate JSON key')
            d[k]=v
        return d
    def bad(x):raise ValueError('nonfinite number')
    return json.loads(Path(path).read_text(),object_pairs_hook=unique,parse_constant=bad)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['verify']);p.add_argument('graph');p.add_argument('certificate');args=p.parse_args()
    try:
        g=load(args.graph);ok=verify(g['n'],g['edges'],load(args.certificate))
    except (ValueError,KeyError,OSError,RecursionError):ok=False
    print('VERIFIED' if ok else 'REJECTED');raise SystemExit(0 if ok else 1)
