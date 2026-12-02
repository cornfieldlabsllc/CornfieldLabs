#!/usr/bin/env python3
"""CornfieldLabs CLASSICS X | The Algebra of Impossibility.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Place beside CornfieldLabs_Hardy_Parity.py. No other dependencies.
Run without arguments for the demonstration. See --help for solve/generate.
Recognizes wide explicit XOR tables AND signed exact-one constraints. Combines
both in a single GF(2) proof. This is a structural solver, not general SAT.
The old Classics, Hardy and ProofBridge files are not modified.
"""
import argparse
from collections import defaultdict, Counter
import copy
import itertools
import json
from pathlib import Path
import random
import time
import CornfieldLabs_Hardy_Parity as hardy


def recognize(db):
    groups = defaultdict(lambda: [0,0])
    binary = {c for c in db if len(c)==2}
    for c in db:
        if c:
            vs = tuple(sorted(map(abs,c)))
            groups[vs][sum(l<0 for l in c)%2] += 1
    rows = []
    known = set()
    for vs, counts in sorted(groups.items()):
        for b,count in enumerate(counts):
            # Distinct patterns on a fixed support are injective assignments.
            # A full parity class has exactly 2**(width-1) elements.
            if count and count.bit_length()==len(vs) and count & (count-1)==0:
                rows.append(dict(kind='truth-table', literals=list(vs), rhs=1-b))
                known.add((vs,1-b))
    for c in sorted(db):
        k=len(c)
        if k < 2 or k*(k-1)//2 > len(binary):
            continue
        vs=tuple(sorted(map(abs,c)))
        rhs=1 ^ (sum(l<0 for l in c)%2)
        if (vs,rhs) in known:
            continue
        if all(tuple(sorted((-a,-b))) in binary for a,b in itertools.combinations(c,2)):
            rows.append(dict(kind='exact-one', literals=list(c), rhs=rhs))
            known.add((vs,rhs))
    return rows


def solve(clauses, n):
    t=time.perf_counter()
    db=hardy.clean(clauses,n)
    sha=hardy.digest(db,n)
    stats=dict(rows_discovered=0, max_width=0, elimination_xors=0)
    def finish(ev):
        record=dict(version=hardy.VERSION, problem_sha256=sha, verdict=ev['verdict'], evidence=ev)
        elapsed=time.perf_counter()-t
        start=time.perf_counter()
        check=hardy.verify(clauses,n,record)
        verify_s=time.perf_counter()-start
        if ev['verdict']!='UNKNOWN' and not check['verified']:
            raise RuntimeError('independent checker rejected producer: '+str(check))
        stats.update(solve_s=elapsed, verify_s=verify_s, evidence_bytes=len(hardy.json_bytes(record)),
                     verified=check['verified'], premise_kinds=check.get('premise_kinds',{}))
        return record,stats
    if () in db:
        return finish(dict(verdict='UNSAT',format='empty-clause-v1'))
    rows=recognize(db)
    stats.update(rows_discovered=len(rows),max_width=max((len(r['literals']) for r in rows),default=0))
    # Dense coordinate compression: memory does not depend on largest label
    # during elimination. A SAT witness still requires n output bits/entries.
    labels=sorted({abs(l) for r in rows for l in r['literals']})
    index={v:i for i,v in enumerate(labels)}
    pivots={}
    for i,r in enumerate(rows):
        mask=sum(1<<index[abs(l)] for l in r['literals'])
        rhs=r['rhs']; provenance=1<<i
        while mask:
            p=mask.bit_length()-1
            if p not in pivots:
                pivots[p]=(mask,rhs,provenance)
                break
            m,b,pr=pivots[p]
            mask^=m; rhs^=b; provenance^=pr
            stats['elimination_xors']+=1
        if not mask and rhs:
            used=[]
            while provenance:
                bit=provenance & -provenance
                used.append(rows[bit.bit_length()-1]); provenance^=bit
            stats['proof_rows']=len(used)
            return finish(dict(verdict='UNSAT',format=hardy.FORMAT,rows=used))
    x=0
    for p,(m,b,_) in sorted(pivots.items()):
        if (m & x).bit_count()%2 != b:
            x |= 1<<p
    # Do not allocate an unreasonable output model for a sparse DIMACS header.
    if n <= 2_000_000:
        model=[0]*n
        for i,v in enumerate(labels):
            model[v-1]=(x>>i)&1
        if all(any(model[abs(l)-1]==int(l>0) for l in c) for c in db):
            return finish(dict(verdict='SAT',model=model))
    return finish(dict(verdict='UNKNOWN',reason='no contradiction and candidate is not a full checked model'))


