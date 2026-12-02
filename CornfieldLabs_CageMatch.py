#!/usr/bin/env python3
"""CornfieldLabs Cage Match 1.0. Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Place beside the existing CornfieldLabs modules. No third-party dependencies.
Cold-process wall budget includes checking. DPLL is not modern CDCL.
"""
import argparse, collections, hashlib, json, os, pathlib, random, subprocess, sys, time
ENGINES=['dpll-rup','architecture-v2','omega-v3','omega-prism','omega-genesis','proofbridge','classics-x']

def model_ok(cs,n,x):
    return isinstance(x,list) and len(x)==n and all(type(v) is int and v in (0,1) for v in x) and all(any(x[abs(l)-1]==int(l>0) for l in c) for c in cs)

def dpll(cs,n):
    proof=[]
    def visit(decisions):
        a={abs(l):int(l>0) for l in decisions}
        while True:
            remaining=[]; changed=False
            for c in cs:
                if any(a.get(abs(l))==int(l>0) for l in c):continue
                r=[l for l in c if abs(l) not in a]
                if not r:
                    proof.append([-l for l in decisions]);return None
                if len(r)==1:
                    l=r[0];a[abs(l)]=int(l>0);changed=True
                remaining.append(r)
            if not remaining:return [a.get(i,0) for i in range(1,n+1)]
            if not changed:break
        counts=collections.Counter(abs(l) for c in remaining for l in c)
        v=min(counts,key=lambda i:(-counts[i],i))
        for l in (v,-v):
            x=visit(decisions+[l])
            if x is not None:return x
        proof.append([-l for l in decisions]);return None
    x=visit([])
    return dict(verdict='SAT',model=x) if x is not None else dict(verdict='UNSAT',format='rup-v1',proof=proof)

def cases(seed,full):
    import CornfieldLabs_ProofBridge as pb
    import CornfieldLabs_Classics_X as cx
    r=random.Random(seed);out=[]
    def add(name,data,expected,signed=False):
        cs,n=data;cs=cx.scramble(cs,n,r.randrange(1<<30),signed=signed)
        out.append(dict(name=name,cs=cs,n=n,expected=expected))
    for p,h in [(5,4),(8,7),(7,7)]+([(10,9)] if full else []):add(f'php-{p}-{h}',pb.pigeonhole(p,h),'SAT' if p<=h else 'UNSAT')
    for k,odd in [(4,True),(8,True),(5,False)]+([(15,True)] if full else []):add(f'grid-{k}-'+('odd' if odd else 'even'),cx.graph_formula(k*k,cx.grid(k),odd=odd),'UNSAT' if odd else 'SAT',True)
    add('wide-xor',(cx.parity(list(range(1,10)),0)+cx.parity(list(range(1,10)),1),9),'UNSAT',True)
    for i,n in enumerate([10,10,24,40]+([60,60,60] if full else [])):
        planted=n==24;x=[r.randrange(2) for _ in range(n)];cs=[]
        for _ in range(round(n*4.26)):
            c=[v*r.choice([-1,1]) for v in r.sample(range(1,n+1),3)]
            if planted and not any(x[abs(l)-1]==int(l>0) for l in c):c[0]=-c[0]
            cs.append(c)
        expected=('SAT' if cx.brute(cs,n) else 'UNSAT') if n==10 else ('SAT' if planted else None)
        add(f'random-{n}-{i}',(cs,n),expected,True)
    add('unit-conflict',([[1],[-1,2],[-2]],2),'UNSAT',True)
    return out

