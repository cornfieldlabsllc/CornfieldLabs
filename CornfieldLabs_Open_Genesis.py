#!/usr/bin/env python3
# CornfieldLabs | Open Genesis 1.0 | The Unbounded Language
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0/
# Commercial licensing: CornfieldLabsllc@gmail.com
"""The Living Mathematics: Open Genesis, a standalone Tomorrow subsystem.

Open mathematical and algorithmic discovery languages:
* Arbitrary user-defined finite algebras, with operation tables as semantics.
  Enumerate terms, discover identities, synthesize operators from observations,
  admit reusable definitions under exact finite-table certificates. No named
  mathematical domain or fixed list of arithmetic operators is required.
* Natural-number register machines: increment, conditional decrement/jump,
  halt. The unbounded abstract language is Turing complete. Enumerate actual
  control-flow programs, including loops. Practical search is bounded by fuel,
  program length, register count and candidate budget. Example agreement is
  never a proof of universal correctness. An independent inductive certificate
  checker supports affine input/output laws and affine termination rankings.

* An open equational logic accepts arbitrary operation symbols and axioms,
  derives reusable equations and certifies substitutions in arbitrary contexts.
  Results hold in every model of the supplied axioms, not just finite models.
* Domain Genesis discovers congruences and exact quotient algebras from input
  structures, which can then serve as new research universes.
* Targetless exploration invents programs, infers their affine laws, proves
  them and installs new finite definitions across repeated generations.
  Single-writer library; preserve independent backups and source versions.

No LLM, external prover, untrusted host Python execution or network. User tables
are interpreted as exact finite structures, not asserted as universal axioms.
The finite term search uses extensional quotienting: it retains a minimum-cost
representative per discovered function, not every syntactic expression. It may
miss solutions under resource limits. Newly named operations are conservative
abbreviations, not new axioms. No claim of historical novelty or general AI.
All verification uses trusted local source; hashes alone do not prove truth.

python CornfieldLabs_Open_Genesis.py selftest
python CornfieldLabs_Open_Genesis.py demo --out open_genesis_demo.json
python CornfieldLabs_Open_Genesis.py finite job.json --out evidence.json
python CornfieldLabs_Open_Genesis.py machine job.json --out evidence.json
python CornfieldLabs_Open_Genesis.py theory job.json --out theorem.json
python CornfieldLabs_Open_Genesis.py quotient job.json --out structure.json
python CornfieldLabs_Open_Genesis.py verify evidence.json
python CornfieldLabs_Open_Genesis.py library field.json --admit evidence.json
python CornfieldLabs_Open_Genesis.py finite job.json --library field.json
python CornfieldLabs_Open_Genesis.py audit-library field.json
python CornfieldLabs_Open_Genesis.py cultivate job.json field.json --rounds 4
python CornfieldLabs_Open_Genesis.py explore job.json --out discoveries.json
python CornfieldLabs_Open_Genesis.py replay evidence.json
python CornfieldLabs_Open_Genesis.py export evidence.json --out generated.py

The harvest becomes the seed. The seed becomes the harvest.
"""
from __future__ import annotations
import argparse, hashlib, itertools, json, os, sys, tempfile
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict

VERSION='open-genesis-1.0'
MAX_TABLE=4096
MAX_TERMS=100000
MAX_PROGRAMS=2000000
MAX_FUEL=10000


def need(ok, message='invalid evidence'):
    if not ok: raise ValueError(message)


def integer(x, low, high):
    need(type(x) is int and low<=x<=high, 'integer outside supported bounds');return x


def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
def seal(x):return {**x,'sha256':digest(x)}
def unseal(x):need(type(x) is dict and x.get('sha256')==digest({k:v for k,v in x.items() if k!='sha256'}),'hash mismatch')
def keys(x, names):need(type(x) is dict and set(x)==set(names.split()),'unexpected fields')
def read(p):
    def pairs(xs):
        d={}
        for k,v in xs:need(k not in d,'duplicate key');d[k]=v
        return d
    def bad(x):raise ValueError('nonfinite JSON')
    return json.loads(Path(p).read_text(encoding='utf-8'),object_pairs_hook=pairs,parse_constant=bad)
def save(p,x):
    # New evidence is immutable. The library uses a separate atomic update.
    with Path(p).open('x',encoding='utf8') as f:f.write(json.dumps(x,indent=2,sort_keys=True)+'\n')
def atomic(p,x):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
        tmp=Path(f.name);f.write((canonical(x)+'\n').encode());f.flush();os.fsync(f.fileno())
    try:os.replace(tmp,p)
    finally:tmp.unlink(missing_ok=True)

# ---------------------------------------------------------------------------
# I. OPEN MATHEMATICAL SIGNATURES
# ---------------------------------------------------------------------------

def algebra(a):
    keys(a,'carrier operations');n=integer(a['carrier'],1,16);ops=a['operations'];need(type(ops) is dict and len(ops)<=64)
    for name,o in ops.items():
        need(type(name) is str and 0<len(name)<=100 and not name.startswith('derived:'))
        keys(o,'arity table');k=integer(o['arity'],0,3);need(n**k<=MAX_TABLE and type(o['table']) is list and len(o['table'])==n**k)
        for v in o['table']:integer(v,0,n-1)
    return n,ops


def assignments(n,k):return list(itertools.product(range(n),repeat=k))
def index(xs,n):
    j=0
    for x in xs:j=j*n+x
    return j


def term_eval(t,env,n,ops,depth=0):
    need(depth<=128 and type(t) is list and len(t)>=2,'term syntax/depth')
    if t[0]=='v':need(len(t)==2);return env[integer(t[1],0,len(env)-1)]
    need(t[0]=='op' and type(t[1]) is str and t[1] in ops,'unknown operation')
    o=ops[t[1]];need(len(t)==2+o['arity'],'arity mismatch')
    return o['table'][index([term_eval(a,env,n,ops,depth+1) for a in t[2:]],n)]


def term_table(t,n,k,ops):return tuple(term_eval(t,x,n,ops) for x in assignments(n,k))
def term_size(t):return 1+sum(term_size(x) for x in t[2:]) if t[0]=='op' else 1
def references(t):return ({t[1][8:]} if t[1].startswith('derived:') else set()).union(*(references(x) for x in t[2:])) if t[0]=='op' else set()


