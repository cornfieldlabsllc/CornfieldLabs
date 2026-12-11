#!/usr/bin/env python3
"""SAT-SQUATCH OMEGA INFINITY 3.0 | The Living Arithmetic
CornfieldLabs LLC | Robert W. Jones | December 2026
AI-assisted research implementation. Standalone Python 3.10+; no Python dependencies.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
License designation proposed for this research implementation; see README.

Retains Omega Core 1.0 and adds certified propagation, GF(2) inference,
recursive factorization, separator branching, symbolic modular quotients,
circuit DAGs, bounded discovery, optional native residue support, pure-CNF
DRUP export, replay checking, and local benchmarking.
2.0 adds exact arithmetic-to-CNF/RUP transport for all seven supported modes,
polynomial theorem synthesis and a native arbitrary-precision C++ kernel.
Not a universal theorem prover, unrestricted arithmetic converter or proof of P=NP.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass, asdict
from functools import lru_cache
from itertools import product
from pathlib import Path
from math import prod, log2, comb, gcd
import argparse
import hashlib
import json
import os
import random
import tempfile
import time
import sys

VERSION = 'omega-core-1.0'
PRIMES = (2, 3, 5, 7)
DIGITS = '23456789'
V = ((0,0,0,0),(0,0,0,0),(1,0,0,0),(0,1,0,0),(2,0,0,0),
     (0,0,1,0),(1,1,0,0),(0,0,0,1),(3,0,0,0),(0,2,0,0))
MODES = {'raw','canonical','terminal','product','product_mod','persistence','reserve'}

# ### EQUATIONS: J(N) = product of active digits 2..9; empty product = 1.
# ### TEACHINGS: 0 and 1 are both explicitly removed. Persistence here is
# counted on the actual integer, not on its canonical trailing-zero quotient.
def digit_product(n):
    if type(n) is not int or n < 0: raise ValueError('nonnegative integer required')
    s = str(n)
    return prod(int(d)**s.count(d) for d in DIGITS)

def trajectory(n):
    if type(n) is not int or n < 0: raise ValueError('nonnegative integer required')
    out = [n]
    while n >= 10:
        n = digit_product(n); out.append(n)
    return out

def raw_value(v): return prod(p**e for p,e in zip(PRIMES,v))
def canonical(v): return (v[0]-v[2],v[1],v[3])
def canonical_value(q):
    r,b,d=q; return 2**max(r,0)*5**max(-r,0)*3**b*7**d

def exponents(n):
    s=str(n); a,b,c,d,e,f,g,h=(s.count(i) for i in DIGITS)
    return (a+2*c+e+3*g,b+e+2*h,d,f)

def transport(q): return canonical(exponents(canonical_value(q)))

def minimum_digits(q):
    r,b,d=q
    return d+((2*r+3*b+5)//6 if r>=0 else -r+(b+1)//2)

def inverse_witness(q):
    r,b,d=q
    if b<0 or d<0: raise ValueError('negative odd-prime exponent')
    u,x=divmod(max(r,0),3); v,y=divmod(b,2)
    extra={(0,0):'',(1,0):'2',(2,0):'4',(0,1):'3',(1,1):'6',(2,1):'34'}[x,y]
    s=''.join(sorted('8'*u+'9'*v+'5'*max(-r,0)+'7'*d+extra)) or '1'
    assert digit_product(int(s))==canonical_value(q)
    assert len(s)==max(1,minimum_digits(q))
    return s

def state_bound(L,quotient=True):
    if type(L) is not int or L<0: raise ValueError('nonnegative length required')
    return (L+1)*(8*L*L+13*L+6)//6 if quotient else comb(L+2,2)**2

# ### EQUATIONS: state equality must preserve the requested observable.
# ### TEACHINGS: raw products, raw persistence and valuations may NOT use
# the trailing-zero quotient. Terminal outcomes may use it. Modular products
# use a separate exact multiplicative monoid, not the virtual signed phase.
@dataclass(frozen=True)
class Limits:
    max_states: int = 200_000
    max_transitions: int = 5_000_000
    max_parent_records: int = 1_000_000
    seconds: float = 30.0

class BudgetExceeded(Exception): pass

def json_bytes(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def digest(x): return hashlib.sha256(json_bytes(x)).hexdigest()

def integer(x, name, lo=None, hi=None):
    if type(x) is not int or (lo is not None and x<lo) or (hi is not None and x>hi):
        raise ValueError('invalid '+name)
    return x

def keys(obj, allowed, required=()):
    if not isinstance(obj,dict) or set(obj)-set(allowed) or set(required)-set(obj):
        raise ValueError('invalid object fields')

def normalize(spec):
    """Canonical, strict problem schema. Variable indices are zero-based."""
    keys(spec,('domains','clauses','constraints'),('domains',))
    if not isinstance(spec['domains'],list): raise ValueError('domains must be a list')
    ds=[]
    for domain in spec['domains']:
        if not isinstance(domain,(list,tuple)) or not domain: raise ValueError('empty domain')
        ds.append(sorted(set(integer(d,'digit',0,9) for d in domain)))
    n=len(ds); clauses=[]
    for clause in spec.get('clauses',[]):
        if not isinstance(clause,list): raise ValueError('clause must be a list')
        merged=defaultdict(set)
        for literal in clause:
            if not isinstance(literal,(list,tuple)) or len(literal)!=2: raise ValueError('literal [var, digits] required')
            i=integer(literal[0],'variable',0,n-1)
            if not isinstance(literal[1],(list,tuple)): raise ValueError('literal digits must be a list')
            merged[i].update(integer(d,'literal digit',0,9) for d in literal[1])
        parts=[[i,sorted(s.intersection(ds[i]))] for i,s in sorted(merged.items()) if s.intersection(ds[i])]
        if any(s==ds[i] for i,s in parts): continue # tautology
        clauses.append(parts)
    clauses=sorted({json_bytes(c):c for c in clauses}.values(),key=json_bytes)
    cs=[]
    for c in spec.get('constraints',[]):
        keys(c,('mode','scope','target','modulus'),('mode','target'))
        mode=c['mode']
        if mode not in MODES: raise ValueError('unsupported arithmetic mode')
        scope=c.get('scope',list(range(n)))
        if not isinstance(scope,list): raise ValueError('scope must be a list')
        scope=[integer(i,'scope variable',0,n-1) for i in scope]
        if len(scope)!=len(set(scope)): raise ValueError('duplicate scope variable')
        target=c['target']; out={'mode':mode,'scope':sorted(scope)}
        if mode in ('raw','canonical'):
            size=4 if mode=='raw' else 3
            if not isinstance(target,(list,tuple)) or len(target)!=size: raise ValueError('invalid exponent vector')
            out['target']=[integer(x,'exponent',None if mode=='canonical' and j==0 else 0) for j,x in enumerate(target)]
        elif mode=='product': out['target']=integer(target,'product',1)
        elif mode=='reserve': out['target']=integer(target,'minimum valuation',0)
        else:
            if not isinstance(target,(list,tuple)) or not target: raise ValueError('nonempty target set required')
            if mode=='product_mod':
                m=integer(c.get('modulus'),'modulus',2);out['modulus']=m;lo,hi=0,m-1
            elif mode=='terminal':lo,hi=1,9
            else:lo,hi=0,None
            out['target']=sorted(set(integer(x,'target',lo,hi) for x in target))
        if 'modulus' in c and mode!='product_mod': raise ValueError('unexpected modulus')
        cs.append(out)
    cs=sorted({json_bytes(c):c for c in cs}.values(),key=json_bytes)
    return {'domains':ds,'clauses':clauses,'constraints':cs}

def zero(c):
    mode=c['mode']
    if mode=='product_mod': return (1%c['modulus'],)
    return (0,)* (3 if mode in ('canonical','terminal') else 4)

def add_digit(q,d,c):
    if c['mode']=='product_mod': return (q[0]*max(1,d)%c['modulus'],)
    v=V[d]; v=canonical(v) if c['mode'] in ('canonical','terminal') else v
    return tuple(x+y for x,y in zip(q,v))

@lru_cache(maxsize=100_000)
def tail_info(n):
    t=trajectory(n);return t[-1],len(t)-1

def accept(q,c):
    mode=c['mode'];t=c['target']
    if mode in ('raw','canonical'):return q==tuple(t)
    if mode=='product_mod':return q[0] in t
    if mode=='product':return raw_value(q)==t
    if mode=='reserve':return min(q)>=t
    if mode=='terminal':return tail_info(canonical_value(q))[0] in t
    if mode=='persistence':return tail_info(raw_value(q))[1] in t
    raise ValueError('unknown mode')

def validate_order(order,n):
    if not isinstance(order,(list,tuple)) or len(order)!=n or any(type(i) is not int for i in order) or set(order)!=set(range(n)):
        raise ValueError('order must be a permutation')
    return list(order)

def choose_order(spec, strategy='frontier'):
    n=len(spec['domains']); pending=set(range(n)); order=[]; done=set()
    if strategy=='natural':return list(range(n))
    if strategy=='reverse':return list(reversed(range(n)))
    if strategy=='small_domain':return sorted(range(n),key=lambda i:(len(spec['domains'][i]),i))
    if strategy!='frontier':raise ValueError('unknown ordering strategy')
    # Greedy structural estimate: prefer closing active clauses/aggregates.
    scopes=[set(i for i,_ in c) for c in spec['clauses']]+[set(c['scope']) for c in spec['constraints']]
    incidence=[[] for _ in range(n)]
    for s in scopes:
        for i in s:incidence[i].append(s)
    while pending:
        def score(i):
            closed=sum(s-{i}<=done for s in incidence[i]); opened=sum(not(s&done) and len(s)>1 for s in incidence[i]);
            return (opened-2*closed,len(spec['domains'][i]),-len(incidence[i]),i)
        i=min(pending,key=score);pending.remove(i);done.add(i);order.append(i)
    return order

def layer_hash(layer):
    # Streaming digest of deterministic, sorted exact rows; count included.
    h=hashlib.sha256()
    for (mask,qs),w in sorted(layer.items()):h.update(json_bytes([mask,qs,w])+b'\n')
    return h.hexdigest()

def enforce(lim,started,transitions=0,states=0,parents=0):
    if states>lim.max_states:raise BudgetExceeded('state budget')
    if transitions>lim.max_transitions:raise BudgetExceeded('transition budget')
    if parents>lim.max_parent_records:raise BudgetExceeded('witness-record budget')
    if time.monotonic()-started>lim.seconds:raise BudgetExceeded('time budget')

# ### EQUATIONS: W_{i+1}(q') = sum_{q,d: T_i(q,d)=q'} W_i(q).
# ### TEACHINGS: a state contains the live Boolean-clause satisfaction mask
# and each active aggregate. Closed constraints are checked then forgotten.
# All surviving prefixes in a state have identical future possibilities.
def solve_problem(spec, order=None, limits=Limits(), strategy='frontier'):
    spec=normalize(spec);ds=spec['domains'];cs=spec['constraints'];clauses=spec['clauses'];n=len(ds)
    started=time.monotonic();order=choose_order(spec,strategy) if order is None else validate_order(order,n)
    pos={i:j for j,i in enumerate(order)}; closes=[0]*n; hits=[defaultdict(int) for _ in range(n)]
    active=[[] for _ in range(n)]; cclose=[[] for _ in range(n)]
    for j,cl in enumerate(clauses):
        if cl:
            closes[max(pos[i] for i,_ in cl)]|=1<<j
            for i,allowed in cl:
                for d in allowed:hits[i][d]|=1<<j
    zs=tuple(zero(c) for c in cs)
    for j,c in enumerate(cs):
        for i in c['scope']:active[i].append(j)
        if c['scope']:cclose[max(pos[i] for i in c['scope'])].append(j)
    initial=(0,zs);impossible=any(not cl for cl in clauses) or any(not c['scope'] and not accept(z,c) for c,z in zip(cs,zs))
    layer={} if impossible else {initial:1}; hashes=[layer_hash(layer)]; sizes=[len(layer)]; masses=[sum(layer.values())]
    parents=[];tr=0;pr=0
    try:
        enforce(limits,started,states=len(layer))
        for step,i in enumerate(order):
            nxt=Counter();par={}; closing=closes[step]; acts=active[i]; ends=cclose[step]
            for state,w in layer.items():
                mask,qs=state
                for d in ds[i]:
                    tr+=1
                    if tr%256==0:enforce(limits,started,tr,len(nxt),pr+len(par))
                    nm=mask|hits[i][d]
                    if nm&closing!=closing:continue
                    nm &= ~closing
                    nq=list(qs)
                    for j in acts:nq[j]=add_digit(nq[j],d,cs[j])
                    if any(not accept(nq[j],cs[j]) for j in ends):continue
                    for j in ends:nq[j]=zs[j]
                    target=(nm,tuple(nq));nxt[target]+=w
                    if target not in par:par[target]=(state,d)
                    if len(nxt)>limits.max_states or pr+len(par)>limits.max_parent_records:enforce(limits,started,tr,len(nxt),pr+len(par))
            pr+=len(par);enforce(limits,started,tr,len(nxt),pr)
            layer=dict(nxt);parents.append(par);hashes.append(layer_hash(layer));sizes.append(len(layer));masses.append(sum(layer.values()))
        enforce(limits,started,tr,len(layer),pr)
        count=sum(layer.values());witness=None
        if count:
            witness=[None]*n;state=next(iter(layer))
            for k in range(n-1,-1,-1):state,d=parents[k][state];witness[order[k]]=d
        cert={'version':VERSION,'problem_hash':digest(spec),'order':order,'layer_hashes':hashes,'layer_sizes':sizes,'layer_masses':masses,'count':count,'witness':witness}
        return {'status':'SAT' if count else 'UNSAT','count':count,'witness':witness,'certificate':cert,'metrics':{'transitions':tr,'peak_states':max(sizes),'layered_states':sum(sizes),'seconds':time.monotonic()-started}}
    except BudgetExceeded as e:
        return {'status':'UNKNOWN','reason':str(e),'count':None,'witness':None,'certificate':None,'metrics':{'transitions':tr,'peak_states':max(sizes),'seconds':time.monotonic()-started}}

# Independent replay implementation. No use of producer transitions,
# prime table, canonical-value helper, accept(), or parent pointers.
# It shares the public schema and canonical serialization only.
def verifier_vector(d):
    x=max(1,d);out=[]
    for p in (2,3,5,7):
        a=0
        while x%p==0:x//=p;a+=1
        out.append(a)
    if x!=1:raise ValueError('invalid digit factorization')
    return tuple(out)

def verifier_tail(x):
    k=0
    while x>=10:
        v=1
        while x:
            x,d=divmod(x,10)
            if d>1:v*=d
        x=v;k+=1
    return x,k

def verifier_accept(v,c):
    m=c['mode'];t=c['target']
    if m in ('raw','canonical'):return list(v)==t
    if m=='product_mod':return v[0] in t
    if m=='reserve':return all(a>=t for a in v)
    if m=='terminal':
        r,b,d=v;x=(2**r if r>=0 else 5**(-r))*3**b*7**d
        return verifier_tail(x)[0] in t
    x=2**v[0]*3**v[1]*5**v[2]*7**v[3]
    if m=='product':return x==t
    if m=='persistence':return verifier_tail(x)[1] in t
    return False

def witness_valid(spec,w):
    spec=normalize(spec)
    if not isinstance(w,list) or len(w)!=len(spec['domains']) or any(type(d) is not int or d not in dom for d,dom in zip(w,spec['domains'])):return False
    if any(not any(w[i] in allowed for i,allowed in cl) for cl in spec['clauses']):return False
    for c in spec['constraints']:
        x=prod(max(1,w[i]) for i in c['scope']);m=c['mode'];t=c['target']
        if m=='product' and x!=t:return False
        if m=='product_mod' and x%c['modulus'] not in t:return False
        if m=='terminal' and verifier_tail(x)[0] not in t:return False
        if m=='persistence' and verifier_tail(x)[1] not in t:return False
        if m in ('raw','canonical','reserve'):
            v=[];z=x
            for p in (2,3,5,7):
                a=0
                while z%p==0:z//=p;a+=1
                v.append(a)
            if z!=1:return False
            if m=='raw' and v!=t:return False
            if m=='canonical' and [v[0]-v[2],v[1],v[3]]!=t:return False
            if m=='reserve' and min(v)<t:return False
    return True

def verify_certificate(spec, cert, limits=Limits(seconds=60.0,max_transitions=10_000_000)):
    """Return VERIFIED, REJECTED or UNKNOWN (resource exhaustion)."""
    start=time.monotonic();tr=0
    try:
        spec=normalize(spec);ds=spec['domains'];cs=spec['constraints'];cls=spec['clauses'];n=len(ds)
        keys(cert,('version','problem_hash','order','layer_hashes','layer_sizes','layer_masses','count','witness'),('version','problem_hash','order','layer_hashes','layer_sizes','layer_masses','count','witness'))
        if cert['version']!=VERSION or cert['problem_hash']!=digest(spec):raise ValueError('problem binding mismatch')
        order=validate_order(cert['order'],n);count=integer(cert['count'],'count',0)
        for key in ('layer_hashes','layer_sizes','layer_masses'):
            if not isinstance(cert[key],list) or len(cert[key])!=n+1:raise ValueError('layer count mismatch')
        for key in ('layer_sizes','layer_masses'):
            if any(type(x) is not int or x<0 for x in cert[key]):raise ValueError('invalid layer metadata')
        z=tuple((1%c['modulus'],) if c['mode']=='product_mod' else (0,)*(3 if c['mode'] in ('canonical','terminal') else 4) for c in cs)
        D={} if any(not cl for cl in cls) or any(not c['scope'] and not verifier_accept(v,c) for v,c in zip(z,cs)) else {(0,z):1}
        def check_layer(k):
            enforce(limits,start,tr,len(D))
            if len(D)!=cert['layer_sizes'][k] or sum(D.values())!=cert['layer_masses'][k] or layer_hash(D)!=cert['layer_hashes'][k]:raise ValueError('layer replay mismatch at '+str(k))
        check_layer(0);used=set()
        for step,i in enumerate(order,1):
            used.add(i);new=defaultdict(int)
            affected=[j for j,c in enumerate(cs) if i in c['scope']];ends=[j for j in affected if set(cs[j]['scope'])<=used]
            rel=[(j,allowed) for j,cl in enumerate(cls) for v,allowed in cl if v==i]
            closing=[j for j,cl in enumerate(cls) if any(v==i for v,_ in cl) and all(v in used for v,_ in cl)]
            for d in ds[i]:
                fv=verifier_vector(d)
                for (mask,states),weight in D.items():
                    tr+=1
                    if tr%256==0:enforce(limits,start,tr,len(new))
                    m=mask
                    for j,allowed in rel:
                        if d in allowed:m|=1<<j
                    if any(not(m>>j&1) for j in closing):continue
                    for j in closing:m &= ~(1<<j)
                    states2=list(states)
                    for j in affected:
                        c=cs[j];prev=states[j]
                        if c['mode']=='product_mod':states2[j]=(prev[0]*max(1,d)%c['modulus'],)
                        else:
                            inc=(fv[0]-fv[2],fv[1],fv[3]) if c['mode'] in ('canonical','terminal') else fv
                            states2[j]=tuple(a+b for a,b in zip(prev,inc))
                    if any(not verifier_accept(states2[j],cs[j]) for j in ends):continue
                    for j in ends:states2[j]=z[j]
                    new[(m,tuple(states2))]+=weight
                    if len(new)>limits.max_states:enforce(limits,start,tr,len(new))
            D=dict(new);check_layer(step)
        if sum(D.values())!=count:raise ValueError('incorrect count')
        if count==0 and cert['witness'] is not None:raise ValueError('unexpected witness')
        if count and not witness_valid(spec,cert['witness']):raise ValueError('invalid witness')
        return {'status':'VERIFIED','decision':'SAT' if count else 'UNSAT','count':count,'transitions':tr,'seconds':time.monotonic()-start}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,OverflowError) as e:return {'status':'REJECTED','reason':str(e)}

def verified_solve(spec,**kwargs):
    result=solve_problem(spec,**kwargs)
    if result['status']=='UNKNOWN':return result
    check=verify_certificate(spec,result['certificate'],kwargs.get('limits',Limits(seconds=60.0)))
    if check['status']!='VERIFIED':return {'status':'UNKNOWN','reason':'verification did not complete: '+str(check),'certificate':None,'count':None,'witness':None}
    result['verification']=check;return result

# ### TEACHINGS: Algorithm Forge selects among exact evaluation schedules.
# It never treats a heuristic score or spectral observation as an inference.
def forge(spec,limits=Limits(),strategies=('natural','reverse','small_domain','frontier')):
    spec=normalize(spec);seen=set();trials=[];winner=None;start=time.monotonic()
    for s in strategies:
        order=choose_order(spec,s)
        if tuple(order) in seen:continue
        seen.add(tuple(order));remaining=limits.seconds-(time.monotonic()-start)
        if remaining<=0:break
        lim=Limits(limits.max_states,limits.max_transitions,limits.max_parent_records,remaining)
        r=verified_solve(spec,order=order,limits=lim);trials.append({'strategy':s,'status':r['status'],'metrics':r.get('metrics',{}),'reason':r.get('reason')})
        if r['status']!='UNKNOWN':
            if winner is not None and winner['count']!=r['count']:raise RuntimeError('verified strategies disagree')
            if winner is None or (r['metrics']['peak_states'],r['metrics']['transitions'])<(winner['metrics']['peak_states'],winner['metrics']['transitions']):winner=r;winner['strategy']=s
    return {'winner':winner,'trials':trials,'status':winner['status'] if winner else 'UNKNOWN'}

# ### TEACHINGS: verified results are immutable content-addressed records.
# This is a local ledger, not an implementation of physical spectral memory.
class VerifiedMemory:
    def __init__(self,root):self.root=Path(root);self.root.mkdir(parents=True,exist_ok=True)
    def put(self,spec,certificate):
        spec=normalize(spec);v=verify_certificate(spec,certificate)
        if v['status']!='VERIFIED':raise ValueError('unverified record rejected')
        record={'problem':spec,'certificate':certificate};key=digest(record);path=self.root/(key+'.json');data=json_bytes(record)
        # Publish only a completely written immutable file; no overwrite.
        fd,tmp=tempfile.mkstemp(prefix='.omega-',dir=self.root)
        try:
            with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
            try:os.link(tmp,path)
            except FileExistsError:
                if path.read_bytes()!=data:raise ValueError('memory integrity violation')
        finally:os.unlink(tmp)
        return key
    def get(self,key):
        if not isinstance(key,str) or len(key)!=64 or any(c not in '0123456789abcdef' for c in key):raise ValueError('invalid key')
        record=json.loads((self.root/(key+'.json')).read_bytes())
        if digest(record)!=key:raise ValueError('memory integrity violation')
        if verify_certificate(record['problem'],record['certificate'])['status']!='VERIFIED':raise ValueError('memory replay failed')
        return record

# DIMACS interface: exact pure CNF or coupled arithmetic annotations over
# binary 0/1 decisions. General pure CNF may be exponential. No DRAT output.
def read_dimacs(text):
    n=None;declared=None;cl=[];row=[]
    for line in text.splitlines():
        line=line.strip()
        if not line or line.startswith('c'):continue
        tok=line.split()
        if tok[0]=='p':
            if n is not None or len(tok)!=4 or tok[1]!='cnf':raise ValueError('invalid DIMACS header')
            n=integer(int(tok[2]),'variables',0);declared=integer(int(tok[3]),'clauses',0);continue
        if n is None:raise ValueError('missing DIMACS header')
        for s in tok:
            x=int(s)
            if x==0:cl.append(row);row=[]
            else:
                if abs(x)>n:raise ValueError('literal outside declared variables')
                row.append([abs(x)-1,[int(x>0)]])
    if n is None or row or len(cl)!=declared:raise ValueError('DIMACS count or terminator mismatch')
    return normalize({'domains':[[0,1] for _ in range(n)],'clauses':cl})

def map_dimacs_digits(text,choices,constraints=()):
    """Map false/true of each DIMACS variable to two distinct decimal digits."""
    # Need raw polarity clauses; normalizing binary CNF first is safe under bijection.
    s=read_dimacs(text)
    if len(choices)!=len(s['domains']):raise ValueError('choice count mismatch')
    for c in choices:
        if len(c)!=2 or c[0]==c[1]:raise ValueError('two distinct digits required')
        for d in c:integer(d,'mapped digit',0,9)
    return normalize({'domains':[list(c) for c in choices], 'clauses':[[[i,[choices[i][b] for b in a]] for i,a in cl] for cl in s['clauses']], 'constraints':list(constraints)})

# ### EQUATIONS: P = 2+x+y+x^2+x^-1+xy+z+x^3+y^2.
# ### TEACHINGS: diagnostics operate on exact independent digit populations.
# The finite entropy/Fourier values are observations, not UNSAT evidence.
def distribution(domains,limits=Limits()):
    s=normalize({'domains':domains});start=time.monotonic();D={(0,0,0):1};tr=0
    for ds in s['domains']:
        N=Counter()
        for q,w in D.items():
            for d in ds:
                tr+=1;v=canonical(V[d]);N[tuple(a+b for a,b in zip(q,v))]+=w
                if tr%256==0 or len(N)>limits.max_states:enforce(limits,start,tr,len(N))
        D=dict(N);enforce(limits,start,tr,len(D))
    return D

def diagnostics(D,stages=5,moduli=(5,25,125),limits=Limits()):
    start=time.monotonic();den=sum(D.values());out=[];tr=0
    if den<=0:raise ValueError('empty distribution')
    for m in moduli:
        if type(m) is not int or m<5:raise ValueError('modulus must be a positive power of 5')
        x=m
        while x%5==0:x//=5
        if x!=1:raise ValueError('modulus must be a power of 5')
    for k in range(stages):
        nxt=Counter();basin=Counter();reserves=0;mean=0;hist={m:Counter() for m in moduli};bad=Counter();H=0.0
        for q,w in D.items():
            r,b,d=q;v=canonical_value(q);e=exponents(v);t=canonical(e);nxt[t]+=w;tr+=1
            H-= (w/den)*log2(w/den) if w/den else 0
            basin[tail_info(v)[0]]+=w;reserves+=w*(min(e)>=1);mean+=w*min(e)
            for m in moduli:
                # signed phase is virtual for negative r; eligibility tracked separately.
                h=0;z=m
                while z>1:z//=5;h+=1
                hist[m][pow(2,r,m)*pow(3,b,m)*pow(7,d,m)%m]+=w;bad[m]+=w*(r<h)
            if tr%256==0:enforce(limits,start,tr,len(nxt))
        assert sum(nxt.values())==den
        out.append({'stage':k+1,'states':len(D),'entropy_bits':H,'terminal_counts':dict(basin),'next_reserve_count':reserves,'next_mean_reserve':mean/den,'modular':{str(m):{'energy':((m-m//5)*sum(w*w for w in hist[m].values())-den*den)/(den*den),'ineligible_count':bad[m]} for m in moduli}})
        D=dict(nxt);enforce(limits,start,tr,len(D))
    return {'population':den,'stages':out}

def neighborhood(q,H=8,depth=1,modulus=25):
    if H<1 or depth<0 or modulus<2:raise ValueError('invalid neighborhood')
    # Actual integer residue, not a signed virtual phase; no equidistribution assumption.
    hist=Counter()
    for j in range(H):
        t=(q[0]+j,q[1],q[2])
        for _ in range(depth):t=transport(t)
        hist[canonical_value(t)%modulus]+=1
    return {'counts':dict(hist),'collision_probability':sum(w*w for w in hist.values())/H**2}

def discover(proposals=1000,seed=20261211,scale=200,goal=None):
    """Adaptive inverse search, no global optimum or completeness claim."""
    integer(proposals,'proposals',1);integer(scale,'scale',1);rng=random.Random(seed);seen=set();elite=[];best=None;hits=0
    for _ in range(proposals):
        if elite and rng.random()<.65:
            q0=rng.choice(elite)[2];step=rng.choice((1,3,10,30));q=(q0[0]+rng.randint(-step,step),max(0,q0[1]+rng.randint(-step,step)),max(0,q0[2]+rng.randint(-step,step)))
        else:q=(rng.randint(-scale,3*scale),rng.randint(0,2*scale),rng.randint(0,scale))
        if q in seen:continue
        seen.add(q);v=canonical_value(q);p=tail_info(v);score=p[1]+1 if minimum_digits(q)>=2 else 0
        if goal is not None and p[0]!=goal:continue
        hits+=1;record=(score,-minimum_digits(q),q);elite.append(record);elite=sorted(elite,reverse=True)[:32]
        if best is None or record>best:best=record
    if best is None:return {'status':'NOT_FOUND','distinct':len(seen),'proposals':proposals}
    q=best[2];w=inverse_witness(q);ch=trajectory(int(w));p=len(ch)-1
    assert verifier_tail(int(w))==(ch[-1],p)
    return {'status':'WITNESS','proposals':proposals,'distinct':len(seen),'goal_hits':hits,'coordinates':q,'input':w,'persistence':p,'terminal':ch[-1],'lengths':[len(str(v)) for v in ch]}

# Host integration boundary: never claim a relaxation SAT model solves its host.
# UNSAT is returned to a host only for the exact supplied problem, or after
# the host independently verifies its own implication into this problem.
def kernel_dispatch(spec, limits=Limits(), use_forge=False):
    """Exact supported problem -> verified decision or UNKNOWN. No host implication assumed."""
    try:
        result=forge(spec,limits=limits)['winner'] if use_forge else verified_solve(spec,limits=limits)
        if result is None:return {'status':'UNKNOWN','reason':'no verified schedule'}
        return result
    except (ValueError,TypeError,KeyError,OverflowError) as e:
        return {'status':'UNKNOWN','reason':'unsupported/invalid input: '+str(e)}


def selftest():
    rng=random.Random(20261211);start=time.monotonic();tests=0
    for n in range(1,10000):
        v=exponents(n);x=digit_product(n);assert x==raw_value(v)
        assert digit_product(x)==digit_product(canonical_value(canonical(v)))
        assert verifier_tail(n)==(trajectory(n)[-1],len(trajectory(n))-1)
    print('PASS 9,999 exact arithmetic / canonical / verifier checks',flush=True)
    for L in range(1,9):
        D=distribution([list(range(10))]*L);assert len(D)==state_bound(L) and sum(D.values())==10**L
        for q in D:assert len(inverse_witness(q))==max(1,minimum_digits(q))
    print('PASS canonical enumeration and minimal reconstruction for L=1..8',flush=True)
    # Brute-force count independent of dynamic programming transitions.
    for _ in range(250):
        n=rng.randrange(0,7);ds=[rng.sample(range(10),rng.randrange(1,4)) for _ in range(n)];cls=[];cs=[]
        for _ in range(rng.randrange(0,5)):
            if n:cls.append([[rng.randrange(n),rng.sample(range(10),rng.randrange(1,5))] for _ in range(rng.randrange(0,4))])
        for _ in range(rng.randrange(0,4)):
            scope=rng.sample(range(n),rng.randrange(n+1));digits=[rng.choice(ds[i]) for i in scope];x=prod(max(1,d) for d in digits);v=[sum(verifier_vector(d)[j] for d in digits) for j in range(4)];m=rng.choice(sorted(MODES))
            c={'scope':scope,'mode':m}
            if m=='raw':c['target']=v
            elif m=='canonical':c['target']=[v[0]-v[2],v[1],v[3]]
            elif m=='product':c['target']=x+rng.randrange(2)
            elif m=='reserve':c['target']=rng.randrange(3)
            elif m=='terminal':c['target']=[verifier_tail(x)[0],rng.randrange(1,10)]
            elif m=='persistence':c['target']=[verifier_tail(x)[1]]
            else:c['modulus']=rng.randrange(2,20);c['target']=[x%c['modulus']]
            cs.append(c)
        s={'domains':ds,'clauses':cls,'constraints':cs};order=rng.sample(range(n),n);r=verified_solve(s,order=order)
        want=sum(witness_valid(s,list(w)) for w in product(*ds));assert r['status']!='UNKNOWN' and r['count']==want,(s,r,want)
        tests+=1
    print('PASS',tests,'random coupled exact-count comparisons against brute force',flush=True)
    s={'domains':[[2,5]],'constraints':[{'mode':'persistence','target':[0]}]};assert verified_solve(s)['count']==2
    s={'domains':[[2],[5]],'constraints':[{'mode':'persistence','target':[1]}]};assert verified_solve(s)['count']==1
    s['constraints']=[{'mode':'terminal','target':[1]}];assert verified_solve(s)['count']==1
    print('PASS raw persistence versus canonical terminal separation')
    s=read_dimacs('c test\np cnf 3 3\n1 -2 0\n2 3 0\n-3 0\n');r=verified_solve(s);assert r['count']==1 and r['witness']==[1,1,0]
    assert verified_solve(read_dimacs('p cnf 1 2\n1 0\n-1 0\n'))['status']=='UNSAT'
    assert verified_solve(read_dimacs('p cnf 0 1\n0\n'))['status']=='UNSAT'
    print('PASS DIMACS parsing, SAT, UNSAT, empty clause')
    s=map_dimacs_digits('p cnf 2 1\n1 2 0\n',[(2,8),(2,8)],[{'mode':'product','target':4}]);assert verified_solve(s)['status']=='UNSAT'
    print('PASS coupled arithmetic UNSAT (Boolean constraint rules out arithmetic model)')
    s={'domains':[[2,8]]*12,'constraints':[{'mode':'raw','target':[13,0,0,0]}]};r=verified_solve(s);assert r['status']=='UNSAT'
    cert=r['certificate']
    for field,value in [('count',1),('problem_hash','0'*64),('layer_hashes',['x']*13),('witness',[2]*12),('order',[0]*12)]:
        bad=dict(cert);bad[field]=value;assert verify_certificate(s,bad)['status']=='REJECTED'
    assert verify_certificate({'domains':[[2,8]]*11},cert)['status']=='REJECTED'
    assert solve_problem(s,limits=Limits(max_transitions=1))['status']=='UNKNOWN'
    assert verify_certificate(s,cert,Limits(max_transitions=1))['status']=='UNKNOWN'
    with tempfile.TemporaryDirectory() as tmp:
        mem=VerifiedMemory(tmp);k=mem.put(s,cert);assert mem.put(s,cert)==k;assert mem.get(k)['certificate']==cert
        try:mem.put(s,bad);raise AssertionError('invalid certificate stored')
        except ValueError:pass
        path=Path(tmp)/(k+'.json');path.write_text('{}')
        try:mem.get(k);raise AssertionError('tampered file accepted')
        except ValueError:pass
    print('PASS certificate mutation, cross-problem rejection, budget UNKNOWN, immutable ledger integrity')
    for _ in range(40):
        n=rng.randrange(1,7);ds=[rng.sample(range(10),rng.randrange(1,4)) for i in range(n)]
        s={'domains':ds,'constraints':[{'mode':'terminal','target':[rng.randrange(1,10)]}]}
        q=discover_quotient(s);assert q['verification']['status']=='VERIFIED' and q['count']==verified_solve(s)['count']
        bad=dict(q['certificate']);bad['count']+=1;assert verify_quotient(s,bad)['status']=='REJECTED'
    print('PASS 40 semantic quotient discoveries, exact count agreement, tamper rejection')
    print('SELFTEST_SECONDS',round(time.monotonic()-start,4),flush=True)


def benchmarks():
    # Independent binary choices: exact binomial check.
    out=[]
    def run(name,s,expected):
        r=verified_solve(s);assert r['status']!='UNKNOWN' and r['count']==expected,(name,r,expected)
        row={'name':name,'status':r['status'],'count':r['count'],'metrics':r['metrics'],'verification':r['verification']};out.append(row);print(json.dumps(row),flush=True)
    ds=[[2,8]]*100
    run('100 digit selectors: odd exponent impossible',{'domains':ds,'constraints':[{'mode':'raw','target':[201,0,0,0]}]},0)
    run('100 digit selectors: exponent 200',{'domains':ds,'constraints':[{'mode':'raw','target':[200,0,0,0]}]},comb(100,50))
    count=sum(comb(100,k) for k in range(101) if verifier_tail(2**(100+2*k))[0] in (2,6,8))
    run('100 digit selectors: Even Lords',{'domains':ds,'constraints':[{'mode':'terminal','target':[2,6,8]}]},count)
    # Coupled clauses require exactly one true in each pair; product exponent 200.
    cl=[]
    for i in range(0,100,2):cl.extend([[[i,[8]],[i+1,[8]]],[[i,[2]],[i+1,[2]]]])
    run('100 coupled selectors: exactly one 8 per pair',{'domains':ds,'clauses':cl,'constraints':[{'mode':'raw','target':[200,0,0,0]}]},2**50)
    run('100 coupled selectors: impossible exponent 198',{'domains':ds,'clauses':cl,'constraints':[{'mode':'raw','target':[198,0,0,0]}]},0)
    # Generalized finite-domain modular monoid, independent direct formula.
    run('80 selectors: product modulo 7 = 1',{'domains':[[2,3]]*80,'constraints':[{'mode':'product_mod','modulus':7,'target':[1]}]},sum(comb(80,k) for k in range(81) if pow(2,80-k,7)*pow(3,k,7)%7==1))
    # Poor variable order exposes why frontier compression is not universally polynomial.
    n=24;cl=[]
    for i in range(12):cl.extend([[[i,[0]],[i+12,[1]]],[[i,[1]],[i+12,[0]]]])
    s={'domains':[[0,1]]*n,'clauses':cl};f=forge(s,limits=Limits(seconds=15));assert f['winner']['count']==2**12
    print('FORGE',json.dumps({'winner':f['winner']['strategy'],'trials':f['trials']}),flush=True)
    q=discover_quotient({'domains':[[2,8]]*100,'constraints':[{'mode':'raw','target':[201,0,0,0]}]});assert q['count']==0
    print('QUOTIENT',json.dumps({'raw_states':sum(q['raw_layer_sizes']),'quotient_states':sum(q['quotient_layer_sizes']),'verification':q['verification']}),flush=True)
    D=distribution([list(range(10))]*12);diag=diagnostics(D,stages=4);assert sum(diag['stages'][0]['terminal_counts'].values())==10**12
    print('DIAGNOSTICS',json.dumps(diag),flush=True)
    d=discover(3000,scale=200);assert d['status']=='WITNESS';print('DISCOVERY',json.dumps({k:v for k,v in d.items() if k!='input'}),flush=True)
    return out


# ### EQUATIONS: x ~_i y iff every admissible suffix gives the same acceptance.
# ### TEACHINGS: backward partition refinement discovers an exact finite-horizon
# semantic quotient, rather than assuming trailing-zero equivalence. It is
# complete for this finite problem, not a universal polynomial compression.
def _raw_accept_product(x,c):
    m=c['mode'];t=c['target']
    if m=='product':return x==t
    if m=='product_mod':return x%c['modulus'] in t
    if m=='terminal':return verifier_tail(x)[0] in t
    if m=='persistence':return verifier_tail(x)[1] in t
    e=[];y=x
    for p in PRIMES:
        a=0
        while y%p==0:y//=p;a+=1
        e.append(a)
    if m=='raw':return e==t
    if m=='canonical':return [e[0]-e[2],e[1],e[3]]==t
    return min(e)>=t

def _quotient_spec(spec):
    s=normalize(spec)
    if s['clauses'] or len(s['constraints'])!=1 or s['constraints'][0]['scope']!=list(range(len(s['domains']))):
        raise ValueError('quotient forge supports one full-scope aggregate and no coupled clauses')
    return s

def discover_quotient(spec,limits=Limits()):
    start=time.monotonic();s=_quotient_spec(spec);ds=s['domains'];c=s['constraints'][0];n=len(ds);reach=[{1}];tr=0;total=1
    try:
        for dom in ds:
            N=set()
            for x in reach[-1]:
                for d in dom:
                    N.add(x*max(1,d));tr+=1
                    if tr%256==0 or len(N)>limits.max_states:enforce(limits,start,tr,len(N),total+len(N))
            reach.append(N);total+=len(N);enforce(limits,start,tr,len(N),total)
        classes=[None]*(n+1);tables=[None]*n
        classes[n]={x:int(_raw_accept_product(x,c)) for x in reach[n]}
        for i in range(n-1,-1,-1):
            signatures={};mapping={};rows=[]
            for x in sorted(reach[i]):
                sig=tuple(classes[i+1][x*max(1,d)] for d in ds[i]);tr+=len(ds[i]);enforce(limits,start,tr,len(mapping),total)
                if sig not in signatures:signatures[sig]=len(rows);rows.append(list(sig))
                mapping[x]=signatures[sig]
            classes[i]=mapping;tables[i]=rows
        W={classes[0][1]:1}
        for rows in tables:
            N=Counter()
            for j,w in W.items():
                for k in rows[j]:N[k]+=w
            W=N
        cert={'version':VERSION,'kind':'finite-quotient','problem_hash':digest(s),'classes':[[[x,k] for x,k in sorted(a.items())] for a in classes],'transitions':tables,'count':W.get(1,0)}
        result=verify_quotient(s,cert,limits)
        if result['status']!='VERIFIED':return {'status':'UNKNOWN','reason':str(result)}
        return {'status':'SAT' if cert['count'] else 'UNSAT','count':cert['count'],'raw_layer_sizes':[len(x) for x in reach],'quotient_layer_sizes':[len(set(x.values())) for x in classes],'certificate':cert,'verification':result}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}

def verify_quotient(spec,cert,limits=Limits()):
    start=time.monotonic();tr=0
    try:
        s=_quotient_spec(spec);ds=s['domains'];n=len(ds);c=s['constraints'][0]
        keys(cert,('version','kind','problem_hash','classes','transitions','count'),('version','kind','problem_hash','classes','transitions','count'))
        if cert['version']!=VERSION or cert['kind']!='finite-quotient' or cert['problem_hash']!=digest(s):raise ValueError('binding mismatch')
        if len(cert['classes'])!=n+1 or len(cert['transitions'])!=n:raise ValueError('invalid layer count')
        maps=[];reachable={1};total=0
        for i,rows in enumerate(cert['classes']):
            a={}
            for x,k in rows:
                integer(x,'raw product',1);integer(k,'class',0)
                if x in a:raise ValueError('duplicate product')
                a[x]=k
            if set(a)!=reachable:raise ValueError('incomplete raw reachability')
            maps.append(a);total+=len(a);enforce(limits,start,tr,len(a),total)
            if i<n:
                nxt=set()
                for d in ds[i]:
                    for x in reachable:
                        nxt.add(max(1,d)*x);tr+=1
                        if tr%256==0 or len(nxt)>limits.max_states:enforce(limits,start,tr,len(nxt),total+len(nxt))
                reachable=nxt
        # Verify final labels via direct evaluation on actual digit products.
        for x,k in maps[-1].items():
            if k!=int(_raw_accept_product(x,c)):raise ValueError('incorrect accepting label')
        W={maps[0][1]:1}
        for i,rows in enumerate(cert['transitions']):
            if not isinstance(rows,list) or set(maps[i].values())!=set(range(len(rows))):raise ValueError('invalid class indices')
            for row in rows:
                if len(row)!=len(ds[i]) or any(type(k) is not int or k not in set(maps[i+1].values()) for k in row):raise ValueError('invalid class transition')
            # Verify every raw state, not just a representative of a class.
            # Check also that distinct classes really have distinct signatures.
            if len({tuple(row) for row in rows})!=len(rows):raise ValueError('partition not minimal')
            for x,k in maps[i].items():
                for j,d in enumerate(ds[i]):
                    tr+=1
                    if rows[k][j]!=maps[i+1][x*max(1,d)]:raise ValueError('quotient does not preserve future transitions')
                    if tr%256==0:enforce(limits,start,tr,len(maps[i]),total)
            N=Counter()
            for k,w in W.items():
                for t in rows[k]:N[t]+=w
            W=N
        count=integer(cert['count'],'count',0)
        if count!=W.get(1,0):raise ValueError('wrong quotient count')
        return {'status':'VERIFIED','count':count,'transitions':tr}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,OverflowError) as e:return {'status':'REJECTED','reason':str(e)}


def main():
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['selftest','benchmark','solve','verify','dimacs','diagnose','discover','quotient','verify-quotient']);p.add_argument('file',nargs='?');p.add_argument('--certificate');p.add_argument('--output');p.add_argument('--forge',action='store_true');p.add_argument('--memory');p.add_argument('--length',type=int,default=12);p.add_argument('--stages',type=int,default=4);p.add_argument('--proposals',type=int,default=3000);p.add_argument('--scale',type=int,default=200);p.add_argument('--goal',type=int,choices=range(1,10));p.add_argument('--seconds',type=float,default=30);p.add_argument('--max-states',type=int,default=200000);p.add_argument('--max-transitions',type=int,default=5000000);a=p.parse_args()
    limits=Limits(max_states=a.max_states,max_transitions=a.max_transitions,seconds=a.seconds)
    if a.mode=='selftest':selftest();return
    if a.mode=='benchmark':benchmarks();return
    if a.mode=='diagnose':r=diagnostics(distribution([list(range(10))]*a.length,limits),a.stages,limits=limits)
    elif a.mode=='discover':r=discover(a.proposals,scale=a.scale,goal=a.goal)
    else:
        if not a.file:p.error('problem file required')
        s=read_dimacs(Path(a.file).read_text()) if a.mode=='dimacs' else json.loads(Path(a.file).read_text())
        if a.mode in ('verify','verify-quotient'):
            if not a.certificate:p.error('--certificate required')
            c=json.loads(Path(a.certificate).read_text());r=(verify_quotient if a.mode=='verify-quotient' else verify_certificate)(s,c.get('certificate',c),limits)
        elif a.mode=='quotient':r=discover_quotient(s,limits)
        else:
            r=kernel_dispatch(s,limits,use_forge=a.forge)
            if a.memory and r['status'] in ('SAT','UNSAT'):r['memory_key']=VerifiedMemory(a.memory).put(s,r['certificate'])
    text=json.dumps(r,indent=2,sort_keys=True)
    if a.output:Path(a.output).write_text(text+'\n')
    else:print(text)



# =============================================================================
# SAT-SQUATCH OMEGA INFINITY | THE LIVING ARITHMETIC | ADVANCED INFERENCE
# Original Core 1.0 above is retained for backward-compatible certificate replay.
# New certificates bind the normalized original problem, not just a relaxation.
# =============================================================================
from itertools import combinations
from math import isfinite
import ctypes
import subprocess
import shutil

ADV_VERSION = 'omega-infinity-1.0'
CORE_MAIN = main

# ### EQUATIONS: v(product) = sum v(d); a dot v(product) = sum a dot v(d).
# ### TEACHINGS: a projected target outside its interval or lattice coset is
# impossible. This is a necessary condition, never a sufficient SAT test.
PROJECTIONS = {}
for _dim in (3,4):
    _axes = [tuple(int(i==j) for i in range(_dim)) for j in range(_dim)]
    PROJECTIONS[_dim] = tuple(_axes + [tuple(a+s*b for a,b in zip(x,y)) for x,y in combinations(_axes,2) for s in (1,-1)])

def dot(a,b): return sum(x*y for x,y in zip(a,b))

def factor_target(n):
    out=[]
    for p in PRIMES:
        k=0
        while n%p==0: n//=p;k+=1
        out.append(k)
    return tuple(out) if n==1 else None

def linear_data(c):
    if c['mode']=='raw': return tuple(c['target']),False
    if c['mode']=='canonical': return tuple(c['target']),True
    if c['mode']=='product': return factor_target(c['target']),False
    return None,None

def projection_obstruction(ds,c,i,d):
    target,quot=linear_data(c)
    if c['mode']=='product' and target is None: return {'rule':'prime'}
    if target is None:return None
    vs=canonical if quot else lambda x:x
    for a in PROJECTIONS[len(target)]:
        terms=[sorted({dot(a,vs(V[x])) for x in ([d] if j==i else ds[j])}) for j in c['scope']]
        lo=sum(t[0] for t in terms);hi=sum(t[-1] for t in terms);g=0
        for t in terms:
            for x in t:g=gcd(g,x-t[0])
        t=dot(a,target)
        if t<lo or t>hi or (g and (t-lo)%g) or (not g and t!=lo):return {'rule':'projection','a':list(a)}
    return None

# ### TEACHINGS: native code accelerates only a bounded residue-support kernel.
# Multiplication of residues <=63 is exact in uint64_t. All counts stay Python ints.
NATIVE_SOURCE = r'''#include <stdint.h>
uint64_t omega_step(uint64_t a,uint64_t b,unsigned m){
 if(m<2||m>64)return 0;
 uint64_t c=0;
 for(unsigned i=0;i<m;i++)if((a>>i)&1)
 for(unsigned j=0;j<m;j++)if((b>>j)&1)c|=UINT64_C(1)<<((i*j)%m);
 return c;
}
'''
_NATIVE=None

def build_native(directory):
    global _NATIVE
    root=Path(directory);root.mkdir(parents=True,exist_ok=True)
    src=root/'omega_sparse.c';lib=root/'omega_sparse.so';src.write_text(NATIVE_SOURCE)
    cc=shutil.which('cc') or shutil.which('gcc')
    if not cc:return {'status':'UNAVAILABLE','reason':'C compiler not found'}
    try:
        subprocess.run([cc,'-O3','-std=c99','-shared','-fPIC',str(src),'-o',str(lib)],check=True,capture_output=True,timeout=30)
        dll=ctypes.CDLL(str(lib.resolve()));f=dll.omega_step;f.argtypes=[ctypes.c_uint64,ctypes.c_uint64,ctypes.c_uint];f.restype=ctypes.c_uint64
        rng=random.Random(994)
        for m in (2,3,5,7,16,31,64):
            for _ in range(50):
                a=rng.getrandbits(m);b=rng.getrandbits(m)
                if f(a,b,m)!=py_mask_step(a,b,m):raise ValueError('native differential check failed')
        _NATIVE=f
        return {'status':'PASS','differential_checks':350,'library':str(lib)}
    except (OSError,ValueError,subprocess.SubprocessError) as e:return {'status':'UNAVAILABLE','reason':str(e)}

def py_mask_step(a,b,m):
    out=0
    for i in range(m):
        if a>>i&1:
            for j in range(m):
                if b>>j&1:out|=1<<((i*j)%m)
    return out

def modular_support(ds,c,i,d,cap=512):
    m=c['modulus']
    if m>cap:return None
    if m<=64 and _NATIVE is not None:
        mask=1<<(1%m)
        for j in c['scope']:
            choices={max(1,x)%m for x in ([d] if j==i else ds[j])}
            mask=_NATIVE(mask,sum(1<<x for x in choices),m)
        return any(mask>>x&1 for x in c['target'])
    s={1%m}
    for j in c['scope']:s={a*max(1,x)%m for a in s for x in ([d] if j==i else ds[j])}
    return bool(s.intersection(c['target']))

def local_obstruction(ds,c,i,d,cap=256):
    reason=projection_obstruction(ds,c,i,d)
    if reason:return reason
    if c['mode']=='reserve':
        for p in range(4):
            if sum(max(V[x][p] for x in ([d] if j==i else ds[j])) for j in c['scope'])<c['target']:return {'rule':'reserve','p':p}
    if c['mode']=='product_mod' and modular_support(ds,c,i,d) is False:return {'rule':'modular'}
    # Exact local support is deliberately bounded, and applies to all modes.
    r={zero(c)}
    for j in c['scope']:
        r={add_digit(q,x,c) for q in r for x in ([d] if j==i else ds[j])}
        if len(r)>cap:return None
    if not any(accept(q,c) for q in r):return {'rule':'local'}
    return None

# Independent arithmetic checks use direct factorization/products, not producer
# projections or native transitions. A cap breach is UNKNOWN, never UNSAT.
def check_local(ds,c,i,d,reason,budget):
    budget.tick();rule=reason['rule'];choices=[([d] if j==i else ds[j]) for j in c['scope']]
    if rule=='prime':return c['mode']=='product' and factor_target(c['target']) is None
    if rule=='projection':
        target,quot=linear_data(c);a=reason['a']
        if target is None or len(a)!=len(target) or any(type(x)is not int or abs(x)>16 for x in a):return False
        groups=[]
        for dom in choices:
            row=[]
            for x in dom:
                v=verifier_vector(x);v=(v[0]-v[2],v[1],v[3]) if quot else v
                row.append(sum(u*w for u,w in zip(a,v)))
            groups.append(row)
        base=sum(min(r) for r in groups);upper=sum(max(r) for r in groups);g=0
        for row in groups:
            for x in row:g=gcd(g,x-min(row))
        t=sum(x*y for x,y in zip(a,target))
        return not(base<=t<=upper) or (g!=0 and (t-base)%g!=0)
    if rule=='reserve':
        p=reason['p'];return c['mode']=='reserve' and type(p)is int and 0<=p<4 and sum(max(verifier_vector(x)[p] for x in r) for r in choices)<c['target']
    if rule=='modular' and c['mode']=='product_mod':
        m=c['modulus'];r={1%m}
        for dom in choices:
            budget.tick(len(r)*len(dom));r={(x*max(1,y))%m for x in r for y in dom};budget.space(len(r))
        return not set(c['target'])&r
    if rule=='local':
        # Use raw products even when the producer used a canonical quotient.
        r={1}
        for dom in choices:
            budget.tick(len(r)*len(dom));r={x*max(1,y) for x in r for y in dom};budget.space(len(r))
        return not any(_raw_accept_product(x,c) for x in r)
    return False

class WorkBudget:
    def __init__(self,limits):self.limits=limits;self.start=time.monotonic();self.work=0;self.nodes=0
    def tick(self,n=1):
        self.work+=n
        if self.work>self.limits.max_transitions or time.monotonic()-self.start>self.limits.seconds:raise BudgetExceeded('advanced work/time budget')
    def space(self,n):
        if n>self.limits.max_states:raise BudgetExceeded('advanced state budget')
        self.tick(0)
    def node(self):
        self.nodes+=1
        if self.nodes>self.limits.max_parent_records:raise BudgetExceeded('proof node budget')
        self.tick()
    def remaining(self):return Limits(self.limits.max_states,max(0,self.limits.max_transitions-self.work),self.limits.max_parent_records,max(0,self.limits.seconds-(time.monotonic()-self.start)))

# ### EQUATIONS: XOR equations are combinations of verified truth-table rows.
# ### TEACHINGS: identify complete parity constraints over at most six binary
# variables. Gaussian elimination over GF(2) derives forced bits or 0=1.
def parity_rows(s,width=6):
    ds=s['domains'];groups=defaultdict(list)
    for c in s['clauses']:
        scope=tuple(i for i,_ in c)
        if 1<=len(scope)<=width and all(len(ds[i])==2 and len(a)==1 for i,a in c):groups[scope].append(c)
    out=[]
    for scope,cls in groups.items():
        bad={tuple(int(ds[i][0] in a) for i,a in c) for c in cls}
        for rhs in (0,1):
            if all(x in bad for x in product((0,1),repeat=len(scope)) if sum(x)%2!=rhs):out.append((scope,rhs))
    return out

def affine_inference(s):
    rows=parity_rows(s);piv={}
    for j,(scope,rhs) in enumerate(rows):
        mask=sum(1<<i for i in scope);b=rhs;prov=1<<j
        for p in sorted(piv,reverse=True):
            if mask>>p&1:
                m,t,z=piv[p];mask^=m;b^=t;prov^=z
        if not mask:
            if b:return {'kind':'xor','rows':[[list(rows[k][0]),rows[k][1]] for k in range(len(rows)) if prov>>k&1],'var':None,'remove':[]}
            continue
        p=mask.bit_length()-1;piv[p]=(mask,b,prov)
    for p in sorted(piv):
        m,b,z=piv[p]
        for k in sorted(piv):
            if k>p and piv[k][0]>>p&1:
                a,c,d=piv[k];piv[k]=(a^m,c^b,d^z)
    for m,b,z in piv.values():
        if m.bit_count()==1:
            i=m.bit_length()-1
            return {'kind':'xor','rows':[[list(rows[k][0]),rows[k][1]] for k in range(len(rows)) if z>>k&1],'var':i,'remove':[s['domains'][i][1-b]]}
    return None

def check_xor(s,rule,budget):
    mask=0;rhs=0;ds=s['domains']
    for scope,b in rule['rows']:
        if type(b)is not int or b not in (0,1) or not 1<=len(scope)<=6 or len(set(scope))!=len(scope) or any(type(i)is not int or not 0<=i<len(ds) or len(ds[i])!=2 for i in scope):return False
        S=set(scope);cls=[c for c in s['clauses'] if set(i for i,_ in c)<=S]
        for bits in product((0,1),repeat=len(scope)):
            budget.tick();w={i:ds[i][k] for i,k in zip(scope,bits)}
            if sum(bits)%2!=b and all(any(w[i] in a for i,a in cl) for cl in cls):return False
        mask^=sum(1<<i for i in scope);rhs^=b
    if rule['var'] is None:return mask==0 and rhs==1 and rule['remove']==[]
    i=rule['var'];return type(i)is int and 0<=i<len(ds) and mask==1<<i and len(ds[i])==2 and rule['remove']==[ds[i][1-rhs]]

# Constraint incidence components and separator search. Components are independent
# only if EVERY nonempty constraint scope lies in exactly one component.
def scopes(s):return [set(i for i,_ in c) for c in s['clauses']]+[set(c['scope']) for c in s['constraints']]
def components(s,omit=()):
    omit=set(omit);adj={i:set() for i in range(len(s['domains'])) if i not in omit}
    for scope in scopes(s):
        t=sorted(scope-omit)
        for x in t[1:]:adj[t[0]].add(x);adj[x].add(t[0])
    out=[]
    while adj:
        stack=[min(adj)];seen=set()
        while stack:
            x=stack.pop()
            if x not in seen:seen.add(x);stack.extend(adj[x]-seen)
        for x in seen:del adj[x]
        out.append(sorted(seen))
    return out

def subproblem(s,group):
    ids={i:j for j,i in enumerate(group)}
    cl=[[[ids[i],a] for i,a in c] for c in s['clauses'] if c and c[0][0] in ids]
    cs=[dict(c,scope=[ids[i] for i in c['scope']]) for c in s['constraints'] if c['scope'] and c['scope'][0] in ids]
    return normalize({'domains':[s['domains'][i] for i in group],'clauses':cl,'constraints':cs})

def restrict(s,i,domain):
    ds=[list(x) for x in s['domains']];ds[i]=list(domain)
    return normalize(dict(s,domains=ds))

def empty_conflict(s):
    return any(not c for c in s['clauses']) or any(not c['scope'] and not verifier_accept(zero(c),c) for c in s['constraints'])

def separator(s):
    ds=s['domains'];n=len(ds);choices=[i for i in range(n) if len(ds[i])>1]
    if not choices:return None
    if n>160:return min(choices,key=lambda i:(len(ds[i]),i))
    # Conditioning removes satisfied literals, but arithmetic scopes containing
    # fixed variables are still coupled. Only use graph as a search heuristic.
    return min(choices,key=lambda i:(max(map(len,components(s,[i])),default=0),len(ds[i]),i))

def prune_once(s,budget,program=None):
    for j,cl in enumerate(s['clauses']):
        if len(cl)==1:
            i,a=cl[0];bad=sorted(set(s['domains'][i])-set(a))
            if bad:return {'kind':'clause','index':j,'var':i,'remove':bad}
    a=affine_inference(s)
    if a:return a
    for j,c in enumerate(s['constraints']):
        for i in c['scope']:
            for d in s['domains'][i]:
                budget.tick()
                if program:
                    for a in program['coefficients']:
                        reason={'rule':'projection','a':a}
                        if check_local(s['domains'],c,i,d,reason,budget):return {'kind':'arith','index':j,'var':i,'remove':[d],'reason':reason}
                reason=local_obstruction(s['domains'],c,i,d)
                if reason:return {'kind':'arith','index':j,'var':i,'remove':[d],'reason':reason}
    return None

# ### EQUATIONS: g_i = gcd(m, gcd(D_i) * g_{i+1}); M_i = m/g_i.
# ### TEACHINGS: every suffix product is divisible by g_i. Thus two prefix
# products congruent modulo M_i have identical acceptance for EVERY suffix.
# This symbolic quotient is constructed before any reachable-state enumeration.
def suffix_moduli(ds,m):
    g=1;out=[m]
    for dom in reversed(ds):
        t=0
        for d in dom:t=gcd(t,max(1,d))
        g=gcd(m,g*t);out.append(m//g)
    return out[::-1]

def modular_quotient(s,budget):
    if s['clauses'] or len(s['constraints'])!=1:return None
    c=s['constraints'][0];ds=s['domains'];n=len(ds)
    if c['mode']!='product_mod' or c['scope']!=list(range(n)):return None
    m=c['modulus'];mods=suffix_moduli(ds,m);D={1%mods[0]:1};parents=[];sizes=[len(D)];hashes=[digest(sorted(D.items()))]
    for i,dom in enumerate(ds):
        new=Counter();par={}
        for x,w in D.items():
            for d in dom:
                budget.tick();y=x*max(1,d)%mods[i+1];new[y]+=w;par.setdefault(y,(x,d))
        budget.space(len(new));parents.append(par);D=new;sizes.append(len(D));hashes.append(digest(sorted(D.items())))
    count=sum(D.get(x,0) for x in c['target']);w=None
    if count:
        x=next(x for x in c['target'] if D.get(x,0));w=[]
        for par in reversed(parents):x,d=par[x];w.append(d)
        w.reverse()
    return count,w,{'kind':'modquot','moduli':mods,'hashes':hashes,'sizes':sizes,'count':count,'witness':w}

def check_modquot(s,node,budget):
    if s['clauses'] or len(s['constraints'])!=1:raise ValueError('invalid quotient scope')
    c=s['constraints'][0];ds=s['domains'];m=c.get('modulus');mods=node['moduli']
    if c['mode']!='product_mod' or c['scope']!=list(range(len(ds))) or len(mods)!=len(ds)+1 or mods[-1]!=m or any(type(x)is not int or x<=0 or m%x for x in mods):raise ValueError('invalid modulus certificate')
    D={1%mods[0]:1};hs=[digest(sorted(D.items()))];sizes=[len(D)]
    for i,dom in enumerate(ds):
        if any((mods[i]*max(1,d))%mods[i+1] for d in dom):raise ValueError('quotient does not preserve transitions')
        new=defaultdict(int)
        for d in dom:
            for x,w in D.items():budget.tick();new[(x*max(1,d))%mods[i+1]]+=w
        budget.space(len(new));D=new;hs.append(digest(sorted(D.items())));sizes.append(len(D))
    count=sum(w for x,w in D.items() if x in c['target']);w=node['witness']
    if hs!=node['hashes'] or sizes!=node['sizes'] or count!=node['count'] or (count and not witness_valid(s,w)) or (not count and w is not None):raise ValueError('modular quotient replay failed')
    return count,w

# ### EQUATIONS: count(F1 AND F2)=count(F1)*count(F2) for disjoint scopes.
# ### TEACHINGS: all branches are disjoint and exhaustive. All pruning is
# certified locally. Neither entropy nor heuristic scores can delete a branch.
def advanced_produce(s,budget,depth=0,program=None,native_exe=None):
    budget.node()
    if depth>120:raise BudgetExceeded('proof depth budget')
    original=s;steps=[]
    while True:
        if empty_conflict(s):return 0,None,{'kind':'reduce','steps':steps,'child':{'kind':'conflict'}}
        rule=prune_once(s,budget,program)
        if not rule:break
        steps.append(rule);i=rule['var']
        if i is None:return 0,None,{'kind':'reduce','steps':steps,'child':None}
        dom=sorted(set(s['domains'][i])-set(rule['remove']))
        if not dom:return 0,None,{'kind':'reduce','steps':steps,'child':None}
        s=restrict(s,i,dom)
    groups=components(s)
    if len(groups)>1:
        count=1;w=[None]*len(s['domains']);children=[]
        for g in groups:
            z,a,b=advanced_produce(subproblem(s,g),budget,depth+1,program,native_exe);children.append(b);count*=z
            if z:
                for i,x in zip(g,a):w[i]=x
        w=w if count else None;node={'kind':'factor','groups':groups,'children':children}
    elif all(len(d)==1 for d in s['domains']):
        w=[d[0] for d in s['domains']];count=int(witness_valid(s,w));w=w if count else None;node={'kind':'fixed'}
    else:
        mq=modular_quotient(s,budget)
        if mq is not None:count,w,node=mq
        else:
            # Try inexpensive frontier inference first; fall back to a certified
            # separator split. Reserve part of the global time for fallback.
            rem=budget.remaining();lim=Limits(min(rem.max_states,20000),min(rem.max_transitions,250000),min(rem.max_parent_records,150000),max(.001,rem.seconds*.45))
            r=native_full_solve(s,native_exe,lim) if native_exe else solve_problem(s,limits=lim)
            if native_exe and r['status']=='UNKNOWN':r=solve_problem(s,limits=budget.remaining())
            budget.tick(r.get('metrics',{}).get('transitions',0))
            if r['status']!='UNKNOWN':count=r['count'];w=r['witness'];node={'kind':'core','certificate':r['certificate']}
            else:
                i=separator(s)
                if i is None:raise BudgetExceeded('no separator')
                count=0;w=None;children=[]
                for d in s['domains'][i]:
                    z,a,b=advanced_produce(restrict(s,i,[d]),budget,depth+1,program,native_exe);children.append(b);count+=z
                    if a is not None and w is None:w=a
                node={'kind':'split','var':i,'children':children}
    return count,w,{'kind':'reduce','steps':steps,'child':node} if steps else node

def advanced_replay(s,node,budget,depth=0):
    budget.node()
    if depth>120:raise BudgetExceeded('verification depth')
    kind=node['kind']
    if kind=='reduce':
        for idx,rule in enumerate(node['steps']):
            budget.tick();i=rule['var'];removed=rule['remove'];k=rule['kind']
            if k=='xor':ok=check_xor(s,rule,budget)
            elif type(i)is not int or not 0<=i<len(s['domains']):ok=False
            elif k=='clause':
                j=rule['index'];cl=s['clauses'][j];ok=len(cl)==1 and cl[0][0]==i and not set(removed)&set(cl[0][1])
            elif k=='arith':
                c=s['constraints'][rule['index']];ok=i in c['scope'] and all(check_local(s['domains'],c,i,d,rule['reason'],budget) for d in removed)
            else:ok=False
            if not ok:raise ValueError('invalid reduction')
            if i is None:
                if idx!=len(node['steps'])-1 or node['child'] is not None:raise ValueError('unexpected contradiction continuation')
                return 0,None
            if not removed or len(set(removed))!=len(removed) or not set(removed)<=set(s['domains'][i]):raise ValueError('invalid removed values')
            dom=sorted(set(s['domains'][i])-set(removed))
            if not dom:
                if idx!=len(node['steps'])-1 or node['child'] is not None:raise ValueError('unexpected empty continuation')
                return 0,None
            s=restrict(s,i,dom)
        return advanced_replay(s,node['child'],budget,depth+1)
    if kind=='conflict':
        if not empty_conflict(s):raise ValueError('false conflict')
        return 0,None
    if kind=='fixed':
        if any(len(d)!=1 for d in s['domains']):raise ValueError('not fixed')
        w=[d[0] for d in s['domains']];return (1,w) if witness_valid(s,w) else (0,None)
    if kind=='core':
        r=verify_certificate(s,node['certificate'],budget.remaining())
        if r['status']=='UNKNOWN':raise BudgetExceeded('core replay budget')
        if r['status']!='VERIFIED':raise ValueError('core replay rejected')
        budget.tick(r['transitions']);return r['count'],node['certificate']['witness']
    if kind=='modquot':return check_modquot(s,node,budget)
    if kind=='factor':
        groups=node['groups'];children=node['children'];n=len(s['domains']);flat=[i for g in groups for i in g]
        if empty_conflict(s) or sorted(flat)!=list(range(n)) or len(groups)!=len(children) or len(groups)<2 or any(not g for g in groups) or any(not any(scope<=set(g) for g in groups) for scope in scopes(s)):raise ValueError('invalid factorization')
        count=1;w=[None]*n
        for g,c in zip(groups,children):
            z,a=advanced_replay(subproblem(s,g),c,budget,depth+1);count*=z
            if z:
                for i,d in zip(g,a):w[i]=d
        return count,w if count else None
    if kind=='split':
        i=node['var'];children=node['children']
        if type(i)is not int or not 0<=i<len(s['domains']) or len(s['domains'][i])<2 or len(children)!=len(s['domains'][i]):raise ValueError('nonexhaustive split')
        count=0;w=None
        for d,c in zip(s['domains'][i],children):
            z,a=advanced_replay(restrict(s,i,[d]),c,budget,depth+1);count+=z
            if w is None and a is not None:w=a
        return count,w
    raise ValueError('unknown proof node')

def verify_advanced(spec,cert,limits=Limits(seconds=60,max_transitions=10000000)):
    budget=WorkBudget(limits)
    try:
        s=normalize(spec)
        if cert['version']!=ADV_VERSION or cert['problem_hash']!=digest(s):raise ValueError('certificate binding')
        count,w=advanced_replay(s,cert['tree'],budget)
        if type(cert['count'])is not int or count!=cert['count'] or (count and not witness_valid(s,cert['witness'])) or (not count and cert['witness'] is not None):raise ValueError('wrong count or witness')
        return {'status':'VERIFIED','count':count,'decision':'SAT' if count else 'UNSAT','work':budget.work,'nodes':budget.nodes}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError,IndexError,KeyError,AttributeError,OverflowError,RecursionError) as e:return {'status':'REJECTED','reason':str(e)}

def advanced_solve(spec,limits=Limits(),program=None,native_exe=None):
    budget=WorkBudget(limits)
    try:
        s=normalize(spec)
        if program is not None:validate_program(program)
        count,w,tree=advanced_produce(s,budget,program=program,native_exe=native_exe)
        cert={'version':ADV_VERSION,'problem_hash':digest(s),'count':count,'witness':w,'tree':tree}
        check=verify_advanced(s,cert,limits)
        if check['status']!='VERIFIED':return {'status':'UNKNOWN','reason':str(check)}
        return {'status':check['decision'],'count':count,'witness':w,'certificate':cert,'verification':check,'metrics':{'work':budget.work,'nodes':budget.nodes,'seconds':time.monotonic()-budget.start}}
    except (BudgetExceeded,RecursionError) as e:return {'status':'UNKNOWN','reason':str(e)}

# ### EQUATIONS: sparse polynomials multiply by exponent convolution.
# ### TEACHINGS: repeated factors are represented as powers, not expanded into
# Boolean assignments. Intermediate support is capped to prevent unbounded growth.
def sparse_multiply(a,b,budget):
    c=Counter()
    for x,w in a.items():
        for y,v in b.items():budget.tick();c[tuple(i+j for i,j in zip(x,y))]+=w*v
        budget.space(len(c))
    return c

def symbolic_population(domains,quotient=True,limits=Limits()):
    budget=WorkBudget(limits);dim=3 if quotient else 4;unit={(0,)*dim:1};out=unit
    groups=Counter(tuple(sorted(d)) for d in domains)
    for dom,n in sorted(groups.items()):
        p=Counter(canonical(V[d]) if quotient else V[d] for d in dom)
        while n:
            if n&1:out=sparse_multiply(out,p,budget)
            n//=2
            if n:p=sparse_multiply(p,p,budget)
    assert sum(out.values())==prod(map(len,domains))
    return out

# ### TEACHINGS: general-base digit product and canonical smooth monoid. The
# eventual dimension formula follows from prime generators and quotient rank.
def primes_below(B):
    return tuple(p for p in range(2,B) if all(p%q for q in range(2,int(p**.5)+1)))
def base_digit_product(n,B):
    if type(B)is not int or B<2 or type(n)is not int or n<0:raise ValueError('bad base or integer')
    z=1
    while n:
        n,d=divmod(n,B)
        if d>1:z*=d
    return z

def base_canonical(n,B):
    while n and n%B==0:n//=B
    return n

def base_geometry(B,L,limits=Limits()):
    if not 2<=B<=64 or not 0<=L<=100:raise ValueError('supported base 2..64, lengths 0..100')
    budget=WorkBudget(limits);S={1};counts=[1]
    for _ in range(L):
        N=set()
        for x in S:
            for d in range(1,B):budget.tick();N.add(base_canonical(x*d,B))
            budget.space(len(N))
        S=N;counts.append(len(S))
    ps=primes_below(B);composite=any(B%p==0 for p in ps);dim=len(ps)-int(composite)
    numer=[sum((-1)**j*comb(dim+1,j)*counts[i-j] for j in range(min(i,dim+1)+1)) for i in range(len(counts))]
    return {'base':B,'primes':ps,'dimension':dim,'counts':counts,'candidate_numerator_prefix':numer,'status':'FINITE_ENUMERATION_NOT_ALL_LENGTH_PROOF'}

# ### TEACHINGS: verified operator discovery over a finite grammar. Every
# candidate projection is checked on every possible digit choice. Failed
# identities are retained with concrete counterexamples, not treated as rules.
def discover_operators():
    candidates=[]
    for a in PROJECTIONS[4]:
        weights=[dot(a,V[d]) for d in range(10)]
        candidates.append({'kind':'additive_projection','a':a,'weights':weights})
    return candidates

def verify_operator(op):
    if op['kind']!='additive_projection' or len(op['a'])!=4 or len(op['weights'])!=10:return False
    return all(op['weights'][d]==sum(a*b for a,b in zip(op['a'],verifier_vector(d))) for d in range(10))

def challenge_operator(op):
    if verify_operator(op):return {'status':'VERIFIED','scope':'digit generator identities; extends by additivity'}
    for d in range(10):
        if op['weights'][d]!=dot(op['a'],verifier_vector(d)):return {'status':'REFUTED','digit':d,'claimed':op['weights'][d],'actual':dot(op['a'],verifier_vector(d))}
    return {'status':'REFUTED','reason':'invalid schema'}

class ResearchLedger:
    """Content-addressed, local records. Verified proofs and refutations differ."""
    def __init__(self,root):self.root=Path(root);self.root.mkdir(parents=True,exist_ok=True)
    def put(self,kind,payload):
        if kind=='operator':
            evidence=challenge_operator(payload)
        elif kind=='proof':
            evidence=verify_advanced(payload['problem'],payload['certificate'])
            if evidence['status']!='VERIFIED':raise ValueError('unverified proof')
        else:raise ValueError('unsupported record type')
        record={'kind':kind,'payload':payload,'evidence':evidence};key=digest(record);p=self.root/(key+'.json');data=json_bytes(record)
        if p.exists():
            if p.read_bytes()!=data:raise ValueError('ledger corruption')
        else:
            try:
                with p.open('xb') as f:f.write(data)
            except FileExistsError:
                if p.read_bytes()!=data:raise ValueError('ledger corruption')
        return key
    def get(self,key):
        if len(key)!=64 or any(c not in '0123456789abcdef' for c in key):raise ValueError('bad content address')
        record=json.loads((self.root/(key+'.json')).read_text())
        if digest(record)!=key:raise ValueError('ledger corruption')
        if record['kind']=='operator':check=challenge_operator(record['payload'])
        else:check=verify_advanced(record['payload']['problem'],record['payload']['certificate'])
        if check!=record['evidence']:raise ValueError('record replay mismatch')
        return record

# ### TEACHINGS: transfer only a verified operator, not its previous conclusion.
# A generated proof program is a finite rule schema with bounded coefficients.
# Fresh domains and targets must be checked on every application.
def forge_program(training,limits=Limits()):
    learned=Counter();failures=[];budget=WorkBudget(limits)
    for spec in training:
        s=normalize(spec)
        for c in s['constraints']:
            target,quot=linear_data(c)
            if target is None:continue
            for i in c['scope']:
                for d in s['domains'][i]:
                    budget.tick();p=projection_obstruction(s['domains'],c,i,d)
                    if p and p['rule']=='projection':learned[tuple(p['a'])]+=1
    return {'version':ADV_VERSION,'kind':'projection-program','coefficients':[list(a) for a,_ in learned.most_common()],'training_hits':sum(learned.values()),'scope':'additive exponent equality only'}

def validate_program(program):
    if not isinstance(program,dict) or program.get('version')!=ADV_VERSION or program.get('kind')!='projection-program':raise ValueError('bad program')
    a=program.get('coefficients')
    if not isinstance(a,list) or len(a)>256 or any(not isinstance(v,list) or len(v) not in (3,4) or not any(v) or any(type(x)is not int or abs(x)>16 for x in v) for v in a):raise ValueError('invalid program coefficients')

def apply_program(spec,program,limits=Limits()):
    s=normalize(spec);budget=WorkBudget(limits);out=[]
    validate_program(program)
    for j,c in enumerate(s['constraints']):
        target,_=linear_data(c)
        if target is None:continue
        for i in c['scope']:
            for d in s['domains'][i]:
                for a in program['coefficients']:
                    r={'rule':'projection','a':a}
                    if check_local(s['domains'],c,i,d,r,budget):out.append({'kind':'arith','index':j,'var':i,'remove':[d],'reason':r});break
    return {'problem_hash':digest(s),'certified_local_rules':out,'work':budget.work}

def advanced_forge(spec,limits=Limits()):
    s=normalize(spec);trials=[];winner=None;start=time.monotonic()
    # Compare verified count, not unverified heuristic predictions.
    for name in ('advanced','frontier','natural'):
        rem=limits.seconds-(time.monotonic()-start)
        if rem<=0:break
        lim=Limits(limits.max_states,limits.max_transitions,limits.max_parent_records,rem/2 if name!='natural' else rem)
        r=advanced_solve(s,lim) if name=='advanced' else verified_solve(s,limits=lim,strategy=name)
        trials.append({'strategy':name,'status':r['status'],'metrics':r.get('metrics',{})})
        if r['status']=='UNKNOWN':continue
        if winner is not None and r['count']!=winner['count']:raise RuntimeError('verified disagreement')
        if winner is None or r['metrics']['seconds']<winner['metrics']['seconds']:winner=dict(r,strategy=name)
    return {'status':winner['status'] if winner else 'UNKNOWN','winner':winner,'trials':trials}

# ### EQUATIONS: a conflict under assumptions A proves OR(-A) by RUP.
# ### TEACHINGS: for pure Boolean CNF, exhaustive DPLL creates a standard
# addition-only DRUP proof. Arithmetic constraints are NOT silently translated.
def dimacs_clauses(text):
    s=read_dimacs(text);n=len(s['domains']);clauses=[]
    # Normalization removes tautologies, duplicate literals and clauses.
    for c in normalize(s)['clauses']:
        clauses.append(tuple(i+1 if a==[1] else -(i+1) for i,a in c))
    return n,clauses

def unit_conflict(clauses,assumptions,budget):
    vals={}
    for x in assumptions:
        i=abs(x);v=x>0
        if i in vals and vals[i]!=v:return True,vals
        vals[i]=v
    while True:
        changed=False
        for c in clauses:
            budget.tick();pending=[];satisfied=False
            for x in c:
                if abs(x) in vals:
                    if vals[abs(x)]==(x>0):satisfied=True;break
                else:pending.append(x)
            if satisfied:continue
            if not pending:return True,vals
            if len(pending)==1:vals[abs(pending[0])]=pending[0]>0;changed=True
        if not changed:return False,vals

def export_drup(text,limits=Limits()):
    n,original=dimacs_clauses(text);db=list(original);proof=[];model={};budget=WorkBudget(limits)
    def add(A):
        c=tuple(-x for x in A);proof.append(c);db.append(c);budget.space(len(proof))
    def visit(A,depth=0):
        budget.node()
        if depth>120:raise BudgetExceeded('DRUP depth budget')
        conflict,v=unit_conflict(db,A,budget)
        if conflict:add(A);return True
        if all(any(abs(x) in v and v[abs(x)]==(x>0) for x in c) for c in db):model.update(v);return False
        i=next((i for i in range(1,n+1) if i not in v),None)
        if i is None:return False
        if not visit(A+[i],depth+1):return False
        if not visit(A+[-i],depth+1):return False
        add(A);return True
    try:
        if not visit([]):
            w=[int(model.get(i,False)) for i in range(1,n+1)]
            if not witness_valid(read_dimacs(text),w):return {'status':'UNKNOWN','reason':'SAT witness verification failed'}
            return {'status':'SAT','proof':None,'witness':w}
        lines=''.join(' '.join(map(str,c))+(' ' if c else '')+'0\n' for c in proof)
        checked=verify_drup(text,lines,limits)
        if checked['status']!='VERIFIED':return {'status':'UNKNOWN','reason':str(checked)}
        return {'status':'UNSAT','proof':lines,'additions':len(proof),'verification':checked}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}

def verify_drup(text,proof,limits=Limits()):
    budget=WorkBudget(limits)
    try:
        n,db=dimacs_clauses(text);last=None;steps=0
        for line in proof.splitlines():
            if not line.strip():continue
            t=list(map(int,line.split()))
            if not t or t[-1]!=0 or any(x==0 or abs(x)>n for x in t[:-1]):raise ValueError('invalid DRUP line')
            clause=tuple(t[:-1]);assumptions={-x for x in clause}
            # Independent checker: sets of signed literals, no producer UP call.
            while True:
                budget.tick()
                if any(-x in assumptions for x in assumptions):break
                unit=None;contradiction=False
                for row in db:
                    budget.tick()
                    if any(x in assumptions for x in row):continue
                    remaining=set(x for x in row if -x not in assumptions)
                    if not remaining:contradiction=True;break
                    if len(remaining)==1:unit=next(iter(remaining));break
                if contradiction:break
                if unit is None:raise ValueError('non-RUP clause')
                assumptions.add(unit)
            db.append(clause);last=clause;steps+=1;budget.space(steps)
        if last!=():raise ValueError('no final empty clause')
        return {'status':'VERIFIED','additions':steps,'work':budget.work}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError,IndexError) as e:return {'status':'REJECTED','reason':str(e)}

# ### TEACHINGS: spectral and entropy data remain advisory. These exact phase
# histograms expose leakage/deficit and reserve events without claiming closure.
def spectral_research(L=12,stages=4,modulus=25,limits=Limits()):
    if type(L)is not int or L<0 or not 1<=stages<=30 or modulus<2 or modulus>3125 or modulus%5:raise ValueError('invalid research parameters')
    budget=WorkBudget(limits);D=symbolic_population([list(range(10))]*L,True,limits);den=10**L;reports=[]
    m=modulus
    while m%5==0:m//=5
    if m!=1:raise ValueError('modulus must be a power of 5')
    M=modulus-modulus//5
    def ph(q):return pow(2,q[0],modulus)*pow(3,q[1],modulus)*pow(7,q[2],modulus)%modulus
    for k in range(stages):
        hist=Counter();joint=Counter();N=Counter();reserve=Counter()
        for q,w in D.items():
            budget.tick();e=exponents(canonical_value(q));t=canonical(e);N[t]+=w;hist[ph(q)]+=w;joint[ph(q),ph(t)]+=w;reserve[min(e)]+=w
        budget.space(len(N));assert sum(N.values())==den
        units=[x for x in range(modulus) if x%5];out=Counter()
        for (_,j),w in joint.items():out[j]+=w
        # Define absent input rows to be the output marginal; disclose convention.
        balance={j:sum(joint[i,j]/hist[i] if hist[i] else out[j]/den for i in units)/M for j in units}
        energy=(M*sum(w*w for w in hist.values())-den*den)/(den*den)
        reports.append({'stage':k+1,'support':len(D),'energy':energy,'collision_deficit_bits':log2(1+energy),'balance_tv':sum(abs(x-1/M) for x in balance.values())/2,'next_reserve_counts':dict(reserve),'mass':den})
        D=N
    return {'status':'EXACT_FINITE_DIAGNOSTICS','length':L,'modulus':modulus,'reports':reports,'unbounded_persistence':'OPEN','limiting_even_lords_density':'OPEN'}

# Validation: independent exhaustive assignments, tampering, native differential
# checks, cross-family rule transfer, symbolic quotients and DRUP replay.
def exhaustive_count(s):
    s=normalize(s);return sum(witness_valid(s,list(w)) for w in product(*s['domains']))

def parity_clauses(scope,rhs,ds):
    return [[[i,[ds[i][1-bit]]] for i,bit in zip(scope,bits)] for bits in product((0,1),repeat=len(scope)) if sum(bits)%2!=rhs]

def advanced_selftest(native_dir=None):
    import copy
    rng=random.Random(8732);lim=Limits(seconds=15,max_transitions=3000000);cases=[]
    ds=[[2,8]]*3;cla=parity_clauses([0,1],0,ds)+parity_clauses([1,2],0,ds)+parity_clauses([0,2],1,ds)
    cases.append({'domains':ds,'clauses':cla})
    cases.extend([{'domains':[[2,8]]*3,'constraints':[{'mode':'raw','target':[4,0,0,0]}]}, {'domains':[[2,3]]*3,'constraints':[{'mode':'product','target':11}]},{'domains':[[2,3]]*3,'constraints':[{'mode':'product_mod','target':[0],'modulus':7}]},{'domains':[[2,3]]*3,'constraints':[{'mode':'reserve','target':1}]},{'domains':[[1,2],[2,3],[4,8]],'constraints':[{'mode':'product_mod','target':[0,4],'modulus':16}]},{'domains':[[0,1]]*8,'clauses':[[[0,[0]],[1,[1]]],[[2,[1]],[3,[0]]]]}])
    for _ in range(220):
        n=rng.randrange(1,7);ds=[sorted(rng.sample(range(10),rng.randrange(1,4))) for _ in range(n)];cl=[];cs=[]
        for j in range(rng.randrange(5)):
            cl.append([[i,[rng.choice(ds[i])]] for i in rng.sample(range(n),rng.randrange(0,min(n,3)+1))])
        for j in range(rng.randrange(3)):
            sc=sorted(rng.sample(range(n),rng.randrange(n+1)));x=prod(max(1,rng.choice(ds[i])) for i in sc);mode=rng.choice(sorted(MODES));t={'raw':list(factor_target(x)),'canonical':list(canonical(factor_target(x))),'product':x,'terminal':[verifier_tail(x)[0]],'persistence':[verifier_tail(x)[1]],'reserve':rng.randrange(3),'product_mod':[x%7]}[mode];c={'mode':mode,'target':t,'scope':sc}
            if mode=='product_mod':c['modulus']=7
            cs.append(c)
        cases.append({'domains':ds,'clauses':cl,'constraints':cs})
    for s in cases:
        r=advanced_solve(s,lim);assert r['status']!='UNKNOWN',r;assert r['count']==exhaustive_count(s),(s,r);assert verify_advanced(s,r['certificate'],lim)['status']=='VERIFIED'
        z=copy.deepcopy(r['certificate']);z['count']+=1;assert verify_advanced(s,z,lim)['status']=='REJECTED'
    print('PASS exhaustive differential + count tampering',len(cases),flush=True)
    s=cases[0];r=advanced_solve(s,lim);assert r['certificate']['tree']['steps'][0]['kind']=='xor';print('PASS affine contradiction certificate',flush=True)
    z=copy.deepcopy(r['certificate']);z['tree']['steps'][0]['rows'][0][1]^=1;assert verify_advanced(s,z,lim)['status']=='REJECTED';print('PASS affine tampering rejection')
    # Explicit factor proof and semantic quotient replay.
    s=cases[6];r=advanced_solve(s,lim);assert r['certificate']['tree']['kind']=='factor';z=copy.deepcopy(r['certificate']);z['tree']['groups'][0].append(z['tree']['groups'][1][0]);assert verify_advanced(s,z,lim)['status']=='REJECTED'
    s={'domains':[[1,2,3]]*4+[[4,8]]*3,'constraints':[{'mode':'product_mod','modulus':64,'target':[0]}]};s=normalize(s);b=WorkBudget(lim);z,w,node=modular_quotient(s,b);assert check_modquot(s,node,WorkBudget(lim))[0]==exhaustive_count(s)
    node['moduli'][-1]=32
    try:check_modquot(s,node,WorkBudget(lim));raise AssertionError('bad quotient accepted')
    except ValueError:pass
    print('PASS factor and symbolic quotient tampering')
    for n in range(1,8):
        D=symbolic_population([list(range(10))]*n,True,lim);assert len(D)==state_bound(n) and sum(D.values())==10**n
    assert base_geometry(10,5,lim)['counts']==[state_bound(i) for i in range(6)]
    print('PASS symbolic population and universal base geometry')
    ops=discover_operators();assert all(verify_operator(x) for x in ops);bad=copy.deepcopy(ops[0]);bad['weights'][2]+=1;assert challenge_operator(bad)['status']=='REFUTED'
    program=forge_program([cases[1]],lim);transferred=apply_program({'domains':[[2,8]]*4,'constraints':[{'mode':'raw','target':[5,0,0,0]}]},program,lim);assert transferred['certified_local_rules'];fresh={'domains':[[2,8]]*4,'constraints':[{'mode':'raw','target':[5,0,0,0]}]};learned=advanced_solve(fresh,lim,program=program);assert learned['count']==0 and learned['verification']['status']=='VERIFIED';print('PASS operator discovery and fresh-family transfer (in solver)',len(ops))
    cnf='p cnf 2 4\n1 2 0\n1 -2 0\n-1 2 0\n-1 -2 0\n';r=export_drup(cnf,lim);assert r['status']=='UNSAT';assert verify_drup(cnf,r['proof'],lim)['status']=='VERIFIED';assert verify_drup(cnf,'0\n',lim)['status']=='REJECTED';assert export_drup('p cnf 1 1\n1 0\n',lim)['status']=='SAT';print('PASS DRUP export, replay, tamper and SAT refusal')
    with tempfile.TemporaryDirectory() as tmp:
        m=ResearchLedger(tmp);key=m.put('operator',bad);assert m.get(key)['evidence']['status']=='REFUTED';rr=advanced_solve(cases[1],lim);key=m.put('proof',{'problem':cases[1],'certificate':rr['certificate']});assert m.get(key)['evidence']['status']=='VERIFIED'
    assert advanced_solve(cases[1],Limits(max_transitions=0))['status']=='UNKNOWN';print('PASS immutable ledger and fail-closed budget')
    # Force certified separator branching under an artificially tiny state budget.
    s={'domains':[[0,1]]*4,'clauses':[[[0,[1]],[1,[1]],[2,[1]]],[[1,[0]],[2,[0]],[3,[1]]]]}
    tiny=Limits(max_states=1,seconds=10);r=advanced_solve(s,tiny);assert r['count']==12 and r['certificate']['tree']['kind']=='split'
    z=copy.deepcopy(r['certificate']);z['tree']['children'].pop();assert verify_advanced(s,z,tiny)['status']=='REJECTED';print('PASS forced recursive separator and missing branch rejection')
    ds=[[2,8]]*100;c=build_population_circuit(ds);v=verify_population_circuit(ds,c,lim);assert v['status']=='VERIFIED' and v['mass']==2**100 and v['support']==101
    z=copy.deepcopy(c);z['nodes'][z['root']]['args'][0]='bad';assert verify_population_circuit(ds,z,lim)['status']=='REJECTED';print('PASS compressed circuit',len(c['nodes']),'DAG nodes; 101 monomials; tamper rejection')
    c=conservation_forge(cases[1],2,lim);assert any(r['obstruction'] for r in c['rules']);print('PASS multi-coordinate conservation forge',len(c['rules']))
    if native_dir:
        native=build_native(native_dir);print('NATIVE',json.dumps(native));
        if native['status']=='PASS':
            s={'domains':[[2,3]]*3,'constraints':[{'mode':'product_mod','target':[0],'modulus':7}]};assert advanced_solve(s,lim)['count']==0;print('PASS native-enabled certified propagation')
    print('ADVANCED SELFTEST PASS',flush=True)

def advanced_benchmarks():
    lim=Limits(seconds=20,max_transitions=3000000);bench=[]
    n=120;ds=[[0,1]]*n;cl=[]
    for i in range(0,n,2):cl+=parity_clauses([i,i+1],0,ds)
    bench.append(('120 variables, 60 independent equality components',{'domains':ds,'clauses':cl},2**60))
    ds=[[2,8]]*40;bench.append(('40 selectors, impossible exponent parity',{'domains':ds,'constraints':[{'mode':'raw','target':[81,0,0,0]}]},0))
    ds=[[0,1]]*35;cl=[]
    for i in range(34):cl+=parity_clauses([i,i+1],0,ds)
    cl+=parity_clauses([0,34],1,ds);bench.append(('35-variable contradictory XOR ring',{'domains':ds,'clauses':cl},0))
    ds=[[1,2,3]]*18+[[4,8]]*8;bench.append(('26 selectors, suffix divisibility quotient',{'domains':ds,'constraints':[{'mode':'product_mod','modulus':65536,'target':[0]}]},3**18*2**8))
    for label,s,expected in bench:
        r=advanced_solve(s,lim);assert r['status']!='UNKNOWN',r;assert r['count']==expected,(label,r['count'],expected)
        old=verified_solve(s,limits=Limits(seconds=5,max_transitions=1000000));print(json.dumps({'benchmark':label,'expected':expected,'advanced':r['status'],'metrics':r['metrics'],'verification':r['verification'],'core_status':old['status'],'core_metrics':old.get('metrics',{})}),flush=True)


# ### TEACHINGS: a factored arithmetic circuit is a DAG of repeated digit
# polynomials. Node identifiers are structural hashes. Powers are binary
# exponentiation; no monomial expansion is needed to construct the circuit.
def build_population_circuit(domains,quotient=True):
    ds=normalize({'domains':domains})['domains'];nodes={};dim=3 if quotient else 4
    def intern(op,args):
        node={'op':op,'args':args};key=digest(node);nodes[key]=node;return key
    unit=intern('factor',[[[0]*dim,1]]);roots=[]
    for dom,n in sorted(Counter(tuple(d) for d in ds).items()):
        counts=Counter(canonical(V[d]) if quotient else V[d] for d in dom)
        key=intern('factor',[[list(q),w] for q,w in sorted(counts.items())]);acc=unit
        while n:
            if n&1:acc=intern('multiply',sorted([acc,key]))
            n//=2
            if n:key=intern('multiply',[key,key])
        roots.append(acc)
    while len(roots)>1:
        roots=[intern('multiply',sorted(roots[i:i+2])) if i+1<len(roots) else roots[i] for i in range(0,len(roots),2)]
    return {'version':ADV_VERSION,'kind':'population-circuit','problem_hash':digest(ds),'quotient':bool(quotient),'root':roots[0] if roots else unit,'nodes':nodes}

def evaluate_population_circuit(circuit,limits=Limits()):
    budget=WorkBudget(limits);nodes=circuit['nodes'];memo={};active=set();dim=3 if circuit['quotient'] else 4
    def evaluate(key):
        budget.tick()
        if key in memo:return memo[key]
        if key in active:raise ValueError('cyclic circuit')
        active.add(key);node=nodes[key]
        if digest(node)!=key:raise ValueError('invalid node digest')
        if node['op']=='factor':
            D=Counter()
            for q,w in node['args']:
                if len(q)!=dim or any(type(x)is not int for x in q) or type(w)is not int or w<=0:raise ValueError('invalid factor')
                D[tuple(q)]+=w
        elif node['op']=='multiply':
            a,b=node['args'];D=sparse_multiply(evaluate(a),evaluate(b),budget)
        else:raise ValueError('unknown circuit operation')
        budget.space(len(D));active.remove(key);memo[key]=D;return D
    result=evaluate(circuit['root']);return result,{'nodes_evaluated':len(memo),'work':budget.work,'states':len(result)}

def verify_population_circuit(domains,circuit,limits=Limits()):
    """Verify exact circuit semantics against a distinct sequential DP."""
    try:
        ds=normalize({'domains':domains})['domains']
        if circuit['version']!=ADV_VERSION or circuit['kind']!='population-circuit' or circuit['problem_hash']!=digest(ds) or type(circuit['quotient'])is not bool:raise ValueError('circuit binding')
        D,metrics=evaluate_population_circuit(circuit,limits);budget=WorkBudget(limits)
        q=circuit['quotient'];ref={(0,)*(3 if q else 4):1}
        for dom in ds:
            N=Counter()
            for d in dom:
                v=verifier_vector(d);v=(v[0]-v[2],v[1],v[3]) if q else v
                for x,w in ref.items():budget.tick();N[tuple(a+b for a,b in zip(x,v))]+=w
            budget.space(len(N));ref=N
        if D!=ref:raise ValueError('circuit differs from independent recurrence')
        return {'status':'VERIFIED','mass':sum(D.values()),'support':len(D),'metrics':metrics,'replay_work':budget.work}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,KeyError,TypeError,IndexError,RecursionError) as e:return {'status':'REJECTED','reason':str(e)}

# ### TEACHINGS: broaden the operator grammar beyond coordinate-pair rules.
# Search small integer directions for additive conservation and congruence.
# This is finite, exact candidate synthesis, not general theorem generation.
def conservation_forge(spec,coefficient_bound=1,limits=Limits()):
    s=normalize(spec);budget=WorkBudget(limits);out=[]
    if type(coefficient_bound)is not int or not 1<=coefficient_bound<=2:raise ValueError('bound must be 1 or 2')
    for j,c in enumerate(s['constraints']):
        target,q=linear_data(c)
        if target is None:continue
        dim=len(target)
        for a in product(range(-coefficient_bound,coefficient_bound+1),repeat=dim):
            if not any(a) or next(x for x in a if x)!=abs(next(x for x in a if x)):continue
            g=0
            for x in a:g=gcd(g,abs(x))
            if g!=1:continue
            budget.tick();terms=[{dot(a,canonical(V[d]) if q else V[d]) for d in s['domains'][i]} for i in c['scope']]
            lo=sum(min(x) for x in terms);hi=sum(max(x) for x in terms);mod=0
            for row in terms:
                for x in row:mod=gcd(mod,x-min(row))
            t=dot(a,target)
            if lo==hi or mod>1 or not lo<=t<=hi:
                # independently test this candidate on every digit generator
                check=[]
                for row,i in zip(terms,c['scope']):
                    rr=set()
                    for d in s['domains'][i]:
                        v=verifier_vector(d);v=(v[0]-v[2],v[1],v[3]) if q else v;rr.add(dot(a,v))
                    check.append(row==rr)
                if not all(check):raise RuntimeError('generator verification disagreement')
                out.append({'constraint':j,'coefficients':list(a),'interval':[lo,hi],'modulus':mod,'target':t,'obstruction':not lo<=t<=hi or bool(mod and (t-lo)%mod)})
    return {'status':'VERIFIED_GENERATOR_IDENTITIES','problem_hash':digest(s),'rules':out,'work':budget.work}

# ### TEACHINGS: benchmark only explicit local inputs. PAR-2 is an operational
# score for the measured suite and timeout; not an official competition result.
def benchmark_directory(path,seconds=10,limits=Limits()):
    files=sorted(Path(path).rglob('*.cnf'));results=[]
    for file in files:
        start=time.monotonic();lim=Limits(limits.max_states,limits.max_transitions,limits.max_parent_records,seconds)
        try:
            r=advanced_solve(read_dimacs(file.read_text()),lim);elapsed=time.monotonic()-start
            status=r['status'] if elapsed<=seconds else 'UNKNOWN'
            results.append({'file':str(file.relative_to(path)),'sha256':hashlib.sha256(file.read_bytes()).hexdigest(),'status':status,'wall_seconds':elapsed,'par2':elapsed if status in ('SAT','UNSAT') else 2*seconds,'verified':status in ('SAT','UNSAT') and r.get('verification',{}).get('status')=='VERIFIED'})
        except (ValueError,OSError,RecursionError) as e:results.append({'file':str(file.relative_to(path)),'status':'INVALID','reason':str(e),'par2':2*seconds})
    return {'suite':str(path),'instances':len(results),'solved':sum(x['status'] in ('SAT','UNSAT') for x in results),'timeout_seconds':seconds,'mean_par2':sum(x['par2'] for x in results)/len(results) if results else None,'results':results,'scope':'local exact-count engine; cooperative budgets; not official SAT Competition scores'}



def infinity_main():
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    modes={'advanced-solve','advanced-verify','advanced-selftest','advanced-benchmark','advanced-forge','base-geometry','spectral-research','native','drup','verify-drup','program-forge','program-apply','operators','circuit','verify-circuit','conservation','benchmark-suite'}
    if len(sys.argv)<2 or sys.argv[1] not in modes:return CORE_MAIN()
    p=argparse.ArgumentParser(description='SAT-SQUATCH OMEGA INFINITY | advanced certified inference');p.add_argument('mode',choices=sorted(modes));p.add_argument('file',nargs='?');p.add_argument('--certificate');p.add_argument('--output');p.add_argument('--memory');p.add_argument('--native-dir');p.add_argument('--program');p.add_argument('--seconds',type=float,default=30);p.add_argument('--max-states',type=int,default=200000);p.add_argument('--max-transitions',type=int,default=5000000);p.add_argument('--length',type=int,default=12);p.add_argument('--stages',type=int,default=4);p.add_argument('--base',type=int,default=16);p.add_argument('--modulus',type=int,default=25);a=p.parse_args();lim=Limits(a.max_states,a.max_transitions,1000000,a.seconds)
    if a.mode=='advanced-selftest':advanced_selftest(a.native_dir);return
    if a.mode=='advanced-benchmark':advanced_benchmarks();return
    if a.mode=='native':r=build_native(a.native_dir or 'omega_native')
    else:
        if a.native_dir:build_native(a.native_dir)
        if a.mode=='base-geometry':r=base_geometry(a.base,a.length,lim)
        elif a.mode=='spectral-research':r=spectral_research(a.length,a.stages,a.modulus,lim)
        elif a.mode=='operators':r=discover_operators()
        elif a.mode=='benchmark-suite':
            if not a.file:p.error('directory required')
            r=benchmark_directory(a.file,a.seconds,lim)
        else:
            if not a.file:p.error('input file required')
            text=Path(a.file).read_text()
            if a.mode=='drup':
                r=export_drup(text,lim)
                if a.output and r['status']=='UNSAT':Path(a.output).write_text(r.pop('proof'));print(json.dumps(r,indent=2));return
            elif a.mode=='verify-drup':r=verify_drup(text,Path(a.certificate).read_text(),lim)
            else:
                s=json.loads(text)
                if a.mode=='advanced-solve':
                    r=advanced_solve(s,lim,program=json.loads(Path(a.program).read_text()) if a.program else None)
                    if a.memory and r['status']!='UNKNOWN':r['memory_key']=ResearchLedger(a.memory).put('proof',{'problem':s,'certificate':r['certificate']})
                elif a.mode=='advanced-verify':
                    c=json.loads(Path(a.certificate).read_text());r=verify_advanced(s,c.get('certificate',c),lim)
                elif a.mode=='advanced-forge':r=advanced_forge(s,lim)
                elif a.mode=='program-forge':r=forge_program(s,lim)
                elif a.mode=='program-apply':r=apply_program(s,json.loads(Path(a.certificate).read_text()),lim)
                elif a.mode=='circuit':
                    c=build_population_circuit(s['domains']);r={'circuit':c,'verification':verify_population_circuit(s['domains'],c,lim)}
                elif a.mode=='verify-circuit':
                    c=json.loads(Path(a.certificate).read_text());r=verify_population_circuit(s['domains'],c.get('circuit',c),lim)
                elif a.mode=='conservation':r=conservation_forge(s,2,lim)
    text=json.dumps(r,indent=2,sort_keys=True)+'\n'
    if a.output:Path(a.output).write_text(text)
    else:print(text,end='')

# =============================================================================
# OMEGA INFINITY 2.0: The Living Arithmetic | proof transport and native kernel
# All new facilities are opt-in. Original 1.0 entry points remain intact.
# =============================================================================
from fractions import Fraction
from math import lcm

EXT_VERSION = 'omega-infinity-2.0'

# ### EQUATIONS: X_i(d) selects exactly one digit. S_i(q) implies the
# transition S_{i+1}(T(q,d)) whenever X_i(d) holds.
# ### TEACHINGS: A complete frontier graph is an exact existential CNF encoding.
# No original assignment is lost; following a selected digit sequence forces
# its unique path. Other auxiliary assignments are immaterial to projection.
# A dead state yields RUP clauses (-S_i(q),-X_i(d)) and then (-S_i(q)).

def _encoding_initial(s, independent=False):
    z=tuple(zero(c) for c in s['constraints'])
    check=verifier_accept if independent else accept
    bad=any(not cl for cl in s['clauses']) or any(not c['scope'] and not check(v,c) for c,v in zip(s['constraints'],z))
    return z,bad


def _encoding_transition(s, order, step, state, d, z, independent=False):
    i=order[step]; used=set(order[:step+1]); mask,qs=state
    if independent:
        # Distinct reference route: recompute live clause status using sets;
        # factor each digit by division and use the independent tail verifier.
        live={j for j in range(len(s['clauses'])) if mask>>j&1}
        for j,cl in enumerate(s['clauses']):
            if any(v==i and d in a for v,a in cl):live.add(j)
            if any(v==i for v,a in cl) and all(v in used for v,a in cl):
                if j not in live:return None
                live.remove(j)
        out=list(qs); fv=verifier_vector(d)
        for j,c in enumerate(s['constraints']):
            if i not in c['scope']:continue
            if c['mode']=='product_mod':v=(qs[j][0]*max(1,d)%c['modulus'],)
            else:
                inc=(fv[0]-fv[2],fv[1],fv[3]) if c['mode'] in ('canonical','terminal') else fv
                v=tuple(a+b for a,b in zip(qs[j],inc))
            if set(c['scope'])<=used:
                if not verifier_accept(v,c):return None
                v=z[j]
            out[j]=v
        return sum(1<<j for j in live),tuple(out)
    out=list(qs)
    for j,cl in enumerate(s['clauses']):
        for v,a in cl:
            if i==v and d in a:mask|=1<<j
        if any(v==i for v,a in cl) and all(v in used for v,a in cl):
            if not mask>>j&1:return None
            mask &= ~(1<<j)
    for j,c in enumerate(s['constraints']):
        if i in c['scope']:
            out[j]=add_digit(out[j],d,c)
            if set(c['scope'])<=used:
                if not accept(out[j],c):return None
                out[j]=z[j]
    return mask,tuple(out)


def encode_arithmetic_cnf(spec, order=None, limits=Limits(), independent=False):
    s=normalize(spec);n=len(s['domains']);b=WorkBudget(limits)
    order=choose_order(s) if order is None else validate_order(order,n)
    nv=0;clauses=[];choices=[];layers=[];edges=[];counts=[]
    def var():
        nonlocal nv
        nv+=1;b.node();return nv
    def clause(row):
        b.node();clauses.append(tuple(row))
    for dom in s['domains']:
        row={d:var() for d in dom};choices.append(row);clause(list(row.values()))
        for x,y in combinations(row.values(),2):clause([-x,-y])
    z,bad=_encoding_initial(s,independent);root=(0,z)
    current={} if bad else {root:(var(),1)}
    if bad:clause([])
    else:clause([current[root][0]])
    layers.append({q:v for q,(v,w) in current.items()});counts.append(sum(w for v,w in current.values()))
    for k,i in enumerate(order):
        next_states={};table={}
        for q,(sid,w) in sorted(current.items()):
            row=[]
            for d,xid in choices[i].items():
                b.tick();t=_encoding_transition(s,order,k,q,d,z,independent)
                if t is None:clause([-sid,-xid]);row.append((xid,None));continue
                if t not in next_states:next_states[t]=[var(),0];b.space(len(next_states))
                tid=next_states[t][0];next_states[t][1]+=w
                clause([-sid,-xid,tid]);row.append((xid,tid))
            table[sid]=row
        edges.append(table);current=next_states;layers.append({q:v for q,(v,w) in current.items()});counts.append(sum(w for v,w in current.values()))
    cnf=f'p cnf {nv} {len(clauses)}\n'+''.join(' '.join(map(str,c))+(' ' if c else '')+'0\n' for c in clauses)
    return {'cnf':cnf,'order':order,'choices':choices,'layers':layers,'edges':edges,'layer_masses':counts,'count':counts[-1],'variables':nv,'clauses':len(clauses),'work':b.work,'problem_hash':digest(s)}


def arithmetic_to_drat(spec, limits=Limits()):
    """Export addition-only DRAT (RUP subset) for the generated CNF, not an unrelated original CNF."""
    try:
        g=encode_arithmetic_cnf(spec,limits=limits);b=WorkBudget(limits)
        if g['count']:
            ref=encode_arithmetic_cnf(spec,g['order'],limits,independent=True)
            if ref['cnf']!=g['cnf'] or ref['count']!=g['count']:raise ValueError('SAT encoding mismatch')
            r=verified_solve(spec,order=g['order'],limits=limits)
            if r.get('count')!=g['count'] or not witness_valid(spec,r.get('witness')):return {'status':'UNKNOWN','reason':'SAT witness or count replay failed'}
            return {'status':'SAT','count':g['count'],'cnf':g['cnf'],'proof':None,'order':g['order'],'witness':r['witness'],'verification':{'status':'VERIFIED','scope':'encoding replay and arithmetic count/witness'}}
        proof=[]
        # All final paths are absent. Every earlier reachable state is dead.
        dead=set()
        for layer in reversed(g['edges']):
            for sid,row in layer.items():
                for xid,tid in row:
                    if tid is not None:
                        if tid not in dead:raise ValueError('non-dead successor')
                        proof.append((-sid,-xid));b.node()
                proof.append((-sid,));b.node();dead.add(sid)
        proof.append(());b.node()
        text=''.join(' '.join(map(str,c))+(' ' if c else '')+'0\n' for c in proof)
        bundle={'version':EXT_VERSION,'problem_hash':g['problem_hash'],'order':g['order'],'cnf':g['cnf'],'proof':text}
        v=verify_arithmetic_drat(spec,bundle,limits)
        if v['status']!='VERIFIED':return {'status':'UNKNOWN','reason':str(v)}
        return {'status':'UNSAT','count':0,'bundle':bundle,'verification':v,'metrics':{'variables':g['variables'],'clauses':g['clauses'],'proof_additions':len(proof),'layer_sizes':[len(x) for x in g['layers']]}}
    except (BudgetExceeded,RecursionError) as e:return {'status':'UNKNOWN','reason':str(e)}


def verify_arithmetic_drat(spec,bundle,limits=Limits()):
    try:
        s=normalize(spec)
        if bundle['version']!=EXT_VERSION or bundle['problem_hash']!=digest(s):raise ValueError('wrong problem binding')
        g=encode_arithmetic_cnf(s,bundle['order'],limits,independent=True)
        if g['cnf']!=bundle['cnf']:raise ValueError('CNF encoding replay mismatch')
        result=verify_rup_indexed(bundle['cnf'],bundle['proof'],limits)
        return dict(result,encoding='independent arithmetic/Boolean frontier replay',proof_format='addition-only DRAT / RUP')
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError,KeyError,IndexError,RecursionError) as e:return {'status':'REJECTED','reason':str(e)}

# ### EQUATIONS: a polynomial of coordinate degrees d_i vanishes identically
# iff it vanishes on the Cartesian product of d_i+1 distinct points.
# ### TEACHINGS: finite tests become a universal proof ONLY with a proved
# degree bound. Arbitrary conjectures, transcendental identities and general
# arithmetic truth are outside this complete polynomial identity fragment.

def _poly_degree(e,b):
    b.tick()
    if type(e) is int:return {}
    if isinstance(e,str) and e.isidentifier():return {e:1}
    if not isinstance(e,list) or len(e)!=3:raise ValueError('invalid polynomial AST')
    op,x,y=e;dx=_poly_degree(x,b)
    if op=='pow':
        integer(y,'power',0);b.tick(y.bit_length());return {k:v*y for k,v in dx.items()}
    dy=_poly_degree(y,b);ks=dx.keys()|dy.keys()
    if op in ('+','-'):return {k:max(dx.get(k,0),dy.get(k,0)) for k in ks}
    if op=='*':return {k:dx.get(k,0)+dy.get(k,0) for k in ks}
    raise ValueError('unsupported polynomial operation')


def _poly_eval(e,env,b):
    b.tick()
    if type(e) is int:return e
    if isinstance(e,str):return env[e]
    op,x,y=e;a=_poly_eval(x,env,b)
    if op=='pow':
        b.tick(max(1,abs(a).bit_length()*y//64));return a**y
    c=_poly_eval(y,env,b)
    if op=='+':return a+c
    if op=='-':return a-c
    if op=='*':
        b.tick(max(1,(abs(a).bit_length()+abs(c).bit_length())//64));return a*c
    raise ValueError('operator')


def polynomial_theorem(lhs,rhs,limits=Limits()):
    b=WorkBudget(limits)
    try:
        dx=_poly_degree(lhs,b);dy=_poly_degree(rhs,b);names=sorted(dx.keys()|dy.keys());deg=[max(dx.get(k,0),dy.get(k,0)) for k in names]
        grid=prod(d+1 for d in deg);b.space(grid)
        if grid>b.limits.max_transitions:raise BudgetExceeded('identity grid budget')
        for point in product(*(range(d+1) for d in deg)):
            env=dict(zip(names,point));a=_poly_eval(lhs,env,b);c=_poly_eval(rhs,env,b)
            if a!=c:return {'status':'REFUTED','counterexample':env,'lhs_value':a,'rhs_value':c}
        cert={'version':EXT_VERSION,'kind':'integer-polynomial-identity','lhs':lhs,'rhs':rhs,'variables':names,'degree_bounds':deg,'grid_points':grid}
        return {'status':'PROVED','certificate':cert,'theorem_hash':digest(cert),'work':b.work}
    except (BudgetExceeded,RecursionError) as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError) as e:return {'status':'REJECTED','reason':str(e)}


def verify_polynomial_theorem(cert,limits=Limits()):
    # Independent sparse polynomial normalization, not grid evaluation.
    b=WorkBudget(limits)
    try:
        if cert['version']!=EXT_VERSION or cert['kind']!='integer-polynomial-identity':raise ValueError('certificate kind')
        names=cert['variables'];dim=len(names);z=(0,)*dim
        if names!=sorted(set(names)) or any(not isinstance(x,str) or not x.isidentifier() for x in names):raise ValueError('variables')
        def mul(A,B):
            C=Counter()
            for a,x in A.items():
                for c,y in B.items():b.tick(max(1,(abs(x).bit_length()+abs(y).bit_length())//64));C[tuple(i+j for i,j in zip(a,c))]+=x*y
            C={k:v for k,v in C.items() if v};b.space(len(C));return C
        def norm(e):
            b.tick()
            if type(e) is int:return {z:e} if e else {}
            if isinstance(e,str):return {tuple(int(x==e) for x in names):1} if e in names else (_ for _ in ()).throw(ValueError('unbound variable'))
            op,x,y=e;A=norm(x)
            if op=='pow':
                n=integer(y,'power',0);C={z:1}
                while n:
                    if n&1:C=mul(C,A)
                    n//=2
                    if n:A=mul(A,A)
                return C
            B=norm(y)
            if op=='*':return mul(A,B)
            if op not in ('+','-'):raise ValueError('operator')
            C=Counter(A)
            for k,v in B.items():C[k]+=v if op=='+' else -v
            return {k:v for k,v in C.items() if v}
        if norm(cert['lhs'])!=norm(cert['rhs']):raise ValueError('polynomial mismatch')
        dx=_poly_degree(cert['lhs'],b);dy=_poly_degree(cert['rhs'],b);actual=sorted(dx.keys()|dy.keys());deg=[max(dx.get(k,0),dy.get(k,0)) for k in actual]
        if names!=actual or cert['degree_bounds']!=deg or cert['grid_points']!=prod(d+1 for d in deg):raise ValueError('metadata mismatch')
        return {'status':'VERIFIED','scope':'universal polynomial identity','theorem_hash':digest(cert)}
    except (BudgetExceeded,RecursionError) as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError,KeyError,IndexError) as e:return {'status':'REJECTED','reason':str(e)}


def polynomial_ast(coeff,x='n'):
    out=0
    for k,c in reversed(list(enumerate(coeff))):
        # Horner form, exact integer coefficients.
        out=['+',int(c),['*',x,out]]
    return out


def _interpolate(values):
    # Newton forward differences, expressed in the ordinary power basis.
    vals=list(map(Fraction,values));basis=[Fraction(1)];ans=[Fraction(0)]*len(vals)
    for k in range(len(vals)):
        for j,v in enumerate(basis):ans[j]+=vals[0]*v
        vals=[b-a for a,b in zip(vals,vals[1:])]
        if not vals:break
        nxt=[Fraction(0)]*(len(basis)+1)
        for j,v in enumerate(basis):nxt[j]-=k*v/(k+1);nxt[j+1]+=v/(k+1)
        basis=nxt
    return ans


def discover_summation(power,limits=Limits()):
    """Synthesize F(n)=sum_{k=1}^n k^power, challenge, repair, prove by induction."""
    integer(power,'power',0);b=WorkBudget(limits)
    try:
        b.space(power+2);b.tick((power+2)**2)
        vals=[0]
        for n in range(1,power+2):vals.append(vals[-1]+n**power)
        coeff=_interpolate(vals);den=lcm(*(x.denominator for x in coeff));num=[int(x*den) for x in coeff]
        def conjecture(v):
            F=polynomial_ast(v);prev=polynomial_ast(v,['-','n',1]);rhs=['*',den,['pow','n',power]]
            return polynomial_theorem(['-',F,prev],rhs,b.remaining())
        flawed=num.copy();flawed[1]+=1
        ref=conjecture(flawed);result=conjecture(num)
        if ref['status']!='REFUTED' or result['status']!='PROVED':return {'status':'UNKNOWN','challenge':ref,'candidate':result}
        cert=result['certificate'];check=verify_polynomial_theorem(cert,b.remaining())
        if check['status']!='VERIFIED' or num[0]!=0:return {'status':'UNKNOWN','reason':'induction replay failed'}
        return {'status':'PROVED','kind':'power-sum-induction','power':power,'numerator_coefficients_ascending':num,'denominator':den,'base_case':0,'recurrence_certificate':cert,'verification':check,'refuted_candidate':ref}
    except (BudgetExceeded,RecursionError) as e:return {'status':'UNKNOWN','reason':str(e)}


def theorem_harvest(start=0, rounds=12, directory=None, limits=Limits()):
    """Extensible staged research loop, no fixed maximum degree. Bounded per run.
    Learns closed forms via interpolation; challenges a perturbed candidate;
    stores only replay-verified universal identities or exact counterexamples.
    """
    integer(start,'start',0);integer(rounds,'rounds',1);b=WorkBudget(limits);out=[]
    root=Path(directory) if directory else None
    if root:root.mkdir(parents=True,exist_ok=True)
    for p in range(start,start+rounds):
        try:b.tick((p+2)**2)
        except BudgetExceeded:break
        r=discover_summation(p,b.remaining());out.append(r)
        if r['status']!='PROVED':break
        if root:
            # Persist all evidence, never treat an unverified hypothesis as a theorem.
            key=digest(r);path=root/(key+'.json');data=json_bytes(r)
            try:
                with path.open('xb') as f:f.write(data)
            except FileExistsError:
                if path.read_bytes()!=data:raise ValueError('memory collision or corruption')
    return {'status':'COMPLETE' if len(out)==rounds and all(r['status']=='PROVED' for r in out) else 'PARTIAL','next_power':start+sum(r['status']=='PROVED' for r in out),'records':out}

# ### EQUATIONS: all counts are arbitrary precision; native layer hash equals
# SHA256 of canonical JSON rows. The Python reference verifier independently
# recomputes every layer before authorizing a native decision.
NATIVE_CPP_SOURCE = r'''
// CornfieldLabs LLC | Omega Infinity 2.0 | native exact arithmetic kernel
// Boost.Multiprecision arbitrary precision; OpenSSL SHA256 layer certificates.
#include <boost/multiprecision/cpp_int.hpp>
#include <openssl/sha.h>
#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
#include <sstream>
#include <iomanip>
#include <stdexcept>
#include <chrono>
using Z=boost::multiprecision::cpp_int;
using Vec=std::vector<Z>;
using State=std::pair<Z,std::vector<Vec>>;
using Layer=std::map<State,Z>;
using Clock=std::chrono::steady_clock;
const int V[10][4]={{0,0,0,0},{0,0,0,0},{1,0,0,0},{0,1,0,0},{2,0,0,0},{0,0,1,0},{1,1,0,0},{0,0,0,1},{3,0,0,0},{0,2,0,0}};
struct Budget { size_t states,work,parents,steps=0,records=0; double seconds; Clock::time_point start=Clock::now();
 void tick(size_t n=1){steps+=n;if(steps>work||std::chrono::duration<double>(Clock::now()-start).count()>seconds)throw std::runtime_error("budget");}
 void space(size_t n){if(n>states)throw std::runtime_error("state budget");}
};
Z ipow(Z a,unsigned long n){Z b=1;while(n){if(n&1)b*=a;n>>=1;if(n)a*=a;}return b;}
Z raw(const Vec&v){return ipow(2,v[0].convert_to<unsigned long>())*ipow(3,v[1].convert_to<unsigned long>())*ipow(5,v[2].convert_to<unsigned long>())*ipow(7,v[3].convert_to<unsigned long>());}
Z canon(const Vec&v){Z r=v[0];return (r>=0?ipow(2,r.convert_to<unsigned long>()):ipow(5,(-r).convert_to<unsigned long>()))*ipow(3,v[1].convert_to<unsigned long>())*ipow(7,v[2].convert_to<unsigned long>());}
std::pair<Z,unsigned long> tail(Z a){unsigned long k=0;while(a>=10){auto s=a.str();Z b=1;for(char c:s)if(c>'1')b*=c-'0';a=b;++k;}return {a,k};}
struct Constraint {int mode;std::vector<int> scope;Vec target;Z mod;Vec zero()const{if(mode==4)return {1%mod};return Vec(mode==1||mode==2?3:4,0);}
 Vec add(Vec q,int d)const{if(mode==4){q[0]=q[0]*std::max(1,d)%mod;return q;}if(mode==1||mode==2){q[0]+=V[d][0]-V[d][2];q[1]+=V[d][1];q[2]+=V[d][3];}else for(int i=0;i<4;i++)q[i]+=V[d][i];return q;}
 bool accepts(const Vec&q)const{if(mode==0||mode==1)return q==target;if(mode==6)return *std::min_element(q.begin(),q.end())>=target[0];Z x;if(mode==4)x=q[0];else if(mode==2)x=tail(canon(q)).first;else if(mode==3)x=raw(q);else if(mode==5)x=tail(raw(q)).second;else throw std::runtime_error("mode");return std::find(target.begin(),target.end(),x)!=target.end();}
};
std::string rowjson(const State&s,const Z&w){std::ostringstream o;o<<'['<<s.first<<",[";bool a=true;for(auto&q:s.second){if(!a)o<<',';a=false;o<<'[';bool b=true;for(auto&x:q){if(!b)o<<',';b=false;o<<x;}o<<']';}o<<"],"<<w<<"]\n";return o.str();}
void report(const Layer&d){SHA256_CTX c;SHA256_Init(&c);Z sum=0;for(auto&[q,w]:d){auto row=rowjson(q,w);SHA256_Update(&c,row.data(),row.size());sum+=w;}unsigned char hash[32];SHA256_Final(hash,&c);std::ostringstream h;for(auto x:hash)h<<std::hex<<std::setw(2)<<std::setfill('0')<<(int)x;std::cout<<"L "<<d.size()<<' '<<sum<<' '<<h.str()<<'\n';}
void solve(){int n,nc,ncl;Budget b;std::cin>>n>>nc>>ncl>>b.states>>b.work>>b.parents>>b.seconds;std::vector<int> order(n),pos(n);for(int k=0;k<n;k++){std::cin>>order[k];pos[order[k]]=k;}std::vector<std::vector<int>> ds(n);for(auto&d:ds){int t;std::cin>>t;d.resize(t);for(auto&x:d)std::cin>>x;}
 std::vector<Z> closing(n,0);std::vector<std::vector<Z>> hits(n,std::vector<Z>(10,0));bool impossible=false;
 for(int j=0;j<ncl;j++){int t;std::cin>>t;if(!t)impossible=true;int end=-1;Z bit=Z(1)<<j;while(t--){int i,k;std::cin>>i>>k;end=std::max(end,pos[i]);while(k--){int d;std::cin>>d;hits[i][d]|=bit;}}if(end>=0)closing[end]|=bit;}
 std::vector<Constraint> cs(nc);std::vector<Vec> zs;std::vector<std::vector<int>> active(n),ends(n);
 for(int j=0;j<nc;j++){auto&c=cs[j];int t,k;std::cin>>c.mode>>c.mod>>t;c.target.resize(t);for(auto&x:c.target)std::cin>>x;std::cin>>k;int end=-1;while(k--){int i;std::cin>>i;c.scope.push_back(i);active[i].push_back(j);end=std::max(end,pos[i]);}zs.push_back(c.zero());if(end>=0)ends[end].push_back(j);else if(!c.accepts(zs.back()))impossible=true;}
 if(!std::cin)throw std::runtime_error("input format");Layer layer;if(!impossible)layer[{0,zs}]=1;b.space(layer.size());report(layer);
 std::vector<std::map<State,std::pair<State,int>>> parents;
 for(int k=0;k<n;k++){int i=order[k];Layer next;std::map<State,std::pair<State,int>> par;
  for(auto&[q,w]:layer)for(int d:ds[i]){b.tick();Z mask=q.first|hits[i][d];if((mask&closing[k])!=closing[k])continue;mask ^= closing[k];auto qs=q.second;for(int j:active[i])qs[j]=cs[j].add(qs[j],d);bool ok=true;for(int j:ends[k])if(!cs[j].accepts(qs[j])){ok=false;break;}if(!ok)continue;for(int j:ends[k])qs[j]=zs[j];State t={mask,qs};auto [it,fresh]=next.try_emplace(t,0);it->second+=w;if(fresh){par.emplace(t,std::make_pair(q,d));if(++b.records>b.parents)throw std::runtime_error("parent budget");b.space(next.size());}}
  layer=std::move(next);parents.push_back(std::move(par));report(layer);b.tick(0);}
 Z count=0;for(auto&[q,w]:layer)count+=w;std::cout<<"C "<<count<<' '<<b.steps<<'\n';if(count!=0){auto state=layer.begin()->first;std::vector<int>w(n);for(int k=n-1;k>=0;k--){auto p=parents[k].at(state);w[order[k]]=p.second;state=p.first;}std::cout<<"W";for(int d:w)std::cout<<' '<<d;std::cout<<'\n';}}
void convolve(){int dim,na,nb;Budget b;std::cin>>dim>>na>>nb>>b.states>>b.work>>b.parents>>b.seconds;std::vector<std::pair<Vec,Z>> a(na),c(nb);for(auto*arr:{&a,&c})for(auto&[v,w]:*arr){v.resize(dim);for(auto&x:v)std::cin>>x;std::cin>>w;}if(!std::cin)throw std::runtime_error("input");std::map<Vec,Z> result;for(auto&[x,w]:a)for(auto&[y,v]:c){b.tick();Vec z=x;for(int j=0;j<dim;j++)z[j]+=y[j];result[z]+=w*v;b.space(result.size());}for(auto&[q,w]:result){for(auto&x:q)std::cout<<x<<' ';std::cout<<w<<'\n';}}
void transport(){int n;std::cin>>n;while(n--){Vec q(3);for(auto&x:q)std::cin>>x;Z v=canon(q);Vec out(4,0);for(char x:v.str())for(int j=0;j<4;j++)out[j]+=V[x-'0'][j];for(int j=0;j<4;j++)std::cout<<out[j]<<(j==3?'\n':' ');}if(!std::cin)throw std::runtime_error("input");}
int main(){try{std::string mode;std::cin>>mode;if(mode=="solve")solve();else if(mode=="convolve")convolve();else if(mode=="transport")transport();else throw std::runtime_error("unknown mode");return 0;}catch(std::exception&e){std::cerr<<e.what()<<'\n';return 2;}}
'''
NATIVE_MODES=('raw','canonical','terminal','product','product_mod','persistence','reserve')

def build_native_full(directory='omega_native_full'):
    root=Path(directory).resolve();root.mkdir(parents=True,exist_ok=True)
    source=root/'omega_full.cpp';exe=root/'omega_full';source.write_text(NATIVE_CPP_SOURCE)
    compiler=shutil.which('g++') or shutil.which('clang++')
    if not compiler:return {'status':'UNAVAILABLE','reason':'C++ compiler absent'}
    try:
        r=subprocess.run([compiler,'-O3','-std=c++17','-Wno-deprecated-declarations',str(source),'-lcrypto','-o',str(exe)],capture_output=True,text=True,timeout=90)
        if r.returncode:return {'status':'UNAVAILABLE','reason':r.stderr[-3000:]}
        return {'status':'BUILT','executable':str(exe),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'executable_sha256':hashlib.sha256(exe.read_bytes()).hexdigest()}
    except (OSError,subprocess.SubprocessError) as e:return {'status':'UNAVAILABLE','reason':str(e)}


def _native_call(exe,data,seconds):
    if seconds<=0:raise BudgetExceeded('native time budget')
    try:r=subprocess.run([str(Path(exe).resolve())],input=data,text=True,capture_output=True,timeout=seconds)
    except subprocess.TimeoutExpired:raise BudgetExceeded('native timeout')
    if r.returncode:raise BudgetExceeded('native failure: '+r.stderr.strip()[:1000])
    return r.stdout


def native_full_solve(spec,exe,limits=Limits(),order=None):
    s=normalize(spec);n=len(s['domains']);order=choose_order(s) if order is None else validate_order(order,n)
    start=time.monotonic();rows=['solve',f"{n} {len(s['constraints'])} {len(s['clauses'])} {limits.max_states} {limits.max_transitions} {limits.max_parent_records} {limits.seconds}", ' '.join(map(str,order))]
    for ds in s['domains']:rows.append(' '.join(map(str,[len(ds),*ds])))
    for cl in s['clauses']:
        row=[len(cl)]
        for i,a in cl:row.extend([i,len(a),*a])
        rows.append(' '.join(map(str,row)))
    for c in s['constraints']:
        t=c['target'];t=t if isinstance(t,list) else [t];sc=c['scope'];rows.append(' '.join(map(str,[NATIVE_MODES.index(c['mode']),c.get('modulus',1),len(t),*t,len(sc),*sc])))
    try:
        out=_native_call(exe,'\n'.join(rows)+'\n',limits.seconds);native_seconds=time.monotonic()-start
        hashes=[];sizes=[];masses=[];count=None;witness=None;tr=0
        for line in out.splitlines():
            t=line.split()
            if t[0]=='L' and len(t)==4:sizes.append(int(t[1]));masses.append(int(t[2]));hashes.append(t[3])
            elif t[0]=='C' and len(t)==3 and count is None:count,tr=map(int,t[1:])
            elif t[0]=='W' and witness is None:witness=list(map(int,t[1:]))
            else:raise ValueError('invalid native output')
        if count is None:raise ValueError('missing result')
        cert={'version':VERSION,'problem_hash':digest(s),'order':order,'layer_hashes':hashes,'layer_sizes':sizes,'layer_masses':masses,'count':count,'witness':witness}
        check=verify_certificate(s,cert,limits)
        if check['status']!='VERIFIED':return {'status':'UNKNOWN','reason':str(check)}
        return {'status':check['decision'],'count':count,'witness':witness,'certificate':cert,'verification':check,'metrics':{'native_seconds':native_seconds,'total_seconds':time.monotonic()-start,'transitions':tr,'peak_states':max(sizes)}}
    except (BudgetExceeded,OSError,ValueError,IndexError) as e:return {'status':'UNKNOWN','reason':str(e)}


def native_sparse_multiply(a,b,exe,limits=Limits(),verify=True):
    if not a or not b:return {}
    dim=len(next(iter(a)))
    if any(len(q)!=dim or type(w)is not int or w<=0 or any(type(x)is not int for x in q) for D in (a,b) for q,w in D.items()):raise ValueError('invalid sparse polynomial')
    rows=['convolve',f'{dim} {len(a)} {len(b)} {limits.max_states} {limits.max_transitions} {limits.max_parent_records} {limits.seconds}']
    for D in (a,b):rows.extend(' '.join(map(str,[*q,w])) for q,w in D.items())
    out=_native_call(exe,'\n'.join(rows)+'\n',limits.seconds);result={}
    for line in out.splitlines():
        row=list(map(int,line.split()));q=tuple(row[:-1]);w=row[-1]
        if len(q)!=dim or q in result or w<=0:raise ValueError('bad native coefficient')
        result[q]=w
    if verify and result!=sparse_multiply(a,b,WorkBudget(limits)):raise ValueError('native convolution replay mismatch')
    return result


def native_transport_batch(qs,exe,limits=Limits()):
    qs=list(qs);b=WorkBudget(limits);b.space(len(qs))
    if any(len(q)!=3 or any(type(x)is not int for x in q) or min(q[1:])<0 for q in qs):raise ValueError('invalid canonical coordinates')
    if any(sum(map(abs,q))>limits.max_transitions for q in qs):raise BudgetExceeded('native exponent size')
    rows=['transport',str(len(qs))]+[' '.join(map(str,q)) for q in qs]
    out=_native_call(exe,'\n'.join(rows)+'\n',limits.seconds);result=[tuple(map(int,line.split())) for line in out.splitlines()]
    if len(result)!=len(qs):raise ValueError('native transport length')
    for q,v in zip(qs,result):
        b.tick();x=canonical_value(q);p=1
        while x:x,d=divmod(x,10);p*=max(1,d)
        if len(v)!=4 or any(y<0 for y in v) or raw_value(v)!=p:raise ValueError('native transport mismatch')
    return result

# A separate exact checker for the power-sum statement, not merely the identity.
def verify_summation(record,limits=Limits()):
    try:
        p=integer(record['power'],'power',0);c=record['numerator_coefficients_ascending'];d=integer(record['denominator'],'denominator',1)
        if not isinstance(c,list) or not c or any(type(x)is not int for x in c) or c[0]!=0:raise ValueError('base case')
        expected_lhs=['-',polynomial_ast(c),polynomial_ast(c,['-','n',1])];expected_rhs=['*',d,['pow','n',p]];cert=record['recurrence_certificate']
        if cert['lhs']!=expected_lhs or cert['rhs']!=expected_rhs:raise ValueError('induction statement binding')
        return verify_polynomial_theorem(cert,limits)
    except (ValueError,KeyError,TypeError,IndexError) as e:return {'status':'REJECTED','reason':str(e)}


# ### EQUATIONS: I(F(x))-I(x)=0. Write I=sum_a c_a x^a; coefficient
# discovery is a homogeneous linear system over Q, formed on a complete
# polynomial identity grid. No assumption about sample extrapolation is made.
def _monomials(dim,degree):
    def rec(k,left):
        if k==1:yield (left,);return
        for j in range(left+1):
            for t in rec(k-1,left-j):yield (j,)+t
    for total in range(1,degree+1):yield from rec(dim,total)


def _nullspace(rows,width,b):
    piv={}
    for row in rows:
        a=list(map(Fraction,row))
        for j,v in sorted(piv.items()):
            if a[j]:
                t=a[j];b.tick(width);a=[x-t*y for x,y in zip(a,v)]
        p=next((i for i,x in enumerate(a) if x),None)
        if p is None:continue
        t=a[p];a=[x/t for x in a];piv[p]=a;b.space(len(piv)*width)
        if len(piv)==width:break
    out=[]
    for free in range(width):
        if free in piv:continue
        a=[Fraction(0)]*width;a[free]=1
        for j,v in sorted(piv.items(),reverse=True):a[j]=-sum(v[k]*a[k] for k in range(j+1,width))
        den=lcm(*(x.denominator for x in a));out.append([int(x*den) for x in a])
    return out,len(piv)


def _invariant_expression(terms,substitutions):
    out=0
    for term in terms:
        powers,coef=term;v=coef
        for x,p in zip(substitutions,powers):
            if p:v=['*',v,['pow',x,p]]
        out=['+',out,v]
    return out


def discover_polynomial_invariants(variables,mapping,degree=2,limits=Limits(),native_exe=None):
    """Find a basis of all nonconstant polynomial invariants up to total degree.
    Supports arbitrary integer polynomial maps, including nonlinear maps.
    """
    b=WorkBudget(limits)
    try:
        integer(degree,'degree',1)
        if not isinstance(variables,list) or not variables or len(variables)!=len(set(variables)) or any(not isinstance(v,str) or not v.isidentifier() for v in variables) or len(mapping)!=len(variables):raise ValueError('map schema')
        n=len(variables);b.space(comb(n+degree,degree)-1);mon=list(_monomials(n,degree));width=len(mon);md=[_poly_degree(x,b) for x in mapping]
        if any(set(d)-set(variables) for d in md):raise ValueError('unbound map variable')
        bounds=[degree*max(1,max(d.get(v,0) for d in md)) for v in variables];grid=prod(x+1 for x in bounds);b.space(grid)
        def rows():
            for point in product(*(range(d+1) for d in bounds)):
                env=dict(zip(variables,point));new=[_poly_eval(x,env,b) for x in mapping];b.tick(width*n)
                yield [prod(x**a for x,a in zip(new,m))-prod(x**a for x,a in zip(point,m)) for m in mon]
        basis,rank=(native_rational_nullspace(rows(),width,native_exe,b.remaining()) if native_exe else _nullspace(rows(),width,b));records=[]
        for vec in basis:
            terms=[[list(m),v] for m,v in zip(mon,vec) if v];lhs=_invariant_expression(terms,mapping);rhs=_invariant_expression(terms,variables)
            r=polynomial_theorem(lhs,rhs,b.remaining())
            if r['status']!='PROVED':raise BudgetExceeded('invariant proof incomplete')
            cert=r['certificate'];check=verify_polynomial_theorem(cert,b.remaining())
            if check['status']!='VERIFIED':raise BudgetExceeded('invariant replay incomplete')
            records.append({'variables':variables,'mapping':mapping,'terms':terms,'certificate':cert,'verification':check})
        return {'status':'COMPLETE','degree':degree,'monomials':width,'rank':rank,'grid_points':grid,'invariants':records,'work':b.work}
    except (BudgetExceeded,RecursionError) as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError) as e:return {'status':'REJECTED','reason':str(e)}


def verify_invariant(record,limits=Limits()):
    try:
        vs=record['variables'];mapping=record['mapping'];terms=record['terms'];cert=record['certificate']
        if not vs or len(vs)!=len(mapping) or not terms or any(len(p)!=len(vs) or any(type(x)is not int or x<0 for x in p) or sum(p)==0 or type(c)is not int or not c for p,c in terms):raise ValueError('invariant schema')
        if cert['lhs']!=_invariant_expression(terms,mapping) or cert['rhs']!=_invariant_expression(terms,vs):raise ValueError('invariant statement mismatch')
        return verify_polynomial_theorem(cert,limits)
    except (ValueError,TypeError,KeyError,IndexError) as e:return {'status':'REJECTED','reason':str(e)}


def verify_rup_indexed(text,proof,limits=Limits()):
    """Independent occurrence-indexed unit propagation. No producer graph used."""
    b=WorkBudget(limits)
    try:
        n,db=dimacs_clauses(text);occ=defaultdict(list);units=[];empty=False
        def index(row,i):
            nonlocal empty
            for lit in row:occ[lit].append(i)
            if len(row)==1:units.append(row[0])
            if not row:empty=True
        for i,c in enumerate(db):index(c,i);b.tick()
        def conflict(A):
            if empty:return True
            queue=list(A)+units;seen=set();falsified=Counter();i=0
            while i<len(queue):
                x=queue[i];i+=1;b.tick()
                if -x in seen:return True
                if x in seen:continue
                seen.add(x)
                for j in occ.get(-x,()):
                    b.tick();row=db[j];falsified[j]+=1;left=len(row)-falsified[j]
                    if left==0:return True
                    if left==1:
                        for lit in row:
                            if -lit not in seen:queue.append(lit);break
            return False
        last=None;steps=0
        for line in proof.splitlines():
            if not line.strip():continue
            row=list(map(int,line.split()))
            if not row or row[-1]!=0 or any(x==0 or abs(x)>n for x in row[:-1]):raise ValueError('invalid proof line')
            c=tuple(dict.fromkeys(row[:-1]))
            if not conflict([-x for x in c]):raise ValueError('non-RUP addition')
            index(c,len(db));db.append(c);last=c;steps+=1;b.node()
        if last!=():raise ValueError('no final empty clause')
        return {'status':'VERIFIED','additions':steps,'work':b.work}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,TypeError,IndexError) as e:return {'status':'REJECTED','reason':str(e)}

def extension_selftest(native_dir='omega_native_full'):
    import copy
    rng=random.Random(20261211);lim=Limits(max_states=100000,max_transitions=12000000,seconds=30);cases=[]
    # Force SAT and UNSAT for every mode; include neutral digits, overlapping
    # arithmetic scopes, arbitrary moduli, empty scopes and non-binary domains.
    for mode in NATIVE_MODES:
        a={'raw':[1,0,0,0],'canonical':[1,0,0],'terminal':[2],'product':2,'product_mod':[2],'persistence':[0],'reserve':0}[mode]
        z={'raw':[99,0,0,0],'canonical':[99,0,0],'terminal':[7],'product':11,'product_mod':[7],'persistence':[99],'reserve':9}[mode]
        for t in (a,z):
            c={'mode':mode,'target':t,'scope':[0,1]}
            if mode=='product_mod':c['modulus']=2**80+7
            cases.append({'domains':[[0,1,2],[0,1,2]],'constraints':[c],'clauses':[[[0,[1,2]],[1,[2]]]]})
    for _ in range(100):
        n=rng.randrange(0,6);ds=[sorted(rng.sample(range(10),rng.randrange(1,4))) for _ in range(n)];cl=[];cs=[]
        for j in range(rng.randrange(4)):
            sc=rng.sample(range(n),rng.randrange(n+1));cl.append([[i,[rng.choice(ds[i])]] for i in sc])
        for j in range(rng.randrange(4)):
            sc=sorted(rng.sample(range(n),rng.randrange(n+1)));x=prod(max(1,rng.choice(ds[i])) for i in sc);v=list(factor_target(x));m=rng.choice(NATIVE_MODES);t={'raw':v,'canonical':list(canonical(v)),'terminal':[verifier_tail(x)[0]],'product':x,'product_mod':[x%13],'persistence':[verifier_tail(x)[1]],'reserve':rng.randrange(3)}[m];c={'mode':m,'scope':sc,'target':t}
            if m=='product_mod':c['modulus']=13
            cs.append(c)
        cases.append({'domains':ds,'clauses':cl,'constraints':cs})
    native=build_native_full(native_dir);print('NATIVE BUILD',json.dumps(native),flush=True);assert native['status']=='BUILT',native;exe=native['executable'];sat=unsat=0
    for s in cases:
        count=exhaustive_count(s);r=native_full_solve(s,exe,lim);assert r.get('count')==count,(s,r);assert r['verification']['status']=='VERIFIED'
        e=arithmetic_to_drat(s,lim);assert e.get('count')==count,(s,e)
        if count:
            sat+=1;assert e['status']=='SAT' and e['proof'] is None
        else:
            unsat+=1;assert e['status']=='UNSAT' and e['verification']['status']=='VERIFIED'
            t=copy.deepcopy(e['bundle']);t['cnf']+='c tamper\n';assert verify_arithmetic_drat(s,t,lim)['status']=='REJECTED'
            t=copy.deepcopy(e['bundle']);t['proof']='';assert verify_arithmetic_drat(s,t,lim)['status']=='REJECTED'
    print('PASS native + CNF arithmetic conversion vs exhaustive counts',len(cases),'SAT',sat,'UNSAT',unsat,flush=True)
    q=native_full_solve({'domains':[[0,1]]*130},exe,lim);assert q['count']==2**130
    qbad=copy.deepcopy(q['certificate']);qbad['count']+=1;assert verify_certificate({'domains':[[0,1]]*130},qbad,lim)['status']=='REJECTED'
    print('PASS arbitrary precision model count 2^130 and certificate corruption',flush=True)
    for _ in range(80):
        A=Counter();B=Counter()
        for D in (A,B):
            for j in range(rng.randrange(1,8)):D[tuple(rng.randrange(-4,5) for _ in range(3))]+=rng.randrange(1,2**90)
        native_sparse_multiply(A,B,exe,lim)
    qs=[(rng.randrange(-40,50),rng.randrange(30),rng.randrange(20)) for _ in range(300)];native_transport_batch(qs,exe,lim)
    print('PASS 80 sparse convolutions with >64-bit coefficients and 300 nonlinear transports',flush=True)
    assert native_full_solve({'domains':[[2,8]]*4},exe,Limits(max_transitions=0))['status']=='UNKNOWN'
    assert arithmetic_to_drat({'domains':[[2,8]]*4},Limits(max_transitions=0))['status']=='UNKNOWN'
    h=theorem_harvest(0,15,limits=lim);assert h['status']=='COMPLETE',h
    for rec in h['records']:
        assert verify_summation(rec,lim)['status']=='VERIFIED';bad=copy.deepcopy(rec);bad['denominator']+=1;assert verify_summation(bad,lim)['status']=='REJECTED'
    t=polynomial_theorem(['pow',['+','x','y'],2],['+',['+',['pow','x',2],['*',2,['*','x','y']]],['pow','y',2]],lim);assert t['status']=='PROVED';assert verify_polynomial_theorem(t['certificate'],lim)['status']=='VERIFIED'
    assert polynomial_theorem(['pow',['+','x','y'],2],['+',['pow','x',2],['pow','y',2]],lim)['status']=='REFUTED'
    print('PASS 15 synthesized power-sum proofs, 15 exact counterexamples, 15 statement tamper checks, multivariate identity',flush=True)
    maps=[(['y',['-',0,'x']],2),([['+','x',['pow','y',2]],'y'],3),([['+','x','y'],['+','y',1]],2)]
    total=0
    for mapping,deg in maps:
        rr=discover_polynomial_invariants(['x','y'],mapping,deg,lim);assert rr['status']=='COMPLETE' and rr['invariants'],rr
        for rec in rr['invariants']:
            assert verify_invariant(rec,lim)['status']=='VERIFIED';bad=copy.deepcopy(rec);bad['terms'][0][1]+=1;assert verify_invariant(bad,lim)['status']=='REJECTED';total+=1
    print('PASS polynomial invariant synthesis, 3 maps including nonlinear, verified invariants',total,flush=True)
    print('EXTENSION SELFTEST PASS',flush=True)


def extension_main():
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    modes={'extension-selftest','native-full','native-solve','native-advanced-solve','arithmetic-drat','verify-arithmetic-drat','theorem','verify-theorem','theorem-harvest','invariant-forge','verify-invariant'}
    if len(sys.argv)<2 or sys.argv[1] not in modes:return infinity_main()
    p=argparse.ArgumentParser(description='OMEGA ∞ 2.0 native, discovery and proof transport');p.add_argument('mode',choices=sorted(modes));p.add_argument('file',nargs='?');p.add_argument('--output');p.add_argument('--certificate');p.add_argument('--native-dir',default='omega_native_full');p.add_argument('--exe');p.add_argument('--memory');p.add_argument('--start',type=int,default=0);p.add_argument('--rounds',type=int,default=12);p.add_argument('--seconds',type=float,default=30);p.add_argument('--max-states',type=int,default=200000);p.add_argument('--max-transitions',type=int,default=5000000);p.add_argument('--max-parent-records',type=int,default=1000000);a=p.parse_args();lim=Limits(a.max_states,a.max_transitions,a.max_parent_records,a.seconds)
    if a.mode=='extension-selftest':return extension_selftest(a.native_dir)
    if a.mode=='native-full':r=build_native_full(a.native_dir)
    elif a.mode=='theorem-harvest':r=theorem_harvest(a.start,a.rounds,a.memory,lim)
    else:
        if not a.file:p.error('JSON file required')
        s=json.loads(Path(a.file).read_text())
        if a.mode in ('native-solve','native-advanced-solve'):
            if not a.exe:
                b=build_native_full(a.native_dir)
                if b['status']!='BUILT':print(json.dumps(b));return
                a.exe=b['executable']
            r=native_full_solve(s,a.exe,lim) if a.mode=='native-solve' else advanced_solve(s,lim,native_exe=a.exe)
        elif a.mode=='arithmetic-drat':r=arithmetic_to_drat(s,lim)
        elif a.mode=='verify-arithmetic-drat':
            b=json.loads(Path(a.certificate).read_text());r=verify_arithmetic_drat(s,b.get('bundle',b),lim)
        elif a.mode=='theorem':
            r=polynomial_theorem(s['lhs'],s['rhs'],lim)
            if r['status']=='PROVED':
                r['verification']=verify_polynomial_theorem(r['certificate'],lim)
                if r['verification']['status']!='VERIFIED':r={'status':'UNKNOWN','reason':'independent proof failed'}
        elif a.mode=='invariant-forge':r=discover_polynomial_invariants(s['variables'],s['mapping'],s.get('degree',2),lim)
        elif a.mode=='verify-invariant':r=verify_invariant(s,lim)
        elif a.mode=='verify-theorem':r=verify_summation(s,lim) if s.get('kind')=='power-sum-induction' else verify_polynomial_theorem(s.get('certificate',s),lim)
    text=json.dumps(r,indent=2,sort_keys=True)+'\n'
    if a.output:
        path=Path(a.output);path.write_text(text)
        if a.mode=='arithmetic-drat':
            b=r.get('bundle',r)
            if 'cnf' in b:path.with_suffix('.cnf').write_text(b['cnf'])
            if r['status']=='UNSAT':path.with_suffix('.drat').write_text(b['proof'])
    else:print(text,end='')


# ==========================================================================
# OMEGA INFINITY 3.0 | historical research and independent validation bridge
# All prior APIs remain available. The new research layer is descriptive;
# statistical patterns must never authorize SAT/UNSAT conclusions.
# ==========================================================================
from math import log, log10, exp, sqrt, pi, e, floor, cos
from fractions import Fraction
from itertools import combinations

RELEASE_VERSION = 'omega-infinity-3.0'
HIST_STEPS = ((0,0,2),(1,0,1),(0,1,1),(2,0,1),(-1,0,1),(1,1,1),(3,0,1),(0,2,1))

def historical_populations(lengths, limits=Limits(3_000_000,100_000_000,3_000_000,120)):
    """Runs I-IV: P=z+R. Padded strings include zero, with terminal 1.
    Exact two-dimensional coefficient construction; only requested layers materialized.
    Counts are exact; all probabilities in reports are rounded.
    """
    lengths=sorted(set(lengths)); b=WorkBudget(limits)
    if not lengths or any(type(L) is not int or L<0 for L in lengths):raise ValueError('lengths')
    b.space(sum(state_bound(L) for L in lengths));D={L:Counter() for L in lengths};dp={(0,0):1}
    for n in range(max(lengths)+1):
        for L in lengths:
            if L<n:continue
            d=L-n;f=comb(L,d)
            for (r,a),w in dp.items():b.tick();D[L][r,a,d]=w*f
        if n<max(lengths):
            N=Counter()
            for (r,a),w in dp.items():
                for x,y,k in HIST_STEPS:b.tick();N[r+x,a+y]+=k*w
            dp=N;b.space(len(dp))
    for L,P in D.items():
        if sum(P.values())!=10**L or len(P)!=state_bound(L):raise ArithmeticError('population identity failed')
    return D

def historical_raw_population(L,limits=Limits()):
    """Raw four-coordinate population: required for exact low persistence and valuations."""
    b=WorkBudget(limits);D=Counter({(0,0,0,0):1});steps=Counter(V)
    for _ in range(L):
        N=Counter()
        for q,w in D.items():
            for t,k in steps.items():b.tick();N[tuple(a+c for a,c in zip(q,t))]+=k*w
            b.space(len(N))
        D=N
    assert len(D)==state_bound(L,False) and sum(D.values())==10**L
    return D

@lru_cache(maxsize=300000)
def _historical_root(n):
    if n<10:return n
    return _historical_root(digit_product(n))

def historical_terminal(D, positive_only=True):
    B=Counter()
    for q,w in D.items():
        v=canonical_value(q);B[_historical_root(digit_product(v))]+=w
    if positive_only:B[1]-=1
    return dict(sorted(B.items()))

def historical_persistence(D,L):
    """Exact high-persistence mass (>=3); canonicalization can change depths 1/2.
    Maxima >=3 and their shortest representative are exact; zero and one-digit inputs excluded.
    """
    H=Counter();records=[];best=2
    for q,w in D.items():
        v=canonical_value(q)
        if v<10:continue
        k=len(trajectory(v)) # one input-to-product step plus tail
        if k<3:continue
        H[k]+=w
        if k>best:best=k;records=[]
        if k==best:records.append((minimum_digits(q),q))
    if not records:return {'status':'NO_DEPTH_GE_3','high_depth_counts':dict(H)}
    cost,q=min(records);s=inverse_witness(q);ch=trajectory(int(s))
    assert len(ch)-1==best and len(s)<=L
    return {'max_persistence':best,'minimum_digits':cost,'coordinates':q,'witness':s,'terminal':ch[-1],'high_depth_counts':dict(H),'max_state_count':len(records),'lengths':[len(str(x)) for x in ch]}

def hex_minimum(residue,a,b,c,d,f):
    """Run III: minimal hexadecimal digits for 2^residue 3^a 5^b 7^c 11^d 13^f.
    Match 3 with 5 via 15; use 9 for pairs of remaining 3; spare capacity from 14,10,12.
    A single pure-two digit repairs any missing residue modulo 4.
    """
    if not 0<=residue<4 or min(a,b,c,d,f)<0:raise ValueError('hex coordinates')
    h=max(a-b,0);m0=b+c+d+f+(h+1)//2
    K=c+max(b-a,0)+2*(h%2)
    return m0+int(residue>K)

def hex_count(L):
    return sum(c*comb(L-i+5,5) for i,c in enumerate((1,9,6,-1,-5,2)) if L>=i)

def historical_base_audit(B,L,limits=Limits()):
    r=base_geometry(B,L,limits)
    if B==10:assert r['counts']==[state_bound(i) for i in range(L+1)]
    if B==16:assert r['counts']==[hex_count(i) for i in range(L+1)]
    return r

def historical_moments():
    """Run II/V: exact mean/covariance/determinant; derived from generators, not copied constants."""
    A=[canonical(v) for v in V];mu=[Fraction(sum(v[i] for v in A),10) for i in range(3)]
    S=[[sum((v[i]-mu[i])*(v[j]-mu[j]) for v in A)/10 for j in range(3)] for i in range(3)]
    det=sum(S[0][i]*(S[1][(i+1)%3]*S[2][(i+2)%3]-S[1][(i+2)%3]*S[2][(i+1)%3]) for i in range(3))
    return {'mean':[str(x) for x in mu],'covariance':[[str(x) for x in row] for row in S],'determinant':str(det),'collision_constant':1/((4*pi)**1.5*sqrt(float(det))),'entropy_constant_bits':.5*log2((2*pi*e)**3*float(det)),'canonical_log10_scale':sum(float(x)*log10(p) for x,p in zip(mu,(2,3,7))),'parity_chernoff_factor':str(sum(Fraction(1,2)**x[0] for x in A)/10)}

def historical_phase(q,m):
    r,b,d=q;return pow(2,r,m)*pow(3,b,m)*pow(7,d,m)%m

def historical_entropy(D):
    den=sum(D.values());return sum((w/den)*(log2(den)-log2(w)) for w in D.values() if w)

def historical_unit_tv(D,axis=0):
    den=sum(D.values());e=tuple(int(i==axis) for i in range(3));shift=lambda q:tuple(a+b for a,b in zip(q,e));prev=lambda q:tuple(a-b for a,b in zip(q,e));K=D.keys()|{shift(q) for q in D};return Fraction(sum(abs(D.get(q,0)-D.get(prev(q),0)) for q in K),2*den)

def historical_stage(D,moduli=(5,25,125,625,3125),limits=Limits(),native=None):
    """Runs V-VIII: exact pushforward, joint phases, entropy, leakage, reserve diagnostics.
    The phase for r<0 is virtual. Bad mass tracks invalid CRT suffixes separately.
    """
    budget=WorkBudget(limits);den=sum(D.values());N=Counter();raw_res=Counter();joints={m:Counter() for m in moduli};bad=Counter();leading=Counter();mins=0
    if den<=0 or any(w<=0 for w in D.values()):raise ValueError('bad population')
    for m in moduli:
        t=m
        while t>1 and t%5==0:t//=5
        if t!=1 or m<5:raise ValueError('power of five required')
    for q,w in D.items():
        budget.tick();v=canonical_value(q);z=exponents(v);t=canonical(z);N[t]+=w;raw_res[min(z)]+=w;mins+=w*min(z);leading[int(str(v)[0])]+=w
        for m in moduli:
            h=0;u=m
            while u>1:h+=1;u//=5
            joints[m][historical_phase(q,m),historical_phase(t,m)]+=w
            if q[0]<h:bad[m]+=w
        budget.space(len(N))
    assert sum(N.values())==den
    if native:
        # A separately compiled producer transports the same weighted population.
        assert native_weighted_transport(D,native,limits)==N
    stats={}
    for m,J in joints.items():
        M=m-m//5;rows=Counter();cols=Counter();rj=defaultdict(Counter)
        for (a,c),w in J.items():rows[a]+=w;cols[c]+=w;rj[a][c]+=w
        units=[x for x in range(1,m) if x%5];u=1/M
        # Rows of zero probability have no canonical conditional law. Use uniform rows and disclose.
        balance=Counter({c:(M-len(rows))/M**2 for c in units})
        for a,row in rj.items():
            for c,w in row.items():balance[c]+=w/rows[a]/M
        ein=Fraction(M*sum(w*w for w in rows.values())-den**2,den**2)
        eout=Fraction(M*sum(w*w for w in cols.values())-den**2,den**2)
        leakage=sqrt(M*sum((balance[c]-u)**2 for c in units));beta=.5*sum(abs(balance[c]-u) for c in units)
        din=.5*sum(abs(rows[c]/den-u) for c in units);dout=.5*sum(abs(cols[c]/den-u) for c in units)
        assert dout<=din+beta+1e-10 and beta<=din+dout+1e-10
        stats[str(m)]={'energy_in_exact':str(ein),'energy_out_exact':str(eout),'collision_deficit_bits':log2(1+float(ein)),'leakage':leakage,'balance_tv':beta,'input_tv':din,'output_tv':dout,'ineligible_count':bad[m],'zero_mass_rows':M-len(rows)}
    H=historical_entropy(D);Hn=historical_entropy(N)
    return N,{'states':len(D),'next_states':len(N),'population':den,'entropy_bits':H,'next_entropy_bits':Hn,'entropy_loss_bits':max(0,H-Hn),'collision_probability':str(Fraction(sum(w*w for w in D.values()),den**2)),'translation_defects':[str(historical_unit_tv(D,i)) for i in range(3)],'leading_digit_counts':dict(leading),'next_reserve_histogram':dict(raw_res),'next_mean_reserve':mins/den,'modular':stats}

def historical_transport_report(L,stages=6,moduli=(5,25,125,625,3125),limits=Limits(3_000_000,100_000_000,3_000_000,120),native=None):
    D=historical_populations([L],limits)[L];B=historical_terminal(D);out=[]
    for i in range(stages):
        D,stats=historical_stage(D,moduli,limits,native);out.append(dict(stats,stage=i+1))
    assert historical_terminal(D)==B
    return {'length':L,'positive_population':10**L-1,'terminal_counts':B,'even_lords_count':sum(B.get(j,0) for j in (2,6,8)),'stages':out,'semantics':'transport uses padded strings including 0; terminal removes 0'}

def historical_suffix_blocks(m,t):
    """Exact CRT suffix distribution for positive surplus >=m. Upper t digits."""
    if not 1<=m<=9 or not 0<=t<=m:raise ValueError('finite suffix range 1..9')
    M=5**m;A=Counter();step=2**m
    for j in range(M):
        if j%5:A[(step*j)//10**(m-t)]+=1
    assert sum(A.values())==M-M//5
    return A

def historical_regeneration_bound(m,energy,exception_probability=0.0,t=None):
    """Run VIII: rigorous Cauchy-Schwarz bound using EXACT event count under uniform CRT.
    This avoids assuming that a finite block is literally uniform. For m large, the
    analytic interval discrepancy gives a sublinear-deficit sufficient condition.
    """
    t=m//2 if t is None else t
    A=historical_suffix_blocks(m,t);bad=sum(w for v,w in A.items() if any(str(v).zfill(t).count(d)<max(1,t//20) for d in '2357'));den=sum(A.values())
    if energy<0 or not 0<=exception_probability<=1:raise ValueError('bad bound inputs')
    return {'uniform_bad_count':bad,'uniform_population':den,'failure_upper_bound':min(1,exception_probability+sqrt((1+energy)*bad/den)),'block_digits':t}

def historical_neighborhood(D,H=8,depth=1,modulus=25,limits=Limits()):
    """Run VIII: weighted local collision experiment, virtual phase with eligibility separate."""
    if H<1 or depth<0 or modulus<5:raise ValueError('neighborhood')
    budget=WorkBudget(limits);den=sum(D.values());M=modulus-modulus//5;ss=0;direct=Counter();memo={}
    def phase(q):
        if q not in memo:
            t=q
            for _ in range(depth):budget.tick();t=transport(t)
            memo[q]=historical_phase(t,modulus);budget.space(len(memo))
        return memo[q]
    for q,w in D.items():
        budget.tick(H);hist=Counter(phase((q[0]+j,q[1],q[2])) for j in range(H));ss+=w*sum(x*x for x in hist.values());direct[phase(q)]+=w
    win=Fraction(M*ss-den*H*H,den*H*H);energy=Fraction(M*sum(w*w for w in direct.values())-den*den,den*den);delta=historical_unit_tv(D)
    bound=sqrt(float(win))+sqrt(2*M)*(H-1)/2*float(delta)
    assert sqrt(float(energy))<=bound+1e-10
    return {'window_energy':str(win),'direct_energy':str(energy),'unit_tv':str(delta),'iid_reference':str(Fraction(M-1,H)),'sqrt_energy_upper_bound':bound}

def historical_modular_joint(L,q,limits=Limits()):
    """Run IV: exact joint terminal/input residue distribution. Small finite q only by budget."""
    if L<1 or q<2:raise ValueError('bad joint dimensions')
    b=WorkBudget(limits);D=Counter({((0,0,0),0):1})
    for i in range(L):
        N=Counter();w=pow(10,i,q)
        for (v,r),n in D.items():
            for d,x in enumerate(V):b.tick();N[tuple(a+c for a,c in zip(v,canonical(x))),(r+d*w)%q]+=n
            b.space(len(N))
        D=N
    J=Counter();rows=Counter();cols=Counter();den=10**L
    for (v,r),w in D.items():j=trajectory(canonical_value(v))[-1];J[j,r]+=w;rows[j]+=w;cols[r]+=w
    tv=Fraction(sum(abs(J[j,r]*den-rows[j]*cols[r]) for j in range(1,10) for r in range(q)),2*den**2)
    sieve_mass=sum(w for r,w in cols.items() if gcd(r,q)==1)
    return {'joint':[[j,r,w] for (j,r),w in sorted(J.items())],'independence_tv':str(tv),'sieved_terminal_counts':{j:sum(J[j,r] for r in range(q) if gcd(r,q)==1) for j in range(1,10)},'sieved_mass':sieve_mass,'fourier_bound':(q-1)/q*(.8+.2*cos(pi/q))**L if gcd(q,10)==1 else None}

def historical_gaussian(D,L):
    """Run V: Gaussian lattice approximation using exact covariance. Not a proof of limit."""
    if L<=0:raise ValueError('positive L')
    M=historical_moments();S=[[Fraction(x) for x in row] for row in M['covariance']];mu=[Fraction(x) for x in M['mean']];det=Fraction(M['determinant'])
    inv=[[((S[(j+1)%3][(i+1)%3]*S[(j+2)%3][(i+2)%3]-S[(j+1)%3][(i+2)%3]*S[(j+2)%3][(i+1)%3])/det) for j in range(3)] for i in range(3)]
    inv=[[float(x) for x in row] for row in inv];center=[float(x)*L for x in mu];den=sum(D.values());G=Counter();mass=0.;err=0.;norm=1/((2*pi*L)**1.5*sqrt(float(det)))
    for q,w in D.items():
        x=[q[i]-center[i] for i in range(3)];g=norm*exp(-sum(x[i]*inv[i][j]*x[j] for i in range(3) for j in range(3))/(2*L));G[trajectory(canonical_value(q))[-1]]+=g;mass+=g;err+=abs(w/den-g)
    return {'window_mass':mass,'l1_error_on_reachable_support':err,'gaussian_terminal_mass':dict(G),'gaussian_even_lords':sum(G[j] for j in (2,6,8)),'status':'FINITE_APPROXIMATION'}

def historical_powers(end=1000,seed=268):
    """Run I: integer parts of pi,e,phi powers; two precision runs (not interval certificates)."""
    import mpmath as mp
    if end<2:raise ValueError('end')
    old=None
    for precision in (end+60,end+160):
        with mp.workdps(precision):A={name:[int(c**n) for n in range(2,end+1)] for name,c in [('pi',mp.pi),('e',mp.e),('phi',mp.phi)]}
        if old is not None and A!=old:raise ArithmeticError('precision disagreement')
        old=A
    rng=random.Random(seed);out={}
    for name,seq in A.items():
        C=Counter(trajectory(n)[-1] for n in seq);R=Counter(trajectory(rng.randrange(10**(len(str(n))-1),10**len(str(n))))[-1] for n in seq)
        out[name]={'terminal_counts':dict(C),'matched_length_control':dict(R)}
    return out

def historical_obstructions():
    """Runs V-VII: explicit counterexamples, never infer asymptotic failure from them."""
    small=[12,48,54,126];out=[canonical_value(canonical(exponents(x))) for x in small];assert {x%10 for x in small}=={2,4,6,8} and {x%10 for x in out}=={2}
    m=40;rng=random.Random(610);target=prod(d**m for d in range(2,10))
    for _ in range(100):
        s=''.join(str(rng.randrange(10)) for _ in range(m));C=Counter(s);n=int('1'+s+''.join(d*(m-C[d]) for d in '0123456789'));assert digit_product(n)==target
    return {'spectral_collapse':{'inputs':small,'canonical_outputs':out},'parity_escape':trajectory(1512),'reserve_escape':trajectory(210**5),'entropy_compensation':{'tests':100,'fixed_output':str(target)},'fixed_points':list(range(1,10))}

def historical_witness_audit():
    """Reconstruct only internally documented records; verify actual integer trajectory.
    No claim of world record or globally minimal length except explicit bounded searches."""
    records=[]
    for q in [(18,39,27),(98,102,28),(740,1433,920),(7792,5498,2584),(29885,19972,4948)]:
        s=inverse_witness(q);ch=trajectory(int(s));assert digit_product(int(s))==canonical_value(q)
        records.append({'coordinates':q,'input_length':len(s),'persistence':len(ch)-1,'terminal':ch[-1],'lengths':[len(str(x)) for x in ch],'input_sha256':hashlib.sha256(s.encode()).hexdigest()})
    return records

# Native extensions share the previous solver, arbitrary-precision arithmetic,
# convolution and transport implementation. This string is compiled, not interpreted.
NATIVE_RESEARCH_FRAGMENT = r'''// CornfieldLabs Omega Infinity 3.0 research kernels. Exact signed coordinates.
// Native producer never bypasses Python replay. The RUP checker below is a
// separate algorithm (full unit scans, not the Python indexed implementation).
void weighted(){int n;Budget b;std::cin>>n>>b.states>>b.work>>b.parents>>b.seconds;std::map<Vec,Z> out;
 for(int i=0;i<n;i++){Vec q(3);Z w;for(auto&x:q)std::cin>>x;std::cin>>w;if(!std::cin||q[1]<0||q[2]<0||w<=0)throw std::runtime_error("bad weighted row");b.tick();Z v=canon(q);Vec z(4,0);for(char c:v.str())for(int j=0;j<4;j++)z[j]+=V[c-'0'][j];out[{z[0]-z[2],z[1],z[3]}]+=w;b.space(out.size());}for(auto&[q,w]:out)std::cout<<q[0]<<' '<<q[1]<<' '<<q[2]<<' '<<w<<'\n';}
void affine_rank(){int n,k;Budget b;std::cin>>n>>k>>b.states>>b.work>>b.parents>>b.seconds;std::map<unsigned long, Z> piv;bool contradiction=false;
 for(int i=0;i<k;i++){Z row;std::cin>>row;if(!std::cin||row<0||(row>>(n+1))!=0)throw std::runtime_error("bad affine row");Z mask=(Z(1)<<n)-1;while((row&mask)!=0){b.tick();auto p=boost::multiprecision::msb(row&mask);auto it=piv.find(p);if(it==piv.end()){piv[p]=row;b.space(piv.size());break;}row^=it->second;}if((row&mask)==0&&((row>>n)&1)!=0)contradiction=true;}
 std::cout<<piv.size()<<' '<<contradiction<<'\n';}
using Clause=std::vector<int>;
bool rup_conflict(const std::vector<Clause>&db,const Clause&c,int n,Budget&b){std::vector<int> a(n+1,0);for(int l:c){int x=std::abs(l),v=l>0?-1:1;if(a[x]&&a[x]!=v)return true;a[x]=v;}bool changed=true;while(changed){changed=false;for(const auto&cl:db){b.tick();bool sat=false;int left=0,last=0;for(int l:cl){b.tick();int v=a[std::abs(l)];if(v==(l>0?1:-1)){sat=true;break;}if(!v){left++;last=l;}}if(sat)continue;if(!left)return true;if(left==1){int x=std::abs(last);int v=last>0?1:-1;if(a[x]&&a[x]!=v)return true;if(!a[x]){a[x]=v;changed=true;}}}}return false;}
void rup(){int n,nc,np;Budget b;std::cin>>n>>nc>>np>>b.states>>b.work>>b.parents>>b.seconds;if(n<0||nc<0||np<1)throw std::runtime_error("bad proof header");b.space(size_t(nc)+np);std::vector<Clause> db;Clause last;
 for(int i=0;i<nc+np;i++){int k;std::cin>>k;if(k<0||k>n*2)throw std::runtime_error("bad clause length");Clause c(k);for(auto&l:c){std::cin>>l;if(!std::cin||l==0||l>n||l< -n)throw std::runtime_error("bad literal");}std::sort(c.begin(),c.end());c.erase(std::unique(c.begin(),c.end()),c.end());if(i>=nc&&!rup_conflict(db,c,n,b)){std::cout<<"REJECTED "<<i-nc<<'\n';return;}db.push_back(c);last=c;}
 std::cout<<(last.empty()?"VERIFIED ":"REJECTED ")<<np<<' '<<b.steps<<'\n';}
'''
NATIVE_RESEARCH_FRAGMENT += r'''// Exact rational row reduction for invariant discovery; return primitive integer basis.
using Q=boost::multiprecision::cpp_rational;
Z gcdz(Z a,Z b){if(a<0)a=-a;if(b<0)b=-b;while(b!=0){Z r=a%b;a=b;b=r;}return a;}
void rational_nullspace(){int n,k;Budget b;std::cin>>n>>k>>b.states>>b.work>>b.parents>>b.seconds;if(n<1||k<0)throw std::runtime_error("bad rational matrix");b.space(size_t(n)*size_t(k));std::map<int,std::vector<Q>> piv;
 for(int i=0;i<k;i++){std::vector<Q> a(n);for(auto&x:a){Z v;std::cin>>v;x=Q(v);}if(!std::cin)throw std::runtime_error("matrix read");for(auto&[j,v]:piv)if(a[j]!=0){Q t=a[j];for(int l=0;l<n;l++){b.tick();a[l]-=t*v[l];}}int p=0;while(p<n&&a[p]==0)p++;if(p==n)continue;Q t=a[p];for(auto&x:a){b.tick();x/=t;}piv.emplace(p,std::move(a));}
 std::cout<<piv.size()<<'\n';for(int f=0;f<n;f++)if(!piv.count(f)){std::vector<Q>a(n);a[f]=1;for(auto it=piv.rbegin();it!=piv.rend();++it){int j=it->first;Q s=0;for(int l=j+1;l<n;l++){b.tick();s+=it->second[l]*a[l];}a[j]=-s;}Z den=1;for(auto&x:a){Z d=denominator(x);den=den/gcdz(den,d)*d;}for(int l=0;l<n;l++)std::cout<<numerator(a[l])*(den/denominator(a[l]))<<(l+1==n?'\n':' ');}}
'''
_native_original=NATIVE_CPP_SOURCE
NATIVE_CPP_SOURCE=_native_original.replace('int main(){try{',NATIVE_RESEARCH_FRAGMENT+'\nint main(){try{').replace('else if(mode=="transport")transport();','else if(mode=="transport")transport();else if(mode=="weighted")weighted();else if(mode=="affine")affine_rank();else if(mode=="rup")rup();else if(mode=="rational")rational_nullspace();')

def native_weighted_transport(D,exe,limits=Limits()):
    b=WorkBudget(limits);b.space(len(D));rows=['weighted',f'{len(D)} {limits.max_states} {limits.max_transitions} {limits.max_parent_records} {limits.seconds}']
    for q,w in D.items():
        if len(q)!=3 or any(type(x)is not int for x in q) or min(q[1:])<0 or type(w)is not int or w<=0:raise ValueError('invalid weighted state')
        if sum(map(abs,q))>limits.max_transitions:raise BudgetExceeded('native exponent budget')
        rows.append(' '.join(map(str,(*q,w))))
    out=_native_call(exe,'\n'.join(rows)+'\n',limits.seconds);N=Counter()
    for line in out.splitlines():
        r,a,d,w=map(int,line.split());q=(r,a,d)
        if q in N or min(a,d)<0 or w<=0:raise ValueError('invalid native weighted output')
        N[q]=w
    R=Counter()
    for q,w in D.items():b.tick();R[transport(q)]+=w
    if R!=N:raise ValueError('native transport replay mismatch')
    return N

def native_affine_rank(n,rows,exe,limits=Limits()):
    rows=list(rows);integer(n,'width',0);b=WorkBudget(limits);b.space(len(rows))
    if any(type(r)is not int or r<0 or r>>(n+1) for r in rows):raise ValueError('invalid affine row')
    text='affine\n'+f'{n} {len(rows)} {limits.max_states} {limits.max_transitions} {limits.max_parent_records} {limits.seconds}\n'+'\n'.join(map(str,rows))+'\n'
    result=tuple(map(int,_native_call(exe,text,limits.seconds).split()));piv={};bad=False;mask=(1<<n)-1
    for r in rows:
        while r&mask:
            b.tick();j=(r&mask).bit_length()-1
            if j not in piv:piv[j]=r;break
            r^=piv[j]
        if not r&mask and r>>n:bad=True
    if result!=(len(piv),int(bad)):raise ValueError('native affine replay mismatch')
    return {'rank':result[0],'contradiction':bool(result[1]),'verification':'Python exact GF(2) replay'}

def native_rup_check(cnf,proof,exe,limits=Limits(2_000_000,200_000_000,2_000_000,120)):
    """Native independent full-scan RUP checker; NOT a general RAT checker."""
    try:
        n,clauses=dimacs_clauses(cnf);P=[]
        for line in proof.splitlines():
            if not line.strip():continue
            row=list(map(int,line.split()))
            if not row or row[-1]!=0 or any(x==0 or abs(x)>n for x in row[:-1]):raise ValueError('invalid proof line')
            P.append(tuple(dict.fromkeys(row[:-1])))
        if not P or P[-1]:raise ValueError('missing empty clause')
        rows=['rup',f'{n} {len(clauses)} {len(P)} {limits.max_states} {limits.max_transitions} {limits.max_parent_records} {limits.seconds}']+[' '.join(map(str,[len(c),*c])) for c in clauses+P]
        out=_native_call(exe,'\n'.join(rows)+'\n',limits.seconds).strip();t=out.split()
        if not t or t[0] not in ('VERIFIED','REJECTED'):raise ValueError('malformed checker result')
        return {'status':t[0],'scope':'native RUP addition checker','output':out}
    except BudgetExceeded as e:return {'status':'UNKNOWN','reason':str(e)}
    except (ValueError,OSError,TypeError) as e:return {'status':'REJECTED','reason':str(e)}

def external_drat_check(cnf,proof,exe='drat-trim',seconds=120):
    """External DRAT-trim interoperability. Never reports success for missing binary,
    timeout, or exit code alone. Binds the exact input bytes in the returned record."""
    path=shutil.which(exe)
    if not path:return {'status':'UNAVAILABLE','reason':'DRAT-trim executable not found'}
    with tempfile.TemporaryDirectory(prefix='omega_drat_') as root:
        a=Path(root)/'problem.cnf';c=Path(root)/'proof.drat';a.write_text(cnf);c.write_text(proof)
        try:
            r=subprocess.run([path,str(a),str(c)],capture_output=True,text=True,timeout=seconds)
            out=r.stdout+'\n'+r.stderr;verified=r.returncode==0 and any(x.strip()=='s VERIFIED' for x in out.splitlines())
            return {'status':'VERIFIED' if verified else 'REJECTED','returncode':r.returncode,'output':out,'cnf_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'proof_sha256':hashlib.sha256(c.read_bytes()).hexdigest(),'checker_sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest()}
        except (OSError,subprocess.TimeoutExpired) as e:return {'status':'UNKNOWN','reason':str(e)}

# Open-ended discovery schedule: exact proof-producing grammars, not a claim
# of a universal decision procedure. Every family grows in degree and number
# of variables. Arbitrary polynomial maps and identities remain accepted by
# the inherited interfaces; new grammars can be registered as Python callables.
DISCOVERY_GRAMMARS={}
def register_discovery_grammar(name,producer,verifier):
    if not isinstance(name,str) or not name or not callable(producer) or not callable(verifier):raise ValueError('grammar registration')
    if name in DISCOVERY_GRAMMARS:raise ValueError('grammar already registered')
    DISCOVERY_GRAMMARS[name]=(producer,verifier)

def _sum_ast(terms):
    out=0
    for x in terms:out=['+',out,x]
    return out

def binomial_discovery(n,limits=Limits()):
    """Synthesize coefficients from integer values of (1+x)^n; generalize to two variables.
    Interpolation proposes the identity; finite degree proof and independent sparse replay certify it.
    """
    b=WorkBudget(limits);integer(n,'degree',1);b.space(n+1);b.tick((n+1)**2)
    coeff=_interpolate([(1+j)**n for j in range(n+1)])
    if any(x.denominator!=1 for x in coeff):raise ValueError('noninteger coefficients')
    rhs=_sum_ast([['*',int(c),['*',['pow','x',j],['pow','y',n-j]]] for j,c in enumerate(coeff)])
    lhs=['pow',['+','x','y'],n];r=polynomial_theorem(lhs,rhs,b.remaining())
    if r['status']!='PROVED':return r
    cert=r['certificate'];bad=polynomial_theorem(lhs,['+',rhs,1],b.remaining());check=verify_polynomial_theorem(cert,b.remaining())
    return {'status':'PROVED' if check['status']=='VERIFIED' else 'UNKNOWN','certificate':cert,'verification':check,'coefficients':[int(x) for x in coeff],'challenge':bad}

def _verify_binomial(record,limits):return verify_polynomial_theorem(record['certificate'],limits)
def shear_discovery(n,limits=Limits()):
    """Generated nonlinear maps (x,y)->(x+y^n,y), plus translated y coordinate.
    Discovery solves the exact invariant nullspace for increasing polynomial degree.
    """
    return discover_polynomial_invariants(['x','y'],[['+','x',['pow','y',n]],'y'],n+1,limits)

def _verify_shear(record,limits):
    a=record.get('invariants',[])
    return {'status':'VERIFIED' if a and all(verify_invariant(x,limits)['status']=='VERIFIED' for x in a) else 'UNKNOWN'}

register_discovery_grammar('power-sum',discover_summation,verify_summation)
register_discovery_grammar('binomial-interpolation',binomial_discovery,_verify_binomial)
register_discovery_grammar('generated-polynomial-maps',shear_discovery,_verify_shear)

def autonomous_research(start=1,rounds=6,directory=None,limits=Limits(300000,20_000_000,1_000_000,120)):
    """Round-robin growing discovery schedule, no fixed maximum round/degree.
    Per-call resources enforced; unknowns are retained as such. Custom grammar
    verifiers are caller-supplied and NOT trusted for solver inference.
    """
    b=WorkBudget(limits);records=[];root=Path(directory) if directory else None
    if root:root.mkdir(parents=True,exist_ok=True)
    for n in range(start,start+rounds):
        for name,(produce,verify) in DISCOVERY_GRAMMARS.items():
            try:b.tick();r=produce(n,b.remaining());v=verify(r,b.remaining()) if r.get('status') in ('PROVED','COMPLETE') else {'status':'NOT_VERIFIED'}
            except (BudgetExceeded,RecursionError) as err:r={'status':'UNKNOWN','reason':str(err)};v={'status':'NOT_VERIFIED'}
            record={'grammar':name,'round':n,'candidate':r,'replay':v,'status':'VERIFIED' if v.get('status')=='VERIFIED' else 'UNKNOWN'};records.append(record)
            if root:
                data=json_bytes(record);path=root/(digest(record)+'.json')
                try:
                    with path.open('xb') as f:f.write(data)
                except FileExistsError:
                    if path.read_bytes()!=data:raise ValueError('corrupt discovery record')
        if b.remaining().seconds<=0:break
    return {'records':records,'verified':sum(r['status']=='VERIFIED' for r in records),'next_round':n+1,'scope':'registered proof-producing grammars; no unrestricted theorem guarantee'}

# ### EQUATIONS AND TEACHINGS: all historical operators are accessible here;
# recovered originals are also embedded verbatim as archived source strings.
# Archived scripts may use NumPy and are intentionally not imported into the
# certified inference kernel. They can be extracted and executed in isolation.
def export_historical_sources(directory):
    root=Path(directory);root.mkdir(parents=True,exist_ok=True);records=[]
    for name,source in HISTORICAL_SOURCES.items():
        p=root/name;data=source.encode('utf-8')
        if p.exists() and p.read_bytes()!=data:raise ValueError('refusing to overwrite different archive file')
        p.write_bytes(data);records.append({'name':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
    note=root/'OMEGA_Historical_Research_Register.md'
    note_data=HISTORICAL_RESEARCH_NOTES.lstrip('\n').encode('utf-8')
    if note.exists() and note.read_bytes()!=note_data:raise ValueError('refusing to overwrite different research notes')
    note.write_bytes(note_data)
    return records

def historical_selftest(native_dir='omega_native_3',mixed=None):
    """Execute release-specific tests and return measured validation evidence."""
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    lim=Limits(300000,30_000_000,1_000_000,60);start=time.monotonic();report={}
    D=historical_populations([1,2,3,4,5,10,20],lim)
    for L in range(1,6):
        brute=Counter(trajectory(n)[-1] for n in range(1,10**L));assert Counter(historical_terminal(D[L]))==brute
        raw=historical_raw_population(L,lim);C=Counter()
        for q,w in raw.items():C[canonical(q)]+=w
        assert C==D[L]
    report['exact_raw_canonical_and_brute']={'status':'PASS','positive_inputs_checked':sum(10**L-1 for L in range(1,6)),'lengths':list(D)}
    hx=historical_base_audit(16,10,lim);decimal=historical_base_audit(10,10,lim)
    # Verify hexadecimal cost independently by constructing all layers through 7.
    S={1};seen={1:0}
    for L in range(1,8):
        S={base_canonical(x*d,16) for x in S for d in range(1,16)}
        for v in S:seen.setdefault(v,L)
    for n,L in seen.items():
        q=[];x=n
        for p in (2,3,5,7,11,13):
            k=0
            while x%p==0:x//=p;k+=1
            q.append(k)
        assert x==1 and hex_minimum(*q)==L
    report['base_geometry']={'status':'PASS','decimal':decimal,'hex':hx,'hex_minimum_states':len(seen)}
    report['moments']=historical_moments()
    for q in D[5]:assert digit_product(canonical_value(q))==raw_value(exponents(canonical_value(q)))
    report['obstructions']=historical_obstructions();report['witness_audit']=historical_witness_audit()
    assert [x['persistence'] for x in report['witness_audit']]==[13,14,17,19,20]
    report['joint']=historical_modular_joint(5,7,lim)
    report['boundary']=historical_boundary_audit(10,'028',lim)
    report['modular_witness_checks']=0
    for modulus in (1,2,3,7,10,12,27,60,101):
        for j in range(1,10):historical_modular_witness(modulus,j,lim);report['modular_witness_checks']+=1
    report['prime_extinction']=historical_prime_extinction(100)
    report['gaussian']=historical_gaussian(D[20],20)
    report['neighborhood']=historical_neighborhood(D[10],8,1,25,lim)
    report['regeneration_bound']=historical_regeneration_bound(5,0.1)
    report['archive']={n:hashlib.sha256(s.encode()).hexdigest() for n,s in HISTORICAL_SOURCES.items()}
    b=build_native_full(native_dir);report['native_build']=b
    if b['status']!='BUILT':raise RuntimeError(str(b))
    exe=b['executable'];rng=random.Random(202612113)
    for _ in range(80):
        n=rng.randint(1,180);rows=[rng.getrandbits(n+1) for _ in range(rng.randint(0,25))];native_affine_rank(n,rows,exe,lim)
    report['native_affine']={'status':'PASS','differential_cases':80}
    for _ in range(40):
        width=rng.randint(1,9);matrix=[[rng.randint(-7,7) for _ in range(width)] for _ in range(rng.randint(0,10))];native_rational_nullspace(matrix,width,exe,lim)
        A={(i,):rng.choice((-3,-2,1,4))*(2**70) for i in range(5)};B={(i,):rng.choice((-3,2,5)) for i in range(4)};native_signed_convolution(A,B,exe,lim)
    report['native_rational_and_signed']={'status':'PASS','rational_cases':40,'signed_convolution_cases':40}
    I=native_invariant_forge(['x','y'],[['+','x','y'],['+','y',1]],2,exe,lim);assert I['status']=='COMPLETE' and I['invariants'];report['native_invariant_discovery']=I
    for L in (1,5,10,20):native_weighted_transport(D[L],exe,lim)
    report['native_weighted']={'status':'PASS','lengths':[1,5,10,20],'states':sum(len(D[L]) for L in (1,5,10,20))}
    report['transport']=historical_transport_report(20,6,(5,25,125),lim,exe)
    cnf='p cnf 1 2\n1 0\n-1 0\n';assert native_rup_check(cnf,'0\n',exe)['status']=='VERIFIED'
    assert native_rup_check('p cnf 1 1\n1 0\n','0\n',exe)['status']=='REJECTED'
    if mixed is not None:
        spec,bundle=mixed;report['arithmetic_encoding']=verify_arithmetic_drat(spec,bundle,lim);assert report['arithmetic_encoding']['status']=='VERIFIED'
        report['native_rup_mixed']=native_rup_check(bundle['cnf'],bundle['proof'],exe);assert report['native_rup_mixed']['status']=='VERIFIED'
        report['external_drat_trim']=external_drat_check(bundle['cnf'],bundle['proof'])
    report['discovery']=autonomous_research(1,4,limits=lim);assert report['discovery']['verified']==12
    report['status']='PASS';report['seconds']=time.monotonic()-start
    return report

def historical_main():
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    modes={'historical-selftest','historical-population','historical-transport','historical-neighborhood','historical-joint','historical-powers','historical-witnesses','historical-base','historical-export','autonomous-research','external-drat-check','native-rup-check','historical-persistence'}
    if len(sys.argv)<2 or sys.argv[1] not in modes:return extension_main()
    p=argparse.ArgumentParser(description='Omega Infinity 3.0 historical research and validation');p.add_argument('mode',choices=sorted(modes));p.add_argument('--length',type=int,default=20);p.add_argument('--stages',type=int,default=6);p.add_argument('--moduli',nargs='+',type=int,default=[5,25,125,625,3125]);p.add_argument('--modulus',type=int,default=25);p.add_argument('--window',type=int,default=8);p.add_argument('--depth',type=int,default=1);p.add_argument('--base',type=int,default=16);p.add_argument('--end',type=int,default=1000);p.add_argument('--start',type=int,default=1);p.add_argument('--rounds',type=int,default=4);p.add_argument('--memory');p.add_argument('--directory',default='omega_history');p.add_argument('--native-dir',default='omega_native_3');p.add_argument('--exe');p.add_argument('--cnf');p.add_argument('--proof');p.add_argument('--spec');p.add_argument('--certificate');p.add_argument('--output');p.add_argument('--seconds',type=float,default=120);p.add_argument('--max-states',type=int,default=3_000_000);p.add_argument('--max-transitions',type=int,default=100_000_000);p.add_argument('--max-parent-records',type=int,default=3_000_000);a=p.parse_args();lim=Limits(a.max_states,a.max_transitions,a.max_parent_records,a.seconds)
    try:
        if a.mode=='historical-selftest':
            mixed=None
            if a.spec and a.certificate:
                s=json.loads(Path(a.spec).read_text());c=json.loads(Path(a.certificate).read_text());mixed=(s,c.get('bundle',c))
            r=historical_selftest(a.native_dir,mixed)
        elif a.mode=='historical-export':r=export_historical_sources(a.directory)
        elif a.mode=='historical-witnesses':r=historical_witness_audit()
        elif a.mode=='historical-base':r=historical_base_audit(a.base,a.length,lim)
        elif a.mode=='historical-transport':r=historical_transport_report(a.length,a.stages,tuple(a.moduli),lim,a.exe)
        elif a.mode=='historical-joint':r=historical_modular_joint(a.length,a.modulus,lim)
        elif a.mode=='historical-powers':r=historical_powers(a.end)
        elif a.mode=='autonomous-research':r=autonomous_research(a.start,a.rounds,a.memory,lim)
        elif a.mode in ('native-rup-check','external-drat-check'):
            if not a.cnf or not a.proof:p.error('--cnf and --proof required')
            c=Path(a.cnf).read_text();f=Path(a.proof).read_text()
            if a.mode=='external-drat-check':r=external_drat_check(c,f,a.exe or 'drat-trim',a.seconds)
            else:
                exe=a.exe
                if not exe:
                    b=build_native_full(a.native_dir)
                    if b['status']!='BUILT':raise BudgetExceeded(str(b))
                    exe=b['executable']
                r=native_rup_check(c,f,exe,lim)
        else:
            D=historical_populations([a.length],lim)[a.length]
            if a.mode=='historical-neighborhood':r=historical_neighborhood(D,a.window,a.depth,a.modulus,lim)
            elif a.mode=='historical-persistence':r=historical_persistence(D,a.length)
            else:
                B=historical_terminal(D);r={'length':a.length,'canonical_states':len(D),'raw_state_formula':state_bound(a.length,False),'terminal_counts':B,'positive_population':10**a.length-1,'even_lords_count':sum(B.get(j,0) for j in (2,6,8)),'moments':historical_moments()}
    except BudgetExceeded as err:r={'status':'UNKNOWN','reason':str(err)}
    out=json.dumps(r,indent=2,sort_keys=True)+'\n'
    if a.output:Path(a.output).write_text(out)
    else:print(out,end='')



# ### EQUATIONS AND TEACHINGS: modular freedom of neutral digits. A string of
# ones at positions with 10^h=1 (mod q), plus one active terminal digit, can
# satisfy any multiple-of-modulus condition. This is constructive, not random.
def historical_modular_witness(modulus,terminal,limits=Limits()):
    integer(modulus,'modulus',1);integer(terminal,'terminal',1,9);b=WorkBudget(limits)
    q=modulus;a=c=0
    while q%2==0:q//=2;a+=1
    while q%5==0:q//=5;c+=1
    h=1
    if q>1:
        v=10%q
        while v!=1:b.tick();v=v*10%q;h+=1
    # terminal=1 is neutral; use one 1 plus k additional 1s.
    k=(-terminal)%q if q>1 else 0;length=h*k+1+max(a,c);b.space(length);b.tick(length)
    s=['0']*length;s[-1-max(a,c)]=str(terminal)
    for j in range(1,k+1):s[-1-max(a,c)-j*h]='1'
    n=int(''.join(s));assert n%modulus==0 and trajectory(n)[-1]==terminal
    return ''.join(s)

def historical_prime_sieve_bound(L,q):
    """Run IV: total-variation independence estimate for any trajectory event.
    Conditional error on a nonempty residue subset is bounded using the exact
    joint error; this does not imply independence conditioned on primality.
    """
    if q<2 or gcd(q,10)!=1 or L<1:raise ValueError('coprime modulus, positive length')
    rho=.8+.2*cos(pi/q);err=(q-1)/q*rho**L
    return {'joint_per_residue_bound':err,'uniform_conditioning_error_upper_bound':min(1,2*q*err/(1-q*err)) if q*err<1 else 1,'rho':rho}

def historical_boundary_audit(L,prefix,limits=Limits()):
    """Run III/IV: exact prescribed-digit conditional terminal distribution.
    Arbitrary positions are equivalent because first products commute.
    """
    if not isinstance(prefix,str) or not prefix.isascii() or any(x not in '0123456789' for x in prefix) or len(prefix)>L:raise ValueError('bad prescribed digits')
    D=historical_populations([L,L-len(prefix)],limits);base=D[L];r=(0,0,0)
    for d in prefix:r=tuple(a+c for a,c in zip(r,canonical(V[int(d)])))
    cond={tuple(a+c for a,c in zip(q,r)):w for q,w in D[L-len(prefix)].items()}
    A=historical_terminal(base,False);B=historical_terminal(cond,False);a=10**L;b=10**(L-len(prefix))
    return {'conditional_counts':B,'unconditional_counts':A,'terminal_tv':str(Fraction(sum(abs(A.get(j,0)*b-B.get(j,0)*a) for j in range(1,10)),2*a*b))}

def historical_prime_extinction(L):
    """Elementary missing-digit bound: at most 4*9^L exceptional L-digit
    strings. Prime denominator is intentionally not replaced by a fake exact
    PNT value. Report the asymptotic ratio scale separately.
    """
    integer(L,'length',1)
    return {'missing_digit_exception_upper_bound':4*9**L,'all_padded_strings':10**L,'uniform_exception_bound':min(1,4*(.9**L)),'pnt_asymptotic_exception_scale':min(1,(40/9)*L*log(10)*(.9**L)),'pnt_scale_is_not_finite_prime_bound':True}



def native_rational_nullspace(rows,width,exe,limits=Limits()):
    """Native rational elimination, exact Python differential replay, no floating point."""
    b=WorkBudget(limits);A=[]
    for r in rows:
        r=list(r)
        if len(r)!=width or any(type(v)is not int for v in r):raise ValueError('invalid integer matrix')
        A.append(r);b.space(len(A)*width)
    text='rational\n'+f'{width} {len(A)} {limits.max_states} {limits.max_transitions} {limits.max_parent_records} {limits.seconds}\n'+'\n'.join(' '.join(map(str,r)) for r in A)+'\n'
    out=_native_call(exe,text,limits.seconds).splitlines();rank=int(out[0]);basis=[list(map(int,x.split())) for x in out[1:]]
    expected,ref_rank=_nullspace(A,width,b)
    if (basis,rank)!=(expected,ref_rank):raise ValueError('native rational replay mismatch')
    return basis,rank

def native_signed_convolution(a,b,exe,limits=Limits()):
    """Exact signed sparse polynomial kernel, independent integer replay."""
    if not a or not b:return {}
    dim=len(next(iter(a)));budget=WorkBudget(limits)
    for D in (a,b):
        if any(len(q)!=dim or any(type(x)is not int for x in q) or type(w)is not int or w==0 for q,w in D.items()):raise ValueError('invalid signed polynomial')
    rows=['convolve',f'{dim} {len(a)} {len(b)} {limits.max_states} {limits.max_transitions} {limits.max_parent_records} {limits.seconds}']
    for D in (a,b):rows.extend(' '.join(map(str,[*q,w])) for q,w in D.items())
    out=_native_call(exe,'\n'.join(rows)+'\n',limits.seconds);C={};seen=set()
    for line in out.splitlines():
        z=list(map(int,line.split()));q=tuple(z[:-1]);w=z[-1]
        if len(q)!=dim or q in seen:raise ValueError('invalid native polynomial output')
        seen.add(q)
        if w:C[q]=w
    R=Counter()
    for q,w in a.items():
        for t,v in b.items():budget.tick();R[tuple(x+y for x,y in zip(q,t))]+=w*v;budget.space(len(R))
    if C!={k:v for k,v in R.items() if v}:raise ValueError('native signed convolution mismatch')
    return C

def native_invariant_forge(variables,mapping,degree,exe,limits=Limits()):
    """Use native rational elimination in the existing invariant synthesizer.
    The full certificate is still checked by the independent Python verifier.
    """
    return discover_polynomial_invariants(variables,mapping,degree,limits,native_exe=exe)

HISTORICAL_RESEARCH_NOTES = """
# Jones Omega Law: historical research register, Runs I–VIII

