#!/usr/bin/env python3
"""CornfieldLabs Coloring Equilibrium Phi | Global Consistency.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Bounded conflict descent, tabu escape, exact bipartite block repair and optional
Omega refutation. Every decision is accepted by the existing Hardy Omega.
Positive residual energy is never evidence of UNSAT. No universal P-time claim.
"""
import argparse
import hashlib
import json
import random
import time
from pathlib import Path
from collections import Counter


def graph(n, edges):
    if type(n) is not int or n < 0 or type(edges) not in (list, tuple):
        raise ValueError('invalid graph')
    a = [set() for _ in range(n)]
    for e in edges:
        if (type(e) not in (tuple, list) or len(e) != 2 or
                any(type(u) is not int or not 0 <= u < n for u in e) or e[0] == e[1]):
            raise ValueError('invalid edge')
        u, v = e
        a[u].add(v); a[v].add(u)
    return [sorted(s) for s in a], [(u, v) for u in range(n) for v in sorted(a[u]) if u < v]


def digest(n, edges):
    return hashlib.sha256(json.dumps([n, edges], separators=(',', ':')).encode()).hexdigest()


def energy(edges, x):
    return sum(x[u] == x[v] for u, v in edges)


def greedy(a, rng):
    # Saturation ordering; random tie breaks and least-conflicting color.
    n = len(a); x = [-1]*n; masks = [0]*n; rank = [rng.random() for _ in a]
    counts = [[0, 0, 0] for _ in a]; left = set(range(n))
    while left:
        u = max(left, key=lambda v: (masks[v].bit_count(), len(a[v]), rank[v]))
        c = rng.choice([c for c in range(3) if counts[u][c] == min(counts[u])])
        x[u] = c; left.remove(u)
        for v in a[u]:
            masks[v] |= 1 << c; counts[v][c] += 1
    return x


def bipartite_repair(a, x, rng):
    """For each two-color component, if bipartite replace by its exact
    zero-conflict coloring. No edge leaving it can acquire a conflict.
    Returns number of repaired blocks, vertices changed, energy reduction.
    Does not assert anything about non-bipartite components.
    """
    blocks = changes = gain = 0
    pairs = [(0, 1), (0, 2), (1, 2)]; rng.shuffle(pairs)
    for c, d in pairs:
        seen = set()
        for root in range(len(a)):
            if root in seen or x[root] not in (c, d): continue
            side = {root: 0}; seen.add(root); stack = [root]; ok = True; old = 0
            while stack:
                u = stack.pop()
                for v in a[u]:
                    if x[v] not in (c, d): continue
                    old += int(x[u] == x[v])
                    if v not in side:
                        side[v] = 1-side[u]; seen.add(v); stack.append(v)
                    elif side[v] == side[u]: ok = False
            if ok and old:
                # Orient the bipartition to retain as many previous colors as possible.
                same = sum(x[u] == (c, d)[s] for u, s in side.items())
                flip = int(same*2 < len(side))
                for u, s in side.items():
                    new = (c, d)[s ^ flip]; changes += int(x[u] != new); x[u] = new
                blocks += 1; gain += old//2
    return blocks, changes, gain


def repair(a, e, seed=20261202, restarts=8, moves=20000, block_period=100,
           use_blocks=True, initial=None):
    """Polynomial work for fixed/polynomial budgets; not complete.
    Counts neighbor colors incrementally. Tabu moves can increase energy;
    aspiration permits a tabu move if it improves the global best.
    """
    if any(type(z) is not int or z < 0 for z in (restarts, moves)) or type(block_period) is not int or block_period < 1:
        raise ValueError('invalid budget')
    n = len(a); rng = random.Random(seed); stats = Counter(); best = len(e)+1; bestx = None
    milestones = []; start = time.perf_counter()
    def record(x, val):
        nonlocal best, bestx
        if val < best:
            best = val; bestx = x.copy(); milestones.append([stats['moves'], val])
    def rebuild(x):
        counts = [[0, 0, 0] for _ in a]
        for u, v in e: counts[u][x[v]] += 1; counts[v][x[u]] += 1
        bad = {u for u in range(n) if counts[u][x[u]]}
        return counts, bad, sum(counts[u][x[u]] for u in range(n))//2
    if initial is not None and (len(initial) != n or any(type(c) is not int or c not in (0,1,2) for c in initial)):
        raise ValueError('invalid initial colors')
    for attempt in range(restarts):
        stats['restarts'] += 1
        x = (list(initial) if attempt == 0 and initial is not None else
             greedy(a, rng) if attempt % 2 == 0 else [rng.randrange(3) for _ in a])
        counts, bad, val = rebuild(x); record(x, val)
        if not val: break
        tabu = [[0]*3 for _ in a]
        for step in range(1, moves+1):
            if use_blocks and (step == 1 or step % block_period == 0):
                stats['block_sweeps'] += 1
                b, ch, gain = bipartite_repair(a, x, rng)
                if b:
                    counts, bad, newval = rebuild(x)
                    if newval != val-gain: raise RuntimeError('block energy mismatch')
                    val = newval; stats['repaired_blocks'] += b; stats['block_vertices_changed'] += ch
                    stats['block_energy_removed'] += gain; tabu = [[0]*3 for _ in a]
                    record(x,val)
                    if not val: break
            # Scan only vertices incident to conflicting edges, with O(1) deltas.
            candidates = []; fallback = []; md = n+1; fd = n+1
            for u in sorted(bad):
                old = x[u]
                for c in range(3):
                    if c == old: continue
                    delta = counts[u][c]-counts[u][old]; stats['candidate_moves'] += 1
                    if delta < fd: fd=delta; fallback=[]
                    if delta == fd: fallback.append((u,c))
                    if tabu[u][c] > step and val+delta >= best: continue
                    if delta < md: md=delta; candidates=[]
                    if delta == md: candidates.append((u,c))
            if not candidates: candidates=fallback; md=fd; stats['tabu_fallbacks']+=1
            u,c=rng.choice(candidates); old=x[u]; x[u]=c; val+=md
            tabu[u][old] = step + rng.randint(1,10) + int(0.6*len(bad))
            for v in a[u]:
                counts[v][old]-=1; counts[v][c]+=1
                if counts[v][x[v]]: bad.add(v)
                else: bad.discard(v)
            if counts[u][c]: bad.add(u)
            else: bad.discard(u)
            stats['moves']+=1
            if md>0: stats['uphill_moves']+=1
            if md==0: stats['neutral_moves']+=1
            record(x,val)
            if not val: break
        if best==0: break
    if bestx is not None and energy(e,bestx)!=best: raise RuntimeError('incremental energy mismatch')
    return (bestx if best==0 else None), dict(stats,best_energy=best if bestx is not None else None,
                                              milestones=milestones,seconds=time.perf_counter()-start)


