#!/usr/bin/env python3
# CornfieldLabs | Living Genesis 15 | The Living Mathematics
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0/
# Commercial licensing: CornfieldLabsllc@gmail.com
"""The Living Mathematics
Mathematics that discovers mathematics.
Algorithms that invent algorithms.
Proof techniques that generate proof techniques.
Research that learns from failure and regenerates itself.
The harvest becomes the seed. The seed becomes the harvest.

Additive, pinned coordinator for fourteen Living Genesis engines, Omega
Genesis 1.8 and Living Harvest. Python 3.10+, standard library. Research
checkpoints are not theorem certificates. Run only trusted source code.
"""
from __future__ import annotations
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

VERSION = 'living-genesis-15-v1.0'
ROOT = Path(__file__).resolve().parent
PINS = {'CornfieldLabs_LG_01_Analytic_Genesis.py': 'a20c8a5bc08e63b36a1208539967ed7143fb4507fa007b7eb7e20d4fef2de697', 'CornfieldLabs_LG_02_Uniform_Genesis.py': '96a14ec30f8460bcbba12892bb43f346ab0e25841dd4c7c0bd6f56114da9a762', 'CornfieldLabs_LG_03_Analytic_Continuation.py': 'a2cb8b349698612366b00bfc9a1b05894eab1dbce2032f9ac46c2db0df640e28', 'CornfieldLabs_LG_04_Infinite_Product_Genesis.py': '8dd3c86b029769b112963168e0586f4e3b7cca5004e3194ea41af993b88097ec', 'CornfieldLabs_LG_05_Measure_Genesis.py': 'f5c266736831f5a877571736d5a1929098c3d61d2da0053fdca154888aa29d85', 'CornfieldLabs_LG_06_Functional_Genesis.py': '161b2bdca14cf8db7047d8c239aed786168a292291395fd2e4c8f58077e0063e', 'CornfieldLabs_LG_07_Complex_Genesis.py': '06c0f3d2cf5833712f838df2f2baacbbad093198e64bbbc845817279a8f2acd1', 'CornfieldLabs_LG_08_Dirichlet_Genesis.py': '014a0016eb46637b3951e69e444b41344e7de44dd294ce2235517609f5185590', 'CornfieldLabs_LG_09_Proof_Distillation.py': 'dd59b64ab2d62da5beaf0714b43431a49d90602f592066a8ea24babd6e47d851', 'CornfieldLabs_LG_10_Tactic_Genesis.py': '58854efa9793efb13d209008457675d9fb6fd392e7e7b08e90422da3a727133e', 'CornfieldLabs_LG_11_Mathematical_Metamorphosis.py': '65b966823af65d9f79f3c4d6b3db4eaf3636822a41981594f6ba353d2752afc7', 'CornfieldLabs_LG_12_Strategy_Regeneration.py': 'd3eae86fab53931351773f8c8a8bd06ce36225a3c9893a79c7f75a4f0b83bbd4', 'CornfieldLabs_LG_13_Evolutionary_Integrity.py': 'bd35a354f17b7de2f078008e79a594bf3460293c259ce22b47c4ace5559b2a92', 'CornfieldLabs_LG_14_Universal_Proof_Assembly.py': 'e8545e9578880ec988390ea6dfc008a4f90f50d26a109cafd873501994423f92', 'CornfieldLabs_Living_Harvest.py': '3ebd6f420551ed46af5f1ad117d1b5f0495cea9557df2f2476071ccb8959fd9d', 'CornfieldLabs_Omega_Genesis.py': '769e387eec7edc06dbeeb35f6acbbabb8215bf57f8f92b37cffbff1b7c26e1b3'}
LG = tuple(n for n in PINS if n.startswith('CornfieldLabs_LG_'))
PARENT = 'CornfieldLabs_Omega_Genesis.py'
HARVEST = 'CornfieldLabs_Living_Harvest.py'
SELF = 'CornfieldLabs_LG_15_Living_Genesis.py'
TARGET = 'For every real sigma > 1/2, integral_0^infty |T(x)|^2 x^(-1-2*sigma) dx < infinity, where T(x)=sum_{n>=1} mu(n)*max(0,1-abs(1-n/x))/2.'


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False)


def digest(x):
    return hashlib.sha256(canonical(x).encode()).hexdigest()