def parity(vs,rhs):
    if not vs or len(vs)>20:
        raise ValueError('demo generator width must be 1..20 (explicit CNF grows exponentially)')
    return [[-v if (m>>i)&1 else v for i,v in enumerate(vs)]
            for m in range(1<<len(vs)) if m.bit_count()%2 != rhs]


def exact_one(ls):
    return [list(ls)]+[[-a,-b] for a,b in itertools.combinations(ls,2)]


def grid(k):
    return [(i*k+j,a*k+b) for i in range(k) for j in range(k)
            for a,b in ((i+1,j),(i,j+1)) if a<k and b<k]


def circulant(n,degree):
    if degree%2 or not 0<degree<n-1:
        raise ValueError('need positive even degree less than n-1')
    return [(i,(i+d)%n) for i in range(n) for d in range(1,degree//2+1)]


def graph_formula(n,edges,mode='parity',odd=True):
    adj=[[] for _ in range(n)]
    for v,(a,b) in enumerate(edges,1):
        adj[a].append(v); adj[b].append(v)
    cs=[]
    for i,vs in enumerate(adj):
        if mode=='onehot' or (mode=='mixed' and i%2==0):
            cs.extend(exact_one(vs))
        else:
            cs.extend(parity(vs,1 if mode=='mixed' else int(odd and i==0)))
    return cs,len(edges)


def scramble(cs,n,seed,signed=False):
    rng=random.Random(seed)
    p=list(range(1,n+1));rng.shuffle(p)
    sign=[rng.choice((-1,1)) if signed else 1 for _ in p]
    out=[[(1 if l>0 else -1)*p[abs(l)-1]*sign[abs(l)-1] for l in c] for c in cs]
    for c in out:rng.shuffle(c)
    rng.shuffle(out)
    return out


def write_cnf(path,cs,n):
    with open(path,'w',encoding='utf-8') as f:
        f.write(f'p cnf {n} {len(cs)}\n')
        for c in cs:f.write(' '.join(map(str,c))+' 0\n')


def brute(cs,n):
    return any(all(any(((x>>(abs(l)-1))&1)==int(l>0) for l in c) for c in cs) for x in range(1<<n))


def demonstration(out,seed=20261201,full=False):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    rng=random.Random(seed)
    trials=[]
    def trial(name,cs,n,expected,save=False,signed=True):
        cs=scramble(cs,n,rng.randrange(1<<30),signed=signed)
        record,stats=solve(cs,n)
        if record['verdict']!=expected or stats['verified']!=(expected!='UNKNOWN'):
            raise AssertionError((name,expected,record['verdict'],stats))
        row=dict(case=name,variables=n,clauses=len(cs),verdict=record['verdict'],**stats)
        trials.append(row)
        mark='VERIFIED' if stats['verified'] else 'UNRESOLVED'
        print(f'{name:32} {n:8,} vars {len(cs):9,} clauses  {expected:7} {mark:10}  {stats["solve_s"]:.4f}s + {stats["verify_s"]:.4f}s check',flush=True)
        if save:
            write_cnf(out/(name+'.cnf'),cs,n)
            (out/(name+'.proof.json')).write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
        return cs,record,stats
    print('\nCORNFIELDLABS CLASSICS X | THE ALGEBRA OF IMPOSSIBILITY\nNo search tree. No family names passed to the solver. Evidence before belief.\n')
    for k in (5,25,50 if full else 35):
        for odd in (True,False):
            cs,n=graph_formula(k*k,grid(k),odd=odd)
            trial(f'direct-grid-{k}-'+('odd' if odd else 'even'),cs,n,'UNSAT' if odd else 'SAT',save=odd and (k==5 or (full and k==50)))
    for width in (4,8,12,16 if full else 14):
        # Two wide parity equations + an equality chain form a global conflict.
        # The two wide supports differ, so there is no directly opposed pair.
        a=list(range(1,width+1)); b=a[:-1]+[width+1]
        cs=parity(a,0)+parity(b,1)+parity([width,width+1],0)
        trial(f'wide-parity-{width}',cs,width+1,'UNSAT',save=width==(16 if full else 14))
        trial(f'wide-control-{width}',parity(a,0)+parity(b,0)+parity([width,width+1],0),width+1,'SAT')
    for k,d in ((31,4),(101,8),(301 if full else 151,12)):
        cs,n=graph_formula(k,circulant(k,d),mode='onehot')
        trial(f'odd-matching-{k}-d{d}',cs,n,'UNSAT')
    if full:
        cs,n=graph_formula(101,circulant(101,64),mode='onehot')
        trial('odd-matching-101-d64',cs,n,'UNSAT',save=True)
    k=101 if full else 51
    cs,n=graph_formula(k,circulant(k,6),mode='mixed')
    mcs,mrec,mstats=trial(f'mixed-parity-matching-{k}',cs,n,'UNSAT',save=True)
    if set(mstats['premise_kinds'])!={'truth-table','exact-one'}:
        raise AssertionError('mixed proof did not use both rules')
    cs,n=graph_formula(100,circulant(100,2),mode='onehot')
    trial('even-matching-control',cs,n,'SAT')
    # One sparse clause of width 1000 must not trigger 2**999 work.
    trial('incomplete-wide-1000', [list(range(1,1001))],1000,'UNKNOWN',signed=False)
    # An even exact-one graph can have an affine model violating a choice rule;
    # the solver is allowed to stay UNKNOWN rather than claiming SAT.
    checks=Counter()
    for _ in range(800 if full else 400):
        n=rng.randrange(1,9)
        cs=[]
        for _ in range(rng.randrange(1,5)):
            vs=rng.sample(range(1,n+1),rng.randrange(1,n+1))
            if rng.randrange(3)==0: cs.extend(parity(vs,rng.randrange(2)))
            elif rng.randrange(2)==0: cs.extend(exact_one([rng.choice((-1,1))*v for v in vs]))
            else: cs.append([rng.choice((-1,1))*v for v in vs])
        if rng.randrange(4)==0:cs.pop(rng.randrange(len(cs)))
        actual=brute(cs,n)
        rec,stats=solve(cs,n)
        checks['exhaustive_formulas']+=1
        if rec['verdict']=='UNKNOWN': checks['unknown']+=1
        else:
            assert stats['verified'] and (rec['verdict']=='SAT')==actual
            checks['verified_decisions']+=1
    # Forge with recomputed hash so this tests premises, not just the hash.
    # locate mixed case by name rather than list position
    mn=next(r['variables'] for r in trials if r['case'].startswith('mixed-parity-matching'))
    db=hardy.clean(mcs,mn)
    for kind in ('truth-table','exact-one'):
        r=next(r for r in mrec['evidence']['rows'] if r['kind']==kind)
        ls=r['literals']
        if kind=='truth-table':
            missing=next(c for c in db if set(map(abs,c))==set(ls) and sum(l<0 for l in c)%2!=r['rhs'])
        else:missing=tuple(sorted((-ls[0],-ls[1])))
        bad=list(db-{missing})
        bad.append(bad[0]) # duplicate is not a replacement for the missing premise
        forged=copy.deepcopy(mrec);forged['problem_sha256']=hardy.digest(hardy.clean(bad,mn),mn)
        assert not hardy.verify(bad,mn,forged)['verified'];checks['missing_premise_rejections']+=1
    for field,val in [('rhs',True),('rhs',2),('kind','invented-rule')]:
        forged=copy.deepcopy(mrec);forged['evidence']['rows'][0][field]=val
        assert not hardy.verify(mcs,mn,forged)['verified'];checks['malformed_row_rejections']+=1
    forged=copy.deepcopy(mrec);forged['evidence']['rows'].pop()
    assert not hardy.verify(mcs,mn,forged)['verified'];checks['broken_sum_rejections']+=1
    forged=copy.deepcopy(mrec);forged['problem_sha256']='0'*64
    assert not hardy.verify(mcs,mn,forged)['verified'];checks['digest_rejections']+=1
    malformed=out/'duplicate-key-test.json';malformed.write_text('{"verdict":"SAT","verdict":"UNSAT"}')
    try:hardy.strict_json(malformed)
    except ValueError:checks['duplicate_key_rejections']+=1
    else:raise AssertionError('duplicate key accepted')
    malformed.unlink()
    report=dict(version='classics-x-1.0.0',seed=seed,full=full,experiments=trials,controls=dict(checks),
                scope='Explicit CNF parity tables and pairwise exact-one constraints; no universal SAT claim.')
    (out/'classics_x_results.txt').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print('\n'+json.dumps(dict(checks),indent=2))
    print('\nTWO LANGUAGES. ONE CONTRADICTION.')
    print(f"{mstats['premise_kinds']['truth-table']} explicit parity rows + {mstats['premise_kinds']['exact-one']} exactly-one rows")
    print(f"{mstats['proof_rows']} premises, {mstats['evidence_bytes']:,} certificate bytes.")
    print('Every variable cancels, yet the right side is one.\n0 = 1 (mod 2).\nNot because the machine says so. Because the premises say so.\nIndependent replay files and report:',out)
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    s=p.add_subparsers(dest='cmd')
    d=s.add_parser('demo');d.add_argument('--out',default='classics_x_evidence');d.add_argument('--seed',type=int,default=20261201);d.add_argument('--full',action='store_true')
    q=s.add_parser('solve');q.add_argument('cnf');q.add_argument('--out',default='classics_x.proof.json')
    g=s.add_parser('generate');g.add_argument('family',choices=['grid','matching','mixed']);g.add_argument('size',type=int);g.add_argument('out');g.add_argument('--degree',type=int,default=6);g.add_argument('--even-control',action='store_true')
    a=p.parse_args()
    if a.cmd in (None,'demo'):
        demonstration(getattr(a,'out','classics_x_evidence'),getattr(a,'seed',20261201),getattr(a,'full',False));return 0
    if a.cmd=='solve':
        cs,n=hardy.read_cnf(a.cnf);rec,stats=solve(cs,n)
        Path(a.out).write_text(json.dumps(rec,indent=2)+'\n',encoding='utf-8')
        print(json.dumps(dict(verdict=rec['verdict'],**stats),indent=2));return 0 if stats['verified'] else 2
    if a.size<3: p.error('size must be at least three')
    if a.family=='grid':cs,n=graph_formula(a.size*a.size,grid(a.size),odd=not a.even_control)
    else:
        if a.even_control:p.error('even-control applies to grid only; choose an even graph size for matching controls')
        cs,n=graph_formula(a.size,circulant(a.size,a.degree),mode='onehot' if a.family=='matching' else 'mixed')
    write_cnf(a.out,cs,n);print(f'{n} variables, {len(cs)} clauses -> {a.out}');return 0

if __name__=='__main__':
    raise SystemExit(main())
