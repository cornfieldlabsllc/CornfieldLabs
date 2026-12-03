#!/usr/bin/env python3
"""CornfieldLabs Spectral Computer | Geometry, Traversal and Proof, 1.0.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
https://polyformproject.org/licenses/noncommercial/1.0.0
Commercial licensing: CornfieldLabsllc@gmail.com

Reference implementation, not measured physical hardware. No fixed search
horizon by default: first-order refutation is a semidecision, not an oracle.
All proof promotion is exact; analog measurements only inform experiments.
"""
import argparse
import hashlib
import itertools as it
import json
import math
import random
import subprocess
import sys
import tempfile
from pathlib import Path

VERSION = 'spectral-physical-1.0'
ROOT = Path(__file__).resolve().parent

def need(ok, msg='invariant violation'):
    if not ok: raise ValueError(msg)

def canon(x): return json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False)
def digest(x): return hashlib.sha256(canon(x).encode()).hexdigest()
def write_new(p, x):
    with Path(p).open('x', encoding='utf-8') as f: f.write(json.dumps(x, indent=2, sort_keys=True)+'\n')

def nat(n):
    need(type(n) is int and n >= 0, 'natural number required'); return n

def pair(a,b):
    a,b=nat(a),nat(b); s=a+b; return s*(s+1)//2+b

def split(n):
    n=nat(n); s=(math.isqrt(8*n+1)-1)//2; b=n-s*(s+1)//2; return s-b,b

# A numbered total DSL: all natural codes are syntactically valid.
# 0 identity; 1 successor; 2 predecessor; 3 zero; 4 left; 5 right.
# 6 + 3*pair(a,b)+tag: compose, pair, or iterate a x times starting b(x).
def op(tag,a,b):
    need(tag in (0,1,2)); return 6+3*pair(a,b)+tag

def evaluate(code, x):
    """Explicit stack, no Python recursion for operator interpretation."""
    todo=[('eval',nat(code),nat(x))]; vals=[]
    while todo:
        k,a,b=todo.pop()
        if k=='eval':
            if a<6:
                vals.append((lambda: b,lambda: b+1,lambda: max(0,b-1),lambda:0,
                             lambda:split(b)[0],lambda:split(b)[1])[a]()); continue
            ab,tag=divmod(a-6,3); f,g=split(ab)
            if tag==0: todo.extend([('compose',f,0),('eval',g,b)])
            elif tag==1: todo.extend([('combine',0,0),('eval',g,b),('eval',f,b)])
            else: todo.extend([('iterate',f,b),('eval',g,b)])
        elif k=='compose': todo.append(('eval',a,vals.pop()))
        elif k=='combine':
            r=vals.pop(); l=vals.pop(); vals.append(pair(l,r))
        elif k=='iterate' and b:
            todo.extend([('iterate',a,b-1),('eval',a,vals.pop())])
    need(len(vals)==1); return vals[0]

def traverse(encoded):
    """Reflective state: both data and executable operator are natural codes."""
    x,c=split(encoded); return pair(evaluate(c,x),c)

# Geometry: each isolated sheet has a movable detent center g_i.
# U_i=1/2*k*(q-g_i)^2. Global computation flux is disconnected in HOLD.
# Model is local to a well; it does NOT model barrier crossing or wear.
class GeometryTwin:
    def __init__(self, centers, stiffness=1.0, gamma=1.0):
        need(centers and all(type(g) is int and 0<=g<=3 for g in centers))
        need(math.isfinite(stiffness) and stiffness>0 and math.isfinite(gamma) and gamma>0)
        self.centers=list(centers); self.q=list(map(float,centers)); self.k=stiffness; self.gamma=gamma
    def write(self,i,g):
        need(type(g) is int and 0<=g<=3); self.centers[i]=g; self.q[i]=float(g)
    def perturb(self,delta):
        need(len(delta)==len(self.q) and all(math.isfinite(d) for d in delta)); self.q=[x+d for x,d in zip(self.q,delta)]
    def hold(self,t):
        need(math.isfinite(t) and t>=0); decay=math.exp(-self.k*t/self.gamma)
        self.q=[g+(x-g)*decay for g,x in zip(self.centers,self.q)]
    def energy(self): return .5*self.k*sum((x-g)**2 for x,g in zip(self.q,self.centers))
    def read(self): return [min(3,max(0,round(x))) for x in self.q]


