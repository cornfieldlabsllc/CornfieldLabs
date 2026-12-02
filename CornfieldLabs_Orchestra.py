#!/usr/bin/env python3
"""CornfieldLabs Orchestra 1.3 | Modular add-on for Genesis 1.2.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
License: https://polyformproject.org/licenses/noncommercial/1.0.0
Commercial licensing: CornfieldLabsllc@gmail.com
Keep this file, CornfieldLabs.py (Genesis 1.2), and
cornfieldlabs_proof_checker.py in the same directory.
"""
import argparse
import hashlib
import json
import random
import sys
import time
from pathlib import Path
import CornfieldLabs as _base
import cornfieldlabs_proof_checker as _checker

# Read-only access to the historical engine registry. Do not modify the core.
if _base.VERSION != 'complete-1.2.0-genesis' or len(_base.MANIFEST) != 14:
    raise RuntimeError('Orchestra add-on requires the original Genesis 1.2 core')
for _name in _base.MANIFEST:
    _base._check_source(_name)
SOLVERS = _base.SOLVERS
solve = _base.solve
verify = _base.verify
main = _base.main
_validated = _base._validated
_digest_problem = _base._digest_problem
_check_model = _base._check_model
read_dimacs = _base.read_dimacs
_emit = _base._emit
VERSION = 'complete-1.3.0-orchestra-addon'
ORIGINAL_GENESIS_SHA256 = '29686893103e3336258618e2358159a755df7cfdf9fec0d14bbf733aba99858a'
_CHECKER_SHA256 = '28461111aee28b40c83d26db7535776e2ffbaa614ccde1731e49c6a1a59f0b80'
MANIFEST = dict(_base.MANIFEST)
_checker_path = Path(_checker.__file__)
if hashlib.sha256(_checker_path.read_bytes()).hexdigest() != _CHECKER_SHA256:
    raise RuntimeError('Portable checker source integrity mismatch')
MANIFEST['portable-checker'] = dict(filename='cornfieldlabs_proof_checker.py',
    description='Portable independent RUP and model checker', dependencies=(),
    sha256=_CHECKER_SHA256, bytes=_checker_path.stat().st_size)

def engine(version=_base.DEFAULT_ENGINE):
    return _checker if version == 'portable-checker' else _base.engine(version)

def _check_source(version):
    if version == 'portable-checker':
        raw = _checker_path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != _CHECKER_SHA256:
            raise RuntimeError('Portable checker source integrity mismatch')
        return raw.decode('utf-8')
    return _base._check_source(version)

# =============================================================================
# CORNFIELDLABS ORCHESTRA 1.3 | coordination and independent evidence
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# New code is independent implementation; RUP, unit propagation, component
# decomposition and portfolio scheduling are established techniques.
# =============================================================================
import collections as _oc
import subprocess as _osp
import tracemalloc as _otm
import tempfile as _otf
import os as _oos
import math as _omath

ORCHESTRA_VERSION = '1.3.0-orchestra'

class OrchestraLimit(Exception): pass

class OrchestraMeter:
    def __init__(self,work=2000000,seconds=15):
        if type(work) is not int or work<0 or not isinstance(seconds,(int,float)) or not _omath.isfinite(seconds) or seconds<=0:
            raise ValueError('invalid orchestra budget')
        self.work=0;self.cap=work;self.deadline=time.monotonic()+seconds
    def tick(self):
        self.work+=1
        if self.work>self.cap or time.monotonic()>=self.deadline: raise OrchestraLimit('coordinator budget exhausted')
    def remaining(self): return max(0,self.deadline-time.monotonic())