def library_verify(lib):
    keys(lib,'version records');need(lib['version']==VERSION and type(lib['records']) is list and len(lib['records'])<=256)
    good={}
    for r in lib['records']:
        verify_finite(r,good);need(r['sha256'] not in good,'duplicate definition');good[r['sha256']]=r
    return good


def signature(a,good):
    n,ops=algebra(a);ops=dict(ops);aid=digest(a)
    for k,r in good.items():
        if digest(r['algebra'])==aid and r['term'] is not None:
            ops['derived:'+k]={'arity':r['arity'],'table':r['table']}
    return n,ops


def finite_job(j):
    keys(j,'algebra arity examples max_nodes budget');n,_=algebra(j['algebra']);k=integer(j['arity'],0,3);need(n**k<=MAX_TABLE)
    integer(j['max_nodes'],1,31);integer(j['budget'],1,MAX_TERMS)
    need(type(j['examples']) is list and len(j['examples'])<=n**k)
    examples={}
    for row in j['examples']:
        need(type(row) is list and len(row)==2 and type(row[0]) is list and len(row[0])==k)
        x=tuple(integer(v,0,n-1) for v in row[0]);need(x not in examples,'duplicate example');examples[x]=integer(row[1],0,n-1)
    return examples


def partitions(total,k):
    if k==0:
        if total==0:yield ()
    elif total>=k:
        for i in range(1,total-k+2):
            for p in partitions(total-i,k-1):yield (i,)+p


def enumerate_terms(n,k,ops,max_nodes,budget,example):
    """Bottom-up semantic synthesis; arbitrary signatures, including learned ones.
    The cost of an installed operation is one reference, not expanded cost.
    """
    env=assignments(n,k);seen={};buckets=defaultdict(list);identities=[];attempts=0;winner=None
    constraints=[(index(x,n),v) for x,v in example.items()]
    def admit(t,tab,size):
        nonlocal attempts,winner
        attempts+=1
        if tab in seen:
            if t!=seen[tab] and len(identities)<40:identities.append([seen[tab],t])
            return
        seen[tab]=t;buckets[size].append((t,tab))
        if constraints and winner is None and all(tab[i]==v for i,v in constraints):winner=(t,tab)
    for i in range(k):
        if attempts>=budget:break
        admit(['v',i],tuple(x[i] for x in env),1)
    for name,o in sorted(ops.items()):
        if attempts>=budget:break
        if o['arity']==0:admit(['op',name],tuple([o['table'][0]]*len(env)),1)
    for size in range(2,max_nodes+1):
        if attempts>=budget or winner is not None:break
        for name,o in sorted(ops.items()):
            if not o['arity']:continue
            for sizes in partitions(size-1,o['arity']):
                for children in itertools.product(*(buckets[s] for s in sizes)):
                    if attempts>=budget or winner is not None:break
                    terms,tables=zip(*children);tab=tuple(o['table'][index(x,n)] for x in zip(*tables))
                    admit(['op',name,*terms],tab,size)
                if attempts>=budget or winner is not None:break
            if attempts>=budget or winner is not None:break
    return winner,identities,attempts,seen


def finite_discover(j,good=None):
    good={} if good is None else good;examples=finite_job(j);n,ops=signature(j['algebra'],good);k=j['arity']
    win,identities,attempts,seen=enumerate_terms(n,k,ops,j['max_nodes'],j['budget'],examples)
    # With no target, propose the cheapest nontrivial operation not already a
    # variable or a single primitive application. If absent, report identities.
    if not examples:
        for tab,t in seen.items():
            if t[0]=='op' and any(x[0]=='op' for x in t[2:]) and len(set(tab))>1:win=(t,tab);break
    term,tab=win if win else (None,())
    deps=set() if term is None else references(term)
    for pair in identities:
        for t in pair:deps|=references(t)
    status='UNRESOLVED' if term is None else ('DEFINED_FINITE' if not examples else 'PROVED_FINITE_TARGET' if len(examples)==n**k else 'OBSERVATIONS_MATCHED')
    out=seal({'version':VERSION,'kind':'finite','algebra':j['algebra'],'arity':k,'examples':j['examples'],'term':term,'table':list(tab),'identities':identities,'dependencies':sorted(deps),'status':status,'attempts':attempts,'distinct_functions':len(seen),'max_nodes':j['max_nodes'],'budget':j['budget']})
    verify_finite(out,good);return out


def verify_finite(r,good=None):
    good={} if good is None else good;unseal(r);keys(r,'version kind algebra arity examples term table identities dependencies status attempts distinct_functions max_nodes budget sha256')
    need(r['version']==VERSION and r['kind']=='finite');j={k:r[k] for k in ('algebra','arity','examples','max_nodes','budget')};examples=finite_job(j)
    n,ops=signature(r['algebra'],good);k=r['arity'];deps=set()
    need(type(r['identities']) is list and len(r['identities'])<=40)
    for pair in r['identities']:
        need(type(pair) is list and len(pair)==2);a,b=pair
        need(term_table(a,n,k,ops)==term_table(b,n,k,ops),'false finite identity');deps|=references(a)|references(b)
    if r['term'] is None:need(r['status']=='UNRESOLVED' and r['table']==[])
    else:
        t=r['term'];tab=term_table(t,n,k,ops);need(canonical(list(tab))==canonical(r['table']) and term_size(t)<=r['max_nodes'],'definition mismatch');deps|=references(t)
        need(all(tab[index(x,n)]==v for x,v in examples.items()),'example mismatch')
        expected='DEFINED_FINITE' if not examples else 'PROVED_FINITE_TARGET' if len(examples)==n**k else 'OBSERVATIONS_MATCHED';need(r['status']==expected,'overclaimed target')
    need(r['dependencies']==sorted(deps) and deps<=good.keys(),'missing definition ancestry')
    integer(r['attempts'],0,r['budget']);integer(r['distinct_functions'],0,r['attempts']);return True

# ---------------------------------------------------------------------------
# II. OPEN ALGORITHMIC LANGUAGE (MINSKY REGISTER MACHINE)
# ---------------------------------------------------------------------------
# Instructions: ['H']; ['I',register,next_pc]; ['D',register,zero_pc,positive_pc].
# Natural registers, zero test, increment and decrement. With no resource caps
# this standard register-machine model simulates a Turing machine. Our search
# is finite; programs are never executed as unrestricted host-language code.

