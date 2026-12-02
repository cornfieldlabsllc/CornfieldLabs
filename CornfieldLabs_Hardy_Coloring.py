#!/usr/bin/env python3
'''HARDY COLORING | Independent CNF graph-obstruction verifier.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
No solver imports. Checks coloring-v1 or a complete SAT assignment.
'''
import argparse
import hashlib
import itertools
import json
from pathlib import Path

VERSION = 'hardy-coloring-1.0.0'
FORMAT = 'coloring-v1'


def read_cnf(path):
    n = m = None
    cs, row = [], []
    with open(path, encoding='utf-8') as f:
        for line in f:
            t = line.split()
            if not t or t[0] == 'c': continue
            if t[0] == 'p':
                if n is not None or len(t) != 4 or t[1] != 'cnf':
                    raise ValueError('invalid header')
                n, m = map(int, t[2:])
                if min(n,m) < 0: raise ValueError('negative header')
                continue
            if n is None: raise ValueError('missing header')
            for s in t:
                v = int(s)
                if abs(v) > n: raise ValueError('literal out of bounds')
                if v: row.append(v)
                else:
                    cs.append(row); row = []
                    if len(cs) > m: raise ValueError('too many clauses')
    if n is None or row or len(cs) != m: raise ValueError('incomplete CNF')
    return cs, n


def clean(cs,n):
    if type(n) is not int or n < 0: raise ValueError('invalid variable count')
    db = set()
    for c in cs:
        if any(type(x) is not int or not 1 <= abs(x) <= n for x in c):
            raise ValueError('invalid literal')
        s = set(c)
        if not any(-x in s for x in s): db.add(tuple(sorted(s)))
    return db


