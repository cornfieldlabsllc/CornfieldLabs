#!/usr/bin/env python3
"""CornfieldLabs ProofBridge 1.0.0: structural evidence and portfolio routing.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
License: https://polyformproject.org/licenses/noncommercial/1.0.0
Commercial licensing: CornfieldLabsllc@gmail.com

New, independently written implementation of established Hall matching and
binary Gaussian elimination. Adds compact independent certificates for
recognized pigeonhole and parity constraints. Does not claim a universal
polynomial-time algorithm or polynomial-size RUP translations.
The original Genesis, Orchestra, Cultivator and RUP checker stay unchanged.
"""
import argparse
from collections import defaultdict, deque
import copy
import itertools
import json
import math
from pathlib import Path
import random
import time
import cornfieldlabs_structural_checker as checker

VERSION = 'proofbridge-1.0.0'


def _bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def _sat(model):
    return dict(verdict='SAT', model=model)


def hall_route(cs, n):
    """Discover disjoint positive choice blocks and shared exclusion resources.
    Matching is exact for this relaxation. A deficient Hall subset refutes the
    ORIGINAL formula, even with extra clauses. A matching is accepted as SAT
    only if its reconstructed model satisfies every original clause.
    No variable naming convention, planted permutation or size hint is used.
    """
    blocks = [list(c) for c in cs if c and all(v > 0 for v in c)]
    if not blocks:
        return None
    owner = {}
    for i, block in enumerate(blocks):
        for v in block:
            if v in owner:
                return None  # conservative recognizer: overlapping choice blocks
            owner[v] = i
    parent = {v: v for v in owner}
    size = {v: 1 for v in owner}

    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def union(a, b):
        a, b = root(a), root(b)
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

    negative_pairs = {c for c in cs if len(c) == 2 and c[1] < 0}
    for a, b in sorted(negative_pairs):
        a, b = -a, -b
        if a in owner and b in owner and owner[a] != owner[b]:
            union(a, b)
    groups = defaultdict(list)
    for v in sorted(owner):
        groups[root(v)].append(v)
    resources = sorted(groups.values())
    for resource in resources:
        for a, b in itertools.combinations(resource, 2):
            if owner[a] != owner[b] and tuple(sorted((-a, -b))) not in negative_pairs:
                return None  # connected is NOT the same as mutually exclusive
    adj = [dict() for _ in blocks]
    for j, group in enumerate(resources):
        for v in group:
            adj[owner[v]].setdefault(j, v)
    match_l, match_r = {}, {}
    # Augmenting paths, iterative. Each newly introduced left vertex is
    # processed against a maximum matching on the preceding vertices.
    for start in range(len(blocks)):
        todo = deque([start])
        seen_l = {start}
        prev_r = {}
        end = None
        while todo and end is None:
            i = todo.popleft()
            for j in sorted(adj[i]):
                if j in prev_r:
                    continue
                prev_r[j] = i
                if j not in match_r:
                    end = j
                    break
                k = match_r[j]
                if k not in seen_l:
                    seen_l.add(k)
                    todo.append(k)
        while end is not None:
            i = prev_r[end]
            old = match_l.get(i)
            match_l[i] = end
            match_r[end] = i
            end = old
    if len(match_l) == len(blocks):
        model = [0] * n
        for i, j in match_l.items():
            model[adj[i][j] - 1] = 1
        ev = _sat(model)
        return ev if checker.check(cs, n, ev) else None
    # Hall witness: alternating reachability from all unmatched blocks.
    left = set(range(len(blocks))) - match_l.keys()
    right = set()
    todo = deque(sorted(left))
    while todo:
        i = todo.popleft()
        for j in sorted(adj[i]):
            if j in right:
                continue
            right.add(j)
            if j not in match_r:
                raise AssertionError('matching was not maximum')
            k = match_r[j]
            if k not in left:
                left.add(k)
                todo.append(k)
    assert len(right) < len(left)
    ev = dict(verdict='UNSAT', format='hall-v1',
              blocks=[blocks[i] for i in sorted(left)],
              resources=[[v for v in resources[j] if owner[v] in left]
                         for j in sorted(right)])
    if not checker.check(cs, n, ev):
        raise AssertionError('independent Hall checker rejected certificate')
    return ev


