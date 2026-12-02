#!/usr/bin/env python3
'''CornfieldLabs Coloring Closure | certified polynomial 3-color preprocessing.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Graph mode is standalone. CNF mode uses existing Coloring and Hardy Coloring.
Never declares UNKNOWN to be UNSAT. No general polynomial completeness claim.
'''
import argparse, hashlib, itertools, json, random, time
from pathlib import Path

FORMAT='coloring-equality-v1'

def adjacency(n, edges):
    if type(n) is not int or n<0: raise ValueError('bad vertex count')
    a={i:set() for i in range(n)}
    for e in edges:
        if not isinstance(e,(list,tuple)) or len(e)!=2: raise ValueError('bad edge')
        u,v=e
        if type(u) is not int or type(v) is not int or u not in a or v not in a or u==v: raise ValueError('bad endpoints')
        a[u].add(v);a[v].add(u)
    return a

def graph_digest(a):
    return hashlib.sha256(json.dumps([len(a),[[u,v] for u in sorted(a) for v in sorted(a[u]) if u<v]],separators=(',',':')).encode()).hexdigest()

def contract(a,u,v):
    # Valid only for nonadjacent vertices with certified equal colors.
    ns=a[u]|a[v]
    for w in ns:
        a[w].discard(v);a[w].add(u)
    a[u]=ns;del a[v]

def verify_graph(n,edges,record):
    '''Replay only supplied premises, not the search heuristic.'''
    try:
        a=adjacency(n,edges)
        if type(record) is not dict or record.get('format')!=FORMAT or record.get('sha256')!=graph_digest(a): return False
        if record.get('verdict')=='SAT':
            x=record['colors']
            return set(record)=={'format','sha256','verdict','colors'} and type(x) is list and len(x)==n and all(type(c) is int and 0<=c<3 for c in x) and all(x[u]!=x[v] for u in a for v in a[u])
        if record.get('verdict')!='UNSAT' or set(record)!={'format','sha256','verdict','merges','clique'}: return False
        steps=record['merges']
        if type(steps) is not list or len(steps)>n: return False
        for s in steps:
            if type(s) is not list or len(s)!=4 or any(type(z) is not int or z not in a for z in s) or len(set(s))!=4: return False
            u,v,b,c=s
            if v in a[u] or c not in a[b] or not {b,c}<=a[u]&a[v]: return False
            contract(a,u,v)
        q=record['clique']
        return type(q) is list and len(q)==4 and all(type(v) is int and v in a for v in q) and len(set(q))==4 and all(v in a[u] for u,v in itertools.combinations(q,2))
    except (ValueError,TypeError,KeyError,IndexError): return False

def solve_graph(n,edges):
    a=adjacency(n,edges); h=graph_digest(a); merges=[]; blocks={u:{u} for u in a}
    base={'format':FORMAT,'sha256':h}
    # At most n-1 contractions. At each pass inspect common-neighbor edges.
    while True:
        step=None
        for u,v in itertools.combinations(sorted(a),2):
            common=a[u]&a[v]
            witness=None
            for b in sorted(common):
                w=common&a[b]
                if w: witness=(b,min(w));break
            if witness is None: continue
            b,c=witness
            if v in a[u]:
                return dict(base,verdict='UNSAT',merges=merges,clique=[u,v,b,c])
            step=[u,v,b,c];break
        if step is None: break
        u,v,_,_=step; merges.append(step);contract(a,u,v);blocks[u]|=blocks.pop(v)
    # Polynomial constructive route: peel degree <=2, then try one greedy
    # DSATUR pass on the remaining core. No recursive search.
    core={u:set(ns) for u,ns in a.items()}; removed=[]
    while core:
        u=min(core,key=lambda v:(len(core[v]),v))
        if len(core[u])>2: break
        ns=core.pop(u);removed.append((u,ns))
        for v in ns: core[v].remove(u)
    colors={}
    while len(colors)<len(core):
        u=max((v for v in core if v not in colors),key=lambda v:(len({colors[w] for w in core[v] if w in colors}),len(core[v]),-v))
        free=set(range(3))-{colors[w] for w in core[u] if w in colors}
        if not free: return None
        colors[u]=min(free)
    for u,ns in reversed(removed): colors[u]=min(set(range(3))-{colors[v] for v in ns})
    x=[-1]*n
    for u,vs in blocks.items():
        for v in vs: x[v]=colors[u]
    return dict(base,verdict='SAT',colors=x)

def solve_cnf(cs,n):
    import CornfieldLabs_Coloring as C
    import CornfieldLabs_Hardy_Coloring as H
    db=H.clean(cs,n);groups,adj=C.recognize(db)
    if not groups or len(groups[0])!=3: return None
    edges=[[u,v] for u in range(len(adj)) for v in sorted(adj[u]) if u<v]
    r=solve_graph(len(groups),edges)
    if r is None: return None
    if r['verdict']=='SAT':
        x=[0]*n
        for u,c in enumerate(r['colors']): x[groups[u][c]-1]=1
        ev={'verdict':'SAT','model':x}
    else: ev={'verdict':'UNSAT','groups':groups,'edges':edges,'graph_proof':r}
    cert={'format':FORMAT,'problem_sha256':H.digest(db,n),'evidence':ev}
    return cert if verify_cnf(cs,n,cert) else None

