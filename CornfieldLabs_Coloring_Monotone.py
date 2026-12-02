#!/usr/bin/env python3
'''CornfieldLabs Coloring Monotone. Certified structural 3-color preprocessing.
Uses existing Coloring, Hardy Coloring and Coloring Closure. No general completeness claim.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
'''
import argparse,itertools,json,random,time
from pathlib import Path
from collections import Counter
import CornfieldLabs_Coloring as C
import CornfieldLabs_Hardy_Coloring as H
import CornfieldLabs_Coloring_Closure as E
FORMAT='coloring-monotone-v1'

def edges_of(a,s):return {(u,v) for u in s for v in a[u]&s if u<v}

def assignment(cost):
    '''Minimum cost square assignment (Hungarian algorithm).'''
    n=len(cost);u=[0]*(n+1);v=[0]*(n+1);p=[0]*(n+1);way=[0]*(n+1)
    for i in range(1,n+1):
        p[0]=i;j0=0;mins=[float('inf')]*(n+1);used=[False]*(n+1)
        while True:
            used[j0]=True;i0=p[j0];delta=float('inf');j1=0
            for j in range(1,n+1):
                if not used[j]:
                    cur=cost[i0-1][j-1]-u[i0]-v[j]
                    if cur<mins[j]:mins[j]=cur;way[j]=j0
                    if mins[j]<delta:delta=mins[j];j1=j
            for j in range(n+1):
                if used[j]:u[p[j]]+=delta;v[j]-=delta
                else:mins[j]-=delta
            j0=j1
            if p[j0]==0:break
        while j0:
            j1=way[j0];p[j0]=p[j1];j0=j1
    out=[0]*n
    for j in range(1,n+1):out[p[j]-1]=j-1
    return out

def verify(n,edges,r):
    '''Verify actual graph premises, not the matching or discovery heuristic.'''
    try:
        a=E.adjacency(n,edges)
        if type(r) is not dict or r.get('format')!=FORMAT or r.get('sha256')!=E.graph_digest(a):return False
        if r.get('verdict')=='SAT':
            x=r['colors'];return set(r)=={'format','sha256','verdict','colors'} and type(x) is list and len(x)==n and all(type(c) is int and 0<=c<3 for c in x) and all(x[u]!=x[v] for u in a for v in a[u])
        if r.get('verdict')!='UNSAT':return False
        if set(r)=={'format','sha256','verdict','equality'}:
            return r['equality'].get('verdict')=='UNSAT' and E.verify_graph(n,edges,r['equality'])
        if set(r)!={'format','sha256','verdict','subgraph','proof'}:return False
        b=E.adjacency(n,r['subgraph'])
        return all(b[u]<=a[u] for u in a) and H.lower_bound(r['proof'],[b[i] for i in range(n)])[0]>3
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,RecursionError,OverflowError):return False

def solve(n,edges):
    a=E.adjacency(n,edges);base={'format':FORMAT,'sha256':E.graph_digest(a)}
    def cert(es,proof):
        r=dict(base,verdict='UNSAT',subgraph=[list(x) for x in sorted(es)],proof=proof)
        return r if verify(n,edges,r) else None
    r=E.solve_graph(n,edges)
    if r:
        if r['verdict']=='SAT':return dict(base,verdict='SAT',colors=r['colors'])
        return dict(base,verdict='UNSAT',equality=r)
    left=set(a)
    while left:
        u=min(left);left.remove(u);s={u};todo=[u]
        while todo:
            new=a[todo.pop()]&left;left-=new;s|=new;todo.extend(new)
        proof,q,support=C.obstruction(a,s)
        if q>3:
            r=cert(edges_of(a,support),proof)
            if r:return r
        if len(s)>=5 and len(s)%2:
            for apex in sorted(s):
                shadow=a[apex]&s
                if len(shadow)!=(len(s)-1)//2:continue
                B=s-shadow-{apex};orig=sorted(B);copies=sorted(shadow)
                cost=[[len((a[x]&B)^(a[y]&B)) for y in copies] for x in orig]
                match=dict(zip(orig,(copies[j] for j in assignment(cost))))
                kept={(x,y) for x,y in edges_of(a,B) if y in a[match[x]] and x in a[match[y]]}
                b=E.adjacency(n,kept);proof,q,support=C.obstruction(b,B)
                if q<3:continue
                sub=edges_of(b,support)
                for x,y in list(sub):sub.update([tuple(sorted((match[x],y))),tuple(sorted((match[y],x)))])
                sub.update(tuple(sorted((apex,match[x]))) for x in support)
                r=cert(sub,{'rule':'mycielski','base':proof,'pairs':[[x,match[x]] for x in sorted(support)],'apex':apex})
                if r:return r
        # One-edge repair is polynomial, not arbitrary subset enumeration.
        if len(s)<=80:
            es=edges_of(a,s)
            for edge in sorted(es):
                b=E.adjacency(n,es-{edge});proof,q,support=C.obstruction(b,s)
                if q>3:
                    r=cert(edges_of(b,support),proof)
                    if r:return r
    return None