def xor_route(cs, n):
    """Recognize complete CNF parity encodings of arity 1, 2, or 3.
    They may be embedded in a larger formula. Contradictions use only implied
    rows; consistent equations yield SAT only after checking the whole CNF.
    """
    groups = defaultdict(set)
    for c in cs:
        if 1 <= len(c) <= 3:
            vs = tuple(sorted(map(abs, c)))
            forbidden = sum(1 << i for i, v in enumerate(vs) if -v in c)
            groups[vs].add(forbidden)
    rows = []
    for vs, patterns in sorted(groups.items()):
        for rhs in (0, 1):
            required = {i for i in range(1 << len(vs)) if i.bit_count() % 2 != rhs}
            if required <= patterns:
                rows.append(dict(variables=list(vs), rhs=rhs))
    if not rows:
        return None
    pivots = {}
    for i, row in enumerate(rows):
        mask = sum(1 << (v - 1) for v in row['variables'])
        rhs = row['rhs']
        provenance = 1 << i
        while mask:
            p = mask.bit_length() - 1
            if p not in pivots:
                pivots[p] = mask, rhs, provenance
                break
            m, b, pr = pivots[p]
            mask ^= m
            rhs ^= b
            provenance ^= pr
        if not mask and rhs:
            ev = dict(verdict='UNSAT', format='xor-contradiction-v1',
                      rows=[rows[j] for j in _bits(provenance)])
            if not checker.check(cs, n, ev):
                raise AssertionError('independent XOR checker rejected certificate')
            return ev
    x = 0
    for p, (mask, rhs, _) in sorted(pivots.items()):
        if ((mask & x).bit_count() & 1) != rhs:
            x |= 1 << p
    ev = _sat([(x >> i) & 1 for i in range(n)])
    return ev if checker.check(cs, n, ev) else None


def solve(clauses, n, *, fallback=True, work=2000000, seconds=15.0,
          route_seconds=3.0, max_nodes=20000, memory_mb=None):
    """Run structural routes, then bounded Orchestra if needed.
    The resource settings apply to Orchestra only; Hall/XOR routes have
    polynomial work in explicit input size, with no exponential fallback.
    memory_mb is an optional POSIX worker address-space limit, not a hard
    global memory bound. UNKNOWN stays UNKNOWN.
    """
    t = time.perf_counter()
    cs = checker.portable.clean(clauses, n)
    if (type(work) is not int or work < 0 or type(max_nodes) is not int or max_nodes < 0
            or not isinstance(seconds, (int, float)) or not math.isfinite(seconds) or seconds <= 0
            or not isinstance(route_seconds, (int, float)) or not math.isfinite(route_seconds) or route_seconds <= 0
            or (memory_mb is not None and (type(memory_mb) is not int or memory_mb <= 0))):
        raise ValueError('invalid fallback budget')
    attempts = []
    def finish(ev, route, **extra):
        verified = ev.get('verdict') != 'UNKNOWN' and checker.check(cs, n, ev)
        if ev.get('verdict') != 'UNKNOWN' and not verified:
            raise AssertionError('ProofBridge independent checker rejected evidence')
        return dict(version=VERSION, problem_sha256=checker.problem_digest(cs, n),
                    verdict=ev['verdict'], evidence=ev, verified=verified, route=route,
                    attempts=attempts, evidence_bytes=len(checker.json_bytes(ev)),
                    seconds=time.perf_counter()-t, **extra)
    if () in cs:
        return finish(dict(verdict='UNSAT', format='rup-v1', proof=[[]]), 'empty-clause')
    if not cs:
        return finish(_sat([0]*n), 'empty-formula')
    for name, route in [('hall-matching', hall_route), ('xor-elimination', xor_route)]:
        s = time.perf_counter()
        ev = route(cs, n)
        attempts.append(dict(route=name, verdict=ev['verdict'] if ev else 'NO_DECISION',
                             seconds=time.perf_counter()-s))
        if ev is not None:
            return finish(ev, name)
    if fallback:
        import CornfieldLabs_Orchestra as orchestra
        out = orchestra.orchestrate(cs, n, work=work, seconds=seconds,
                                     route_seconds=route_seconds, max_nodes=max_nodes,
                                     memory_mb=memory_mb)
        attempts.append(dict(route='orchestra', verdict=out['verdict'], seconds=out['seconds']))
        return finish(out['evidence'], 'orchestra', orchestra=out)
    return finish(dict(verdict='UNKNOWN', reason='no supported structural certificate'), 'structural-only')


