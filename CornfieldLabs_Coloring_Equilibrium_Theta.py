#!/usr/bin/env python3
"""Coloring Equilibrium Theta | Transition Closure.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact minimax search in a multiplicity quotient, with bounded resources.
"""
import argparse,heapq,json,time
from pathlib import Path
from CornfieldLabs_Hardy_Theta import FORMAT,Quotient,load,verify

def solve(g,max_states=50000,max_steps=3000000):
    t=time.perf_counter();stats={'states':0,'transitions':0}
    def finish(c,reason):return c,dict(stats,reason=reason,seconds=time.perf_counter()-t)
    try:Q=Quotient(g)
    except (ValueError,KeyError,TypeError,IndexError):return finish(None,'unsupported graph or representation limit')
    stats.update(vertices=Q.n,edges=len(Q.edges),templates=len(Q.groups),boundary=Q.k,state_coordinates=Q.size,quotient_bound_bits=Q.bound.bit_length())
    if max_states<1 or max_steps<0:return finish(None,'budget')
    s=Q.start;E=Q.energy(s);best={s:E};parent={s:None};serial=0
    def priority(s,h):
        # Minimax cost is primary; remaining keys only break ties.
        concentration=sum(max(s[o:o+len(z)]) for o,z,*_ in Q.groups)
        return h,Q.energy(s),-concentration
    heap=[(*priority(s,E),serial,s)];goal=None
    while heap:
        h,_,_,_,s=heapq.heappop(heap)
        if best[s]!=h:continue
        stats['states']+=1
        if Q.energy(s)==0:goal=s;break
        for y,move in Q.neighbors(s):
            stats['transitions']+=1
            if stats['transitions']>max_steps:return finish(None,'transition budget')
            h2=max(h,Q.energy(y))
            if h2<best.get(y,float('inf')):
                if y not in best and len(best)>=max_states:return finish(None,'state budget')
                best[y]=h2;parent[y]=(s,move);serial+=1;heapq.heappush(heap,(*priority(y,h2),serial,y))
    stats['discovered']=len(best)
    c={'format':FORMAT,'sha256':Q.sha,'verdict':'UNSAT','basin':[]}
    if goal is None:c['basin']=[list(s) for s in sorted(best)]
    else:
        h=best[goal];s=goal;rev=[]
        while parent[s] is not None:s,move=parent[s];rev.append(move)
        path=[]
        for move in reversed(rev):
            if move[0]==1 and path and tuple(path[-1][:4])==move:path[-1][4]+=1
            else:path.append([*move,1])
        c.update(verdict='SAT',peak=h,path=path,basin=[list(s) for s in sorted(best) if best[s]<h])
    v=verify(g,c,max_states,max_steps)
    if not v:return finish(None,'checker rejected or budget')
    stats.update(basin_states=v['basin_states'],path_runs=len(c.get('path',[])),literal_moves=v.get('literal_moves',0))
    return finish(c,'verified exact transition closure')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['solve']);p.add_argument('graph');p.add_argument('proof');p.add_argument('--max-states',type=int,default=50000);p.add_argument('--max-steps',type=int,default=3000000);a=p.parse_args()
    c,s=solve(load(a.graph),a.max_states,a.max_steps);print(json.dumps({'status':c['verdict'] if c else 'UNKNOWN','peak':c.get('peak') if c else None,'stats':s},indent=2))
    if c is None:return 2
    Path(a.proof).write_text(json.dumps(c,separators=(',',':'))+'\n');return 0
if __name__=='__main__':raise SystemExit(main())
