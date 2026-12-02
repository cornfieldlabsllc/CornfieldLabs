#!/usr/bin/env python3
'''CornfieldLabs Coloring Pair Closure. Root-color symmetry + bounded-width RUP.
Requires Coloring Closure and cornfieldlabs_proof_checker. Standard library.
Polynomial but incomplete; no general 3-colorability theorem.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
'''
import argparse,itertools,json,random,time
from collections import Counter,deque
from pathlib import Path
import CornfieldLabs_Coloring_Closure as E
import cornfieldlabs_proof_checker as R
FORMAT='coloring-pair-rup-v1'

def cnf(a):
    cs=[]
    for u in a:
        row=[3*u+c+1 for c in range(3)];cs.append(row)
        cs.extend([-p,-q] for p,q in itertools.combinations(row,2))
        for v in a[u]:
            if u<v:cs.extend([-3*u-c-1,-3*v-c-1] for c in range(3))
    return cs

def verify(n,edges,r):
    try:
        a=E.adjacency(n,edges)
        if type(r) is not dict or set(r)!={'format','sha256','verdict','root','proof'} or r['format']!=FORMAT or r['sha256']!=E.graph_digest(a) or r['verdict']!='UNSAT' or type(r['root']) is not int or r['root'] not in a:return False
        # Every proper coloring can permute colors to give root color 0.
        return R.check(cnf(a)+[[3*r['root']+1]],3*n,{'verdict':'UNSAT','format':'rup-v1','proof':r['proof']})
    except (TypeError,ValueError,KeyError,IndexError,AttributeError):return False

def solve(n,edges,rounds=4):
    a=E.adjacency(n,edges)
    if not n:return None
    root=max(a,key=lambda u:(len(a[u]),-u));anchor=3*root
    # Binary incompatibilities on color assignments, and unary exclusions.
    N=3*n;links=[set() for _ in range(N)];banned=set();proof=[]
    for c in cnf(a):
        if len(c)==2:
            p,q=(-x-1 for x in c);links[p].add(q);links[q].add(p)
    def propagate(assumptions):
        d=[7]*n;q=deque();done=set()
        def remove(p):
            u,c=divmod(p,3);bit=1<<c
            if not d[u]&bit:return True
            d[u]&=~bit
            if not d[u]:return False
            if d[u]&(d[u]-1)==0:q.append(3*u+d[u].bit_length()-1)
            return True
        for p in banned:
            if not remove(p):return True
        q.extend((anchor,*assumptions))
        while q:
            p=q.popleft();u,c=divmod(p,3)
            if not d[u]&(1<<c):return True
            if p in done:continue
            done.add(p)
            for j in range(3):
                if j!=c and not remove(3*u+j):return True
            for v in links[p]:
                if not remove(v):return True
        return False
    def finish():
        return dict(format=FORMAT,sha256=E.graph_digest(a),verdict='UNSAT',root=root,proof=proof+[[]])
    # At most 3n unary and O(n^2) binary exclusions can be added.
    for _ in range(rounds):
        old=len(proof)
        if propagate(()):return finish()
        for p in range(N):
            if p not in banned and propagate((p,)):
                banned.add(p);proof.append([-p-1])
        if propagate(()):return finish()
        for p in range(N):
            if p in banned:continue
            for q in range(p+1,N):
                if q in banned or q in links[p]:continue
                if propagate((p,q)):
                    links[p].add(q);links[q].add(p);proof.append([-p-1,-q-1])
            if propagate(()):return finish()
        if len(proof)==old:break
    return None

def portable_rup(n,edges,r):
    """Lift the conditional proof into an unconditional RUP proof.
    For every root color, permute the proof and append negated anchor to each
    clause. The three derived negative root literals contradict its choice row.
    """
    if not verify(n,edges,r):raise ValueError('invalid conditional proof')
    proof=[]
    for shift in range(3):
        def rename(l):
            u,c=divmod(abs(l)-1,3);v=3*u+(c+shift)%3+1
            return v if l>0 else -v
        anchor=-(3*r['root']+shift+1)
        for c in r['proof']:
            lifted=set(map(rename,c))|{anchor}
            if any(-l in lifted for l in lifted):continue
            proof.append(sorted(lifted))
    proof.append([])
    ev={'verdict':'UNSAT','format':'rup-v1','proof':proof}
    cs=cnf(E.adjacency(n,edges))
    if not R.check(cs,3*n,ev):raise ValueError('lifted proof rejected')
    return cs,ev

def selftest(out):
    out.mkdir(parents=True,exist_ok=True);rng=random.Random(20261201);counts=Counter();t=time.perf_counter();gap=None
    def check(n,e,tag):
        nonlocal gap
        truth=E.oracle(n,e);r=solve(n,e)
        if r:
            assert not truth and verify(n,e,r);counts[tag+'_UNSAT']+=1
        else:
            counts[tag+'_UNKNOWN_'+('SAT' if truth else 'UNSAT')]+=1
            if not truth and gap is None:gap={'n':n,'edges':sorted(e)}
        return r
    for n in range(1,6):
        es=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(es)):check(n,[e for j,e in enumerate(es) if mask>>j&1],'small')
    for i in range(60):
        n=rng.randint(15,25);es=list(itertools.combinations(range(n),2));rng.shuffle(es);a={v:set() for v in range(n)};e=set()
        for u,v in es:
            if not a[u]&a[v] and rng.random()<.6:a[u].add(v);a[v].add(u);e.add((u,v))
        check(n,e,'triangle_free')
    if gap:(out/'pair_unresolved_graph.json').write_text(json.dumps(gap,indent=2))
    result={'counts':dict(counts),'incorrect_decisions':0,'seconds':time.perf_counter()-t};print(json.dumps(result,indent=2));(out/'pair_closure_results.txt').write_text(json.dumps(result,indent=2)+'\n')

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd');q=s.add_parser('selftest');q.add_argument('--out',default='pair_evidence')
    for name in ('solve','verify','export-rup'):
        q=s.add_parser(name);q.add_argument('input');q.add_argument('certificate')
    a=p.parse_args()
    if a.cmd in (None,'selftest'):selftest(Path(getattr(a,'out','pair_evidence')));return 0
    g=json.loads(Path(a.input).read_text());n,e=g['n'],g['edges']
    if a.cmd=='verify':ok=verify(n,e,json.loads(Path(a.certificate).read_text()));print('VERIFIED' if ok else 'REJECTED');return 0 if ok else 1
    if a.cmd=='export-rup':
        r=json.loads(Path(a.certificate).read_text());cs,ev=portable_rup(n,e,r)
        dest=Path(a.certificate).with_suffix('.rup.json');path=dest.with_suffix('.cnf')
        path.write_text(f'p cnf {3*n} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs))
        dest.write_text(json.dumps(ev,indent=2)+'\n');print('VERIFIED',len(ev['proof']),'unconditional RUP steps',path,dest);return 0
    r=solve(n,e)
    if r is None:print('UNKNOWN');return 2
    assert verify(n,e,r);Path(a.certificate).write_text(json.dumps(r,indent=2));print('VERIFIED UNSAT',len(r['proof']),'RUP steps');return 0
if __name__=='__main__':raise SystemExit(main())
