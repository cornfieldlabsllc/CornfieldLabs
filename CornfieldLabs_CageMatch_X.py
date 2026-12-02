#!/usr/bin/env python3
"""CornfieldLabs Cage Match X | Grand Tournament.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Place next to Cage Match, CornfieldLabs, ProofBridge, Classics X and Hardy.
No external dependencies required. Optional --pysat adds an installed Glucose4.
Default: balanced two-budget tournament. --full: 1280 paired trials.
Championship includes references; cornfield-only excludes them.
POSIX fork isolates trials after equal common preload; spawn elsewhere includes
startup overhead. The clock includes computation, verification and result IPC.
"""
import argparse
import collections
import hashlib
import itertools
import json
import math
import multiprocessing as mp
import os
from pathlib import Path
import random
import statistics
import sys
import time

import CornfieldLabs_CageMatch as old
import CornfieldLabs_Hardy as hardy
import CornfieldLabs_ProofBridge as pb
import CornfieldLabs_Classics_X as cx
import CornfieldLabs_Hardy_Parity as hp
import CornfieldLabs as core
import cornfieldlabs_structural_checker as structural
import cornfieldlabs_proof_checker as portable_module

BASE = old.ENGINES + ['cdcl-rup']
PORTFOLIOS = ['championship','cornfield-only']
CORNFIELD_ENGINES = [e for e in old.ENGINES if e != 'dpll-rup']
GOOD = {'SAT','UNSAT'}
VERSION = '1.0.0'


def cdcl(cs, n):
    """Reference CDCL: first-UIP resolution, activity, nonchronological
    backjumping. Full clause scans, no industrial watched-literal optimizations.
    Every learned clause is exported as RUP and checked outside the solver.
    """
    db = []
    for c in cs:
        s = set(c)
        if not any(-l in s for l in s): db.append(tuple(sorted(s)))
    val = [0]*(n+1); lev = [0]*(n+1); reason = [None]*(n+1)
    trail = []; cuts = []; proof = []
    activity = collections.Counter(abs(l) for c in db for l in c)
    bump = 1.0
    def litval(l): return val[abs(l)] if l>0 else -val[abs(l)]
    def put(l, why):
        v=abs(l); val[v]=1 if l>0 else -1; lev[v]=len(cuts); reason[v]=why; trail.append(l)
    def propagate():
        while True:
            changed=False
            for c in db:
                if any(litval(l)==1 for l in c): continue
                free=[l for l in c if litval(l)==0]
                if not free: return c
                if len(free)==1: put(free[0], c); changed=True
            if not changed: return None
    def backjump(k):
        if len(cuts)<=k: return
        cut=cuts[k]
        for l in trail[cut:]:
            v=abs(l); val[v]=0; lev[v]=0; reason[v]=None
        del trail[cut:]; del cuts[k:]
    while True:
        conflict=propagate()
        if conflict is not None:
            if not cuts:
                proof.append([]); return dict(verdict='UNSAT',format='rup-v1',proof=proof)
            learned=set(conflict); level=len(cuts)
            while sum(lev[abs(l)]==level for l in learned)>1:
                p=next(l for l in reversed(trail) if -l in learned and lev[abs(l)]==level)
                why=reason[abs(p)]
                if why is None: raise RuntimeError('invalid implication graph')
                learned.remove(-p); learned.update(l for l in why if l!=p)
            if any(-l in learned for l in learned): raise RuntimeError('tautological UIP')
            pivot=next(l for l in learned if lev[abs(l)]==level)
            jump=max((lev[abs(l)] for l in learned if l!=pivot),default=0)
            c=tuple(sorted(learned)); proof.append(list(c)); db.append(c)
            for l in c: activity[abs(l)]+=bump
            bump*=1.05
            if bump>1e80:
                for v in activity: activity[v]*=1e-80
                bump*=1e-80
            backjump(jump); put(pivot,c)
        else:
            if all(any(litval(l)==1 for l in c) for c in db):
                return dict(verdict='SAT',model=[int(v==1) for v in val[1:]])
            v=max((v for v in range(1,n+1) if not val[v]),key=lambda v:(activity[v],-v))
            cuts.append(len(trail)); put(v,None)


