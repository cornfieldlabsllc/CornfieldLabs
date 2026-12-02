#!/usr/bin/env python3
"""CornfieldLabs Ramanujan Protocol | Conjecture. Challenge. Repair. Verify. Preserve.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Uses installed local CornfieldLabs modules; no network and no private data.
Run: python CornfieldLabs_Ramanujan_Protocol.py run --out ramanujan_run
Replay: python CornfieldLabs_Ramanujan_Protocol.py verify ramanujan_run --pin DIGEST
Finite challenges are not universal proofs. This is not a security sandbox.
"""
import argparse, collections, copy, hashlib, importlib, itertools, json, math
import os, pathlib, random, sys, tempfile, time, shutil
from pathlib import Path

VERSION = 'ramanujan-protocol-v1'
FOLDERS = ('proofbridge_addon','hardy_addon','hardy_stream','hardy_forge','classics_x',
           'cage_match','cage_match_x','orchestra_addon','cultivator_addon','discovery',
           'genesis_interrogation','evidence_freezer')
RULES = ('rename','gauge','duplicate','tautology','sign_noise')
CLAIMS = {r: 'SAT verdict invariant under '+r for r in RULES}
CLAIMS['sign_noise'] = 'Unsigned incidence alone determines satisfiability'

def require(ok, reason):
    if not ok: raise ValueError(reason)

def canonical(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()

def sha(x): return hashlib.sha256(x).hexdigest()
def hash_obj(x): return sha(canonical(x))
def write(p,x): Path(p).write_bytes(canonical(x))
def strict(raw):
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,'duplicate JSON key');d[k]=v
        return d
    def bad(v): raise ValueError('nonfinite JSON')
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=bad)

def load(root):
    root=Path(root).resolve()
    for p in [root,*(root/f for f in FOLDERS)]:
        if p.is_dir():sys.path.append(str(p))
    # The Genesis reference worker is a fresh Python subprocess.
    os.environ['PYTHONPATH']=os.pathsep.join([str(root),*(str(root/f) for f in FOLDERS if (root/f).is_dir()),os.environ.get('PYTHONPATH','')])
    names=dict(core='CornfieldLabs',pb='CornfieldLabs_ProofBridge',cx='CornfieldLabs_Classics_X',
        hardy='CornfieldLabs_Hardy',guard='CornfieldLabs_Hardy_Guard',
        arena='CornfieldLabs_CageMatch_X',genesis='CornfieldLabs_Genesis_Interrogation',
        twins='CornfieldLabs_SpectralTwins',freezer='CornfieldLabs_Evidence_Freezer')
    return {k:importlib.import_module(v) for k,v in names.items()}

