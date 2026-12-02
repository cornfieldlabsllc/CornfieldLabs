#!/usr/bin/env python3
"""CornfieldLabs Coloring Equilibrium Psi | Topological Escape.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Exact budgeted sublevel reachability with global color symmetry, path lifting,
and independently verifiable upper/lower barrier witnesses. No universal
polynomial bound on basin size. Budget exhaustion is UNKNOWN, never UNSAT.
"""
import argparse
from collections import deque
import hashlib
import json
from pathlib import Path
import time
from CornfieldLabs_Hardy_Psi import load, verify, FORMAT, PRODUCT


def canonical(x):
    # First-occurrence normalization of three global color labels.
    d={}; out=[]
    for c in x:
        if c not in d: d[c]=str(len(d))
        out.append(d[c])
    return ''.join(out)


def normalize(g):
    n=g['n']; x=g['initial']; e=g['edges']
    if type(n) is not int or n<0 or type(x) is not list or len(x)!=n or any(type(c) is not int or c not in (0,1,2) for c in x): raise ValueError('invalid initial coloring')
    adj=[set() for _ in range(n)]
    for edge in e:
        if len(edge)!=2 or any(type(v) is not int or not 0<=v<n for v in edge) or edge[0]==edge[1]: raise ValueError('invalid edge')
        u,v=edge; adj[u].add(v); adj[v].add(u)
    return n,sorted((u,v) for u in range(n) for v in adj[u] if u<v),adj,''.join(map(str,x))


def solve(g, target=0, max_states=100000, max_moves=3000000, max_peak=None):
    n,e,adj,initial=normalize(g); t=time.perf_counter()
    if any(type(v) is not int or v<0 for v in (target,max_states,max_moves)) or target>len(e) or (max_peak is not None and (type(max_peak) is not int or max_peak<0)): raise ValueError('invalid limits')
    def energy(s): return sum(s[u]==s[v] for u,v in e)
    start=canonical(initial); E=energy(start); cap=len(e) if max_peak is None else min(max_peak,len(e))
    stats={'states':0,'moves_checked':0,'rounds':[], 'initial_energy':E}
    cut=[]
    def result(cert,reason):
        return cert,dict(stats,reason=reason,seconds=time.perf_counter()-t)
    for h in range(E,cap+1):
        if stats['states']>=max_states:return result(None,'state budget')
        # BFS on the quotient graph induced by energy <= h.
        q=deque([start]); parent={start:None}; energies={start:E}; stats['states']+=1
        goal=None
        while q:
            s=q.popleft(); val=energies[s]
            if val<=target: goal=s; break
            for u in range(n):
                old=s[u]; counts=[0,0,0]
                for v in adj[u]: counts[int(s[v])]+=1
                for c in '012':
                    if c==old:continue
                    if stats['moves_checked']>=max_moves:return result(None,'move budget')
                    stats['moves_checked']+=1
                    nv=val+counts[int(c)]-counts[int(old)]
                    if nv>h:continue
                    z=canonical(s[:u]+c+s[u+1:])
                    if z in parent:continue
                    if stats['states']>=max_states:return result(None,'state budget')
                    # Keep original representative move to lift the quotient path.
                    parent[z]=(s,u,c); energies[z]=nv; q.append(z); stats['states']+=1
        stats['rounds'].append({'peak':h,'states':len(parent),'found':goal is not None})
        if goal is None:
            cut=sorted(parent); continue
        # Recover moves in the canonical representatives, then transport each
        # move to the current literal coloring using the global permutation.
        route=[]; z=goal
        while parent[z] is not None:
            s,u,c=parent[z]; route.append((s,u,c,z)); z=s
        x=initial; path=[x]
        for s,u,c,z in reversed(route):
            if canonical(x)!=s:raise RuntimeError('path lift mismatch')
            d=dict(zip(s,x)); unused=iter(sorted(set('012')-set(d.values())))
            for a in '012':
                if a not in d:d[a]=next(unused)
            x=x[:u]+d[c]+x[u+1:]
            if canonical(x)!=z:raise RuntimeError('path lift mismatch')
            path.append(x)
        cert={'format':FORMAT,'sha256':hashlib.sha256(json.dumps([n,e,g['initial']],separators=(',',':')).encode()).hexdigest(), 'target':target,'peak':h,'path':path,'cut':cut}
        if not verify(g,cert):raise RuntimeError('Hardy Psi rejected certificate')
        return result(cert,'verified optimal barrier')
    return result(None,'no target found within peak limit')