CornfieldLabs LLC | Robert W. Jones | December 2026  
AI-assisted reconstruction and audit for SAT-SQUATCH OMEGA INFINITY 3.0.

The original February 2025 paper is preserved unmodified in the archive. Its claims of universal convergence and a literal 2–6–8 cycle are not asserted by this implementation. Under the specified operator every nonzero single digit is a fixed point; odd terminal digits occur. The revised active digits are 2 through 9; both 0 and 1 are removed, with empty product 1. The operator has prior mathematical precedent in zero-ignoring multiplicative persistence (Erdős–Sloane). This register does not establish priority for individual formulas. Historical result logs are preserved as historical evidence, not substituted for newly executed validation.

## Mathematical notation and proof boundaries

For a nonnegative integer n let J(n) be the product of its active decimal digits. Terminal Ω(n) is the first single-digit state for positive n, and persistence is the number of J steps until that state. For padded all-zero strings, population experiments assign terminal 1 then subtract that case for positive-only populations. The actual integer zero is not included in positive-integer persistence statistics. Distinguish the exact raw state v=(a,b,c,d) of 2^a 3^b 5^c 7^d from the canonical state q=(a-c,b,d). Canonicalization preserves J of a product and its terminal, but can change the product's persistence by one when its canonical integer is a single digit. Never use canonicalization to certify arbitrary raw equality, raw valuations or raw persistence. In the high-persistence enumeration (depth >=3), the canonical first product is necessarily multidigit and the reconstructed input is multidigit; there the counted high depths are exact.

