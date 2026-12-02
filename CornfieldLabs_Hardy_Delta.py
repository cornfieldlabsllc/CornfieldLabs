#!/usr/bin/env python3
"""Hardy Delta: independent outcome-preserving coloring certificate checker.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Checks local existential equivalences by labeled enumeration, not solver search.
"""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
from collections import defaultdict

FORMAT = 'coloring-delta-v1'
MAX_WIDTH = 8


def require(condition, message='invalid evidence'):
    if not condition:
        raise ValueError(message)


def load(path):
    def unique(pairs):
        out = {}
        for k, v in pairs:
            require(k not in out, 'duplicate JSON key')
            out[k] = v
        return out
    def bad(value):
        raise ValueError('nonfinite JSON number')
    return json.loads(Path(path).read_text(), object_pairs_hook=unique,
                      parse_constant=bad)


def graph_data(g):
    require(type(g) is dict, 'graph object required')
    n, raw = g['n'], g['edges']
    require(type(n) is int and n >= 0 and type(raw) is list, 'invalid graph')
    edges = set()
    for e in raw:
        require(type(e) is list and len(e) == 2 and
                all(type(v) is int and 0 <= v < n for v in e) and e[0] != e[1],
                'simple graph required')
        edges.add(tuple(sorted(e)))
    edges = sorted(edges)
    sha = hashlib.sha256(json.dumps([n, edges], separators=(',', ':')).encode()).hexdigest()
    return n, edges, sha


def pattern(values):
    """Canonical color equality pattern; invariant under color permutations."""
    seen = {}
    return tuple(seen.setdefault(x, len(seen)) for x in values)


def accepts(factor, assignment):
    scope, allowed = factor
    return pattern(assignment[v] for v in scope) in allowed


def decode_factor(raw, boundary):
    require(type(raw) is list and len(raw) == 2, 'bad factor')
    s, a = raw
    require(type(s) is list and all(type(v) is int and v in boundary for v in s)
            and s == sorted(set(s)), 'bad factor scope')
    require(type(a) is list and len(a) <= 3 ** len(s), 'bad relation')
    allowed = set()
    for p in a:
        require(type(p) is list and len(p) == len(s) and
                all(type(x) is int and 0 <= x < 3 for x in p) and
                tuple(p) == pattern(p), 'noncanonical equality pattern')
        allowed.add(tuple(p))
    require(len(allowed) == len(a), 'duplicate pattern')
    return tuple(s), frozenset(allowed)


def verify_derivation(n, edges, proof, max_width, max_rows):
    """Check a sliced UNSAT derivation using local logical implication.
    Unlike a full elimination trace, this need not retain irrelevant factors.
    Every new factor must be a logical consequence of its listed premises.
    """
    raw=proof['premises']; steps=proof['derivation']
    require(type(raw) is list and len(raw)<=len(edges) and type(steps) is list
            and 0<len(steps)<=n, 'bad derivation dimensions')
    available=set(edges); factors=[]; chosen=set()
    for e in raw:
        require(type(e) is list and len(e)==2 and all(type(v) is int for v in e), 'bad edge premise')
        e=tuple(e)
        require(e in available and e not in chosen, 'edge premise absent or repeated')
        chosen.add(e);factors.append((e,frozenset({(0,1)})))
    rows=0
    for j,step in enumerate(steps):
        require(type(step) is list and len(step)==3, 'bad derivation step')
        u,ids,raw_f=step
        require(type(u) is int and 0<=u<n and type(ids) is list and
                all(type(i) is int and 0<=i<len(factors) for i in ids) and
                len(set(ids))==len(ids), 'invalid premise references')
        prem=[factors[i] for i in ids]
        boundary=sorted({v for s,a in prem for v in s if v!=u})
        w=len(boundary)
        require(w<=max_width and type(raw_f) is list and 0<len(raw_f)<=(1<<w), 'derivation width limit')
        new=[decode_factor(f,set(boundary)) for f in raw_f]
        require(len({s for s,a in new})==len(new),'repeated replacement scope')
        rows+=3**w;require(rows<=max_rows,'verification row budget')
        for x in itertools.product(range(3),repeat=w):
            z=dict(zip(boundary,x))
            if all(accepts(f,z) for f in new):continue
            for c in range(3):
                z[u]=c
                require(not all(accepts(f,z) for f in prem), 'derived factor not implied')
        factors.extend(new)
        if ((),frozenset()) in new:
            require(j==len(steps)-1,'trailing derivation after contradiction')
            return {'verified':True,'verdict':'UNSAT','rows':rows,'steps':j+1,'premises':len(chosen),'mode':'sliced derivation'}
    raise ValueError('derivation does not establish contradiction')