def program_ok(p,regs):
    need(type(p) is list and 1<=len(p)<=16,'program length');n=len(p)
    for ins in p:
        need(type(ins) is list and bool(ins));op=ins[0]
        if op=='H':need(ins==['H'])
        elif op=='I':need(len(ins)==3);integer(ins[1],0,regs-1);integer(ins[2],0,n-1)
        elif op=='D':need(len(ins)==4);integer(ins[1],0,regs-1);integer(ins[2],0,n-1);integer(ins[3],0,n-1)
        else:raise ValueError('unknown instruction')


def run(p,regs,x,fuel):
    r=list(x)+[0]*(regs-len(x));pc=0
    for steps in range(fuel):
        ins=p[pc];op=ins[0]
        if op=='H':return r[0],steps+1
        i=ins[1]
        if op=='I':r[i]+=1;pc=ins[2]
        elif r[i]==0:pc=ins[2]
        else:r[i]-=1;pc=ins[3]
    return None,fuel


def machine_job(j):
    keys(j,'inputs registers examples affine max_length budget fuel');k=integer(j['inputs'],1,4);r=integer(j['registers'],k,5)
    integer(j['max_length'],1,8);integer(j['budget'],1,MAX_PROGRAMS);integer(j['fuel'],1,MAX_FUEL)
    need(type(j['examples']) is list and 1<=len(j['examples'])<=256);seen=set()
    for x,y in j['examples']:
        need(type(x) is list and len(x)==k);xt=tuple(integer(v,0,1000000) for v in x);need(xt not in seen);seen.add(xt);integer(y,0,1000000)
    a=j['affine']
    if a is not None and a!='infer':
        need(type(a) is list and len(a)==k+1)
        for v in a:integer(v,-1000000,1000000)
        need(all(y==a[0]+sum(c*v for c,v in zip(a[1:],x)) for x,y in j['examples']),'inconsistent affine contract')
    return k,r


def contract(j):
    """Infer an affine hypothesis only when the samples determine it uniquely.
    This is not evidence of the unknown oracle's behavior outside its samples.
    The machine proof establishes the synthesized program's law, not the oracle.
    """
    a=j['affine']
    if a!='infer':return a
    k=j['inputs']+1
    rows=echelon([[1,*x,y] for x,y in j['examples']])
    piv={next(i for i,x in enumerate(v) if x):v for v in rows}
    if set(piv)!=set(range(k)):return None
    result=[Q(0)]*k
    for i in reversed(range(k)):
        result[i]=piv[i][-1]-sum(piv[i][t]*result[t] for t in range(i+1,k))
    if any(v.denominator!=1 or abs(v)>1000000 for v in result):return None
    out=list(map(int,result))
    return out if all(out[0]+sum(a*b for a,b in zip(out[1:],x))==y for x,y in j['examples']) else None


def program_stream(regs,max_length):
    # Enumerate all programs with exactly one halt in last position. This is
    # sufficient up to control-flow renaming for single-exit machines; search
    # also excludes unreachable instructions and entry at halt except length 1.
    yield [['H']]
    for n in range(2,max_length+1):
        atoms=[['I',r,t] for r in range(regs) for t in range(n)]
        atoms += [['D',r,z,t] for r in range(regs) for z in range(n) for t in range(n)]
        for body in itertools.product(atoms,repeat=n-1):
            p=[*body,['H']];seen={0};todo=[0]
            while todo:
                q=todo.pop()
                for t in p[q][2:]:
                    if t not in seen:seen.add(t);todo.append(t)
            if len(seen)==n:yield p

# ---------------------------------------------------------------------------
# III. AFFINE ABSTRACT INTERPRETATION AND INDEPENDENT INDUCTIVE CHECKING
# ---------------------------------------------------------------------------
# Space is (origin, independent directions), in Q^(registers+input ghosts).
# The ghosts never change. For soundness the abstract space may contain many
# impossible states. A positive decrement branch is conservatively enlarged
# to the entire space; the zero branch is intersected with its exact hyperplane.


def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(c,a):return tuple(c*x for x in a)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),Q(0))
def echelon(vectors):
    rows={}
    for vec in vectors:
        v=tuple(map(Q,vec))
        for i,row in sorted(rows.items()):v=sub(v,scale(v[i],row))
        if any(v):
            i=next(i for i,x in enumerate(v) if x);rows[i]=scale(1/v[i],v)
    return tuple(row for i,row in sorted(rows.items()))
def span_has(v,rows):
    for row in rows:
        i=next(i for i,x in enumerate(row) if x);v=sub(v,scale(v[i],row))
    return not any(v)
def space(o,ds=()):return (tuple(map(Q,o)),echelon(ds))
def contains(a,b):
    if b is None:return True
    if a is None:return False
    return span_has(sub(b[0],a[0]),a[1]) and all(span_has(v,a[1]) for v in b[1])
def join(a,b):
    if a is None:return b
    if b is None:return a
    return space(a[0],(*a[1],*b[1],sub(b[0],a[0])))
def zero_slice(a,i):
    if a is None:return None
    o,ds=a;v=next((v for v in ds if v[i]),None)
    if v is None:return a if o[i]==0 else None
    return space(sub(o,scale(o[i]/v[i],v)),[sub(w,scale(w[i]/v[i],v)) for w in ds])
def shift(a,i,delta):
    if a is None:return None
    o=list(a[0]);o[i]+=delta;return (tuple(o),a[1])
def start_space(k,r):
    n=k+r;ds=[]
    for i in range(k):
        d=[0]*n;d[i]=d[r+i]=1;ds.append(d)
    return space([0]*n,ds)
def edges(p,pc,a):
    op=p[pc]
    if op[0]=='I':yield op[2],shift(a,op[1],1),op[1],1
    if op[0]=='D':
        yield op[2],zero_slice(a,op[1]),op[1],0
        yield op[3],shift(a,op[1],-1),op[1],-1


def affine_spaces(p,k,r):
    ss=[None]*len(p);ss[0]=start_space(k,r)
    for _ in range(len(p)*(k+r+2)+1):
        changed=False
        for pc,a in enumerate(ss):
            if a is None:continue
            for target,b,_,_ in edges(p,pc,a):
                if not contains(ss[target],b):ss[target]=join(ss[target],b);changed=True
        if not changed:return ss
    raise ValueError('abstract interpretation budget')