## Run I — Prime confinement, representation and combinatorial geometry

**1–8:** Prime confinement, exponent representation, trajectory equivalence, exact lattice characterization, minimum-digit cost, squared triangular state count, cubic shell growth, asymptotic prime confinement.

A digit contributes (v₂,v₃,v₅,v₇): 2→(1,0,0,0), 3→(0,1,0,0), 4→(2,0,0,0), 5→(0,0,1,0), 6→(1,1,0,0), 7→(0,0,0,1), 8→(3,0,0,0), 9→(0,2,0,0); both neutral digits contribute zero. The accessible raw set satisfies a/3+b/2+c+d ≤ L. The minimum cost is ceil(a/3+b/2)+c+d. To show attainability write a=3u+r,b=2v+s. The residual pairs (r,s)=(0,0),(1,0),(2,0),(0,1),(1,1),(2,1) require 0,1,1,1,1,2 digits respectively. Count the four free nonnegative coordinates to obtain the cumulative generating function (1+4t+t²)/(1−t)^5 and the count binom(L+2,2)^2. The shell is (L+1)^3 for L≥1.

For L-digit primes, at most 4·9^L strings omit at least one of 2,3,5,7. The prime number theorem gives an asymptotic exceptional proportion O(L·0.9^L). This establishes almost-all-prime confinement with all four prime factors present after the first step, not terminal parity. `historical_prime_extinction` returns the elementary string bound and labels the PNT scale as asymptotic.

