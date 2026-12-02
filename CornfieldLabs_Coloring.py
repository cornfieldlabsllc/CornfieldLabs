#!/usr/bin/env python3
'''CornfieldLabs Coloring | Chromatic Obstruction Laboratory.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Automatic recognition of positive one-hot graph-coloring CNF, followed by
clique, odd-cycle, join and Mycielski proof composition. Bounded DSATUR
produces SAT witnesses, not uncertified UNSAT verdicts. Standard library.
'''
import argparse
from collections import defaultdict, deque
import copy
import itertools
import json
from pathlib import Path
import random
import time
import CornfieldLabs_Hardy_Coloring as H


def recognize(db):
    # Only use disjoint positive choice clauses of a common width.
    by_width=defaultdict(list)
    for c in sorted(db):
        if c and c[0]>0: by_width[len(c)].append(c)
    if not by_width: return [],[]
    raw=max(by_width.values(),key=lambda gs:(len(gs),len(gs[0])))
    owner={}; groups=[]
    for g in raw:
        if any(v in owner for v in g): continue
        for j,v in enumerate(g): owner[v]=(len(groups),j)
        groups.append(list(g))
    k=len(raw[0]); links=defaultdict(set)
    for c in db:
        if len(c)!=2 or c[1]>=0 or -c[0] not in owner or -c[1] not in owner: continue
        (a,i),(b,j)=owner[-c[0]],owner[-c[1]]
        if a>b: a,b,i,j=b,a,j,i
        if a!=b: links[a,b].add((i,j))
    network=[[] for _ in groups]
    for (a,b),pairs in links.items():
        if len(pairs)==k and len({i for i,j in pairs})==k and len({j for i,j in pairs})==k:
            f=dict(pairs);g={j:i for i,j in pairs}
            network[a].append((b,f));network[b].append((a,g))
    orders={}
    for root in range(len(groups)):
        if root in orders: continue
        orders[root]=list(range(k)); q=deque([root])
        while q:
            a=q.popleft()
            for b,f in network[a]:
                if b not in orders:
                    orders[b]=[f[i] for i in orders[a]]; q.append(b)
    groups=[[g[i] for i in orders[a]] for a,g in enumerate(groups)]
    # Inconsistent alignments and extra exclusions are harmless: keep only
    # edges with a full verified set of same-color exclusions.
    adj=[set() for _ in groups]
    for a,b in links:
        if all(tuple(sorted((-x,-y))) in db for x,y in zip(groups[a],groups[b])):
            adj[a].add(b);adj[b].add(a)
    return groups,adj


def odd_cycle(adj,vs):
    color={};parent={}
    for root in sorted(vs):
        if root in color: continue
        color[root]=0;parent[root]=None;q=deque([root])
        while q:
            a=q.popleft()
            for b in sorted(adj[a]&vs):
                if b not in color:
                    color[b]=1-color[a];parent[b]=a;q.append(b)
                elif color[a]==color[b]:
                    p=[];x=a
                    while x is not None: p.append(x);x=parent[x]
                    pos={x:i for i,x in enumerate(p)};r=[];x=b
                    while x not in pos: r.append(x);x=parent[x]
                    return p[:pos[x]+1]+r[::-1]
    return None


def complement_parts(adj,vs):
    left=set(vs); parts=[]
    while left:
        a=min(left);left.remove(a);part={a};q=[a]
        while q:
            b=q.pop();new=left-adj[b];left-=new;part|=new;q.extend(new)
        parts.append(part)
    return parts


