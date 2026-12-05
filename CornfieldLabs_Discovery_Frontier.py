#!/usr/bin/env python3
# CornfieldLabs Discovery Frontier 1.0 | The Living Mathematics
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0/
# Commercial licensing: CornfieldLabsllc@gmail.com
"""Standalone research companion to Open Genesis and Tomorrow Engine.

Three exact algorithm-synthesis laboratories: sparse integer polynomial circuits,
reachability elimination policies, and modular power circuits. New circuits and
policies are constructed per instance; no LLM, network or external dependencies.
A small typed interpreter supports recursively composable, learned DAG macros.
Formal polynomial and power certificates use independent symbolic interpreters.
Graph policies preserve the Warshall invariant for every finite directed graph;
individual outputs are checked by independent graph traversal. No claim of
world-first discovery, foundation-free computation or universal performance.

Commands: demo, selftest, verify FILE, replay FILE, identity,
export FILE --out NEW.py, discover JOB.
Python 3.10+. Search budgets and benchmark seeds are explicit. Timing is local,
not a portable performance guarantee. Only load trusted JSON of reasonable size.
The harvest becomes the seed. The seed becomes the harvest.
"""
from __future__ import annotations
import argparse
from collections import defaultdict, Counter
import hashlib
import itertools
import json
import math
import random
import statistics
import time
from pathlib import Path

VERSION = 'discovery-frontier-1.0'
SEED = 20261204
REFERENCES = {
    'polynomial': 'Kuipers et al., Improving multivariate Horner schemes with Monte Carlo tree search, https://arxiv.org/abs/1207.7079',
    'graph': 'Boost Graph Library, transitive_closure, https://www.boost.org/doc/libs/develop/libs/graph/doc/html/graph/algorithms/utility/transitive_closure.html',
    'power': 'Menezes, van Oorschot, Vanstone, Handbook of Applied Cryptography, chapter 14 (binary, sliding window, addition chains).',
}

def require(condition, message='invalid certificate'):
    if not condition:
        raise ValueError(message)

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False)