The integer-part powers experiment `historical_powers` evaluates π, e, and φ at two working precisions and compares seeded length-matched controls. It is not an interval proof for all powers or a result about the original paper's unspecified fractional-digit truncation. Newly reproduced counts for n=2..1000: π 870, e 882, φ 895 in {2,6,8}, total 2647/2997. The constant-power result is finite evidence only.

## Run II — Canonical geometry and probability

**9–25:** Canonical dimensional reduction; trailing-zero invariance; cubic canonical count; quadratic shell; exact generating polynomial; parity drift; two-step even dominance; lattice collision; leading-digit Benford law; trailing-digit uniformity; fixed and growing suffix mixing; joint leading/trailing distribution; general-base dimension; hexadecimal count candidate; finite Even Lords dominance; open limiting density.

Remove factors of 10 by subtracting min(a,c) from both a and c. Canonical cost is d+ceil((2r+3b)/6) for r≥0, and d−r+ceil(b/2) for r<0. The positive part has cumulative generating series (1+4t+t²)/(1−t)^4; the strictly negative part (t+t²)/(1−t)^4. Thus |Q_L|=(L+1)(8L²+13L+6)/6 and its shell is 4L²+3L+1. Exact coefficients of P(x,y,z)^L for P=2+x+y+x²+x^(−1)+xy+z+x³+y² give padded-string weights. P=z+R separates the digit 7 coordinate; `historical_populations` implements this with binomial weights, and `historical_raw_population` independently constructs the four-coordinate population.