def ranking(p,r,ss):
    # R(pc,r)=offset[pc]+sum w_i*r_i. Difference constraints ensure a strict
    # decrease on every non-halt transition. Try small nonnegative weights.
    ee=[(i,t,j,d) for i,a in enumerate(ss) if a is not None for t,b,j,d in edges(p,i,a) if b is not None and p[t][0]!='H']
    for w in itertools.product(range(4),repeat=r):
        off=[0]*len(p)
        for iteration in range(len(p)+1):
            change=False
            for i,t,j,d in ee:
                v=off[t]+1+w[j]*d
                if off[i]<v:off[i]=v;change=True
            if not change:return {'weights':list(w),'offsets':off}
    return None


def packed(a):return None if a is None else [[str(x) for x in a[0]],[[str(x) for x in v] for v in a[1]]]
def unpacked(a,n):
    if a is None:return None
    need(type(a) is list and len(a)==2 and type(a[0]) is list and len(a[0])==n and type(a[1]) is list and len(a[1])<=n)
    def row(v):
        need(type(v) is list and len(v)==n and all(type(x) is str and len(x)<=256 for x in v));return tuple(Q(x) for x in v)
    return space(row(a[0]),[row(v) for v in a[1]])


def check_affine(p,k,r,law,cert):
    """Checks induction initiation, every transition, halt consequence and
    termination. Does not invoke the abstract interpreter or ranking search.
    Each state space is an inductive overapproximation of reachable states.
    """
    program_ok(p,r);keys(cert,'spaces ranking');need(type(cert['spaces']) is list and len(cert['spaces'])==len(p));ss=[unpacked(a,k+r) for a in cert['spaces']]
    need(contains(ss[0],start_space(k,r)),'initial invariant fails')
    rank=cert['ranking'];keys(rank,'weights offsets');w=rank['weights'];off=rank['offsets'];need(type(w) is list and len(w)==r and type(off) is list and len(off)==len(p))
    for v in w+off:integer(v,0,1000000000)
    coeff=[1]+[0]*(r-1)+[-c for c in law[1:]];halts=0
    for pc,a in enumerate(ss):
        if a is None:continue
        if p[pc][0]=='H':
            need(dot(coeff,a[0])==law[0] and all(dot(coeff,v)==0 for v in a[1]),'halt contract fails');halts+=1
        for t,b,j,d in edges(p,pc,a):
            need(contains(ss[t],b),'noninductive invariant')
            if b is not None and p[t][0]!='H':need(off[pc]-off[t]-w[j]*d>=1,'nondecreasing rank')
    need(halts>0,'no certified halt state');return True


def prove_affine(p,k,r,law):
    if law is None:return None
    ss=affine_spaces(p,k,r);rk=ranking(p,r,ss)
    if rk is None:return None
    c={'spaces':[packed(a) for a in ss],'ranking':rk}
    try:check_affine(p,k,r,law,c)
    except ValueError:return None
    return c


def machine_discover(j):
    k,r=machine_job(j);law=contract(j);attempts=0;matches=0;best=None;proof=None;trace=[]
    for p in itertools.islice(program_stream(r,j['max_length']),j['budget']):
        attempts+=1
        if not all(run(p,r,x,j['fuel'])[0]==y for x,y in j['examples']):continue
        matches+=1
        if best is None:best=p
        if law is not None:
            proof=prove_affine(p,k,r,law)
            if proof is not None:best=p;break
        else:break
    if best is not None:trace=[list(run(best,r,x,j['fuel'])) for x,y in j['examples']]
    status='PROVED_ALL_NATURALS' if proof else 'OBSERVATIONS_MATCHED' if best else 'UNRESOLVED'
    out=seal(dict(version=VERSION,kind='machine',job=j,law=law,program=best,proof=proof,status=status,example_runs=trace,candidates=attempts,matching_candidates=matches));verify_machine(out);return out


def verify_machine(c):
    unseal(c);keys(c,'version kind job law program proof status example_runs candidates matching_candidates sha256');need(c['version']==VERSION and c['kind']=='machine');j=c['job'];k,r=machine_job(j)
    law=contract(j);need(c['law']==law,'inferred or specified law mismatch');integer(c['candidates'],0,j['budget']);integer(c['matching_candidates'],0,c['candidates']);p=c['program']
    if p is None:need(c['status']=='UNRESOLVED' and c['proof'] is None and c['example_runs']==[]);return True
    program_ok(p,r);need(len(p)<=j['max_length']);trace=[list(run(p,r,x,j['fuel'])) for x,y in j['examples']];need(trace==c['example_runs'] and all(v[0]==y for v,(_,y) in zip(trace,j['examples'])),'sample replay failed')
    if c['proof'] is None:need(c['status']=='OBSERVATIONS_MATCHED')
    else:need(c['status']=='PROVED_ALL_NATURALS' and law is not None);check_affine(p,k,r,law,c['proof'])
    return True

# ---------------------------------------------------------------------------
# IV. PERSISTENCE, EXPORT, AND ADVERSARIAL DEMONSTRATIONS
# ---------------------------------------------------------------------------

def loadlib(p):return {'version':VERSION,'records':[]} if p is None or not Path(p).exists() else read(p)
def admit(p,r):
    lib=loadlib(p);good=library_verify(lib);verify_finite(r,good);need(r['term'] is not None,'no definition to admit')
    if r['sha256'] not in good:lib['records'].append(r);library_verify(lib);atomic(p,lib)
    return {'status':'ADMITTED_DEFINITION','name':'derived:'+r['sha256'],'records':len(lib['records']),'target_status':r['status']}


def verify(r,good=None):
    if r.get('kind')=='finite':return verify_finite(r,good)
    if r.get('kind')=='theory':return verify_theory(r)
    if r.get('kind')=='quotient':return verify_quotient(r)
    if r.get('kind')=='exploration':return verify_exploration(r)
    return verify_machine(r)