def digest(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()

def seal(obj):
    return dict(obj, sha256=digest(obj))

def unseal(obj):
    require(obj['sha256'] == digest({k:v for k,v in obj.items() if k != 'sha256'}), 'digest mismatch')

def read(path):
    def pairs(items):
        d = {}
        for k,v in items:
            require(k not in d, 'duplicate key')
            d[k] = v
        return d
    return json.loads(Path(path).read_text(), object_pairs_hook=pairs)

def write(path, obj):
    if path:
        with Path(path).open('x', encoding='utf8') as f:
            f.write(json.dumps(obj, indent=2, sort_keys=True, allow_nan=False)+'\n')
    else:
        print(json.dumps(obj, indent=2, sort_keys=True, allow_nan=False))

def timed(fn):
    start = time.perf_counter_ns()
    result = fn()
    return result, (time.perf_counter_ns()-start)/1e6

# ---- Extensible typed arithmetic DAG ----
# Operations are foundational, macros are discovered subprograms. The macro
# interpreter supports nested definitions, rejects forward/cyclic dependencies,
# and expands to primitive instructions for fair cost accounting.
class Circuit:
    def __init__(self, n):
        self.n = n
        self.nodes = [('x',i) for i in range(n)]
        self.index = {node:i for i,node in enumerate(self.nodes)}
    def node(self, op, *args):
        if op in ('+', '*'):
            a,b = sorted(args)
            args = (a,b)
            A,B = self.nodes[a],self.nodes[b]
            if A[0] == B[0] == 'c':
                return self.node('c', A[1]+B[1] if op=='+' else A[1]*B[1])
            if A == ('c',0): return b if op=='+' else a
            if B == ('c',0): return a if op=='+' else b
            if op=='*' and A == ('c',1): return b
            if op=='*' and B == ('c',1): return a
        key = (op,*args)
        if key not in self.index:
            self.index[key] = len(self.nodes)
            self.nodes.append(key)
        return self.index[key]
    def const(self,k): return self.node('c',k)
    def add(self,a,b): return self.node('+',a,b)
    def mul(self,a,b): return self.node('*',a,b)
    def pow(self,a,k):
        if k==0: return self.const(1)
        if k==1: return a
        p=self.pow(a,k//2); q=self.mul(p,p)
        return self.mul(q,a) if k%2 else q
    def finish(self,out):
        live=set(range(self.n)); stack=[out]
        while stack:
            i=stack.pop()
            if i in live: continue
            live.add(i)
            if self.nodes[i][0] in ('+','*'): stack.extend(self.nodes[i][1:])
        order=sorted(live); remap={old:new for new,old in enumerate(order)}
        return {'inputs':self.n, 'nodes':[list(self.nodes[i]) if self.nodes[i][0] in ('x','c') else [self.nodes[i][0],*[remap[j] for j in self.nodes[i][1:]]] for i in order], 'output':remap[out]}

def check_circuit(c):
    n=c['inputs']; nodes=c['nodes']
    require(type(n) is int and 1<=n<=32 and n<=len(nodes)<=200000)
    for i,node in enumerate(nodes):
        require(type(node) is list and len(node)>=2)
        op=node[0]
        if i<n: require(node==['x',i])
        elif op=='c': require(len(node)==2 and type(node[1]) is int)
        else: require(op in ('+','*') and len(node)==3 and all(type(j) is int and 0<=j<i for j in node[1:]))
    require(type(c['output']) is int and 0<=c['output']<len(nodes))

def circuit_cost(c):
    return sum(node[0] in ('+','*') for node in c['nodes'])

def circuit_eval(c,x,mod=None):
    vals=[]
    for op,*args in c['nodes']:
        if op=='x': v=x[args[0]]
        elif op=='c': v=args[0]
        elif op=='+': v=vals[args[0]]+vals[args[1]]
        else: v=vals[args[0]]*vals[args[1]]
        vals.append(v if mod is None else v%mod)
    return vals[c['output']]

def circuit_source(c, name='generated'):
    check_circuit(c)
    lines=[f'def {name}(x):']
    for i,(op,*args) in enumerate(c['nodes']):
        expr=f'x[{args[0]}]' if op=='x' else str(args[0]) if op=='c' else f't{args[0]} {op} t{args[1]}'
        lines.append(f'    t{i} = {expr}')
    lines.append(f"    return t{c['output']}")
    return '\n'.join(lines)+'\n'

# ---- Polynomial identity laboratory ----
# Formal checker: independent canonical Z[x1,...,xn] polynomial semantics.
def clean(p): return {e:k for e,k in p.items() if k}
def polynomial(n, rows):
    require(type(n) is int and 1<=n<=12)
    require(type(rows) is list and 1<=len(rows)<=20000)
    p=defaultdict(int)
    for ex,k in rows:
        require(len(ex)==n and all(type(x) is int and 0<=x<=64 for x in ex) and type(k) is int)
        p[tuple(ex)]+=k
    return clean(p)
def rows(p): return [[list(e),k] for e,k in sorted(p.items())]
def formal_expand(c):
    check_circuit(c); n=c['inputs']; zero=(0,)*n; vals=[]
    # Store only live intermediates; the cap protects exact certificate replay.
    remaining=Counter(j for op,*args in c['nodes'] if op in ('+','*') for j in args)
    remaining[c['output']]+=1
    for op,*args in c['nodes']:
        if op=='x':
            e=list(zero); e[args[0]]=1; p={tuple(e):1}
        elif op=='c': p={zero:args[0]} if args[0] else {}
        else:
            A,B=(vals[j] for j in args); p=defaultdict(int)
            if op=='+':
                for e,k in A.items(): p[e]+=k
                for e,k in B.items(): p[e]+=k
            else:
                require(len(A)*len(B)<=3000000,'formal expansion budget')
                for e,k in A.items():
                    for f,l in B.items(): p[tuple(a+b for a,b in zip(e,f))]+=k*l
            p=clean(p); require(len(p)<=100000,'formal term budget')
            for j in args:
                remaining[j]-=1
                if remaining[j]==0: vals[j]=None
        vals.append(p if remaining[len(vals)] else None)
    return vals[c['output']]

def direct(n,p):
    c=Circuit(n); terms=[]
    for e,k in sorted(p.items()):
        t=c.const(k)
        for j,a in enumerate(e):
            if a: t=c.mul(t,c.pow(j,a))
        terms.append(t)
    acc=c.const(0)
    for t in terms: acc=c.add(acc,t)
    return c.finish(acc)

def horner(n,p,order=None,policy=None):
    c=Circuit(n); cache={}
    def build(q,active):
        key=(tuple(sorted(q.items())),active)
        if key in cache: return cache[key]
        if not q: return c.const(0)
        if not active: return c.const(sum(q.values()))
        if order is not None: j=active[0]
        else:
            # Discover local policies over structural features, rather than a
            # single global ordering. All such policies are algebraically valid.
            def score(j):
                counts=Counter(e[j] for e in q)
                features=(len(counts),max(counts),len(q)-counts.get(0,0),sum(a*a for a in counts.values()))
                return sum(a*b for a,b in zip(policy,features)),j
            j=min(active,key=score)
        groups=defaultdict(dict)
        for e,k in q.items():
            f=list(e); a=f[j]; f[j]=0; groups[a][tuple(f)]=k
        rem=tuple(i for i in active if i!=j)
        ex=sorted(groups,reverse=True)
        out=build(groups[ex[0]],rem); old=ex[0]
        for a in ex[1:]:
            out=c.add(c.mul(out,c.pow(j,old-a)),build(groups[a],rem));old=a
        if old: out=c.mul(out,c.pow(j,old))
        cache[key]=out;return out
    return c.finish(build(p,tuple(range(n)) if order is None else tuple(order)))

def synth_poly(n,p,budget=32):
    # Candidate library includes all conventional baselines plus generated local
    # scoring policies. Holdout evaluation is separate from circuit cost selection.
    require(1<=budget<=256)
    orders=[tuple(range(n)),tuple(reversed(range(n))),tuple(sorted(range(n),key=lambda j:-sum(e[j]>0 for e in p)))]
    baselines={'direct_cse':direct(n,p),'horner_cse_natural':horner(n,p,orders[0]),'horner_cse_reverse':horner(n,p,orders[1]),'horner_cse_frequency':horner(n,p,orders[2])}
    rng=random.Random(SEED+int(digest(rows(p))[:8],16))
    bestname,best=min(baselines.items(),key=lambda z:circuit_cost(z[1])); log=[]
    candidates=[]
    for i in range(budget):
        if i%2==0:
            order=list(range(n));rng.shuffle(order); spec=('global',order)
            c=horner(n,p,order)
        else:
            weights=[rng.randint(-4,4) for _ in range(4)];spec=('local',weights)
            c=horner(n,p,policy=weights)
        cost=circuit_cost(c);log.append({'policy':spec,'operations':cost})
        if cost<circuit_cost(best): bestname=f'candidate_{i}';best=c
    require(formal_expand(best)==p,'symbolic polynomial mismatch')
    return {'kind':'polynomial','inputs':n,'target':rows(p),'circuit':best,'selection':bestname,'candidates':log,'baseline_circuits':baselines,'baseline_operations':{k:circuit_cost(v) for k,v in baselines.items()},'operations':circuit_cost(best),'proof':'EXACT_FORMAL_POLYNOMIAL_EQUALITY','identity_id':digest({'target':rows(p),'circuit':best})}

def eval_direct(p,x):
    return sum(k*math.prod(v**a for v,a in zip(x,e)) for e,k in p.items())

# ---- Graph reachability laboratory ----
# Warshall's invariant is independent of the pivot permutation. Each new
# policy may choose any not-yet-eliminated pivot, even using current row state.
# Proof: after S, paths may use only S as internal vertices. Adding k either
# leaves a path unchanged or concatenates i->k and k->j paths. Self-loops
# can be removed from a witness walk; reflexive closure starts with identity.
def graph_ok(g):
    n=len(g); require(1<=n<=4096 and all(type(r) is int and 0<=r<1<<n for r in g))
    return n

def bit_indices(x):
    while x:
        b=x&-x;yield b.bit_length()-1;x-=b

def reach_bfs(g):
    n=graph_ok(g);out=[]
    for i in range(n):
        seen=1<<i;todo=[i]
        while todo:
            j=todo.pop();new=g[j]&~seen;seen|=new;todo.extend(bit_indices(new))
        out.append(seen)
    return out

def closure(g,order):
    n=len(g);r=[x|1<<i for i,x in enumerate(g)];ops=0;checks=0
    require(sorted(order)==list(range(n)),'not a pivot permutation')
    for k in order:
        b=1<<k;rk=r[k]
        for i in range(n):
            checks+=1
            if i!=k and r[i]&b:
                ops+=1;r[i]|=rk
    return r,{'row_unions':ops,'row_probes':checks}

def graph_features(g):
    n=len(g);ind=[0]*n
    for row in g:
        for j in bit_indices(row):ind[j]+=1
    return [(ind[i],g[i].bit_count(),ind[i]*g[i].bit_count(),abs(ind[i]-g[i].bit_count())) for i in range(n)]

def graph_order(g,w):
    f=graph_features(g)
    return sorted(range(len(g)),key=lambda i:(sum(a*b for a,b in zip(w,f[i])),i))

def graph_scc(g,policy=None):
    # Independent condensation baseline: iterative Kosaraju + reverse DAG DP.
    n=len(g); adj=[list(bit_indices(r)) for r in g];rev=[[] for _ in g]
    for i,a in enumerate(adj):
        for j in a:rev[j].append(i)
    seen=set();order=[]
    for s in range(n):
        if s in seen:continue
        seen.add(s);stack=[(s,0)]
        while stack:
            v,k=stack[-1]
            if k<len(adj[v]):
                u=adj[v][k];stack[-1]=(v,k+1)
                if u not in seen:seen.add(u);stack.append((u,0))
            else:order.append(v);stack.pop()
    comp=[-1]*n;groups=[]
    for s in reversed(order):
        if comp[s]>=0:continue
        cid=len(groups);group=[];stack=[s];comp[s]=cid
        while stack:
            v=stack.pop();group.append(v)
            for u in rev[v]:
                if comp[u]<0:comp[u]=cid;stack.append(u)
        groups.append(group)
    edges=[set() for _ in groups]; indeg=[0]*len(groups)
    for i,a in enumerate(adj):
        for j in a:
            x,y=comp[i],comp[j]
            if x!=y and y not in edges[x]:edges[x].add(y);indeg[y]+=1
    todo=[i for i,d in enumerate(indeg) if not d];top=[]
    while todo:
        v=todo.pop();top.append(v)
        for u in edges[v]:
            indeg[u]-=1
            if not indeg[u]:todo.append(u)
    r=[sum(1<<i for i in a) for a in groups];ops=0
    probes=0;skipped=0;pos={v:i for i,v in enumerate(top)}
    for v in reversed(top):
        successors=sorted(edges[v])
        if policy is not None:
            # Synthesize a successor order using features of already computed
            # closures. An already covered representative implies the entire
            # successor closure has been covered. This is an exact guard.
            def score(u):
                f=(r[u].bit_count(),len(edges[u]),pos[u],len(groups[u]))
                return sum(a*b for a,b in zip(policy,f)),u
            successors.sort(key=score)
        for u in successors:
            if policy is not None:
                probes+=1
                if r[v] & (1<<groups[u][0]):skipped+=1;continue
            r[v]|=r[u];ops+=1
    return [r[comp[i]] for i in range(n)],{'components':len(groups),'row_unions':ops,'guard_probes':probes,'skipped_unions':skipped}

def make_graph(n,seed,kind):
    rng=random.Random(seed);g=[0]*n;perm=list(range(n));rng.shuffle(perm)
    for i in range(n):
        if kind=='dag': pool=range(i+1,n); count=min(n-i-1,4)
        elif kind=='cluster':
            lo=i//12*12;pool=list(range(lo,min(n,lo+12)))+list(range(min(n,lo+12),min(n,lo+24)));count=min(len(pool),4)
        else:pool=range(n);count=min(n,3)
        for j in rng.sample(pool,count):
            if i!=j:g[perm[i]]|=1<<perm[j]
    return g

def learn_graph(training,budget=30):
    rng=random.Random(SEED);weights=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,-1,0)]
    weights += [tuple(rng.randint(-4,4) for _ in range(4)) for _ in range(budget)]
    scores=[]
    for w in weights:
        total=sum(closure(g,graph_order(g,w))[1]['row_unions'] for g in training)
        scores.append((total,w))
    return min(scores)[1], [{'weights':list(w),'training_row_unions':v} for v,w in scores]

