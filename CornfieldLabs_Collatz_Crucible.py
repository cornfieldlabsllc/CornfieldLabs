#!/usr/bin/env python3
# CornfieldLabs Collatz Crucible | Adversarial Audit
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial uses not permitted by the license require separate authorization.
# Commercial licensing: CornfieldLabsllc@gmail.com
"""Attack the critical-mass argument, not merely its implementation.

Python 3.10+, standard library. The default audit needs no companion files.
Optional stack audit uses the original Omega XXI, Confluence, CornfieldLabs
and HARDY in the repository root. No prior source is modified.

  python CornfieldLabs_Collatz_Crucible.py audit --out crucible.json
  python CornfieldLabs_Collatz_Crucible.py verify crucible.json
  python CornfieldLabs_Collatz_Crucible.py selftest
  python CornfieldLabs_Collatz_Crucible.py explain
  python CornfieldLabs_Collatz_Crucible.py stack --out stack.json
  python CornfieldLabs_Collatz_Crucible.py verify-stack stack.json

Finite replay is NOT a formal verification of the infinite theorems.
The analytic arguments are in the companion README. No claim of historical
priority, independent peer review, or universal Collatz convergence.
CornfieldLabs | Where computational ideas grow.
"""
import argparse
import copy
import hashlib
import importlib.util
import itertools
import json
import math
import sys
import tempfile
from pathlib import Path

VERSION = 'collatz-crucible-1.0.0'
ROOT = Path(__file__).resolve().parent
ARCHIVE = 'CornfieldLabs_Collatz_Omega_XXI.py'
CONFLUENCE = 'CornfieldLabs_Collatz_Confluence.py'
CLAIMS = [
    {'id':'CM1', 'status':'PROVED_BY_ARGUMENT', 'claim':'Early high-excursion critical mass <= 50', 'scope':'All positive starts in the specified dyadic excursion sets; not all infinite survivors'},
    {'id':'CM2', 'status':'CONDITIONAL', 'claim':'Finite critical mass of all genuine counterexamples implies no counterexamples', 'scope':'Uses Krasikov-Lagarias 2003 Theorem 6.1; no independent upper bound for all genuine counterexamples'},
    {'id':'CM3', 'status':'REFUTED_BY_COUNTERARGUMENT', 'claim':'Bit-length horizon plus early-excursion pruning gives summable finite-survivor mass', 'scope':'Refuted even with one inverse odd bridge; not a refutation of Collatz'},
    {'id':'CM4', 'status':'REFUTED_BY_WITNESS', 'claim':'Fresh parity blocks are independent uniform samples on a fixed starting shell', 'scope':'Finite shell counterexample; no claim about all stochastic models'},
    {'id':'CM5', 'status':'REFUTED_BY_WITNESS', 'claim':'A finite-horizon survivor is necessarily a genuine counterexample', 'scope':'Explicit convergent bridge-resistant witness'},
    {'id':'CM6', 'status':'OPEN', 'claim':'Complete infinite survivor mass is finite', 'scope':'No proof or disproof; universal Collatz remains OPEN'},
    {'id':'CM7', 'status':'CONDITIONAL', 'claim':'Low-excursion finite hitting-time survivor shell mass with liminf mean below (21/25)*ln(2) implies Collatz', 'scope':'Uses fixed-target inverse-population lower bound; must count all hitting-time survivors, not only no-descent or bridge-resistant starts'},
]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source_hash():
    return sha(Path(__file__).read_bytes())


def seal(body):
    return {'payload': body, 'sha256': sha(canonical(body))}


def unpack(record, pin=None):
    require(type(record) is dict and set(record)=={'payload','sha256'}, 'record schema')
    require(type(record['payload']) is dict and record['sha256']==sha(canonical(record['payload'])), 'digest mismatch')
    require(pin is None or pin==record['sha256'], 'external pin mismatch')
    return record['payload']