def spectral_duties(p,beta):
    need(len(p)==4 and all(math.isfinite(x) and 0<=x<=1 for x in p) and abs(sum(p)-1)<1e-9,'four probabilities summing to one required')
    need(math.isfinite(beta) and beta>=0,'nonnegative beta required')
    return [round(65535*x*math.exp(-beta*v*v)) for v,x in enumerate(p)]

def analog_model(d):
    need(len(d)==4 and all(type(x) is int and 0<=x<=65535 for x in d))
    # Equal resistors, averaged PWM, ideal ADC. Scale factor four is calibrated.
    return 4*round(4095*sum(d)/(4*65535))/4095

# First-order clause language. Literal [bool, predicate, *terms]; terms
# constants "a", variables "?x", functions ["f", term, ...]. Equality "=".
# Variables universally quantified per clause. Input is axioms plus negated
# goal in clausal form. No hidden automatic clausification or new axioms.
def freeze(t): return tuple(map(freeze,t)) if isinstance(t,list) else t
def thaw(t): return list(map(thaw,t)) if isinstance(t,tuple) else t
def var(t): return isinstance(t,str) and t.startswith('?')
def vars_term(t):
    if var(t): return {t}
    if isinstance(t,tuple): return set().union(*(vars_term(a) for a in t[1:]))
    return set()
def variables(c): return sorted(set().union(*(vars_term(t) for l in c for t in l[2:])))
def norm(c): return tuple(sorted(set(c),key=repr))
def validate(raw):
    need(isinstance(raw,list),'clauses must be list'); fs={}; ps={}; const=set()
    def sym(s): need(isinstance(s,str) and s and not s.startswith('?'),'invalid symbol')
    def term(t):
        if isinstance(t,str):
            need(bool(t) and t!='?');
            if not var(t): const.add(t)
        else:
            need(isinstance(t,tuple) and len(t)>=2,'invalid function'); sym(t[0]); a=len(t)-1
            need(fs.setdefault(t[0],a)==a,'function arity mismatch')
            for v in t[1:]: term(v)
    clauses=[]
    for c in raw:
        need(isinstance(c,list),'invalid clause'); ls=[]
        for l in c:
            need(isinstance(l,list) and len(l)>=2 and type(l[0]) is bool,'invalid literal')
            sym(l[1]); a=len(l)-2; need(ps.setdefault(l[1],a)==a,'predicate arity mismatch')
            need(l[1]!='=' or a==2,'equality must be binary')
            t=freeze(l)
            for v in t[2:]:term(v)
            ls.append(t)
        clauses.append(norm(ls))
    need(not (const & fs.keys()),'constant/function arity conflict')
    if not const:
        c='__herbrand_constant__'
        while c in fs: c+='_'
        const.add(c)
    # All required equality axioms over the actual finite signature.
    if '=' in ps:
        eq=lambda sign,a,b:(sign,'=',a,b)
        clauses += [norm([eq(True,'?x','?x')]),norm([eq(False,'?x','?y'),eq(True,'?y','?x')]),
                    norm([eq(False,'?x','?y'),eq(False,'?y','?z'),eq(True,'?x','?z')])]
        for f,k in sorted(fs.items()):
            a=tuple('?a'+str(i) for i in range(k)); b=tuple('?b'+str(i) for i in range(k))
            clauses.append(norm([eq(False,x,y) for x,y in zip(a,b)]+[eq(True,(f,*a),(f,*b))]))
        for p,k in sorted(ps.items()):
            if p=='=' or k==0: continue
            a=tuple('?a'+str(i) for i in range(k)); b=tuple('?b'+str(i) for i in range(k))
            clauses.append(norm([eq(False,x,y) for x,y in zip(a,b)]+[(False,p,*a),(True,p,*b)]))
    return clauses,sorted(const),sorted(fs.items())

def subst(t,d):
    if var(t): return d[t]
    if isinstance(t,tuple): return (t[0],*(subst(a,d) for a in t[1:]))
    return t

def ground(c,d): return norm((l[0],l[1],*(subst(t,d) for t in l[2:])) for l in c)

