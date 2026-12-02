#!/usr/bin/env python3
"""CornfieldLabs Genesis Interrogation | The Anatomy of Closure.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Place beside CornfieldLabs.py, Hardy, and Cage Match X with its dependencies.
Original Genesis is unchanged. Reference CDCL is not polynomial-time.
"""
import argparse, collections, cProfile, itertools, json, pathlib, pstats
import random, subprocess, sys, tempfile, time, types
import CornfieldLabs as core
import CornfieldLabs_Hardy as hardy

def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def native(): return core.engine('omega-genesis')

def selective_solver():
    """Original exact projection, but try only recognized gate hints.
    Each candidate still passes the original exclusivity check.
    Private function namespace; no monkeypatch to the existing engine.
    """
    m=native()
    def find_pin(c,bs,order,hints,local_limit):
        remaining=16
        for v in order:
            available=set(bs[v])
            for candidate in sorted(hints.get(v,())):
                c.m.tick(1+len(candidate))
                if not set(candidate)<=available:continue
                if not remaining:return None
                remaining-=1
                h0=c.conj(c.substitute(candidate,v,0));h1=c.conj(c.substitute(candidate,v,1))
                proof=m.exclusive(c,h0,h1,local_limit)
                if proof is not None:return v,candidate,h0,h1,proof
        return None
    f=types.FunctionType(m.solve.__code__,dict(vars(m),find_pin=find_pin),'selective_genesis',m.solve.__defaults__)
    f.__kwdefaults__=m.solve.__kwdefaults__.copy();return f

def native_trial(cs,n,route,work=500000,profile=False):
    solver=selective_solver() if route=='hint-only' else native().solve
    opts=dict(pins=route!='no-pins',work_limit=work,node_limit=30000,edge_limit=300000)
    pr=cProfile.Profile() if profile else None;t=time.perf_counter()
    if pr:pr.enable()
    try:r=solver(cs,n,**opts)
    finally:
        if pr:pr.disable()
    row=dict(route=route,verdict=r['verdict'],reason=r['reason'],seconds=time.perf_counter()-t,
             eliminated=len(r['ledger']),functional=sum(x['route']=='functional' for x in r['ledger']),accounting=r['accounting'],peak_live_nodes=r['peak_live_nodes'])
    if r['verdict']=='SAT':
        tr=set(r['true_variables']);require(hardy.check(cs,n,dict(verdict='SAT',model=[int(v in tr) for v in range(1,n+1)])),'native model rejected');row['verification']='Hardy model'
    elif r['verdict']=='UNSAT':
        other=solver(cs,n,**opts);require(other['verdict']=='UNSAT' and other['ledger']==r['ledger'],'native replay mismatch');row['verification']='same-engine replay'
    if pr:
        s=pstats.Stats(pr);row['profile_total_seconds']=s.total_tt
        row['profile_functions']=[dict(function=k[2],calls=v[1],self_seconds=v[2],cumulative_seconds=v[3]) for k,v in sorted(s.stats.items(),key=lambda kv:-kv[1][3])[:18]]
    return row

def project(cs,n,pair_cap=64,growth=0,width=6):
    """Bounded Davis-Putnam projection. Every new resolvent is a RUP step.
    The removed bucket is retained for reverse witness recovery.
    """
    if any(type(x) is not int or x<0 for x in (pair_cap,growth,width)):raise ValueError('invalid limits')
    db=set(hardy.clean(cs,n));proof=[];history=[];attempts=pairs=0
    while db and () not in db:
        occ=collections.defaultdict(set)
        for c in db:
            for l in c:occ[l].add(c)
        vs=sorted({abs(l) for l in occ},key=lambda v:(len(occ[v])*len(occ[-v]),len(occ[v])+len(occ[-v]),v))
        selected=None
        for v in vs:
            a,b=occ[v],occ[-v]
            if len(a)*len(b)>pair_cap:continue
            attempts+=1;bucket=a|b;new=set();bad=False
            for p,q in itertools.product(sorted(a),sorted(b)):
                pairs+=1;z=(set(p)-{v})|(set(q)-{-v})
                if any(-l in z for l in z):continue
                if len(z)>width:bad=True;break
                c=tuple(sorted(z))
                if c not in db:new.add(c)
                if len(new)>len(bucket)+growth:bad=True;break
            if not bad:selected=(v,bucket,new);break
        if selected is None:break
        v,bucket,new=selected;history.append((v,sorted(bucket)));proof.extend(map(list,sorted(new)));db.difference_update(bucket);db.update(new)
    return sorted(db),history,proof,dict(eliminated=len(history),resolvents=len(proof),candidate_attempts=attempts,resolution_pairs=pairs,residual_clauses=len(db),residual_variables=len({abs(l) for c in db for l in c}))

