#!/usr/bin/env python3
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
"""CornfieldLabs Collatz Confluence | Arithmetic -> Logic -> Evidence.

An additive proof-carrying integration of the original 21-module Collatz
archive, CornfieldLabs.py (Orchestra 1.3), and CornfieldLabs_Hardy.py.
Python 3.10+, standard library. Place this file beside those three files.
No network, solver installation, or modifications to existing modules.

QUICK START
  python CornfieldLabs_Collatz_Confluence.py selftest
  python CornfieldLabs_Collatz_Confluence.py prove --upper 4095 --out harvest.json
  python CornfieldLabs_Collatz_Confluence.py verify harvest.json
  python CornfieldLabs_Collatz_Confluence.py prove --upper 255 --horizon 4 --out frontier.json
  python CornfieldLabs_Collatz_Confluence.py prove --upper 4095 --mode bridge --out bridge.json
  python CornfieldLabs_Collatz_Confluence.py prove --upper 255 --encoding flat --out flat.json
  python CornfieldLabs_Collatz_Confluence.py archive --replay all
  python CornfieldLabs_Collatz_Confluence.py explain

MATHEMATICAL CONTRACT
  T(n)=n/2 (even), (3n+1)/2 (odd). A length-t parity word e_i gives
    2^t T^t(n)=A*n+B, A=3^sum(e_i),
    B=sum_{i:e_i=1} 2^i * 3^sum_{j>i}(e_j).
  The first t parities are constant on a residue class modulo 2^t.
  A low-bit cylinder n=r mod 2^d, t<=d, has an affine endpoint.
  Strict descent at its least and greatest members implies descent at
  every member, because the difference from n is affine. A singleton may
  be replayed beyond its cylinder depth. In bridge mode, also allow the
  smaller positive odd predecessor z=(2*T^t(n)-1)/3 when T^t(n)=2 mod 3.
  T(z)=T^t(n), so n and z reach 1 or fail to reach 1 together. The residue
  condition must hold on the entire cylinder, not just at its endpoints.
  Induction proves convergence through N if every n in [2,N] has such a
  strict reduction. A range beginning above 2 proves only local reduction.

  Each independently validated cylinder excludes its seed-bit assignment
  from a CNF. Flat encoding uses one blocking clause per cylinder. Trie
  encoding forces a selected low-bit path from a root to a leaf, with
  every excluded cylinder blocked. No asserted convergence axiom is used.
  UNSAT + valid arithmetic certificates => no uncovered seed in the range.
  A SAT model is checked by HARDY and decoded and replayed in arithmetic:
  it is a finite-horizon survivor, NEVER a counterexample to Collatz.
  UNKNOWN, resource failure, invalid evidence and malformed data fail closed.
  Verification regenerates the CNF from the arithmetic certificate list;
  it does not trust a supplied formula or the solver's claimed verdict.
  The verifier can run with HARDY alone (no CornfieldLabs solver import).

  This is finite proof compilation, NOT universal Collatz convergence,
  NOT a polynomial-time SAT theorem, and NOT an infinite survivor bound.
  No publication priority is claimed. Historical modules remain unchanged.
  References: companion REFERENCES_AND_SOURCES.md in the original archive;
  original Omega and Persistent Descent; RUP (reverse unit propagation);
  Krasikov-Lagarias, arXiv:math/0205002; Tao, arXiv:1909.03562.
"""
import argparse
import hashlib
import importlib.util
import json
import math
import subprocess
import sys
import tempfile
import time
from pathlib import Path

VERSION = 'collatz-confluence-1.0.0'
ROOT = Path(__file__).resolve().parent
CORE = 'CornfieldLabs.py'
HARDY = 'CornfieldLabs_Hardy.py'
ARCHIVE = 'CornfieldLabs_Collatz_Omega_XXI.py'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def digest(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()


def filehash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def strict_load(path):
    def pairs(items):
        out = {}
        for k, v in items:
            require(k not in out, 'duplicate JSON key')
            out[k] = v
        return out
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=pairs,
                      parse_constant=lambda s: (_ for _ in ()).throw(ValueError('nonfinite JSON')))


