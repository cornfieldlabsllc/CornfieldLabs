#!/usr/bin/env python3
"""Hardy Sigma | Fixed-interface collective traversal certificate verifier.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
No solver imports. Bounds refer ONLY to single-vertex moves with the given
boundary fixed. A verified upper path also proves ordinary graph colorability.
"""
import argparse
import hashlib
import json
from pathlib import Path

FORMAT = 'coloring-sigma-v1'


def load(path):
    def unique(pairs):
        d = {}
        for k, v in pairs:
            if k in d: raise ValueError('duplicate key')
            d[k] = v
        return d
    def bad(v): raise ValueError('nonfinite JSON')
    return json.loads(Path(path).read_text(), object_pairs_hook=unique, parse_constant=bad)


def digest(n, edges, initial, boundary):
    return hashlib.sha256(json.dumps([n, edges, initial, boundary], separators=(',', ':')).encode()).hexdigest()


def normalize(g):
    n, x, edges, boundary = (g[k] for k in ('n','initial','edges','boundary'))
    if type(n) is not int or n < 0 or type(x) is not list or len(x) != n or any(type(c) is not int or not 0 <= c < 3 for c in x): raise ValueError('invalid coloring')
    if type(boundary) is not list or any(type(u) is not int or not 0 <= u < n for u in boundary) or len(set(boundary)) != len(boundary): raise ValueError('invalid boundary')
    if type(edges) is not list: raise ValueError('invalid edges')
    es = set(); adj = [set() for _ in range(n)]
    for a in edges:
        if type(a) is not list or len(a) != 2 or any(type(u) is not int or not 0 <= u < n for u in a) or a[0] == a[1]: raise ValueError('invalid edge')
        u, v = a; es.add(tuple(sorted(a))); adj[u].add(v); adj[v].add(u)
    return n, sorted(es), x, sorted(boundary), adj


def verify(g, cert, max_checks=20_000_000):
    """Return a verified interval and final model, or None on rejection.
    The lower witness prevents ANY first descent below initial local energy.
    The upper witness is a literal local path to zero. Neither is trusted.
    """
    try:
        n, edges, x, boundary, adj = normalize(g); B = set(boundary)
        if type(max_checks) is not int or max_checks < 0: return None
        if type(cert) is not dict or set(cert) != {'format','sha256','lower','upper','groups'} or cert['format'] != FORMAT or cert['sha256'] != digest(n,edges,x,boundary): return None
        if any(type(cert[k]) is not int or cert[k] < 0 for k in ('lower','upper')) or type(cert['groups']) is not list: return None
        if any(u in B and v in B and x[u] == x[v] for u,v in edges): return None
        seen = set(B); model = x[:]; info = []; total = checks = 0
        def charge(k):
            nonlocal checks
            checks += k
            if checks > max_checks: raise ValueError('verification budget')
        for group in cert['groups']:
            if type(group) is not dict or set(group) != {'blocks','path','first_peak','cut'}: return None
            blocks, path, first, cut = (group[k] for k in ('blocks','path','first_peak','cut'))
            if type(blocks) is not list or not blocks or type(path) is not list or not path or type(cut) is not list or type(first) is not int: return None
            template = None
            for block in blocks:
                if type(block) is not list or not block or any(type(u) is not int or not 0 <= u < n for u in block) or len(set(block)) != len(block) or seen.intersection(block): return None
                S = set(block); seen.update(S); ix = {u:i for i,u in enumerate(block)}; local = []; pins = []
                for u in block:
                    if adj[u] - S - B: return None
                    counts = [0,0,0]
                    for v in adj[u]:
                        if v in B: counts[x[v]] += 1
                        elif ix[u] < ix[v]: local.append((ix[u],ix[v]))
                    pins.append(tuple(counts))
                t = (tuple(sorted(local)),tuple(pins), ''.join(str(x[u]) for u in block))
                if template is None: template = t
                elif t != template: return None
                charge(len(block)+sum(len(adj[u]) for u in block))
            local,pins,start = template; size = len(start)
            def valid(s): return type(s) is str and len(s) == size and all(c in '012' for c in s)
            def energy(s):
                charge(size+len(local)+1)
                return sum(s[u] == s[v] for u,v in local)+sum(pins[i][int(c)] for i,c in enumerate(s))
            E = energy(start); peak = E; prev = None
            if path[0] != start: return None
            for s in path:
                if not valid(s) or (prev is not None and sum(a!=b for a,b in zip(prev,s)) != 1): return None
                peak = max(peak,energy(s)); prev = s
            if energy(path[-1]) != 0 or not E <= first <= peak: return None
            if E == 0 and (first != 0 or peak != 0): return None
            if first == E:
                if cut: return None
            else:
                if not all(valid(s) for s in cut): return None
                C = set(cut)
                if len(C) != len(cut) or start not in C: return None
                for s in C:
                    val = energy(s)
                    if not E <= val < first: return None
                    for u in range(size):
                        for c in '012':
                            if c == s[u]: continue
                            z = s[:u]+c+s[u+1:]
                            if energy(z) < first and z not in C: return None
            for block in blocks:
                for u,c in zip(block,path[-1]): model[u]=int(c)
            count = len(blocks); total += count*E
            info.append((count,E,first-E,peak-E))
        if len(seen) != n or any(model[u] == model[v] for u,v in edges): return None
        # First-descent order yields a lower bound; ascending overhead
        # minimizes the bound by the adjacent interchange argument.
        def bound(col):
            remaining = total; top = total
            for row in sorted(info,key=lambda r:r[col]):
                count,E = row[:2]
                if E == 0: continue
                top = max(top,remaining+row[col]); remaining -= count*E
            return top
        lo,hi = bound(2),bound(3)
        if (lo,hi) != (cert['lower'],cert['upper']) or lo > hi: return None
        return {'verified':True,'lower':lo,'upper':hi,'optimal':lo==hi,'colors':model,'checks':checks}
    except (KeyError,TypeError,ValueError,IndexError,OverflowError,RecursionError): return None


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['verify']); p.add_argument('graph');p.add_argument('certificate');p.add_argument('--max-checks',type=int,default=20_000_000);p.add_argument('--model',help='raw coloring output');p.add_argument('--omega-model',help='Hardy Omega SAT certificate output');a=p.parse_args()
    try: g=load(a.graph);r=verify(g,load(a.certificate),a.max_checks)
    except (OSError,ValueError,RecursionError): r=None
    if r is None: print('REJECTED');return 1
    if a.model: Path(a.model).write_text(json.dumps(r['colors'])+'\n')
    if a.omega_model:
        n,edges,_,_,_=normalize(g)
        sha=hashlib.sha256(json.dumps([n,edges],separators=(',',':')).encode()).hexdigest()
        Path(a.omega_model).write_text(json.dumps({'format':'coloring-omega-v1','sha256':sha,'verdict':'SAT','colors':r['colors']},separators=(',',':'))+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='colors'},indent=2));return 0

if __name__=='__main__':raise SystemExit(main())