def cnf_file(p,cs,n):
    Path(p).write_text(f'p cnf {n} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs),encoding='ascii')

def bound(M,cs,n,ev):
    # Same normalized input binding as ProofBridge, using its published envelope.
    return dict(version='proofbridge-1.0.0',problem_sha256=M['hardy'].problem_digest(cs,n),verdict=ev['verdict'],evidence=ev)

def checked(M,cs,n,record):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'input.cnf';q=Path(d)/'proof.json'
        cnf_file(p,cs,n);write(q,record)
        return M['guard'].verify_file(p,q)

def solve(M,cs,n):
    # Structural routes first. Reference completion has its own timeout.
    r=M['pb'].solve(cs,n,fallback=False);route='ProofBridge'
    if r['verdict']=='UNKNOWN':
        r,_=M['cx'].solve(cs,n);route='Classics X'
    if r['verdict']=='UNKNOWN':
        r=M['genesis'].projected_solve(cs,n,timeout=None if n<=12 else 5);route=r['route']
        if r['verdict']!='UNKNOWN':r=bound(M,cs,n,r['evidence'])
    if r['verdict']=='UNKNOWN':return dict(verdict='UNKNOWN',route=route,reason='bounded portfolio unresolved')
    ev={k:r[k] for k in ('version','problem_sha256','verdict','evidence')}
    result=checked(M,cs,n,ev)
    require(result.get('verified') is True and result.get('verdict')==ev['verdict'],str(result))
    return dict(verdict=ev['verdict'],route=route,certificate=ev)

def brute(cs,n):
    require(n<=12,'oracle size limit')
    return 'SAT' if any(all(any(x[abs(l)-1]==int(l>0) for l in c) for c in cs) for x in itertools.product((0,1),repeat=n)) else 'UNSAT'

def random_cases(seed,count):
    rng=random.Random(seed)
    for i in range(count):
        n=6+i%3;m=round(n*(3.8,4.26,4.7)[i%3])
        cs=[[v*rng.choice((-1,1)) for v in rng.sample(range(1,n+1),3)] for _ in range(m)]
        yield cs,n

def transform(cs,n,rule,seed):
    rng=random.Random(seed);out=copy.deepcopy(cs)
    if rule=='rename':
        p=list(range(1,n+1));rng.shuffle(p);out=[[(1 if l>0 else -1)*p[abs(l)-1] for l in c] for c in out];rng.shuffle(out)
    elif rule=='gauge':
        signs=[rng.choice((-1,1)) for _ in range(n)];out=[[l*signs[abs(l)-1] for l in c] for c in out]
    elif rule=='duplicate':out+=copy.deepcopy(out[::2])
    elif rule=='tautology':out+=[[1,-1]]
    elif rule=='sign_noise':out=[[abs(l)*rng.choice((-1,1)) for l in c] for c in out]
    else:raise ValueError('unknown transformation')
    return out

def row(M,cs,n,**meta):
    result=solve(M,cs,n)
    if n<=12:require(result['verdict'] in ('UNKNOWN',brute(cs,n)),'oracle disagreement')
    return dict(n=n,cs=cs,**meta,**result)

def moment_repair(M,record):
    require(M['twins'].verify(record),'Spectral Twins failed replay')
    a,b=[record['witnesses'][k] for k in ('SAT','UNSAT')]
    require(len(a['cs'])==len(b['cs']),'different clause count')
    m=len(a['cs']);moments=[];counts=[];histograms=[]
    for w in (a,b):
        v=M['twins'].energies(w['cs'],w['n']);hist=collections.Counter(v)
        # binomial moments: sum_x C(V(x),j); exact integer arithmetic.
        z=[sum(c*math.comb(k,j) for k,c in hist.items() if k>=j) for j in range(m+1)]
        count=sum((-1)**j*q for j,q in enumerate(z));require(count==hist[0],'moment inversion failed')
        counts.append(count);moments.append(z);histograms.append(dict(sorted(hist.items())))
    first=next(j for j,(x,y) in enumerate(zip(*moments)) if x!=y)
    return dict(first_separating_binomial_moment=first,clause_count=m,zero_counts=counts,
                binomial_moments=moments,energy_histograms=[{str(k):v for k,v in h.items()} for h in histograms],
                theorem='For V integer in [0,m], sum_j (-1)^j C(V,j) = 1[V=0].',
                scope='Exact identity; computing moments can be exponential. No complexity claim.')

def chain(rows):
    prev='0'*64;out=[]
    for i,r in enumerate(rows):
        body=dict(index=i,previous=prev,payload=r);prev=hash_obj(body);out.append(dict(**body,sha256=prev))
    return out,prev

def unchain(rows):
    payload=[];prev='0'*64
    for i,r in enumerate(rows):
        require(set(r)=={'index','previous','payload','sha256'} and r['index']==i and r['previous']==prev,'ledger link mismatch')
        require(r['sha256']==hash_obj({k:r[k] for k in ('index','previous','payload')}),'ledger hash mismatch')
        prev=r['sha256'];payload.append(r['payload'])
    return payload,prev

def outcomes(rows):
    bases={};stats={r:collections.Counter() for r in RULES};first={}
    for x in rows:
        if x['kind']=='base':bases[x['id']]=x
        if x['kind']=='challenge':
            b=bases[x['base']];r=x['rule'];phase=x['phase'];v=x['verdict'];w=b['verdict']
            status='UNRESOLVED' if 'UNKNOWN' in (v,w) else ('AGREES' if v==w else 'REFUTED')
            stats[r][phase+'_'+status]+=1
            if status=='REFUTED':first.setdefault(r,[b['id'],x['id']])
    return dict(claims={r:dict(claim=CLAIMS[r],status='REFUTED' if r in first else 'NOT_REFUTED_IN_TESTS',counts=dict(stats[r]),witness=first.get(r)) for r in RULES},
                verdicts=dict(collections.Counter(x['verdict'] for x in rows)),routes=dict(collections.Counter(x['route'] for x in rows)))

def replay_rows(M,rows):
    seen={};gi=0;checks=0;moment_checks=0
    for x in rows:
        require(x['id'] not in seen,'duplicate case ID');cs=x['cs'];n=x['n'];v=x['verdict']
        if x['kind']=='challenge':
            b=seen[x['base']];require(b['kind']=='base' and b['n']==n and b['phase']==x['phase'],'bad base link')
            require(cs==transform(b['cs'],n,x['rule'],x['transform_seed']),'challenge transformation mismatch')
        if v!='UNKNOWN':
            q=checked(M,cs,n,x['certificate']);require(q.get('verified') is True and q.get('verdict')==v,'certificate rejection: '+x['id']);checks+=1
        else:require('certificate' not in x,'UNKNOWN carries evidence')
        if n<=12:
            require(v in ('UNKNOWN',brute(cs,n)),'oracle mismatch')
            hist=collections.Counter(M['twins'].energies(cs,n))
            z=[sum(c*math.comb(k,j) for k,c in hist.items() if k>=j) for j in range(len(cs)+1)]
            require(sum((-1)**j*q for j,q in enumerate(z))==hist[0],'moment identity mismatch');moment_checks+=1
        if 'gi' in x:
            report=x['gi'];job=dict(kind='sat',n=n,clauses=M['core']._validated(cs,n),budget=100000)
            require(M['core'].engine('agent-gi11').verify_report(report,job) and report['verdict']==v,'GI replay mismatch');gi+=1
        seen[x['id']]=x
    return dict(portable_replays=checks,gi_replays=gi,small_oracle_checks=sum(x['n']<=12 for x in rows),moment_identity_checks=moment_checks)

def forge(M,rows):
    valid=[x for x in rows if x['verdict']!='UNKNOWN'];sat=next(x for x in valid if x['verdict']=='SAT');unsat=next(x for x in valid if x['verdict']=='UNSAT')
    n=0
    for x in valid:
        bad=copy.deepcopy(x['certificate']);bad['problem_sha256']='0'*64
        require(not checked(M,x['cs'],x['n'],bad)['verified'],'forged hash accepted');n+=1
        bad=copy.deepcopy(x['certificate']);bad['verdict']='SAT' if x['verdict']=='UNSAT' else 'UNSAT'
        require(not checked(M,x['cs'],x['n'],bad)['verified'],'conflicting verdict accepted');n+=1
    # A contradiction certificate rebound to a satisfiable input, not just a bad hash.
    bad=copy.deepcopy(unsat['certificate']);bad['problem_sha256']=M['hardy'].problem_digest(sat['cs'],sat['n'])
    require(not checked(M,sat['cs'],sat['n'],bad)['verified'],'cross-instance mathematical forgery accepted');n+=1
    # Change a model to a wrong-sized one, preserving the correct input hash.
    bad=copy.deepcopy(sat['certificate']);bad['evidence']['model']=[]
    require(not checked(M,sat['cs'],sat['n'],bad)['verified'],'bad model accepted');n+=1
    ledger,_=chain(rows);bad=copy.deepcopy(ledger);bad[0]['payload']['route']='altered'
    try:unchain(bad)
    except ValueError:n+=1
    else:raise ValueError('broken ledger accepted')
    return n

def locate(root,*parts):
    p=Path(root).joinpath(*parts)
    return p if p.is_file() else Path(root)/parts[-1]

def verify(M,out,pin):
    out=Path(out);manifest=strict((out/'manifest.json').read_bytes());require(hash_obj(manifest)==pin,'manifest pin mismatch')
    for f,d in manifest['files'].items():
        parts=f.split('/');require((len(parts)==1 or len(parts)==2 and parts[0]=='sources') and all(x not in ('','.','..') and '\\' not in x and ':' not in x for x in parts) and f not in ('manifest.json','PIN.txt'),'unsafe manifest name')
        path=out/f;require(path.is_file() and not path.is_symlink() and not (out/'sources').is_symlink(),'unsafe payload');require(sha(path.read_bytes())==d,'payload changed: '+f)
    rows,end=unchain(strict((out/'ledger.json').read_bytes()));require(end==manifest['ledger_tip'],'wrong ledger tip')
    plan=strict((out/'plan.json').read_bytes());require(hash_obj(plan)==manifest['plan_sha256'] and plan['claims']==CLAIMS,'plan mismatch')
    by_id={x['id']:x for x in rows}
    for phase,s in [('train',plan['seed']),('holdout',plan['holdout_seed'])]:
        for i,(cs,n) in enumerate(random_cases(s,plan['count_per_split'])):
            ident=f'{phase}-{i:03d}';b=by_id[ident];require(b['cs']==cs and b['n']==n and b['phase']==phase and b['kind']=='base','planned base missing or altered')
            for j,r in enumerate(RULES):
                x=by_id[ident+'-'+r];require(x['base']==ident and x['rule']==r and x['transform_seed']==s+1009*i+j,'planned challenge altered')
    require(sum(x['kind'] in ('base','challenge') for x in rows)==12*plan['count_per_split'],'split size mismatch')
    report=replay_rows(M,rows);summary=strict((out/'summary.json').read_bytes());require(summary['outcomes']==outcomes(rows) and summary['replay']==report,'summary mismatch')
    if 'spectral_twins.json' in manifest['files']:
        repair=moment_repair(M,strict((out/'spectral_twins.json').read_bytes()));require(repair==summary['moment_repair'],'moment repair mismatch')
    return dict(verified=True,manifest_sha256=pin,**report)

def run(M,root,out,seed,count):
    out=Path(out);out.mkdir(parents=True,exist_ok=False);t=time.perf_counter();rows=[]
    # Freeze the questions and split before observing outcomes.
    plan=dict(version=VERSION,seed=seed,count_per_split=count,holdout_seed=seed+104729,claims=CLAIMS,policy='ProofBridge -> Classics X -> bounded Genesis projection + reference CDCL')
    write(out/'plan.json',plan)
    for phase,s in [('train',seed),('holdout',seed+104729)]:
        for i,(cs,n) in enumerate(random_cases(s,count)):
            ident=f'{phase}-{i:03d}';b=row(M,cs,n,id=ident,kind='base',phase=phase)
            if i<8 and b['verdict']!='UNKNOWN':b['gi']=M['core'].gi_check(cs,n,100000)
            rows.append(b)
            for j,r in enumerate(RULES):
                ts=s+1009*i+j;new=transform(cs,n,r,ts)
                rows.append(row(M,new,n,id=ident+'-'+r,kind='challenge',phase=phase,base=ident,rule=r,transform_seed=ts))
    # Separate structured challenges with portable certificates, not just random CNF.
    cases=[('hall-unsat',M['pb'].pigeonhole(7,6)),('hall-sat',M['pb'].pigeonhole(6,6)),
           ('xor-unsat',M['pb'].parity_cycle(9,True)),('xor-sat',M['pb'].parity_cycle(9,False)),
           ('wide-xor',M['cx'].graph_formula(25,M['cx'].grid(5))),('wide-xor-control',M['cx'].graph_formula(25,M['cx'].grid(5),odd=False))]
    for name,(cs,n) in cases:rows.append(row(M,cs,n,id=name,kind='structured',phase='external'))
    f=locate(root,'genesis_interrogation','GENESIS_FRONTIER_70.cnf')
    if f.is_file():
        cs,n=M['hardy'].read_cnf(f);rows.append(row(M,cs,n,id='archived-frontier',kind='historical',phase='external'))
    repair=None;f=locate(root,'discovery','spectral_twins_certificate.txt')
    if f.is_file():
        twins=strict(f.read_bytes());repair=moment_repair(M,twins);write(out/'spectral_twins.json',twins)
    result=outcomes(rows);replays=replay_rows(M,rows);attacks=forge(M,rows)
    ledger,tip=chain(rows);write(out/'ledger.json',ledger)
    # Record exact local dependencies, including indirect imports. No source is executed from a capsule.
    root=Path(root).resolve();sources={};source_dir=out/'sources';source_dir.mkdir()
    for name,mod in sorted(sys.modules.items()):
        p=getattr(mod,'__file__',None)
        if p:
            p=Path(p).resolve()
            if p.is_file() and p.suffix=='.py' and (root==p.parent or root in p.parents):
                sources[str(p.relative_to(root))]=sha(p.read_bytes());dest=source_dir/p.name
                require(not dest.exists() or sha(dest.read_bytes())==sources[str(p.relative_to(root))],'source name collision');shutil.copyfile(p,dest)
    sources['protocol']=sha(Path(__file__).read_bytes());shutil.copyfile(__file__,source_dir/Path(__file__).name);write(out/'source_fingerprints.json',sources)
    summary=dict(version=VERSION,outcomes=result,replay=replays,forge_rejections=attacks,moment_repair=repair,seconds=time.perf_counter()-t,
        scope='Finite challenges only. General SAT completion uses bounded CDCL. No universal polynomial-time claim.')
    write(out/'summary.json',summary)
    files={p.relative_to(out).as_posix():sha(p.read_bytes()) for p in sorted(out.rglob('*')) if p.is_file()}
    manifest=dict(version=VERSION,files=files,ledger_tip=tip,plan_sha256=hash_obj(plan));write(out/'manifest.json',manifest);pin=hash_obj(manifest);(out/'PIN.txt').write_text(pin+'\n')
    require(verify(M,out,pin)['verified'],'sealed replay failed');return dict(**summary,manifest_sha256=pin)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);sp=p.add_subparsers(dest='cmd',required=True)
    r=sp.add_parser('run');r.add_argument('--out',type=Path,required=True);r.add_argument('--seed',type=int,default=20261202);r.add_argument('--count',type=int,default=30)
    v=sp.add_parser('verify');v.add_argument('directory',type=Path);v.add_argument('--pin',required=True)
    a=sp.add_parser('freeze');a.add_argument('directory',type=Path);a.add_argument('archive',type=Path);a.add_argument('--pin',required=True)
    a=sp.add_parser('verify-freezer');a.add_argument('archive',type=Path);a.add_argument('--pin',required=True)
    opt=p.parse_args();M=load(opt.root)
    if opt.cmd=='run':require(1<=opt.count<=1000,'count outside allowed range');result=run(M,opt.root,opt.out,opt.seed,opt.count)
    elif opt.cmd=='verify':result=verify(M,opt.directory,opt.pin)
    elif opt.cmd=='verify-freezer':result=M['freezer'].verify(opt.archive,opt.pin)
    else:
        require(verify(M,opt.directory,opt.pin)['verified'],'unverified run');d=opt.directory.resolve()
        # The original Freezer can invoke the complete protocol replay, explicitly trusted.
        with tempfile.TemporaryDirectory() as t:
            plan=Path(t)/'plan.json';write(plan,[dict(id='ramanujan-semantic-replay',checker=d.name+'/sources/'+Path(__file__).name,args=['--root','@'+d.name+'/sources','verify','@'+d.name,'--pin',opt.pin],quick=True)])
            result=M['freezer'].freeze(d.parent,opt.archive,plan,scopes=(d.name,))
    print(json.dumps(result,indent=2,sort_keys=True,allow_nan=False))

if __name__=='__main__':main()