def learn_scc(training,budget=20):
    rng=random.Random(SEED+17)
    weights=[(-1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,0)]
    weights += [tuple(rng.randint(-4,4) for _ in range(4)) for _ in range(budget)]
    scores=[(sum(graph_scc(g,w)[1]['row_unions'] for g in training),w) for w in weights]
    return min(scores)[1], [{'weights':list(w),'training_row_unions':v} for v,w in scores]

def graph_case(g,w,scc_policy=(-1,0,0,0)):
    n=graph_ok(g);expected,bt=timed(lambda:reach_bfs(g));order=graph_order(g,w)
    result,rt=timed(lambda:closure(g,order));require(result[0]==expected)
    fixed={}
    for name,o in [('natural',list(range(n))),('reverse',list(reversed(range(n)))),('degree_product',graph_order(g,(0,0,1,0))),('degree_sum',graph_order(g,(1,1,0,0)))]:
        r,t=timed(lambda:closure(g,o));require(r[0]==expected);fixed[name]={**r[1],'milliseconds':t}
    sc,st=timed(lambda:graph_scc(g));require(sc[0]==expected)
    smart,smart_t=timed(lambda:graph_scc(g,scc_policy));require(smart[0]==expected)
    guarded={}
    for name,weights in [('largest_reach_first',(-1,0,0,0)),('topological_first',(0,0,1,0))]:
        val,t=timed(lambda:graph_scc(g,weights));require(val[0]==expected);guarded[name]={**val[1],'milliseconds':t}
    return {'kind':'graph','scc_policy':list(scc_policy),'guarded_scc_baselines':guarded,'synthesized_scc':{**smart[1],'milliseconds':smart_t},'graph':g,'weights':list(w),'order':order,'closure':result[0],'operations':result[1], 'milliseconds':rt,'baseline':fixed,'scc':{**sc[1],'milliseconds':st},'bfs_milliseconds':bt,'proof':'WARSHALL_PERMUTATION_INVARIANT_PLUS_INDEPENDENT_BFS'}

