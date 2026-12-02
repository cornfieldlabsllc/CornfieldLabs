#!/usr/bin/env python3
"""CornfieldLabs Coloring Equilibrium | exact bounded separator projection.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

Standard library only. Graph JSON: {"n": N, "edges": [[u,v], ...]}.
Colors are 0,1,2. A fixed width cap makes projection polynomial in input size.
The general algorithm is incomplete; UNKNOWN is not a proof of UNSAT.
"""
import argparse
import hashlib
import itertools
import json
import random
import time
from pathlib import Path

FORMAT = 'coloring-equilibrium-v1'
MAX_WIDTH = 8
COLORS = (0, 1, 2)


def graph(n, edges):
    if type(n) is not int or n < 0 or type(edges) not in (list, tuple, set):
        raise ValueError('invalid graph')
    a = [set() for _ in range(n)]
    for e in edges:
        if type(e) not in (list, tuple) or len(e) != 2:
            raise ValueError('invalid edge')
        u, v = e
        if any(type(x) is not int or not 0 <= x < n for x in (u,v)) or u == v:
            raise ValueError('invalid endpoints')
        a[u].add(v); a[v].add(u)
    es = [(u,v) for u in range(n) for v in sorted(a[u]) if u < v]
    return a, es


def digest(n, es):
    return hashlib.sha256(json.dumps([n, es], separators=(',', ':')).encode()).hexdigest()


def model_ok(n, es, x):
    return (type(x) is list and len(x) == n and
            all(type(c) is int and c in COLORS for c in x) and
            all(x[u] != x[v] for u,v in es))


def repair(a, seed=0, restarts=8):
    """Bounded conflict descent, with plateau escape. Only a model is evidence."""
    n = len(a)
    if not n: return []
    rng = random.Random(seed)
    for trial in range(restarts):
        x = [-1]*n
        # Greedy saturation ordering; randomized tie breaks after first pass.
        while -1 in x:
            u = max((v for v in range(n) if x[v] < 0),
                    key=lambda v: (len({x[w] for w in a[v] if x[w]>=0}), len(a[v]),
                                   rng.random() if trial else -v))
            costs = [sum(x[w]==c for w in a[u]) for c in COLORS]
            best = [c for c in COLORS if costs[c]==min(costs)]
            x[u] = rng.choice(best) if trial else best[0]
        for _ in range(12*n):
            bad = [u for u in range(n) if any(x[u]==x[v] for v in a[u])]
            if not bad: return x
            u = rng.choice(bad)
            costs = [sum(x[v]==c for v in a[u]) for c in COLORS]
            alternatives = [c for c in COLORS if c!=x[u]]
            best = min(costs[c] for c in alternatives)
            x[u] = rng.choice(alternatives if rng.randrange(10)==0 else
                              [c for c in alternatives if costs[c]==best])
    return None


def project(n, es, width):
    """Exact existential elimination with compact integer-indexed factor tables.

    Every new factor stores one witness color per surviving boundary assignment.
    Reverse replay reconstructs a global model without branching.
    """
    a = {u:set() for u in range(n)}
    factors = []  # scope and allowed base-3 row indices
    neq = {3*i+j for i in COLORS for j in COLORS if i!=j}
    for u,v in es:
        a[u].add(v); a[v].add(u); factors.append(((u,v),neq))
    history=[]; order=[]; peak=0; rows=0; max_table=0
    def stats():
        return dict(eliminated=len(order), peak_width=peak, boundary_rows=rows,
                    max_table_entries=max_table)
    while a:
        candidates = [u for u in a if len(a[u])<=width]
        if not candidates:
            return 'UNKNOWN', None, dict(stats(), residual_vertices=len(a),
                                        residual_min_degree=min(map(len,a.values())))
        def score(u):
            ns=sorted(a[u]); return (sum(v not in a[w] for w,v in itertools.combinations(ns,2)),len(ns),u)
        u=min(candidates,key=score); boundary=tuple(sorted(a[u])); peak=max(peak,len(boundary))
        bucket=[f for f in factors if u in f[0]]
        factors=[f for f in factors if u not in f[0]]
        pos={v:i for i,v in enumerate(boundary)}; pos[u]=len(boundary)
        tests=[(tuple(pos[v] for v in scope),allowed) for scope,allowed in bucket]
        witness={}
        for idx, values in enumerate(itertools.product(COLORS,repeat=len(boundary))):
            rows+=1
            for c in COLORS:
                full=values+(c,)
                valid=True
                for locations, allowed in tests:
                    key=0
                    for j in locations: key=3*key+full[j]
                    if key not in allowed: valid=False; break
                if valid: witness[idx]=c; break
        order.append(u); max_table=max(max_table,len(witness))
        if not witness: return 'UNSAT',order,stats()
        history.append((u,boundary,witness))
        if boundary and len(witness)!=3**len(boundary):
            factors.append((boundary,set(witness)))
        # Conservative fill graph, even if the projected relation is universal.
        for v in boundary: a[v].remove(u); a[v].update(set(boundary)-{v})
        del a[u]
    x=[-1]*n
    for u,boundary,witness in reversed(history):
        key=0
        for v in boundary: key=3*key+x[v]
        x[u]=witness[key]
    return 'SAT',x,stats()