def verify(g, proof, max_width=MAX_WIDTH, max_rows=20_000_000):
    """Returns verified status or rejection; never imports a solving engine.
    max_rows limits labeled boundary rows, not total Python operations.
    """
    try:
        n, edges, sha = graph_data(g)
        require(type(max_width) is int and 0 <= max_width <= MAX_WIDTH)
        require(type(max_rows) is int and max_rows >= 0)
        require(type(proof) is dict and proof.get('format') == FORMAT and
                proof.get('sha256') == sha, 'format or graph digest mismatch')
        verdict = proof.get('verdict')
        if verdict == 'SAT':
            require(set(proof) == {'format','sha256','verdict','colors'})
            c = proof['colors']
            require(type(c) is list and len(c) == n and
                    all(type(x) is int and 0 <= x < 3 for x in c), 'bad colors')
            require(all(c[u] != c[v] for u,v in edges), 'monochromatic edge')
            return {'verified': True, 'verdict': 'SAT', 'rows': 0}
        if verdict=='UNSAT' and set(proof)=={'format','sha256','verdict','premises','derivation'}:
            return verify_derivation(n,edges,proof,max_width,max_rows)
        require(verdict == 'UNSAT' and set(proof) == {'format','sha256','verdict','steps'})
        steps = proof['steps']
        require(type(steps) is list and 0 < len(steps) <= n, 'bad trace length')
        # Index by actual scopes, not by solver's internal identifiers.
        by_scope = defaultdict(set)
        incident = [set() for _ in range(n)]
        live = set(range(n))
        def add(f):
            s,a = f
            if a in by_scope[s]:
                return
            by_scope[s].add(a)
            for v in s:
                incident[v].add(s)
        for e in edges:
            add((e, frozenset({(0,1)})))
        rows = 0
        for j, step in enumerate(steps):
            require(type(step) is list and len(step) == 2, 'bad step')
            u, raw = step
            require(type(u) is int and u in live and type(raw) is list, 'bad eliminated vertex')
            scopes = set(incident[u])
            bucket = [(s,a) for s in scopes for a in by_scope[s]]
            boundary = sorted({v for s in scopes for v in s if v != u})
            w = len(boundary)
            require(w <= max_width and len(raw) <= (1 << w), 'verification width limit')
            rows += 3 ** w
            require(rows <= max_rows, 'verification row budget')
            replacements = [decode_factor(f, set(boundary)) for f in raw]
            require(len({s for s,a in replacements}) == len(replacements), 'repeated replacement scope')
            # All retained constraints entirely contained in the boundary.
            context = []
            for k in range(w+1):
                for s in itertools.combinations(boundary,k):
                    context.extend((s,a) for a in by_scope.get(s,()))
            # Independent labeled enumeration (the solver enumerates only equality patterns).
            for x in itertools.product(range(3), repeat=w):
                z = dict(zip(boundary,x))
                if not all(accepts(f,z) for f in context):
                    continue
                before = False
                for c in range(3):
                    z[u] = c
                    if all(accepts(f,z) for f in bucket):
                        before = True
                        break
                after = all(accepts(f,z) for f in replacements)
                require(before == after, 'non-equivalent existential reduction')
            for s in scopes:
                del by_scope[s]
                for v in s:
                    incident[v].remove(s)
            live.remove(u)
            for f in replacements:
                add(f)
            if frozenset() in by_scope.get((),()):
                require(j == len(steps)-1, 'trailing steps after contradiction')
                return {'verified': True, 'verdict': 'UNSAT', 'rows': rows, 'steps': j+1}
        raise ValueError('trace does not establish contradiction')
    except (ValueError, KeyError, TypeError, IndexError, OverflowError, RecursionError) as exc:
        return {'verified': False, 'reason': str(exc)}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['verify'])
    p.add_argument('graph');p.add_argument('proof')
    p.add_argument('--max-rows', type=int, default=20_000_000)
    a=p.parse_args()
    try:
        v=verify(load(a.graph),load(a.proof),max_rows=a.max_rows)
    except (OSError,ValueError,RecursionError) as e:
        v={'verified':False,'reason':str(e)}
    print(json.dumps(v,indent=2))
    return 0 if v['verified'] else 1

if __name__=='__main__':
    raise SystemExit(main())