def verify_cnf(cs,n,cert):
    import CornfieldLabs_Hardy_Coloring as H
    try:
        db=H.clean(cs,n)
        if type(cert) is not dict or set(cert)!={'format','problem_sha256','evidence'} or cert['format']!=FORMAT or cert['problem_sha256']!=H.digest(db,n): return False
        ev=cert['evidence']
        if ev['verdict']=='SAT':
            return H.verify(cs,n,{'version':H.VERSION,'problem_sha256':H.digest(db,n),'verdict':'SAT','evidence':ev})['verified']
        if ev['verdict']!='UNSAT' or set(ev)!={'verdict','groups','edges','graph_proof'}: return False
        groups=ev['groups'];edges=ev['edges'];used=set()
        if type(groups) is not list or not groups or type(edges) is not list: return False
        for g in groups:
            if type(g) is not list or len(g)!=3 or any(type(v) is not int or not 1<=v<=n for v in g) or len(set(g))!=3 or used.intersection(g) or tuple(sorted(g)) not in db: return False
            used.update(g)
        a=adjacency(len(groups),edges)
        for u in a:
            for v in a[u]:
                if any(tuple(sorted((-x,-y))) not in db for x,y in zip(groups[u],groups[v])): return False
        return ev['graph_proof'].get('verdict')=='UNSAT' and verify_graph(len(groups),edges,ev['graph_proof'])
    except (ValueError,TypeError,KeyError,IndexError,AttributeError): return False

def spindle():
    return 7,[(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)]

def oracle(n,edges):
    a=adjacency(n,edges);order=sorted(a,key=lambda u:-len(a[u]));x={}
    def rec(i):
        if i==n:return True
        u=order[i]
        for c in range(3):
            if any(x.get(v)==c for v in a[u]):continue
            x[u]=c
            if rec(i+1):return True
            del x[u]
        return False
    return rec(0)

def selftest():
    import copy
    from collections import Counter
    rng=random.Random(20261201);counts=Counter();failure=None
    def test(n,e,kind):
        nonlocal failure
        r=solve_graph(n,e); truth=oracle(n,e)
        if r is not None:
            assert verify_graph(n,e,r) and (r['verdict']=='SAT')==truth,(n,e,r)
            counts[kind+'_'+r['verdict']]+=1
        else:
            counts[kind+'_UNKNOWN_'+('SAT' if truth else 'UNSAT')]+=1
            if not truth and failure is None:failure={'n':n,'edges':e}
    for n in range(1,6):
        all_e=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(all_e)):test(n,[e for j,e in enumerate(all_e) if mask>>j&1],'exhaustive')
    for i in range(1500):
        n=rng.randint(6,14); p=rng.uniform(.18,.65);test(n,[e for e in itertools.combinations(range(n),2) if rng.random()<p],'random')
    n,e=spindle();r=solve_graph(n,e);assert r['verdict']=='UNSAT' and verify_graph(n,e,r)
    bad=copy.deepcopy(r);bad['merges'][0][2]=bad['merges'][0][0];assert not verify_graph(n,e,bad)
    print(json.dumps({'counts':dict(counts),'spindle':r,'unresolved_unsat':failure,'incorrect_decisions':0},indent=2))

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd')
    for name in ('solve','verify','solve-cnf','verify-cnf'):
        q=s.add_parser(name);q.add_argument('input');q.add_argument('certificate')
    s.add_parser('selftest');a=p.parse_args()
    if a.cmd in (None,'selftest'):selftest();return 0
    if a.cmd.endswith('cnf'):
        import CornfieldLabs_Hardy_Coloring as H
        cs,n=H.read_cnf(a.input)
        if a.cmd=='verify-cnf':ok=verify_cnf(cs,n,H.load(a.certificate));print('VERIFIED' if ok else 'REJECTED');return 0 if ok else 1
        r=solve_cnf(cs,n)
    else:
        g=json.loads(Path(a.input).read_text());n,e=g['n'],g['edges']
        if a.cmd=='verify':ok=verify_graph(n,e,json.loads(Path(a.certificate).read_text()));print('VERIFIED' if ok else 'REJECTED');return 0 if ok else 1
        r=solve_graph(n,e)
        if r is not None:assert verify_graph(n,e,r)
    if r is None:print('UNKNOWN');return 2
    Path(a.certificate).write_text(json.dumps(r,indent=2)+'\n');print('VERIFIED',r.get('verdict',r.get('evidence',{}).get('verdict')));return 0

if __name__=='__main__':raise SystemExit(main())