def obstruction(adj,vs,depth=0):
    # Return a proof, its lower bound, and its actual support.
    if depth>40: return {'rule':'clique','vertices':[min(vs)]},1,{min(vs)}
    if all(len(adj[v]&vs)==len(vs)-1 for v in vs):
        return {'rule':'clique','vertices':sorted(vs)},len(vs),set(vs)
    parts=complement_parts(adj,vs)
    if len(parts)>1:
        results=[obstruction(adj,p,depth+1) for p in parts]
        return {'rule':'join','parts':[r[0] for r in results]},sum(r[1] for r in results),set().union(*(r[2] for r in results))
    # Exact Mycielski signature, independent of vertex or color labeling.
    if len(vs)>=5 and len(vs)%2:
        half=(len(vs)-1)//2
        for apex in sorted(vs):
            shadows=adj[apex]&vs
            if len(shadows)!=half or any(adj[x]&shadows for x in shadows): continue
            base=vs-shadows-{apex}; buckets=defaultdict(list)
            for b in sorted(shadows): buckets[frozenset(adj[b]&base)].append(b)
            mapping={}
            for a in sorted(base):
                bucket=buckets[frozenset(adj[a]&base)]
                if not bucket: break
                mapping[a]=bucket.pop()
            if len(mapping)!=half: continue
            proof,q,s=obstruction(adj,base,depth+1)
            if q>=2:
                pairs=[[a,mapping[a]] for a in sorted(s)]
                return {'rule':'mycielski','base':proof,'pairs':pairs,'apex':apex},q+1,s|{b for a,b in pairs}|{apex}
    # Greedy clique lower bound, with several starting vertices.
    best=[]
    order=sorted(vs,key=lambda v:(-len(adj[v]&vs),v))
    for a in order[:32]:
        clique=[a];avail=(adj[a]&vs)
        while avail:
            b=max(avail,key=lambda v:(len(adj[v]&avail),-v))
            clique.append(b);avail &= adj[b]
        if len(clique)>len(best): best=clique
    cycle=odd_cycle(adj,vs)
    if cycle and len(best)<3: return {'rule':'odd-cycle','vertices':cycle},3,set(cycle)
    return {'rule':'clique','vertices':best},len(best),set(best)


def dsatur(adj,k,budget):
    colors={};steps=0
    def rec():
        nonlocal steps
        if len(colors)==len(adj): return True
        if steps>=budget: return False
        steps+=1
        v=max((v for v in range(len(adj)) if v not in colors),key=lambda v:(len({colors[w] for w in adj[v] if w in colors}),len(adj[v]),-v))
        forbidden={colors[w] for w in adj[v] if w in colors}
        # color symmetry: only one previously unused color need be tried.
        max_used=max(colors.values(),default=-1)
        for c in range(min(k,max_used+2)):
            if c in forbidden: continue
            colors[v]=c
            if rec(): return True
            del colors[v]
            if steps>=budget: break
        return False
    try: return dict(colors) if rec() else None
    except RecursionError: return None


def solve(cs,n,budget=10000):
    db=H.clean(cs,n);groups,adj=recognize(db)
    if not groups: return None
    k=len(groups[0]); proof,bound,s=obstruction(adj,set(range(len(groups))))
    ev=None
    if bound>k:
        # Only retain graph vertices used by the proof; no irrelevant edges.
        edges=[[a,b] for a in sorted(s) for b in sorted(adj[a]&s) if a<b]
        ev=dict(verdict='UNSAT',format=H.FORMAT,groups=groups,edges=edges,proof=proof)
    else:
        coloring=dsatur(adj,k,budget)
        if coloring is not None:
            x=[0]*n
            for a,c in coloring.items(): x[groups[a][c]-1]=1
            ev=dict(verdict='SAT',model=x)
    if ev is None: return None
    record=dict(version=H.VERSION,problem_sha256=H.digest(db,n),verdict=ev['verdict'],evidence=ev)
    return record if H.verify(cs,n,record)['verified'] else None


def complete(n): return n,set(itertools.combinations(range(n),2))
def cycle(n): return n,{tuple(sorted((a,(a+1)%n))) for a in range(n)}
def myc(g):
    n,e=g; out=set(e)
    for a,b in e: out.update([(a,b+n),(b,a+n)])
    out.update((a+n,2*n) for a in range(n));return 2*n+1,out

