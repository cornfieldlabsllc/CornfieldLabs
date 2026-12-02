#!/usr/bin/env python3
'''Reproducible independent small-graph oracle and certificate mutation tests.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
'''
import copy
import itertools
import json
from pathlib import Path
import random
import subprocess
import sys
import CornfieldLabs_Coloring as C
import CornfieldLabs_Hardy_Coloring as H


def oracle(n,edges,k):
    return any(all(x[a]!=x[b] for a,b in edges) for x in itertools.product(range(k),repeat=n))


def rebind(rec,cs,n):
    rec=copy.deepcopy(rec);rec['problem_sha256']=H.digest(H.clean(cs,n),n);return rec


def audit():
    rng=random.Random(81729);counts=dict(graph_trials=0,verified_sat=0,verified_unsat=0,unknown=0,triangle_free_checks=0,mutations_rejected=0,mutation_valid_controls=0,arbitrary_cnf_trials=0,arbitrary_cnf_verified=0,arbitrary_cnf_unknown=0)
    # Every labeled simple graph with at most five vertices; palettes 1..n.
    for n in range(1,6):
        pairs=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            edges={e for i,e in enumerate(pairs) if mask>>i&1}
            for k in range(1,n+1):
                cs,nv=C.encode((n,edges),k,rng.randrange(1<<32)); rec=C.solve(cs,nv);truth=oracle(n,edges,k)
                counts['graph_trials']+=1
                if rec is None: counts['unknown']+=1;continue
                assert H.verify(cs,nv,rec)['verified'] and (rec['verdict']=='SAT')==truth
                counts['verified_'+rec['verdict'].lower()]+=1
    # General CNF controls, not just graphs. Any emitted verdict must agree
    # with an exhaustive Boolean truth oracle, not the graph solver.
    for i in range(300):
        n=rng.randint(1,7);cs=[[v*rng.choice([-1,1]) for v in rng.sample(range(1,n+1),rng.randint(1,min(3,n)))] for _ in range(rng.randint(1,18))]
        rec=C.solve(cs,n);truth=any(all(any(x[abs(l)-1]==int(l>0) for l in c) for c in cs) for x in itertools.product((0,1),repeat=n))
        counts['arbitrary_cnf_trials']+=1
        if rec is None: counts['arbitrary_cnf_unknown']+=1;continue
        assert H.verify(cs,n,rec)['verified'] and (rec['verdict']=='SAT')==truth
        counts['arbitrary_cnf_verified']+=1
    # Mutations rebind the digest, so rejection must be mathematical.
    g=C.complete(2)
    for q in range(3,8):
        g=C.myc(g);nv,edges=g;adj=[set() for _ in range(nv)]
        for a,b in edges:adj[a].add(b);adj[b].add(a)
        assert all(not(adj[a]&adj[b]) for a,b in edges);counts['triangle_free_checks']+=1
        for seed in range(4):
            cs,n=C.encode(g,q-1,seed);rec=C.solve(cs,n);assert rec and H.verify(cs,n,rec)['verified'];counts['mutation_valid_controls']+=1
            ev=rec['evidence'];groups=ev['groups'];a,b=ev['edges'][0];bad_clause=tuple(sorted((-groups[a][0],-groups[b][0])))
            deleted=[c for c in cs if tuple(sorted(c))!=bad_clause]
            for altered,r in [(deleted,rebind(rec,deleted,n)), (cs,dict(rec,problem_sha256='0'*64))]:
                assert not H.verify(altered,n,r)['verified'];counts['mutations_rejected']+=1
            bad=copy.deepcopy(rec);bad['evidence']['proof']={'rule':'clique','vertices':list(range(q))}
            assert not H.verify(cs,n,bad)['verified'];counts['mutations_rejected']+=1
            bad=copy.deepcopy(rec);bad['evidence']['groups'][0][0]=bad['evidence']['groups'][1][0]
            assert not H.verify(cs,n,bad)['verified'];counts['mutations_rejected']+=1
            bad=copy.deepcopy(rec);bad['evidence']['edges'].append(bad['evidence']['edges'][0])
            assert not H.verify(cs,n,bad)['verified'];counts['mutations_rejected']+=1
    print(json.dumps(counts,indent=2));return counts

if __name__=='__main__':audit()