# ---- Modular exponentiation laboratory ----
# Discover a specialized addition DAG using exact dynamic programming over
# binary-prefix decompositions. Cost includes precomputation of odd powers.
# Verifier independently propagates integer exponents through every DAG node.
def power_chain(e,width=1,optimal=False):
    require(type(e) is int and 1<=e and e.bit_length()<=4096 and 1<=width<=8)
    bits=bin(e)[2:];L=len(bits)
    # Plan transitions using any odd window of length <= width. Leading
    # windows are initialized from the table without pointless squaring of 1.
    if optimal:
        costs=[0]*(L+1);paths=[None]*(L+1)
        for i in range(L-1,-1,-1):
            if bits[i]=='0': choices=[(1+costs[i+1],i+1,0)]
            else:
                choices=[(j-i+1+costs[j],j,int(bits[i:j],2)) for j in range(i+1,min(L,i+width)+1) if bits[j-1]=='1']
            costs[i],j,v=min(choices);paths[i]=(j,v)
        # Choose the leading window independently.
        j=min((j for j in range(1,min(L,width)+1) if bits[j-1]=='1'),key=lambda j:(costs[j],j))
        plan=[(j,int(bits[:j],2))];i=j
        while i<L:
            j,v=paths[i];plan.append((j-i,v));i=j
    else:
        plan=[];i=0
        while i<L:
            if bits[i]=='0':j=i+1;v=0
            else:
                j=min(L,i+width)
                while bits[j-1]=='0':j-=1
                v=int(bits[i:j],2)
            plan.append((j-i,v));i=j
    # Exact odd-power table, lazily truncated to the largest required digit.
    c=Circuit(1);table={1:0};mx=max(v for _,v in plan)
    if mx>1:
        sq=c.mul(0,0)
        for v in range(3,mx+1,2):table[v]=c.mul(table[v-2],sq)
    out=table[plan[0][1]]
    for k,v in plan[1:]:
        for _ in range(k):out=c.mul(out,out)
        if v:out=c.mul(out,table[v])
    return c.finish(out)

def verify_power(c,e):
    check_circuit(c);require(c['inputs']==1);vals=[]
    for op,*args in c['nodes']:
        if op=='x':v=1
        elif op=='c':require(args[0]==1);v=0
        else:
            require(op=='*','power circuit has addition');v=vals[args[0]]+vals[args[1]]
        vals.append(v)
    require(vals[c['output']]==e,'incorrect exponent identity');return True

def mixed_radix_chain(e,d,width):
    q,r=divmod(e,d)
    if not q:return power_chain(e,width)
    base=power_chain(q,width);c=Circuit(1);ids=[]
    for op,*a in base['nodes']:
        if op=='x':v=0
        elif op=='c':v=c.const(a[0])
        else:v=c.node(op,*(ids[j] for j in a))
        ids.append(v)
    out=c.pow(ids[base['output']],d)
    if r:out=c.mul(out,c.pow(0,r))
    return c.finish(out)

def mixed_candidates(e):
    # Automatically specialize quotient/remainder identities. The exponent
    # identity e=d*q+r is not an assumption about a particular input base.
    # Search multiple radices and windows, preserving the exact symbolic proof.
    return ((f'radix_{d}_window_{w}',mixed_radix_chain(e,d,w)) for d in (3,5,7,9,11,13,15,17,19,23,31) for w in range(2,9))

