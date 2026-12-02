#!/usr/bin/env python3
"""CornfieldLabs Coloring Equilibrium Sigma | Collective Traversal.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact local sublevel searches with a fixed shared interface. Reuse identical
boundary-conditioned templates, then schedule their constructive passages.
A bounded solver: UNKNOWN does not imply UNSAT. No universal polynomial claim.
"""
import argparse
from collections import deque
import json
from pathlib import Path
import time
from CornfieldLabs_Hardy_Sigma import FORMAT, load, normalize, digest, verify


def local_solve(edges,pins,start,stats,max_states,max_moves):
    n=len(start); adj=[[] for _ in start]
    for u,v in edges:adj[u].append(v);adj[v].append(u)
    def energy(s):return sum(s[u]==s[v] for u,v in edges)+sum(pins[i][int(c)] for i,c in enumerate(s))
    E=energy(start)
    if E==0:return {'path':[start],'first_peak':0,'cut':[]}
    first=None;cut=[]
    for h in range(E,len(edges)+sum(map(sum,pins))+1):
        if stats['states']>=max_states:return None
        q=deque([start]);parent={start:None};vals={start:E};stats['states']+=1;goal=None
        while q:
            s=q.popleft();val=vals[s]
            if val<E and first is None:first=h
            if val==0:goal=s;break
            for u in range(n):
                old=int(s[u]);counts=list(pins[u])
                for v in adj[u]:counts[int(s[v])]+=1
                for c in range(3):
                    if c==old:continue
                    if stats['moves']>=max_moves:return None
                    stats['moves']+=1;nv=val+counts[c]-counts[old]
                    if nv>h:continue
                    z=s[:u]+str(c)+s[u+1:]
                    if z in parent:continue
                    if stats['states']>=max_states:return None
                    stats['states']+=1;parent[z]=s;vals[z]=nv;q.append(z)
        if goal is not None:
            path=[];s=goal
            while s is not None:path.append(s);s=parent[s]
            return {'path':path[::-1],'first_peak':first,'cut':cut}
        if first is None:cut=sorted(parent)
        # All states are reachable at the maximum possible energy. If the
        # complete search found no zero target, return UNKNOWN, not UNSAT.
    return None


def solve(g,max_states=100000,max_moves=3000000,max_checks=20000000):
    t=time.perf_counter();n,edges,x,boundary,adj=normalize(g);B=set(boundary)
    if any(type(v) is not int or v<0 for v in (max_states,max_moves,max_checks)):raise ValueError('invalid budget')
    stats={'states':0,'moves':0,'blocks':0,'templates':0,'boundary':len(B)}
    def finish(c,reason):return c,dict(stats,reason=reason,seconds=time.perf_counter()-t)
    if any(u in B and v in B and x[u]==x[v] for u,v in edges):return finish(None,'boundary conflict')
    left=set(range(n))-B;groups={}
    # Linear scan avoids repeated min(left) over a large vertex set.
    for root in range(n):
        if root not in left:continue
        left.remove(root);stack=[root];block=[root]
        while stack:
            u=stack.pop()
            for v in adj[u]:
                if v in left:left.remove(v);stack.append(v);block.append(v)
        block.sort();ix={u:i for i,u in enumerate(block)};ee=[];pins=[]
        for u in block:
            counts=[0,0,0]
            for v in adj[u]:
                if v in B:counts[x[v]]+=1
                elif ix[u]<ix[v]:ee.append((ix[u],ix[v]))
            pins.append(tuple(counts))
        key=tuple(sorted(ee)),tuple(pins),''.join(str(x[u]) for u in block)
        groups.setdefault(key,[]).append(block)
    stats.update(blocks=sum(map(len,groups.values())),templates=len(groups))
    out=[];info=[];total=0
    for (ee,pins,start),blocks in groups.items():
        p=local_solve(ee,pins,start,stats,max_states,max_moves)
        if p is None:return finish(None,'local search budget or no fixed-boundary target')
        def energy(s):return sum(s[u]==s[v] for u,v in ee)+sum(pins[i][int(c)] for i,c in enumerate(s))
        E=energy(start);peak=max(map(energy,p['path']));count=len(blocks)
        total+=count*E;info.append((count,E,p['first_peak']-E,peak-E));out.append(dict(p,blocks=blocks))
    def bound(col):
        rem=total;top=total
        for row in sorted(info,key=lambda r:r[col]):
            count,E=row[:2]
            if E==0:continue
            top=max(top,rem+row[col]);rem-=count*E
        return top
    lo,hi=bound(2),bound(3)
    # Canonical serialized order is the executable upper schedule.
    out=[p for _,p in sorted(zip(info,out),key=lambda pair:pair[0][3])]
    cert={'format':FORMAT,'sha256':digest(n,edges,x,boundary),'lower':lo,'upper':hi,'groups':out}
    if verify(g,cert,max_checks) is None:return finish(None,'verification rejected or budget exhausted')
    return finish(cert,'optimal fixed-interface barrier' if lo==hi else 'verified fixed-interface interval')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['solve']);p.add_argument('graph');p.add_argument('certificate');p.add_argument('--max-states',type=int,default=100000);p.add_argument('--max-moves',type=int,default=3000000);p.add_argument('--max-checks',type=int,default=20000000);a=p.parse_args()
    cert,stats=solve(load(a.graph),a.max_states,a.max_moves,a.max_checks)
    print(json.dumps({'status':'VERIFIED' if cert else 'UNKNOWN','lower':cert['lower'] if cert else None,'upper':cert['upper'] if cert else None,'stats':stats},indent=2))
    if cert is None:return 2
    Path(a.certificate).write_text(json.dumps(cert,separators=(',',':'))+'\n');return 0

if __name__=='__main__':raise SystemExit(main())