def replay_unsat(n, es, order, proof=None):
    """Separate tuple-relation replay, not solver search or its table code.
    A supplied elimination order is accepted only if an exact projection is empty.
    """
    if (type(order) is not list or not 1<=len(order)<=n or
        any(type(u) is not int or not 0<=u<n for u in order) or len(set(order))!=len(order)):
        return False
    relations=[((u,v),{(i,j) for i in COLORS for j in COLORS if i!=j}) for u,v in es]
    for step,u in enumerate(order):
        bucket=[f for f in relations if u in f[0]]
        relations=[f for f in relations if u not in f[0]]
        scope=tuple(sorted({v for vs,_ in bucket for v in vs if v!=u}))
        if len(scope)>MAX_WIDTH: return False
        allowed=set()
        for values in itertools.product(COLORS,repeat=len(scope)):
            assignment=dict(zip(scope,values))
            for c in COLORS:
                assignment[u]=c
                if all(tuple(assignment[v] for v in vs) in rows for vs,rows in bucket):
                    allowed.add(values); break
        if proof is not None:
            for values in itertools.product(COLORS,repeat=len(scope)):
                if values not in allowed:
                    proof.append([-3*v-c-1 for v,c in zip(scope,values)])
        if not allowed:
            if proof is not None:
                for length in range(len(scope)-1,-1,-1):
                    for values in itertools.product(COLORS,repeat=length):
                        proof.append([-3*v-c-1 for v,c in zip(scope,values)])
            return step==len(order)-1
        if scope and len(allowed)!=3**len(scope): relations.append((scope,allowed))
    return False


def verify(n, edges, cert):
    try:
        _,es=graph(n,edges)
        if type(cert) is not dict or cert.get('format')!=FORMAT or cert.get('sha256')!=digest(n,es): return False
        if cert.get('verdict')=='SAT':
            return set(cert)=={'format','sha256','verdict','colors'} and model_ok(n,es,cert['colors'])
        if cert.get('verdict')=='UNSAT':
            return set(cert)=={'format','sha256','verdict','order'} and replay_unsat(n,es,cert['order'])
        return False
    except (TypeError,ValueError,KeyError,IndexError): return False


def solve(n, edges, width=6, seed=0, use_repair=True):
    if type(width) is not int or not 0<=width<=MAX_WIDTH: raise ValueError('width must be 0..8')
    a,es=graph(n,edges); base=dict(format=FORMAT,sha256=digest(n,es))
    if use_repair:
        x=repair(a,seed)
        if x is not None:
            assert model_ok(n,es,x)
            return dict(base,verdict='SAT',colors=x),dict(route='bounded_repair')
    verdict,witness,stats=project(n,es,width); stats['route']='exact_projection'
    if verdict=='UNKNOWN': return None,stats
    cert=dict(base,verdict=verdict,**({'colors':witness} if verdict=='SAT' else {'order':witness}))
    # Solver returns candidate; CLI and audit independently verify it.
    return cert,stats


def solve_portfolio(n, edges, width=8, seed=0):
    """Optional integration with existing Monotone and Pair Closure modules."""
    import CornfieldLabs_Coloring_Monotone as M
    import CornfieldLabs_Coloring_PairClosure as P
    _,es=graph(n,edges)
    for module, name in ((M,'monotone'),(P,'pair_closure')):
        r=module.solve(n,es)
        if r is not None:
            if not module.verify(n,es,r): raise RuntimeError('prior route failed verification')
            return r,dict(route=name)
    return solve(n,es,width,seed)