def solve(n, edges, seed=20261202, restarts=8, moves=20000, exact_work=100000,
          exact_states=500, use_blocks=None):
    """Optional exact Omega prepass, then bounded constructive Phi.
    All SAT/UNSAT decisions use unchanged coloring-omega-v1 format.
    """
    from CornfieldLabs_Hardy_Omega import verify
    a,e=graph(n,edges); start=time.perf_counter(); st={}
    if exact_work < 0 or exact_states < 0: raise ValueError('invalid exact budget')
    if exact_work and exact_states:
        from CornfieldLabs_Coloring_Equilibrium_Omega import solve as exact
        cert, st['omega']=exact(n,e,max_states=exact_states,max_work=exact_work)
        if cert is not None:
            if not verify(n,e,cert): raise RuntimeError('Hardy rejected Omega')
            return cert,dict(st,route='omega',seconds=time.perf_counter()-start)
    if use_blocks is None:
        # Default portfolio spends a single restart budget across both modes.
        # Plain tabu first, then block repair if the first arm is unresolved.
        if type(restarts) is not int or restarts < 0: raise ValueError('invalid restarts')
        first=(restarts+1)//2; second=restarts-first
        x,plain=repair(a,e,seed,first,moves,use_blocks=False)
        st['phi']={'plain':plain}
        if x is None and second:
            x,block=repair(a,e,seed+1,second,moves,use_blocks=True)
            st['phi']['blocks']=block
        st['phi']['best_energy']=min((v['best_energy'] for v in st['phi'].values() if v['best_energy'] is not None),default=None)
    else:
        x,st['phi']=repair(a,e,seed,restarts,moves,use_blocks=use_blocks)
    if x is None:return None,dict(st,route='unknown',seconds=time.perf_counter()-start)
    cert=dict(format='coloring-omega-v1',sha256=digest(n,e),verdict='SAT',colors=x)
    if not verify(n,e,cert):raise RuntimeError('Hardy rejected Phi')
    return cert,dict(st,route='phi',seconds=time.perf_counter()-start)


def main():
    from CornfieldLabs_Hardy_Omega import load,verify
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    s=sub.add_parser('solve');s.add_argument('graph');s.add_argument('certificate');s.add_argument('--seed',type=int,default=20261202);s.add_argument('--restarts',type=int,default=8);s.add_argument('--moves',type=int,default=20000);s.add_argument('--exact-work',type=int,default=100000);s.add_argument('--exact-states',type=int,default=500);mode=s.add_mutually_exclusive_group();mode.add_argument('--no-blocks',action='store_true');mode.add_argument('--blocks-only',action='store_true')
    v=sub.add_parser('verify');v.add_argument('graph');v.add_argument('certificate')
    args=p.parse_args();g=load(args.graph)
    if args.cmd=='verify':
        ok=verify(g['n'],g['edges'],load(args.certificate));print('VERIFIED' if ok else 'REJECTED');return 0 if ok else 1
    c,st=solve(g['n'],g['edges'],args.seed,args.restarts,args.moves,args.exact_work,args.exact_states,False if args.no_blocks else True if args.blocks_only else None)
    print(json.dumps(dict(verdict=c['verdict'] if c else 'UNKNOWN',verified=c is not None,stats=st),indent=2))
    if c is None: return 2
    Path(args.certificate).write_text(json.dumps(c,separators=(',',':'))+'\n');return 0

if __name__=='__main__':raise SystemExit(main())