def export(r,good=None):
    verify(r,good);need(r['kind'] in ('finite','machine') and r['status']!='UNRESOLVED','no executable result')
    header='# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n# Commercial licensing: CornfieldLabsllc@gmail.com\n# Evidence SHA256: '+r['sha256']+'\n'
    if r['kind']=='finite':
        n=r['algebra']['carrier'];k=r['arity']
        code=f'''N={n}\nARITY={k}\nTABLE={r['table']!r}\ndef compute(*xs):\n    if len(xs)!=ARITY or any(type(x) is not int or not 0<=x<N for x in xs): raise ValueError('outside carrier')\n    i=0\n    for x in xs: i=i*N+x\n    return TABLE[i]\n'''
    else:
        j=r['job'];code=f'''PROGRAM={r['program']!r}\nINPUTS={j['inputs']}\nREGISTERS={j['registers']}\ndef compute(*xs, fuel={j['fuel']}):\n    if len(xs)!=INPUTS or any(type(x) is not int or x<0 for x in xs): raise ValueError('natural numbers required')\n    r=list(xs)+[0]*(REGISTERS-len(xs)); pc=0\n    for _ in range(fuel):\n        ins=PROGRAM[pc]\n        if ins[0]=='H': return r[0]\n        i=ins[1]\n        if ins[0]=='I': r[i]+=1; pc=ins[2]\n        elif r[i]==0: pc=ins[2]\n        else: r[i]-=1; pc=ins[3]\n    raise RuntimeError('fuel exhausted; result unresolved')\n'''
    # Finite lookup tables and bounded machine interpreter only, never user code.
    result=header+'# Mathematical status: '+r['status']+'\n'+code;compile(result,'<open-genesis-export>','exec');return result


def job_finite(a,k,fn=None,nodes=15,budget=10000):
    return dict(algebra=a,arity=k,examples=[] if fn is None else [[list(x),fn(*x)] for x in assignments(a['carrier'],k)],max_nodes=nodes,budget=budget)
def job_machine(k,examples,law=None,regs=None,length=3,budget=20000):
    return dict(inputs=k,registers=regs or k,examples=examples,affine=law,max_length=length,budget=budget,fuel=200)


def demo():
    # All domain semantics enter through external-style operation tables. No
    # NAND/XOR, group law or addition synthesis rule exists in the searcher.
    a={'carrier':2,'operations':{'seed':{'arity':2,'table':[1,1,1,0]}}}
    xor=finite_discover(job_finite(a,2,lambda x,y:x^y));need(xor['status']=='PROVED_FINITE_TARGET')
    good={xor['sha256']:xor}
    # Derived operation used as a new symbol for a three-input computation.
    parity=finite_discover(job_finite(a,3,lambda x,y,z:x^y^z,nodes=31,budget=100000),good);need(parity['status']=='PROVED_FINITE_TARGET' and xor['sha256'] in parity['dependencies'])
    cold=finite_discover(job_finite(a,3,lambda x,y,z:x^y^z,nodes=31,budget=100000));need(cold['status']=='PROVED_FINITE_TARGET')
    # Arbitrary previously unknown finite algebra, with opaque labels.
    b={'carrier':5,'operations':{'mystery':{'arity':2,'table':[(2*x+y)%5 for x,y in assignments(5,2)]}}}
    arbitrary=finite_discover(job_finite(b,1,lambda x:4*x%5));need(arbitrary['status']=='PROVED_FINITE_TARGET')
    free=finite_discover(job_finite(b,2));need(free['term'] is not None and free['status']=='DEFINED_FINITE' and free['identities'])
    add=machine_discover(job_machine(2,[[[0,0],0],[[1,0],1],[[0,2],2],[[2,3],5],[[4,1],5]],'infer'));need(add['law']==[0,1,1] and add['status']=='PROVED_ALL_NATURALS')
    successor=machine_discover(job_machine(1,[[[0],1],[[2],3],[[5],6]],[1,1]));need(successor['status']=='PROVED_ALL_NATURALS')
    th=theory_discover(theory_example());need(th['status']=='PROVED_FROM_AXIOMS' and len(th['steps'])>1)
    qa={'carrier':6,'operations':{'combine':{'arity':2,'table':[(x+y)%6 for x,y in assignments(6,2)]}}}
    qu=quotient_discover({'algebra':qa,'budget':30000});need(qu['status']=='PROVED_QUOTIENT' and qu['quotient']['carrier']==2)
    # A newly discovered universe is immediately usable by the same term engine.
    child=finite_discover(job_finite(qu['quotient'],2,lambda x,y:(x+y)%2));need(child['status']=='PROVED_FINITE_TARGET')
    ex=explore_machine({'inputs':2,'registers':2,'max_length':3,'budget':500,'fuel':40,'limit':20});need(len(ex['records'])>=5 and any(c['law']==[0,1,1] for c in ex['records']))
    return {'exploration':ex,'quotient':qu,'quotient_child':child,'theory':th,'finite':[xor,parity,cold,arbitrary,free],'machines':[add,successor],'metrics':{'xor_nodes':term_size(xor['term']),'parity_warm_nodes':term_size(parity['term']),'parity_cold_nodes':term_size(cold['term']),'parity_warm_attempts':parity['attempts'],'parity_cold_attempts':cold['attempts'],'add_candidates':add['candidates'],'add_program':add['program'],'add_status':add['status'],'inferred_addition_law':add['law'],'successor_candidates':successor['candidates']}}