def _ojson(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def _ohash(x): return hashlib.sha256(_ojson(x).encode()).hexdigest()

class FlightRecorder:
    def __init__(self): self.events=[]
    def add(self,kind,**data):
        event=dict(index=len(self.events),previous=self.events[-1]['hash'] if self.events else '0'*64,kind=kind,data=data)
        event['hash']=_ohash(event);self.events.append(event)
    @staticmethod
    def valid(events):
        try:
            prev='0'*64
            for i,e in enumerate(events):
                if e['index']!=i or e['previous']!=prev or _ohash({k:v for k,v in e.items() if k!='hash'})!=e['hash']: return False
                prev=e['hash']
            return bool(events)
        except (TypeError,ValueError,KeyError): return False


def _opropagate(cs,decisions,tick):
    """Producer-side propagation: dictionary assignments, residual clauses."""
    a={}
    for l in decisions:
        tick();v=abs(l);b=int(l>0)
        if v in a and a[v]!=b:return None,a
        a[v]=b
    current=cs
    while True:
        residual=[]; units=[]
        for c in current:
            tick(); out=[]
            for l in c:
                tick();v=abs(l)
                if v not in a:out.append(l)
                elif a[v]==int(l>0):break
            else:
                if not out:return None,a
                if len(out)==1:units.append(out[0])
                residual.append(tuple(out))
        if not units:return tuple(sorted(set(residual))),a
        for l in units:
            v=abs(l);b=int(l>0)
            if v in a and a[v]!=b:return None,a
            a[v]=b
        current=residual


def _ocomponents(cs,tick):
    by=_oc.defaultdict(list)
    for i,c in enumerate(cs):
        for l in c:tick();by[abs(l)].append(i)
    unseen=set(range(len(cs)));out=[]
    while unseen:
        todo=[min(unseen)];unseen.remove(todo[0]);ids=[];vs=set()
        while todo:
            tick();i=todo.pop();ids.append(i)
            for l in cs[i]:
                v=abs(l)
                if v in vs:continue
                vs.add(v)
                for j in by[v]:
                    tick()
                    if j in unseen:unseen.remove(j);todo.append(j)
        labels=sorted(vs);mapping={v:i+1 for i,v in enumerate(labels)}
        local=tuple(sorted(tuple(sorted(mapping[abs(l)] if l>0 else -mapping[abs(l)] for l in cs[i])) for i in ids))
        out.append((labels,local))
    return sorted(out,key=lambda q:(len(q[0]),q[0]))


def microscope(clauses,n,tick=lambda:None):
    cs=engine('portable-checker').clean(clauses,n)
    counts=_oc.Counter(abs(l) for c in cs for l in c)
    groups=_oc.defaultdict(set)
    for c in cs:
        tick()
        if len(c) in (2,3):
            vs=tuple(sorted(map(abs,c)));mask=sum(1<<i for i,v in enumerate(vs) if -v in c);groups[vs].add(mask)
    parity_blocks=sum(sum({i for i in range(1<<len(vs)) if i.bit_count()%2==b}<=m for b in (0,1)) for vs,m in groups.items())
    comps=_ocomponents(cs,tick) if cs else []
    return dict(variables=n,active_variables=len(counts),clauses=len(cs),literal_count=sum(map(len,cs)),
                widths=dict(sorted(_oc.Counter(map(len,cs)).items())),two_sat=all(len(c)<=2 for c in cs),
                horn=all(sum(l>0 for l in c)<=1 for c in cs),dual_horn=all(sum(l<0 for l in c)<=1 for c in cs),
                parity_blocks=parity_blocks,component_sizes=sorted((len(v) for v,_ in comps),reverse=True),
                high_degree=[dict(variable=v,occurrences=c) for v,c in sorted(counts.items(),key=lambda p:(-p[1],p[0]))[:12]])


def _oplan(profile):
    """Deterministic, inspectable schedule, not a trained performance predictor."""
    if profile['two_sat'] or profile['parity_blocks']:
        first=['sat-v3','omega-prism-pinned','architecture-v2']
    elif profile['horn'] or profile['dual_horn']:
        first=['architecture-v2','omega-genesis','omega-v3']
    elif profile['active_variables']<=24:
        first=['omega-v3','omega-genesis','architecture-v2']
    else:first=['sat-v2','omega-genesis','architecture-v2']
    return first


def _ooptions(name):
    return {'spectral-v1':dict(max_restarts=2,steps_per_restart=400),
            'sat-v2':dict(restarts=2,steps=400), 'sat-v3':dict(cap=10,restarts=2,steps=400),
            'sat-v31':dict(max_nodes=10000,restarts=2,steps=400),
            'architecture-v1':dict(max_nodes=10000,restarts=2,steps=400),
            'architecture-v2':dict(max_nodes=10000,restarts=2,steps=400),
            'omega-v1':dict(max_width=200,max_pairs=10000,diagnostics=False),
            'omega-v2':dict(max_nodes=20000,max_work=200000),
            'omega-v3':dict(max_nodes=20000,max_work=200000),
            'omega-prism':dict(rank_limit=10), 'omega-prism-pinned':dict(rank_limit=10),
            'omega-genesis':dict(work_limit=200000,node_limit=20000,edge_limit=100000)}[name]


def _oworker():
    job=json.load(sys.stdin)
    # Optional process address-space limit on POSIX systems. No portable hard
    # memory limit is claimed for Android/Windows; Python allocation peak is
    # measured separately and excludes native allocation and interpreter startup.
    if job.get('memory_mb') is not None:
        import resource
        cap=job['memory_mb']*1024*1024
        resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
    _otm.start();start=time.perf_counter()
    try:
        r=solve(job['cs'],job['n'],job['engine'],**job['options'])
        out=dict(verdict=r['verdict'],model=r['model'],native_bytes=len(_ojson(r['native']).encode()),
                 source_sha256=r['source_sha256'])
    except Exception as e:out=dict(verdict='ERROR',error=type(e).__name__+': '+str(e)[:300])
    out['seconds']=time.perf_counter()-start;out['python_peak_bytes']=_otm.get_traced_memory()[1];_otm.stop()
    print(_ojson(out))


def _oattempt(name,cs,n,seconds,memory_mb=None):
    job=dict(engine=name,cs=cs,n=n,options=_ooptions(name),memory_mb=memory_mb)
    start=time.perf_counter()
    try:
        p=_osp.run([sys.executable,str(Path(__file__).resolve()),'_orchestra-worker'],input=_ojson(job),text=True,capture_output=True,timeout=seconds)
        if p.returncode:out=dict(verdict='ERROR',error=p.stderr[-500:] or f'worker exit {p.returncode}')
        else:out=json.loads(p.stdout)
    except _osp.TimeoutExpired:out=dict(verdict='UNKNOWN',reason='worker timeout')
    except (OSError,ValueError) as e:out=dict(verdict='ERROR',error=str(e)[:300])
    out.update(engine=name,wall_seconds=time.perf_counter()-start,options=job['options'])
    return out


def _oprove(cs,n,meter,max_nodes=20000):
    """Complete if allowed to finish. Iterative DPLL with RUP blocking clauses.
    At a conflicted decision prefix emit its negation; after both child prefixes
    close, emit the parent's negation. The checker does not execute this search.
    """
    stack=[((),False)];proof=[];nodes=0
    while stack:
        meter.tick();ds,joined=stack.pop()
        if joined:
            proof.append([-l for l in ds]);continue
        if nodes>=max_nodes:return dict(verdict='UNKNOWN',reason='proof node budget',nodes=nodes)
        nodes+=1
        rem,a=_opropagate(cs,ds,meter.tick)
        if rem is None:
            proof.append([-l for l in ds]);continue
        if not rem:return dict(verdict='SAT',model=[a.get(v,0) for v in range(1,n+1)],nodes=nodes)
        counts=_oc.Counter(l for c in rem for l in c)
        v=min({abs(l) for l in counts},key=lambda v:(-counts[v]-counts[-v],v))
        l=v if counts[v]>=counts[-v] else -v
        stack.extend([(ds,True),(ds+(-l,),False),(ds+(l,),False)])
    return dict(verdict='UNSAT',format='rup-v1',proof=proof,nodes=nodes)


def _ocache_load(path):
    if path is None:return {}
    try:
        p=Path(path)
        if p.stat().st_size>32*1024*1024:return {}
        data=json.loads(p.read_text(encoding='utf-8'))
        return data if isinstance(data,dict) else {}
    except (OSError,ValueError):return {}


def _ocache_save(path,data):
    if path is None:return
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=None
    try:
        with _otf.NamedTemporaryFile('w',encoding='utf-8',dir=p.parent,delete=False) as f:
            tmp=f.name;json.dump(data,f,sort_keys=True)
        _oos.replace(tmp,p);tmp=None
    finally:
        if tmp is not None:Path(tmp).unlink(missing_ok=True)


def orchestrate(clauses,n,*,work=2000000,seconds=15,route_seconds=3.0,max_nodes=20000,
                routes=None,cache_path=None,proposals=(),memory_mb=None):
    """Verified portfolio: only a checked original witness or RUP proof is final.
    Legacy UNSAT reports are hints until an independent certificate is built.
    External proposals are candidate implied clauses, not executable code.
    """
    original=_validated(clauses,n);checker=engine('portable-checker');cs=checker.clean(original,n)
    if type(max_nodes) is not int or max_nodes<0 or not isinstance(route_seconds,(int,float)) or not _omath.isfinite(route_seconds) or route_seconds<=0:raise ValueError('invalid route budget')
    if routes is not None and (not isinstance(routes,(tuple,list)) or any(r not in SOLVERS for r in routes)):raise ValueError('unknown portfolio route')
    if memory_mb is not None and (type(memory_mb) is not int or memory_mb<=0):raise ValueError('invalid worker memory budget')
    meter=OrchestraMeter(work,seconds);rec=FlightRecorder();start=time.perf_counter();cache=_ocache_load(cache_path);hits=0
    rec.add('input',problem_sha256=_digest_problem(original,n),n=n,clauses=len(original),version=ORCHESTRA_VERSION)
    accepted=[];attempts=[];profile=None
    def finish(evidence,reason=None):
        nonlocal hits
        if evidence['verdict']!='UNKNOWN':
            if not checker.check(original,n,evidence,meter.tick):raise AssertionError('original evidence rejected')
        rec.add('decision',verdict=evidence['verdict'],evidence_sha256=_ohash(evidence),reason=reason)
        try:_ocache_save(cache_path,cache)
        except OSError as e:rec.add('cache_write_error',message=str(e)[:200])
        return dict(version=ORCHESTRA_VERSION,problem_sha256=_digest_problem(original,n),verdict=evidence['verdict'],evidence=evidence,
                    reason=reason,profile=profile,ledger=rec.events,attempts=attempts,cache_hits=hits,work=meter.work,
                    seconds=time.perf_counter()-start,evidence_bytes=len(_ojson(evidence).encode()),
                    verified=evidence['verdict']!='UNKNOWN')
    try:
        profile=microscope(cs,n,meter.tick);rec.add('profile',profile=profile)
        db=list(cs)
        for candidate in proposals:
            meter.tick()
            try:
                c=checker.clean([candidate],n)
                if not c or not checker.rup(db,c[0],meter.tick):raise ValueError('not RUP')
                clause=list(c[0]);accepted.append(clause);db.append(c[0]);rec.add('proposal',state='VERIFIED',clause=clause)
            except (TypeError,ValueError):rec.add('proposal',state='UNPROVED',candidate=repr(candidate)[:500])
        rem,a=_opropagate(tuple(db),(),meter.tick)
        rec.add('unit_reduction',assignments=sorted(a.items()),residual_sha256=_ohash(rem),conflict=rem is None)
        if rem is None:return finish(dict(verdict='UNSAT',format='rup-v1',proof=accepted+[[]]))
        model=[a.get(v,0) for v in range(1,n+1)];components=_ocomponents(rem,meter.tick)
        rec.add('decomposition',components=[dict(labels=labels,clauses=local) for labels,local in components])
        unresolved=False
        for labels,local in components:
            meter.tick();k=len(labels);key=_ohash([k,local]);ev=cache.get(key)
            if ev is not None and checker.check(local,k,ev,meter.tick):
                hits+=1;rec.add('fragment_reuse',key=key,labels=labels,verdict=ev['verdict'])
            else:
                ev=None;cache.pop(key,None)
                plan=list(routes) if routes is not None else _oplan(microscope(local,k,meter.tick))
                rec.add('schedule',key=key,routes=plan,labels=labels)
                for route in plan:
                    meter.tick();left=min(route_seconds,meter.remaining())
                    if left<=0:raise OrchestraLimit('time budget')
                    att=_oattempt(route,local,k,left,memory_mb);attempts.append(att);rec.add('route',key=key,attempt=att)
                    if att['verdict']=='SAT':
                        proposed=dict(verdict='SAT',model=att['model'])
                        if checker.check(local,k,proposed,meter.tick):ev=proposed;break
                    if att['verdict']=='UNSAT':break # exact certification next, not acceptance
                if ev is None:
                    ev=_oprove(local,k,meter,max_nodes);rec.add('proof_search',key=key,verdict=ev['verdict'],nodes=ev['nodes'])
                if ev['verdict']!='UNKNOWN':
                    if not checker.check(local,k,ev,meter.tick):raise AssertionError('component evidence rejected')
                    cache[key]=ev;rec.add('fragment_verified',key=key,evidence_sha256=_ohash(ev),verdict=ev['verdict'])
            if ev['verdict']=='UNKNOWN':unresolved=True;continue
            if ev['verdict']=='SAT':
                for v,b in zip(labels,ev['model']):model[v-1]=b
            else:
                def lift(c):return [labels[abs(l)-1] if l>0 else -labels[abs(l)-1] for l in c]
                # Unit-reduced clauses are RUP consequences of the original plus
                # accepted proposals. Lift the component proof to original labels.
                proof=accepted+[lift(c) for c in local]+[lift(c) for c in ev['proof']]
                rec.add('proof_lift',key=key,clauses=len(proof))
                return finish(dict(verdict='UNSAT',format='rup-v1',proof=proof))
        if unresolved:return finish(dict(verdict='UNKNOWN'),'one or more components unresolved')
        return finish(dict(verdict='SAT',model=model))
    except OrchestraLimit as e:return finish(dict(verdict='UNKNOWN'),str(e))


def verify_orchestra(clauses,n,record):
    """Validate original proof/model, input binding, and ledger hash continuity.
    The ledger is a record, not an authenticated transcript of worker execution.
    """
    try:
        cs=_validated(clauses,n);ev=record['evidence'];events=record['ledger']
        if record['problem_sha256']!=_digest_problem(cs,n) or record['verdict']!=ev['verdict'] or not FlightRecorder.valid(events):return False
        decisions=[e['data'] for e in events if e['kind']=='decision']
        return (events[0]['kind']=='input' and events[0]['data']['problem_sha256']==record['problem_sha256'] and
                len(decisions)==1 and decisions[0]['evidence_sha256']==_ohash(ev) and decisions[0]['verdict']==ev['verdict'] and
                engine('portable-checker').check(cs,n,ev))
    except (KeyError,TypeError,ValueError,IndexError):return False


def replay_orchestra(clauses,n,record):
    """Replay deterministic input reduction and decomposition; verify evidence.
    Worker timing/search history is logged, not independently reconstructible.
    """
    try:
        clauses=_validated(clauses,n)
        if not verify_orchestra(clauses,n,record):return False
        ck=engine('portable-checker');db=list(ck.clean(clauses,n));events=record['ledger']
        for e in events:
            if e['kind']=='proposal' and e['data']['state']=='VERIFIED':
                c=tuple(e['data']['clause'])
                if ck.clean([c],n)!=(c,) or not ck.rup(db,c):return False
                db.append(c)
        rem,a=_opropagate(tuple(db),(),lambda:None)
        reductions=[e['data'] for e in events if e['kind']=='unit_reduction']
        expected=dict(assignments=[list(t) for t in sorted(a.items())],residual_sha256=_ohash(rem),conflict=rem is None)
        if len(reductions)!=1 or _ojson(reductions[0])!=_ojson(expected):return False
        groups=[e['data'] for e in events if e['kind']=='decomposition']
        if rem is None:return not groups
        expected=dict(components=[dict(labels=v,clauses=c) for v,c in _ocomponents(rem,lambda:None)])
        return len(groups)==1 and _ojson(groups[0])==_ojson(expected)
    except (KeyError,TypeError,ValueError,IndexError):return False


def coloring_problem(vertices,edges,colors):
    if type(vertices) is not int or vertices<0 or type(colors) is not int or colors<1:raise ValueError('invalid graph')
    es=[]
    for edge in edges:
        u,v=edge
        if any(type(x) is not int or not 0<=x<vertices for x in (u,v)):raise ValueError('invalid edge')
        es.append((u,v))
    def var(v,c):return v*colors+c+1
    cs=[]
    for v in range(vertices):
        cs.append([var(v,c) for c in range(colors)])
        for c in range(colors):
            for d in range(c+1,colors):cs.append([-var(v,c),-var(v,d)])
    for u,v in es:
        for c in range(colors):cs.append([-var(u,c),-var(v,c)])
    return cs,vertices*colors,es


def solve_coloring(vertices,edges,colors,**opts):
    cs,n,es=coloring_problem(vertices,edges,colors);r=orchestrate(cs,n,**opts);assignment=None
    if r['verdict']=='SAT':
        x=r['evidence']['model'];assignment=[next(c for c in range(colors) if x[v*colors+c]) for v in range(vertices)]
        if any(assignment[u]==assignment[v] for u,v in es):raise AssertionError('coloring witness failed')
    return dict(domain='graph-coloring',vertices=vertices,edges=es,colors=colors,assignment=assignment,cnf_result=r)


def verify_coloring(record):
    try:
        cs,n,es=coloring_problem(record['vertices'],record['edges'],record['colors']);r=record['cnf_result']
        if not verify_orchestra(cs,n,r):return False
        if r['verdict']=='UNSAT':return record['assignment'] is None
        a=record['assignment'];k=record['colors'];x=r['evidence']['model']
        return (len(a)==record['vertices'] and all(type(c) is int and 0<=c<k and x[v*k+c]==1 for v,c in enumerate(a)) and all(a[u]!=a[v] for u,v in es))
    except (KeyError,TypeError,ValueError,IndexError):return False


def orchestra_benchmark(seed=20261201,trials=8,routes=('sat-v3','omega-v3','omega-genesis','architecture-v2'),route_seconds=3.0):
    rng=random.Random(seed);cases=[]
    for i in range(trials):
        n=5+i%5;cs=[[v if rng.getrandbits(1) else -v for v in rng.sample(range(1,n+1),3)] for _ in range(round(4.26*n))];cases.append(('random3',n,cs))
    cases.extend([('units',3,[[1],[-1,2],[-2,3]]),('contradiction',2,[[1,2],[1,-2],[-1,2],[-1,-2]]),('components',4,[[1,2],[-1,2],[3,4],[-3,4]])])
    records=[]
    for idx,(family,n,cs) in enumerate(cases):
        truth='SAT' if any(_check_model(cs,n,[(x>>i)&1 for i in range(n)]) for x in range(1<<n)) else 'UNSAT'
        r=orchestrate(cs,n,route_seconds=route_seconds)
        ok=verify_orchestra(cs,n,r)
        records.append(dict(case=idx,family=family,n=n,clauses=cs,reference=truth,engine='orchestra',verdict=r['verdict'],verified=ok,wall_seconds=r['seconds'],evidence_bytes=r['evidence_bytes'],proof_clauses=len(r['evidence'].get('proof',[])),worker_python_peak_bytes=max((a['python_peak_bytes'] for a in r['attempts'] if 'python_peak_bytes' in a),default=None),work=r['work']))
        for name in routes:
            a=_oattempt(name,cs,n,route_seconds);ok=a['verdict']=='SAT' and _check_model(cs,n,a.get('model'))
            records.append(dict(case=idx,family=family,n=n,clauses=cs,reference=truth,**a,verified=ok,verification_scope='SAT witness only; native UNSAT compared with exhaustive reference'))
    summary={}
    for name in ('orchestra',)+tuple(routes):
        rs=[r for r in records if r['engine']==name]
        summary[name]=dict(cases=len(rs),correct=sum(r['verdict']==r['reference'] for r in rs),incorrect=sum(r['verdict'] in ('SAT','UNSAT') and r['verdict']!=r['reference'] for r in rs),unknown=sum(r['verdict']=='UNKNOWN' for r in rs),errors=sum(r['verdict']=='ERROR' for r in rs),wall_seconds=sum(r['wall_seconds'] for r in rs),worker_python_peak_bytes=max((v for r in rs if (v:=r.get('worker_python_peak_bytes',r.get('python_peak_bytes'))) is not None),default=None),evidence_bytes=sum(r.get('evidence_bytes',0) for r in rs) if name=='orchestra' else None,native_bytes=sum(r.get('native_bytes',0) for r in rs) if name!='orchestra' else None)
    return dict(version=ORCHESTRA_VERSION,seed=seed,route_seconds=route_seconds,summary=summary,records=records,source_hashes={k:v['sha256'] for k,v in MANIFEST.items()},memory_scope='worker traced Python allocations only; not total RSS or coordinator memory')


def orchestra_selftest(trials=80,seed=9321):
    rng=random.Random(seed);count=0;ck=engine('portable-checker')
    for i in range(trials):
        n=rng.randrange(8);cs=[[v if rng.getrandbits(1) else -v for v in rng.sample(range(1,n+1),rng.randint(0 if i%3==0 or n==0 else 1,min(4,n)))] for _ in range(rng.randrange(4*n+2))]
        expected='SAT' if any(_check_model(cs,n,[(x>>j)&1 for j in range(n)]) for x in range(1<<n)) else 'UNSAT'
        r=orchestrate(cs,n,routes=[]);assert r['verdict']==expected and verify_orchestra(cs,n,r) and replay_orchestra(cs,n,r);count+=1
    unsat=[[1,2],[1,-2],[-1,2],[-1,-2]]
    # Add forced variable to force certificate lifting after unit reduction.
    lift=[[3]]+[[-3]+c for c in unsat]
    r=orchestrate(lift,3,routes=[]);assert r['verdict']=='UNSAT' and replay_orchestra(lift,3,r)
    bad=json.loads(_ojson(r));bad['evidence']['proof']=[[1],[]];assert not verify_orchestra(lift,3,bad)
    assert not ck.check([[1]],1,dict(verdict='UNSAT',format='rup-v1',proof=[[]]))
    bad=json.loads(_ojson(r));bad['ledger'][0]['data']['n']=99;assert not verify_orchestra(lift,3,bad)
    assert orchestrate(unsat,2,routes=[],work=0)['verdict']=='UNKNOWN'
    p=orchestrate([[1,2],[-1,2]],2,routes=[],proposals=[[2],[-2]])
    # [2] is implied by unit propagation under its negation; [-2] is not.
    assert p['verdict']=='SAT' and [e['data']['state'] for e in p['ledger'] if e['kind']=='proposal']==['VERIFIED','UNPROVED']
    with _otf.TemporaryDirectory() as tmp:
        path=str(Path(tmp)/'cache.json');f=[[1,2],[-1,2]]
        a=orchestrate(f,2,routes=[],cache_path=path);b=orchestrate([[3,4],[-3,4]],4,routes=[],cache_path=path)
        assert a['verdict']==b['verdict']=='SAT' and b['cache_hits']==1
        d=json.loads(Path(path).read_text());next(iter(d.values()))['model']=[0,0];Path(path).write_text(_ojson(d));c=orchestrate(f,2,routes=[],cache_path=path);assert c['cache_hits']==0 and c['verdict']=='SAT'
        u=orchestrate(unsat,2,routes=[],cache_path=path);w=orchestrate([[l+2 if l>0 else l-2 for l in c] for c in unsat],4,routes=[],cache_path=path)
        assert u['verdict']==w['verdict']=='UNSAT' and w['cache_hits']==1
    for k in (2,3):
        g=solve_coloring(3,[(0,1),(1,2),(0,2)],k,routes=[]);assert g['cnf_result']['verdict']==('UNSAT' if k==2 else 'SAT') and verify_coloring(g)
    # Actually exercise the subprocess and scheduling interface.
    f=[[1,2],[-1,2]];r=orchestrate(f,2,route_seconds=3);assert r['verdict']=='SAT' and r['attempts'] and verify_orchestra(f,2,r)
    return dict(status='PASS',exhaustive_formulas=count,certificate_lift='PASS',corrupted_proof='rejected',corrupted_ledger='rejected',budget='UNKNOWN',proposals='PASS',cache_reuse_and_corruption='PASS',graph_coloring='PASS',worker='PASS',seed=seed)


# Preserve existing CLI and APIs. New commands are explicitly opt-in.
_legacy_main=main
_legacy_verify=verify

def verify(clauses,n,record):
    if isinstance(record,dict) and record.get('version')==ORCHESTRA_VERSION:return verify_orchestra(clauses,n,record)
    return _legacy_verify(clauses,n,record)


def orchestra_main():
    if len(sys.argv)>1 and sys.argv[1]=='_orchestra-worker':_oworker();return 0
    commands=('orchestra','microscope','replay','export-checker','orchestra-lab','orchestra-test','coloring','verify-coloring','archive','verify')
    if len(sys.argv)>1 and sys.argv[1] not in commands and sys.argv[1] not in ('-h','--help'):return _legacy_main()
    p=argparse.ArgumentParser(description='CornfieldLabs Orchestra research coordination')
    sub=p.add_subparsers(dest='command',required=True)
    s=sub.add_parser('orchestra');s.add_argument('cnf');s.add_argument('--work',type=int,default=2000000);s.add_argument('--seconds',type=float,default=15);s.add_argument('--route-seconds',type=float,default=3.0);s.add_argument('--max-nodes',type=int,default=20000);s.add_argument('--memory-mb',type=int);s.add_argument('--routes',nargs='*',choices=SOLVERS);s.add_argument('--cache');s.add_argument('--proposals');s.add_argument('--out')
    m=sub.add_parser('microscope');m.add_argument('cnf');m.add_argument('--out')
    r=sub.add_parser('replay');r.add_argument('cnf');r.add_argument('record')
    v=sub.add_parser('verify');v.add_argument('cnf');v.add_argument('record')
    e=sub.add_parser('export-checker');e.add_argument('filename')
    b=sub.add_parser('orchestra-lab');b.add_argument('--trials',type=int,default=8);b.add_argument('--seed',type=int,default=20261201);b.add_argument('--route-seconds',type=float,default=3.0);b.add_argument('--out')
    t=sub.add_parser('orchestra-test');t.add_argument('--trials',type=int,default=80);t.add_argument('--out')
    c=sub.add_parser('coloring');c.add_argument('graph');c.add_argument('--out')
    v=sub.add_parser('verify-coloring');v.add_argument('record')
    a=sub.add_parser('archive');a.add_argument('--out')
    args=p.parse_args();cmd=args.command
    if cmd=='orchestra':
        cs,n=read_dimacs(args.cnf);proposals=json.loads(Path(args.proposals).read_text()) if args.proposals else []
        _emit(orchestrate(cs,n,work=args.work,seconds=args.seconds,route_seconds=args.route_seconds,max_nodes=args.max_nodes,routes=args.routes,cache_path=args.cache,proposals=proposals,memory_mb=args.memory_mb),args.out)
    elif cmd=='microscope':cs,n=read_dimacs(args.cnf);_emit(microscope(cs,n),args.out)
    elif cmd=='verify':
        cs,n=read_dimacs(args.cnf);ok=verify(cs,n,json.loads(Path(args.record).read_text()));_emit(dict(verified=ok));return int(not ok)
    elif cmd=='replay':
        cs,n=read_dimacs(args.cnf);ok=replay_orchestra(cs,n,json.loads(Path(args.record).read_text()));_emit(dict(verified=ok));return int(not ok)
    elif cmd=='export-checker':
        path=Path(args.filename);src=_check_source('portable-checker')
        if path.exists() and path.read_text()!=src:raise FileExistsError(str(path))
        path.write_text(src,encoding='utf-8');_emit(dict(file=str(path),sha256=MANIFEST['portable-checker']['sha256']))
    elif cmd=='orchestra-lab':
        if args.trials<0:p.error('trials must be nonnegative')
        _emit(orchestra_benchmark(args.seed,args.trials,route_seconds=args.route_seconds),args.out)
    elif cmd=='orchestra-test':
        if args.trials<0:p.error('trials must be nonnegative')
        _emit(orchestra_selftest(args.trials),args.out)
    elif cmd=='coloring':
        g=json.loads(Path(args.graph).read_text());_emit(solve_coloring(g['vertices'],g['edges'],g['colors']),args.out)
    elif cmd=='verify-coloring':
        ok=verify_coloring(json.loads(Path(args.record).read_text()));_emit(dict(verified=ok));return int(not ok)
    elif cmd=='archive':
        _emit(dict(version=VERSION,modules=MANIFEST,original_module_count=14,original_bundle_sha256=ORIGINAL_GENESIS_SHA256,actual_core_sha256=hashlib.sha256(Path(_base.__file__).read_bytes()).hexdigest(),release_history=[dict(version='complete-1.2.0-genesis',status='preserved modules'),dict(version=ORCHESTRA_VERSION,status='coordination, portable RUP evidence, audit ledger, structural scheduler and benchmark lab')],bundle_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),research_status='universal polynomial-time SAT not established'),args.out)
    return 0

if __name__ == '__main__':
    raise SystemExit(orchestra_main())