def lift(n,history,model):
    x=list(model)
    for v,bucket in reversed(history):
        for bit in (0,1):
            x[v-1]=bit
            if all(any(x[abs(l)-1]==int(l>0) for l in c) for c in bucket):break
        else:raise RuntimeError('witness recovery failed')
    return x

def reference(cs,n,timeout=None):
    if timeout is None:
        import CornfieldLabs_CageMatch_X as arena
        return arena.cdcl(cs,n)
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)/'input.json';p.write_text(json.dumps([cs,n]))
        try:r=subprocess.run([sys.executable,str(pathlib.Path(__file__).resolve()),'_worker',str(p)],capture_output=True,text=True,timeout=timeout)
        except subprocess.TimeoutExpired:return dict(verdict='UNKNOWN',reason='reference timeout')
        if r.returncode:return dict(verdict='UNKNOWN',reason='reference worker failed',returncode=r.returncode)
        return json.loads(r.stdout)

def projected_solve(cs,n,pair_cap=64,growth=0,width=6,timeout=5,finish=True):
    t=time.perf_counter();db,h,p,stats=project(cs,n,pair_cap,growth,width);stats['projection_seconds']=time.perf_counter()-t
    route='projection'
    if () in db:ev=dict(verdict='UNSAT',format='rup-v1',proof=p[:p.index([])+1] if [] in p else p+[[]])
    elif not db:ev=dict(verdict='SAT',model=lift(n,h,[0]*n))
    elif not finish:ev=dict(verdict='UNKNOWN',reason='nonempty residual')
    else:
        t0=time.perf_counter();r=reference(db,n,timeout);stats['reference_seconds']=time.perf_counter()-t0;route='projection+reference-CDCL'
        if r['verdict']=='SAT':ev=dict(verdict='SAT',model=lift(n,h,r['model']))
        elif r['verdict']=='UNSAT':ev=dict(verdict='UNSAT',format='rup-v1',proof=p+r['proof'])
        else:ev=r
    stats['solve_seconds']=time.perf_counter()-t;t0=time.perf_counter();checked=hardy.check(cs,n,ev) if ev['verdict']!='UNKNOWN' else False;stats['verification_seconds']=time.perf_counter()-t0
    require(ev['verdict']=='UNKNOWN' or checked,'Hardy rejected projected evidence')
    return dict(version='genesis-interrogation-1.0',verdict=ev['verdict'],route=route,verified=checked,evidence=ev,stats=stats,problem_sha256=hardy.problem_digest(cs,n))

def brute(cs,n):return any(all(any(bool(x&(1<<(abs(l)-1)))==(l>0) for l in c) for c in cs) for x in range(1<<n))

def audit(seed=20261202,trials=240):
    rng=random.Random(seed);counts=collections.Counter();cases=[([],0),([[]],0),([[1],[-1]],1),([[1,-1]],1),([[1,1],[2,-1]],2)]
    for _ in range(trials):
        n=rng.randrange(1,9);cs=[[rng.choice((-1,1))*v for v in rng.sample(range(1,n+1),rng.randrange(min(n,4)+1))] for _ in range(rng.randrange(4*n+1))];cases.append((cs,n))
    for cs,n in cases:
        expected='SAT' if brute(cs,n) else 'UNSAT'
        for route in ('original','hint-only','no-pins'):
            r=native_trial(cs,n,route,100000);require(r['verdict'] in (expected,'UNKNOWN'),'native oracle disagreement');counts[route+'_'+r['verdict']]+=1
        for cap,g,w in [(64,0,6),(0,0,0),(16,2,4)]:
            r=projected_solve(cs,n,cap,g,w,timeout=None);require(r['verdict']==expected and r['verified'],'projected oracle disagreement');counts['portable_'+expected]+=1
        db,h,_,_=project(cs,n);gone=sorted(v for v,_ in h);keep=[v for v in range(1,n+1) if v not in gone]
        for bits in itertools.product((0,1),repeat=len(keep)):
            fixed=dict(zip(keep,bits));ok=all(any(fixed[abs(l)]==int(l>0) for l in c) for c in db);truth=False
            for rest in itertools.product((0,1),repeat=len(gone)):
                a=dict(fixed);a.update(zip(gone,rest))
                if all(any(a[abs(l)]==int(l>0) for l in c) for c in cs):truth=True;break
            require(ok==truth,'pointwise projection mismatch');counts['pointwise']+=1
    return dict(seed=seed,cases=len(cases),counts=dict(counts))