def solve_product(g,max_states=100000,max_moves=3000000,max_peak=None):
    """Factor disconnected graphs, memoize exact repeated local graphs.
    A matching global lower/upper bound is required for optimality.
    If bounds fail to match, return UNKNOWN rather than claim optimality.
    """
    n,e,adj,initial=normalize(g);t=time.perf_counter(); left=set(range(n));groups={}
    while left:
        root=min(left);left.remove(root);stack=[root];block=[root]
        while stack:
            u=stack.pop()
            for v in adj[u]:
                if v in left:left.remove(v);stack.append(v);block.append(v)
        block.sort();idx={u:i for i,u in enumerate(block)}
        ee=sorted((idx[u],idx[v]) for u in block for v in adj[u] if u<v)
        xx=tuple(int(initial[u]) for u in block)
        groups.setdefault((tuple(ee),xx),[]).append(block)
    certs=[];states=moves=total=0;deltas=[]
    stats={'components':sum(map(len,groups.values())),'distinct_templates':len(groups)}
    def result(c,reason):return c,dict(stats,states=states,moves_checked=moves,reason=reason,seconds=time.perf_counter()-t)
    for (ee,xx),blocks in groups.items():
        local={'n':len(xx),'edges':[list(e) for e in ee],'initial':list(xx)}
        p,st=solve(local,max_states=max_states-states,max_moves=max_moves-moves)
        states+=st['states'];moves+=st['moves_checked']
        if p is None:return result(None,'local '+st['reason'])
        E=st['initial_energy'];delta=p['peak']-E
        if E and delta and any(sum(s[u]==s[v] for u,v in ee)<E for s in p['cut']):return result(None,'local cut allows partial improvement')
        total+=len(blocks)*E
        if E:deltas.append(delta)
        certs.append((delta,E,{'components':blocks,'proof':p}))
    certs.sort(key=lambda row:row[0]);remaining=total;upper=total
    for delta,E,group in certs:
        upper=max(upper,remaining+delta);remaining-=E*len(group['components'])
    lower=total+(min(deltas) if deltas else 0)
    stats.update(initial_energy=total,lower=lower,upper=upper)
    if lower!=upper or (max_peak is not None and upper>max_peak):return result(None,'global bounds do not close or peak limit')
    cert={'format':PRODUCT,'sha256':hashlib.sha256(json.dumps([n,e,g['initial']],separators=(',',':')).encode()).hexdigest(),'peak':upper,'groups':[row[2] for row in certs]}
    if not verify(g,cert):raise RuntimeError('Hardy Psi rejected product certificate')
    return result(cert,'verified optimal factorized barrier')


def sat_model(g, cert):
    """Export an ordinary Hardy Omega SAT witness after barrier validation."""
    if not verify(g,cert):raise ValueError('unverified barrier')
    n,e,adj,initial=normalize(g)
    if cert['format']==FORMAT:
        x=[int(c) for c in cert['path'][-1]]
    else:
        x=[-1]*n
        for group in cert['groups']:
            end=group['proof']['path'][-1]
            for block in group['components']:
                for u,c in zip(block,end):x[u]=int(c)
    if any(c not in (0,1,2) for c in x) or any(x[u]==x[v] for u,v in e):raise ValueError('target is not a proper coloring')
    return {'format':'coloring-omega-v1','sha256':hashlib.sha256(json.dumps([n,e],separators=(',',':')).encode()).hexdigest(),'verdict':'SAT','colors':x}


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['solve']); p.add_argument('graph'); p.add_argument('certificate');p.add_argument('--target',type=int,default=0);p.add_argument('--max-states',type=int,default=100000);p.add_argument('--max-moves',type=int,default=3000000);p.add_argument('--max-peak',type=int);p.add_argument('--factor',action='store_true');p.add_argument('--model',help='optional Hardy Omega SAT output (target 0 only)'); a=p.parse_args()
    if (a.factor or a.model) and a.target!=0:p.error('--factor and --model support target zero only')
    cert,stats=(solve_product(load(a.graph),a.max_states,a.max_moves,a.max_peak) if a.factor else solve(load(a.graph),a.target,a.max_states,a.max_moves,a.max_peak))
    print(json.dumps({'status':'VERIFIED' if cert else 'UNKNOWN','peak':cert['peak'] if cert else None,'path_moves':len(cert['path'])-1 if cert and 'path' in cert else None,'cut_states':len(cert['cut']) if cert and 'cut' in cert else None,'stats':stats},indent=2))
    if cert is None:return 2
    Path(a.certificate).write_text(json.dumps(cert,separators=(',',':'))+'\n')
    if a.model:Path(a.model).write_text(json.dumps(sat_model(load(a.graph),cert),separators=(',',':'))+'\n')
    return 0

if __name__=='__main__':raise SystemExit(main())
