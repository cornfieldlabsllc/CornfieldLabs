#!/usr/bin/env python3
'''Fixed-seed holdout, independent exponential oracle for tests only.'''
import itertools,random,json,time
from pathlib import Path
from collections import Counter
import CornfieldLabs_Coloring_Monotone as M
import CornfieldLabs_Coloring_PairClosure as P
import CornfieldLabs_Coloring_Closure as E

def oracle_model(n,edges):
    a=E.adjacency(n,edges);order=sorted(a,key=lambda u:-len(a[u]));x={}
    def rec(i):
        if i==n:return True
        u=order[i]
        for c in range(3):
            if any(x.get(v)==c for v in a[u]):continue
            x[u]=c
            if rec(i+1):return True
            del x[u]
        return False
    return [x[u] for u in range(n)] if rec(0) else None

def main():
    out=Path('monotone_evidence');out.mkdir(exist_ok=True);rng=random.Random(20261202);counts=Counter();t=time.perf_counter();gap=None;sat_gap=None
    for i in range(40):
        n=rng.randint(18,30);es=list(itertools.combinations(range(n),2));rng.shuffle(es);a={v:set() for v in range(n)};e=set()
        for u,v in es:
            if not a[u]&a[v] and rng.random()<.55:a[u].add(v);a[v].add(u);e.add((u,v))
        model=oracle_model(n,e);truth=model is not None;r=M.solve(n,e);p=P.solve(n,e) if r is None else None
        if r:assert M.verify(n,e,r) and (r['verdict']=='SAT')==truth;counts['monotone_'+r['verdict']]+=1
        elif p:assert not truth and P.verify(n,e,p);counts['pair_recovered_UNSAT']+=1
        else:
            counts['combined_UNKNOWN_'+('SAT' if truth else 'UNSAT')]+=1
            if truth and sat_gap is None:sat_gap={'n':n,'edges':sorted(e),'model':model}
            if not truth and gap is None:gap={'n':n,'edges':sorted(e)}
    counts['total']=40
    r=json.loads((out/'pair_recovered_proof.json').read_text());g=json.loads((out/'next_unresolved_graph.json').read_text());assert P.verify(g['n'],g['edges'],r)
    for bad in [dict(r,root=-1),dict(r,sha256='0'*64),dict(r,proof=r['proof'][:-1]),dict(r,proof=[[1]]+r['proof']),dict(r,proof=[[]])]:assert not P.verify(g['n'],g['edges'],bad);counts['pair_forgery_rejected']+=1
    if sat_gap:(out/'combined_unresolved_sat.json').write_text(json.dumps(sat_gap,indent=2))
    if gap:(out/'combined_unresolved_graph.json').write_text(json.dumps(gap,indent=2))
    record={'counts':dict(counts),'seconds':time.perf_counter()-t,'new_unsat_gap':gap,'incorrect_decisions':0};(out/'combined_holdout_results.txt').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
if __name__=='__main__':main()