def power_case(e):
    base={f'window_{w}':power_chain(e,w) for w in range(1,9)}
    candidates={f'dp_{w}':power_chain(e,w,True) for w in range(1,9)}
    allc={**base,**candidates};name,c=min(allc.items(),key=lambda z:circuit_cost(z[1]))
    for x in allc.values():verify_power(x,e)
    mixed={}
    for nm,x in mixed_candidates(e):
        verify_power(x,e);mixed[nm]=circuit_cost(x)
        if mixed[nm]<circuit_cost(c):name,c=nm,x
    rng=random.Random(e&0xffffffff);m=(1<<521)-1;xs=[rng.randrange(2,m) for _ in range(8)]
    result,t=timed(lambda:[circuit_eval(c,[x],m) for x in xs]);expected,pt=timed(lambda:[pow(x,e,m) for x in xs]);require(result==expected)
    return {'kind':'power','exponent':e,'circuit':c,'selection':name,'operations':circuit_cost(c),'baseline_operations':{k:circuit_cost(v) for k,v in base.items()},'candidate_operations':{k:circuit_cost(v) for k,v in candidates.items()},'mixed_radix_operations':mixed,'modulus':m,'test_bases':xs,'test_values':result,'milliseconds':t,'builtin_pow_milliseconds':pt,'proof':'EXACT_SYMBOLIC_EXPONENT_IDENTITY'}

# ---- Vocabulary regeneration ----
# Learn parameterized two-operation motifs from previously synthesized DAGs.
# Arbitrary acyclic macro definitions can refer to earlier macros; their exact
# primitive expansion is used for checking. No new primitive laws are assumed.
def learn_macros(circuits):
    counts=Counter()
    for c in circuits:
        for op,*a in c['nodes']:
            if op not in ('+','*'):continue
            for j in a:
                child=c['nodes'][j]
                if child[0] in ('+','*'):
                    counts[(op,child[0])]+=1
    return [{'name':f'harvest_{i}','arity':3,'body':{'op':outer,'args':[{'op':inner,'args':[{'arg':0},{'arg':1}]},{'arg':2}]},'observations':count} for i,((outer,inner),count) in enumerate(counts.most_common()) if count>=2]

def expand_macro(expr,args,c,library,depth=0):
    require(depth<=32,'macro nesting limit')
    if 'arg' in expr:
        require(set(expr)=={'arg'} and type(expr['arg']) is int and 0<=expr['arg']<len(args));return args[expr['arg']]
    require(set(expr)=={'op','args'});op=expr['op'];a=[expand_macro(x,args,c,library,depth+1) for x in expr['args']]
    if op in ('+','*'):
        require(len(a)==2);return c.node(op,*a)
    require(op in library,'unknown macro');m,prior=library[op];require(len(a)==m['arity'])
    return expand_macro(m['body'],a,c,prior,depth+1)

def macro_library(macros):
    lib={}
    for m in macros:
        require(m['name'] not in lib and m['name'] not in ('+','*','x','c') and type(m['arity']) is int and 1<=m['arity']<=32)
        c=Circuit(m['arity']);expand_macro(m['body'],list(range(m['arity'])),c,lib)
        lib[m['name']]=(m,dict(lib))
    return lib

def macro_encode(c,macros):
    lib=macro_library(macros);check_circuit(c);n=c['inputs'];out=[];mapping={};uses=Counter()
    patterns={(m['body']['op'],m['body']['args'][0]['op']):m['name'] for m in macros if m['arity']==3 and m['body'].get('op') in ('+','*') and m['body'].get('args',[{}])[0].get('op') in ('+','*') and m['body']=={'op':m['body']['op'],'args':[{'op':m['body']['args'][0]['op'],'args':[{'arg':0},{'arg':1}]},{'arg':2}]}}
    # Plan rewrites backward through the live DAG, then emit in topological
    # order. Unlike recursive traversal this supports very long power chains.
    planned={};todo=[c['output'],*range(n)]
    while todo:
        i=todo.pop()
        if i in planned:continue
        op,*a=c['nodes'][i];node=[op,*a]
        if op in ('+','*'):
            for j,k in (a,a[::-1]):
                child=c['nodes'][j];name=patterns.get((op,child[0]))
                if name:
                    node=[name,child[1],child[2],k];uses[name]+=1;break
            todo.extend(node[1:])
        planned[i]=node
    for i in sorted(planned):
        op,*a=planned[i];mapping[i]=len(out)
        out.append([op,*a] if op in ('x','c') else [op,*(mapping[j] for j in a)])
    return {'inputs':n,'nodes':out,'output':mapping[c['output']],'uses':dict(uses)}

def macro_expand(encoded,macros):
    lib=macro_library(macros);c=Circuit(encoded['inputs']);values=[];uses=Counter()
    for i,(op,*a) in enumerate(encoded['nodes']):
        if i<c.n:require(op=='x' and a==[i]);v=i
        elif op=='c':require(len(a)==1 and type(a[0]) is int);v=c.const(a[0])
        else:
            require(all(type(j) is int and 0<=j<i for j in a));args=[values[j] for j in a]
            if op in ('+','*'):require(len(args)==2);v=c.node(op,*args)
            else:
                require(op in lib);m,prior=lib[op];require(len(args)==m['arity']);v=expand_macro(m['body'],args,c,prior);uses[op]+=1
        values.append(v)
    require(dict(uses)==encoded['uses']);require(0<=encoded['output']<len(values))
    return c.finish(values[encoded['output']])

