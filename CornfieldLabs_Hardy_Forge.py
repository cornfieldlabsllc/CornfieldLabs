#!/usr/bin/env python3
"""Experiment 3: FORGE-OFF | Reproducible hostile-input regression suite.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Run next to Hardy Guard, Hardy, Hardy Stream and Hardy Parity.
No solver used as the truth oracle. Finite tests, not a security proof.
"""
import argparse
import copy
import hashlib
import itertools
import json
import random
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path
import CornfieldLabs_Hardy_Guard as G
H,S,P=G.H,G.S,G.P

def models(cs,n):
    return [x for x in itertools.product((0,1),repeat=n)
            if all(any(x[abs(l)-1]==int(l>0) for l in c) for c in cs)]

def xor(vs,b):
    return [[-v if x else v for v,x in zip(vs,bits)]
            for bits in itertools.product((0,1),repeat=len(vs)) if sum(bits)%2!=b]

def exact(ls):
    return [ls]+[[-a,-b] for a,b in itertools.combinations(ls,2)]

def parity_record(cs,n,rows):
    return dict(version=P.VERSION,problem_sha256=P.digest(P.clean(cs,n),n),verdict='UNSAT',
                evidence=dict(verdict='UNSAT',format=P.FORMAT,rows=rows))

def legacy(cs,n,ev,version='proofbridge-1.0.0'):
    key=G.BINDINGS[version]
    digest=hashlib.sha256(json.dumps([n,cs],separators=(',',':')).encode()).hexdigest() if version=='1.3.0-orchestra' else H.problem_digest(cs,n)
    return dict(version=version,verdict=ev['verdict'],evidence=ev,**{key:digest})