def dense_holdout(seed=91821,trials=120):
    rng=random.Random(seed);counts=collections.Counter()
    for _ in range(trials):
        n=rng.randrange(5,11);cs=native().random_cnf(n,round(4.26*n),rng.randrange(2**32));expected='SAT' if brute(cs,n) else 'UNSAT'
        for route in ('original','hint-only','no-pins'):
            x=native_trial(cs,n,route,100000);require(x['verdict'] in (expected,'UNKNOWN'),'dense oracle disagreement');counts[route+'_'+x['verdict']]+=1
        for growth in (0,4):
            x=projected_solve(cs,n,growth=growth,timeout=None);require(x['verified'] and x['verdict']==expected,'dense portable disagreement');counts['portable_'+expected]+=1
            ev=x['evidence']
            # Removing all empty clauses cannot leave a complete RUP proof.
            bad=dict(ev,model=ev['model']+[0]) if expected=='SAT' else dict(ev,proof=[c for c in ev['proof'] if c])
            require(not hardy.check(cs,n,bad),'malformed evidence accepted');counts['corrupt_rejected']+=1
    return dict(seed=seed,cases=trials,counts=dict(counts))

def benchmark(frontier,out,resume=False):
    out=pathlib.Path(out);out.mkdir(parents=True,exist_ok=True);m=native();cs,n=m.read_dimacs(frontier);cases=[('archived-frontier',cs,n)]
    for k in (8,32,64):cases.append((f'gate-chain-{k}',*m.gate_chain(k)))
    for n0 in (20,40,60):
        for j in range(3):cases.append((f'random-{n0}-{j}',m.random_cnf(n0,round(4.26*n0),20261202+n0*100+j),n0))
    ledger=out/'benchmark.json'
    rows=json.loads(ledger.read_text()) if resume and ledger.exists() else []
    completed={row['name'] for row in rows}
    for name,cs,n in cases:
        if name in completed:
            require(json.loads((out/f'{name}.input.json').read_text())==[cs,n],'resume input mismatch')
            continue
        row=dict(name=name,n=n,clauses=len(cs),native=[])
        for route in ('original','hint-only','no-pins'):row['native'].append(native_trial(cs,n,route,profile=name=='archived-frontier'))
        t=time.perf_counter();ref=reference(cs,n,5);sec=time.perf_counter()-t;ok=hardy.check(cs,n,ref) if ref['verdict']!='UNKNOWN' else False;require(ref['verdict']=='UNKNOWN' or ok,'reference rejected');row['reference']=dict(verdict=ref['verdict'],verified=ok,seconds=sec,proof_steps=len(ref.get('proof',[])))
        for g in (0,4):
            r=projected_solve(cs,n,growth=g,timeout=5);ev=r.pop('evidence');row[f'growth_{g}']=r;r['proof_steps']=len(ev.get('proof',[]))
            if r['verified']:(out/f'{name}-g{g}.proof.json').write_text(json.dumps(ev,separators=(',',':'))+'\n')
        verdicts={x['verdict'] for x in row['native']+[row['reference'],row['growth_0'],row['growth_4']] if x['verdict']!='UNKNOWN'};require(len(verdicts)<=1,'cross-engine disagreement')
        (out/f'{name}.input.json').write_text(json.dumps([cs,n],separators=(',',':'))+'\n');rows.append(row);print(name,[(r['route'],r['verdict'],r['eliminated']) for r in row['native']],row['reference']['verdict'],[(row[f'growth_{g}']['verdict'],row[f'growth_{g}']['stats']['eliminated']) for g in (0,4)],flush=True)
        (out/'benchmark.json').write_text(json.dumps(rows,indent=2)+'\n')
    return rows

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['solve','profile','audit','dense-holdout','benchmark','_worker']);p.add_argument('file',nargs='?');p.add_argument('--out');p.add_argument('--proof-out',help='write raw Hardy evidence from solve');p.add_argument('--seed',type=int,default=20261202);p.add_argument('--trials',type=int,default=240);p.add_argument('--work',type=int,default=500000);p.add_argument('--pair-cap',type=int,default=64);p.add_argument('--growth',type=int,default=0);p.add_argument('--width',type=int,default=6);p.add_argument('--timeout',type=float,default=5);p.add_argument('--projection-only',action='store_true');p.add_argument('--resume',action='store_true');a=p.parse_args()
    if a.command=='_worker':
        cs,n=json.loads(pathlib.Path(a.file).read_text());print(json.dumps(reference(cs,n)));return
    if a.command=='benchmark':benchmark(a.file,a.out or 'genesis_interrogation_evidence',a.resume);return
    if a.command=='audit':r=audit(a.seed,a.trials)
    elif a.command=='dense-holdout':r=dense_holdout(a.seed,a.trials)
    else:
        cs,n=hardy.read_cnf(a.file)
        if a.command=='profile':r=[native_trial(cs,n,route,a.work,True) for route in ('original','hint-only','no-pins')]
        else:r=projected_solve(cs,n,a.pair_cap,a.growth,a.width,a.timeout,not a.projection_only)
    if a.proof_out:
        if a.command!='solve' or not r['verified']:raise SystemExit('no verified proof to export')
        pathlib.Path(a.proof_out).write_text(json.dumps(r['evidence'],separators=(',',':'))+'\n')
    text=json.dumps(r,indent=2)+'\n'
    if a.out:pathlib.Path(a.out).write_text(text)
    print(text,end='')
if __name__=='__main__':main()