# ---- Independent evidence validation ----
def verify_case(r):
    kind=r['kind']
    if kind=='polynomial':
        p=polynomial(r['inputs'],r['target']);c=r['circuit'];require(c['inputs']==r['inputs']);require(formal_expand(c)==p)
        require(r['operations']==circuit_cost(c));require(r['identity_id']==digest({'target':r['target'],'circuit':c}))
        for name,b in r['baseline_circuits'].items():require(formal_expand(b)==p and circuit_cost(b)==r['baseline_operations'][name])
        if 'macro' in r:
            expanded=macro_expand(r['macro'],r['macros']);require(formal_expand(expanded)==p);require(circuit_cost(expanded)==r['expanded_macro_operations'])
    elif kind=='graph':
        g=r['graph'];graph_ok(g);require(graph_order(g,r['weights'])==r['order']);out,counts=closure(g,r['order']);require(out==r['closure']==reach_bfs(g) and counts==r['operations'])
        n=len(g)
        for name,o in [('natural',list(range(n))),('reverse',list(reversed(range(n)))),('degree_product',graph_order(g,(0,0,1,0))),('degree_sum',graph_order(g,(1,1,0,0)))]:
            q,ct=closure(g,o);require(q==out and all(r['baseline'][name][k]==v for k,v in ct.items()))
        q,ct=graph_scc(g);require(q==out and all(r['scc'][k]==v for k,v in ct.items()))
        q,ct=graph_scc(g,r['scc_policy']);require(q==out and all(r['synthesized_scc'][k]==v for k,v in ct.items()))
        for name,weights in [('largest_reach_first',(-1,0,0,0)),('topological_first',(0,0,1,0))]:
            q,ct=graph_scc(g,weights);require(q==out and all(r['guarded_scc_baselines'][name][k]==v for k,v in ct.items()))
    elif kind=='power':
        e=r['exponent'];c=r['circuit'];verify_power(c,e);require(circuit_cost(c)==r['operations'])
        for w in range(1,9):
            require(circuit_cost(power_chain(e,w))==r['baseline_operations'][f'window_{w}']);require(circuit_cost(power_chain(e,w,True))==r['candidate_operations'][f'dp_{w}'])
        for nm,x in mixed_candidates(e):require(verify_power(x,e) and circuit_cost(x)==r['mixed_radix_operations'][nm])
        require([pow(x,e,r['modulus']) for x in r['test_bases']]==r['test_values']==[circuit_eval(c,[x],r['modulus']) for x in r['test_bases']])
        if 'macro' in r:
            expanded=macro_expand(r['macro'],r['macros']);verify_power(expanded,e);require(circuit_cost(expanded)==r['expanded_macro_operations'])
    else:raise ValueError('unknown evidence kind')
    return True

def make_poly(n,count,seed,kind):
    rng=random.Random(seed);p={}
    # Draw coefficients/exponents directly, not by hiding a winning circuit.
    # Sparse and mixed-support families are both included.
    while len(p)<count:
        if kind=='sparse':
            e=[0]*n
            for j in rng.sample(range(n),rng.randint(1,min(n,4))):e[j]=rng.randint(1,5)
        else:e=[rng.randrange(4) for _ in range(n)]
        p[tuple(e)]=rng.choice([-3,-2,-1,1,2,3,5,7])
    return p

def add_macro_evidence(r,macros):
    c=r['circuit'];encoded=macro_encode(c,macros);expanded=macro_expand(encoded,macros)
    r.update(macros=macros,macro=encoded,expanded_macro_operations=circuit_cost(expanded))
    return r

def summary(cases):
    p=[r for r in cases if r['kind']=='polynomial'];g=[r for r in cases if r['kind']=='graph'];a=[r for r in cases if r['kind']=='power']
    def scores(seq,baseline,new):
        b=[baseline(r) for r in seq];v=[new(r) for r in seq]
        return {'cases':len(seq),'wins':sum(x<y for x,y in zip(v,b)),'ties':sum(x==y for x,y in zip(v,b)),'losses':sum(x>y for x,y in zip(v,b)),'baseline_total':sum(b),'synthesized_total':sum(v),'reduction_percent':round(100*(1-sum(v)/sum(b)),6) if sum(b) else None}
    return {'polynomial_vs_best_fixed_horner_or_direct_cse':scores(p,lambda r:min(r['baseline_operations'].values()),lambda r:r['operations']), 'graph_vs_best_fixed_warshall_order_per_case':scores(g,lambda r:min(v['row_unions'] for v in r['baseline'].values()),lambda r:r['operations']['row_unions']), 'graph_vs_natural_warshall':scores(g,lambda r:r['baseline']['natural']['row_unions'],lambda r:r['operations']['row_unions']), 'synthesized_scc_vs_best_guarded_scc_row_unions':scores(g,lambda r:min(x['row_unions'] for x in r['guarded_scc_baselines'].values()),lambda r:r['synthesized_scc']['row_unions']), 'synthesized_scc_vs_standard_scc_row_unions':scores(g,lambda r:r['scc']['row_unions'],lambda r:r['synthesized_scc']['row_unions']), 'graph_vs_scc_row_unions_only_not_equal_total_work':scores(g,lambda r:r['scc']['row_unions'],lambda r:r['operations']['row_unions']), 'power_vs_best_greedy_window_width_per_exponent':scores(a,lambda r:min(r['baseline_operations'].values()),lambda r:r['operations']), 'power_vs_binary':scores(a,lambda r:r['baseline_operations']['window_1'],lambda r:r['operations']), 'macro_calls_on_holdout':sum(sum(r.get('macro',{}).get('uses',{}).values()) for r in cases), 'macro_primitive_cost_is_reported':True}