GOAL = digest(TARGET)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(path):
    def pairs(xs):
        d = {}
        for k, v in xs:
            need(k not in d, 'duplicate JSON key')
            d[k] = v
        return d
    def bad(x):
        raise ValueError('nonfinite JSON')
    p = Path(path)
    need(p.stat().st_size <= 32_000_000, 'JSON size limit')
    return json.loads(p.read_text(), object_pairs_hook=pairs, parse_constant=bad)


def write_new(path, obj):
    with Path(path).open('x', encoding='utf-8') as f:
        f.write(json.dumps(obj, indent=2, sort_keys=True, allow_nan=False)+'\n')


def source_manifest(root=ROOT, include_self=False):
    root = Path(root)
    pins = dict(PINS)
    if include_self:
        pins[SELF] = sha(ROOT/SELF)
    result = {}
    for n, h in pins.items():
        p = root/n
        need(p.is_file() and not p.is_symlink(), 'missing or linked source: '+n)
        data = p.read_bytes()
        need(hashlib.sha256(data).hexdigest() == h, 'source pin mismatch: '+n)
        compile(data, n, 'exec', dont_inherit=True)
        result[n] = dict(sha256=h, bytes=len(data), lines=len(data.splitlines()))
    return result


def engines():
    # Check every original source before loading any companion code.
    source_manifest()
    import CornfieldLabs_LG_12_Strategy_Regeneration as S
    import CornfieldLabs_LG_13_Evolutionary_Integrity as I
    import CornfieldLabs_LG_14_Universal_Proof_Assembly as U
    need(S.GOAL == U.GOAL == GOAL and S.TARGET == U.TARGET == TARGET,
         'native objective mismatch')
    return S, I, U


def manifest():
    return dict(version=VERSION, fixed_target_id=GOAL, target=TARGET,
                sources=source_manifest(include_self=True),
                original_living_genesis_engines=14, original_harvest_engines=15,
                integration='additive coordinator; original source pins unchanged')