def write_new(path, data):
    with path.open('x', encoding='utf-8') as f:
        json.dump(data, f, indent=2, sort_keys=True, allow_nan=False)
        f.write('\n')


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def domain(q):
    require(type(q) is dict and set(q) == {'lower','upper','horizon','mode','encoding'}, 'query schema')
    lo, hi, H = q['lower'], q['upper'], q['horizon']
    require(all(type(v) is int for v in (lo,hi,H)), 'integer query required')
    require(2 <= lo <= hi and hi.bit_length() <= 63 and 0 <= H <= 100000, 'query range')
    require(q['mode'] in ('forward','bridge') and q['encoding'] in ('flat','trie'), 'unknown mode')
    return lo, hi, H, hi.bit_length()


def endpoints(lo, hi, d, r):
    m = 1 << d
    first = lo + (r-lo) % m
    return None if first > hi else (first, hi-(hi-r)%m)


def affine_prefix(n, t):
    x, a, b, p, word = n, 1, 0, 1, 0
    for i in range(t):
        e = x & 1
        word |= e << i
        a *= 1+2*e
        b = (1+2*e)*b+e*p
        p <<= 1
        x = T(x)
    return x, a, b, word


def find_reduction(q, d, r, bounds):
    """Producer: locate a reduction on a whole cylinder, or a singleton."""
    lo, hi, H, _ = domain(q)
    x0, x1 = bounds
    singleton = x0 == x1
    max_t = H if singleton else min(d,H)
    y, a, b, word, D = x0, 1, 0, 0, 1
    for t in range(max_t+1):
        Y = (a*x1+b)//D
        if t and y < x0 and Y < x1:
            kind = 'forward'
        elif (q['mode']=='bridge' and y%3==2 and
              (singleton or (a*(1<<d)//D)%3==0) and
              0 < (2*y-1)//3 < x0 and 0 < (2*Y-1)//3 < x1):
            kind = 'bridge'
        else:
            kind = None
        if kind:
            return dict(depth=d,residue=r,kind=kind,steps=t,word=word,A=a,B=b)
        if t==max_t:
            break
        e=y&1; word|=e<<t; a*=1+2*e; b=(1+2*e)*b+e*D; D<<=1
        y=T(y)
    return None


def compile_cover(q, node_limit):
    """Adaptive low-bit cylinders. A resource cutoff aborts, never proves."""
    lo, hi, H, width = domain(q)
    require(type(node_limit) is int and node_limit > 0, 'invalid node budget')
    leaves=[]; nodes=0; remaining=0; stack=[(0,0)]
    while stack:
        d,r=stack.pop();nodes+=1
        if nodes>node_limit:
            raise RuntimeError('UNRESOLVED: arithmetic cover node budget exhausted')
        bounds=endpoints(lo,hi,d,r)
        if bounds is None:
            leaves.append(dict(depth=d,residue=r,kind='outside'))
            continue
        cert=find_reduction(q,d,r,bounds)
        if cert is not None:
            leaves.append(cert);continue
        if d==width:
            # A singleton with no allowed reduction in the requested horizon.
            remaining+=1;continue
        stack.append((d+1,r+(1<<d)));stack.append((d+1,r))
    return leaves, dict(nodes=nodes,producer_survivors=remaining)


def verify_cylinder(q, c):
    """Independent arithmetic checker: recompute parity and direct sum.
    Does not call the cover producer or use its affine recurrence.
    """
    lo,hi,H,width=domain(q)
    require(type(c) is dict, 'cylinder schema')
    d,r,kind=c['depth'],c['residue'],c['kind']
    require(type(d) is int and type(r) is int and 0<=d<=width and 0<=r<1<<d, 'cylinder address')
    bounds=endpoints(lo,hi,d,r)
    if kind=='outside':
        require(set(c)=={'depth','residue','kind'} and bounds is None, 'false outside exclusion')
        return 0
    require(set(c)=={'depth','residue','kind','steps','word','A','B'}, 'arithmetic certificate schema')
    require(kind=='forward' or (kind=='bridge' and q['mode']=='bridge'), 'unsupported reduction')
    require(bounds is not None, 'empty reduction cylinder')
    t,word,A,B=(c[k] for k in ('steps','word','A','B'))
    require(all(type(v) is int for v in (t,word,A,B)) and 0<=t<=H and 0<=word<1<<t, 'invalid affine certificate')
    first,last=bounds; single=first==last
    require(single or t<=d, 'parity not fixed by cylinder')
    def replay(x):
        bits=[]
        for _ in range(t):
            bits.append(x%2)
            x=(3*x+1)//2 if bits[-1] else x//2
        return x,bits
    y,bits=replay(first)
    require(word==sum(e<<i for i,e in enumerate(bits)), 'false parity word')
    odd=sum(bits); suffix=0; intercept=0
    for i in range(t-1,-1,-1):
        if bits[i]:
            intercept+=(1<<i)*3**suffix;suffix+=1
    require(A==3**odd and B==intercept, 'false affine coefficients')
    Y,bits2=replay(last);D=1<<t
    require(bits2==bits and D*y==A*first+B and D*Y==A*last+B, 'affine endpoint mismatch')
    if kind=='forward':
        require(t>0 and 0<y<first and 0<Y<last, 'false forward descent')
    else:
        require(y%3==2 and Y%3==2, 'invalid inverse residue')
        require(single or (A*(1<<d)//D)%3==0, 'inverse residue varies inside cylinder')
        for x,z in ((first,y),(last,Y)):
            p=(2*z-1)//3
            require(0<p<x and p%2==1 and (3*p+1)//2==z, 'false inverse descent')
    return (last-first)//(1<<d)+1


def trie_from(certs):
    # No overlapping cylinders are permitted, including outside certificates.
    root={}; covered=0
    for c in certs:
        d,r=c['depth'],c['residue']; node=root
        for i in range(d):
            require('leaf' not in node, 'overlapping cylinders')
            node=node.setdefault((r>>i)&1,{})
        require(not node, 'duplicate or overlapping cylinder')
        node['leaf']=True;covered+=1
    return root


def compile_cnf(q, certs):
    """Deterministic Boolean compiler, used in proof and independent replay.
    Flat: negate every excluded low-bit cube. Trie: select a root-to-leaf
    path according to seed bits, and forbid the excluded terminal nodes.
    Missing branches are explicit open terminals (uncovered assignments). Existential
    auxiliary variables are equisatisfiable with the flat formula.
    """
    _,_,_,width=domain(q)
    root=trie_from(certs)
    if q['encoding']=='flat':
        return [[-(i+1) if (c['residue']>>i)&1 else i+1 for i in range(c['depth'])] for c in certs], width
    # A selected internal node must select at least one child, and each
    # child's selection is compatible with the corresponding seed bit.
    # Explicit open terminals for missing branches preserve all gaps.
    # Bottom-up propagation closes fully covered subtrees without search.
    cs=[];nv=width+1;cs.append([nv]);stack=[(root,nv,0)]
    while stack:
        node,v,d=stack.pop()
        if 'leaf' in node:
            cs.append([-v]);continue
        if not node:
            continue
        require(d<width,'trie depth exceeded')
        left,right=nv+1,nv+2;nv+=2;lit=d+1
        cs.extend(([-v,left,right],[-left,-lit],[-right,lit]))
        stack.append((node.get(1,{}),right,d+1))
        stack.append((node.get(0,{}),left,d+1))
    return cs,nv


def no_reduction(q,n):
    lo,hi,H,_=domain(q)
    require(lo<=n<=hi, 'SAT witness outside requested interval')
    x=n
    for t in range(H+1):
        if t and x<n:return False
        if q['mode']=='bridge' and x%3==2 and 0<(2*x-1)//3<n:return False
        if t<H:x=T(x)
    return True


def locate(root,name):
    p=(root/name).resolve();require(p.is_file(), 'missing companion: '+str(p));return p


def call_json(command, timeout):
    try:
        proc=subprocess.run(command,capture_output=True,text=True,timeout=timeout,check=False)
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError('UNRESOLVED: external solver deadline') from exc
    require(proc.returncode==0, 'companion process failed: '+proc.stderr[-800:])
    return json.loads(proc.stdout)


def load_hardy(root):
    p=locate(root,HARDY)
    spec=importlib.util.spec_from_file_location('_confluence_hardy',p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


def dimacs(cs,n):
    return f'p cnf {n} {len(cs)}\n'+''.join(' '.join(map(str,c))+(' ' if c else '')+'0\n' for c in cs)


def provenance(root):
    return {name:filehash(locate(root,name)) for name in (CORE,HARDY,ARCHIVE)}


def seal(payload):
    return dict(payload=payload,sha256=digest(payload))


def classify(q, verdict):
    if verdict=='UNSAT':return 'CONVERGES_THROUGH_UPPER' if q['lower']==2 else 'FINITE_REDUCTION_COVER'
    if verdict=='SAT':return 'FINITE_HORIZON_SURVIVOR'
    return 'UNRESOLVED'


def verify_record(record,root=ROOT,pin=None,check_sources=False):
    require(type(record) is dict and set(record)=={'payload','sha256'},'record envelope')
    p=record['payload'];require(record['sha256']==digest(p),'record digest mismatch')
    if pin is not None:require(pin==record['sha256'],'external pin mismatch')
    require(p['version']==VERSION and p['universal_status']=='OPEN','invalid scope/version')
    q=p['query'];lo,hi,H,width=domain(q)
    if check_sources:
        require(p['source_sha256']==provenance(root),'source fingerprint mismatch')
    certs=p['cylinders'];require(type(certs) is list,'missing cylinders')
    total=sum(verify_cylinder(q,c) for c in certs)
    cs,n=compile_cnf(q,certs)
    require(total<=hi-lo+1,'coverage exceeds domain')
    stats=p['statistics']
    require(stats['covered']==total and stats['cylinders']==len(certs) and stats['producer_survivors']==hi-lo+1-total,'coverage statistics mismatch')
    require(p['cnf']=={'variables':n,'clauses':len(cs),'sha256':digest([n,cs])},'compiled formula binding mismatch')
    verdict=p['solver']['verdict'];require(verdict in ('SAT','UNSAT'),'unresolved verdict cannot certify')
    hardy=load_hardy(root);check=hardy.inspect(cs,n,p['solver'])
    require(check['verified'] and check['verdict']==verdict,'HARDY rejected evidence: '+str(check))
    require(p['result']==classify(q,verdict),'incorrect claim scope')
    if verdict=='UNSAT':
        require(total==hi-lo+1 and p['witness'] is None,'cover count inconsistent')
    else:
        model=p['solver']['evidence']['model']
        witness=sum(model[i]<<i for i in range(width))
        require(type(p['witness']) is int and p['witness']==witness and no_reduction(q,witness),'SAT model is not a real survivor')
    return dict(verified=True,result=p['result'],query=q,covered=total,hardy=check,
                witness=p['witness'],universal_status='OPEN',sha256=record['sha256'])


def prove(q, root, node_limit=1000000, work=50000000, seconds=30., route_seconds=3., max_nodes=100000):
    require(math.isfinite(seconds) and seconds>0 and math.isfinite(route_seconds) and route_seconds>0,'invalid time budget')
    started=time.perf_counter();lo,hi,H,width=domain(q)
    sources=provenance(root);core=locate(root,CORE)
    certs,stats=compile_cover(q,node_limit)
    covered=sum(verify_cylinder(q,c) for c in certs)
    cs,n=compile_cnf(q,certs)
    require(covered+stats['producer_survivors']==hi-lo+1,'producer partition mismatch')
    with tempfile.TemporaryDirectory(prefix='collatz-confluence-') as folder:
        f=Path(folder)/'query.cnf';f.write_text(dimacs(cs,n),encoding='utf-8')
        solver=call_json([sys.executable,str(core),'orchestra',str(f),'--work',str(work),
                          '--seconds',str(seconds),'--route-seconds',str(route_seconds),
                          '--max-nodes',str(max_nodes),'--routes','omega-v3','architecture-v2'],seconds+15)
    require(sources==provenance(root),'companion sources changed during proof')
    verdict=solver['verdict'];witness=None
    if verdict=='SAT':
        witness=sum(solver['evidence']['model'][i]<<i for i in range(width))
    payload=dict(version=VERSION,query=q,cylinders=certs,cnf=dict(variables=n,clauses=len(cs),sha256=digest([n,cs])),
                 solver=solver,witness=witness,result=classify(q,verdict),source_sha256=sources,universal_status='OPEN',
                 statistics=dict(stats,covered=covered,cylinders=len(certs),compression_ratio=(hi-lo+1)/max(1,len(certs)),seconds=time.perf_counter()-started))
    record=seal(payload)
    if verdict in ('SAT','UNSAT'):
        verify_record(record,root,check_sources=True)
    else:
        require(verdict=='UNKNOWN','unsupported solver verdict')
    return record


def report_summary(rec):
    p=rec['payload'];return {k:p[k] for k in ('query','result','cnf','witness','statistics','universal_status')}|{'sha256':rec['sha256'],'solver_verdict':p['solver']['verdict'],'native_routes':[a.get('engine',a.get('verdict')) for a in p['solver'].get('attempts',[])][:10]}


def make_query(lo,hi,H,mode='forward',encoding='trie'):
    return dict(lower=lo,upper=hi,horizon=H,mode=mode,encoding=encoding)


def archive(root,replay=None):
    path=locate(root,ARCHIVE)
    cmd=[sys.executable,str(path),'replay',replay] if replay else [sys.executable,str(path),'check']
    return subprocess.call(cmd)


def selftest(root):
    """Real core executions, real HARDY checks, direct brute-force controls.
    Includes a genuine SAT frontier and nontrivial flat UNSAT query.
    """
    require(archive(root)==0,'historical archive failed integrity check')
    cases=[make_query(2,255,128,'forward','flat'),make_query(2,255,4,'forward','flat'),
           make_query(2,4095,256,'forward','trie'),make_query(2,4095,256,'bridge','trie'),
           make_query(101,179,128,'forward','flat'),make_query(2,63,0,'bridge','trie')]
    results=[];tampered=0;brute=0;native=0
    for q in cases:
        rec=prove(q,root);p=rec['payload'];v=verify_record(rec,root)
        expected=[n for n in range(q['lower'],q['upper']+1) if no_reduction(q,n)]
        brute+=q['upper']-q['lower']+1
        require((p['solver']['verdict']=='SAT')==bool(expected),'brute-force disagreement')
        require(p['statistics']['producer_survivors']==len(expected),'producer gap count mismatch')
        if expected:require(p['witness'] in expected,'bad decoded witness')
        native+=len(p['solver'].get('attempts',[]))
        results.append(report_summary(rec))
        # Re-seal forged records to test mathematics, not just the hash.
        mutations=[]
        def copy():return json.loads(json.dumps(p))
        b=copy();b['cnf']['sha256']='0'*64;mutations.append(b)
        b=copy();b['statistics']['covered']+=1;mutations.append(b)
        b=copy();b['universal_status']='PROVED';mutations.append(b)
        b=copy();b['result']='CONVERGES_THROUGH_UPPER' if p['result']!='CONVERGES_THROUGH_UPPER' else 'FINITE_HORIZON_SURVIVOR';mutations.append(b)
        b=copy();b['solver']['verdict']='UNKNOWN';mutations.append(b)
        b=copy();b['solver']['problem_sha256']='0'*64;mutations.append(b)
        if p['solver']['verdict']=='SAT':
            b=copy();b['witness']=(p['witness']+1);mutations.append(b)
            b=copy();b['solver']['evidence']['model'][0]=True;mutations.append(b)
        else:
            b=copy();b['solver']['evidence']['proof']=[];mutations.append(b)
        if p['cylinders']:
            b=copy();b['cylinders'].append(b['cylinders'][0]);mutations.append(b)
        for i,c in enumerate(p['cylinders']):
            if c['kind']!='outside':
                b=copy();b['cylinders'][i]['B']+=1;mutations.append(b);break
        for b in mutations:
            try:verify_record(seal(b),root)
            except (ValueError,KeyError,TypeError,IndexError):tampered+=1
            else:raise RuntimeError('forged record accepted')
    # Compare with the original first Collatz module, executed from archive.
    with tempfile.TemporaryDirectory(prefix='confluence-legacy-') as tmp:
        dest=Path(tmp)/'historical';path=locate(root,ARCHIVE)
        proc=subprocess.run([sys.executable,str(path),'extract',str(dest)],capture_output=True,text=True,timeout=30)
        require(proc.returncode==0,'archive extraction failed')
        old=call_json([sys.executable,'-c', 'import sys,json;sys.path.insert(0,sys.argv[1]);import CornfieldLabs_Collatz_Omega as o;print(json.dumps(o.finite_check(4095)))',str(dest)],30)
        require(old['verified_through']==4095,'legacy comparison failed')
    return dict(status='PASS',cases=results,brute_force_controls=brute,resealed_forgery_rejections=tampered,
                native_portfolio_attempts=native,legacy_omega_check=old,universal_status='OPEN')


def main():
    p=argparse.ArgumentParser(description='CornfieldLabs Collatz Confluence | Proof-carrying arithmetic integration')
    p.add_argument('--root',type=Path,default=ROOT,help='directory containing the three original companion files')
    sp=p.add_subparsers(dest='cmd')
    a=sp.add_parser('prove');a.add_argument('--lower',type=int,default=2);a.add_argument('--upper',type=int,default=4095)
    a.add_argument('--horizon',type=int,default=256);a.add_argument('--mode',choices=('forward','bridge'),default='forward');a.add_argument('--encoding',choices=('trie','flat'),default='trie');a.add_argument('--out',type=Path,required=True)
    a.add_argument('--node-limit',type=int,default=1000000);a.add_argument('--work',type=int,default=50000000);a.add_argument('--seconds',type=float,default=30);a.add_argument('--route-seconds',type=float,default=3);a.add_argument('--max-nodes',type=int,default=100000)
    v=sp.add_parser('verify');v.add_argument('record',type=Path);v.add_argument('--pin');v.add_argument('--check-sources',action='store_true');v.add_argument('--export-cnf',type=Path)
    t=sp.add_parser('selftest');t.add_argument('--out',type=Path)
    h=sp.add_parser('archive');h.add_argument('--replay',help='all or an original module index/name')
    sp.add_parser('explain')
    a=p.parse_args();root=a.root.resolve()
    try:
        if a.cmd=='prove':
            rec=prove(make_query(a.lower,a.upper,a.horizon,a.mode,a.encoding),root,a.node_limit,a.work,a.seconds,a.route_seconds,a.max_nodes)
            write_new(a.out,rec);print(json.dumps(report_summary(rec),indent=2));return int(rec['payload']['result']=='UNRESOLVED')
        if a.cmd=='verify':
            r=strict_load(a.record);summary=verify_record(r,root,a.pin,a.check_sources)
            if a.export_cnf:
                cs,n=compile_cnf(r['payload']['query'],r['payload']['cylinders'])
                with a.export_cnf.open('x',encoding='utf-8') as f:f.write(dimacs(cs,n))
            print(json.dumps(summary,indent=2));return 0
        if a.cmd=='selftest':
            r=selftest(root)
            if a.out:write_new(a.out,r)
            print(json.dumps(r,indent=2));return 0
        if a.cmd=='archive':return archive(root,a.replay)
        if a.cmd=='explain':print(__doc__);return 0
        p.print_help();return 0
    except (ValueError,RuntimeError,OSError,KeyError,TypeError,IndexError,OverflowError) as e:
        print('NOT CERTIFIED:',str(e),file=sys.stderr);return 1

if __name__=='__main__':
    raise SystemExit(main())