One digit has μ=(3/5,2/5,1/10), covariance [[31/25,−7/50,−3/50],[−7/50,11/25,−1/25],[−3/50,−1/25,9/100]], determinant 431/10000. Direct generator computation in `historical_moments` verifies these values. Markov's inequality applied to (1/2)^r gives Pr(r≤0) ≤ (67/80)^L for padded strings. Conditioning on positive strings incurs a factor 1/(1−10^(−L)); the all-zero case is negligible. Positive r forces an even nonzero final digit in the canonical representative, hence an even next raw product. It does not prove permanent evenness.

The step support contains 0 and every coordinate unit, ensuring full lattice span and aperiodicity. The local central limit theorem gives collision probability asymptotic to 1/[sqrt(det Σ)(4πL)^(3/2)]. The characteristic function of log₁₀ J has magnitude <1 at every nonzero integer frequency since log₁₀2 is irrational and a neutral digit is available; the mantissa tends to uniform, giving Benford leading digits. This remains true after trailing-zero removal. On units modulo 5^m, the signed virtual phase 2^r 3^b 7^d is a random walk with a neutral step and generator 2. For M=4·5^(m−1), all nontrivial modes decay at least exp(−cL/M²). A positive surplus r≥m identifies actual suffixes by CRT with multiples of 2^m coprime to 5. For fixed m, uniformity follows; for m≤(1/2−ε)log₅ L the same bound tends to zero in total variation. Joint mantissa/phase equidistribution follows by using characters on the product group; a nonzero circle frequency cannot be canceled by a rational finite-group phase on the step 2. Negative-surplus virtual phases must not be interpreted as actual residues.