def native(script, args, timeout=180):
    need(script in PINS or script == SELF, 'unknown native module')
    source_manifest()
    env = {k:v for k,v in os.environ.items() if not k.startswith('PYTHON')}
    env.update(PYTHONHASHSEED='0', PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1')
    # Native child is deliberately separate; preserve its original interface.
    with tempfile.TemporaryDirectory(prefix='lg15-native-') as cwd:
        cp = subprocess.run([sys.executable, '-B', str(ROOT/script), *map(str,args)],
                            cwd=cwd, env=env, capture_output=True, text=True,
                            timeout=timeout)
    need(cp.returncode == 0, 'native error: '+cp.stderr[-1500:])
    return json.loads(cp.stdout)


def workspace(path, create=False):
    p = Path(path).resolve()
    if create:
        p.mkdir(parents=True, exist_ok=True)
    m = p/'manifest.json'
    expected = manifest()
    if not m.exists() and create:
        write_new(m, expected)
    need(m.is_file() and read(m) == expected, 'workspace source or objective mismatch')
    return p


def init(path):
    S,I,U = engines()
    p = workspace(path, True)
    (p/'proofs').mkdir(exist_ok=True)
    c = S.Campaign(p/'strategy.sqlite', S.examples())
    try:
        c.replay()
    finally:
        c.close()
    db = S.M.Registry(p/'registry.sqlite')
    try:
        db.replay()
    finally:
        db.close()
    return dict(status='INITIALIZED',fixed_target_id=GOAL,target=TARGET)


def accept_target(c, U=None):
    """Only an exact, closed energy theorem is eligible for promotion.

    Native receipts do not imply the target; use the quantified kernel's
    actual conclusion and assumptions, not caller-supplied status fields.
    """
    U = U or engines()[2]
    v = U.verify(c)
    return (v['proof_status']=='CLOSED' and not v['sequent']['assumptions']
            and v['sequent']['conclusion']==U.TARGET_FORMULA
            and v['rh_target_proved'] is True)


def submit(path, certificate):
    S,I,U = engines()
    p = workspace(path)
    verdict = U.verify(certificate)
    eligible = accept_target(certificate,U)
    h = digest(certificate)
    dest = p/'proofs'/f'{h}.json'
    if dest.exists():
        need(read(dest)==certificate,'content address collision')
    else:
        write_new(dest, certificate)
    return dict(status='VERIFIED_TARGET' if eligible else 'VERIFIED_IN_SCOPE',
                id=h, verdict=verdict, target_eligible=eligible)


def proof_archive(p, U):
    rows=[]
    for f in sorted((p/'proofs').glob('*.json')):
        c=read(f);need(f.stem==digest(c),'proof archive address mismatch')
        v=U.verify(c)
        rows.append(dict(id=f.stem,status=v['proof_status'],
                         conclusion=v['sequent']['conclusion'],
                         assumptions=v['sequent']['assumptions'],
                         target_eligible=accept_target(c,U)))
    return rows


def federation(path, seed=None):
    """Verify historical receipt assembly, then regenerate the analytic bridge.
    Receipt evidence is explicitly not treated as a mathematical premise
    establishing the missing growth bound.
    """
    S,I,U=engines();p=workspace(path)
    results=[]
    if seed is not None:
        c=read(seed)
        results.append(submit(p,c))
    for proof in (U.assemble_pnt(),U.assemble_growth(rh=True),
                  U.assemble_growth(close=True,rh=True),U.assemble_induction()):
        results.append(submit(p,U.certificate(proof)))
    return dict(status='VERIFIED',receipts=results,rh_target_proved=False)


def fixed_run(p, steps, max_j, timeout=180):
    r=native(HARVEST,['rh-fixed','--','run',p/'fixed.sqlite','--steps',steps,'--max-j',max_j],timeout)
    need(r['target_id']==GOAL and r['target']==TARGET and r['target_changed'] is False,
         'fixed parent target mismatch')
    return r


def fixed_audit(p, timeout=180):
    if not (p/'fixed.sqlite').exists():
        return None
    r=native(HARVEST,['rh-fixed','--','audit',p/'fixed.sqlite'],timeout)
    need(r['target_id']==GOAL and r['target']==TARGET,'fixed audit target mismatch')
    return r


def audit(path, full=False, timeout=180):
    S,I,U=engines();p=workspace(path)
    strategy=I.campaign_audit(p/'strategy.sqlite',full=full,S=S)
    registry=I.registry_audit(p/'registry.sqlite',S=S)
    fixed=fixed_audit(p,timeout)
    archive=proof_archive(p,U)
    winners=[r for r in archive if r['target_eligible']]
    return dict(status='VERIFIED',version=VERSION,fixed_target_id=GOAL,target=TARGET,
                strategy=strategy,registry=registry,fixed_parent=fixed,proofs=archive,
                proof_status='VERIFIED_TARGET' if winners else 'RESEARCH_ACTIVE',
                rh_target_proved=bool(winners),frontier=U.frontier(),
                caveat='Local receipts and campaign completion are not universal proofs.')


def run(path, rounds=1, steps=12, max_j=8, forever=False, timeout=180):
    S,I,U=engines();p=workspace(path)
    need(type(rounds) is int and rounds>=1,'positive rounds required')
    need(type(steps) is int and 1<=steps<=256,'steps outside range')
    need(type(max_j) is int and 0<=max_j<=20,'max-j outside parent range')
    completed=0;reason='ROUND_BUDGET'
    try:
        while forever or completed<rounds:
            if any(r['target_eligible'] for r in proof_archive(p,U)):
                reason='VERIFIED_TARGET';break
            c=S.Campaign(p/'strategy.sqlite')
            try:
                before=c.summary()['events'];after=c.run(steps)
            finally:
                c.close()
            fixed=fixed_run(p,steps,max_j,timeout)
            completed+=1
            if before==after['events'] and fixed['committed_this_run']==0:
                reason='SUPPORTED_STRATEGIES_EXHAUSTED';break
    except KeyboardInterrupt:
        reason='INTERRUPTED'
    # Child ledgers commit independently. A crash between child operations is
    # recovered by replaying both; this is not a cross-database transaction.
    result=audit(p,False,timeout)
    result.update(rounds_completed=completed,stop_reason=reason)
    return result


def harvest(path, rounds=1, timeout=180):
    p=workspace(path);field=p/'harvest-field'
    r=native(HARVEST,['--field',field,'run','--rounds',rounds],timeout)
    a=native(HARVEST,['--field',field,'audit','--replay'],timeout)
    return dict(status='EXECUTED',run=r,replay=a,
                note='Native Harvest results retain their own mathematical scope.')


def test_plan(optimized=False):
    tasks=[(f'LG{i:02}',n,['selftest']) for i,n in enumerate((*LG,SELF),1)]
    tasks += [('parent',PARENT,['selftest']),('harvest',HARVEST,['selftest'])]
    tasks += [(f'harvest-{i:02}',HARVEST,['engine',str(i),'--','selftest']) for i in range(1,16)]
    if optimized:
        tasks += [(f'LG{i:02}-optimized',n,['selftest']) for i,n in enumerate((*LG,SELF),1)]
    return tasks


def regression(output, workers=4, timeout=240, optimized=False):
    S,I,U=engines();need(1<=workers<=8 and 1<=timeout<=3600,'regression limits')
    before=source_manifest(include_self=True);out=Path(output).resolve()
    out.mkdir(parents=True,exist_ok=False)
    with tempfile.TemporaryDirectory(prefix='lg15-regression-') as tmp:
        stack=Path(tmp)
        for n in before:
            shutil.copyfile(ROOT/n,stack/n)
        need(source_manifest(stack,True)==before,'snapshot mismatch')
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            rows=list(pool.map(lambda t:I.run_one(t,stack,out,timeout),test_plan(optimized)))
        need(source_manifest(stack,True)==before,'snapshot mutated')
    need(source_manifest(include_self=True)==before,'source mutated')
    body=dict(version=VERSION,kind='regression',pins=before,optimized=optimized,
              results=rows,status='PASS' if all(r['status']=='PASS' for r in rows) else 'FAIL')
    report=dict(body,id=digest(body));write_new(out/'report.json',report)
    audit_regression(out)
    return report


def audit_regression(output):
    p=Path(output);r=read(p/'report.json')
    need(set(r)=={'version','kind','pins','optimized','results','status','id'},'regression schema')
    need(r['version']==VERSION and r['kind']=='regression' and type(r['optimized']) is bool,'report version')
    need(r['id']==digest({k:v for k,v in r.items() if k!='id'}),'report digest')
    need(r['pins']==source_manifest(include_self=True),'report source mismatch')
    need([x['name'] for x in r['results']]==[t[0] for t in test_plan(r['optimized'])],'test population mismatch')
    for row in r['results']:
        a=p/(row['name']+'.stdout.txt');b=p/(row['name']+'.stderr.txt')
        need(sha(a)==row['stdout_sha256'] and sha(b)==row['stderr_sha256'],'log hash mismatch')
        if row['status']=='PASS':
            x=read(a);need(row['exit_code']==0 and x['status']=='PASS' and x.get('rh_target_proved') is not True
                          and digest(x)==row['semantic_sha256'],'false regression pass')
        else:
            need(row['status'] in ('FAIL','TIMEOUT','ERROR'),'invalid regression status')
    need(r['status']==('PASS' if all(x['status']=='PASS' for x in r['results']) else 'FAIL'),'aggregate status')
    return dict(status='CONSISTENT',tests=len(r['results']),regression_status=r['status'],id=r['id'],
                note='Log consistency, not proof of independent execution.')


def qualify(path,module,output,workers=4,timeout=240,activate=False):
    S,I,U=engines();p=workspace(path);reg=p/'registry.sqlite'
    db=S.M.Registry(reg)
    try:
        head=db.summary()['head']
    finally:db.close()
    staged=I.stage_extension(reg,module,head,S)
    # No external stored PASS report may authorize activation.
    report=regression(output,workers,timeout)
    result=dict(status='QUALIFIED' if report['status']=='PASS' else 'REJECTED_REGRESSION',
                staged=staged,regression_id=report['id'],activated=False)
    if activate and report['status']=='PASS':
        db=S.M.Registry(reg)
        try:
            active,_,_,_=db.replay(head)
            I.extension_audit(module,active,S)
            new=db.commit('install',module,head)
            need(new==staged['staged_head'],'activation head mismatch')
            result.update(status='ACTIVATED',activated=True,head=new)
        finally:db.close()
    write_new(Path(output)/'qualification.json',result)
    return result


def synthesize(path,premises,goal):
    S,I,U=engines();p=workspace(path);db=S.M.Registry(p/'registry.sqlite')
    try:
        active,_,_,_=db.replay();r=S.M.synthesize(premises,goal,active)
        if r['status']=='CERTIFIED_EXTENSION':
            I.extension_audit(r['entry']['module'],active,S)
        return r
    finally:db.close()


def selftest():
    S,I,U=engines();checks=[]
    def ok(name,v):need(v,name);checks.append(name)
    def reject(name,fn):
        try:fn()
        except (ValueError,KeyError,TypeError,FileNotFoundError):checks.append(name);return
        raise ValueError('expected rejection: '+name)
    ok('all 16 original source pins',len(source_manifest())==16)
    ok('fixed target equality',GOAL==U.GOAL==S.GOAL)
    ok('standard regression population',len(test_plan())==32)
    ok('optimized regression population',len(test_plan(True))==47)
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'field';init(p);init(p)
        f=federation(p);ok('four regenerated universal certificates',len(f['receipts'])==4)
        ok('conditional growth is not RH',not accept_target(U.certificate(U.assemble_growth(rh=True)),U))
        ok('unconditional region is not full target',not accept_target(U.certificate(U.assemble_pnt()),U))
        c=U.certificate(U.assemble_growth(rh=True));c['rh_target_proved']=True
        c['seal']=U.digest({k:v for k,v in c.items() if k!='seal'})
        reject('resealed RH promotion rejected',lambda:submit(p,c))
        a,b=map(S.atom,'AB');r=synthesize(p,[S.conj(a,b)],a)
        ok('extension synthesis',r['status']=='CERTIFIED_EXTENSION')
        m=r['entry']['module'];stage=I.stage_extension(p/'registry.sqlite',m,'0'*64,S)
        ok('staged extension verified',stage['status']=='STAGED')
        ok('staging does not activate',I.registry_audit(p/'registry.sqlite',S=S)['active']==0)
        c=S.Campaign(p/'strategy.sqlite')
        try:
            first=c.run(2);second=c.run(2)
            ok('persistent campaign continuation',second['events']==first['events']+2)
        finally:c.close()
        ok('native campaign independent replay',I.campaign_audit(p/'strategy.sqlite',full=True,S=S)['campaign']['full_reexecution'])
        rows=proof_archive(p,U);ok('proof archive replay',len(rows)==4 and not any(r['target_eligible'] for r in rows))
        bad=read(p/'manifest.json');bad['fixed_target_id']='0'*64
        (p/'manifest.json').write_text(canonical(bad));reject('altered campaign target rejected',lambda:workspace(p))
    return dict(status='PASS',version=VERSION,checks=checks,checks_passed=len(checks),rh_target_proved=False)


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    for name in ('selftest','manifest','frontier'):s.add_parser(name)
    for name in ('init','run','audit','federate','harvest','submit','synthesize','qualify'):
        q=s.add_parser(name);q.add_argument('workspace')
        if name=='run':
            q.add_argument('--rounds',type=int,default=2);q.add_argument('--steps',type=int,default=12)
            q.add_argument('--max-j',type=int,default=8);q.add_argument('--forever',action='store_true')
        if name=='audit':q.add_argument('--full',action='store_true')
        if name=='federate':q.add_argument('--seed')
        if name=='harvest':q.add_argument('--rounds',type=int,default=1)
        if name in ('submit','synthesize','qualify'):q.add_argument('input')
        if name=='qualify':
            q.add_argument('output');q.add_argument('--workers',type=int,default=4);q.add_argument('--timeout',type=int,default=240);q.add_argument('--activate',action='store_true')
    q=s.add_parser('regression');q.add_argument('output');q.add_argument('--workers',type=int,default=4);q.add_argument('--timeout',type=int,default=240);q.add_argument('--optimized',action='store_true')
    q=s.add_parser('audit-regression');q.add_argument('output')
    a=p.parse_args(argv)
    if a.cmd=='selftest':r=selftest()
    elif a.cmd=='manifest':r=manifest()
    elif a.cmd=='frontier':r=engines()[2].frontier()
    elif a.cmd=='init':r=init(a.workspace)
    elif a.cmd=='run':r=run(a.workspace,a.rounds,a.steps,a.max_j,a.forever)
    elif a.cmd=='audit':r=audit(a.workspace,a.full)
    elif a.cmd=='federate':r=federation(a.workspace,a.seed)
    elif a.cmd=='harvest':r=harvest(a.workspace,a.rounds)
    elif a.cmd=='submit':r=submit(a.workspace,read(a.input))
    elif a.cmd=='synthesize':
        x=read(a.input);need(set(x)=={'premises','goal'},'extension request schema');r=synthesize(a.workspace,x['premises'],x['goal'])
    elif a.cmd=='qualify':r=qualify(a.workspace,read(a.input),a.output,a.workers,a.timeout,a.activate)
    elif a.cmd=='regression':r=regression(a.output,a.workers,a.timeout,a.optimized)
    else:r=audit_regression(a.output)
    print(json.dumps(r,indent=2,sort_keys=True,allow_nan=False))
    return 1 if r.get('status') in ('FAIL','REJECTED_REGRESSION') else 0


if __name__=='__main__':
    sys.exit(main())