def selftest():
    d=demo();xor,parity,cold,arbitrary,free=d['finite'];add,succ=d['machines'];good={xor['sha256']:xor};checks=0;attacks=0
    def reject(fn):
        nonlocal attacks
        try:fn()
        except (ValueError,TypeError,KeyError,IndexError):attacks+=1
        else:raise AssertionError('invalid evidence accepted')
    def mutate(r,field,value):return seal({**{k:v for k,v in r.items() if k!='sha256'},field:value})
    for a in range(20):
        for b in range(20):need(run(add['program'],2,[a,b],200)[0]==a+b);checks+=1
    for r in d['finite']:
        env=good if r is parity else {};need(verify_finite(r,env));ns={};exec(export(r,env),ns)
        for x,y in zip(assignments(r['algebra']['carrier'],r['arity']),r['table']):need(ns['compute'](*x)==y);checks+=1
    for r in d['machines']:
        need(verify_machine(r));ns={};exec(export(r),ns)
        for x,y in r['job']['examples']:need(ns['compute'](*x)==y);checks+=1
    reject(lambda:verify_finite(mutate(xor,'table',[0]*4)))
    reject(lambda:verify_finite(mutate(xor,'identities',[[['v',0],['v',1]]])))
    reject(lambda:verify_finite(parity,{}))
    reject(lambda:verify_finite(mutate(parity,'dependencies',[]),good))
    reject(lambda:verify_machine(mutate(add,'proof',None)))
    bad=json.loads(canonical(add['proof']));bad['ranking']['weights']=[0,0];bad['ranking']['offsets']=[0]*len(add['program']);reject(lambda:verify_machine(mutate(add,'proof',bad)))
    bad=json.loads(canonical(add['proof']));bad['spaces'][0]=None;reject(lambda:verify_machine(mutate(add,'proof',bad)))
    reject(lambda:verify_machine(mutate(add,'law',[1,1,1])))
    falsejob={**add['job'],'affine':[1,1,1],'examples':[[x,y+1] for x,y in add['job']['examples']]};reject(lambda:verify_machine(mutate(add,'job',falsejob)))
    # Sparse observations do not establish an unknown target outside samples.
    partial=job_finite(xor['algebra'],2);partial['examples']=[[[0,0],0]];r=finite_discover(partial);need(r['status']=='OBSERVATIONS_MATCHED');reject(lambda:verify_finite(mutate(r,'status','PROVED_FINITE_TARGET')))
    qu=d['quotient'];need(verify_quotient(qu) and verify_finite(d['quotient_child']));reject(lambda:verify_quotient(mutate(qu,'mapping',[0,0,0,1,1,1])))
    th=d['theory'];need(verify_theory(th));bad=json.loads(canonical(th['steps']));bad[0]['result']=['v','forged'];reject(lambda:verify_theory(mutate(th,'steps',bad)))
    reject(lambda:verify_theory(mutate(th,'conclusion',['v','forged'])))
    ex=d['exploration'];need(verify_exploration(ex) and replay(ex));reject(lambda:verify_exploration(mutate(ex,'records',ex['records']+[ex['records'][0]])))
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'library.json';admit(p,xor);admit(p,parity);need(len(library_verify(read(p)))==2);admit(p,xor);need(len(library_verify(read(p)))==2)
        lib=read(p);lib['records'].reverse();reject(lambda:library_verify(lib))
        newfield=Path(tmp)/'cultivation.json';cv=cultivate(job_finite(arbitrary['algebra'],2),newfield,4);need(len(cv['created'])>=2 and len(library_verify(read(newfield)))==len(cv['created']))
    return {'status':'PASS','version':VERSION,**d['metrics'],'finite_definitions':len(d['finite']),'autonomous_definitions_installed':len(cv['created']),'targetless_program_laws':len(ex['records']),'targetless_program_candidates':ex['attempts'],'targetless_discovery_replay':'PASS','equational_proof_steps':len(th['steps']),'quotient_carrier_before':qu['job']['algebra']['carrier'],'quotient_carrier_after':qu['quotient']['carrier'],'quotient_partitions_tested':qu['attempts'],'quotient_child_verified':True,'equational_start_nodes':term_size(th['job']['start']),'equational_result_nodes':term_size(th['conclusion']),'unbounded_affine_program_proofs':len(d['machines']),'finite_identities_checked':sum(len(r['identities']) for r in d['finite']),'execution_controls':checks,'invalid_evidence_rejected':attacks,'persistent_dependency_replay':'PASS','scope':'arbitrary supported finite signatures and quotients; equations conditional on supplied axioms; bounded universal-machine synthesis and affine proof fragment'}


# ---------------------------------------------------------------------------
# V. OPEN AXIOMATIC LANGUAGE: EQUATIONAL PROOF SYNTHESIS
# ---------------------------------------------------------------------------
# Universal equations over arbitrary user signatures, not just finite tables.
# Each rewrite is a substitution instance of an explicitly stated equality,
# in a term context. Sound in every algebra satisfying the supplied axioms.
# No assertion that the axioms are consistent or true of an intended model.

def symbolic(t,sig,depth=0):
    need(depth<=64 and type(t) is list and len(t)>=2,'invalid symbolic term')
    if t[0]=='v':
        need(len(t)==2 and type(t[1]) is str and 0<len(t[1])<=100);return {t[1]}
    need(t[0]=='op' and type(t[1]) is str and t[1] in sig and len(t)==2+sig[t[1]],'symbolic signature mismatch')
    return set().union(*(symbolic(x,sig,depth+1) for x in t[2:]))


def theory_job(j):
    keys(j,'signature axioms start target max_nodes max_steps budget');sig=j['signature']
    need(type(sig) is dict and 0<len(sig)<=64)
    for name,a in sig.items():need(type(name) is str and 0<len(name)<=100);integer(a,0,4)
    integer(j['max_nodes'],1,64);integer(j['max_steps'],0,24);integer(j['budget'],1,20000)
    need(type(j['axioms']) is list and len(j['axioms'])<=64)
    for pair in j['axioms']:
        need(type(pair) is list and len(pair)==2)
        for t in pair:symbolic(t,sig);need(term_size(t)<=64)
    symbolic(j['start'],sig);need(term_size(j['start'])<=j['max_nodes'])
    if j['target'] is not None:symbolic(j['target'],sig);need(term_size(j['target'])<=j['max_nodes'])
    return sig


def match(pattern,t,env):
    if pattern[0]=='v':
        if pattern[1] in env:return env[pattern[1]]==t
        env[pattern[1]]=t;return True
    return t[:2]==pattern[:2] and len(t)==len(pattern) and all(match(a,b,env) for a,b in zip(pattern[2:],t[2:]))


def instantiate(t,env):return env[t[1]] if t[0]=='v' else ['op',t[1],*[instantiate(x,env) for x in t[2:]]]
def locations(t,path=()):
    yield path,t
    if t[0]=='op':
        for i,x in enumerate(t[2:]):yield from locations(x,path+(i,))
def replace_at(t,path,b):
    if not path:return b
    need(t[0]=='op');i=integer(path[0],0,len(t)-3);out=list(t);out[i+2]=replace_at(t[i+2],path[1:],b);return out


def rewrite(t,path,axiom,reverse,sig):
    need(type(path) is list and type(reverse) is bool);part=t
    for i in path:need(part[0]=='op');part=part[integer(i,0,len(part)-3)+2]
    lhs,rhs=axiom[::-1] if reverse else axiom
    need(symbolic(rhs,sig)<=symbolic(lhs,sig),'unbound replacement variables')
    env={};need(match(lhs,part,env),'axiom does not match');return replace_at(t,path,instantiate(rhs,env))