def selftest(out):
    out.mkdir(parents=True,exist_ok=True);rng=random.Random(20261201);counts=Counter();gap=None;t=time.perf_counter()
    def check(n,e,tag,truth=None):
        nonlocal gap
        if truth is None:truth=E.oracle(n,e)
        r=solve(n,e)
        if r:
            assert verify(n,e,r) and (r['verdict']=='SAT')==truth,(n,e,r)
            counts[tag+'_'+r['verdict']]+=1
        else:
            counts[tag+'_UNKNOWN_'+('SAT' if truth else 'UNSAT')]+=1
            if not truth and gap is None:gap={'n':n,'edges':sorted(e)}
        return r
    for n in range(1,7):
        for _ in range(10):
            cost=[[rng.randrange(20) for _ in range(n)] for _ in range(n)];p=assignment(cost)
            assert sorted(p)==list(range(n)) and sum(cost[i][j] for i,j in enumerate(p))==min(sum(cost[i][j] for i,j in enumerate(q)) for q in itertools.permutations(range(n)))
            counts['matching_exact']+=1
    for n in range(1,6):
        es=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(es)):check(n,[e for i,e in enumerate(es) if mask>>i&1],'exhaustive')
    # The precise unresolved instance from the previous experiment.
    n=11;e={(0,1),(0,4),(0,6),(0,9),(1,2),(1,4),(1,5),(1,7),(2,3),(2,6),(2,8),(3,4),(3,7),(3,9),(4,5),(4,8),(5,10),(6,10),(7,10),(8,10),(9,10)}
    assert E.solve_graph(n,e) is None and not E.oracle(n,e)
    r=check(n,e,'frontier',False);assert r and 'proof' in r
    (out/'recovered_graph.json').write_text(json.dumps({'n':n,'edges':sorted(e)},indent=2));(out/'recovered_proof.json').write_text(json.dumps(r,indent=2))
    for edge in r['subgraph']:
        altered=e-{tuple(edge)};bad=dict(r,sha256=E.graph_digest(E.adjacency(n,altered)))
        assert not verify(n,altered,bad);counts['missing_premise_rejected']+=1
    g=C.cycle(5)
    for depth in (1,2):
        g=C.myc(g);n,orig=g;missing=sorted(set(itertools.combinations(range(n),2))-orig)
        for noise in (1,3,5,10):
            for _ in range(12):
                e=orig|set(rng.sample(missing,noise));perm=list(range(n));rng.shuffle(perm)
                e={tuple(sorted((perm[u],perm[v]))) for u,v in e};check(n,e,f'noisy_{n}_plus{noise}',False)
    for i in range(500):
        n=rng.randint(6,16);p=rng.uniform(.12,.55);e={e for e in itertools.combinations(range(n),2) if rng.random()<p};check(n,e,'random')
    for i in range(120):
        n=rng.randint(15,25);es=list(itertools.combinations(range(n),2));rng.shuffle(es);a={v:set() for v in range(n)};e=set()
        for u,v in es:
            if not a[u]&a[v] and rng.random()<.6:a[u].add(v);a[v].add(u);e.add((u,v))
        check(n,e,'triangle_free')
    if gap:(out/'next_unresolved_graph.json').write_text(json.dumps(gap,indent=2))
    result={'counts':dict(sorted(counts.items())),'incorrect_decisions':0,'new_gap':gap,'elapsed_seconds':time.perf_counter()-t}
    print(json.dumps(result,indent=2));(out/'coloring_monotone_results.txt').write_text(json.dumps(result,indent=2)+'\n')

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd');q=s.add_parser('selftest');q.add_argument('--out',default='monotone_evidence')
    for name in ('solve','verify'):
        q=s.add_parser(name);q.add_argument('input');q.add_argument('certificate')
    a=p.parse_args()
    if a.cmd in (None,'selftest'):selftest(Path(getattr(a,'out','monotone_evidence')));return 0
    g=H.load(a.input);n,e=g['n'],g['edges']
    if a.cmd=='verify':ok=verify(n,e,H.load(a.certificate));print('VERIFIED' if ok else 'REJECTED');return 0 if ok else 1
    r=solve(n,e)
    if r is None:print('UNKNOWN');return 2
    assert verify(n,e,r);Path(a.certificate).write_bytes(H.compact(r));print('VERIFIED',r['verdict']);return 0
if __name__=='__main__':raise SystemExit(main())