def join(a,b):
    n,e=a;m,f=b
    return n+m,e|{(u+n,v+n) for u,v in f}|{(u,v+n) for u in range(n) for v in range(m)}

def encode(g,k,seed=0):
    n,e=g;r=random.Random(seed);v=list(range(1,n*k+1));r.shuffle(v)
    groups=[v[i*k:(i+1)*k] for i in range(n)]
    cs=[list(row) for row in groups]
    cs.extend([-a,-b] for row in groups for a,b in itertools.combinations(row,2))
    cs.extend([-groups[a][c],-groups[b][c]] for a,b in sorted(e) for c in range(k))
    r.shuffle(cs)
    for c in cs:r.shuffle(c)
    return cs,n*k


def write_cnf(path,cs,n):
    with open(path,'w') as f:
        f.write(f'p cnf {n} {len(cs)}\n')
        for c in cs:f.write(' '.join(map(str,c))+' 0\n')


def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd')
    s=sub.add_parser('solve');s.add_argument('cnf');s.add_argument('--out',required=True);s.add_argument('--budget',type=int,default=10000)
    d=sub.add_parser('demo');d.add_argument('--out',default='coloring_evidence');d.add_argument('--seed',type=int,default=20261201);d.add_argument('--full',action='store_true')
    a=p.parse_args()
    if a.cmd=='solve':
        cs,n=H.read_cnf(a.cnf);record=solve(cs,n,a.budget)
        if record is None: print('UNKNOWN');return 2
        Path(a.out).write_bytes(H.compact(record));print(H.verify(cs,n,record));return 0
    demo(Path(getattr(a,'out','coloring_evidence')),getattr(a,'seed',20261201),getattr(a,'full',False));return 0


def demo(out,seed,full=False):
    out.mkdir(parents=True,exist_ok=True)
    cases=[('clique-12',complete(12),11),('odd-cycle-101',cycle(101),2),('wheel-101',join(complete(1),cycle(101)),3),('join-three-C5',join(join(cycle(5),cycle(5)),cycle(5)),8)]
    g=complete(2)
    for q in range(3,10 if full else 8):
        g=myc(g);cases.append((f'mycielski-{q}',g,q-1))
    cases.extend([('mycielski-4-SAT',myc(cycle(5)),4),('even-cycle-SAT',cycle(100),2),('clique-SAT',complete(8),8)])
    print('CORNFIELDLABS COLORING | The Geometry of Impossibility')
    rows=[]
    for i,(name,g,k) in enumerate(cases):
        cs,n=encode(g,k,seed+i);t=time.perf_counter();rec=solve(cs,n);elapsed=time.perf_counter()-t
        t=time.perf_counter();check=H.verify(cs,n,rec) if rec else {'verified':False};vt=time.perf_counter()-t
        row=dict(name=name,vertices=g[0],edges=len(g[1]),colors=k,variables=n,clauses=len(cs),verdict=rec['verdict'] if rec else 'UNKNOWN',verified=check['verified'],lower_bound=check.get('lower_bound'),solve_seconds=elapsed,verify_seconds=vt,certificate_bytes=len(H.compact(rec)) if rec else 0)
        rows.append(row);print(json.dumps(row),flush=True)
        if rec:
            write_cnf(out/(name+'.cnf'),cs,n);(out/(name+'.json')).write_bytes(H.compact(rec))
        assert check['verified'] and row['verdict']==('SAT' if name.endswith('SAT') and not name.endswith('UNSAT') else 'UNSAT'),row
    (out/'results.txt').write_text('\n'.join(json.dumps(r) for r in rows)+'\n')
    print('A graph may have no triangle, yet demand '+('nine' if full else 'seven')+' colors. The proof is a composition of checked obstructions.')

if __name__=='__main__': raise SystemExit(main())
