#!/usr/bin/env python3
"""CornfieldLabs Spectral Twins | Exact counterexample laboratory.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Search for equal unsigned incidence, equal degree-wise Walsh masses,
and equal low violation-energy moments, but opposite SAT truth values.
Finite counterexamples rule out classifiers depending only on those data.
The search is bounded and may return UNRESOLVED; it is not a SAT algorithm.
"""
import argparse, collections, itertools, json, math, random
from pathlib import Path
import CornfieldLabs_Discovery as d
import CornfieldLabs as core
import CornfieldLabs_Hardy as hardy
import CornfieldLabs_CageMatch_X as arena


def energies(cs,n):
    return [sum(not any(x[abs(l)-1]==int(l>0) for l in c) for c in cs)
            for x in itertools.product((0,1),repeat=n)]


def exact_signature(cs,n,order):
    f,mass=d.geometry(cs,n);es=energies(cs,n)
    return dict(n=n,supports=[list(map(abs,c)) for c in cs],walsh_mass64=mass,
                moment_sums=[sum(v**k for v in es) for k in range(1,order+1)],denominator=2**n)


def verify(record):
    if record.get('status')!='REFUTED':return False
    a,b=record['witnesses']['SAT'],record['witnesses']['UNSAT'];order=record['order']
    if a['n']!=b['n']:return False
    for expected,w in [('SAT',a),('UNSAT',b)]:
        cs,n=w['cs'],w['n'];ev=w['hardy_evidence'];gi=w['gi_report']
        if ev['verdict']!=expected or not hardy.check(cs,n,ev):return False
        if gi['verdict']!=expected or not core.engine('agent-gi11').verify_report(gi):return False
        if gi['claim']['n']!=n or gi['claim']['clauses']!=core._validated(cs,n):return False
        es=energies(cs,n)
        if w['energy_histogram']!={str(k):v for k,v in sorted(collections.Counter(es).items())}:return False
        if (min(es)==0)!=(expected=='SAT'):return False
    s1=exact_signature(a['cs'],a['n'],order);s2=exact_signature(b['cs'],b['n'],order)
    return s1==s2==record['signature']


def search(seed=6021,order=4,limit=60000):
    r=random.Random(seed);n=7;m=32;supports=[r.sample(range(1,n+1),3) for _ in range(m)]
    xs=list(itertools.product((0,1),repeat=n));masks=[];terms=[]
    for s in supports:
        opts=[];ws=[]
        for signs in itertools.product((-1,1),repeat=3):
            c=[v*g for v,g in zip(s,signs)]
            opts.append([i for i,x in enumerate(xs) if not any(x[abs(l)-1]==int(l>0) for l in c)])
            ws.append([(tuple(sorted(map(abs,sub))),math.prod(-1 if l>0 else 1 for l in sub)) for k in (1,2,3) for sub in itertools.combinations(c,k)])
        masks.append(opts);terms.append(ws)
    options=list(itertools.product((-1,1),repeat=3));seen={}
    for i in range(1,limit+1):
        choices=tuple(r.randrange(8) for _ in supports);es=[0]*(2**n);w=collections.Counter()
        for j,t in enumerate(choices):
            for k in masks[j][t]:es[k]+=1
            for key,v in terms[j][t]:w[key]+=v
        mass=tuple(sum(v*v for k,v in w.items() if len(k)==p) for p in (1,2,3));sig=mass+tuple(sum(v**k for v in es) for k in range(3,order+1));sat=min(es)==0
        if sig in seen and seen[sig][0]!=sat:
            witnesses={}
            for choice in (seen[sig][1],choices):
                cs=[[v*g for v,g in zip(s,options[t])] for s,t in zip(supports,choice)];ev=arena.cdcl(cs,n);v=ev['verdict'];gi=core.gi_check(cs,n);hist={str(k):c for k,c in sorted(collections.Counter(energies(cs,n)).items())}
                witnesses[v]=dict(cs=cs,n=n,hardy_evidence=ev,gi_report=gi,energy_histogram=hist)
            record=dict(status='REFUTED',claim='Unsigned incidence, degree-wise Walsh energy masses and the specified low moments determine SAT',seed=seed,order=order,attempts=i,signature=exact_signature(witnesses['SAT']['cs'],n,order),witnesses=witnesses)
            assert verify(record);return record
        seen[sig]=(sat,choices)
    return dict(status='UNRESOLVED',seed=seed,order=order,attempts=limit,distinct_signatures=len(seen))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seed',type=int,default=6021);p.add_argument('--order',type=int,default=4);p.add_argument('--limit',type=int,default=60000);p.add_argument('--out',type=Path,default=Path('spectral_twins.json'));p.add_argument('--verify',type=Path);a=p.parse_args()
    if a.verify:
        ok=verify(json.loads(a.verify.read_text()));print('VERIFIED' if ok else 'REJECTED');raise SystemExit(0 if ok else 1)
    if not 2<=a.order<=8 or a.limit<1:p.error('order must be 2..8 and limit positive')
    record=search(a.seed,a.order,a.limit);d.write(a.out,record);print(record['status'], 'after',record['attempts'],'samples')
    if record['status']=='REFUTED':
        print(json.dumps(record['signature'],indent=2));print({v:w['energy_histogram'] for v,w in record['witnesses'].items()});print('Agent GI + Hardy + exhaustive energy replay: VERIFIED')

if __name__=='__main__':main()