def external_cdcl(cs,n):
    from pysat.solvers import Glucose4
    with Glucose4(bootstrap_with=cs,with_proof=True) as s:
        if s.solve():
            model={abs(l):int(l>0) for l in s.get_model()}
            return dict(verdict='SAT',model=[model.get(v,0) for v in range(1,n+1)])
        # Accept only the addition subset, ignoring deletion lines (sound but
        # stronger database). Non-RUP DRAT additions are rejected by Hardy.
        proof=[]
        for line in s.get_proof() or []:
            fields=line.split()
            if not fields or fields[0]=='d': continue
            nums=list(map(int,fields))
            if nums[-1]!=0: raise ValueError('malformed external proof')
            proof.append(nums[:-1])
        if not proof or proof[-1]!=[]: proof.append([])
        return dict(verdict='UNSAT',format='rup-v1',proof=proof)


def features(c):
    cs=c['cs']; n=c['n']; m=len(cs); lengths=collections.Counter(map(len,cs))
    # Observable features only: no benchmark labels or known outcomes.
    if any(len(x)==0 for x in cs) or lengths[1]: bucket='unit'
    elif max(lengths,default=0)>=4 and lengths[2]>=m*.60: bucket='binary-wide'
    elif max(lengths,default=0)>=4: bucket='wide'
    elif lengths[2]>=m*.75: bucket='binary'
    elif lengths[3]>=m*.85: bucket='ternary-dense' if m/max(n,1)>=3.5 else 'ternary-sparse'
    else: bucket='mixed'
    return dict(bucket=bucket,n=n,m=m,ratio=m/max(n,1),lengths=dict(lengths))


def make_cases(seed, count):
    r=random.Random(seed); cases=[]
    # Repeat across independently relabeled instances, with both truth values
    # where known. Unknown random labels are never assigned a guessed verdict.
    for i in range(count):
        k=i//8; kind=i%8; sign=True
        if kind==0:
            p=4+k%4; data=pb.pigeonhole(p,p-1); expected='UNSAT'; family='php-unsat'; sign=False
        elif kind==1:
            p=4+k%4; data=pb.pigeonhole(p,p); expected='SAT'; family='php-sat'; sign=False
        elif kind in (2,3):
            side=3+k%4; odd=kind==2
            data=cx.graph_formula(side*side,cx.grid(side),odd=odd)
            expected='UNSAT' if odd else 'SAT'; family='grid-'+('odd' if odd else 'even')
        elif kind==4:
            w=5+k%4; data=(cx.parity(list(range(1,w+1)),0)+cx.parity(list(range(1,w+1)),1),w); expected='UNSAT'; family='wide-xor'
        elif kind in (5,6):
            n=12+4*(k%5); planted=kind==5; x=[r.randrange(2) for _ in range(n)]; cs=[]
            for _ in range(round(n*4.26)):
                c=[v*r.choice((-1,1)) for v in r.sample(range(1,n+1),3)]
                if planted and not any(x[abs(l)-1]==int(l>0) for l in c): c[0]=-c[0]
                cs.append(c)
            data=(cs,n); expected='SAT' if planted else None; family='random-planted' if planted else 'random-3sat'
        else:
            n=4+k%5; data=([[1]]+[[-v,v+1] for v in range(1,n)]+[[-n]],n); expected='UNSAT'; family='unit-chain'
        cs,n=data; cs=cx.scramble(cs,n,r.randrange(1<<30),signed=sign)
        cases.append(dict(name=f'{i:03d}-{family}',family=family,cs=cs,n=n,expected=expected))
    return cases


def run_engine(engine,c):
    if engine not in ('cdcl-rup','glucose4-rup'): return old.worker(engine,c)
    t=time.perf_counter(); ev=(cdcl if engine=='cdcl-rup' else external_cdcl)(c['cs'],c['n']); s=time.perf_counter()-t
    t=time.perf_counter(); ok=hardy.check(c['cs'],c['n'],ev); v=ev['verdict']; status=v if ok else 'UNVERIFIED'
    if ok and c['expected'] and v!=c['expected']:status='MISMATCH'
    return dict(status=status,reported=v,verification='model' if v=='SAT' else 'portable-rup-v1',solve_s=s,check_s=time.perf_counter()-t,record=ev if ok else None)


