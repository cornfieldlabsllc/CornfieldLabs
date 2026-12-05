#!/usr/bin/env python3
# CornfieldLabs Rhizome OS 1.0 | The Geometry of Discovery
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
"""A general-purpose research operating environment (not a machine/boot OS).
Native typed first-order proof kernel, exact arithmetic, conservative definitions,
finite countermodels, proof search, persistent research and trusted tool adapters.
No external packages, LLM, network, or pretense of universal theorem discovery.
Python 3.10+. Read README for logic, trust boundary and operational limits.
The harvest becomes the seed. The seed becomes the harvest.
"""
from __future__ import annotations
import argparse, hashlib, itertools, json, math, os, sqlite3, subprocess, sys, tempfile, time
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter

VERSION='rhizome-os-1.0'; KERNEL='rhizome-fol-1.0'

def need(x,msg='invalid object'):
    if not x: raise ValueError(msg)
def freeze(x):
    return tuple(map(freeze,x)) if isinstance(x,(list,tuple)) else x
def enc(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(x): return hashlib.sha256(enc(x).encode()).hexdigest()
def filehash(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):
    def pairs(xs):
        d={}
        for k,v in xs: need(k not in d,'duplicate JSON key');d[k]=v
        return d
    return json.loads(Path(p).read_text(encoding='utf8'),object_pairs_hook=pairs)
def show(x): print(json.dumps(x,indent=2,sort_keys=True),flush=True)
def save(p,x):
    with Path(p).open('x',encoding='utf8') as f: f.write(json.dumps(x,indent=2,sort_keys=True)+'\n')
def V(n,s): return ('v',n,s)
def R(n): return ('q',str(Q(n)))
def N(n): return ('n',n)
def F(n,*a): return ('f',n,*a)
def P(n,*a): return ('p',n,*a)
def E(a,b): return ('eq',a,b)
def I(a,b): return ('imp',a,b)
def A(v,b): return ('all',v,b)
def X(v,b): return ('ex',v,b)
BOT=('false',)
def neg(x): return I(x,BOT)
def node(x): return isinstance(x,tuple) and bool(x) and isinstance(x[0],str)
def ident(x): return isinstance(x,str) and x.isidentifier()
def free(x):
    if not node(x):return set()
    if x[0]=='v':return {x}
    if x[0] in ('all','ex'):return free(x[2])-{x[1]}
    return set().union(*(free(y) for y in x[1:]))
def variables(x):
    if not node(x):return set()
    if x[0]=='v':return {x}
    return set().union(*(variables(y) for y in x[1:]))
def fresh(s,used):
    i=0
    while V('_r'+str(i),s) in used:i+=1
    return V('_r'+str(i),s)
def sub(x,v,t):
    if not node(x):return x
    if x==v:return t
    if x[0] in ('all','ex'):
        b,body=x[1:]
        if b==v:return x
        if b in free(t) and v in free(body):
            w=fresh(b[2],variables(body)|variables(t)|{v,b});body=sub(body,b,w);b=w
        return (x[0],b,sub(body,v,t))
    return tuple(sub(y,v,t) if node(y) else y for y in x)
def subst_many(x,ps,args):
    # Simultaneous substitution via fresh temporary variables.
    used=variables(x)|set(ps)|set().union(*(variables(a) for a in args));tmp=[]
    for v in ps:
        w=fresh(v[2],used);used.add(w);tmp.append(w);x=sub(x,v,w)
    for w,a in zip(tmp,args):x=sub(x,w,a)
    return x

def alpha(x,env=()):
    if not node(x):return x
    if x[0]=='v':
        for i,v in enumerate(reversed(env)):
            if v==x:return ('bound',i,x[2])
        return x
    if x[0] in ('all','ex'):return (x[0],x[1][2],alpha(x[2],env+(x[1],)))
    return tuple(alpha(y,env) if node(y) else y for y in x)
def same(x,y):return alpha(x)==alpha(y)

# ---- Universal vocabulary and conservative definitions -------------------
BUILTIN={'add':(('Rat','Rat'),'Rat'),'mul':(('Rat','Rat'),'Rat'),'neg':(('Rat',),'Rat'),
         'succ':(('Nat',),'Nat'),'nadd':(('Nat','Nat'),'Nat'),'nmul':(('Nat','Nat'),'Nat')}
class Theory:
    """Many-sorted classical FOL, all sorts nonempty. Rat and Nat standard.
    Other sorts uninterpreted. Definition order is significant and acyclic.
    Nonlogical axioms are explicit assumptions, never silently trusted facts.
    """
    def __init__(self,spec):
        need(isinstance(spec,dict) and set(spec)<= {'name','sorts','functions','predicates','definitions','axioms'},'theory schema')
        self.spec=spec;self.id=digest(spec);self.sorts={'Rat','Nat'}
        for s in spec.get('sorts',[]):need(ident(s) and s not in self.sorts,'sort');self.sorts.add(s)
        self.fn=dict(BUILTIN);self.pred={'lt':('Rat','Rat'),'nlt':('Nat','Nat')};self.defs={};self.axioms={}
        for n,sg in spec.get('functions',{}).items():
            need(ident(n) and n not in self.fn and n not in self.pred and len(sg)==2,'function');a,b=sg;need(all(s in self.sorts for s in [*a,b]),'signature');self.fn[n]=(tuple(a),b)
        for n,a in spec.get('predicates',{}).items():
            need(ident(n) and n not in self.fn and n not in self.pred and all(s in self.sorts for s in a),'predicate');self.pred[n]=tuple(a)
        for d in spec.get('definitions',[]):
            n=d['name'];ps=freeze(d['params']);body=freeze(d['body']);kind=d['kind']
            need(ident(n) and n not in self.fn and n not in self.pred and len(set(ps))==len(ps),'definition name/parameters')
            for p in ps:need(self.term(p) in self.sorts and p[0]=='v','parameter')
            need(free(body)<=set(ps),'definition free variable')
            sig=tuple(p[2] for p in ps)
            if kind=='function':self.fn[n]=(sig,self.term(body))
            elif kind=='predicate':self.form(body);self.pred[n]=sig
            else:raise ValueError('definition kind')
            self.defs[n]=(ps,body)
        for n,a in spec.get('axioms',{}).items():
            need(ident(n),'axiom name');a=freeze(a);self.form(a);need(not free(a),'axiom must be closed');self.axioms[n]=self.expand(a)
    def term(self,t):
        need(node(t),'term');op=t[0]
        if op=='v':need(len(t)==3 and ident(t[1]) and t[2] in self.sorts,'variable');return t[2]
        if op=='q':need(len(t)==2 and isinstance(t[1],str) and str(Q(t[1]))==t[1],'canonical rational');return 'Rat'
        if op=='n':need(len(t)==2 and type(t[1]) is int and t[1]>=0,'natural');return 'Nat'
        need(op=='f' and len(t)>=2 and t[1] in self.fn,'function term');a,b=self.fn[t[1]]
        need(tuple(self.term(x) for x in t[2:])==a,'function arguments');return b
    def form(self,p):
        need(node(p),'formula');op=p[0]
        if op=='false':need(len(p)==1);return
        if op=='eq':need(len(p)==3 and self.term(p[1])==self.term(p[2]),'typed equality');return
        if op=='p':need(len(p)>=2 and p[1] in self.pred and tuple(self.term(x) for x in p[2:])==self.pred[p[1]],'predicate');return
        if op in ('and','or','imp'):
            need(len(p)==3);self.form(p[1]);self.form(p[2]);return
        if op in ('all','ex'):
            need(len(p)==3 and self.term(p[1]) in self.sorts and p[1][0]=='v','binder');self.form(p[2]);return
        raise ValueError('unknown formula: '+op)
    def expand(self,x):
        if not node(x):return x
        if x[0] in ('p','f') and x[1] in self.defs:
            ps,b=self.defs[x[1]];return self.expand(subst_many(b,ps,tuple(self.expand(t) for t in x[2:])))
        return tuple(self.expand(y) if node(y) else y for y in x)
    def closed(self,p):p=freeze(p);self.form(p);need(not free(p),'objective must be closed');return self.expand(p)

# ---- Exact arithmetic, normal forms and Jones spectral order -------------
def scalar(t):
    if t[0]=='q':return Q(t[1])
    if t[0]=='n':return t[1]
    if t[0]!='f' or t[1] not in BUILTIN:return None
    vs=[scalar(x) for x in t[2:]]
    if any(v is None for v in vs):return None
    op=t[1]
    if op in ('add','nadd'):return vs[0]+vs[1]
    if op in ('mul','nmul'):return vs[0]*vs[1]
    if op=='neg':return -vs[0]
    return vs[0]+1

def poly(t,sort):
    """Sparse commutative polynomial, monomials are sorted opaque term keys.
    Valid for standard Nat/Rat; treating uninterpreted subterms as independent
    indeterminates is sound, though incomplete. No division by variables.
    """
    k=scalar(t)
    if k is not None:return {():Q(k)} if k else {}
    if t[0]!='f' or t[1] not in BUILTIN:return {(enc(t),):Q(1)}
    op=t[1];a=poly(t[2],sort)
    if op=='neg':return {k:-v for k,v in a.items()}
    b={():Q(1)} if op=='succ' else poly(t[3],sort);out=Counter()
    if op in ('add','nadd','succ'):
        out.update(a);out.update(b)
    elif op in ('mul','nmul'):
        for k,v in a.items():
            for j,w in b.items():out[tuple(sorted(k+j))]+=v*w
    else:raise ValueError('arithmetic operation')
    return {k:v for k,v in out.items() if v}

def arithmetic(T,p):
    if p[0]=='eq':
        a,b=p[1:];s=T.term(a)
        return s in ('Rat','Nat') and poly(a,s)==poly(b,s)
    if p[0]=='p' and p[1] in ('lt','nlt'):
        a,b=map(scalar,p[2:]);return a is not None and b is not None and a<b
    return False

def spectral(atoms):
    """Finite signed measure on nonnegative rational q. Exact ramp transform.
    Piecewise linear S(a)=sum w(q-a)_+. Breakpoints plus a=0 certify S>=0.
    Identity 2 int S = sum w q^2, with exact trapezoidal area.
    """
    a=[(Q(x),Q(w)) for x,w in atoms];need(all(x>=0 for x,w in a),'spectral support')
    xs=sorted({Q(0),*(x for x,w in a)});vals=[sum((w*max(x-t,Q(0)) for x,w in a),Q(0)) for t in xs]
    area=sum(((b-c)*(v+w)/2 for c,b,v,w in zip(xs,xs[1:],vals,vals[1:])),Q(0));mom=[sum((w*x**k for x,w in a),Q(0)) for k in range(3)]
    need(vals[0]==mom[1] and 2*area==mom[2],'spectral identity')
    return {'type':'EXACT_FINITE_SIGNED_MEASURE','breakpoints':list(map(str,xs)),'ramp':list(map(str,vals)),'moments':list(map(str,mom)),'area':str(area),'cone_member':all(v>=0 for v in vals)}

# ---- Small native proof kernel -----------------------------------------
class Kernel:
    def __init__(self,T,lemmas=None):self.T=T;self.lemmas=lemmas or {};self.used=set();self.axioms=set();self.nodes=0
    def check(self,g,p,ctx=()):
        T=self.T;T.form(g);need(isinstance(p,dict) and isinstance(p.get('rule'),str),'proof node');self.nodes+=1
        r=p['rule'];c=ctx
        def child(goal,key='proof',context=c):self.check(goal,p[key],context)
        def formula(key):v=freeze(p[key]);T.form(v);return T.expand(v)
        def term(key):v=freeze(p[key]);T.term(v);return T.expand(v)
        if r=='hyp':need(any(same(g,h) for h in c),'hypothesis absent')
        elif r=='axiom':
            n=p['name'];need(n in T.axioms and same(g,T.axioms[n]),'axiom mismatch');self.axioms.add(n)
        elif r=='lemma':
            n=p['id'];need(n in self.lemmas and same(g,self.lemmas[n]['goal']),'lemma mismatch');self.used.add(n);self.axioms.update(self.lemmas[n]['axioms'])
        elif r=='refl':need(g[0]=='eq' and same(g[1],g[2]),'reflexivity')
        elif r=='arith':need(arithmetic(T,g),'arithmetic certificate failed')
        elif r=='imp_i':need(g[0]=='imp');child(g[2],context=c+(g[1],))
        elif r=='mp':a=formula('premise');child(I(a,g),'fn');child(a,'arg')
        elif r=='and_i':need(g[0]=='and');child(g[1],'left');child(g[2],'right')
        elif r in ('and_l','and_r'):
            a=formula('other');child(('and',g,a) if r=='and_l' else ('and',a,g))
        elif r in ('or_l','or_r'):need(g[0]=='or');child(g[1 if r=='or_l' else 2])
        elif r=='or_e':
            a,b=formula('left'),formula('right');child(('or',a,b),'split');child(g,'case_l',c+(a,));child(g,'case_r',c+(b,))
        elif r=='false_e':child(BOT)
        elif r=='raa':child(BOT,context=c+(neg(g),))
        elif r=='all_i':
            need(g[0]=='all');v=term('eigen');need(v[0]=='v' and T.term(v)==g[1][2] and v not in free(g) and all(v not in free(h) for h in c),'universal eigenvariable');child(sub(g[2],g[1],v))
        elif r=='all_e':
            a=formula('universal');t=term('term');need(a[0]=='all' and T.term(t)==a[1][2] and same(g,sub(a[2],a[1],t)),'universal instantiation');child(a)
        elif r=='ex_i':
            need(g[0]=='ex');t=term('term');need(T.term(t)==g[1][2],'existential witness');child(sub(g[2],g[1],t))
        elif r=='ex_e':
            a=formula('existential');v=term('eigen');need(a[0]=='ex' and v[0]=='v' and T.term(v)==a[1][2] and v not in free(g)|free(a) and all(v not in free(h) for h in c),'existential eigenvariable');child(a,'witness');child(g,'case',c+(sub(a[2],a[1],v),))
        elif r=='eq_sub':
            a,b=term('left'),term('right');v=term('variable');pattern=formula('pattern');need(v[0]=='v' and T.term(a)==T.term(b)==v[2] and same(g,sub(pattern,v,b)),'equality substitution');child(E(a,b),'equality');child(sub(pattern,v,a),'instance')
        elif r=='induction':
            need(g[0]=='all' and g[1][2]=='Nat','natural induction');v,b=g[1:];child(sub(b,v,N(0)),'base');child(A(v,I(b,sub(b,v,F('succ',v)))),'step')
        else:raise ValueError('unknown proof rule: '+r)
    def verify(self,g,p):
        g=self.T.closed(g);self.check(g,p);return {'kernel':KERNEL,'nodes':self.nodes,'dependencies':sorted(self.used),'axioms':sorted(self.axioms),'scope':'FROM_DECLARED_AXIOMS' if self.axioms else 'NATIVE_STANDARD_STRUCTURES_AND_LOGIC'}

# ---- Bounded proof search; every success independently checked -----------
class Exhausted(Exception):pass
class Search:
    def __init__(self,T,lemmas,depth,fuel):self.T=T;self.lemmas=lemmas;self.depth=depth;self.fuel=fuel;self.visited=0;self.blocked={};self.active=set()
    def tick(self):
        self.visited+=1
        if self.visited>self.fuel:raise Exhausted
    def terms(self,g,c):
        out={R(0),R(1),N(0),N(1)}
        def walk(x,bound=()):
            if not node(x):return
            if x[0] in ('all','ex'):walk(x[2],bound+(x[1],));return
            if x[0] in ('f','v','q','n') and not (free(x)&set(bound)):out.add(x)
            for y in x[1:]:walk(y,bound)
        for x in (g,*c):walk(x)
        for n,(a,b) in self.T.fn.items():
            if not a:out.add(F(n))
        # Extend the term vocabulary on larger slices, with a finite per-slice
        # cap growing with the search budget. No claim of complete enumeration.
        cap=max(8,math.isqrt(self.fuel)//2)
        base=sorted(out,key=lambda x:(len(enc(x)),enc(x)))
        if self.depth>=5:
            for name,(args,_sort) in sorted(self.T.fn.items()):
                if not args:continue
                pools=[[t for t in base if self.T.term(t)==s] for s in args]
                for ts in itertools.islice(itertools.product(*pools),cap):
                    out.add(F(name,*ts))
                    if len(out)>=len(base)+cap:break
                if len(out)>=len(base)+cap:break
        return sorted(out,key=lambda x:(len(enc(x)),enc(x)))
    def prove(self,g,c=(),d=None):
        if d is None:d=self.depth
        self.tick()
        if d<0:return None
        key=(alpha(g),tuple(alpha(x) for x in c))
        if key in self.active:return None
        self.active.add(key)
        try:return self._prove(g,c,d)
        finally:self.active.remove(key)
    def _prove(self,g,c,d):
        T=self.T
        if any(same(g,x) for x in c):return {'rule':'hyp'}
        if g[0]=='eq' and same(g[1],g[2]):return {'rule':'refl'}
        if arithmetic(T,g):return {'rule':'arith'}
        known=[(x,{'rule':'hyp'}) for x in c]+[(x,{'rule':'axiom','name':n}) for n,x in T.axioms.items()]+[(v['goal'],{'rule':'lemma','id':n}) for n,v in self.lemmas.items()]
        for x,p in known:
            if same(g,x):return p
        if d==0:return None
        def go(x,ctx=c):return self.prove(x,ctx,d-1)
        if g[0]=='all':
            v=fresh(g[1][2],variables(g)|set().union(*(variables(h) for h in c)));p=go(sub(g[2],g[1],v))
            if p:return {'rule':'all_i','eigen':v,'proof':p}
            if g[1][2]=='Nat':
                p=go(sub(g[2],g[1],N(0)));q=go(A(g[1],I(g[2],sub(g[2],g[1],F('succ',g[1]))))) if p else None
                if p and q:return {'rule':'induction','base':p,'step':q}
        if g[0]=='imp':
            p=go(g[2],c+(g[1],))
            if p:return {'rule':'imp_i','proof':p}
        if g[0]=='and':
            a=go(g[1]);b=go(g[2]) if a else None
            if a and b:return {'rule':'and_i','left':a,'right':b}
        if g[0]=='or':
            for i,r in ((1,'or_l'),(2,'or_r')):
                p=go(g[i])
                if p:return {'rule':r,'proof':p}
        terms=self.terms(g,c)
        if g[0]=='ex':
            # Nonempty-sort semantics supplies an arbitrary fresh element.
            terms=[fresh(g[1][2],variables(g)|set().union(*(variables(h) for h in c))),*terms]
            for t in terms:
                if T.term(t)==g[1][2]:
                    p=go(sub(g[2],g[1],t))
                    if p:return {'rule':'ex_i','term':t,'proof':p}
        # Forward decomposition and bounded universal instantiation. No
        # intermediate statement becomes a fact without a proof tree.
        queue=list(known);seen=set();maxinst=max(1,d)
        while queue:
            self.tick();x,p=queue.pop(0);k=alpha(x)
            if k in seen:continue
            seen.add(k)
            if same(g,x):return p
            if x==BOT:return {'rule':'false_e','proof':p}
            if x[0]=='and':
                queue.extend([(x[1],{'rule':'and_l','other':x[2],'proof':p}),(x[2],{'rule':'and_r','other':x[1],'proof':p})])
            elif x[0]=='all' and maxinst>0:
                for t in terms:
                    if T.term(t)==x[1][2]:queue.append((sub(x[2],x[1],t),{'rule':'all_e','universal':x,'term':t,'proof':p}))
            elif x[0]=='imp' and same(x[2],g):
                a=go(x[1])
                if a:return {'rule':'mp','premise':x[1],'fn':p,'arg':a}
                self.blocked[enc(x[1])]=x[1]
            elif x[0]=='eq' and g[0]=='eq' and same(x[1],g[2]) and same(x[2],g[1]):
                v=fresh(T.term(x[1]),variables(g)|variables(x));return {'rule':'eq_sub','left':x[1],'right':x[2],'variable':v,'pattern':E(v,x[1]),'equality':p,'instance':{'rule':'refl'}}
        # Classical reasoning is sound but incomplete search. Avoid immediate
        # recursion on the same goal and discharge temporary assumptions.
        if g!=BOT:
            p=go(BOT,c+(neg(g),))
            if p:return {'rule':'raa','proof':p}
        return None
    def run(self,g):
        try:p=self.prove(g)
        except Exhausted:p=None
        return p,{'visited':self.visited,'depth':self.depth,'fuel':self.fuel,'open_premises':list(self.blocked.values())[:100]}

# ---- Finite model finder: exact on pure uninterpreted finite language ----
def model_signature(T,g):
    usedf=set();usedp=set();sorts=set()
    def scan(x):
        if not node(x):return
        if x[0]=='v':sorts.add(x[2])
        elif x[0]=='f':usedf.add(x[1]);a,b=T.fn[x[1]];sorts.update((*a,b))
        elif x[0]=='p':usedp.add(x[1]);sorts.update(T.pred[x[1]])
        elif x[0] in ('q','n'):sorts.add('Rat' if x[0]=='q' else 'Nat')
        for y in x[1:]:scan(y)
    for x in (g,*T.axioms.values()):scan(x)
    if sorts&{'Rat','Nat'}:return None
    return sorted(sorts),sorted(usedf),sorted(usedp)
def tuple_index(args,sorts,sizes):
    i=0
    for v,s in zip(args,sorts):i=i*sizes[s]+v
    return i

def eval_model(p,T,m,env=None):
    env={} if env is None else env
    def t(x):
        if x[0]=='v':return env[x]
        a,b=T.fn[x[1]];idx=tuple_index([t(y) for y in x[2:]],a,m['sizes']);return m['functions'][x[1]][idx]
    op=p[0]
    if op=='false':return False
    if op=='eq':return t(p[1])==t(p[2])
    if op=='p':return list(map(t,p[2:])) in m['true'][p[1]]
    if op in ('all','ex'):
        vals=(eval_model(p[2],T,m,env|{p[1]:i}) for i in range(m['sizes'][p[1][2]]));return all(vals) if op=='all' else any(vals)
    a=eval_model(p[1],T,m,env);b=eval_model(p[2],T,m,env)
    return (a and b) if op=='and' else (a or b) if op=='or' else (not a or b)
def check_model(T,g,m):
    sig=model_signature(T,g);need(sig is not None,'unsupported finite model');ss,fs,ps=sig
    need(set(m['sizes'])==set(ss) and all(type(v) is int and v>=1 for v in m['sizes'].values()),'domain sizes')
    need(set(m['functions'])==set(fs) and set(m['true'])==set(ps),'model signature')
    for f in fs:
        a,b=T.fn[f];v=m['functions'][f];need(len(v)==math.prod(m['sizes'][s] for s in a) and all(type(i) is int and 0<=i<m['sizes'][b] for i in v),'function table')
    for p in ps:
        for row in m['true'][p]:need(len(row)==len(T.pred[p]) and all(type(i) is int and 0<=i<m['sizes'][s] for i,s in zip(row,T.pred[p])),'relation tuple')
    need(all(eval_model(a,T,m) for a in T.axioms.values()) and not eval_model(g,T,m),'not a countermodel');return True

def models(T,g,size,budget,offset=0):
    sig=model_signature(T,g)
    if sig is None:return None,{'supported':False,'checked':0,'exhaustive':False}
    ss,fs,ps=sig;checked=0;remaining=offset
    for ns in (ns for layer in range(1,size+1) for ns in itertools.product(range(1,layer+1),repeat=len(ss)) if max(ns,default=1)==layer):
        sizes=dict(zip(ss,ns));flen=[math.prod(sizes[s] for s in T.fn[f][0]) for f in fs];plen=[math.prod(sizes[s] for s in T.pred[p]) for p in ps];bits=sum(plen)
        # Finite slice memory protection scales with budget. Skipping a large
        # table is explicitly reported, never treated as exhaustive.
        if sum(flen)+bits>max(32,budget):return None,{'supported':True,'checked':checked,'exhaustive':False,'resource':'function/relation table too large for this slice'}
        bases=[sizes[T.fn[f][1]] for f,l in zip(fs,flen) for _ in range(l)];count=math.prod(bases)*(1<<bits)
        if remaining>=count:remaining-=count;continue
        rows=[(p,list(itertools.product(*(range(sizes[s]) for s in T.pred[p])))) for p in ps]
        for idx in range(remaining,count):
            if checked>=budget:return None,{'supported':True,'checked':checked,'exhaustive':False}
            checked+=1;mask=idx&((1<<bits)-1);code=idx>>bits;flat=[]
            for base in bases:code,d=divmod(code,base);flat.append(d)
            funcs={};i=0
            for f,l in zip(fs,flen):funcs[f]=flat[i:i+l];i+=l
            true={};i=0
            for p,rs in rows:true[p]=[list(r) for j,r in enumerate(rs,i) if mask>>j&1];i+=len(rs)
            m={'sizes':sizes,'functions':funcs,'true':true}
            if all(eval_model(a,T,m) for a in T.axioms.values()) and not eval_model(g,T,m):check_model(T,g,m);return m,{'supported':True,'checked':checked,'exhaustive':False}
        remaining=0
    return None,{'supported':True,'checked':checked,'exhaustive':True}

# ---- Discovery: exact synthesis of new reusable laws --------------------
def cost(t):return (1+sum(cost(x) for x in t[2:])) if t[0]=='f' else 0

def discover(T,generation,budget):
    """Enumerate generated expression trees; compare their exact normal forms.
    Select a strict cost reduction, universally quantify its variables and
    emit a kernel proof. The grammar is explicit; no historical novelty claim.
    Seed candidates are generic variables and rational constants, not a target law.
    """
    import random
    rng=random.Random(generation);vs=[V('x','Rat'),V('y','Rat'),V('w','Rat')];pool=vs+[R(0),R(1),R(2),R(-1)];best={};wins=[]
    def key(t):return tuple(sorted(poly(t,'Rat').items()))
    for t in pool:best[key(t)]=t
    for i in range(budget):
        a,b=rng.choice(pool),rng.choice(pool);op=rng.choice(('add','mul','neg'));t=F(op,a) if op=='neg' else F(op,a,b)
        if cost(t)>8+generation.bit_length():continue
        k=key(t);old=best.get(k)
        if old is not None and cost(old)!=cost(t):
            x,y=sorted((old,t),key=cost,reverse=True);used=sorted(free(x)|free(y));g=E(x,y);proof={'rule':'arith'}
            for v in reversed(used):g=A(v,g);proof={'rule':'all_i','eigen':v,'proof':proof}
            # Avoid a vacuous ground example, require a reusable variable law.
            if used and any(mon for mon,coef in k):
                cert=Kernel(T).verify(g,proof);wins.append((cost(x)-cost(y),g,proof,cert))
        if old is None or cost(t)<cost(old):best[k]=t
        if i%3==0:pool.append(t)
    wins.sort(key=lambda v:(-v[0],enc(v[1])))
    return wins,{'candidates':budget,'distinct_normal_forms':len(best),'strict_laws_found':len(wins),'generation':generation}

def data_summary(points):
    """Exact descriptive statistics and rational least-squares fit.
    This is evidence about supplied data, not a causal or predictive theorem.
    """
    a=[(Q(x),Q(y)) for x,y in points];n=len(a);need(n>0,'empty sample')
    x=sum(p[0] for p in a)/n;y=sum(p[1] for p in a)/n
    xx=sum((p[0]-x)**2 for p in a);xy=sum((p[0]-x)*(p[1]-y) for p in a)
    b=xy/xx if xx else None;c=y-b*x if b is not None else None
    sse=sum((v-(c+b*u))**2 for u,v in a) if b is not None else None
    return {'type':'EXACT_DESCRIPTIVE_DATA','n':n,'mean_x':str(x),'mean_y':str(y),'slope':None if b is None else str(b),'intercept':None if c is None else str(c),'sse':None if sse is None else str(sse),'scope':'sample arithmetic; no causal or generalization claim'}

def linear_system(matrix,rhs):
    """Exact rational row reduction with transformation matrix and residual check."""
    a=[list(map(Q,row)) for row in matrix];b=list(map(Q,rhs));m=len(a);need(m>0 and len(b)==m,'matrix rows');n=len(a[0]);need(n>0 and all(len(row)==n for row in a),'matrix columns')
    z=[row+[v] for row,v in zip(a,b)];u=[[Q(i==j) for j in range(m)] for i in range(m)];piv=[];k=0
    for j in range(n):
        i=next((i for i in range(k,m) if z[i][j]),None)
        if i is None:continue
        z[k],z[i]=z[i],z[k];u[k],u[i]=u[i],u[k];v=z[k][j];z[k]=[x/v for x in z[k]];u[k]=[x/v for x in u[k]]
        for i in range(m):
            if i==k:continue
            v=z[i][j]
            if v:z[i]=[x-v*y for x,y in zip(z[i],z[k])];u[i]=[x-v*y for x,y in zip(u[i],u[k])]
        piv.append(j);k+=1
        if k==m:break
    original=[row+[v] for row,v in zip(a,b)]
    need([[sum(w*x for w,x in zip(row,col)) for col in zip(*original)] for row in u]==z,'row transformation mismatch')
    bad=next((i for i,row in enumerate(z) if not any(row[:n]) and row[-1]),None)
    if bad is not None:
        return {'type':'EXACT_INCONSISTENT_LINEAR_SYSTEM','rank':len(piv),'left_null_witness':list(map(str,u[bad])),'nonzero_residual':str(z[bad][-1])}
    particular=[Q(0)]*n
    for i,j in enumerate(piv):particular[j]=z[i][-1]
    freecols=[j for j in range(n) if j not in piv];basis=[]
    for j in freecols:
        v=[Q(0)]*n;v[j]=1
        for i,k in enumerate(piv):v[k]=-z[i][j]
        basis.append(v)
    def mv(v):return [sum(x*y for x,y in zip(row,v)) for row in a]
    need(mv(particular)==b and all(mv(v)==[0]*m for v in basis),'solution witness')
    return {'type':'EXACT_LINEAR_SYSTEM','rank':len(piv),'particular':list(map(str,particular)),'nullspace':[list(map(str,v)) for v in basis],'rref':[[str(x) for x in row] for row in z],'row_transform':[[str(x) for x in row] for row in u]}


# ---- Zero Phi inspired persistent store ----------------------------------
# All mathematical content is immutable by ID; status may be quarantined.
# This is digital persistence, not experimental physical Zero Phi memory.
SCHEMA='''
CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY,v TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS theories(id TEXT PRIMARY KEY,spec TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY,body TEXT NOT NULL,status TEXT NOT NULL,attempt INTEGER NOT NULL DEFAULT 0,result TEXT);
CREATE TABLE IF NOT EXISTS facts(id TEXT PRIMARY KEY,theory TEXT NOT NULL,goal TEXT NOT NULL,proof TEXT NOT NULL,receipt TEXT NOT NULL,status TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY AUTOINCREMENT,kind TEXT NOT NULL,body TEXT NOT NULL,prev TEXT NOT NULL,hash TEXT NOT NULL);
'''
class OS:
    def __init__(self,path):
        self.path=Path(path);self.path.parent.mkdir(parents=True,exist_ok=True)
        self.db=sqlite3.connect(self.path,timeout=30);self.db.row_factory=sqlite3.Row
        self.db.execute('PRAGMA journal_mode=WAL');self.db.execute('PRAGMA synchronous=FULL');self.db.executescript(SCHEMA)
        pin={'version':VERSION,'kernel':KERNEL,'source':filehash(__file__)}
        with self.db:
            row=self.db.execute("SELECT v FROM meta WHERE k='pin'").fetchone()
            if row:need(json.loads(row[0])==pin,'software pin changed; export using old version and migrate by replay into fresh database')
            else:self.db.execute('INSERT INTO meta VALUES (?,?)',('pin',enc(pin)))
    def close(self):self.db.close()
    def event(self,kind,body):
        r=self.db.execute('SELECT hash FROM events ORDER BY seq DESC LIMIT 1').fetchone();prev=r[0] if r else 'GENESIS';h=digest([prev,kind,body]);self.db.execute('INSERT INTO events(kind,body,prev,hash) VALUES (?,?,?,?)',(kind,enc(body),prev,h))
    def add_theory(self,spec):
        T=Theory(spec)
        with self.db:
            self.db.execute('INSERT OR IGNORE INTO theories VALUES (?,?)',(T.id,enc(spec)));self.event('THEORY',{'id':T.id})
        return T.id
    def extend(self,tid,patch):
        """Explicit signature/definition/axiom extension. No old declaration
        can be replaced. Recheck old active theorems and remap lemma IDs.
        The user is responsible for truth/consistency of new declared axioms.
        """
        import copy
        old=self.theory(tid);spec=copy.deepcopy(old.spec);need(set(patch)<= {'name','sorts','functions','predicates','definitions','axioms'},'extension schema')
        if 'name' in patch:spec['name']=patch['name']
        spec.setdefault('sorts',[]).extend(patch.get('sorts',[]))
        for key in ('functions','predicates','axioms'):
            d=spec.setdefault(key,{});v=patch.get(key,{});need(not set(d)&set(v),'cannot redefine '+key);d.update(v)
        spec.setdefault('definitions',[]).extend(patch.get('definitions',[]));new=Theory(spec);need(new.id!=tid,'no extension');active=self.checked_facts(tid)
        rows={r['id']:r for r in self.db.execute("SELECT * FROM facts WHERE theory=? AND status='VERIFIED'",(tid,))};remap={}
        def remap_proof(x):
            if isinstance(x,list):return [remap_proof(y) for y in x]
            if isinstance(x,dict):
                z={k:remap_proof(v) for k,v in x.items()}
                if z.get('rule')=='lemma':z['id']=remap[z['id']]
                return z
            return x
        with self.db:
            self.db.execute('BEGIN IMMEDIATE');self.db.execute('INSERT OR IGNORE INTO theories VALUES (?,?)',(new.id,enc(spec)))
            while rows:
                ready=[r for r in rows.values() if set(json.loads(r['receipt'])['dependencies'])<=set(remap)];need(ready,'extension dependency')
                for r in ready:
                    i,_=self.admit(new.id,json.loads(r['goal']),remap_proof(json.loads(r['proof'])));remap[r['id']]=i;del rows[r['id']]
            self.event('THEORY_EXTENSION',{'source':tid,'target':new.id,'replayed_facts':remap,'new_axioms':sorted(patch.get('axioms',{}))})
        return {'theory':new.id,'replayed_facts':remap,'new_axioms':sorted(patch.get('axioms',{}))}
    def theory(self,tid):
        r=self.db.execute('SELECT spec FROM theories WHERE id=?',(tid,)).fetchone();need(r is not None,'theory not found');T=Theory(json.loads(r[0]));need(T.id==tid,'theory hash');return T
    def add(self,body):
        need(isinstance(body,dict) and isinstance(body.get('kind'),str),'job')
        kind=body['kind']
        if kind=='prove':self.theory(body['theory']).closed(body['goal'])
        elif kind=='discover':self.theory(body['theory'])
        elif kind=='spectral':spectral(body['atoms'])
        elif kind=='data':data_summary(body['points'])
        elif kind=='linear':linear_system(body['matrix'],body['rhs'])
        elif kind=='native':
            need(isinstance(body.get('pins'),dict) and body['pins'] and isinstance(body.get('argv'),list) and all(isinstance(v,str) for v in body['argv']),'native job')
            need(all(Path(x).is_absolute() for x in body['pins']) and body['argv'] and body['argv'][0] in body['pins'],'absolute source pins')
            need(all(filehash(x)==h for x,h in body['pins'].items()),'native pin')
        else:raise ValueError('unknown job kind')
        i=digest(body)
        with self.db:
            self.db.execute('INSERT OR IGNORE INTO jobs(id,body,status) VALUES (?,?,?)',(i,enc(body),'OPEN'));self.event('OBJECTIVE',{'id':i,'body':body})
        return i
    def checked_facts(self,tid):
        """Replay all active facts in dependency order before use. The database
        is not a trust oracle. Reject cyclic/invalid/quarantined dependencies."""
        T=self.theory(tid);rows={r['id']:r for r in self.db.execute("SELECT * FROM facts WHERE theory=? AND status='VERIFIED'",(tid,))};done={};active=set()
        def visit(i):
            if i in done:return
            need(i in rows and i not in active,'missing or cyclic fact');active.add(i);r=rows[i];g=freeze(json.loads(r['goal']));p=json.loads(r['proof']);rec=json.loads(r['receipt'])
            need(i==digest([tid,g,p]),'fact hash')
            # Determine actual dependencies from proof syntax rather than trusting receipt.
            refs=set()
            def walk(x):
                if isinstance(x,dict):
                    if x.get('rule')=='lemma':refs.add(x['id'])
                    for v in x.values():walk(v)
                elif isinstance(x,list):
                    for v in x:walk(v)
            walk(p)
            for j in refs:visit(j)
            freshrec=Kernel(T,done).verify(g,p);need(freshrec==rec,'receipt mismatch');done[i]={'goal':T.closed(g),'axioms':rec['axioms'],'receipt':rec};active.remove(i)
        for i in rows:visit(i)
        return done
    def admit(self,tid,g,p):
        T=self.theory(tid);g=freeze(g);lemmas=self.checked_facts(tid);rec=Kernel(T,lemmas).verify(g,p);i=digest([tid,g,p]);r=self.db.execute('SELECT status FROM facts WHERE id=?',(i,)).fetchone();need(not r or r[0]=='VERIFIED','quarantined fact cannot be readmitted')
        self.db.execute('INSERT OR IGNORE INTO facts VALUES (?,?,?,?,?,?)',(i,tid,enc(g),enc(p),enc(rec),'VERIFIED'));self.event('ADMISSION',{'id':i,'receipt':rec});return i,rec
    def step(self,trust=False):
        # Transaction held throughout a slice; interrupt rolls back, leaving the
        # same immutable objective pending. Single-writer via SQLite lock.
        self.db.execute('BEGIN IMMEDIATE')
        try:
            r=next((row for row in self.db.execute("SELECT * FROM jobs WHERE status='OPEN' ORDER BY attempt,id") if trust or json.loads(row['body'])['kind']!='native'),None)
            if not r:self.db.commit();return None
            i=r['id'];b=json.loads(r['body']);need(digest(b)==i,'objective hash');attempt=r['attempt']+1;kind=b['kind'];status='OPEN';out={}
            if kind=='prove':
                T=self.theory(b['theory']);g=T.closed(b['goal']);lem=self.checked_facts(T.id)
                # Interleave resource growth, rather than a global fixed budget.
                s=Search(T,lem,2+math.isqrt(attempt),256*attempt)
                try:p,stats=s.run(g)
                except RecursionError:p,stats=None,{'visited':s.visited,'open_premises':[],'resource':'Python recursion limit'}
                out={'search':stats}
                if p:
                    candidate=digest([T.id,freeze(b['goal']),p]);old=self.db.execute('SELECT status FROM facts WHERE id=?',(candidate,)).fetchone()
                    if old and old[0]=='QUARANTINED':status='NEEDS_REVIEW';out['reason']='same proof quarantined; explicit independent replacement required'
                    else:
                        fid,rec=self.admit(T.id,b['goal'],p);status='PROVED';out.update(fact=fid,receipt=rec)
                else:
                    size=1+math.isqrt(attempt);prior=json.loads(r['result']) if r['result'] else {};offset=prior.get('model_cursor',0)
                    m,ms=models(T,g,size,256*attempt,offset);out['models']=ms;out['model_cursor']=offset+ms['checked']
                    if m:status='REFUTED';out['countermodel']=m
                    # Only closed necessary subgoals are queued as research, not
                    # as assertions. A failed premise may be an invalid route.
                    if status=='OPEN':
                        for f in stats['open_premises']:
                            if not free(f) and not same(f,g):
                                subjob={'kind':'prove','theory':T.id,'goal':f,'category':b.get('category','research')}
                                j=digest(subjob);self.db.execute('INSERT OR IGNORE INTO jobs(id,body,status) VALUES (?,?,?)',(j,enc(subjob),'OPEN'))
            elif kind=='discover':
                T=self.theory(b['theory']);wins,out=discover(T,attempt,64*attempt);out['new_facts']=[]
                existing={alpha(v['goal']) for v in self.checked_facts(T.id).values()}
                for gain,g,p,rec in wins:
                    if alpha(g) in existing:continue
                    fid,rec=self.admit(T.id,g,p);out['new_facts'].append({'id':fid,'operation_reduction':gain});existing.add(alpha(g))
                    if len(out['new_facts'])>=3:break # per-slice admission quota, not campaign cap
                # A discovery job is intentionally perpetual unless suspended.
            elif kind=='spectral':out=spectral(b['atoms']);status='COMPUTED'
            elif kind=='data':out=data_summary(b['points']);status='COMPUTED'
            elif kind=='linear':out=linear_system(b['matrix'],b['rhs']);status='COMPUTED'
            elif kind=='native':
                if not trust:raise ValueError('native execution requires --trust-native; these are not sandboxed processes')
                need(all(filehash(x)==h for x,h in b['pins'].items()),'native source changed')
                try:
                    with tempfile.TemporaryDirectory(prefix='rhizome_native_') as work:
                        z=subprocess.run([sys.executable,*b['argv']],cwd=work,timeout=5*attempt,capture_output=True,text=True)
                    out={'type':'EXTERNAL_OBSERVATION_ONLY','returncode':z.returncode,'stdout':z.stdout[-16000:],'stderr':z.stderr[-16000:],'timeout_seconds':5*attempt};status='OBSERVED' if z.returncode==0 else 'NEEDS_REVIEW'
                except subprocess.TimeoutExpired:out={'type':'TIMEOUT_REQUEUE','timeout_seconds':5*attempt}
            self.db.execute('UPDATE jobs SET status=?,attempt=?,result=? WHERE id=?',(status,attempt,enc(out),i));self.event('SLICE',{'id':i,'attempt':attempt,'status':status,'result':out});self.db.commit();return {'id':i,'kind':kind,'attempt':attempt,'status':status,'result':out}
        except BaseException:self.db.rollback();raise
    def quarantine(self,i,reason):
        with self.db:
            self.db.execute('BEGIN IMMEDIATE');rows=list(self.db.execute('SELECT id,receipt FROM facts'));need(i in {r['id'] for r in rows},'unknown fact');bad={i}
            while True:
                nxt=bad|{r['id'] for r in rows if bad&set(json.loads(r['receipt'])['dependencies'])}
                for ev in self.db.execute("SELECT body FROM events WHERE kind='THEORY_EXTENSION'"):
                    for parent,child in json.loads(ev[0])['replayed_facts'].items():
                        if parent in bad:nxt.add(child)
                if nxt==bad:break
                bad=nxt
            for j in bad:self.db.execute("UPDATE facts SET status='QUARANTINED' WHERE id=?",(j,))
            for r in self.db.execute("SELECT id,result FROM jobs WHERE status='PROVED'").fetchall():
                if json.loads(r['result']).get('fact') in bad:self.db.execute("UPDATE jobs SET status='OPEN',result=NULL WHERE id=?",(r['id'],))
            self.event('QUARANTINE',{'facts':sorted(bad),'reason':reason});return sorted(bad)
    def status(self):
        return {'version':VERSION,'theories':self.db.execute('SELECT count(*) FROM theories').fetchone()[0],'jobs':dict(self.db.execute('SELECT status,count(*) FROM jobs GROUP BY status').fetchall()),'facts':dict(self.db.execute('SELECT status,count(*) FROM facts GROUP BY status').fetchall()),'events':self.db.execute('SELECT count(*) FROM events').fetchone()[0]}
    def audit(self):
        prev='GENESIS';n=0
        for r in self.db.execute('SELECT * FROM events ORDER BY seq'):
            need(r['prev']==prev and r['hash']==digest([prev,r['kind'],json.loads(r['body'])]),'event chain');prev=r['hash'];n+=1
        ts=[r[0] for r in self.db.execute('SELECT id FROM theories')];facts=sum(len(self.checked_facts(t)) for t in ts);jobs=0
        for r in self.db.execute('SELECT * FROM jobs'):
            b=json.loads(r['body']);need(digest(b)==r['id'],'job hash');o=json.loads(r['result']) if r['result'] else {};s=r['status'];jobs+=1
            if s=='PROVED':
                f=self.checked_facts(b['theory']);need(o['fact'] in f and same(self.theory(b['theory']).closed(b['goal']),f[o['fact']]['goal']),'job proof mismatch')
            elif s=='REFUTED':T=self.theory(b['theory']);check_model(T,T.closed(b['goal']),o['countermodel'])
            elif s=='COMPUTED':
                fresh=spectral(b['atoms']) if b['kind']=='spectral' else data_summary(b['points']) if b['kind']=='data' else linear_system(b['matrix'],b['rhs']);need(o==fresh,'computed evidence mismatch')
            elif s not in ('OPEN','OBSERVED','NEEDS_REVIEW','SUSPENDED'):raise ValueError('unknown status')
        return {'status':'PASS','event_chain':n,'verified_facts':facts,'jobs_checked':jobs,'external_observations':'not mathematical certificates'}
    def export(self):
        self.audit();return {'schema':VERSION,'theories':[json.loads(r[0]) for r in self.db.execute('SELECT spec FROM theories')],'jobs':[json.loads(r[0]) for r in self.db.execute('SELECT body FROM jobs')],'facts':[dict(r) for r in self.db.execute('SELECT * FROM facts ORDER BY rowid')],'scope':'migration replays active certificates; scheduling history stays in old DB'}
    def migrate(self,x):
        # New database only; no quarantined facts are promoted. Job statuses
        # are regenerated rather than copied. Theory hashes must match.
        need(self.status()['events']==0,'migration requires empty database')
        for t in x['theories']:self.add_theory(t)
        pending=[r for r in x['facts'] if r['status']=='VERIFIED']
        with self.db:
            while pending:
                ids={r[0] for r in self.db.execute("SELECT id FROM facts WHERE status='VERIFIED'")};ready=[r for r in pending if set(json.loads(r['receipt'])['dependencies'])<=ids];need(ready,'missing migration dependency')
                for r in ready:
                    i,_=self.admit(r['theory'],json.loads(r['goal']),json.loads(r['proof']));need(i==r['id'],'migration identity');pending.remove(r)
        for b in x['jobs']:self.add(b)
        return self.audit()

# ---- Native adapter bridge and general-purpose demonstration ------------
def native_job(root,script,args,category):
    root=Path(root).resolve();p=(root/script).resolve();need(p.is_file() and root in p.parents,'native source')
    # Pin Python sources under the selected suite; subprocess is NOT sandboxed.
    pins={str(f.resolve()):filehash(f) for f in root.rglob('*.py') if '__pycache__' not in f.parts and not f.is_symlink()};need(str(p) in pins,'native source pin')
    return {'kind':'native','category':category,'argv':[str(p),*args],'pins':pins}

def demos():
    x,y,z=V('x','Rat'),V('y','Rat'),V('z','Rat');n=V('n','Nat')
    a,b=V('a','Object'),V('b','Object');a0=F('origin')
    algebra={'name':'exact_algebra','definitions':[{'name':'square','kind':'function','params':[x],'body':F('mul',x,x)}]}
    logic={'name':'generic_logic','sorts':['Object'],'predicates':{'P':['Object'],'Q':['Object'],'R':['Object']},'functions':{'origin':[[],'Object']},'axioms':{'link':A(a,I(P('P',a),P('Q',a))),'link2':A(a,I(P('Q',a),P('R',a)))}}
    graph={'name':'graph_theory','sorts':['Vertex'],'predicates':{'edge':['Vertex','Vertex']},'axioms':{}}
    v,w,u=[V(s,'Vertex') for s in ('v','w','u')]
    geometry={'name':'abstract_geometry','sorts':['Point'],'predicates':{'incident':['Point','Point']},'axioms':{'symmetric':A(V('p','Point'),A(V('q','Point'),I(P('incident',V('p','Point'),V('q','Point')),P('incident',V('q','Point'),V('p','Point')))))}}
    p,q=V('p','Point'),V('q','Point')
    jobs=[(algebra,A(x,A(y,E(F('square',F('add',x,y)),F('add',F('add',F('square',x),F('mul',R(2),F('mul',x,y))),F('square',y))))),'algebra'),
          ({'name':'natural_arithmetic'},A(n,E(F('nadd',n,N(0)),n)),'number_theory'),
          (logic,A(a,I(P('P',a),P('R',a))),'logic'),
          (geometry,A(p,A(q,I(P('incident',p,q),P('incident',q,p)))),'geometry'),
          (graph,A(v,A(w,A(u,I(('and',P('edge',v,w),P('edge',w,u)),P('edge',v,u))))),'graph_theory'),
          ({'name':'generic_existence','sorts':['Entity']},X(V('e','Entity'),E(V('e','Entity'),V('e','Entity'))),'logic')]
    return jobs

def init_demo(os_):
    ids=[]
    for t,g,c in demos():ids.append(os_.add({'kind':'prove','theory':os_.add_theory(t),'goal':g,'category':c}))
    ids.append(os_.add({'kind':'spectral','category':'spectral_geometry','atoms':[['0','1'],['1','-2'],['2','1']]}))
    ids.append(os_.add({'kind':'data','category':'experimental_science','points':[['0','1'],['1','3'],['2','5'],['3','7']]}))
    ids.append(os_.add({'kind':'linear','category':'engineering','matrix':[['1','2','3'],['2','4','6']],'rhs':['4','8']}))
    return ids

def selftest():
    import copy
    T=Theory({'name':'kernel_checks','sorts':['U'],'predicates':{'P':['U']}});v=V('v','U');w=V('w','U');n=V('n','Nat');q=V('q','Rat')
    # Prove natural induction in the native standard-Nat semantics.
    g=A(n,E(F('nadd',n,N(0)),n));ip={'rule':'induction','base':{'rule':'arith'},'step':{'rule':'all_i','eigen':n,'proof':{'rule':'imp_i','proof':{'rule':'arith'}}}};Kernel(T).verify(g,ip)
    # Existential elimination and equality substitution are checked explicitly.
    g=I(X(v,P('P',v)),X(w,P('P',w)));proof={'rule':'imp_i','proof':{'rule':'ex_e','existential':X(v,P('P',v)),'eigen':v,'witness':{'rule':'hyp'},'case':{'rule':'ex_i','term':v,'proof':{'rule':'hyp'}}}};Kernel(T).verify(g,proof)
    # A capture-avoiding substitution must leave the replacement variable free.
    need(w in free(sub(A(w,E(v,w)),v,w)),'capture avoidance')
    # Reject false polynomial, forged assumption, invalid eigenvariable, and
    # substitution with the wrong sort. No trust in a supplied verdict.
    bad=[(A(q,E(q,R(0))),{'rule':'all_i','eigen':q,'proof':{'rule':'arith'}}),(P('P',v),{'rule':'hyp'}),(I(P('P',v),A(w,P('P',w))),{'rule':'imp_i','proof':{'rule':'all_i','eigen':v,'proof':{'rule':'hyp'}}}),(E(R(0),R(1)),{'rule':'refl'})]
    rejected=0
    for g,p in bad:
        try:Kernel(T).check(g,p)
        except ValueError:rejected+=1
        else:raise AssertionError('false proof accepted')
    need(rejected==len(bad),'adversarial check')
    FT=Theory({'name':'function_model','sorts':['U'],'functions':{'f':[['U'],'U']}});g=A(v,E(F('f',v),v));m,_=models(FT,g,2,32);need(m is not None and check_model(FT,g,m),'function countermodel')
    need(linear_system([[1,1],[2,2]],[1,3])['type']=='EXACT_INCONSISTENT_LINEAR_SYSTEM','inconsistent system')
    with tempfile.TemporaryDirectory() as d:
        db=Path(d)/'field.sqlite';o=OS(db);ids=init_demo(o);ledger=[]
        for _ in range(20):
            s=o.step()
            if not s:break
            ledger.append({'kind':s['kind'],'status':s['status']})
            if all(o.db.execute('SELECT status FROM jobs WHERE id=?',(i,)).fetchone()[0]!='OPEN' for i in ids):break
        st=o.status();need(st['jobs'].get('PROVED',0)==5 and st['jobs'].get('REFUTED',0)>=1 and st['jobs'].get('COMPUTED')==3,'demo outcomes '+str(st))
        # Explicit reusable theorem admission and dependent proof.
        tid=o.add_theory({'name':'inheritance'});g=E(R(2),R(2))
        with o.db:
            f,_=o.admit(tid,g,{'rule':'arith'});child,_=o.admit(tid,g,{'rule':'lemma','id':f})
        extension=o.extend(tid,{'definitions':[{'name':'double','kind':'function','params':[q],'body':F('add',q,q)}]});need(len(extension['replayed_facts'])==2,'extension replay')
        need(o.audit()['status']=='PASS');o.close();o=OS(db);need(o.audit()['status']=='PASS','reopen')
        need(set(o.quarantine(f,'selftest'))=={f,child,*extension['replayed_facts'].values()},'cascade')
        exp=o.export();o.close();new=OS(Path(d)/'migrated.sqlite');a=new.migrate(exp);need(a['status']=='PASS','migration');new.close()
    wins,meta=discover(Theory({'name':'synthesis'}),2,256);need(bool(wins),'synthesis found no law')
    return {'status':'PASS','demo':st,'ledger':ledger,'invalid_proofs_rejected':rejected,'induction':'PASS','function_countermodel':'PASS','inconsistent_linear_system':'PASS','existential_elimination':'PASS','capture_avoidance':'PASS','checkpoint_recovery':'PASS','quarantine_cascade':'PASS','theory_extension_replay':'PASS','migration_replay':'PASS','discovery':meta,'example_discovery':{'goal':wins[0][1],'operations_saved':wins[0][0]}}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--db',default='rhizome.sqlite');s=p.add_subparsers(dest='cmd',required=True)
    for c in ('init','status','audit','demo','selftest','jobs','facts','doctor'):s.add_parser(c)
    a=s.add_parser('theory');a.add_argument('file')
    a=s.add_parser('submit');a.add_argument('file')
    a=s.add_parser('extend');a.add_argument('theory');a.add_argument('file')
    a=s.add_parser('admit');a.add_argument('file',help='JSON theory ID, goal, proof')
    a=s.add_parser('verify-proof');a.add_argument('file',help='Standalone JSON theory specification, closed goal, and proof; no stored lemmas')
    a=s.add_parser('run');a.add_argument('--steps',type=int,default=0,help='0 = no campaign cap');a.add_argument('--trust-native',action='store_true')
    a=s.add_parser('quarantine');a.add_argument('id');a.add_argument('--reason',required=True)
    a=s.add_parser('suspend');a.add_argument('id')
    a=s.add_parser('resume');a.add_argument('id')
    a=s.add_parser('export');a.add_argument('file')
    a=s.add_parser('migrate');a.add_argument('file')
    a=s.add_parser('native');a.add_argument('root');a.add_argument('script');a.add_argument('args',nargs=argparse.REMAINDER)
    a=s.add_parser('spectral');a.add_argument('file')
    args=p.parse_args()
    if args.cmd=='selftest':show(selftest());return
    if args.cmd=='verify-proof':
        v=read(args.file);show(Kernel(Theory(v['theory'])).verify(v['goal'],v['proof']));return
    if args.cmd=='doctor':
        show({'version':VERSION,'kernel':KERNEL,'implemented':['many-sorted first-order logic','standard rational and natural arithmetic','natural induction rule','acyclic definitions','declared axiom theories','finite model certificates','polynomial law synthesis','exact finite spectral order','exact linear systems','descriptive sample regression','persistent job scheduler','theory extension and replay','trusted native subprocess adapters'],'not_implemented':['complete set theory or dependent type theory library','general analysis/analytic continuation proof library','general arithmetic geometry library','unrestricted semantic theory invention','complete proof search','independent formal verification of this kernel','automatic certification of arbitrary external verifiers','BSD or other Millennium Prize solution'],'trust':'Declared axioms remain assumptions. External outputs are observations; only native proof certificates can enter theorem memory.','operational_limits':'No default global campaign cap. Finite CPU/memory/disk, Python recursion, per-slice budgets, explicit user interruptions and unsupported semantics remain.'});return
    if args.cmd=='spectral':show(spectral(read(args.file)));return
    o=OS(args.db)
    try:
        if args.cmd in ('init','status'):show(o.status())
        elif args.cmd=='audit':show(o.audit())
        elif args.cmd=='jobs':show([dict(r) for r in o.db.execute('SELECT * FROM jobs ORDER BY attempt,id')])
        elif args.cmd=='facts':show([dict(r) for r in o.db.execute('SELECT * FROM facts ORDER BY rowid')])
        elif args.cmd=='theory':show({'theory':o.add_theory(read(args.file))})
        elif args.cmd=='submit':show({'id':o.add(read(args.file))})
        elif args.cmd=='extend':show(o.extend(args.theory,read(args.file)))
        elif args.cmd=='admit':
            v=read(args.file)
            with o.db:i,r=o.admit(v['theory'],v['goal'],v['proof'])
            show({'id':i,'receipt':r})
        elif args.cmd=='demo':show({'objectives':init_demo(o)})
        elif args.cmd=='quarantine':show({'quarantined':o.quarantine(args.id,args.reason)})
        elif args.cmd in ('suspend','resume'):
            with o.db:
                old,new=('OPEN','SUSPENDED') if args.cmd=='suspend' else ('SUSPENDED','OPEN');need(o.db.execute('UPDATE jobs SET status=? WHERE id=? AND status=?',(new,args.id,old)).rowcount==1,'job state');o.event(args.cmd.upper(),{'id':args.id})
            show(o.status())
        elif args.cmd=='export':save(args.file,o.export())
        elif args.cmd=='migrate':show(o.migrate(read(args.file)))
        elif args.cmd=='native':show({'id':o.add(native_job(args.root,args.script,args.args,'native_research'))})
        elif args.cmd=='run':
            need(args.steps>=0,'steps');n=0
            try:
                while not args.steps or n<args.steps:
                    r=o.step(args.trust_native)
                    if r is None:show({'status':'IDLE_NO_ELIGIBLE_OBJECTIVES','note':'Native jobs require --trust-native'});break
                    show(r);n+=1
            except KeyboardInterrupt:show({'status':'INTERRUPTED_CHECKPOINT_PRESERVED','slices':n})
            show(o.status())
    finally:o.close()
if __name__=='__main__':main()