def verify_portfolio(n, edges, cert):
    if type(cert) is not dict: return False
    if cert.get('format')==FORMAT: return verify(n,edges,cert)
    if cert.get('format')=='coloring-monotone-v1':
        import CornfieldLabs_Coloring_Monotone as M
        return M.verify(n,edges,cert)
    if cert.get('format')=='coloring-pair-rup-v1':
        import CornfieldLabs_Coloring_PairClosure as P
        return P.verify(n,edges,cert)
    return False


def export_rup(n, edges, cert):
    """Translate into the canonical one-hot graph CNF and Hardy evidence.
    Each forbidden tuple is RUP: its assumptions rule out all three colors
    of the eliminated vertex using earlier factor clauses. An empty relation
    is closed by eliminating its remaining coordinates in reverse order.
    """
    _,es=graph(n,edges)
    if not verify(n,edges,cert): raise ValueError('invalid graph certificate')
    cs=[]
    for u in range(n):
        row=[3*u+c+1 for c in COLORS]; cs.append(row)
        cs.extend([-a,-b] for a,b in itertools.combinations(row,2))
    for u,v in es: cs.extend([-3*u-c-1,-3*v-c-1] for c in COLORS)
    if cert['verdict']=='SAT':
        ev={'verdict':'SAT','model':[int(c==x) for x in cert['colors'] for c in COLORS]}
    else:
        proof=[]
        if not replay_unsat(n,es,cert['order'],proof): raise ValueError('invalid proof')
        ev={'verdict':'UNSAT','format':'rup-v1','proof':proof}
    return cs,ev


def load(path):
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('duplicate JSON key')
            d[k]=v
        return d
    return json.loads(Path(path).read_text(),object_pairs_hook=unique)


def main():
    p=argparse.ArgumentParser(description=__doc__); s=p.add_subparsers(dest='cmd',required=True)
    q=s.add_parser('solve'); q.add_argument('graph'); q.add_argument('certificate'); q.add_argument('--width',type=int,default=6); q.add_argument('--seed',type=int,default=0); q.add_argument('--exact-only',action='store_true'); q.add_argument('--portfolio',action='store_true')
    q=s.add_parser('verify'); q.add_argument('graph'); q.add_argument('certificate'); q.add_argument('--portfolio',action='store_true')
    q=s.add_parser('export-rup'); q.add_argument('graph'); q.add_argument('certificate'); q.add_argument('prefix')
    args=p.parse_args(); g=load(args.graph); n,e=g['n'],g['edges']
    if args.cmd=='export-rup':
        import CornfieldLabs_Hardy as H
        cs,ev=export_rup(n,e,load(args.certificate))
        if not H.check_portable(cs,3*n,ev): raise RuntimeError('Hardy rejected evidence')
        Path(args.prefix+'.cnf').write_text(f'p cnf {3*n} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs))
        Path(args.prefix+'.json').write_text(json.dumps(ev,indent=2)+'\n')
        print('HARDY VERIFIED',ev['verdict']); return 0
    if args.cmd=='verify':
        ok=(verify_portfolio if args.portfolio else verify)(n,e,load(args.certificate)); print('VERIFIED' if ok else 'REJECTED'); return 0 if ok else 1
    if args.portfolio and args.exact_only: p.error('--portfolio and --exact-only are mutually exclusive')
    t=time.perf_counter(); cert,stats=(solve_portfolio(n,e,args.width,args.seed) if args.portfolio else solve(n,e,args.width,args.seed,not args.exact_only)); elapsed=time.perf_counter()-t
    if cert is None:
        print(json.dumps(dict(verdict='UNKNOWN',stats=stats,seconds=elapsed),indent=2)); return 2
    t=time.perf_counter(); ok=(verify_portfolio if args.portfolio else verify)(n,e,cert); verification=time.perf_counter()-t
    if not ok: raise RuntimeError('candidate evidence rejected')
    Path(args.certificate).write_text(json.dumps(cert,indent=2)+'\n')
    print(json.dumps(dict(verdict=cert['verdict'],verified=ok,stats=stats,solve_seconds=elapsed,verify_seconds=verification),indent=2)); return 0


if __name__=='__main__': raise SystemExit(main())