For base B, primes <B generate the exponent monoid. Composite B identifies states differing by the exponent vector of B, reducing the free rank by one; prime bases have no such relation. Upper count is O(L^D) by bounded exponent coordinates in the quotient lattice (including finite torsion); lower count is Ω(L^D) from independent generators. Here D=π(B−1)−1 for composite B, otherwise π(B−1). Base 2 has rank zero. `base_geometry` performs finite enumeration; no finite extrapolation is presented as an all-base closed-form count.

## Run III — Hexadecimal theorem, stability and two-stage reserves

**26–38:** Hexadecimal generating function and minimum cost; Hilbert polynomial theorem; translation stability; prescribed-digit stability; basin continuity; natural density equivalence; prime reserve theorem; two-stage noncollapse; modular obstruction; nonperiodicity; 70-digit enumeration; persistence 13.

Hexadecimal coordinates (r,a,b,c,d,f) represent 2^r 3^a 5^b 7^c 11^d 13^f with 0≤r<4. Set h=max(a−b,0), M₀=b+c+d+f+ceil(h/2) and K=c+max(b−a,0)+2(h mod 2). Pair 3 with 5 using digit 15, remaining pairs of 3 using 9. A spare 7 or 5 can contribute 0 or 1 to the two exponent; a spare unpaired 3 can contribute 0,1,2. At minimum cost no other allocation increases this maximum: if h is odd, swapping one 15 and one lone 3 for 9 and a lone 5 reduces capacity. Consequently M₁=M₀+1_{r>K}. A pure two-power digit supplies a missing residue. Set W(s)=min(4,s+1)+(4−min(4,s+1))t. The cumulative series from a≤b and a>b is