def compact(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()


def digest(db,n):
    return hashlib.sha256(compact([n,sorted(db)])).hexdigest()


def load(path):
    def unique(pairs):
        d = {}
        for k,v in pairs:
            if k in d: raise ValueError('duplicate JSON key')
            d[k] = v
        return d
    def invalid(s): raise ValueError('invalid constant')
    with open(path,'rb') as f: raw=f.read(16*1024*1024+1)
    if len(raw)>16*1024*1024: raise ValueError('certificate byte limit')
    return json.loads(raw,object_pairs_hook=unique,parse_constant=invalid)


def lower_bound(proof, adj, depth=0):
    """Return (proven chromatic lower bound, vertex support).
    All graph premises come from the independently reconstructed graph.
    """
    if depth > 48 or type(proof) is not dict: raise ValueError('proof depth or type')
    def vertices(xs, minimum=1):
        if (type(xs) is not list or len(xs)<minimum or
                any(type(v) is not int or not 0<=v<len(adj) for v in xs) or
                len(set(xs))!=len(xs)):
            raise ValueError('invalid vertex list')
        return set(xs)
    def edge(a,b):
        if b not in adj[a]: raise ValueError('missing graph edge')
    kind=proof.get('rule')
    if kind in ('clique','odd-cycle'):
        if set(proof)!={'rule','vertices'}: raise ValueError('invalid leaf fields')
        vs=proof['vertices']; s=vertices(vs,3 if kind=='odd-cycle' else 1)
        if kind=='clique':
            for a,b in itertools.combinations(vs,2): edge(a,b)
            return len(vs),s
        if len(vs)%2!=1: raise ValueError('cycle must be odd')
        for a,b in zip(vs,vs[1:]+vs[:1]): edge(a,b)
        return 3,s
    if kind=='join':
        if set(proof)!={'rule','parts'} or type(proof['parts']) is not list or len(proof['parts'])<2:
            raise ValueError('invalid join')
        used=set(); total=0
        for part in proof['parts']:
            q,s=lower_bound(part,adj,depth+1)
            if s&used: raise ValueError('overlapping join supports')
            for a in s:
                if not used<=adj[a]: raise ValueError('missing join edges')
            used.update(s); total+=q
        return total,used
    if kind=='mycielski':
        if set(proof)!={'rule','base','pairs','apex'}: raise ValueError('invalid Mycielski fields')
        q,s=lower_bound(proof['base'],adj,depth+1)
        if q<2: raise ValueError('Mycielski base bound must be at least two')
        pairs=proof['pairs']; w=proof['apex']; vertices([w])
        if type(pairs) is not list or any(type(p) is not list or len(p)!=2 for p in pairs):
            raise ValueError('invalid shadow map')
        aa=[p[0] for p in pairs]; bb=[p[1] for p in pairs]
        if vertices(aa)!=s or vertices(bb)&s or w in s or w in bb:
            raise ValueError('invalid Mycielski partition')
        shadow=dict(pairs)
        for a in s:
            edge(w,shadow[a])
            for b in adj[a]&s:
                edge(shadow[a],b)
        return q+1,s|set(bb)|{w}
    raise ValueError('unsupported proof rule')


def verify(cs,n,record):
    try:
        db=clean(cs,n)
        if type(record) is not dict or set(record)!={'version','problem_sha256','verdict','evidence'}:
            raise ValueError('invalid envelope')
        if record['version']!=VERSION or record['problem_sha256']!=digest(db,n):
            raise ValueError('input binding mismatch')
        ev=record['evidence']
        if type(ev) is not dict or ev.get('verdict')!=record['verdict']:
            raise ValueError('verdict mismatch')
        if ev['verdict']=='SAT':
            if set(ev)!={'verdict','model'}: raise ValueError('invalid SAT fields')
            x=ev['model']
            if type(x) is not list or len(x)!=n or any(type(v) is not int or v not in (0,1) for v in x):
                raise ValueError('invalid assignment')
            if not all(any(x[abs(l)-1]==int(l>0) for l in c) for c in db):
                raise ValueError('assignment fails a clause')
            return dict(verified=True,verdict='SAT',format='model')
        if ev['verdict']!='UNSAT' or ev.get('format')!=FORMAT or set(ev)!={'verdict','format','groups','edges','proof'}:
            raise ValueError('unsupported evidence')
        groups=ev['groups']; edges=ev['edges']
        if type(groups) is not list or not groups or type(groups[0]) is not list or not groups[0]:
            raise ValueError('invalid groups')
        k=len(groups[0]); used=set()
        for g in groups:
            if (type(g) is not list or len(g)!=k or any(type(v) is not int or not 1<=v<=n for v in g)
                    or len(set(g))!=k or used.intersection(g) or tuple(sorted(g)) not in db):
                raise ValueError('missing or invalid choice group')
            used.update(g)
        if type(edges) is not list: raise ValueError('invalid edge list')
        adj=[set() for _ in groups]
        for e in edges:
            if type(e) is not list or len(e)!=2 or any(type(v) is not int or not 0<=v<len(groups) for v in e):
                raise ValueError('invalid edge')
            a,b=e
            if a==b or b in adj[a]: raise ValueError('self or duplicate edge')
            if any(tuple(sorted((-x,-y))) not in db for x,y in zip(groups[a],groups[b])):
                raise ValueError('missing same-color exclusion')
            adj[a].add(b); adj[b].add(a)
        bound,s=lower_bound(ev['proof'],adj)
        if bound<=k: raise ValueError('lower bound does not exceed palette')
        return dict(verified=True,verdict='UNSAT',format=FORMAT,lower_bound=bound,colors=k,support=len(s))
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,RecursionError,OverflowError) as e:
        return dict(verified=False,reason=str(e))


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['verify']);p.add_argument('cnf');p.add_argument('certificate');a=p.parse_args()
    try:
        cs,n=read_cnf(a.cnf); r=verify(cs,n,load(a.certificate))
    except (OSError,ValueError,RecursionError) as e: r=dict(verified=False,reason=str(e))
    print(json.dumps(r,indent=2));return 0 if r['verified'] else 1

if __name__=='__main__': raise SystemExit(main())