def theory_discover(j):
    sig=theory_job(j);start=j['start'];seen={canonical(start)};queue=[(start,[])];head=0;best=(start,[]);found=False;attempts=0
    # Budget counts attempted rewrites, including failed matches.
    while head<len(queue) and attempts<j['budget']:
        t,steps=queue[head];head+=1
        if (term_size(t),canonical(t))<(term_size(best[0]),canonical(best[0])):best=(t,steps)
        if j['target'] is not None and t==j['target']:best=(t,steps);found=True;break
        if len(steps)>=j['max_steps']:continue
        for path,part in locations(t):
            for ai,axiom in enumerate(j['axioms']):
                for rev in (False,True):
                    if attempts>=j['budget']:break
                    attempts+=1
                    try:u=rewrite(t,list(path),axiom,rev,sig)
                    except ValueError:continue
                    if term_size(u)>j['max_nodes']:continue
                    key=canonical(u)
                    if key not in seen:
                        seen.add(key);newsteps=steps+[{'path':list(path),'axiom':ai,'reverse':rev,'result':u}];queue.append((u,newsteps))
                        if (term_size(u),canonical(u))<(term_size(best[0]),canonical(best[0])):best=(u,newsteps)
                        if j['target'] is not None and u==j['target']:best=(u,newsteps);found=True;break
                if found or attempts>=j['budget']:break
            if found or attempts>=j['budget']:break
        if found:break
    t,steps=best;status='PROVED_FROM_AXIOMS' if j['target'] is None or found else 'UNRESOLVED_TARGET'
    r=seal(dict(version=VERSION,kind='theory',job=j,conclusion=t,steps=steps,status=status,attempts=attempts,visited=len(seen)));verify_theory(r);return r


def verify_theory(r):
    unseal(r);keys(r,'version kind job conclusion steps status attempts visited sha256');need(r['version']==VERSION and r['kind']=='theory');j=r['job'];sig=theory_job(j);t=j['start']
    need(type(r['steps']) is list and len(r['steps'])<=j['max_steps']);integer(r['attempts'],0,j['budget']);integer(r['visited'],1,r['attempts']+1)
    for step in r['steps']:
        keys(step,'path axiom reverse result');i=integer(step['axiom'],0,len(j['axioms'])-1);u=rewrite(t,step['path'],j['axioms'][i],step['reverse'],sig)
        need(u==step['result'] and term_size(u)<=j['max_nodes'],'invalid rewrite proof');t=u
    need(t==r['conclusion'],'conclusion mismatch');expected='PROVED_FROM_AXIOMS' if j['target'] is None or t==j['target'] else 'UNRESOLVED_TARGET';need(r['status']==expected,'incorrect theorem status');return True


def theory_example():
    x,y,z=[['v',v] for v in 'xyz'];e=['op','e'];f=lambda a,b:['op','f',a,b];g=lambda a,b:['op','g',a,b]
    # No arithmetic interpretation is built into the checker. These are merely
    # stipulated identities. The conclusion holds in every model of them.
    return {'signature':{'f':2,'g':2,'e':0},'axioms':[[f(x,e),x],[f(e,x),x],[g(x,f(y,z)),f(g(x,y),g(x,z))]],'start':f(g(f(x,e),y),g(x,f(e,z))),'target':g(x,f(y,z)),'max_nodes':25,'max_steps':6,'budget':10000}


# ---------------------------------------------------------------------------
# VI. DOMAIN GENESIS: DISCOVER NEW QUOTIENT ALGEBRAS
# ---------------------------------------------------------------------------
# A partition is admissible precisely when every supplied operation is
# congruence-compatible. Its quotient is a new exact finite structure; the
# projection is a surjective homomorphism. No group or ring rules are assumed.

def partition_stream(n):
    def rec(prefix):
        if len(prefix)==n:yield prefix;return
        for i in range(max(prefix)+2):yield from rec(prefix+[i])
    yield from rec([0])


def quotient_job(j):
    keys(j,'algebra budget');n,ops=algebra(j['algebra']);need(n<=9,'quotient enumeration carrier limit');integer(j['budget'],1,30000);return n,ops


def quotient_of(a,mapping):
    n,ops=algebra(a);need(type(mapping) is list and len(mapping)==n)
    for x in mapping:integer(x,0,n-1)
    k=max(mapping)+1;need(set(mapping)==set(range(k)) and 1<k<n,'nontrivial surjection required')
    out={}
    for name,o in sorted(ops.items()):
        ar=o['arity'];table=[None]*(k**ar)
        for xs,v in zip(assignments(n,ar),o['table']):
            i=index([mapping[x] for x in xs],k);value=mapping[v]
            need(table[i] is None or table[i]==value,'partition is not a congruence')
            table[i]=value
        need(None not in table);out[name]={'arity':ar,'table':table}
    return {'carrier':k,'operations':out}


def quotient_discover(j):
    n,_=quotient_job(j);attempts=0;good=[]
    for mapping in itertools.islice(partition_stream(n),j['budget']):
        attempts+=1
        try:q=quotient_of(j['algebra'],mapping)
        except ValueError:continue
        good.append((q['carrier'],mapping,q))
    if good:_,m,q=min(good,key=lambda v:(v[0],v[1]));status='PROVED_QUOTIENT'
    else:m=q=None;status='UNRESOLVED'
    r=seal(dict(version=VERSION,kind='quotient',job=j,mapping=m,quotient=q,status=status,attempts=attempts));verify_quotient(r);return r


def verify_quotient(r):
    unseal(r);keys(r,'version kind job mapping quotient status attempts sha256');need(r['version']==VERSION and r['kind']=='quotient');j=r['job'];quotient_job(j);integer(r['attempts'],0,j['budget'])
    if r['mapping'] is None:need(r['status']=='UNRESOLVED' and r['quotient'] is None);return True
    need(r['status']=='PROVED_QUOTIENT' and quotient_of(j['algebra'],r['mapping'])==r['quotient'],'quotient certificate mismatch');return True



# ---------------------------------------------------------------------------
# VII. AUTONOMOUS RESEARCH WITHOUT A PREDECLARED TARGET
# ---------------------------------------------------------------------------