def run(seed=20261201,trials=1000):
    rng=random.Random(seed); counts=Counter(); start=time.perf_counter()
    def expect(name,actual,expected):
        counts[name]+=1
        if actual!=expected: raise AssertionError((name,actual,expected))
    with tempfile.TemporaryDirectory() as td:
        cnf=Path(td)/'formula.cnf'; proof=Path(td)/'proof.json'
        def write(cs,n):
            cnf.write_text(f'p cnf {n} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs))
        def check(rec,**kw):
            proof.write_text(json.dumps(rec)); return G.verify_file(cnf,proof,**kw)['verified']
        # All five verification formats and the empty-clause rule.
        cs=[[1],[-1]]; write(cs,1); ev=dict(verdict='UNSAT',format='rup-v1',proof=[[]])
        for version in ['proofbridge-1.0.0','1.3.0-orchestra','1.4.0-cultivator']:
            rec=legacy(cs,1,ev,version); expect('legacy_bound_controls',check(rec),True)
            expect('digest_mutation',check(dict(rec,**{G.BINDINGS[version]:'0'*64})),False)
            expect('conflicting_digest',check(dict(rec,file_sha256='0'*64)),False)
        expect('raw_opt_in',check(ev,allow_raw=True),True)
        expect('raw_default_rejected',check(ev),False)
        expect('raw_digest_smuggling',check(dict(ev,problem_sha256='0'*64),allow_raw=True),False)
        expect('raw_verdict_confusion',check(dict(ev,model=[1]),allow_raw=True),False)
        cs=[[1]]; write(cs,1); ev=dict(verdict='SAT',model=[1]); rec=legacy(cs,1,ev)
        expect('valid_model',check(rec),True)
        expect('boolean_model',check(legacy(cs,1,dict(ev,model=[True]))),False)
        expect('float_model',check(legacy(cs,1,dict(ev,model=[1.0]))),False)
        expect('nested_evidence',check(dict(rec,evidence=rec)),False)
        expect('envelope_format_confusion',check(dict(rec,format='rup-v1')),False)
        for raw in ['{"verdict":"UNSAT","verdict":"SAT","model":[1]}',
                    '{"verdict":"SAT","model":[1],"meta":{"a":1,"a":2}}',
                    '{"verdict":"SAT","model":[NaN]}','{"verdict":"SAT","model":[Infinity]}',
                    '{"verdict":"SAT","model":[1e999]}','['*70+'0'+']'*70,
                    '['*2000+'0'+']'*2000,'{','[]','null','true']:
            proof.write_text(raw); expect('hostile_json',G.verify_file(cnf,proof,allow_raw=True)['verified'],False)
        proof.write_bytes(b'\xff'); expect('bad_utf8',G.verify_file(cnf,proof)['verified'],False)
        proof.write_text(json.dumps(rec));
        for bad in ['p cnf 1 1\n1\n','p cnf 1 1\n2 0\n','p cnf 1 1\n1 0\n-1 0\n',
                    'p cnf 1 1\n1 0\n%\n-1 0\n','pfoo cnf 1 1\n1 0\n','p cnf 1 -1\n',
                    '1 0\n','p cnf 1 1\np cnf 1 1\n1 0\n','p cnf 1 1\n1 x 0\n']:
            cnf.write_text(bad); expect('malformed_dimacs',G.verify_file(cnf,proof)['verified'],False)
        write(cs,1); expect('cnf_budget',G.verify_file(cnf,proof,max_cnf_bytes=1)['verified'],False)
        try: G.strict_load(proof,max_bytes=1); limited=False
        except ValueError: limited=True
        expect('certificate_budget',limited,True)
        # Independently demonstrate the old metadata and parser boundary behavior.
        expect('legacy_raw_digest_ignored',H.check(cs,1,dict(ev,problem_sha256='0'*64)),True)
        expect('legacy_duplicate_key_last_wins',H.check(cs,1,json.loads('{"verdict":"UNSAT","verdict":"SAT","model":[1]}')),True)
        cnf.write_text('p cnf 1 1\n1 0\n%\n-1 0\n'); expect('legacy_percent_trailer_ignored',H.read_cnf(cnf)==(cs,1),True)
        # Mixed signed exactly-one and truth-table proofs. Removing EACH premise
        # and recomputing the digest attacks the math, not merely the hash.
        for width in range(2,9):
            n=width; vs=list(range(1,n+1)); ls=[v*rng.choice([-1,1]) for v in vs]
            b=1^(sum(l<0 for l in ls)%2)
            rows=[dict(kind='exact-one',literals=ls,rhs=b),dict(kind='truth-table',literals=vs,rhs=1-b)]
            cs=exact(ls)+xor(vs,1-b); write(cs,n)
            expect('mixed_valid',check(parity_record(cs,n,rows)),True)
            expect('mixed_oracle_unsat',bool(models(cs,n)),False)
            for i in range(len(cs)):
                cut=cs[:i]+cs[i+1:]; write(cut,n)
                # Some clauses may be redundant, but the claimed premise must still exist.
                accept=check(parity_record(cut,n,rows))
                if accept: expect('premise_deletion_accepted_sound',bool(models(cut,n)),False)
                else: expect('premise_deletion_rejected',accept,False)
                dup=cut+[cut[0]]; write(dup,n); accept2=check(parity_record(dup,n,rows))
                expect('duplicate_cannot_restore_missing_premise',accept2,accept)
            write(cs,n); rec=parity_record(cs,n,rows)
            for key,value in [('rhs',True),('rhs',2),('kind','invented'),('literals',[1,1]),('literals',[0]),('literals',[n+1])]:
                bad=copy.deepcopy(rec); bad['evidence']['rows'][0][key]=value
                expect('wide_row_forgery',check(bad),False)
            bad=copy.deepcopy(rec); bad['evidence']['rows'][1]['rhs']^=1
            expect('wide_rhs_forgery',check(bad),False)
            expect('wide_cross_instance',check(dict(rec,problem_sha256='0'*64)),False)
        # Legacy XOR and streaming Hall controls.
        cs=xor([1,2],0)+xor([1,2],1);write(cs,2)
        ev=dict(verdict='UNSAT',format='xor-contradiction-v1',rows=[dict(variables=[1,2],rhs=b) for b in (0,1)])
        expect('legacy_xor_control',check(legacy(cs,2,ev)),True)
        S.generate(cnf,5); rec=S.discover(cnf)
        expect('stream_bound_control',check(rec),True)
        expect('stream_digest_mutation',check(dict(rec,file_sha256='0'*64)),False)
        expect('stream_raw_default',check(rec['evidence'],stream=True),False)
        expect('stream_raw_opt_in',check(rec['evidence'],stream=True,allow_raw=True),True)
        expect('stream_envelope_override',check(dict(rec,version=P.VERSION),stream=True),False)
        cnf.write_bytes(cnf.read_bytes()+b'c changed bytes\n'); expect('stream_exact_file_binding',check(rec),False)
        # Random CNF: independently enumerate every assignment, then attempt
        # forged proofs using correct digests. Never count UNKNOWN as success.
        for _ in range(trials):
            n=rng.randint(1,6)
            cs=[[rng.choice([-1,1])*v for v in rng.sample(range(1,n+1),rng.randint(0,n))] for j in range(rng.randint(0,3*n))]
            truth=models(cs,n);write(cs,n)
            x=tuple(rng.randrange(2) for i in range(n)); ev=dict(verdict='SAT',model=list(x))
            expect('random_sat_oracle',check(legacy(cs,n,ev)),x in truth)
            if truth:
                pr=[[rng.choice([-1,1])*v for v in rng.sample(range(1,n+1),rng.randint(0,n))] for j in range(rng.randint(0,5))]+[[]]
                expect('random_forged_rup_on_sat',check(legacy(cs,n,dict(verdict='UNSAT',format='rup-v1',proof=pr))),False)
            rows=[dict(kind=rng.choice(['truth-table','exact-one']),literals=rng.sample(range(1,n+1),rng.randint(1,n)),rhs=rng.randrange(2)) for j in range(rng.randint(1,5))]
            ok=check(parity_record(cs,n,rows)); expect('random_wide_soundness',bool(ok and truth),False)
        # CLI exit codes, not just Python calls.
        write([[1]],1); good=legacy([[1]],1,dict(verdict='SAT',model=[1])); proof.write_text(json.dumps(good))
        cmd=[sys.executable,str(Path(G.__file__).resolve()),'verify',str(cnf),str(proof)]
        expect('cli_valid_exit',subprocess.run(cmd,capture_output=True).returncode,0)
        proof.write_text('{"verdict":"SAT","verdict":"UNSAT"}')
        expect('cli_invalid_exit',subprocess.run(cmd,capture_output=True).returncode,1)
    return dict(status='PASS',seed=seed,trials=trials,checks=dict(counts),total=sum(counts.values()),seconds=time.perf_counter()-start,
                source_sha256={Path(m.__file__).name:hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest() for m in (G,H,S,P)})

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--seed',type=int,default=20261201);ap.add_argument('--trials',type=int,default=1000);ap.add_argument('--out');a=ap.parse_args()
    r=run(a.seed,a.trials);s=json.dumps(r,indent=2,sort_keys=True)
    if a.out:Path(a.out).write_text(s+'\n')
    print(s)
if __name__=='__main__':main()