def stage(raw,depth):
    clauses,cs,fs=validate(raw); terms=set(cs)
    for _ in range(nat(depth)):
        old=sorted(terms,key=repr)
        for f,k in fs: terms.update((f,*args) for args in it.product(old,repeat=k))
    terms=sorted(terms,key=repr); rows=[]; atoms={}; cnf=[]; seen=set()
    for i,c in enumerate(clauses):
        vs=variables(c)
        for values in it.product(terms,repeat=len(vs)):
            d=dict(zip(vs,values)); g=ground(c,d)
            if g in seen: continue
            seen.add(g); lits=[]
            for l in g:
                a=l[1:]; v=atoms.setdefault(a,len(atoms)+1); lits.append(v if l[0] else -v)
            if any(-l in lits for l in lits):continue
            rows.append({'clause':i,'substitution':{k:thaw(v) for k,v in d.items()}}); cnf.append(sorted(set(lits)))
    # Rebuild atom IDs from included rows only; do not retain skipped tautology IDs.
    return rows, *rebuild(raw,rows)

def rebuild(raw, rows):
    """Ground-certificate checker: only explicit substitutions of allowed clauses."""
    clauses,cs,fs=validate(raw); fs=dict(fs); cs=set(cs); atoms={}; cnf=[]
    def check_term(t):
        if isinstance(t,str): return t in cs
        return isinstance(t,tuple) and len(t)>1 and isinstance(t[0],str) and fs.get(t[0])==len(t)-1 and all(check_term(x) for x in t[1:])
    for row in rows:
        need(type(row) is dict and set(row)=={'clause','substitution'},'malformed instance')
        i=row['clause']; need(type(i) is int and 0<=i<len(clauses),'bad source clause'); c=clauses[i]
        need(type(row['substitution']) is dict and set(row['substitution'])==set(variables(c)),'substitution mismatch')
        d={k:freeze(v) for k,v in row['substitution'].items()}; need(all(check_term(v) for v in d.values()),'non-ground or undeclared term')
        ls=[]
        for l in ground(c,d):
            a=l[1:]; v=atoms.setdefault(a,len(atoms)+1); ls.append(v if l[0] else -v)
        cnf.append(sorted(set(ls)))
    return cnf,len(atoms)


def dp_refute(cnf):
    """Complete finite Davis-Putnam elimination. Resolvents are RUP steps."""
    db={frozenset(c) for c in cnf if not any(-v in c for v in c)}; proof=[]
    if frozenset() in db: return [[]]
    while db:
        vs={abs(v) for c in db for v in c}
        if not vs: return None
        v=min(vs,key=lambda v:(sum(v in c for c in db)*sum(-v in c for c in db),v))
        pos=sorted((c for c in db if v in c),key=lambda c:tuple(sorted(c)))
        neg=sorted((c for c in db if -v in c),key=lambda c:tuple(sorted(c)))
        nxt={c for c in db if v not in c and -v not in c}
        for a in pos:
            for b in neg:
                c=(a-{v})|(b-{-v})
                if any(-l in c for l in c): continue
                if c not in nxt:
                    proof.append(sorted(c)); nxt.add(c)
                    if not c:return proof
        db=nxt
    return None


def rup_check(cnf,n,proof):
    """Independent propagation, never calls the elimination producer."""
    if not isinstance(proof,list) or not proof or proof[-1]!=[]:return False
    db=[set(c) for c in cnf]
    for c in proof:
        if not isinstance(c,list) or any(type(v) is not int or not 1<=abs(v)<=n for v in c):return False
        if len(set(c))!=len(c) or any(-v in c for v in c):return False
        true={-v for v in c}
        while True:
            before=len(true); conflict=False
            for d in db:
                if d & true:continue
                rest={v for v in d if -v not in true}
                if not rest:conflict=True;break
                if len(rest)==1:true.update(rest)
            if conflict:break
            if len(true)==before:return False
        db.append(set(c))
    return True

def verify(raw,cert,hardy_dir=None):
    """Trust the supplied problem, never the certificate's claimed conclusion."""
    try:
        need(type(cert) is dict and set(cert)=={'version','problem_sha256','instances','proof','sha256'},'bad certificate fields')
        need(cert['version']==VERSION and cert['problem_sha256']==digest(raw),'problem mismatch')
        need(cert['sha256']==digest({k:v for k,v in cert.items() if k!='sha256'}),'checksum mismatch')
        cnf,n=rebuild(raw,cert['instances']); need(rup_check(cnf,n,cert['proof']),'RUP rejected')
        if hardy_dir is not None:
            import importlib.util
            p=Path(hardy_dir)/'CornfieldLabs_Hardy.py'; spec=importlib.util.spec_from_file_location('spectral_hardy',p); h=importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
            need(h.check(cnf,n,dict(verdict='UNSAT',format='rup-v1',proof=cert['proof'])),'HARDY rejected')
        return True
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,OSError,ImportError):return False