def demo(quick=False):
    cases=[];rng=random.Random(SEED+99)
    train_poly=[synth_poly(5,make_poly(5,50,SEED+i,'sparse'),8)['circuit'] for i in range(2)]
    macros=learn_macros(train_poly)
    training=[make_graph(48,SEED+i,k) for i,k in enumerate(['dag','cluster','random','dag','cluster','random'])]
    (w,history),graph_training_ms=timed(lambda:learn_graph(training,16 if quick else 40))
    (sw,shistory),scc_training_ms=timed(lambda:learn_scc(training))
    for i,(n,count,kind) in enumerate([(6,100,'sparse'),(7,180,'mixed'),(8,300,'sparse'),(8,500,'mixed'),(9,800,'sparse'),(10,1000,'mixed')][:3 if quick else 6]):
        p=make_poly(n,count,SEED+100+i,kind);r,t=timed(lambda:synth_poly(n,p,10 if quick else 36));r['discovery_milliseconds']=t;r['family']=kind;r['monomials']=len(p)
        x=[[rng.randint(-3,3) for _ in range(n)] for _ in range(12)]
        require(all(circuit_eval(r['circuit'],v)==eval_direct(p,v) for v in x));r['independent_evaluation_controls']=len(x)
        # Fair interpreter timing; compare same execution representation.
        _,r['evaluation_milliseconds']=timed(lambda:[circuit_eval(r['circuit'],v) for v in x])
        _,r['baseline_evaluation_milliseconds']=timed(lambda:[circuit_eval(min(r['baseline_circuits'].values(),key=circuit_cost),v) for v in x])
        cases.append(add_macro_evidence(r,macros))
    for i,(n,kind) in enumerate([(128,'dag'),(128,'cluster'),(128,'random'),(256,'dag'),(256,'cluster'),(256,'random'),(512,'dag'),(512,'cluster'),(512,'random')][:3 if quick else 9]):
        r=graph_case(make_graph(n,SEED+200+i,kind),w,sw);r['family']=kind;r['vertices']=n;cases.append(r)
    for bits in ([128,256] if quick else [128,256,512,1024,2048]):
        for density in ([0.5] if quick else [0.1,0.5,0.9]):
            e=1<<(bits-1)
            for i in range(bits-1):
                if rng.random()<density:e|=1<<i
            r,t=timed(lambda:power_case(e));r['discovery_and_test_milliseconds']=t;r['bits']=bits;r['density']=density;cases.append(add_macro_evidence(r,macros))
    for r in cases:verify_case(r)
    return seal({'version':VERSION,'seed':SEED,'kind':'benchmark','mode':'quick' if quick else 'full','references':REFERENCES,'training_graphs':training,'graph_policy':list(w),'graph_training_history':history,'scc_policy':list(sw),'scc_training_history':shistory,'scc_training_milliseconds':scc_training_ms,'graph_training_milliseconds':graph_training_ms,'training_polynomial_circuits':train_poly,'learned_macros':macros,'cases':cases,'summary':summary(cases),'historical_novelty':'UNESTABLISHED','limitations':['Generated circuits are problem-specific candidates, not claims of previously unknown mathematical laws.','Synthetic held-out families; no industrial or external benchmark.','Fixed Horner+CSE orders and greedy windows are meaningful but not optimal or exhaustive competitors.','Graph row unions are not total runtime; SCC condensation and fixed guarded SCC are stronger baselines. Skipping redundant reachable sets is known, not a claimed new theorem.','Synthesis overhead is reported separately; operation savings need not imply wall-clock savings.','Foundational arithmetic, graph invariants and finite search budgets remain.']})

def verify_report(r):
    unseal(r);require(r['version']==VERSION)
    if r['kind']=='benchmark':
        require(learn_macros(r['training_polynomial_circuits'])==r['learned_macros'])
        require(all(list(c['weights'])==r['graph_policy'] for c in r['cases'] if c['kind']=='graph'))
        require(all(c['scc_policy']==r['scc_policy'] for c in r['cases'] if c['kind']=='graph'))
        for c in r['cases']:verify_case(c)
        require(summary(r['cases'])==r['summary'])
    else:verify_case(r['case'])
    return True

def selftest():
    import copy
    r=demo(True);require(verify_report(r));rejects=0
    # Re-seal deliberate corruptions so checks test mathematical content, not
    # merely the integrity hash.
    def reject(mutator):
        nonlocal rejects
        b=copy.deepcopy(r);b.pop('sha256');mutator(b);b=seal(b)
        try:verify_report(b)
        except (ValueError,KeyError,IndexError,TypeError):rejects+=1;return
        raise AssertionError('accepted invalid evidence')
    reject(lambda b:b['cases'][0]['target'][0].__setitem__(1,99999))
    reject(lambda b:b['cases'][0].__setitem__('operations',0))
    reject(lambda b:b['cases'][0]['circuit']['nodes'].__setitem__(-1,['+',999999,0]))
    reject(lambda b:next(c for c in b['cases'] if c['kind']=='graph')['closure'].__setitem__(0,0))
    reject(lambda b:next(c for c in b['cases'] if c['kind']=='graph')['order'].__setitem__(0,-1))
    reject(lambda b:next(c for c in b['cases'] if c['kind']=='power').__setitem__('exponent',3))
    reject(lambda b:next(c for c in b['cases'] if c['kind']=='power')['test_values'].__setitem__(0,0))
    reject(lambda b:b['summary'].__setitem__('macro_calls_on_holdout',-1))
    # Test user-defined nested macro (not selected from the discovered grammar).
    macros=[{'name':'square_plus','arity':2,'body':{'op':'+','args':[{'op':'*','args':[{'arg':0},{'arg':0}]},{'arg':1}]}},{'name':'second_generation','arity':2,'body':{'op':'square_plus','args':[{'op':'square_plus','args':[{'arg':0},{'arg':1}]},{'arg':1}]}}]
    lib=macro_library(macros);c=Circuit(2);out=expand_macro({'op':'second_generation','args':[{'arg':0},{'arg':1}]},[0,1],c,lib);cc=c.finish(out)
    require(circuit_eval(cc,[3,4])==173);require(formal_expand(cc)=={(4,0):1,(2,1):2,(0,2):1,(0,1):1})
    # Independent exhaustive graph control: all 3-vertex directed graphs and
    # all 6 pivot orders, including self loops.
    graph_controls=0
    for mask in range(512):
        g=[(mask>>(3*i))&7 for i in range(3)];expected=reach_bfs(g);require(graph_scc(g)[0]==expected and graph_scc(g,(-1,0,0,0))[0]==expected)
        for order in itertools.permutations(range(3)):
            require(closure(g,order)[0]==expected);graph_controls+=1
    power_controls=0
    for e in range(1,129):
        for w in range(1,6):
            for opt in (False,True):verify_power(power_chain(e,w,opt),e);power_controls+=1
    return {'status':'PASS','quick_cases':len(r['cases']),'rehashed_invalid_evidence_rejected':rejects,'exhaustive_graph_order_controls':graph_controls,'symbolic_power_controls':power_controls,'nested_external_macro':'PASS','summary':r['summary']}

