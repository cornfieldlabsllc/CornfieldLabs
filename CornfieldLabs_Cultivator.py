#!/usr/bin/env python3
"""CornfieldLabs Cultivator 1.4.0 | Experimental research layer.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
https://polyformproject.org/licenses/noncommercial/1.0.0
Commercial licensing: CornfieldLabsllc@gmail.com

Requires the original Genesis 1.2 core, Orchestra modular add-on and
portable proof checker in the same directory. Standard library only.
No external AI, hardware, or network services. No universal SAT bound.
"""
import argparse
import collections
import hashlib
import itertools
import json
import math
import random
import time
from pathlib import Path

import CornfieldLabs as core
import CornfieldLabs_Orchestra as orchestra
import cornfieldlabs_proof_checker as checker

VERSION = '1.4.0-cultivator'
POLICIES = ('none', 'short', 'pressure')


def serial(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False)


def digest(x):
    return hashlib.sha256(serial(x).encode()).hexdigest()


def source_manifest():
    return {Path(m.__file__).name: hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()
            for m in (core, orchestra, checker)} | {Path(__file__).name: hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def integer(x, lo=0):
    if type(x) is not int or x < lo:
        raise ValueError('invalid integer')
    return x


class Limit(Exception):
    pass


class Meter:
    def __init__(self, cap):
        self.cap = integer(cap)
        self.count = 0

    def tick(self):
        if self.count >= self.cap:
            raise Limit('discovery or verification budget')
        self.count += 1


# 1. Bounded discovery of transformation recipes. Candidate resolution and
# failed literals are standard logic. The independent RUP checker, not the
# generator or an AI, is the acceptance authority.
def discover(clauses, n, policy='short', cap=30000, max_clauses=32,
             max_width=3, external=()):
    if policy not in POLICIES:
        raise ValueError('unknown recipe')
    integer(max_clauses); integer(max_width)
    db = list(checker.clean(clauses, n)); known = set(db)
    meter = Meter(cap); accepted = []; rejected = 0; proposed = 0
    stopped = False

    def offer(c):
        nonlocal rejected, proposed
        meter.tick(); proposed += 1
        try:
            cs = checker.clean([c], n)
        except (ValueError, TypeError):
            rejected += 1; return
        if not cs or cs[0] in known or len(cs[0]) > max_width:
            return
        c = cs[0]
        if checker.rup(db, c, meter.tick):
            db.append(c); known.add(c); accepted.append(list(c))
        else:
            rejected += 1

    try:
        for c in external:
            if len(accepted) >= max_clauses: break
            offer(c)
        if policy != 'none' and len(accepted) < max_clauses and [] not in accepted:
            counts = collections.Counter(l for c in db for l in c)
            variables = sorted({abs(l) for l in counts}, key=lambda v: (-counts[v]-counts[-v], v))
            if policy == 'pressure':
                for v in variables:
                    for l in (v, -v):
                        if len(accepted) >= max_clauses or [] in accepted: break
                        offer([l])
                    if len(accepted) >= max_clauses or [] in accepted: break
            # Take a snapshot per round. New proved clauses can seed the next round.
            for _ in range(2):
                old = len(accepted)
                snapshot = sorted(db, key=lambda c: (len(c), c))
                positions = collections.defaultdict(list)
                for c in snapshot:
                    for l in c:
                        meter.tick(); positions[l].append(c)
                for a in snapshot:
                    if len(accepted) >= max_clauses or [] in accepted: break
                    for l in a:
                        if len(accepted) >= max_clauses or [] in accepted: break
                        for b in positions[-l]:
                            if len(accepted) >= max_clauses or [] in accepted: break
                            meter.tick()
                            c = (set(a)-{l}) | (set(b)-{-l})
                            if len(c) <= max_width and not any(-x in c for x in c):
                                offer(c)
                if len(accepted) == old or len(accepted) >= max_clauses or [] in accepted: break
    except Limit:
        stopped = True
    return dict(policy=policy, accepted=accepted, rejected=rejected, proposed=proposed,
                work=meter.count, budget_exhausted=stopped)


# 2/8. Portable content-addressed research memory and file exchange.
# No imported source code is ever executed. Hashes detect content changes,
# not author identity. Evidence is independently rechecked on import/reuse.
def make_entry(cs, n, evidence, fragments=()):
    cs = checker.clean(cs, n)
    if not checker.check(cs, n, evidence):
        raise ValueError('unverified decision cannot enter proof archive')
    db = list(cs); retained = []
    for c in fragments:
        cc = checker.clean([c], n)
        if not cc or not checker.rup(db, cc[0]): raise ValueError('unverified fragment')
        db.append(cc[0]); retained.append(list(cc[0]))
    return dict(schema=1, n=n, clauses=[list(c) for c in cs], evidence=evidence, fragments=retained)


def validate_entry(e, cap=500000):
    try:
        if e['schema'] != 1: return False
        m = Meter(cap); cs = checker.clean(e['clauses'], e['n']); db = list(cs)
        if not checker.check(cs, e['n'], e['evidence'], m.tick): return False
        for c in e['fragments']:
            cc = checker.clean([c], e['n'])
            if not cc or not checker.rup(db, cc[0], m.tick): return False
            db.append(cc[0])
        return True
    except (KeyError, ValueError, TypeError, Limit, IndexError): return False


def read_json(path, max_bytes=16*1024*1024):
    with Path(path).open('rb') as f:
        data = f.read(max_bytes+1)
    if len(data) > max_bytes: raise ValueError('JSON size limit')
    return json.loads(data)


def save_entry(directory, e):
    if not validate_entry(e): raise ValueError('invalid or over-budget archive entry')
    path = Path(directory); path.mkdir(parents=True, exist_ok=True)
    key = digest(e); target = path / (key+'.json')
    try:
        with target.open('x', encoding='utf8') as f: f.write(serial(e)+'\n')
    except FileExistsError:
        if read_json(target) != e: raise ValueError('archive content collision or corruption')
    return key


def library(directory, cs, n, max_entries=64, max_candidates=32):
    if not directory: return None, [], 0
    canonical = [list(c) for c in checker.clean(cs, n)]
    candidates = []; exact = None; checked = 0
    for p in sorted(Path(directory).glob('*.json'))[:max_entries]:
        try:
            e = read_json(p)
            if p.stem != digest(e) or not validate_entry(e): continue
        except (OSError, ValueError, TypeError): continue
        checked += 1
        if e['n'] == n and e['clauses'] == canonical:
            exact = e['evidence']; break
        # Transfer is only a proposal. RUP is rerun against the new formula.
        if e['n'] == n and len(candidates) < max_candidates:
            candidates.extend(e['fragments'][:max_candidates-len(candidates)])
    return exact, candidates, checked


# 3. Mathematical microscope: structural pressure plus a bounded greedy
# min-degree fill simulation. The reported width is an order-specific upper
# bound on primal treewidth, not an exact treewidth or runtime lower bound.
def microscope(cs, n, cap=100000):
    cs = checker.clean(cs,n); profile = orchestra.microscope(cs,n)
    graph = {v:set() for v in {abs(l) for c in cs for l in c}}; meter=Meter(cap)
    order=[]; peak=0; fill=0; done=False
    try:
        for c in cs:
            for a,b in itertools.combinations(map(abs,c),2):
                meter.tick(); graph[a].add(b); graph[b].add(a)
        while graph:
            for _ in graph: meter.tick()
            v=min(graph,key=lambda v:(len(graph[v]),v)); neighbors=sorted(graph[v]); peak=max(peak,len(neighbors))
            for a,b in itertools.combinations(neighbors,2):
                meter.tick()
                if b not in graph[a]: graph[a].add(b);graph[b].add(a);fill+=1
            for u in neighbors: meter.tick();graph[u].remove(v)
            del graph[v]; order.append(v)
        done=True
    except Limit: pass
    return dict(profile=profile, order=order, peak_frontier=peak, fill_edges=fill,
                complete=done, width_upper_bound=peak if done else None, work=meter.count)


# 6. Benchtop *digital simulation* of quantized violation-energy relaxation.
# This is not a physical device. Every proposed SAT assignment must pass
# exact checking. No low-energy reading is treated as a contradiction proof.
def spectral_sim(cs,n,steps=400,seed=1,bits=8,noise=0.01):
    cs=checker.clean(cs,n); integer(steps); integer(bits,1)
    if bits>24 or not math.isfinite(noise) or noise<0: raise ValueError('invalid simulation parameters')
    rng=random.Random(seed); active=sorted({abs(l) for c in cs for l in c})
    x=[rng.randrange(2) for _ in range(n)]; reads=0; visits=0
    def energy():
        nonlocal visits
        visits+=sum(map(len,cs))
        return sum(not any(x[abs(l)-1]==int(l>0) for l in c) for c in cs)
    def read(e):
        nonlocal reads
        reads+=1; scale=(1<<bits)-1
        return round(scale*max(0,min(1,e/max(1,len(cs))+rng.gauss(0,noise))))
    e=energy(); best=e; best_x=x[:]; trace=[e]
    for _ in range(steps):
        if best==0 or not active: break
        v=rng.choice(active)-1; x[v]^=1; trial=energy()
        if trial==0 or read(trial)<=read(e) or rng.random()<0.03: e=trial
        else: x[v]^=1
        if e<best: best=e;best_x=x[:];trace.append(best)
    ev=dict(verdict='SAT',model=best_x) if best==0 else dict(verdict='UNKNOWN')
    if ev['verdict']=='SAT' and not checker.check(cs,n,ev): raise AssertionError('simulation witness rejected')
    return dict(evidence=ev,best_energy=best,improvement_trace=trace,adc_reads=reads,
                literal_scan_upper_count=visits,seed=seed,bits=bits,noise=noise,simulation=True)


# 4/5. Checked Boolean compiler. Signed wire references; gates numbered after
# inputs. Exact truth-table Tseitin constraints for at most two arguments.
# Constant folding and structural sharing are separate from the original
# evaluator. A SAT output is checked against the unoptimized circuit.
def circuit_spec(spec):
    n=integer(spec['inputs']); gates=spec['gates']; out=[]
    for i,g in enumerate(gates,n+1):
        if not isinstance(g,list) or not g: raise ValueError('bad gate')
        op,*args=g
        if op=='const':
            if len(args)!=1 or type(args[0]) is not int or args[0] not in (0,1): raise ValueError('bad constant')
        else:
            if op not in ('not','and','or','xor') or len(args)!=(1 if op=='not' else 2): raise ValueError('bad gate operation')
            if any(type(a) is not int or not 1<=abs(a)<i for a in args): raise ValueError('bad wire')
        out.append((op,tuple(args)))
    output=spec['output']
    if type(output) is not int or not 1<=abs(output)<=n+len(out): raise ValueError('bad output')
    return n,out,output


def logic(op,args):
    if op=='const': return bool(args[0])
    if op=='not': return not args[0]
    if op=='and': return args[0] and args[1]
    if op=='or': return args[0] or args[1]
    if op=='xor': return args[0]!=args[1]
    raise ValueError('bad op')


def circuit_value(spec, x):
    n,gates,out=circuit_spec(spec)
    if len(x)!=n or any(type(b) is not int or b not in (0,1) for b in x): raise ValueError('bad inputs')
    vals=[bool(v) for v in x]
    def get(a): return vals[abs(a)-1] == (a>0)
    for op,args in gates: vals.append(logic(op,args if op=='const' else [get(a) for a in args]))
    return get(out)


def compile_circuit(spec, optimize=True):
    n,gates,out=circuit_spec(spec); N=n; refs={i:i for i in range(1,n+1)}; cs=[]; memo={}; folded=0
    # Constant values are bool, distinct by type from integer literals.
    def neg(a): return not a if type(a) is bool else -a
    def get(a): return refs[a] if a>0 else neg(refs[-a])
    def key(a): return (type(a) is bool,int(a))
    def same(a,b): return key(a)==key(b)
    for i,(op,args) in enumerate(gates,n+1):
        if op=='const': a=bool(args[0]); folded+=1
        else:
            v=[get(k) for k in args]
            if op=='not': a=neg(v[0]); folded+=1
            else:
                v.sort(key=key); p,q=v; a=None
                if optimize:
                    if all(type(z) is bool for z in v): a=logic(op,v)
                    elif same(p,q): a=False if op=='xor' else p
                    elif same(p,neg(q)): a=False if op=='and' else True
                    elif type(q) is bool or type(p) is bool:
                        b,z=(q,p) if type(q) is bool else (p,q)
                        a=(z if b else False) if op=='and' else (True if b else z) if op=='or' else (neg(z) if b else z)
                    elif (op,key(p),key(q)) in memo: a=memo[op,key(p),key(q)]
                if a is not None: folded+=1
                else:
                    N+=1;a=N; vs=sorted({abs(z) for z in v if type(z) is int})
                    for bits_ in itertools.product((0,1),repeat=len(vs)):
                        state=dict(zip(vs,bits_)); vv=[z if type(z) is bool else state[abs(z)]==int(z>0) for z in v]
                        cs.append([(-k if b else k) for k,b in zip(vs,bits_)]+[a if logic(op,vv) else -a])
                    if optimize: memo[op,key(p),key(q)]=a
        refs[i]=a
    target=get(out)
    if type(target) is bool:
        if not target: cs.append([])
    else: cs.append([target])
    return cs,N,dict(inputs=n,gates=len(gates),allocated_gate_variables=N-n,folded_or_shared=folded,clauses=len(cs))


# 7. A simple but useful domain adapter: each job gets one allowed time slot;
# conflict edges forbid simultaneous jobs; per-slot resource capacity one can
# be encoded by adding all conflicting pairs. This is feasibility, not an
# optimizer for general scheduling or traveling salesperson.
def schedule_encoding(spec):
    allowed=spec['allowed']; slots=integer(spec['slots'],1); jobs=len(allowed); n=jobs*slots
    normalized=[]
    for opts in allowed:
        if any(type(t) is not int or not 0<=t<slots for t in opts): raise ValueError('invalid slot')
        normalized.append(set(opts))
    def v(i,t):return i*slots+t+1
    cs=[];edges=[]
    for i,opts in enumerate(normalized):
        cs.append([v(i,t) for t in sorted(opts)])
        cs.extend([[-v(i,t)] for t in range(slots) if t not in opts])
        cs.extend([[-v(i,a),-v(i,b)] for a,b in itertools.combinations(sorted(opts),2)])
    for i,j in spec['conflicts']:
        if any(type(z) is not int or not 0<=z<jobs for z in (i,j)): raise ValueError('invalid conflict')
        edges.append((i,j));cs.extend([[-v(i,t),-v(j,t)] for t in range(slots)])
    return cs,n,normalized,edges


def schedule_ok(spec, assignment):
    _,_,allowed,edges=schedule_encoding(spec)
    return len(assignment)==len(allowed) and all(type(t) is int and t in a for t,a in zip(assignment,allowed)) and all(assignment[i]!=assignment[j] for i,j in edges)


# 1/2/5/8/10. The complete research cycle. Only a checked final witness or
# independently checked RUP proof receives VERIFIED. A failed proposal is
# UNPROVED; it is not automatically a false mathematical conjecture.
def cultivate(cs,n,policy='short',archive=None,external=(),discovery_work=30000,
              simulation_steps=0,routes=None,work=2000000,seconds=15,store=True):
    cs=checker.clean(cs,n);start=time.perf_counter()
    exact,shared,checked=library(archive,cs,n)
    r=None; sim=None; d=None; key=None
    if exact is not None and checker.check(cs,n,exact):
        ev=exact; source='archive'
    else:
        d=discover(cs,n,policy,cap=discovery_work,external=itertools.chain(external,shared))
        if simulation_steps:
            sim=spectral_sim(cs,n,steps=simulation_steps)
        if sim and sim['evidence']['verdict']=='SAT':
            ev=sim['evidence'];source='simulation'
        else:
            r=orchestra.orchestrate(cs,n,proposals=d['accepted'],routes=routes,work=work,seconds=seconds)
            ev=r['evidence'];source='orchestra'
    verified=ev['verdict'] in ('SAT','UNSAT') and checker.check(cs,n,ev)
    if ev['verdict']!='UNKNOWN' and not verified: raise AssertionError('evidence rejected')
    archive_status=None
    if archive and verified and store and source!='archive':
        try:
            key=save_entry(archive,make_entry(cs,n,ev,d['accepted'] if d else ()))
        except (OSError,ValueError) as e: archive_status=str(e)
    return dict(version=VERSION,problem=digest([n,cs]),verdict=ev['verdict'],verified=verified,
                state='VERIFIED' if verified else 'UNRESOLVED',source=source,evidence=ev,discovery=d,
                simulation=sim,orchestra=r,archive_key=key,archive_status=archive_status,
                shared_entries_checked=checked,seconds=time.perf_counter()-start)


def verify(cs,n,r):
    try:
        return r['problem']==digest([n,checker.clean(cs,n)]) and r['verdict']==r['evidence']['verdict'] and checker.check(cs,n,r['evidence'])
    except (KeyError,TypeError,ValueError):return False


def solve_domain(kind,spec,**opts):
    if kind=='circuit':
        cs,n,stats=compile_circuit(spec);r=cultivate(cs,n,**opts)
        assignment=r['evidence']['model'][:spec['inputs']] if r['verdict']=='SAT' else None
        if assignment is not None and not circuit_value(spec,assignment):raise AssertionError('original circuit rejected')
    elif kind=='schedule':
        cs,n,_,_=schedule_encoding(spec);r=cultivate(cs,n,**opts);stats=dict(variables=n,clauses=len(cs));assignment=None
        if r['verdict']=='SAT':
            m=r['evidence']['model'];k=spec['slots'];assignment=[next(t for t in range(k) if m[i*k+t]) for i in range(len(spec['allowed']))]
            if not schedule_ok(spec,assignment):raise AssertionError('original schedule rejected')
    else:raise ValueError('unknown domain')
    return dict(domain=kind,spec=spec,encoding=stats,assignment=assignment,cnf_result=r)


def verify_domain(record):
    try:
        spec=record['spec'];kind=record['domain'];r=record['cnf_result'];a=record['assignment']
        if kind=='circuit': cs,n,_=compile_circuit(spec)
        elif kind=='schedule': cs,n,_,_=schedule_encoding(spec)
        else:return False
        if not verify(cs,n,r):return False
        if r['verdict']=='UNSAT':return a is None
        m=r['evidence']['model']
        if kind=='circuit':return a==m[:spec['inputs']] and circuit_value(spec,a)
        k=spec['slots'];return schedule_ok(spec,a) and all(m[i*k+t] for i,t in enumerate(a))
    except (ValueError,KeyError,TypeError,IndexError,StopIteration):return False


# 1/9/10. Finite recipe tournament: select a discovery policy on calibration
# instances, freeze it, then evaluate a separate holdout. This is bounded
# empirical algorithm selection, not invention of arbitrary new algorithms.
def cases(seed, count, offset=0):
    rng=random.Random(seed)
    for i in range(count):
        n=4+(i+offset)%5
        if i%3==0:
            cs=[[v] if v==1 else [-v+1,v] for v in range(1,n+1)]
            if i%2==0: cs.append([-n])
            family='implication-chain'
        elif i%3==1:
            cs=[[v if rng.getrandbits(1) else -v for v in rng.sample(range(1,n+1),3)] for _ in range(round(4.26*n))]
            family='random-3sat'
        else:
            cs=[[1,2],[-1,2],[1,-2],[-1,-2]] if i%2 else [[1,2],[-1,2],[3,4],[-3,4]]
            family='small-structured'
        yield family,n,cs


def truth(cs,n):
    return 'SAT' if any(all(any(bool(x & (1<<(abs(l)-1)))==(l>0) for l in c) for c in cs) for x in range(1<<n)) else 'UNSAT'


def lab(seed=20261201,count=12):
    import tracemalloc
    integer(count,1)
    records=[]
    for phase,s in [('calibration',seed),('holdout',seed+1)]:
        # All policies are compared on holdout, but the calibration choice is frozen.
        policies=POLICIES
        for i,(family,n,cs) in enumerate(cases(s,count,0 if phase=='calibration' else 1)):
            expected=truth(cs,n)
            for policy in policies:
                tracemalloc.start()
                try:
                    r=cultivate(cs,n,policy=policy,routes=[],store=False)
                    peak=tracemalloc.get_traced_memory()[1]
                finally: tracemalloc.stop()
                if r['verdict']!='UNKNOWN' and (r['verdict']!=expected or not verify(cs,n,r)):raise AssertionError('reference mismatch')
                d=r['discovery'];o=r['orchestra'];work=d['work']+(o['work'] if o else 0)
                records.append(dict(phase=phase,seed=s,case=i,family=family,n=n,clauses=cs,policy=policy,expected=expected,verdict=r['verdict'],verified=r['verified'],seconds=r['seconds'],python_peak_bytes=peak,proof_bytes=len(serial(r['evidence']).encode()),proof_clauses=len(r['evidence'].get('proof',[])),discovery_work=d['work'],orchestra_work=o['work'] if o else 0,work=work,learned=len(d['accepted'])))
        if phase=='calibration':
            def score(p):
                rr=[r for r in records if r['phase']==phase and r['policy']==p]
                return sum(r['verdict']=='UNKNOWN' for r in rr),sum(r['work'] for r in rr),p
            selected=min(policies,key=score)
    summary={}
    for phase in ('calibration','holdout'):
        summary[phase]={}
        for p in POLICIES:
            rr=[r for r in records if r['phase']==phase and r['policy']==p]
            if rr:summary[phase][p]=dict(cases=len(rr),verified=sum(r['verified'] for r in rr),unknown=sum(r['verdict']=='UNKNOWN' for r in rr),work=sum(r['work'] for r in rr),seconds=sum(r['seconds'] for r in rr),peak_python_bytes=max(r['python_peak_bytes'] for r in rr),proof_bytes=sum(r['proof_bytes'] for r in rr),learned=sum(r['learned'] for r in rr))
    return dict(version=VERSION,selected=selected,seed=seed,summary=summary,records=records,source_hashes=source_manifest(),scope='small synthetic cases; exact Orchestra fallback only; traced coordinator Python allocations; work counts are instrumented events, not bit complexity')


def frontier(seed=91):
    """Fixed-budget scaling observations, not a universal complexity proof."""
    out=[]
    for n in (8,12,16,24,32):
        rng=random.Random(seed+n)
        cs=[[v if rng.getrandbits(1) else -v for v in rng.sample(range(1,n+1),3)] for _ in range(round(4.26*n))]
        profile=microscope(cs,n)
        r=cultivate(cs,n,policy='short',routes=[],work=120000,seconds=4,discovery_work=12000,store=False)
        out.append(dict(n=n,clauses=len(cs),input_literals=sum(map(len,cs)),frontier_width=profile['width_upper_bound'],verdict=r['verdict'],verified=r['verified'],discovery_work=r['discovery']['work'],orchestra_work=r['orchestra']['work'],seconds=r['seconds']))
    return dict(version=VERSION,seed=seed,records=out,claim='finite fixed-budget observations only; no asymptotic inference')


def selftest(trials=100,seed=471):
    import tempfile
    rng=random.Random(seed);formula_checks=0; circuit_checks=0; sim_checks=0
    for i in range(trials):
        n=rng.randrange(1,7);cs=[[v if rng.getrandbits(1) else -v for v in rng.sample(range(1,n+1),rng.randrange(1,min(n,3)+1))] for _ in range(rng.randrange(4*n+1))]
        for p in POLICIES:
            r=cultivate(cs,n,policy=p,routes=[],store=False)
            assert r['verdict']==truth(cs,n) and verify(cs,n,r)
            formula_checks+=1
        s=spectral_sim(cs,n,steps=30,seed=i)
        assert s['evidence']['verdict']=='UNKNOWN' or checker.check(cs,n,s['evidence']);sim_checks+=1
    # Challenge circuit compilation independently for every input assignment.
    # Use the unoptimized original evaluator as the oracle, not compiler replay.
    for i in range(trials):
        n=3;g=[]
        for j in range(5):
            op=rng.choice(('const','not','and','or','xor'))
            a=[rng.randrange(2)] if op=='const' else [rng.choice((-1,1))*rng.randrange(1,n+j+1) for _ in range(1 if op=='not' else 2)]
            g.append([op]+a)
        spec=dict(inputs=n,gates=g,output=rng.choice((-1,1))*(n+len(g)))
        for opt in (False,True):
            cs,N,_=compile_circuit(spec,optimize=opt)
            for x in itertools.product((0,1),repeat=n):
                expect=circuit_value(spec,list(x));pinned=cs+[[v+1 if b else -v-1] for v,b in enumerate(x)]
                assert (truth(pinned,N)=='SAT')==expect
                circuit_checks+=1
    f=[[1,2],[-1,2]]; d=discover(f,2,'none',external=[[-2],[2]])
    assert d['accepted']==[[2]] and d['rejected']==1
    assert discover(f,2,cap=0)['budget_exhausted']
    assert cultivate(f,2,policy='none',routes=[],work=0)['verdict']=='UNKNOWN'
    for k in (1,2):
        sp=dict(slots=k,allowed=[list(range(k))]*2,conflicts=[[0,1]])
        r=solve_domain('schedule',sp,routes=[]);assert r['cnf_result']['verdict']==('UNSAT' if k==1 else 'SAT') and verify_domain(r)
    c=dict(inputs=2,gates=[['and',1,2],['and',1,2],['xor',3,4]],output=5)
    for sign in (1,-1):
        c['output']=5*sign;r=solve_domain('circuit',c,routes=[]);assert r['cnf_result']['verdict']==('UNSAT' if sign==1 else 'SAT') and verify_domain(r)
    assert compile_circuit(c)[2]['allocated_gate_variables'] < compile_circuit(c,False)[2]['allocated_gate_variables']
    with tempfile.TemporaryDirectory() as tmp:
        a=cultivate(f,2,archive=tmp,routes=[]);assert a['archive_key']
        b=cultivate(f,2,archive=tmp,routes=[]);assert b['source']=='archive' and verify(f,2,b)
        e=read_json(Path(tmp)/(a['archive_key']+'.json'));assert validate_entry(e)
        e['evidence']['model']=[0,0];assert not validate_entry(e)
        try:save_entry(tmp,e)
        except ValueError:pass
        else:raise AssertionError('corrupt evidence accepted')
        # Learned [2] from F is not valid for G; it must be rejected on transfer.
        g=[[-2]];r=cultivate(g,2,archive=tmp,policy='none',routes=[])
        assert r['verdict']=='SAT' and r['discovery']['rejected']>=1 and verify(g,2,r)
    assert microscope([[1,2],[2,3]],3)['width_upper_bound']==1
    assert not microscope([[1,2],[2,3]],3,0)['complete']
    return dict(status='PASS',version=VERSION,seed=seed,formula_decisions=formula_checks,circuit_projection_checks=circuit_checks,simulation_trials=sim_checks,schedule_cases=2,circuit_domain_cases=2,invalid_proposal='rejected',archive_reuse='PASS',corrupt_archive='rejected',invalid_cross_problem_fragment='rejected',budget='UNKNOWN',microscope='PASS',source_hashes=source_manifest())


def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='command',required=True)
    for name in ('cultivate','microscope','simulate','verify','circuit','schedule','verify-domain','import-evidence'):
        a=sub.add_parser(name);a.add_argument('file');a.add_argument('--out')
        if name in ('cultivate','circuit','schedule'):
            a.add_argument('--archive');a.add_argument('--policy',choices=POLICIES,default='short');a.add_argument('--recipe',help='use the frozen policy selected by a lab JSON report');a.add_argument('--proposals');a.add_argument('--simulate-steps',type=int,default=0);a.add_argument('--exact-only',action='store_true');a.add_argument('--work',type=int,default=2000000);a.add_argument('--seconds',type=float,default=15)
        if name=='verify':a.add_argument('record')
        if name=='import-evidence':a.add_argument('directory')
        if name=='simulate':a.add_argument('--steps',type=int,default=400);a.add_argument('--bits',type=int,default=8);a.add_argument('--noise',type=float,default=.01);a.add_argument('--seed',type=int,default=1)
    for name in ('selftest','lab','frontier','manifest'):
        a=sub.add_parser(name);a.add_argument('--out')
        if name=='selftest':a.add_argument('--trials',type=int,default=100)
        if name=='lab':a.add_argument('--count',type=int,default=12);a.add_argument('--seed',type=int,default=20261201)
    a=p.parse_args();name=a.command
    if name in ('cultivate','circuit','schedule'):
        policy=read_json(a.recipe)['selected'] if a.recipe else a.policy
        if policy not in POLICIES: p.error('invalid selected recipe')
        opts=dict(policy=policy,archive=a.archive,external=read_json(a.proposals) if a.proposals else (),simulation_steps=a.simulate_steps,routes=[] if a.exact_only else None,work=a.work,seconds=a.seconds)
        if name=='cultivate':cs,n=checker.read_cnf(a.file);r=cultivate(cs,n,**opts)
        else:r=solve_domain(name,read_json(a.file),**opts)
    elif name=='microscope':cs,n=checker.read_cnf(a.file);r=microscope(cs,n)
    elif name=='simulate':cs,n=checker.read_cnf(a.file);r=spectral_sim(cs,n,a.steps,a.seed,a.bits,a.noise)
    elif name=='verify':cs,n=checker.read_cnf(a.file);r=dict(verified=verify(cs,n,read_json(a.record)))
    elif name=='verify-domain':r=dict(verified=verify_domain(read_json(a.file)))
    elif name=='import-evidence':r=dict(key=save_entry(a.directory,read_json(a.file)))
    elif name=='selftest':r=selftest(a.trials)
    elif name=='lab':r=lab(a.seed,a.count)
    elif name=='frontier':r=frontier()
    else:r=dict(version=VERSION,files=source_manifest(),historical_modules=core.MANIFEST)
    s=json.dumps(r,indent=2,sort_keys=True)
    if a.out:Path(a.out).write_text(s+'\n',encoding='utf8')
    print(s)
    return int(name in ('verify','verify-domain') and not r['verified'])


if __name__=='__main__':raise SystemExit(main())