def core_advice(cnf,n,root,timeout=10):
    """Actual CornfieldLabs executable; advisory only. Native output not a proof."""
    with tempfile.TemporaryDirectory() as d:
        p=Path(d); f=p/'stage.cnf'; o=p/'native.json'
        f.write_text(f'p cnf {n} {len(cnf)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cnf))
        try:
            r=subprocess.run([sys.executable,str(Path(root).resolve()/'CornfieldLabs.py'),'solve',str(f),'--engine','architecture-v2','--out',str(o)],capture_output=True,timeout=timeout)
            if r.returncode==0 and o.exists(): return json.loads(o.read_text()).get('verdict','UNKNOWN')
        except (OSError,ValueError,subprocess.TimeoutExpired):pass
    return 'UNKNOWN'

def search(raw,max_depth=None,stack=None,progress=False,trace=None):
    """Fair increasing term-depth search. A finite stage always terminates in
    the ideal resource model. No maximum by default; Ctrl-C stops the process.
    This proves UNSAT of clauses, not arbitrary statements without axioms.
    """
    validate(raw)
    for depth in it.count():
        if max_depth is not None and depth>max_depth: return None
        rows,cnf,n=stage(raw,depth)
        advisory=core_advice(cnf,n,stack) if stack is not None else 'NOT_RUN'
        if trace is not None: trace.append(dict(depth=depth,instances=len(rows),atoms=n,core=advisory))
        if progress: print(f'depth={depth} instances={len(rows)} atoms={n} core={advisory}',file=sys.stderr,flush=True)
        proof=dp_refute(cnf)
        if proof is not None:
            c=dict(version=VERSION,problem_sha256=digest(raw),instances=rows,proof=proof); c['sha256']=digest(c)
            need(verify(raw,c,stack),'certificate rejected'); return c

EXAMPLES={
 'syllogism':[[[True,'human','socrates']],[[False,'human','?x'],[True,'mortal','?x']],[[False,'mortal','socrates']]],
 'function_chain':[[[True,'p','a']],[[False,'p','?x'],[True,'p',['f','?x']]],[[False,'p',['f',['f','a']]]]],
 'equality':[[[True,'=','a','b']],[[True,'p',['f','a']]],[[False,'p',['f','b']]]],
 'open':[[[True,'p','a']]],
}

def selftest(stack=None):
    rnd=random.Random(20261203); geo=GeometryTwin([0,1,2,3]); trials=0
    for _ in range(1000):
        geo.perturb([rnd.uniform(-.45,.45) for _ in range(4)]); before=geo.energy(); geo.hold(5)
        need(geo.energy()<=before+1e-15 and geo.read()==geo.centers); trials+=1
    geo.write(1,3); need(geo.read()==[0,3,2,3]); analog_error=0
    for _ in range(1000):
        p=[rnd.random() for _ in range(4)]; s=sum(p); p=[x/s for x in p]; b=rnd.random()*8
        z=sum(x*math.exp(-b*v*v) for v,x in enumerate(p)); analog_error=max(analog_error,abs(analog_model(spectral_duties(p,b))-z))
    need(analog_error<=2/4095+2/65535+1e-12,'quantization bound')
    for n in range(10000):need(pair(*split(n))==n)
    for x in range(100):
        need(evaluate(op(0,1,1),x)==x+2)
        need(evaluate(op(1,0,1),x)==pair(x,x+1))
        need(evaluate(op(2,1,3),x)==x)
        need(split(traverse(pair(x,1)))==(x+1,1))
        # Meta-transformation: successor modifies the stored code, not state.
        need(evaluate(op(1,4,op(0,1,5)),pair(x,1))==pair(x,2))
    proofs={}; reject=0
    for name in ('syllogism','function_chain','equality'):
        raw=EXAMPLES[name]; trace=[]; c=search(raw,2,stack,trace=trace); need(c is not None and verify(raw,c,stack)); proofs[name]={'instances':len(c['instances']),'rup_steps':len(c['proof']),'stage_trace':trace}
        bad=json.loads(canon(c)); bad['proof']=[[999999],[]]; bad['sha256']=digest({k:v for k,v in bad.items() if k!='sha256'});need(not verify(raw,bad));reject+=1
        bad=json.loads(canon(c)); bad['instances'][0]['clause']=999999; bad['sha256']=digest({k:v for k,v in bad.items() if k!='sha256'});need(not verify(raw,bad));reject+=1
        need(not verify(EXAMPLES['open'],c)); reject+=1
    need(search(EXAMPLES['open'],1) is None)
    # DP vs independent truth-table enumeration, including empty clauses.
    for _ in range(300):
        n=4; cnf=[rnd.sample([1,-1,2,-2,3,-3,4,-4],rnd.randrange(4)) for _ in range(rnd.randrange(10))]
        sat=any(all(any(bits[abs(v)-1]==(v>0) for v in c) for c in cnf) for bits in it.product((False,True),repeat=n))
        pr=dp_refute(cnf);need((pr is None)==sat);need(pr is None or rup_check(cnf,n,pr))
    return dict(status='PASS',version=VERSION,geometric_twin_trials=trials,ideal_analog_trials=1000,max_ideal_analog_error=analog_error,pairing_checks=10000,operator_checks=500,proofs=proofs,resealed_or_rebound_attacks_rejected=reject,truth_table_controls=300,physical_measurements=0,external_core_and_hardy=stack is not None,universal_problem_status='OPEN')


def device(port,command):
    # Optional hardware adapter: pyserial required only for real device use.
    import serial
    with serial.Serial(port,115200,timeout=3) as s:
        s.reset_input_buffer(); s.write((command+'\n').encode()); s.flush()
        for _ in range(8):
            line=s.readline().decode('ascii',errors='replace').strip()
            if line.startswith('OK '):return json.loads(line[3:])
            if line.startswith('ERR '):raise RuntimeError(line)
    raise RuntimeError('no valid device response; check firmware and wiring')

def autonomous(jobs,output,stack=None,rounds=None):
    """Dovetail a finite submitted collection of arbitrary clausal goals.
    Resume by rechecking any saved proofs. No default round limit.
    Each unresolved job receives each successive finite depth stage.
    """
    jobs=Path(jobs); output=Path(output); output.mkdir(parents=True,exist_ok=True)
    inputs={p.stem:json.loads(p.read_text()) for p in sorted(jobs.glob('*.json'))}
    need(inputs,'no JSON problem files'); pending={}
    for name,raw in inputs.items():
        validate(raw); f=output/(name+'.proof.json')
        if f.exists(): need(verify(raw,json.loads(f.read_text()),stack),'saved proof failed replay: '+name)
        else:pending[name]=raw
    for depth in it.count():
        if not pending:break
        if rounds is not None and depth>=rounds:break
        for name,raw in list(pending.items()):
            rows,cnf,n=stage(raw,depth)
            advice=core_advice(cnf,n,stack) if stack is not None else 'NOT_RUN'
            proof=dp_refute(cnf)
            print(f'{name}: depth={depth}, atoms={n}, core={advice}, '+('candidate' if proof is not None else 'UNRESOLVED'),flush=True)
            if proof is not None:
                c=dict(version=VERSION,problem_sha256=digest(raw),instances=rows,proof=proof); c['sha256']=digest(c)
                need(verify(raw,c,stack),'certificate rejected'); write_new(output/(name+'.proof.json'),c); del pending[name]
    return dict(proved=sorted(set(inputs)-set(pending)),unresolved=sorted(pending))


def gi_check(root):
    """Load the actual Agent GI bundled in Omega XXI, not a mock implementation."""
    import importlib.util
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable,str(Path(root).resolve()/'CornfieldLabs_Collatz_Omega_XXI.py'),'extract',str(Path(d)/'archive')],check=True,capture_output=True)
        p=Path(d)/'archive'/'agent_gi_conjecture_generator.py'
        spec=importlib.util.spec_from_file_location('spectral_gi',p); gi=importlib.util.module_from_spec(spec); sys.modules[spec.name]=gi
        try:
            spec.loader.exec_module(gi)
            job={'kind':'logic','axioms':['(implies A B)','A'],'goal':'B'}; r=gi.solve_job(job)
            need(r['verdict']=='PROVED' and gi.verify_report(r,job),'GI check failed')
            return dict(verdict=r['verdict'],verified=True,source_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
        finally:sys.modules.pop(spec.name,None)


def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    a=sub.add_parser('selftest');a.add_argument('--stack',type=Path);a.add_argument('--out')
    a=sub.add_parser('prove');a.add_argument('problem',type=Path);a.add_argument('--max-depth',type=int);a.add_argument('--stack',type=Path);a.add_argument('--out',required=True)
    a=sub.add_parser('verify');a.add_argument('problem',type=Path);a.add_argument('certificate',type=Path);a.add_argument('--hardy',type=Path)
    a=sub.add_parser('example');a.add_argument('name',choices=EXAMPLES);a.add_argument('--out',required=True)
    a=sub.add_parser('traverse');a.add_argument('state',type=int);a.add_argument('operator',type=int)
    a=sub.add_parser('read-memory');a.add_argument('port')
    a=sub.add_parser('live-traverse');a.add_argument('port')
    a=sub.add_parser('autonomous');a.add_argument('jobs',type=Path);a.add_argument('output',type=Path);a.add_argument('--stack',type=Path);a.add_argument('--rounds',type=int)
    a=sub.add_parser('gi-check');a.add_argument('--root',type=Path,default=ROOT)
    a=sub.add_parser('measure');a.add_argument('port');a.add_argument('probabilities',nargs=4,type=float);a.add_argument('--beta',type=float,default=1)
    a=sub.add_parser('calibrate');a.add_argument('port');a.add_argument('--out',required=True)
    a=sub.add_parser('archive');a.add_argument('action',choices=['check','replay']);a.add_argument('module',nargs='?',default='all');a.add_argument('--root',type=Path,default=ROOT)
    a=p.parse_args()
    if a.cmd=='selftest':
        r=selftest(a.stack); print(json.dumps(r,indent=2));
        if a.out:write_new(a.out,r)
    elif a.cmd=='example':write_new(a.out,EXAMPLES[a.name])
    elif a.cmd=='prove':
        if a.max_depth is not None:nat(a.max_depth)
        raw=json.loads(a.problem.read_text()); c=search(raw,a.max_depth,a.stack,True)
        if c is None:print('UNRESOLVED: finite search exhausted');return 2
        write_new(a.out,c);print('PROVED: input clauses inconsistent; certificate independently checked');
    elif a.cmd=='verify':
        ok=verify(json.loads(a.problem.read_text()),json.loads(a.certificate.read_text()),a.hardy);print('PASS' if ok else 'REJECTED');return 0 if ok else 1
    elif a.cmd=='traverse':print(json.dumps(dict(before=[a.state,a.operator],after=split(traverse(pair(a.state,a.operator))))))
    elif a.cmd=='read-memory':print(json.dumps(device(a.port,'READ')))
    elif a.cmd=='live-traverse':
        g=device(a.port,'READ')['sheets']; need(len(g)==4 and all(type(v) is int and 0<=v<=3 for v in g),'invalid hardware read')
        x=4*g[0]+g[1]; c=4*g[2]+g[3]; print(json.dumps(dict(physical_digits=g,input=[x,c],output=split(traverse(pair(x,c))))))
    elif a.cmd=='autonomous':
        if a.rounds is not None:nat(a.rounds)
        r=autonomous(a.jobs,a.output,a.stack,a.rounds);print(json.dumps(r));return 2 if r['unresolved'] else 0
    elif a.cmd=='gi-check':print(json.dumps(gi_check(a.root)))
    elif a.cmd=='measure':
        d=spectral_duties(a.probabilities,a.beta); r=device(a.port,'SUM '+' '.join(map(str,d)));print(json.dumps(dict(duties=d,raw=r,uncalibrated_Z=4*r['adc_mean']/65535,ideal_Z=analog_model(d))))
    elif a.cmd=='calibrate':
        patterns=[[0]*4,[49151]*4]+[[49151 if j==i else 0 for j in range(4)] for i in range(4)]+[[16384,32768,8192,49151]]
        rows=[dict(duties=d,measurement=device(a.port,'SUM '+' '.join(map(str,d)))) for d in patterns]
        offset=rows[0]['measurement']['adc_mean']; gain=(rows[1]['measurement']['adc_mean']-offset)/(4*49151/65535)
        need(gain>0,'no positive calibration gain')
        for row in rows:
            row['expected_Z']=sum(row['duties'])/65535
            row['calibrated_Z']=(row['measurement']['adc_mean']-offset)/gain
            row['error']=row['calibrated_Z']-row['expected_Z']
        r=dict(status='MEASURED_NOT_CERTIFIED',offset=offset,counts_per_Z=gain,rows=rows);write_new(a.out,r);print(json.dumps(r,indent=2))
    elif a.cmd=='archive':return subprocess.call([sys.executable,str(a.root/'CornfieldLabs_Collatz_Omega_XXI.py'),a.action]+([a.module] if a.action=='replay' else []))
    return 0
if __name__=='__main__':raise SystemExit(main())