def identity_candidate():
    # A compact, exact certificate for the first strict improvement found in
    # a fixed deterministic scan. This is deliberately a selected example,
    # not an estimate of general performance or historical originality.
    for i in range(100):
        p=make_poly(3,9,SEED+1000+i,'mixed');r=synth_poly(3,p,24)
        if r['operations']<min(r['baseline_operations'].values()):
            verify_case(r)
            return seal({'version':VERSION,'kind':'single','case':r,'historical_novelty':'UNESTABLISHED','selection_note':f'First strict improvement in deterministic scan of {i+1} nine-term polynomials; selected example, not holdout statistic.'})
    raise ValueError('no strict improvement in identity scan')

def stable_report(x):
    if isinstance(x,dict):return {k:stable_report(v) for k,v in x.items() if not k.endswith('milliseconds') and k!='sha256'}
    if isinstance(x,(tuple,list)):return [stable_report(v) for v in x]
    return x

def replay_report(r):
    verify_report(r)
    if r['kind']=='benchmark':fresh=demo(r['mode']=='quick')
    elif 'selection_note' in r:fresh=identity_candidate()
    else:raise ValueError('use verify for standalone custom jobs; replay requires benchmark or identity evidence')
    require(canonical(stable_report(fresh))==canonical(stable_report(r)),'deterministic discovery replay mismatch')
    return True

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    a=s.add_parser('demo');a.add_argument('--quick',action='store_true');a.add_argument('--out')
    a=s.add_parser('selftest');a.add_argument('--out')
    a=s.add_parser('verify');a.add_argument('file')
    a=s.add_parser('replay');a.add_argument('file')
    a=s.add_parser('identity');a.add_argument('--out')
    a=s.add_parser('discover');a.add_argument('job');a.add_argument('--out')
    a=s.add_parser('export');a.add_argument('file');a.add_argument('--case',type=int,default=0);a.add_argument('--out',required=True)
    args=p.parse_args()
    if args.cmd=='demo':write(args.out,demo(args.quick))
    elif args.cmd=='selftest':write(args.out,selftest())
    elif args.cmd=='verify':require(verify_report(read(args.file)));print('VERIFIED: mathematical certificates and deterministic operation counts; timings are historical observations.')
    elif args.cmd=='replay':require(replay_report(read(args.file)));print('REPLAY PASS: all deterministic discovery evidence reproduced; timing excluded.')
    elif args.cmd=='identity':write(args.out,identity_candidate())
    elif args.cmd=='discover':
        j=read(args.job);kind=j['kind']
        if kind=='polynomial':r=synth_poly(j['inputs'],polynomial(j['inputs'],j['target']),j.get('budget',32))
        elif kind=='graph':r=graph_case(j['graph'],j.get('weights',[1,1,0,0]))
        elif kind=='power':r=power_case(j['exponent'])
        else:raise ValueError('unknown adapter; implement explicit semantics and an independent checker for additional domains')
        verify_case(r);write(args.out,seal({'version':VERSION,'kind':'single','case':r,'historical_novelty':'UNESTABLISHED'}))
    elif args.cmd=='export':
        d=read(args.file);verify_report(d);r=d['cases'][args.case] if d['kind']=='benchmark' else d['case']
        if r['kind'] in ('polynomial','power'):src=circuit_source(r['circuit'])
        else:
            src='def generated(g):\n    if len(g) != '+str(len(r['graph']))+': raise ValueError("wrong graph size")\n    r = [v | (1 << i) for i,v in enumerate(g)]\n    for k in '+repr(r['order'])+':\n        for i in range(len(r)):\n            if r[i] & (1 << k): r[i] |= r[k]\n    return r\n'
        header='# Generated by CornfieldLabs Discovery Frontier\n# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        # Modular evaluation must reduce intermediate products, not form x**e.
        if r['kind']=='power':
            lines=src.splitlines();lines[0]='def generated(x, modulus):';src='\n'.join([lines[0]]+[line+' % modulus' if ' = ' in line else line for line in lines[1:]])+'\n'
        with Path(args.out).open('x',encoding='utf8') as f:f.write(header+src)
if __name__=='__main__':main()
