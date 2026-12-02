#!/usr/bin/env python3
"""Coloring Equilibrium Xi | Recursive Geometry.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact recursive feasibility, depth-layer traversal, bounded minimax quotient.
"""
import argparse, heapq, json, time
from pathlib import Path
from CornfieldLabs_Hardy_Xi import FORMAT, Geometry, load, verify

def solve(g,max_states=50000,max_steps=3000000,max_dp=200000,force_search=False):
    t=time.perf_counter();stats=dict(states=0,transitions=0)
    def finish(c,reason):return c,dict(stats,reason=reason,seconds=time.perf_counter()-t)
    try:
        Q=Geometry(g,max_dp=max_dp);count=Q.count();stats.update(vertices=Q.n,edges=len(Q.edges),depth=Q.height,templates=len(Q.types)-1,quotient_states=str(count) if count is not None else 'above counting cap')
        minimum=Q.minimum();stats.update(minimum=minimum,dp_calls=Q.dp_calls)
        base=dict(format=FORMAT,sha256=Q.sha)
        if minimum:
            c=dict(base,mode='minimum',verdict='UNSAT',minimum=minimum)
            return finish(c,'exact recursive minimum')
        e=Q.energy(Q.start);best_schedule=None
        for order in (list(range(Q.height)),list(reversed(range(Q.height)))):
            h,m,_=Q.schedule(order)
            if best_schedule is None or h<best_schedule['peak']:best_schedule=dict(base,mode='schedule',verdict='SAT',order=order,peak=h)
            if h==e:break
        if best_schedule['peak']==e and not force_search:return finish(best_schedule,'optimal depth-layer traversal')
        def fallback(reason):return finish(None if force_search else best_schedule,reason)
        if max_states<1 or max_steps<0:return fallback('search budget')
        start=Q.start;best={start:e};parents={start:None};queue=[(e,e,0,start)];serial=0;goal=None
        while queue:
            h,energy,_,s=heapq.heappop(queue)
            if best[s]!=h:continue
            stats['states']+=1
            if energy==0:goal=s;break
            for y in Q.neighbors(s):
                stats['transitions']+=1
                if stats['transitions']>max_steps:return fallback('transition budget; schedule upper bound only')
                ey=Q.energy(y);h2=max(h,ey)
                if h2>best_schedule['peak'] or h2>=best.get(y,float('inf')):continue
                if y not in best and len(best)>=max_states:return fallback('state budget; schedule upper bound only')
                best[y]=h2;parents[y]=s;serial+=1;heapq.heappush(queue,(h2,ey,serial,y))
        if goal is None:return fallback('search exhausted unexpectedly')
        h=best[goal];path=[];s=goal
        while parents[s] is not None:path.append(s);s=parents[s]
        c=dict(base,mode='quotient',verdict='SAT',peak=h,path=list(reversed(path)),basin=sorted(s for s in best if best[s]<h))
        stats['discovered']=len(best);stats['basin']=len(c['basin']);return finish(c,'exact recursive minimax')
    except (ValueError,KeyError,TypeError,IndexError,OverflowError,RecursionError):return finish(None,'unsupported graph or DP/depth budget')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['solve']);p.add_argument('graph');p.add_argument('proof');p.add_argument('--max-states',type=int,default=50000);p.add_argument('--max-steps',type=int,default=3000000);p.add_argument('--max-dp',type=int,default=200000);p.add_argument('--exact',action='store_true');a=p.parse_args()
    g=load(a.graph);c,s=solve(g,a.max_states,a.max_steps,a.max_dp,a.exact);v=verify(g,c,a.max_states,a.max_steps,a.max_dp) if c else None
    if not v:print(json.dumps(dict(status='UNKNOWN',stats=s)));return 2
    Path(a.proof).write_text(json.dumps(c,separators=(',',':'))+'\n');print(json.dumps(dict(status=c['verdict'],stats=s,verification={k:v0 for k,v0 in v.items() if k!='colors'}),indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