G₁₆(t)=(1−t)^(−4)[∑_{s≥0}(s+1)t^s W(s)+t/(1−t)∑_{c≥0}t^c(W(c)+W(c+2))].

Since W(s)=4 for s≥3, summing yields (1+9t+6t²−t³−5t⁴+2t⁵)/(1−t)^6. Leading coefficient 1/10. New finite audit through ten hexadecimal digits matches every count and independently checks the minimum costs through seven digits. `hex_count`, `hex_minimum`, `historical_base_audit` implement these identities.

The general-base polynomial statement follows by taking the degree-one monoid generated by each digit state together with its degree, including the identity digit. Its semigroup algebra is standard graded (even with finite torsion); degree-L dimension equals the number of states of length at most L. Hilbert–Serre gives eventual polynomial growth of degree D by the previously established rank bound. The generating function numerator extracted by finite differences is only a candidate for other bases unless supported by a proof.

Translation stability: use the pair of equally probable digits mapping to 0 and a coordinate unit. Condition on the number of paired choices and all other contributions; the remaining random sum is fair binomial. The TV distance to its unit shift equals the maximum binomial point mass O(L^(−1/2)) after averaging. Arbitrary shifts follow by telescoping. Prescribing k positions therefore changes bounded observables by O(k/√(L−k)); random k-digit block dependence is O(√(k/(L−k))). Adding h digits changes basin proportions by O(h/√L); this does not guarantee convergence. Partition arbitrary integer cutoffs into fixed-prefix decimal cylinders; the prefix stability plus an arbitrarily small remainder yields equivalence of existence of natural density and existence of the power-of-ten boundary limit. `historical_unit_tv`, `historical_boundary_audit` measure finite instances.

For the second-stage reserve theorem choose m=⌊(1/4)log₅ L⌋. Uniform CRT suffixes are 2^m j, with 0≤j<5^m and 5∤j. For upper t digits, count j in an interval of length 5^m/10^t excluding multiples of 5: the count differs from (4/5) times the length by O(1). Thus the upper t=floor(m/2) digits approach uniform in TV (error O(10^t/5^m)). Concentration supplies Ω(log L) occurrences of each of 2,3,5,7, and the next raw product has 210^K as a divisor with probability tending to one for every fixed K. This proves persistence at least three with probability approaching one. No induction to all k is supplied. For any modulus, factor it as 2^a5^b q with gcd(q,10)=1, take h with 10^h≡1 mod q and construct a number containing a terminal digit j and k ones at h-spaced positions, k≡−j mod q. Append max(a,b) zeros. Appending further zeros gives infinitely many multiples with each terminal digit; the terminal sequence is not eventually periodic. `historical_modular_witness` constructs and verifies these examples.

## Run IV — Modular independence, sieves and rare trajectories

**39–49:** Modular independence; finite joint audit; growing modulus; sieve independence; random interference; 120-digit exact population; terminal distribution; persistence 14; rare-trajectory mass; deterministic contraction; recursive regeneration conjecture.

Replace each neutral digit 0 or 1 by a placeholder. Conditional on the other information, the first product and all later trajectories are fixed; placeholders are independent fair choices. For coprime modulus q, a nontrivial Fourier factor is bounded by cos(π/q). Averaging K~Binomial(L,1/5) gives the joint per-residue error at most (q−1)/q · (4/5+(1/5)cos(π/q))^L. Since 1−cos(π/q)≥2/q², conditional independence is uniform for q≤L^(1/2−ε). For a nonempty residue subset, summing the per-class bound controls conditional error (the subset-size factor cancels relative to its uniform probability). Taking the product of primes ≤(1/4)log L excluding 2,5 gives q=L^(1/4+o(1)); conditioning on last digit coprime to ten uses prefix/position stability of the independent remaining digits. This is sieve independence, not independence conditional on actual primality. The random-block bound follows from expected shift difference O(√k). `historical_modular_joint` and `historical_prime_sieve_bound` implement finite diagnostics and error bounds.

For an L-digit input n, J(n)≤9^L and J(n)/n≤(9/10)^(L−1). Hence persistence is O(log log n) and nontrivial cycles are impossible. The exact population engine separates digit 7 via binomial weighting. `historical_persistence` counts high-depth mass and reconstructs minimum representatives for the finite range. The retained Run IV source includes lower-depth counts that are not valid raw-persistence counts after canonicalization; use only its high-depth counts or the raw solver. Fresh 120-digit terminal counts reproduce the prior 88.7094754399% Even Lords population, with 2,354,781 canonical states. Earlier reports of persistence 13/14 minima were bounded searches, not world-record claims. See the archived scripts for exact rare-state enumeration.

## Run V — Nonlinear transport, entropy and macroscopic regeneration

**50–64:** Explicit deletion of 0/1; nonlinear exponent map; total-variation contraction; entropy accounting; logarithmic canonical entropy; recursive entropy experiments; entropy ceiling; entropy-regeneration criterion; quantitative second-stage reserves; finite regeneration; reserve obstruction; Gaussian moving window; adaptive discovery; persistence 17; universal conditional persistence criterion.

The map T(q)=canonical(exponents(C(q))) induces μ' = T_*μ, exact pushforward. Deterministic maps contract TV and satisfy H(μ)−H(μ')=H(Q|T(Q)). The lattice entropic local limit formula gives H(Q_L)=(3/2)log₂ L + 0.5 log₂((2πe)^3 detΣ)+o(1). Bounded increments and concentration control entropy tails. High-probability support O(L^(3/2)(log L)^3) shows any extracted block longer than (3/2+ε)log₁₀ L has TV distance tending to one from uniform. High entropy per block digit, however, implies digit frequency concentration: by the binary-event relative entropy inequality, a set with uniform probability ≤exp(−cm) receives probability at most (D_KL+ln2)/(cm). This proves a sufficient condition for regeneration, not for preservation of the condition itself.

For the sharper second-stage reserve coefficient, choose m<(1/2)log₅ L and t<(log₁₀5)m with both gaps a fixed positive fraction, then let those fractions be arbitrarily small. This permits t arbitrarily close to (1/2)log₁₀ L; the frequency of each of 2,3,5,7 is near 1/10. Thus any coefficient strictly below 1/20 in the logarithmic reserve lower bound is attainable asymptotically. The half-suffix extraction alone gives a smaller coefficient. The Gaussian weighted basin formula follows from total-variation local limit approximation; it does not establish a limit of its moving-window lattice coloring. `historical_gaussian` reports finite error on reachable support and remaining mass, not a proof of convergence.

The reserve example 210^5→128→16→6 refutes unconditional same-size reserve regeneration; 1512→10→1 refutes permanent parity. The adaptive exponent search and population sampling are retained from the original Run V. Witness persistence 17 is freshly rechecked. The entropy criterion at every fixed stage remains a hypothesis.

## Run VI — Fourier bridge and counterexamples

**65–77:** Modular transport criterion; recursive regeneration criterion; translation-defect diagnostics; Fourier phase bridge; entropy compensation obstruction; modular entropy obstruction; six-stage modular experiments; six-stage reserve experiments; reserve decay; macroscopic regeneration conjecture; persistence 19 and 20 discovery; terminal sampling.

A shift r→r+1 rotates the virtual phase on units mod 5^m. Averaging M such shifts proves TV(actual suffix,uniform) ≤Pr(r<m)+(M−1)δ/2 for δ the unit translation defect. A diagonal choice of m→∞ follows from fixed-stage δ→0 and r→∞ in probability. Fourier Parseval gives TV ≤0.5 sqrt(∑_{h≠0}|F(h)|²). Full translation smoothness need not survive nonlinear transport. High entropy also need not imply modular mixing: restrict lattice points to one phase, losing only O(1) bits for fixed modulus. A perfectly uniform digit block may be followed by compensating digit counts to make its next product deterministic, verified by `historical_obstructions`. These examples invalidate universal implications; they do not disprove the natural-input asymptotic conjecture.

The constant λ=(6 log₁₀2+4 log₁₀3+log₁₀7)/10=0.45597630328767935 follows from the first-stage law of large numbers. Fixed-depth proportional reserves and geometric length decay require subsequent digit-frequency convergence. Historical sampling evidence is archived. Persistence-20 witness is 4 followed by 4948 sevens, 9961 eights and 9986 nines, total 24896 digits, first product 2^29885·3^19972·7^4948; verified terminal 2 after exactly 20 steps. No world-record or general minimality claim.

## Run VII — Conditional transport and balance

**78–90:** Fourier energy; small and higher-modulus spectral collapse; hidden states; conditional transfer matrix; spectral leakage; exact experiments; recursive leakage; balance inequality; recursive spectral criterion; contraction constant; typical-persistence scaling conjecture; persistence-20 audit.

For M admissible phases, energy E=M∑p_j²−1. Uniform initial phases from {12,48,54,126} give canonical products {2,32,2,12}, all ending in 2, hence energy jumps 0→3. Historical higher-modulus certificates are preserved with Run VII. Projection is not dynamically complete. A conditional stochastic matrix K always gives p'=pK. Its zero-mass rows require a convention: the new unified engine uses uniform rows, while old code may use a different convention; finite balance values can therefore differ. For u uniform, B=K−1(uK), leakage Λ=√M||uK−u||₂, the triangle inequality gives sqrt(E')≤||B||₂ sqrt(E)+Λ. The retained Run VII executable computes the numerical operator norm using NumPy. The unified engine reports exact rational energies and balance diagnostics without requiring NumPy. By TV contraction, |β−δ'|≤δ where β=||uK−u||TV, δ=||p−u||TV and δ'=||p'−u||TV. Balance plus positive surplus at all fixed stages is a sufficient criterion, not a proof. The typical persistence scaling requires estimates uniform over growing depths, not merely fixed-depth length decay.

## Run VIII — Weak spectral regeneration and neighborhoods

**91–103:** Weak collision-entropy regeneration; exact bad-event bound; tolerance; relative entropy version; neighborhoods; neighborhood transport; local collision identity; finite neighborhood experiments; extended modular energy; entropy profiles; prime reserves; terminal count reproduction; reduced persistence criterion.

D₂=ln(1+E). For an event A under uniform suffixes, p(A)≤sqrt((1+E)U(A)). If r≥m except vanishing probability and a growing upper block has t=floor(m/2), the interval discrepancy described in Run III yields a uniform pointwise upper bound by a constant multiple of 10^(−t). Hoeffding/Chernoff gives exponentially small missing-digit events. Thus D₂=o(m) suffices for reserve regeneration, as does D_KL=o(m), under the separate surplus hypothesis. The new `historical_regeneration_bound` evaluates the finite event count exactly; it does not claim exact uniformity of finite CRT blocks. Natural-input recurrence of the hypothesis remains open.

Neighborhood average over shifts 0≤j<H differs in any [0,1]-valued observable by ≤(H−1)δ/2, with original input defect δ=O(L^(−1/2)); H=o(√L) makes this small. For a modular observable of any fixed iterated depth, local E=M/H² ∑_{i,j}1{F(Q+i e₁)=F(Q+j e₁)}−1. Jensen and ||p−q||₂≤√2 TV give sqrt(E_global)≤sqrt(E[E_local])+√(2M)(H−1)δ/2. The independent reference (M−1)/H is a benchmark, not a proof that the correlated shifts are independent. The archived Run VIII script and unified neighborhood implementation reproduce finite weighted counts. Six-stage reserve, entropy, modular and terminal diagnostics are available directly in 3.0. Finite exact results support investigation but do not resolve the asymptotic questions.

## Open mathematical obligations carried into the discovery queue

- Prove recursive positive canonical exponent surplus, or find an alternative sufficient mechanism for digit regeneration.
- Prove a vanishing or sufficiently weak modular balance/entropy defect at every fixed nonlinear depth; equivalently investigate the corresponding original-neighborhood correlations.
- Prove unbounded persistence or the stronger divergence-in-probability conjecture. Pointwise divergence for all growing inputs is false (powers of ten).
- Prove existence and exact value of the Even Lords natural density. Exact finite counts and samples are not a limit proof.
- Establish growing-depth estimates before asserting typical persistence scaling.
- Establish historical priority through a separate literature review. The standard zero-ignoring operator is not claimed as a newly invented map.

## Recovered evidence and provenance

