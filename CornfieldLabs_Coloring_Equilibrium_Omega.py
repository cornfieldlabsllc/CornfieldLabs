#!/usr/bin/env python3
"""CornfieldLabs Equilibrium Omega | adaptive representation closure.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact 3-coloring, bounded search, graph factors and Boolean implication geometry.
No universal polynomial-time claim. UNKNOWN on exhausted budgets.
"""
import argparse, hashlib, json, time
from collections import deque, Counter
from pathlib import Path
FORMAT='coloring-omega-v1'
class Budget(Exception): pass

def graph(n,edges):
    if type(n) is not int or n<0 or type(edges) not in (list,tuple): raise ValueError('bad graph')
    a=[set() for _ in range(n)]
    for e in edges:
        if type(e) not in (list,tuple) or len(e)!=2: raise ValueError('bad edge')
        u,v=e
        if any(type(x) is not int or not 0<=x<n for x in e) or u==v: raise ValueError('bad endpoint')
        a[u].add(v);a[v].add(u)
    return a,[(u,v) for u in range(n) for v in sorted(a[u]) if u<v]

def digest(n,e): return hashlib.sha256(json.dumps([n,e],separators=(',',':')).encode()).hexdigest()
def colors(mask): return [c for c in range(3) if mask&(1<<c)]