def certify(clauses, n, core_record, **opts):
    """Bridge a historical record to portable evidence. For UNSAT, do not
    trust its verdict: find a new independent certificate. This is not a
    generic conversion from the historical proof graph to resolution.
    """
    cs = checker.portable.clean(clauses, n)
    if core_record.get('verdict') == 'SAT':
        ev = _sat(core_record.get('model'))
        if not checker.check(cs, n, ev):
            raise ValueError('historical SAT model failed verification')
        return dict(version=VERSION, problem_sha256=checker.problem_digest(cs, n),
                    verdict='SAT', evidence=ev, verified=True, route='historical-model',
                    evidence_bytes=len(checker.json_bytes(ev)))
    # Re-solve structurally; if fallback is enabled, ask Orchestra for RUP.
    return solve(cs, n, **opts)


def pigeonhole(pigeons, holes, *, exact_one=True):
    """Complete PHP, optionally with within-pigeon at-most-one clauses."""
    if type(pigeons) is not int or type(holes) is not int or pigeons < 1 or holes < 1:
        raise ValueError('invalid pigeonhole size')
    blocks = [list(range(i*holes+1, (i+1)*holes+1)) for i in range(pigeons)]
    cs = list(blocks)
    if exact_one:
        cs += [[-a, -b] for block in blocks for a, b in itertools.combinations(block, 2)]
    cs += [[-blocks[i][j], -blocks[k][j]] for j in range(holes)
           for i, k in itertools.combinations(range(pigeons), 2)]
    return cs, pigeons*holes


def parity_cycle(k, contradiction=True):
    """A global parity contradiction (or consistent control) on 2k variables.
    Edge i: x_i XOR x_(i+1) XOR a_i = rhs; all a_i pinned to zero.
    No single opposing parity-block pair is planted.
    """
    if type(k) is not int or k < 3:
        raise ValueError('cycle needs at least three states')
    cs = []
    for i in range(k):
        vs = [i+1, (i+1)%k+1, k+i+1]
        rhs = int(contradiction and i == k-1)
        for vals in itertools.product((0,1), repeat=3):
            if sum(vals)%2 != rhs:
                cs.append([-v if b else v for v,b in zip(vs,vals)])
        cs.append([-vs[2]])
    return cs, 2*k


def _permute(cs, n, seed):
    rng = random.Random(seed)
    labels = list(range(1,n+1))
    rng.shuffle(labels)
    out = [[labels[abs(l)-1] if l>0 else -labels[abs(l)-1] for l in c] for c in cs]
    rng.shuffle(out)
    for c in out:
        rng.shuffle(c)
    return out


def _exhaustive(cs,n):
    return any(all(any(((x>>(abs(l)-1))&1)==int(l>0) for l in c) for c in cs)
               for x in range(1<<n))