def child(engine,c,path,mem):
    try:
        if mem and os.name=='posix':
            import resource
            cap=mem*1024*1024; resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
        r=run_engine(engine,c)
    except MemoryError: r=dict(status='MEMORY_LIMIT')
    except BaseException as e: r=dict(status='ERROR',detail=repr(e))
    if os.name=='posix':
        import resource
        r['peak_rss_mib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(1024**(2 if sys.platform=='darwin' else 1))
    Path(path).write_text(json.dumps(r,separators=(',',':')))


def trial(ctx,e,c,budget,mem,path):
    t=time.perf_counter(); path.unlink(missing_ok=True)
    p=ctx.Process(target=child,args=(e,c,str(path),mem)); p.start(); p.join(max(0,budget-(time.perf_counter()-t)))
    if p.is_alive():
        p.kill(); p.join(); r=dict(status='TIMEOUT')
    elif p.exitcode!=0: r=dict(status='ERROR',detail=f'worker exit {p.exitcode}')
    else:
        try:r=json.loads(path.read_text())
        except (OSError,ValueError):r=dict(status='ERROR',detail='missing or invalid worker output')
    wall=time.perf_counter()-t; p.close()
    # A late success is not a completion within the budget. Retain status.
    if wall>budget and r.get('status') in GOOD: r=dict(status='TIMEOUT',late_status=r['status'],peak_rss_mib=r.get('peak_rss_mib'))
    r['wall_s']=wall; return r


def fit(train,engines):
    def order(rows):
        def key(e):
            rr=[x for x in rows if x['engine']==e]; good=[x for x in rr if x['status'] in GOOD]
            portable=[x for x in good if x.get('verification')!='native-replay']
            return (-len(good)/max(1,len(rr)),-len(portable)/max(1,len(rr)),statistics.median([x['wall_s'] for x in good]) if good else math.inf,e)
        return sorted(engines,key=key)
    return {'default':order(train),**{b:order([r for r in train if r['bucket']==b]) for b in sorted({r['bucket'] for r in train})}}


def portfolio(ctx,c,budget,mem,tmp,policy):
    t=time.perf_counter(); attempts=[]; best=None
    order=policy.get(features(c)['bucket'],policy['default'])[:3]
    for i,e in enumerate(order):
        remaining=budget-(time.perf_counter()-t)
        if remaining<=0:break
        # Reserve time for fallbacks, but let the last route use all remainder.
        share=remaining*(.60 if i==0 else .65 if i==1 else 1.0)
        r=trial(ctx,e,c,share,mem,tmp); attempts.append(dict(engine=e,status=r['status'],wall_s=r['wall_s'],peak_rss_mib=r.get('peak_rss_mib')))
        if r['status'] in GOOD or r['status'] in ('MISMATCH','UNVERIFIED'):
            best=r; best['selected_engine']=e; break
    wall=time.perf_counter()-t
    if best is None:best=dict(status='TIMEOUT' if any(x['status']=='TIMEOUT' for x in attempts) else 'UNKNOWN' if all(x['status']=='UNKNOWN' for x in attempts) else 'ERROR')
    if wall>budget and best['status'] in GOOD: best=dict(status='TIMEOUT',late_status=best['status'])
    rss=[x['peak_rss_mib'] for x in attempts if x['peak_rss_mib'] is not None]
    best.update(wall_s=wall,attempts=attempts,peak_rss_mib=max(rss) if rss else None);return best


def selftest(trials=500,seed=20261201):
    r=random.Random(seed); counts=collections.Counter()
    for _ in range(trials):
        n=r.randint(1,7); cs=[[r.choice((-1,1))*v for v in r.sample(range(1,n+1),r.randint(0,n))] for _ in range(r.randint(0,5*n))]
        truth=any(all(any(x[abs(l)-1]==int(l>0) for l in c) for c in cs) for x in itertools.product((0,1),repeat=n))
        ev=cdcl(cs,n); assert hardy.check(cs,n,ev) and (ev['verdict']=='SAT')==truth
        counts[ev['verdict']]+=1; counts['learned_clauses']+=len(ev.get('proof',[]))
    # Nontrivial branching controls, avoiding immediate empty/unit conflicts.
    for _ in range(trials):
        n=r.randint(3,8); cs=[[v*r.choice((-1,1)) for v in r.sample(range(1,n+1),3)] for _ in range(round(4.5*n))]
        truth=any(all(any(x[abs(l)-1]==int(l>0) for l in c) for c in cs) for x in itertools.product((0,1),repeat=n))
        ev=cdcl(cs,n); assert hardy.check(cs,n,ev) and (ev['verdict']=='SAT')==truth
        counts[ev['verdict']]+=1; counts['learned_clauses']+=len(ev.get('proof',[]))
    return dict(counts)


def compare_history(paths):
    def read(path):
        rows=[json.loads(x) for x in (Path(path)/'trials.jsonl').read_text().splitlines()]
        return {(r['input_sha256'],r['budget_s'],r['engine']):r for r in rows if r['phase']=='test'}
    a,b=map(read,paths); keys=a.keys()&b.keys(); print('Matched trials:',len(keys))
    for e in sorted({k[2] for k in keys}):
        kk=[k for k in keys if k[2]==e]; gain=sum(a[k]['status'] not in GOOD and b[k]['status'] in GOOD for k in kk); loss=sum(a[k]['status'] in GOOD and b[k]['status'] not in GOOD for k in kk)
        paired=[b[k]['wall_s']/a[k]['wall_s'] for k in kk if a[k]['status'] in GOOD and b[k]['status'] in GOOD and a[k]['wall_s']>0]
        print(e, 'matched',len(kk),'gains',gain,'losses',loss,'median new/old wall',statistics.median(paired) if paired else 'n/a')
    print('Compare manifests and machine conditions before attributing changes to software.')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='cage_match_x_evidence');p.add_argument('--seed',type=int,default=20261201);p.add_argument('--cases',type=int);p.add_argument('--train-cases',type=int,default=8);p.add_argument('--budgets',nargs='+',type=float);p.add_argument('--memory-mb',type=int,default=512);p.add_argument('--full',action='store_true');p.add_argument('--pysat',action='store_true');p.add_argument('--selftest',action='store_true');p.add_argument('--compare',nargs=2,metavar=('OLD','NEW'));p.add_argument('--resume',action='store_true');a=p.parse_args()
    if a.compare:compare_history(a.compare);return
    if a.selftest:print(json.dumps(selftest(),indent=2));return
    count=a.cases if a.cases is not None else (32 if a.full else 8); budgets=a.budgets or ([1,5,15,60] if a.full else [.25,1.0]); engines=BASE+(['glucose4-rup'] if a.pysat else [])
    if a.pysat:
        from pysat.solvers import Glucose4
    if count<1 or a.train_cases<1 or a.memory_mb<0 or any(not math.isfinite(b) or b<=0 for b in budgets) or len(set(budgets))!=len(budgets):p.error('invalid parameters')
    out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    if (out/'manifest.json').exists() and not a.resume:p.error('choose a fresh output folder or use --resume (preserves history)')
    if a.resume and not (out/'manifest.json').exists():p.error('no existing run to resume')
    # Equal common preload; core modules otherwise compile lazily during a trial.
    for e in engines:
        if e in core.SOLVERS:core.engine(e)
    ctx=mp.get_context('fork' if 'fork' in mp.get_all_start_methods() else 'spawn'); tmp=out/'worker.tmp'; rows=[]; train=[]
    seed_train=a.seed^0x49a1f2; seed_test=a.seed
    manifest=dict(version=VERSION,seed_train=seed_train,seed_test=seed_test,engines=engines+PORTFOLIOS,budgets=budgets,cases=count,train_cases=a.train_cases,memory_mb=a.memory_mb,start_method=ctx.get_start_method(),python=sys.version,platform=sys.platform,source_sha256={Path(m.__file__).name:hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest() for m in (old,hardy,pb,cx,hp,core,structural,portable_module,sys.modules[__name__])})
    log=out/'trials.jsonl'; rng=random.Random(a.seed^0x127); prior={}
    if a.resume:
        previous=json.loads((out/'manifest.json').read_text())
        if previous!=manifest:p.error('resume manifest mismatch: start a new run for changed code or settings')
        if log.exists():
            for line in log.read_text().splitlines():
                row=json.loads(line);key=(row['phase'],row['case'],row['budget_s'],row['engine']);
                if key in prior:raise ValueError('duplicate prior trial')
                prior[key]=row
    else:(out/'manifest.json').write_text(json.dumps(manifest,indent=2))
    def previous_row(c,e,b,phase,digest):
        row=prior.get((phase,c['name'],b,e))
        if row is not None and row['input_sha256']!=digest:raise ValueError('prior input digest mismatch')
        return row
    def record(c,e,b,r,phase,digest):
        ev=r.pop('record',None); row=dict(phase=phase,case=c['name'],family=c['family'],bucket=features(c)['bucket'],engine=e,budget_s=b,n=c['n'],clauses=len(c['cs']),expected=c['expected'],input_sha256=digest,**r)
        if ev is not None:
            name=f'{phase}-{c["name"]}-{b:g}-{e}.proof.json';s=json.dumps(ev,separators=(',',':'));(out/name).write_text(s);row.update(evidence_file=name,evidence_bytes=len(s.encode()))
        with log.open('a') as f:f.write(json.dumps(row,separators=(',',':'))+'\n')
        return row
    def save(c,phase):
        s=json.dumps(c,separators=(',',':'));(out/f'{phase}-{c["name"]}.input.json').write_text(s);return hashlib.sha256(s.encode()).hexdigest()
    for c in make_cases(seed_train,a.train_cases):
        d=save(c,'train');order=engines[:];rng.shuffle(order)
        for e in order:
            oldrow=previous_row(c,e,min(budgets),'train',d)
            train.append(oldrow if oldrow is not None else record(c,e,min(budgets),trial(ctx,e,c,min(budgets),a.memory_mb,tmp),'train',d))
    policy=fit(train,engines); cornpolicy=fit(train,CORNFIELD_ENGINES); policies={'hybrid':policy,'cornfield_only':cornpolicy}
    assert all(set(v)<=set(CORNFIELD_ENGINES) for v in cornpolicy.values())
    if a.resume and (out/'policy.json').exists() and json.loads((out/'policy.json').read_text())!=policies:raise ValueError('frozen policy mismatch')
    (out/'policy.json').write_text(json.dumps(policies,indent=2));print('Training complete:',len(train),flush=True)
    for c in make_cases(seed_test,count):
        d=save(c,'test')
        for b in budgets:
            order=engines+PORTFOLIOS;rng.shuffle(order)
            for e in order:
                oldrow=previous_row(c,e,b,'test',d)
                if oldrow is not None:rows.append(oldrow);continue
                r=portfolio(ctx,c,b,a.memory_mb,tmp,policy if e=='championship' else cornpolicy) if e in PORTFOLIOS else trial(ctx,e,c,b,a.memory_mb,tmp)
                rows.append(record(c,e,b,r,'test',d))
            print(f'{c["name"]} {b:g}s: '+str(dict(collections.Counter(r['status'] for r in rows[-len(order):]))),flush=True)
    lines=['CORNFIELDLABS CAGE MATCH X | GRAND TOURNAMENT',f'{len(train)} training trials, {len(rows)} paired holdout trials; {count} held-out cases; {ctx.get_start_method()} isolation; {a.memory_mb} MiB address-space cap on POSIX.', 'Full clause scan CDCL is a reference, not an industrial performance baseline. Native verification is not portable evidence.', 'Training and test seeds are distinct; structural families may recur. Wall time includes process and checking; RSS only for completed worker outputs.','']
    for b in budgets:
        lines.append(f'BUDGET {b:g}s')
        for e in engines+PORTFOLIOS:
            rr=[r for r in rows if r['budget_s']==b and r['engine']==e];good=[r for r in rr if r['status'] in GOOD];portable=sum(r.get('verification')!='native-replay' for r in good); t=[r['wall_s'] for r in good]; rss=[r['peak_rss_mib'] for r in rr if r.get('peak_rss_mib') is not None];penalty=sum(r['wall_s'] if r['status'] in GOOD else 2*b for r in rr)/len(rr)
            med=statistics.median(t) if t else float('nan'); spread=(max(t)-min(t)) if t else float('nan')
            lines.append(f'{e:19} {len(good):2}/{len(rr):2} checked | {portable:2} portable/model | median {med:.4f}s | range {spread:.4f}s | PAR2 {penalty:.4f}s | peak RSS {max(rss) if rss else float("nan"):.1f} MiB | {dict(collections.Counter(r["status"] for r in rr))}')
        lines.append('Family completion (checked/total):')
        for f in sorted({r['family'] for r in rows}):
            lines.append(f+' '+', '.join(f'{e}={sum(r["status"] in GOOD for r in rows if r["budget_s"]==b and r["family"]==f and r["engine"]==e)}/{sum(1 for r in rows if r["budget_s"]==b and r["family"]==f and r["engine"]==e)}' for e in engines+PORTFOLIOS))
    disagreements=[(b,c) for b in budgets for c in {r['case'] for r in rows} if len({r['status'] for r in rows if r['budget_s']==b and r['case']==c and r['status'] in GOOD})>1]
    lines.append(f'Cross-engine disagreements: {disagreements}; unverified/mismatch: {sum(r["status"] in ("UNVERIFIED","MISMATCH") for r in rows)}; worker errors: {sum(r["status"]=="ERROR" for r in rows)}')
    lines.append('Frozen policies: '+json.dumps({'hybrid':policy,'cornfield_only':cornpolicy}));report='\n'.join(lines)+'\n';(out/'cage_match_x_results.txt').write_text(report);tmp.unlink(missing_ok=True);print(report)

if __name__=='__main__':main()