def solve(n,edges,max_states=10000,max_work=5000000):
    if any(type(x) is not int or x<1 for x in (max_states,max_work)): raise ValueError('bad budget')
    a,e=graph(n,edges); stats=Counter(); cache={}; start=time.perf_counter()
    def tick(k=1):
        stats['work']+=k
        if stats['work']>max_work: raise Budget('work budget')
    def propagation(active,d):
        q=deque(u for u in sorted(active) if d[u].bit_count()==1); seen=set()
        while q:
            u=q.popleft();tick()
            if u in seen:continue
            seen.add(u)
            for v in sorted(a[u]&active):
                tick()
                if d[v]&d[u]:
                    d[v]&=~d[u]
                    if not d[v]:return False
                    if d[v].bit_count()==1:q.append(v)
        return True
    def components(active):
        todo=set(active);out=[]
        while todo:
            s=min(todo);todo.remove(s);group={s};q=[s]
            while q:
                u=q.pop();tick(len(a[u])+1)
                new=a[u]&todo;todo.difference_update(new);group.update(new);q.extend(new)
            out.append(group)
        return out
    def boolean(active,d):
        # Each vertex has two choices. Literal 2*i+b denotes choosing b.
        vs=sorted(active);pos={v:i for i,v in enumerate(vs)};opts=[colors(d[u]) for u in vs]
        m=2*len(vs);adj=[set() for _ in range(m)];rev=[set() for _ in range(m)]
        for u in vs:
            i=pos[u]
            for v in a[u]&active:
                tick()
                if u>=v:continue
                j=pos[v]
                for c in set(opts[i])&set(opts[j]):
                    p=2*i+opts[i].index(c);q=2*j+opts[j].index(c)
                    adj[p].add(q^1);rev[q^1].add(p);adj[q].add(p^1);rev[p^1].add(q)
        order=[];seen=set()
        for s in range(m):
            if s in seen:continue
            seen.add(s);stack=[(s,iter(sorted(adj[s])))]
            while stack:
                tick();u,it=stack[-1];v=next(it,None)
                if v is None:order.append(u);stack.pop()
                elif v not in seen:seen.add(v);stack.append((v,iter(sorted(adj[v]))))
        comp=[-1]*m;idx=0
        for s in reversed(order):
            if comp[s]>=0:continue
            comp[s]=idx;stack=[s]
            while stack:
                u=stack.pop();tick(len(rev[u])+1)
                for v in rev[u]:
                    if comp[v]<0:comp[v]=idx;stack.append(v)
            idx+=1
        def path(s,t):
            prev={s:None};q=deque([s])
            while q and t not in prev:
                u=q.popleft();tick(len(adj[u])+1)
                for v in sorted(adj[u]):
                    if v not in prev:prev[v]=u;q.append(v)
            p=[t]
            while p[-1]!=s:p.append(prev[p[-1]])
            return p[::-1]
        stats['boolean_switches']+=1
        for i in range(len(vs)):
            p=2*i
            if comp[p]==comp[p+1]:return None,{'kind':'boolean','paths':[path(p,p+1),path(p+1,p)]}
        return {u:opts[i][int(comp[2*i+1]>comp[2*i])] for i,u in enumerate(vs)},None
    def rec(active,d):
        stats['states']+=1;tick()
        if stats['states']>max_states:raise Budget('state budget')
        if not propagation(active,d):return None,{'kind':'conflict'}
        fixed={u:colors(d[u])[0] for u in active if d[u].bit_count()==1}
        active=active-set(fixed);peeled=[]
        # If degree < palette size, any residual solution extends locally.
        while active:
            tick(len(active));u=next((v for v in sorted(active) if len(a[v]&active)<d[v].bit_count()),None)
            if u is None:break
            active.remove(u);peeled.append(u);stats['peeled']+=1
        def lift(x):
            x.update(fixed)
            for u in reversed(peeled):
                used={x[v] for v in a[u] if v in x};x[u]=next(c for c in colors(d[u]) if c not in used)
            return x
        if not active:return lift({}),None
        # Dropping peeled/fixed vertices is reversible for feasibility. An UNSAT
        # proof may use the residual induced graph without needing those vertices.
        key=tuple((u,d[u]) for u in sorted(active))
        if key in cache:
            stats['cache_hits']+=1;return None,cache[key]
        groups=components(active)
        if len(groups)>1:
            stats['factor_splits']+=1;x={}
            for g in groups:
                y,p=rec(g,d.copy())
                if p is not None:
                    proof={'kind':'factor','vertices':sorted(g),'child':p};cache[key]=proof;return None,proof
                x.update(y)
            return lift(x),None
        core={u for u in active if d[u].bit_count()==2}
        if core:
            # A contradictory Boolean core refutes the entire mixed-palette
            # relation. A satisfying core is NOT a proof of global feasibility.
            x,p=boolean(core,d)
            if p is not None:
                if core!=active:
                    stats['mixed_core_refutations']+=1
                    p=dict(p,vertices=sorted(core))
                cache[key]=p;return None,p
            if core==active:return lift(x),None
        # Adaptive coordinate choice: choose a small palette, then maximize
        # propagation into other small palettes. Each branch is exhaustive.
        def score(u):
            ns=a[u]&active;tick(len(ns)+1)
            return (d[u].bit_count(),-sum(d[v].bit_count()==2 for v in ns),-len(ns),u)
        u=min(active,key=score);proofs=[];stats['branch_nodes']+=1
        for c in colors(d[u]):
            dd=d.copy();dd[u]=1<<c;y,p=rec(active,dd)
            if p is None:return lift(y),None
            proofs.append([c,p])
        proof={'kind':'branch','vertex':u,'children':proofs};cache[key]=proof;return None,proof
    d=[7]*n;anchor=list(max(e,key=lambda uv:(len(a[uv[0]])+len(a[uv[1]]),-uv[0],-uv[1]))) if e else []
    if anchor:d[anchor[0]]=1;d[anchor[1]]=2
    base={'format':FORMAT,'sha256':digest(n,e)}
    try:
        x,p=rec(set(range(n)),d)
        if p is None:
            model=[x[u] for u in range(n)]
            if any(model[u]==model[v] for u,v in e):raise RuntimeError('invalid model')
            cert=dict(base,verdict='SAT',colors=model)
        else:cert=dict(base,verdict='UNSAT',anchor=anchor,proof=p)
    except (Budget,RecursionError) as ex:
        cert=None;stats['reason']=str(ex) or 'recursion limit'
    return cert,dict(stats,seconds=time.perf_counter()-start)

def main():
    from CornfieldLabs_Hardy_Omega import verify,load
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    q=s.add_parser('solve');q.add_argument('graph');q.add_argument('certificate');q.add_argument('--states',type=int,default=10000);q.add_argument('--work',type=int,default=5000000)
    q=s.add_parser('verify');q.add_argument('graph');q.add_argument('certificate')
    args=p.parse_args();g=load(args.graph)
    if args.cmd=='verify':
        ok=verify(g['n'],g['edges'],load(args.certificate));print('VERIFIED' if ok else 'REJECTED');return 0 if ok else 1
    cert,st=solve(g['n'],g['edges'],args.states,args.work)
    if cert is None:print(json.dumps(dict(verdict='UNKNOWN',stats=st),indent=2));return 2
    if not verify(g['n'],g['edges'],cert):raise RuntimeError('checker rejected evidence')
    Path(args.certificate).write_text(json.dumps(cert,separators=(',',':'))+'\n')
    print(json.dumps(dict(verdict=cert['verdict'],verified=True,stats=st),indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