def load_json(path):
    def unique(items):
        result = {}
        for k,v in items:
            require(k not in result, 'duplicate JSON key')
            result[k] = v
        return result
    def invalid(x):
        raise ValueError('nonfinite JSON: '+x)
    return json.loads(Path(path).read_text(encoding='utf-8'), object_pairs_hook=unique, parse_constant=invalid)


def save_new(path, record):
    with Path(path).open('x', encoding='utf-8') as f:
        json.dump(record, f, indent=2, sort_keys=True, allow_nan=False)
        f.write('\n')


def T(n):
    # Independent implementation, not imported from any audited module.
    return (3*n+1)//2 if n%2 else n//2


def horizon(n):
    return n.bit_length()-1


def b_of(j):
    return (j+4)//5


def high_threshold(j):
    return 3 * (1 << (j+b_of(j)))


def prefix(n,k):
    x=n; word=[]; states=[n]
    for _ in range(k):
        word.append(x%2); x=T(x); states.append(x)
    return tuple(word), states


def hits_one(n,cap=4096):
    x=n
    for t in range(cap+1):
        if x==1:
            return t
        x=T(x)
    return None


def bridge_resistant(n, states):
    return all(x>=n and (x%3!=2 or (2*x-1)//3>=n) for x in states)


def forward_crossings(j,b):
    """Exact counts and conserved mass on the absorbing parity tree.
    No stochastic assumption on individual integer trajectories.
    Weights are integers in units of 4**(-j).
    """
    powers=[3**o for o in range(j+1)]
    live={0:1}; hit=0; mass=0; first=[]
    for t in range(1,j+1):
        nxt={}; layer=0; layer_mass=0
        for o,c in live.items():
            for r in (o,o+1):
                if powers[r]>=1<<(t+b):
                    layer+=c
                    layer_mass+=c*powers[r]*(4**(j-t))
                else:
                    nxt[r]=nxt.get(r,0)+c
        hit+=layer*(1<<(j-t)); mass+=layer_mass
        first.append(layer);live=nxt
    require(hit+sum(live.values())==1<<j,'tree cardinality fails')
    unhit_mass=sum(c*powers[o] for o,c in live.items())
    require(mass+unhit_mass==4**j,'conservation fails')
    require(hit*(1<<b)<=1<<j,'crossing bound fails')
    return hit,mass,first


def backward_crossings(j,b):
    """Independent destination recurrence, counts whole suffix cylinders."""
    powers=[3**o for o in range(j+1)]
    v=[int(powers[o]>=1<<(j+b)) for o in range(j+1)]
    for t in range(j-1,-1,-1):
        v=[(1<<(j-t)) if powers[o]>=1<<(t+b) else v[o]+v[o+1] for o in range(t+1)]
    return v[0]


def exhaustive_shell(j):
    base=1<<j; b=b_of(j); threshold=high_threshold(j)
    # Use a bitmap for exact parity-cylinder bijectivity; no hashes substitute for it.
    seen=bytearray(base); crossings=high=low_resistant=resistant=no_descent=0
    first_high=None; first_low=None; low_witness=None; ops=0
    for n in range(base,2*base):
        x=n; a=1; word=0; crossed=False; peak=False; br=True; desc=False
        if n%3==2: br=False
        for t in range(1,j+1):
            odd=x%2; word|=odd<<(t-1); a*=3 if odd else 1
            x=T(x);ops+=1
            require((x<<t)>=a*n,'lower affine inequality')
            require(3*(x<<t)<=a*(3*n+(1<<t)-1),'upper affine inequality')
            if a>=1<<(t+b):crossed=True
            if x>=threshold:
                peak=True;require(crossed,'peak without crossing')
            if x<n:desc=True;br=False
            if x%3==2 and (2*x-1)//3<n:br=False
        require(not seen[word],'duplicate parity word')
        seen[word]=1;crossings+=crossed;high+=peak;resistant+=br;no_descent+=not desc
        if br and not peak:
            low_resistant+=1
            if first_low is None:first_low=n
            if low_witness is None:
                tau=hits_one(n)
                if tau is not None:low_witness={'n':n,'tau':tau,'horizon':j}
        if peak and first_high is None:
            tau=hits_one(n)
            if tau is not None:first_high={'n':n,'tau':tau,'horizon':j}
    require(all(seen),'missing parity word')
    expected,_,_=forward_crossings(j,b)
    require(crossings==expected==backward_crossings(j,b),'three-way count mismatch')
    require(high<=crossings<=base>>b,'rare-set bound')
    return dict(j=j,starts=base,steps=ops,high=high,coefficient_crossings=crossings,upper=base>>b,
                bridge_resistant=resistant,low_bridge_resistant=low_resistant,no_descent=no_descent,
                first_low=first_low,convergent_high=first_high,convergent_low_resistant=low_witness)


def rotate_at_minimum(word):
    # Exact comparison of products, not logs: P_t=3**ones/2**t.
    a=1; best=1; pos=0
    for t,bit in enumerate(word,1):
        a*=3 if bit else 1
        if a*(1<<pos)<best*(1<<t):best,pos=a,t
    return word[pos:]+word[:pos]


def residue_from_word(word):
    # Compute the affine intercept directly by the suffix-sum identity.
    suffix=0; intercept=0
    for i in range(len(word)-1,-1,-1):
        if word[i]:intercept+=(1<<i)*3**suffix;suffix+=1
    M=1<<len(word)
    return (-intercept*pow(3**suffix,-1,M))%M


def construct_obstruction(m):
    """Construct exact bridge-resistant starts in two adjacent dyadic shells.
    Three leading odd bits protect one additional step in the larger shell.
    The residue is lifted uniquely to a multiple of 3, blocking a t=0 bridge.
    """
    L=3*m;j=L+3;M=1<<j
    words=set()
    for ones in itertools.combinations(range(L),2*m):
        w=[0]*L
        for i in ones:w[i]=1
        v=rotate_at_minimum(tuple(w));p=1
        for t,e in enumerate(v,1):
            p*=3 if e else 1
            require(p>=1<<t,'rotation not noncontracting')
        words.add((1,1,1)+v)
    require(len(words)*L>=math.comb(L,2*m),'rotation fiber bound')
    starts=set();low=[];both_shells=[0,0]
    for w in sorted(words):
        r=residue_from_word(w)
        n=next(r+k*M for k in (1,2,3) if (r+k*M)%3==0)
        J=horizon(n)
        require(M<=n<4*M and J in (j,j+1) and n%3==0,'CRT lift')
        observed,states=prefix(n,J)
        require(observed[:j]==w and bridge_resistant(n,states),'bridge barrier broken')
        require(n not in starts,'noninjective residue map');starts.add(n);both_shells[J-j]+=1
        if max(states)<high_threshold(J):low.append(n)
    # High set removal cost applies to both shells, independently of the construction.
    removal=(1<<(j-b_of(j)))+(1<<(j+1-b_of(j+1)))
    lower=max(0,(math.comb(L,2*m)+L-1)//L-removal)
    require(len(low)>=lower,'low-excursion lower bound broken')
    return dict(m=m,shells=[j,j+1],rotated_words=len(words),constructed=len(starts),
                shell_counts=both_shells,low_resistant=len(low),high_removal_upper=removal,
                low_lower_bound=lower,smallest_low=min(low,default=None),
                starts_sha256=sha(canonical(sorted(starts))))


def asymptotic_controls():
    # Elementary proof uses the binomial mode at 2m and exact comparison:
    # (27/4)^25 > 2^63, so (27/4)^m / 2^(63m/25) grows exponentially.
    require(27**25>2**113,'critical exponent comparison')
    require(27**5>2**22,'high-set exponent comparison')
    require(20<21<25,'critical exponent ordering')
    # Check the modal-term proof for a range; the proof for all m is in README.
    for m in range(1,65):
        C=math.comb(3*m,2*m)
        require(C*2**(2*m)*(3*m+1)>=3**(3*m),'binomial modal lower bound')
    # Exhibit an actually positive *proved lower bound* without enumerating its huge shell.
    for m in range(1,257):
        j=3*m+3;L=3*m
        high=(1<<(j-b_of(j)))+(1<<(j+1-b_of(j+1)))
        lower=(math.comb(L,2*m)+L-1)//L-high
        if lower>0:
            # All low-resistance sets lie below 2**(j+2), so weight >= 2^(-s(j+2)).
            return dict(first_positive_analytic_m=m,shells=[j,j+1],low_lower_bound=lower,
                        exact_growth_ratio_25='27^25 / 2^113 > 1', modal_checks=64)
    raise ValueError('no positive analytic lower bound found')


def independence_attack():
    # On I_2=[4,8), length 2 bits are bijective. The next 2 bits need not be.
    j=2;rows=[];counts={};first=set()
    for n in range(1<<j,1<<(j+1)):
        w,states=prefix(n,2*j)
        a=''.join(map(str,w[:j]));b=''.join(map(str,w[j:]));first.add(a)
        counts[b]=counts.get(b,0)+1;rows.append({'n':n,'first':a,'next':b,'states':states})
    require(len(first)==1<<j and len(counts)<1<<j,'expected later-block bias not found')
    return dict(shell=j,rows=rows,next_block_counts=counts)


def audit(max_shell=16,max_symbolic=256):
    require(type(max_shell) is int and 6<=max_shell<=18,'shell policy: 6..18')
    require(type(max_symbolic) is int and 16<=max_symbolic<=512,'symbolic policy: 16..512')
    shells=[exhaustive_shell(j) for j in range(1,max_shell+1)]
    grid=[]
    for j in sorted(set(range(1,17))|{max_symbolic}|{k for k in (32,64,128,256,512) if k<=max_symbolic}):
        for b in sorted({1,b_of(j),max(1,j//3),j+1}):
            n,mass,first=forward_crossings(j,b)
            require(n==backward_crossings(j,b),'symbolic recurrence disagreement')
            grid.append(dict(j=j,b=b,crossing_words=n,first_crossing_mass_numerator=mass,
                             first_crossing_counts_sha256=sha(canonical(first))))
    constructions=[construct_obstruction(m) for m in range(1,(max_shell-4)//3+1)]
    w,states=prefix(7,2)
    require(bridge_resistant(7,states) and max(states)<high_threshold(2) and hits_one(7) is not None,'witness failed')
    witness={'n':7,'states':states,'horizon':2,'tau':hits_one(7)}
    return dict(version=VERSION,source_sha256=source_hash(),universal_status='OPEN',claims=copy.deepcopy(CLAIMS),
                parameters=dict(max_shell=max_shell,max_symbolic=max_symbolic),shells=shells,symbolic=grid,
                bridge_constructions=constructions,asymptotic=asymptotic_controls(),independence=independence_attack(),
                finite_survivor_counterexample=witness,
                totals=dict(starts=sum(r['starts'] for r in shells),prefix_operations=sum(r['steps'] for r in shells),
                            symbolic_cases=len(grid),constructed_bridge_witnesses=sum(r['constructed'] for r in constructions),
                            constructed_low_bridge_witnesses=sum(r['low_resistant'] for r in constructions)))


def compare(record,expected,pin=None):
    unpack(record,pin)
    # Canonical bytes, rather than Python's bool == int equality.
    require(canonical(record['payload'])==canonical(expected),'independent replay disagrees')


def verify(record,pin=None):
    body=unpack(record,pin)
    require(body.get('version')==VERSION and body.get('source_sha256')==source_hash(),'audit source/version mismatch')
    params=body['parameters']
    require(type(params) is dict and set(params)=={'max_shell','max_symbolic'},'parameter schema')
    compare(record,audit(**params),pin)
    return body['totals']


def selftest():
    expected=audit(6,16);valid=seal(expected);compare(valid,expected)
    attacks=[('universal promotion',lambda p:p.update(universal_status='PROVED')),
             ('erase disclaimer',lambda p:p['claims'][0].update(scope='All genuine counterexamples')),
             ('invent theorem',lambda p:p['claims'][5].update(status='PROVED_BY_ARGUMENT')),
             ('fake high count',lambda p:p['shells'][0].update(high=123)),
             ('bool as integer',lambda p:p['shells'][0].update(j=True)),
             ('remove shell',lambda p:p['shells'].pop()),
             ('fake source',lambda p:p.update(source_sha256='0'*64)),
             ('fake witness',lambda p:p['finite_survivor_counterexample'].update(n=1)),
             ('fake asymptotic',lambda p:p['asymptotic'].update(low_lower_bound=0)),
             ('fake count',lambda p:p['totals'].update(starts=0))]
    rejected=[]
    for name,mutate in attacks:
        body=copy.deepcopy(expected);mutate(body)
        try:compare(seal(body),expected)
        except ValueError:rejected.append(name)
        else:raise ValueError('resealed forgery accepted: '+name)
    try:compare(valid,expected,'0'*64)
    except ValueError:rejected.append('wrong external pin')
    else:raise ValueError('wrong pin accepted')
    return dict(status='PASS',rejected=rejected,universal_status='OPEN')


def module(path):
    path=Path(path).resolve();require(path.is_file(),'missing companion '+str(path))
    spec=importlib.util.spec_from_file_location(path.stem,path)
    require(spec is not None and spec.loader is not None,'cannot load companion')
    mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
    return mod


JOBS={
    'high_mass_not_enough':({'kind':'logic','axioms':['HighFinite','(implies Counterexample (not TotalFinite))'],'goal':'(not Counterexample)'},'DISPROVED'),
    'conditional_closure':({'kind':'logic','axioms':['HighFinite','LowFinite','(implies (and HighFinite LowFinite) TotalFinite)','(implies Counterexample (not TotalFinite))'],'goal':'(not Counterexample)'},'PROVED'),
    'low_mass_forced':({'kind':'logic','axioms':['HighFinite','(implies (and HighFinite LowFinite) TotalFinite)','(implies Counterexample (not TotalFinite))'],'goal':'(implies Counterexample (not LowFinite))'},'PROVED'),
    'finite_survivor_not_counterexample':({'kind':'logic','axioms':['(implies Counterexample FiniteSurvivor)'],'goal':'(implies FiniteSurvivor Counterexample)'},'DISPROVED')}
STACK_CASES=[{'lower':7,'upper':7,'horizon':2,'mode':'bridge','encoding':'flat'},
             {'lower':2,'upper':255,'horizon':4,'mode':'bridge','encoding':'trie'},
             {'lower':2,'upper':255,'horizon':256,'mode':'bridge','encoding':'trie'}]
STACK_FILES=[ARCHIVE,CONFLUENCE,'CornfieldLabs.py','CornfieldLabs_Hardy.py']


def stack_fingerprints(root):
    return {name:sha((root/name).read_bytes()) for name in STACK_FILES}


def check_gi(archive,reports=None):
    # Use the exact historical GI source, not a simplified substitute.
    data=archive.checked_bytes('agent_gi_conjecture_generator.py')
    with tempfile.TemporaryDirectory(prefix='crucible-gi-') as tmp:
        path=Path(tmp)/'agent_gi_conjecture_generator.py';path.write_bytes(data);gi=module(path)
        generated={}
        if reports is not None:require(set(reports)==set(JOBS),'GI inventory')
        for name,(job,want) in JOBS.items():
            report=gi.solve_job(job) if reports is None else reports[name]
            require(report['verdict']==want and gi.verify_report(report,job),'GI scope check failed: '+name)
            generated[name]=report
        return generated


def expected_gaps(q):
    return [n for n in range(q['lower'],q['upper']+1) if bridge_resistant(n,prefix(n,q['horizon'])[1])]


def check_stack_record(root,record,pin=None):
    p=unpack(record,pin)
    require(p.get('version')==VERSION and p.get('source_sha256')==source_hash() and p.get('universal_status')=='OPEN','stack scope/source mismatch')
    require(p.get('source_fingerprints')==stack_fingerprints(root),'companion fingerprint mismatch')
    ar=module(root/ARCHIVE);ar.check();check_gi(ar,p['gi'])
    c=module(root/CONFLUENCE)
    require(len(p['cases'])==len(STACK_CASES),'case inventory mismatch')
    results=[]
    for q,rec in zip(STACK_CASES,p['cases']):
        require(rec['payload']['query']==q,'changed query')
        verified=c.verify_record(rec,root,check_sources=True)
        gaps=expected_gaps(q);want='SAT' if gaps else 'UNSAT'
        require(rec['payload']['solver']['verdict']==want,'independent arithmetic / solver disagreement')
        require(verified['covered']==q['upper']-q['lower']+1-len(gaps),'uncovered count disagreement')
        require(not gaps or verified['witness'] in gaps,'invalid surviving witness')
        results.append(dict(query=q,verdict=want,gaps=len(gaps),hardy_verified=True,witness=verified['witness']))
    return results


def stack(root):
    fingerprints=stack_fingerprints(root)
    ar=module(root/ARCHIVE);ar.check();reports=check_gi(ar);c=module(root/CONFLUENCE)
    cases=[c.prove(q,root,seconds=15.,route_seconds=2.) for q in STACK_CASES]
    record=seal(dict(version=VERSION,source_sha256=source_hash(),universal_status='OPEN',
                     source_fingerprints=fingerprints,gi=reports,cases=cases))
    results=check_stack_record(root,record)
    # Attack real solver evidence after re-sealing both layers.
    rejected=0
    for i in range(len(cases)):
        for kind in ('scope','arithmetic','solver'):
            p=copy.deepcopy(record['payload']);inner=p['cases'][i]['payload']
            if kind=='scope':inner['universal_status']='PROVED'
            elif kind=='arithmetic':inner['statistics']['covered']+=1
            else:inner['solver']['evidence']={'verdict':'UNSAT','format':'rup-v1','proof':[]}
            p['cases'][i]=c.seal(inner)
            try:check_stack_record(root,seal(p))
            except (ValueError,TypeError,KeyError,IndexError):rejected+=1
            else:raise ValueError('resealed stack forgery accepted')
    return record,results,rejected


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT)
    sp=p.add_subparsers(dest='cmd',required=True)
    a=sp.add_parser('audit');a.add_argument('--max-shell',type=int,default=16);a.add_argument('--max-symbolic',type=int,default=256);a.add_argument('--out',type=Path,required=True)
    for cmd in ('verify','verify-stack'):
        v=sp.add_parser(cmd);v.add_argument('record',type=Path);v.add_argument('--pin')
    a=sp.add_parser('stack');a.add_argument('--out',type=Path,required=True)
    sp.add_parser('selftest');sp.add_parser('explain')
    args=p.parse_args();root=args.root.resolve()
    try:
        if args.cmd=='audit':
            body=audit(args.max_shell,args.max_symbolic);r=seal(body);save_new(args.out,r)
            print(json.dumps(dict(totals=body['totals'],asymptotic=body['asymptotic'],pin=r['sha256'],claims=body['claims']),indent=2))
        elif args.cmd=='verify':print('REPLAY PASS',json.dumps(verify(load_json(args.record),args.pin),sort_keys=True))
        elif args.cmd=='selftest':print(json.dumps(selftest(),indent=2))
        elif args.cmd=='stack':
            r,results,rejected=stack(root);save_new(args.out,r);print(json.dumps(dict(cases=results,GI={k:v['verdict'] for k,v in r['payload']['gi'].items()},resealed_rejected=rejected,pin=r['sha256']),indent=2))
        elif args.cmd=='verify-stack':print('STACK EVIDENCE PASS',json.dumps(check_stack_record(root,load_json(args.record),args.pin),indent=2))
        else:print(__doc__);print(json.dumps(CLAIMS,indent=2))
        print('UNIVERSAL COLLATZ: OPEN');return 0
    except (ValueError,RuntimeError,OSError,KeyError,TypeError,IndexError,OverflowError,ImportError) as exc:
        print('AUDIT FAILED / NOT CERTIFIED:',exc,file=sys.stderr);return 1


if __name__=='__main__':
    raise SystemExit(main())