Runs IV, V, VI, VII and VIII executable source files were recovered byte-for-byte from the file library and are embedded as extractable strings in the unified source. Available Run V–VIII result logs and the Run VI complete witness are preserved separately in the ZIP. The original temporary scripts for Runs I–III were not found; their operators and finite tests were reconstructed from the conversation, not represented as byte-identical originals. The original paper and the 1.0/2.0 artifacts remain unchanged in the release archive. The current validation JSON and fresh regression log distinguish new executions from historical claims. All analytical statements above are mathematical arguments with their stated scope, not machine-checked formal proofs. Solver inference uses only certified supported operations, never an unproved research conjecture.
"""

HISTORICAL_SOURCES = {
'Jones_Omega_Run_IV_Audit.py': (
    '# CornfieldLabs | Jones Omega Law, research run IV\n'
    '# Exact enumeration of zero-ignoring decimal multiplicative dynamics.\n'
    '# AI-assisted research audit for Robert W. Jones, December 2026.\n'
    '# Python standard library only. Large integer arithmetic throughout.\n'
    '# Persistence values >=3 are invariant under canonicalizing the first product;\n'
    '# the reported maximum and >=14 witnesses use only that invariant range.\n'
    '# Lower persistence counts in ph are not used (canonicalization can affect them).\n'
    '# The all-zero padded string is assigned terminal 1 then removed.\n'
    '\n'
    'from collections import defaultdict, Counter\n'
    'from math import comb\n'
    'from time import perf_counter\n'
    'from functools import lru_cache\n'
    'LENS=[5,10,20,30,40,50,60,70,80,90,100,120]\n'
    'M=max(LENS)\n'
    'p2=[2**r for r in range(3*M+1)]\n'
    'p5=[5**r for r in range(M+1)]\n'
    'p3=[3**b for b in range(2*M+1)]\n'
    'p7=[7**d for d in range(M+1)]\n'
    'steps=[(0,0,2),(1,0,1),(0,1,1),(2,0,1),(-1,0,1),(1,1,1),(3,0,1),(0,2,1)]\n'
    '@lru_cache(maxsize=300000)\n'
    'def tail(a,b,c,d):\n'
    '    v=(2**a)*(3**b)*(5**c)*(7**d)\n'
    '    p=0\n'
    '    while v>=10:\n'
    '        v2=1\n'
    '        for digit in str(v):\n'
    "            if digit!='0':v2*=int(digit)\n"
    '        v=v2;p+=1\n'
    '    return v,p\n'
    '\n'
    'def fromstr(s):\n'
    "    n2,n3,n4,n5,n6,n7,n8,n9=(s.count(x) for x in '23456789')\n"
    '    return n2+2*n4+n6+3*n8,n3+n6+2*n9,n5,n7\n'
    '\n'
    'hits=[];ph=Counter(); start=perf_counter();dp={(0,0):1}\n'
    'counts={L:[0]*10 for L in LENS}; states=Counter(); maxes={L:(0,None) for L in LENS}\n'
    'for n in range(M+1):\n'
    '    for L in LENS:\n'
    '        if L<n:continue\n'
    '        d=L-n; coef=comb(L,d); p7d=p7[d]; cc=[0]*10\n'
    '        maxp,arg=maxes[L]\n'
    '        for (r,b),w in dp.items():\n'
    '            q=(p2[r] if r>=0 else p5[-r])*p3[b]*p7d\n'
    '            if q<10:j=q;pers=1\n'
    '            else:\n'
    '                j,t=tail(*fromstr(str(q)));pers=t+2\n'
    '            cc[j]+=w\n'
    '            if L==M:ph[pers]+=coef*w\n'
    '            if L==M and pers>=14:\n'
    '                minlen=((2*r+3*b+5)//6 if r>=0 else -r+(b+1)//2)+d\n'
    '                hits.append((minlen,r,b,d,q,pers,coef*w))\n'
    '            if pers>maxp:maxp=pers;arg=(r,b,d,q)\n'
    '        for j in range(1,10):counts[L][j]+=coef*cc[j]\n'
    '        states[L]+=len(dp);maxes[L]=(maxp,arg)\n'
    "    if n%20==0:print('progress',n,len(dp),round(perf_counter()-start,2),flush=True)\n"
    '    if n==M:break\n'
    '    new=defaultdict(int)\n'
    '    for (r,b),w in dp.items():\n'
    '        for dr,db,k in steps:new[r+dr,b+db]+=w*k\n'
    '    dp=new\n'
    'for L in LENS:\n'
    '    cc=counts[L];cc[1]-=1\n'
    '    assert sum(cc)==10**L-1\n'
    '    assert states[L]==(L+1)*(8*L*L+13*L+6)//6\n'
    "    print('RESULT',L,states[L],sum(cc[j] for j in (2,6,8))/(10**L-1),maxes[L],cc,flush=True)\n"
    "print('seconds',perf_counter()-start,tail.cache_info(),flush=True)\n"
    '\n'
    'print("HITS",len(hits)); print("MIN",min(hits)); print("ALL",[(l,r,b,d,p) for l,r,b,d,q,p,w in sorted(hits)]); print("MASS14",ph[14],ph[14]/10**120)\n'
    'for l,r,b,d,q,p,w in sorted(hits)[:1]:\n'
    '    s="";a=max(r,0);c=max(-r,0);u,x=divmod(a,3);v,y=divmod(b,2);s="8"*u+"9"*v+"5"*c+"7"*d+{(0,0):"",(1,0):"2",(2,0):"4",(0,1):"3",(1,1):"6",(2,1):"34"}[x,y];s="".join(sorted(s)); print("WITNESS",len(s),s,Counter(s));v=int(s);chain=[v]\n'
    '    while v>=10:\n'
    '        from math import prod\n'
    '        v=prod(int(i) for i in str(v) if i!="0");chain.append(v)\n'
    '    print("CHAIN",len(chain)-1,chain)\n'
),
'Jones_Omega_Run_V.py': (
    '# CornfieldLabs | Jones Omega research run V | Robert W. Jones\n'
    '# AI-assisted exploratory audit; Python 3 standard library, NumPy for sampling.\n'
    'from collections import Counter, defaultdict\n'
    'from math import log2, comb, prod\n'
    'from random import Random\n'
    'import sys,time\n'
    "if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)\n"
    "DIGITS='23456789'\n"
    'STEPS=((0,0,2),(1,0,1),(0,1,1),(2,0,1),(-1,0,1),(1,1,1),(3,0,1),(0,2,1))\n'
    'def J(n):\n'
    '    s=str(n);return prod(int(d)**s.count(d) for d in DIGITS)\n'
    'def exponents(n):\n'
    '    a,b,c,d,e,f,g,h=(str(n).count(x) for x in DIGITS);return a+2*c+e+3*g,b+e+2*h,d,f\n'
    'def value(r,b,d):return (2**r if r>=0 else 5**(-r))*3**b*7**d\n'
    'def chain(n):\n'
    '    out=[n]\n'
    '    while n>=10:n=J(n);out.append(n)\n'
    '    return out\n'
    'def witness(r,b,d):\n'
    '    a=max(r,0); c=max(-r,0); u,x=divmod(a,3); v,y=divmod(b,2)\n'
    "    extra={(0,0):'',(1,0):'2',(2,0):'4',(0,1):'3',(1,1):'6',(2,1):'34'}[x,y]\n"
    "    return ''.join(sorted('8'*u+'9'*v+'5'*c+'7'*d+extra)) or '1'\n"
    'def evaluate(q):\n'
    '    reserves=[];cur=q\n'
    '    for _ in range(3):\n'
    '        a=exponents(cur);reserves.append(min(a)>=1);cur=prod(p**e for p,e in zip((2,3,5,7),a))\n'
    '    while cur>=10:cur=J(cur)\n'
    '    return cur,reserves\n'
    '\n'
    'def exact(lengths=(5,10,20,30,40)):\n'
    '    dp={(0,0):1}; stats={L:([0]*10,[0]*3,0.,0) for L in lengths}\n'
    '    for n in range(max(lengths)+1):\n'
    '        for L in lengths:\n'
    '            if L<n:continue\n'
    '            d=L-n;factor=comb(L,d);C,R,H,S=stats[L];S+=len(dp);den=10**L\n'
    '            for (r,b),w in dp.items():\n'
    '                w*=factor;p=w/den;H-=p*log2(p);j,rs=evaluate(value(r,b,d));C[j]+=w\n'
    '                for i,v in enumerate(rs):R[i]+=w*v\n'
    '            stats[L]=C,R,H,S\n'
    '        if n<max(lengths):\n'
    '            new=defaultdict(int)\n'
    '            for (r,b),w in dp.items():\n'
    '                for x,y,k in STEPS:new[r+x,b+y]+=w*k\n'
    '            dp=new\n'
    '    for L,(C,R,H,S) in stats.items():\n'
    '        C[1]-=1;den=10**L-1;assert sum(C)==den;assert S==(L+1)*(8*L*L+13*L+6)//6\n'
    '        if L==5:\n'
    '            brute=Counter(chain(n)[-1] for n in range(1,10**L));assert all(brute[j]==C[j] for j in range(1,10))\n'
    "        print('EXACT',L,S,sum(C[j] for j in (2,6,8))/den,H,[v/den for v in R],flush=True)\n"
    'def sample(lengths=(120,1000,10000),trials=2000):\n'
    '    import numpy as np\n'
    '    rng=np.random.default_rng(20261211)\n'
    '    for L in lengths:\n'
    '        C=Counter();R=[0]*3\n'
    '        for row in rng.multinomial(L,[.1]*10,size=trials):\n'
    '            n2,n3,n4,n5,n6,n7,n8,n9=map(int,row[2:]);r=n2+2*n4+n6+3*n8-n5;b=n3+n6+2*n9;d=n7\n'
    '            j,rs=evaluate(value(r,b,d));C[j]+=1\n'
    '            for i,v in enumerate(rs):R[i]+=v\n'
    "        print('SAMPLE',L,trials,sum(C[j] for j in (2,6,8))/trials,[v/trials for v in R],flush=True)\n"
    'def search(trials=150000):\n'
    '    rng=Random(20261211);elite=[];best=0;seen=set();hits=[]\n'
    '    for i in range(trials):\n'
    '        if elite and rng.random()<.65:\n'
    '            _,r,b,d=rng.choice(elite);step=rng.choice([1,2,5,10,30,100]);r+=rng.randint(-step,step);b=max(0,b+rng.randint(-step,step));d=max(0,d+rng.randint(-step,step))\n'
    '        else:\n'
    '            scale=rng.choice([30,100,300,1000]);r=rng.randint(-scale//5,3*scale);b=rng.randint(0,2*scale);d=rng.randint(0,scale)\n'
    '        if (r,b,d) in seen:continue\n'
    '        seen.add((r,b,d));q=value(r,b,d);ch=chain(q);p=len(ch)\n'
    '        if p>best and q>=10:\n'
    "            best=p;w=witness(r,b,d);assert len(chain(int(w)))-1==p;hits.append((p,len(w),r,b,d,ch[-1]));print('SEARCH_BEST',hits[-1],flush=True)\n"
    '        if p>=max(8,best-2):\n'
    '            elite.append((p,r,b,d));elite.sort(reverse=True);elite=elite[:120]\n'
    "    print('SEARCH_DONE',len(seen),hits,flush=True)\n"
    '    return hits\n'
    'def entropy_transport(lengths=(10,20,40,60)):\n'
    '    # Count canonical images at stages 2 and 3, and terminal digits.\n'
    '    dp={(0,0):1}; distributions={L:[Counter(),Counter(),Counter()] for L in lengths}\n'
    '    H1={L:0. for L in lengths}\n'
    '    for n in range(max(lengths)+1):\n'
    '        for L in lengths:\n'
    '            if L<n:continue\n'
    '            d=L-n;f=comb(L,d);total=10**L;A,B,C=distributions[L]\n'
    '            for (r,b),w in dp.items():\n'
    '                w*=f;p=w/total;H1[L]-=p*log2(p)\n'
    '                e=exponents(value(r,b,d));x=(e[0]-e[2],e[1],e[3]);A[x]+=w\n'
    '                e=exponents(value(*x));y=(e[0]-e[2],e[1],e[3]);B[y]+=w\n'
    '                j=chain(value(*y))[-1];C[j]+=w\n'
    '        if n<max(lengths):\n'
    '            nxt=defaultdict(int)\n'
    '            for (r,b),w in dp.items():\n'
    '                for x,y,k in STEPS:nxt[r+x,b+y]+=w*k\n'
    '            dp=nxt\n'
    '    for L,Ds in distributions.items():\n'
    '        den=10**L;assert all(sum(D.values())==den for D in Ds)\n'
    '        H=[-sum((w/den)*log2(w/den) for w in D.values()) for D in Ds]\n'
    '        assert all(a>=b-1e-9 for a,b in zip([H1[L]]+H,H))\n'
    "        print('ENTROPY',L,H1[L],H,[len(D) for D in Ds],flush=True)\n"
    '\n'
    'def reserve_obstruction():\n'
    '    for k in (1,2,3,5,10):\n'
    '        # Raw input 210**k, not just its canonical representative 42**k.\n'
    '        n=210**k; e=exponents(n);assert min(e)<k\n'
    "        print('RESERVE_FAIL',k,n,J(n),e,flush=True)\n"
    '\n'
    "if __name__=='__main__':\n"
    '    t=time.perf_counter();exact();sample();entropy_transport();reserve_obstruction();hits=search()\n'
    "    p,l,r,b,d,j=hits[-1];w=witness(r,b,d);ch=chain(int(w));print('FINAL_WITNESS',p,l,r,b,d,j,Counter(w),[len(str(x)) for x in ch],ch[-8:],flush=True)\n"
    "    print('SECONDS',time.perf_counter()-t,flush=True)\n"
),
'Jones_Omega_Run_VII.py': (
    '"""CornfieldLabs | Jones Omega research VII | Robert W. Jones\n'
    'AI-assisted exploratory audit, December 2026. Python 3 + NumPy.\n'
    'Remove digits 0 and 1, empty product 1. Exact counts; spectral diagnostics floating point.\n'
    '"""\n'
    'from collections import Counter, defaultdict\n'
    'from math import comb, prod, log10, sqrt\n'
    'from random import Random\n'
    'import sys, time\n'
    'import numpy as np\n'
    "if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)\n"
    "DIGITS='23456789'\n"
    'STEPS=((0,0,2),(1,0,1),(0,1,1),(2,0,1),(-1,0,1),(1,1,1),(3,0,1),(0,2,1))\n'
    'def J(n):\n'
    '    s=str(n);return prod(int(d)**s.count(d) for d in DIGITS)\n'
    'def exponents(n):\n'
    '    s=str(n); a,b,c,d,e,f,g,h=(s.count(x) for x in DIGITS)\n'
    '    return a+2*c+e+3*g,b+e+2*h,d,f\n'
    'def value(q):\n'
    '    r,b,d=q;return (2**r if r>=0 else 5**(-r))*3**b*7**d\n'
    'def T(q):\n'
    '    a,b,c,d=exponents(value(q));return a-c,b,d\n'
    'def phase(q,mod):\n'
    '    r,b,d=q;return pow(2,r,mod)*pow(3,b,mod)*pow(7,d,mod)%mod\n'
    '\n'
    'def exact_inputs(lengths):\n'
    '    """Separated 2-D polynomial: P=z+R, digit 7 is z."""\n'
    '    dp={(0,0):1};D={L:Counter() for L in lengths}\n'
    '    for n in range(max(lengths)+1):\n'
    '        for L in lengths:\n'
    '            if L<n:continue\n'
    '            d=L-n;f=comb(L,d)\n'
    '            for (r,b),w in dp.items():D[L][(r,b,d)]=w*f\n'
    '        if n<max(lengths):\n'
    '            nxt=defaultdict(int)\n'
    '            for (r,b),w in dp.items():\n'
    '                for x,y,k in STEPS:nxt[r+x,b+y]+=k*w\n'
    '            dp=nxt\n'
    '    return D\n'
    '\n'
    'def diagnostics(joint,den):\n'
    '    A=np.array([[v/den for v in row] for row in joint]);p=A.sum(axis=1);q=A.sum(axis=0);M=len(p)\n'
    '    K=np.divide(A,p[:,None],out=np.tile(q,(M,1)),where=p[:,None]>0)\n'
    '    u=np.ones(M)/M; v=u@K; B=K-np.ones((M,1))@v[None,:]\n'
    '    spec=np.linalg.svd(B,compute_uv=False)[0]\n'
    '    E=lambda p:M*np.sum((p-u)**2)\n'
    '    pc=[sum(row) for row in joint];qc=[sum(row[j] for row in joint) for j in range(M)]\n'
    '    exact_energy=lambda c:(M*sum(x*x for x in c)-den*den)/(den*den)\n'
    '    return exact_energy(pc),exact_energy(qc),sqrt(E(v)),spec,np.max(.5*np.sum(np.abs(K-v),axis=1)),.5*np.sum(np.abs(q-u))\n'
    '\n'
    'def exact_run(lengths=(10,20,40,60),stages=5):\n'
    '    for L,D in exact_inputs(lengths).items():\n'
    '        den=10**L; assert sum(D.values())==den\n'
    '        assert len(D)==(L+1)*(8*L*L+13*L+6)//6\n'
    '        mods=(25,125); units={m:[j for j in range(m) if j%5] for m in mods}; idx={m:{v:i for i,v in enumerate(units[m])} for m in mods}\n'
    '        for k in range(1,stages+1):\n'
    '            nxt=Counter(); joint={m:[[0]*len(units[m]) for _ in units[m]] for m in mods};bad={m:0 for m in mods}\n'
    '            for q,w in D.items():\n'
    '                t=T(q);nxt[t]+=w\n'
    '                for m in mods:\n'
    '                    i=idx[m][phase(q,m)];j=idx[m][phase(t,m)];joint[m][i][j]+=w\n'
    '                    if q[0]<(2 if m==25 else 3):bad[m]+=w\n'
    '            assert sum(nxt.values())==den\n'
    '            for m in mods:\n'
    '                ep,eq,leak,spec,rowtv,tv=diagnostics(joint[m],den)\n'
    '                assert sqrt(eq)<=spec*sqrt(ep)+leak+1e-10\n'
    "                print('EXACT',L,k,m,'support',len(D),'E_in %.8g E_out %.8g leak %.8g norm %.8g rowTV %.8g outTV %.8g bad %.8g'%(ep,eq,leak,spec,rowtv,tv,bad[m]/den),flush=True)\n"
    '            D=nxt\n'
    '\n'
    'def obstruction():\n'
    '    for m in (1,2,3):\n'
    '        mod=5**m; target=pow(2,m,mod);found={};rng=Random(721+m)\n'
    '        for i in range(500000):\n'
    '            q=tuple(rng.randint(15,100) for _ in range(3));t=T(q)\n'
    '            if t[0]<m or min(exponents(value(q)))<1:continue\n'
    '            if phase(t,mod)==target:found.setdefault(phase(q,mod),(q,t))\n'
    '            if len(found)==4*5**(m-1):break\n'
    '        assert len(found)==4*5**(m-1)\n'
    '        for s,(q,t) in found.items():\n'
    '            assert q[0]>=m and t[0]>=m and T(q)==t\n'
    '            assert value(q)%mod==s and value(t)%mod==target\n'
    "        print('OBSTRUCTION',m,'classes',len(found),'draws',i+1,'output suffix',value(next(iter(found.values()))[1])%10**m,'E_in',0,'E_out',len(found)-1,flush=True)\n"
    "        for s,(q,t) in sorted(found.items()):print('CERT',m,s,q,t,flush=True)\n"
    '\n'
    'def trajectory_audit():\n'
    "    q=(29885,19972,4948);w='4'+'7'*4948+'8'*9961+'9'*9986\n"
    '    n=int(w);assert J(n)==value(q);lens=[len(w)];tail=[]\n'
    '    while n>=10:n=J(n);lens.append(len(str(n)));tail.append(n)\n'
    "    print('WITNESS',len(lens)-1,'lengths',lens,'terminal',n,'tail',tail[-9:],flush=True)\n"
    '    lam=.6*log10(2)+.4*log10(3)+.1*log10(7)\n'
    "    print('CONDITIONAL_SCALE',lam,flush=True)\n"
    '\n'
    "if __name__=='__main__':\n"
    '    import argparse\n'
    "    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',nargs='?',default='all',choices=['all','exact','obstruction','audit']);a=p.parse_args();t=time.monotonic()\n"
    "    if a.mode in ('all','obstruction'):obstruction()\n"
    "    if a.mode in ('all','audit'):trajectory_audit()\n"
    "    if a.mode in ('all','exact'):exact_run()\n"
    "    print('SECONDS',time.monotonic()-t)\n"
),
'Jones_Omega_Run_VIII.py': (
    '"""CornfieldLabs | Jones Omega Law research run VIII | Robert W. Jones\n'
    'AI-assisted exploratory mathematical audit, December 2026.\n'
    'Standard library only. Remove 0 and 1; empty product is 1.\n'
    'Exact counts, displayed probabilities/entropy diagnostics rounded.\n'
    'No assertion of an asymptotic theorem from finite data.\n'
    '"""\n'
    'from collections import Counter, defaultdict\n'
    'from functools import lru_cache\n'
    'from math import comb, prod, log2\n'
    'from time import perf_counter\n'
    'import argparse, sys\n'
    "if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)\n"
    "DIGITS='23456789'\n"
    'STEPS=((0,0,2),(1,0,1),(0,1,1),(2,0,1),(-1,0,1),(1,1,1),(3,0,1),(0,2,1))\n'
    'MOD=3125\n'
    '\n'
    'def J(n):\n'
    '    return prod(int(d)**str(n).count(d) for d in DIGITS)\n'
    '\n'
    'def value(q):\n'
    '    r,b,d=q\n'
    '    return (2**r if r>=0 else 5**(-r))*3**b*7**d\n'
    '\n'
    'def raw(n):\n'
    '    s=str(n); a,b,c,d,e,f,g,h=map(s.count,DIGITS)\n'
    '    return a+2*c+e+3*g,b+e+2*h,d,f\n'
    '\n'
    'def transition(q):\n'
    '    a,b,c,d=raw(value(q))\n'
    '    return (a-c,b,d),min(a,b,c,d)\n'
    '\n'
    '@lru_cache(maxsize=200000)\n'
    'def cached(q): return transition(q)\n'
    '\n'
    'def phase(q):\n'
    '    r,b,d=q\n'
    '    return pow(2,r,MOD)*pow(3,b,MOD)*pow(7,d,MOD)%MOD\n'
    '\n'
    'class Stats:\n'
    '    def __init__(self):\n'
    '        self.hist=Counter();self.bad=[0]*6;self.regen=[0]*4;self.min_sum=0;self.mass=0;self.support=0\n'
    '    def add(self,q,w,reserve,z=None):\n'
    '        self.hist[phase(q) if z is None else z]+=w\n'
    '        for m in range(1,6):\n'
    '            if q[0]<m:self.bad[m]+=w\n'
    '        for k in range(1,4):\n'
    '            if reserve>=k:self.regen[k]+=w\n'
    '        self.min_sum+=reserve*w;self.mass+=w;self.support+=1\n'
    '    def report(self,L,k):\n'
    '        den=10**L;assert self.mass==den and sum(self.hist.values())==den\n'
    '        fields=[]\n'
    '        for m in (1,2,3,4,5):\n'
    '            mod=5**m;M=4*5**(m-1);h=Counter()\n'
    '            for z,w in self.hist.items():h[z%mod]+=w\n'
    '            # E = M sum p_i^2 - 1, calculated with exact numerator\n'
    '            e=(M*sum(w*w for w in h.values())-den*den)/(den*den)\n'
    "            fields.append(f'm{m}:E={e:.7g},deficit_bits={log2(1+e):.6f},bad={self.bad[m]/den:.7g}')\n"
    "        print('STAGE',L,k,'support',self.support,'next_reserve>=1,2,3',*[f'{self.regen[j]/den:.8f}' for j in (1,2,3)],'mean_next_reserve',f'{self.min_sum/den:.6f}',*fields,flush=True)\n"
    '\n'
    'def experiment(lengths,stages=6):\n'
    '    dp={(0,0):1};nxt={L:Counter() for L in lengths};stat={L:Stats() for L in lengths}\n'
    '    maxL=max(lengths);p2={r:pow(2,r,MOD) for r in range(-maxL,3*maxL+1)};p3=[pow(3,b,MOD) for b in range(2*maxL+1)];p7=[pow(7,d,MOD) for d in range(maxL+1)]\n'
    '    for n in range(maxL+1):\n'
    '        for L in lengths:\n'
    '            if n>L:continue\n'
    '            d=L-n;f=comb(L,d);st=stat[L];nd=nxt[L];zd=p7[d]\n'
    '            for (r,b),w in dp.items():\n'
    '                q=(r,b,d);t,res=transition(q);w*=f\n'
    '                st.add(q,w,res,p2[r]*p3[b]*zd%MOD);nd[t]+=w\n'
    '        if n<maxL:\n'
    '            new=defaultdict(int)\n'
    '            for (r,b),w in dp.items():\n'
    '                for x,y,k in STEPS:new[r+x,b+y]+=k*w\n'
    '            dp=new\n'
    '    for L in lengths:\n'
    '        D=nxt[L];assert stat[L].support==(L+1)*(8*L*L+13*L+6)//6\n'
    '        stat[L].report(L,1)\n'
    '        for k in range(2,stages+1):\n'
    '            st=Stats();nd=Counter()\n'
    '            for q,w in D.items():\n'
    '                t,res=cached(q);st.add(q,w,res);nd[t]+=w\n'
    '            st.report(L,k);D=nd\n'
    '        terminal=Counter()\n'
    '        for q,w in D.items():\n'
    '            n=value(q)\n'
    '            while n>=10:n=J(n)\n'
    '            terminal[n]+=w\n'
    '        terminal[1]-=1;den=10**L-1;assert sum(terminal.values())==den\n'
    "        print('BASIN',L,'268',sum(terminal[j] for j in (2,6,8))/den,'counts',dict(sorted(terminal.items())),flush=True)\n"
    '\n'
    'def shift_experiment(lengths,H=8):\n'
    '    # Exact collision statistics in local exponent-shift windows of H states.\n'
    '    # For each original q, evaluate phase(T(q+j e1)), j=0,...,H-1.\n'
    '    # Streaming over (b,d) rows avoids a large three-dimensional distribution.\n'
    '    dp={(0,0):1};maxL=max(lengths);mods=(5,25,125)\n'
    '    mass={L:0 for L in lengths};sq={L:Counter() for L in lengths};tv={L:0 for L in lengths};direct={L:{m:Counter() for m in mods} for L in lengths}\n'
    '    for n in range(maxL+1):\n'
    '        rows=defaultdict(dict)\n'
    '        for (r,b),w in dp.items():rows[b][r]=w\n'
    '        for L in lengths:\n'
    '            if n>L:continue\n'
    '            d=L-n;f=comb(L,d)\n'
    '            for b,row in rows.items():\n'
    '                lo=min(row);hi=max(row)\n'
    '                seq=[phase(transition((r,b,d))[0]) for r in range(lo,hi+H)]\n'
    '                # exact total variation between input distribution and its unit translation\n'
    '                tv[L]+=f*sum(abs(row.get(r,0)-row.get(r-1,0)) for r in range(lo,hi+2))\n'
    '                for m in mods:\n'
    '                    a=[z%m for z in seq];hist=Counter(a[:H]);ss=sum(c*c for c in hist.values())\n'
    '                    for i,r in enumerate(range(lo,hi+1)):\n'
    '                        w=row.get(r,0)*f\n'
    '                        sq[L][m]+=w*ss;direct[L][m][a[i]]+=w\n'
    '                        if r<hi:\n'
    '                            x=a[i];ss+=1-2*hist[x];hist[x]-=1\n'
    '                            x=a[i+H];ss+=2*hist[x]+1;hist[x]+=1\n'
    '            mass[L]+=f*sum(dp.values())\n'
    '        if n<maxL:\n'
    '            new=defaultdict(int)\n'
    '            for (r,b),w in dp.items():\n'
    '                for x,y,k in STEPS:new[r+x,b+y]+=k*w\n'
    '            dp=new\n'
    '    from math import sqrt\n'
    '    for L in lengths:\n'
    '        den=10**L;assert mass[L]==den\n'
    '        delta=tv[L]/(2*den)\n'
    '        for m in mods:\n'
    '            M=m-m//5;h=direct[L][m];assert sum(h.values())==den\n'
    '            energy=(M*sum(w*w for w in h.values())-den*den)/(den*den)\n'
    '            win=(M*sq[L][m]-den*H*H)/(den*H*H)\n'
    '            # triangle inequality and Jensen: sqrt(E) <= sqrt(win)+sqrt(2M)*(H-1)*delta/2\n'
    '            bound=sqrt(win)+sqrt(2*M)*(H-1)*delta/2\n'
    '            assert sqrt(energy)<=bound+1e-12\n'
    "            print('SHIFT',L,m,'H',H,'unitTV',f'{delta:.8f}','direct_E',f'{energy:.8f}','window_E',f'{win:.8f}','iid_window_E',f'{(M-1)/H:.8f}','sqrtE_bound',f'{bound:.8f}',flush=True)\n"
    '\n'
    'def audit():\n'
    '    # Verify formula and stopping conventions on all positive inputs below 10000.\n'
    '    for n in range(1,10000):\n'
    '        a,b,c,d=raw(n);q=(a-c,b,d);x=J(n);assert x==2**a*3**b*5**c*7**d\n'
    '        assert J(x)==J(value(q))\n'
    "    print('AUDIT 9999 exact operator/quotient checks passed')\n"
    '    # Corrected illustrative trajectory: 2789 has digit product 1008.\n'
    "    q=(29885,19972,4948);n=int('4'+'7'*4948+'8'*9961+'9'*9986);assert J(n)==value(q)\n"
    '    k=0\n'
    '    while n>=10:n=J(n);k+=1\n'
    "    assert (k,n)==(20,2);print('AUDIT persistence 20 verified')\n"
    '\n'
    "if __name__=='__main__':\n"
    "    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['exact','shift','audit','all'],default='all',nargs='?');p.add_argument('--lengths',nargs='+',type=int);args=p.parse_args();start=perf_counter()\n"
    "    if args.mode in ('audit','all'):audit()\n"
    "    if args.mode in ('exact','all'):experiment(tuple(args.lengths or [20,40,80,120]))\n"
    "    if args.mode in ('shift','all'):shift_experiment(tuple(args.lengths or [20,40,80]))\n"
    "    print('SECONDS',perf_counter()-start,flush=True)\n"
),
'Jones_Omega_Run_VI_Standalone.py': (
    '"""CornfieldLabs | Jones Omega research VI | Robert W. Jones\n'
    'AI-assisted exploratory audit. Python 3 + NumPy. Digit products exact.\n'
    'Neutral digits 0 and 1; empty product 1. Uses internal Run V seeds.\n'
    '"""\n'
    'from collections import Counter, defaultdict\n'
    'from math import log2, comb, prod\n'
    'from random import Random\n'
    'import sys,time\n'
    "if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)\n"
    "DIGITS='23456789'\n"
    'STEPS=((0,0,2),(1,0,1),(0,1,1),(2,0,1),(-1,0,1),(1,1,1),(3,0,1),(0,2,1))\n'
    'def J(n):\n'
    '    s=str(n);return prod(int(d)**s.count(d) for d in DIGITS)\n'
    'def exponents(n):\n'
    '    a,b,c,d,e,f,g,h=(str(n).count(x) for x in DIGITS);return a+2*c+e+3*g,b+e+2*h,d,f\n'
    'def value(r,b,d):return (2**r if r>=0 else 5**(-r))*3**b*7**d\n'
    'def chain(n):\n'
    '    out=[n]\n'
    '    while n>=10:n=J(n);out.append(n)\n'
    '    return out\n'
    'def witness(r,b,d):\n'
    '    a=max(r,0); c=max(-r,0); u,x=divmod(a,3); v,y=divmod(b,2)\n'
    "    extra={(0,0):'',(1,0):'2',(2,0):'4',(0,1):'3',(1,1):'6',(2,1):'34'}[x,y]\n"
    "    return ''.join(sorted('8'*u+'9'*v+'5'*c+'7'*d+extra)) or '1'\n"
    '\n'
    'import numpy as np\n'
    'from collections import Counter\n'
    'from random import Random\n'
    'from math import prod\n'
    'import time\n'
    'P=(2,3,5,7)\n'
    'def raw(e):return prod(p**a for p,a in zip(P,e))\n'
    'def qex(e):return e[0]-e[2],e[1],e[3]\n'
    'def block_counterexample(m=100,trials=100):\n'
    '    rng=Random(610);target=prod(d**m for d in range(2,10))\n'
    '    for _ in range(trials):\n'
    "        block=''.join(str(rng.randrange(10)) for _ in range(m));c=Counter(block)\n"
    "        tail=''.join(d*(m-c[d]) for d in '0123456789')\n"
    "        n=int('1'+block+tail);assert J(n)==target\n"
    "    print('ENTROPY_COUNTEREXAMPLE',m,trials,exponents(int('1'+''.join(str(d)*m for d in range(10)))),len(str(target)),flush=True)\n"
    'def sample():\n'
    '    rng=np.random.default_rng(2026121106)\n'
    '    for L,T in [(120,4000),(1000,4000),(10000,1500),(50000,200)]:\n'
    '        counts=Counter(); reserves=[0]*6; positive=[0]*6; mins=[0]*6; res=[Counter() for _ in range(6)]; pers=Counter()\n'
    '        for row in rng.multinomial(L,[.1]*10,size=T):\n'
    '            a,b,c,d,e,f,g,h=map(int,row[2:]); z=(a+2*c+e+3*g,b+e+2*h,d,f); q=qex(z); ch=chain(raw(z));counts[ch[-1]]+=1;pers[len(ch)]+=1\n'
    '            for i in range(6):\n'
    '                reserves[i]+=min(z)>=1;mins[i]+=min(z);positive[i]+=q[0]>=2\n'
    '                v=value(*q)\n'
    '                if q[0]>=2:res[i][v%100]+=1\n'
    '                z=exponents(v);q=qex(z)\n'
    '        def tv(c):\n'
    '            s=sum(c.values());return None if not s else .5*sum(abs(c.get(j,0)/s-.05) for j in range(0,100,4) if j%5)\n'
    "        print('SAMPLE',L,T,'terminal',dict(sorted(counts.items())),'persistence',dict(sorted(pers.items())),'reserves',reserves,'mean_min',[round(x/T,3) for x in mins],'eligible',positive,'suffix_TV',[None if tv(x) is None else round(tv(x),5) for x in res],flush=True)\n"
    'def search(trials=5000):\n'
    '    rng=Random(2026121107);seen=set();elites=[];best=0;bestq=None\n'
    '    seeds=[(740,1433,920),(695,1379,887),(681,1377,894)]\n'
    '    for i in range(trials):\n'
    '        if i<len(seeds):q=seeds[i]\n'
    '        elif elites and rng.random()<.70:\n'
    '            _,_,q0=rng.choice(elites); step=rng.choice((1,3,10,30,100,300));q=(q0[0]+rng.randint(-step,step),max(0,q0[1]+rng.randint(-step,step)),max(0,q0[2]+rng.randint(-step,step)))\n'
    '        else:\n'
    '            s=rng.choice((200,500,1000,2000,3000));q=(rng.randint(-s//5,3*s),rng.randint(0,2*s),rng.randint(0,s))\n'
    '        if q in seen:continue\n'
    '        seen.add(q);n=value(*q);c=chain(n);p=len(c) if n>=10 else 1\n'
    '        if p>best:\n'
    '            best=p;bestq=q;w=witness(*q);assert J(int(w))==n;assert len(chain(int(w)))-1==p\n'
    "            print('SEARCH_BEST',p,len(w),q,c[-1],[len(str(x)) for x in chain(int(w))],flush=True)\n"
    '        if p>=max(10,best-2):\n'
    '            elites.append((p,-len(str(n)),q));elites.sort(reverse=True);elites=elites[:180]\n'
    "    print('SEARCH_END',trials,len(seen),best,bestq,flush=True)\n"
    '\n'
    'from math import comb\n'
    'from collections import defaultdict\n'
    '\n'
    'def replay():\n'
    '    rng=np.random.default_rng(2026121106)\n'
    '    for L,T in [(120,4000),(1000,4000),(10000,1500),(50000,200)]:\n'
    '        rows=rng.multinomial(L,[.1]*10,size=T)\n'
    '        if L!=50000:continue\n'
    '        best=0\n'
    '        for i,row in enumerate(rows):\n'
    '            a,b,c,d,e,f,g,h=map(int,row[2:]); z=(a+2*c+e+3*g,b+e+2*h,d,f);q=qex(z);p=len(chain(raw(z)))\n'
    '            if p>best:best=p;bestq=q;bestz=z;index=i\n'
    '        n=value(*bestq);w=witness(*bestq);ch=chain(int(w));assert J(int(w))==n\n'
    "        print('SAMPLE_BEST',index,best,bestz,bestq,len(w),len(ch)-1,ch[-1],[len(str(x)) for x in ch],ch[-9:],flush=True)\n"
    "        open('omega_vi_witness.txt','w').write('Canonical coordinates '+str(bestq)+'\\nPersistence '+str(len(ch)-1)+'\\nInput '+w+'\\nExact chain:\\n'+'\\n'.join(map(str,ch))+'\\n')\n"
    '\n'
    'def exact_translation(lengths=(10,20,40,60)):\n'
    '    dp={(0,0):1};Ds={L:[Counter() for _ in range(4)] for L in lengths}\n'
    '    for n in range(max(lengths)+1):\n'
    '        for L in lengths:\n'
    '            if L<n:continue\n'
    '            d=L-n;f=comb(L,d)\n'
    '            for (r,b),w in dp.items():\n'
    '                q=(r,b,d)\n'
    '                for D in Ds[L]:\n'
    '                    D[q]+=w*f;q=qex(exponents(value(*q)))\n'
    '        if n<max(lengths):\n'
    '            nxt=defaultdict(int)\n'
    '            for (r,b),w in dp.items():\n'
    '                for x,y,k in STEPS:nxt[r+x,b+y]+=w*k\n'
    '            dp=nxt\n'
    '    for L,dist in Ds.items():\n'
    '        out=[];den=10**L\n'
    '        for D in dist:\n'
    '            assert sum(D.values())==den\n'
    '            keys=D.keys()|{(r+1,b,d) for r,b,d in D}\n'
    '            delta=sum(abs(D.get((r,b,d),0)-D.get((r-1,b,d),0)) for r,b,d in keys)/(2*den)\n'
    '            bad=sum(w for (r,b,d),w in D.items() if r<2)/den\n'
    '            out.append((len(D),round(delta,8),round(bad,8)))\n'
    "        print('EXACT_TRANSLATION',L,out,flush=True)\n"
    '\n'
    "if __name__=='__main__':\n"
    '    import argparse\n'
    '    parser=argparse.ArgumentParser(description=__doc__)\n'
    "    parser.add_argument('mode', choices=['all','sample','search','exact','replay','counterexample'], default='all', nargs='?')\n"
    "    parser.add_argument('--trials', type=int, default=5000)\n"
    '    args=parser.parse_args()\n'
    '    t=time.monotonic()\n'
    "    if args.mode in ('all','counterexample'):block_counterexample()\n"
    "    if args.mode in ('all','sample'):sample()\n"
    "    if args.mode in ('all','search'):search(args.trials)\n"
    "    if args.mode in ('all','replay'):replay()\n"
    "    if args.mode in ('all','exact'):exact_translation()\n"
    "    print('SECONDS',time.monotonic()-t,flush=True)\n"
),
}

if __name__=="__main__":historical_main()