def selftest(seed=20261201, trials=500):
    rng = random.Random(seed)
    counts = dict(random_formulas=0, structural_decisions=0, unknown=0,
                  structured_decisions=0, corrupted_rejections=0)
    for _ in range(trials):
        n = rng.randrange(0,9)
        cs = [[rng.choice((-1,1))*v for v in rng.sample(range(1,n+1),rng.randrange(min(n,4)+1))]
              for _ in range(rng.randrange(4*n+1))]
        expected = 'SAT' if _exhaustive(cs,n) else 'UNSAT'
        r = solve(cs,n,fallback=False)
        counts['random_formulas'] += 1
        if r['verdict']=='UNKNOWN':
            counts['unknown'] += 1
        else:
            assert r['verdict']==expected and checker.check(cs,n,r)
            counts['structural_decisions'] += 1
    # Nonempty clauses avoid letting trivial empty-clause contradictions
    # dominate the random test suite.
    counts['nonempty_random_formulas'] = 0
    counts['nonempty_decisions'] = 0
    for _ in range(trials//2):
        n = rng.randint(1,8)
        cs = [[rng.choice((-1,1))*v for v in rng.sample(range(1,n+1),rng.randint(1,min(n,4)))]
              for _ in range(rng.randint(1,4*n))]
        expected = 'SAT' if _exhaustive(cs,n) else 'UNSAT'
        r = solve(cs,n,fallback=False)
        counts['nonempty_random_formulas'] += 1
        if r['verdict']!='UNKNOWN':
            assert r['verdict']==expected and checker.check(cs,n,r)
            counts['nonempty_decisions'] += 1
    counts['sparse_matching_checks'] = 0
    for _ in range(100):
        p,h = rng.randint(1,4),rng.randint(1,3)
        bs = [[i*h+j+1 for j in range(h) if rng.random()<.7] for i in range(p)]
        for i,b in enumerate(bs):
            if not b: b.append(i*h+rng.randint(1,h))
        cs = list(bs) + [[-a,-b] for j in range(h)
              for i,k in itertools.combinations(range(p),2)
              for a in bs[i] for b in bs[k] if (a-1)%h==j==(b-1)%h]
        cs = _permute(cs,p*h,rng.randrange(1<<30))
        expected='SAT' if _exhaustive(cs,p*h) else 'UNSAT'
        r=solve(cs,p*h,fallback=False)
        assert r['verdict']==expected and checker.check(cs,p*h,r)
        counts['sparse_matching_checks']+=1
    for h in range(2,9):
        for p in (h-1,h,h+1):
            for exact_one in (False,True):
                cs,n=pigeonhole(p,h,exact_one=exact_one)
                cs=_permute(cs,n,rng.randrange(1<<30))
                r=solve(cs,n,fallback=False)
                assert r['verdict']==('UNSAT' if p>h else 'SAT') and checker.check(cs,n,r)
                counts['structured_decisions']+=1
    # General Hall deficiency: total blocks <= total resources, but a subset
    # of three blocks can use only two resources. Not merely a global count.
    cs=[[1,2],[3,4],[5,6],[7,8,9,10],[-1,-3],[-1,-5],[-3,-5],[-2,-4],[-2,-6],[-4,-6]]
    r=solve(cs,10,fallback=False)
    assert r['verdict']=='UNSAT' and len(r['evidence']['blocks'])==3 and len(r['evidence']['resources'])==2
    assert checker.check(cs,10,r)
    counts['structured_decisions']+=1
    for k in (3,5,10,50,200):
        for contradiction in (False,True):
            cs,n=parity_cycle(k,contradiction)
            cs=_permute(cs,n,rng.randrange(1<<30))
            r=solve(cs,n,fallback=False)
            assert r['verdict']==('UNSAT' if contradiction else 'SAT') and checker.check(cs,n,r)
            counts['structured_decisions']+=1
    cs,n=pigeonhole(4,3)
    ev=solve(cs,n,fallback=False)['evidence']
    bad=copy.deepcopy(ev);bad['resources'][0].append(bad['resources'][1][0])
    assert not checker.check(cs,n,bad);counts['corrupted_rejections']+=1
    bad=copy.deepcopy(ev);bad['blocks'].pop()
    assert not checker.check(cs,n,bad);counts['corrupted_rejections']+=1
    # Remove an essential cross-block exclusion. The remaining CNF is SAT.
    weakened=[c for c in cs if set(c)!={-1,-4}]
    assert _exhaustive(weakened,n) and not checker.check(weakened,n,ev)
    counts['corrupted_rejections']+=1
    cs,n=parity_cycle(5)
    ev=solve(cs,n,fallback=False)['evidence']
    bad=copy.deepcopy(ev);bad['rows'][0]['rhs']^=1
    assert not checker.check(cs,n,bad);counts['corrupted_rejections']+=1
    sat_cs,_=parity_cycle(5,False)
    assert not checker.check(sat_cs,n,ev);counts['corrupted_rejections']+=1
    assert not checker.check([[1]],1,dict(verdict='UNSAT',format='rup-v1',proof=[[]]))
    counts['corrupted_rejections']+=1
    # Fallback sanity: formula without disjoint resource structure or full XOR
    # blocks. Verify that the original Orchestra evidence remains supported.
    cs=[[1,2,3],[-1,2],[-2,3],[-3,1]]
    assert hall_route(checker.portable.clean(cs,3),3) is None
    assert xor_route(checker.portable.clean(cs,3),3) is None
    r=solve(cs,3,route_seconds=1.0,seconds=5.0)
    assert r['verdict']=='SAT' and r['route']=='orchestra' and checker.check(cs,3,r)
    # A genuinely non-Hall, non-XOR UNSAT case must travel through
    # Orchestra, producing a portable RUP proof.
    cs=[[-1,2],[-2,-1],[1,3],[-3,1]]
    assert hall_route(checker.portable.clean(cs,3),3) is None
    assert xor_route(checker.portable.clean(cs,3),3) is None
    r=solve(cs,3,route_seconds=1.0,seconds=5.0)
    assert r['verdict']=='UNSAT' and r['route']=='orchestra' and r['evidence']['format']=='rup-v1'
    assert checker.check(cs,3,r)
    # Existing portable checker interoperates directly.
    r=solve([[1],[-1]],1,fallback=False)
    assert r['verdict']=='UNSAT' and checker.check([[1],[-1]],1,r)
    return dict(status='PASS',seed=seed,**counts,orchestra_fallback='PASS',
                legacy_rup_interop=checker.check([[1],[-1]],1,
                    dict(verdict='UNSAT',format='rup-v1',proof=[[]])))


def benchmark(seed=20261201):
    """Reproducible structured families, independent certificate timings.
    Wall times are local; this is not a controlled CDCL comparison.
    """
    records=[]
    instances=[]
    for p in (9,10,12,14,16,24,32):
        cs,n=pigeonhole(p,p-1)
        instances.append((f'PHP({p},{p-1})',cs,n,'UNSAT'))
    for p in (8,16):
        cs,n=pigeonhole(p,p)
        instances.append((f'PHP({p},{p})',cs,n,'SAT'))
    for k in (50,100,200,400):
        for contradiction in (True,False):
            cs,n=parity_cycle(k,contradiction)
            instances.append((f'parity-cycle-{k}-'+('UNSAT' if contradiction else 'SAT'),cs,n,
                              'UNSAT' if contradiction else 'SAT'))
    for i,(label,cs,n,truth) in enumerate(instances):
        cs=_permute(cs,n,seed+i)
        r=solve(cs,n,fallback=False)
        t=time.perf_counter();ok=checker.check(cs,n,r);verification=time.perf_counter()-t
        assert ok and r['verdict']==truth
        records.append(dict(instance=label,n=n,clauses=len(cs),verdict=r['verdict'],
                            route=r['route'],format=r['evidence'].get('format','model'),
                            solve_seconds=r['seconds'],verification_seconds=verification,
                            evidence_bytes=r['evidence_bytes'],verified=ok))
    return dict(version=VERSION,seed=seed,records=records,
                note='Original variables and clause order randomly relabeled; structural-only. No external comparison.')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='command',required=True)
    for name in ('solve','certify'):
        s=sub.add_parser(name);s.add_argument('cnf')
        if name=='certify':s.add_argument('record')
        s.add_argument('--structural-only',action='store_true')
        s.add_argument('--work',type=int,default=2000000)
        s.add_argument('--seconds',type=float,default=15.0)
        s.add_argument('--route-seconds',type=float,default=3.0)
        s.add_argument('--max-nodes',type=int,default=20000)
        s.add_argument('--memory-mb',type=int)
        s.add_argument('--out')
    for name in ('selftest','benchmark'):
        s=sub.add_parser(name);s.add_argument('--out');s.add_argument('--seed',type=int,default=20261201)
        if name=='selftest':s.add_argument('--trials',type=int,default=500)
    a=p.parse_args()
    if a.command in ('solve','certify'):
        cs,n=checker.portable.read_cnf(a.cnf)
        opts=dict(fallback=not a.structural_only,work=a.work,seconds=a.seconds,
                  route_seconds=a.route_seconds,max_nodes=a.max_nodes,memory_mb=a.memory_mb)
        out=solve(cs,n,**opts) if a.command=='solve' else certify(cs,n,json.loads(Path(a.record).read_text()),**opts)
    elif a.command=='selftest':out=selftest(a.seed,a.trials)
    else:out=benchmark(a.seed)
    text=json.dumps(out,indent=2,sort_keys=True)+'\n'
    if a.out:Path(a.out).write_text(text,encoding='utf-8')
    print(text,end='')
    return 0


if __name__=='__main__':raise SystemExit(main())