def cultivate(job,field,rounds):
    """Search, name, install, and reuse definitions without target examples.
    Single-writer local library; failure leaves already admitted records intact.
    """
    finite_job(job);need(not job['examples'],'cultivation requires no target examples');integer(rounds,1,32)
    created=[]
    for _ in range(rounds):
        good=library_verify(loadlib(field));r=finite_discover(job,good)
        if r['term'] is None:break
        if any(v['algebra']==r['algebra'] and v['arity']==r['arity'] and v['table']==r['table'] for v in good.values()):break
        admit(field,r);created.append({'id':r['sha256'],'term':r['term'],'dependencies':r['dependencies'],'table':r['table']})
    return {'status':'COMMITTED' if created else 'NO_NEW_DEFINITION','created':created,'records':len(library_verify(loadlib(field))),'scope':'new definitions relative to this finite algebra and library, not historical novelty'}


def explore_job(j):
    keys(j,'inputs registers max_length budget fuel limit');k=integer(j['inputs'],1,3);r=integer(j['registers'],k,5)
    integer(j['max_length'],1,5);integer(j['budget'],1,10000);integer(j['fuel'],1,1000);integer(j['limit'],1,50);return k,r


def explore_machine(j):
    """No specified target function. Programs generate their own observations;
    infer candidate laws and retain only independently proved total programs.
    Novelty is by distinct affine laws in this experiment, not in history.
    """
    k,r=explore_job(j);laws=set();records=[];attempts=0;sample_halts=0
    grid=list(itertools.product(range(3),repeat=k))
    for p in itertools.islice(program_stream(r,j['max_length']),j['budget']):
        attempts+=1;runs=[run(p,r,x,j['fuel']) for x in grid]
        if any(v is None for v,_ in runs):continue
        sample_halts+=1
        ex=[[list(x),v] for x,(v,_) in zip(grid,runs)]
        task={'inputs':k,'registers':r,'examples':ex,'affine':'infer','max_length':j['max_length'],'budget':j['budget'],'fuel':j['fuel']}
        law=contract(task)
        if law is None or tuple(law) in laws:continue
        proof=prove_affine(p,k,r,law)
        if proof is None:continue
        c=seal(dict(version=VERSION,kind='machine',job=task,law=law,program=p,proof=proof,status='PROVED_ALL_NATURALS',example_runs=[list(v) for v in runs],candidates=attempts,matching_candidates=1));verify_machine(c)
        laws.add(tuple(law));records.append(c)
        if len(records)>=j['limit']:break
    out=seal(dict(version=VERSION,kind='exploration',job=j,records=records,attempts=attempts,sample_halts=sample_halts,status='VERIFIED_DISCOVERIES' if records else 'UNRESOLVED'));verify_exploration(out);return out


def verify_exploration(r):
    unseal(r);keys(r,'version kind job records attempts sample_halts status sha256');need(r['version']==VERSION and r['kind']=='exploration');j=r['job'];k,n=explore_job(j)
    integer(r['attempts'],0,j['budget']);integer(r['sample_halts'],0,r['attempts']);need(type(r['records']) is list and len(r['records'])<=min(j['limit'],r['sample_halts']));laws=set()
    for c in r['records']:
        verify_machine(c);t=c['job'];need(c['status']=='PROVED_ALL_NATURALS' and t['affine']=='infer' and (t['inputs'],t['registers'])==(k,n) and all(t[f]==j[f] for f in ('max_length','budget','fuel')))
        need([x for x,y in t['examples']]==[list(x) for x in itertools.product(range(3),repeat=k)],'exploration observation grid mismatch')
        law=tuple(c['law']);need(law not in laws,'duplicate law');laws.add(law)
    need(r['status']==('VERIFIED_DISCOVERIES' if laws else 'UNRESOLVED'));return True


def replay(r,good=None):
    """Recompute discovery (not merely its mathematical certificate). Supply
    exactly the prior library snapshot for a finite discovery with inheritance.
    Runtime/fuel budgets are identical. No wall clock values enter evidence.
    """
    verify(r,good);kind=r['kind']
    if kind=='finite':fresh=finite_discover({k:r[k] for k in ('algebra','arity','examples','max_nodes','budget')},good)
    else:fresh={'machine':machine_discover,'theory':theory_discover,'quotient':quotient_discover,'exploration':explore_machine}[kind](r['job'])
    need(canonical(fresh)==canonical(r),'discovery replay differs');return True



def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);s=p.add_subparsers(dest='command',required=True)
    for c in ('selftest','demo'):
        q=s.add_parser(c);q.add_argument('--out')
    for c in ('finite','machine','theory','quotient','explore','verify','replay','export'):
        q=s.add_parser(c);q.add_argument('input');q.add_argument('--library');q.add_argument('--out')
    q=s.add_parser('library');q.add_argument('field');q.add_argument('--admit',required=True)
    q=s.add_parser('cultivate');q.add_argument('input');q.add_argument('field');q.add_argument('--rounds',type=int,default=4);q.add_argument('--out')
    q=s.add_parser('audit-library');q.add_argument('field')
    a=p.parse_args(argv)
    if a.command=='selftest':v=selftest()
    elif a.command=='demo':v=demo()
    elif a.command=='library':v=admit(a.field,read(a.admit))
    elif a.command=='cultivate':v=cultivate(read(a.input),a.field,a.rounds)
    elif a.command=='audit-library':need(Path(a.field).is_file(),'missing library');v={'status':'VERIFIED','records':list(library_verify(read(a.field)))}
    else:
        good=library_verify(loadlib(a.library));j=read(a.input)
        if a.command=='finite':v=finite_discover(j,good)
        elif a.command=='machine':v=machine_discover(j)
        elif a.command=='theory':v=theory_discover(j)
        elif a.command=='quotient':v=quotient_discover(j)
        elif a.command=='explore':v=explore_machine(j)
        elif a.command=='replay':replay(j,good);v={'status':'REPRODUCED','sha256':j['sha256']}
        elif a.command=='verify':verify(j,good);v={'status':'VERIFIED','mathematical_status':j['status'],'sha256':j['sha256']}
        else:
            need(a.out,'export requires --out');code=export(j,good)
            with Path(a.out).open('x',encoding='utf8') as f:f.write(code)
            v={'status':'EXPORTED','source_sha256':hashlib.sha256(code.encode()).hexdigest()};a.out=None
    if getattr(a,'out',None):save(a.out,v)
    print(json.dumps(v,indent=2,sort_keys=True));return 0


if __name__=='__main__':
    try:raise SystemExit(main())
    except (ValueError,TypeError,KeyError,IndexError,OSError,ArithmeticError,RecursionError) as e:
        print('INVALID_OR_UNRESOLVED:',e,file=sys.stderr);raise SystemExit(2)