def worker(e,c):
    cs,n=c['cs'],c['n'];ev=None;t=time.perf_counter()
    if e=='dpll-rup':record=ev=dpll(cs,n)
    elif e=='proofbridge':
        import CornfieldLabs_ProofBridge as pb
        record=pb.solve(cs,n,fallback=False);ev=record['evidence']
    elif e=='classics-x':
        import CornfieldLabs_Classics_X as cx
        record,_=cx.solve(cs,n);ev=record['evidence']
    else:
        import CornfieldLabs as core
        record=core.solve(cs,n,e)
        if record['verdict']=='SAT':ev=dict(verdict='SAT',model=record['model'])
    elapsed=time.perf_counter()-t;t=time.perf_counter();v=record['verdict'];ok=False;kind=None
    if v=='SAT':ok=model_ok(cs,n,ev['model']);kind='model'
    elif v=='UNSAT':
        if e=='classics-x':
            import CornfieldLabs_Hardy_Parity as hp
            ok=hp.verify(cs,n,record)['verified'];kind='portable-'+ev['format']
        elif ev is not None:
            import CornfieldLabs_Hardy as h
            ok=h.check(cs,n,record);kind='portable-'+ev['format']
        else:ok=core.verify(cs,n,record);kind='native-replay'
    status=v if ok else ('UNVERIFIED' if v in ('SAT','UNSAT') else v)
    if ok and c['expected'] and v!=c['expected']:status='MISMATCH'
    return dict(status=status,reported=v,verification=kind,solve_s=elapsed,check_s=time.perf_counter()-t,record=record if ok else None)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='cage_match_evidence');p.add_argument('--engines',nargs='+',default=ENGINES);p.add_argument('--seed',type=int,default=20261201);p.add_argument('--budget',type=float,default=1.0);p.add_argument('--full',action='store_true');p.add_argument('--case',nargs='+',help='run only named cases');p.add_argument('--memory-mb',type=int,default=512);p.add_argument('--worker',nargs=2,help=argparse.SUPPRESS);a=p.parse_args()
    if a.worker:
        if a.memory_mb and os.name=='posix':
            import resource
            cap=a.memory_mb*1024*1024;resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
        print(json.dumps(worker(a.worker[0],json.loads(pathlib.Path(a.worker[1]).read_text()))));return
    if a.budget<=0 or a.memory_mb<0:p.error('invalid budget')
    out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True);rows=[];env=os.environ.copy();env['PYTHONHASHSEED']='0'
    allcases=cases(a.seed,a.full)
    if a.case: allcases=[c for c in allcases if c['name'] in a.case]
    if not allcases:p.error('no cases selected')
    for c in allcases:
        path=out/(c['name']+'.input.json');payload=json.dumps(c,separators=(',',':'));path.write_text(payload)
        for e in a.engines:
            t=time.perf_counter()
            try:
                q=subprocess.run([sys.executable,str(pathlib.Path(__file__).resolve()),'--worker',e,str(path),'--memory-mb',str(a.memory_mb)],env=env,capture_output=True,text=True,timeout=a.budget)
                result=json.loads(q.stdout) if q.returncode==0 else dict(status='ERROR',detail=q.stderr[-500:] or str(q.returncode))
            except subprocess.TimeoutExpired:result=dict(status='TIMEOUT')
            except (ValueError,OSError) as ex:result=dict(status='ERROR',detail=str(ex))
            wall=time.perf_counter()-t;rec=result.pop('record',None)
            if rec is not None:
                fn=c['name']+'--'+e+'.proof.json';s=json.dumps(rec,separators=(',',':'));(out/fn).write_text(s);result.update(evidence_file=fn,evidence_bytes=len(s.encode()))
            row=dict(case=c['name'],engine=e,n=c['n'],clauses=len(c['cs']),expected=c['expected'],input_sha256=hashlib.sha256(payload.encode()).hexdigest(),wall_s=wall,**result);rows.append(row)
            (out/'cage_match_trials.json').write_text(json.dumps(rows,indent=2))
            print(f"{c['name']:18} {e:17} {row['status']:12} {wall:7.3f}s {row.get('verification') or ''}",flush=True)
    lines=['CORNFIELDLABS CAGE MATCH',f'Seed {a.seed}; {a.budget}s per cold trial including verification; {a.memory_mb} MiB worker cap on POSIX.','DPLL is a reference, not modern CDCL. Native replay is separate from portable evidence.','']
    for e in a.engines:
        rr=[r for r in rows if r['engine']==e];done=[r for r in rr if r['status'] in ('SAT','UNSAT')];portable=sum(r['verification']!='native-replay' for r in done)
        lines.append(f'{e:18} checked {len(done):2}/{len(rr):2} | portable/model {portable:2} | '+str(dict(collections.Counter(r['status'] for r in rr))))
    lines.append('\nFastest checked result per case:')
    for c in allcases:
        rr=[r for r in rows if r['case']==c['name'] and r['status'] in ('SAT','UNSAT')]
        if rr:
            w=min(rr,key=lambda r:r['wall_s']);lines.append(f"{c['name']:18} {w['engine']:18} {w['wall_s']:.4f}s")
        if len({r['status'] for r in rr})>1:lines.append('DISAGREEMENT: '+c['name'])
    report='\n'.join(lines)+'\n';(out/'cage_match_results.txt').write_text(report);(out/'cage_match_trials.json').write_text(json.dumps(rows,indent=2));print(report)
if __name__=='__main__':main()
