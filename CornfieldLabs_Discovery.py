#!/usr/bin/env python3
"""CornfieldLabs Discovery | The Hypothesis Laboratory.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Place beside Cage Match X and its dependencies. Standard library only.
Propose -> freeze -> challenge -> verify. Statistics are not theorems.
"""
import argparse, collections as C, hashlib, itertools as I, json, math
import multiprocessing as mp, random, statistics as S, sys
from pathlib import Path
import CornfieldLabs_CageMatch_X as arena
import CornfieldLabs as core
import CornfieldLabs_Hardy as hardy

ENGINES=('omega-v3','architecture-v2','cdcl-rup')
GOOD={'SAT','UNSAT'}
SIZES=(16,24,32,40)
RATIOS=(3.8,4.26,4.7)
SEED=20261201
FEATURES=('linear_mass','quadratic_mass','cubic_mass','variance_per_clause','degree_cv','sign_balance','repeated_pairs','opposed_overlap','graph_density','degeneracy','max_degree','pair_mass_concentration')

def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def sha(x):return hashlib.sha256(encode(x).encode()).hexdigest()
def write(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n')

def geometry(cs,n):
    """For uniform spins s, V(s)=sum_C prod_l(1-sign(l)*s[abs(l)])/8.
    Integer Walsh coefficients scaled by 8; sum of nonconstant squares
    equals 64 Var(V). Features invariant under variable relabeling and
    consistent sign flips. Repeated clauses retained with multiplicity.
    """
    if type(n)!=int or n<1 or not cs:raise ValueError('nonempty 3-CNF required')
    w=C.Counter();pos=C.Counter();neg=C.Counter();pair=C.Counter();sp=C.Counter();graph={i:set() for i in range(1,n+1)}
    for c in cs:
        if len(c)!=3 or any(type(l)!=int or not 1<=abs(l)<=n for l in c) or len(set(map(abs,c)))!=3:raise ValueError('three distinct variables required')
        for l in c:(pos if l>0 else neg)[abs(l)]+=1
        for k in (1,2,3):
            for sub in I.combinations(c,k):
                key=tuple(sorted(map(abs,sub)));coeff=math.prod(-1 if l>0 else 1 for l in sub);w[key]+=coeff
                if k==2:
                    a,b=key;graph[a].add(b);graph[b].add(a);pair[key]+=1;sp[key]+=coeff
    m=len(cs);mass=[sum(v*v for k,v in w.items() if len(k)==d) for d in (1,2,3)]
    deg=[pos[i]+neg[i] for i in graph];edges=sum(map(len,graph.values()));degen=0
    active={i:set(v) for i,v in graph.items()}
    while active:
        v=min(active,key=lambda i:(len(active[i]),i));degen=max(degen,len(active[v]))
        for u in active[v]:active[u].remove(v)
        del active[v]
    overlap=sum(v*(v-1)//2 for v in pair.values());opposed=sum((v*v-sp[k]**2)//4 for k,v in pair.items())
    f=dict(linear_mass=mass[0]/m,quadratic_mass=mass[1]/m,cubic_mass=mass[2]/m,variance_per_clause=sum(mass)/(64*m),degree_cv=S.pstdev(deg)/(3*m/n),sign_balance=sum(abs(pos[i]-neg[i]) for i in graph)/(3*m),repeated_pairs=overlap/m,opposed_overlap=opposed/max(overlap,1),graph_density=edges/max(n*(n-1),1),degeneracy=degen,max_degree=max(deg),pair_mass_concentration=max((v*v for k,v in w.items() if len(k)==2),default=0)/max(mass[1],1))
    return f,mass

def random_formula(n,m,r):return [[v*r.choice((-1,1)) for v in r.sample(range(1,n+1),3)] for _ in range(m)]

def selftest(seed=SEED,trials=120):
    r=random.Random(seed)
    for _ in range(trials):
        n=r.randint(3,8);cs=random_formula(n,r.randint(1,30),r);f,mass=geometry(cs,n)
        es=[sum(not any(x[abs(l)-1]==int(l>0) for l in c) for c in cs) for x in I.product((0,1),repeat=n)];q=len(es)
        assert 64*(q*sum(v*v for v in es)-sum(es)**2)==q*q*sum(mass)
        acc=7*len(cs)
        for c,d in I.combinations(cs,2):
            x=set(c);y=set(d);k=len(set(map(abs,c))&set(map(abs,d)));acc+=2*((2**k if not any(-l in y for l in x) else 0)-1)
        assert acc==sum(mass)
        perm=r.sample(range(1,n+1),n);flips=[r.choice((-1,1)) for _ in range(n)]
        alt=[[(1 if l>0 else -1)*flips[abs(l)-1]*perm[abs(l)-1] for l in c] for c in cs];r.shuffle(alt);f2,m2=geometry(alt,n)
        assert mass==m2 and all(abs(f[k]-f2[k])<1e-12 for k in f)
    return dict(exact_variance=trials,overlap_identity=trials,gauge_and_permutation=trials)

def twins(seed=SEED):
    """Refute unsigned-incidence-only SAT prediction with signed twins."""
    r=random.Random(seed^0x6781);n=7;m=32
    for _ in range(12):
        supports=[r.sample(range(1,n+1),3) for _ in range(m)];found={}
        for _ in range(200):
            cs=[[v*r.choice((-1,1)) for v in s] for s in supports];ev=arena.cdcl(cs,n);v=ev['verdict']
            if v not in found:
                assert hardy.check(cs,n,ev);gi=core.gi_check(cs,n,100000);assert gi['verdict']==v
                found[v]=dict(cs=cs,n=n,hardy_evidence=ev,gi_report=gi,features=geometry(cs,n)[0])
            if len(found)==2:
                assert [[abs(l) for l in c] for c in found['SAT']['cs']]==[[abs(l) for l in c] for c in found['UNSAT']['cs']]
                return dict(claim='Unsigned incidence alone determines SAT',status='REFUTED',supports=supports,witnesses=found)
    return dict(status='UNRESOLVED')

def groups(rows):
    out=C.defaultdict(list)
    for r in rows:out[r['n'],r['m']].append(r)
    return out

def auc(rows,f,target,direction):
    wins=0.;pairs=0;strata=0
    for rr in groups(rows).values():
        a=[direction*r['features'][f] for r in rr if r['outcomes'][target]['status'] in GOOD];b=[direction*r['features'][f] for r in rr if r['outcomes'][target]['status'] not in GOOD]
        if a and b:
            strata+=1;pairs+=len(a)*len(b);wins+=sum((x>y)+.5*(x==y) for x in a for y in b)
    return dict(auc=wins/pairs if pairs else None,pairs=pairs,strata=strata)

def propose(rows,target):
    cand=[dict(feature=f,direction=d,**auc(rows,f,target,d)) for f in FEATURES for d in (1,-1)];valid=[c for c in cand if c['auc'] is not None]
    return dict(target=target,selected=max(valid,key=lambda x:(x['auc'],x['pairs'],x['feature'],x['direction'])) if valid else None,candidates=cand)

def challenge(rows,hypothesis,seed,permutations):
    h=hypothesis['selected'];target=hypothesis['target']
    if h is None:return dict(status='UNRESOLVED',reason='no mixed training strata')
    f=h['feature'];d=h['direction'];obs=auc(rows,f,target,d)
    if obs['auc'] is None:return dict(status='UNRESOLVED',**obs)
    rng=random.Random(seed);exceed=0;gr=groups(rows)
    for _ in range(permutations):
        shuffled=[]
        for rr in gr.values():
            labels=[x['outcomes'][target] for x in rr];rng.shuffle(labels)
            shuffled.extend({**x,'outcomes':{**x['outcomes'],target:y}} for x,y in zip(rr,labels))
        exceed+=auc(shuffled,f,target,d)['auc']>=obs['auc']-1e-14
    p=(1+exceed)/(1+permutations)
    return dict(status='SUPPORTED_ON_HOLDOUT' if p<=.05 and obs['auc']>.5 else 'NOT_CONFIRMED',**obs,p=p,permutations=permutations)

def fit_policy(rows):
    def wins(e,rr):return sum(x['outcomes'][e]['status'] in GOOD for x in rr)
    def best(rr):return max(ENGINES,key=lambda e:(wins(e,rr),-ENGINES.index(e)))
    default=best(rows);p=dict(feature=None,left=default,right=default,threshold=None,train_wins=wins(default,rows),default=default)
    for f in FEATURES:
        vals=sorted({r['features'][f] for r in rows})
        for x,y in zip(vals,vals[1:]):
            t=(x+y)/2;a=[r for r in rows if r['features'][f]<=t];b=[r for r in rows if r['features'][f]>t]
            if min(len(a),len(b))<max(5,len(rows)//10):continue
            e,g=best(a),best(b);score=wins(e,a)+wins(g,b)
            if score>p['train_wins']:p=dict(feature=f,left=e,right=g,threshold=t,train_wins=score,default=default)
    return p

def evaluate_policy(rows,p):
    a=[];b=[]
    for r in rows:
        e=p['left'] if p['feature'] is None or r['features'][p['feature']]<=p['threshold'] else p['right'];a.append(r['outcomes'][e]['status'] in GOOD);b.append(r['outcomes'][p['default']]['status'] in GOOD)
    return dict(selector=sum(a),fixed_training_winner=sum(b),oracle=sum(any(r['outcomes'][e]['status'] in GOOD for e in ENGINES) for r in rows),n=len(rows),gains=sum(x and not y for x,y in zip(a,b)),losses=sum(y and not x for x,y in zip(a,b)))

def prior_audit(path):
    rows=[json.loads(s) for s in (path/'trials.jsonl').read_text().splitlines() if s.strip()];seen=set()
    for r in rows:
        name=f"{r['phase']}-{r['case']}.input.json";key=(name,r['input_sha256'])
        if key not in seen:
            if hashlib.sha256((path/name).read_bytes()).hexdigest()!=key[1]:raise ValueError('prior archive hash mismatch')
            seen.add(key)
    return dict(rows=len(rows),distinct_input_files=len(seen),checked=sum(r['status'] in GOOD for r in rows),scope='historical context only; excluded from model fit and holdout')

def run_split(ctx,out,phase,seed,repeats,budget,mem):
    rng=random.Random(seed);rows=[];tmp=out/'worker.tmp';seen=set()
    for n in SIZES:
        for ratio in RATIOS:
            m=round(n*ratio)
            for rep in range(repeats):
                cs=random_formula(n,m,rng);cid=f'{phase}-{n}-{m}-{rep:02d}';c=dict(name=cid,n=n,cs=cs,expected=None);digest=sha({'n':n,'cs':cs});assert digest not in seen;seen.add(digest)
                f,mass=geometry(cs,n);row=dict(id=cid,n=n,m=m,input_sha256=digest,features=f,mass64=mass,outcomes={});write(out/(cid+'.input.json'),c);order=list(ENGINES);rng.shuffle(order)
                for e in order:
                    v=arena.trial(ctx,e,c,budget,mem,tmp);ev=v.pop('record',None)
                    if ev is not None:
                        name=cid+'.'+e+'.proof.json';write(out/name,ev);v.update(evidence_file=name,evidence_sha256=sha(ev))
                    row['outcomes'][e]=v
                if len({v['status'] for v in row['outcomes'].values() if v['status'] in GOOD})>1:raise RuntimeError('cross-engine disagreement')
                if any(v['status'] in ('MISMATCH','UNVERIFIED','ERROR') for v in row['outcomes'].values()):raise RuntimeError(str(row))
                rows.append(row)
                with (out/(phase+'.jsonl')).open('a') as fp:fp.write(encode(row)+'\n')
            print(f'{phase} n={n} m={m}: {len(rows)} cases',flush=True)
    tmp.unlink(missing_ok=True);return rows

def replay(out):
    counts=C.Counter()
    for phase in ('train','holdout'):
        for line in (out/(phase+'.jsonl')).read_text().splitlines():
            r=json.loads(line);c=json.loads((out/(r['id']+'.input.json')).read_text());cs,n=c['cs'],c['n'];assert sha({'n':n,'cs':cs})==r['input_sha256'];f,mass=geometry(cs,n);assert f==r['features'] and mass==r['mass64'];counts['inputs']+=1
            for e,v in r['outcomes'].items():
                if v['status'] not in GOOD:continue
                ev=json.loads((out/v['evidence_file']).read_text());assert sha(ev)==v['evidence_sha256']
                if v['status']=='SAT':assert arena.old.model_ok(cs,n,ev['model']);counts['models']+=1
                elif v['verification']=='portable-rup-v1':assert hardy.check(cs,n,ev);counts['rup']+=1
                elif v['verification']=='native-replay':assert core.verify(cs,n,ev);counts['native']+=1
                else:raise ValueError('unexpected certificate type')
    return dict(counts)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='discovery_evidence');p.add_argument('--seed',type=int,default=SEED);p.add_argument('--repeats',type=int,default=6);p.add_argument('--budget',type=float,default=.15);p.add_argument('--memory-mb',type=int,default=512);p.add_argument('--permutations',type=int,default=1999);p.add_argument('--prior',type=Path);p.add_argument('--replay',type=Path);p.add_argument('--selftest',action='store_true');a=p.parse_args()
    if a.replay:print(json.dumps(replay(a.replay),indent=2));return
    if a.selftest:print(json.dumps(dict(selftest=selftest(a.seed),twins=twins(a.seed)),indent=2));return
    if a.repeats<2 or a.budget<=0 or not math.isfinite(a.budget) or a.permutations<19 or a.memory_mb<0:p.error('invalid settings')
    out=Path(a.out);out.mkdir(parents=True,exist_ok=False)
    for e in ENGINES:
        if e in core.SOLVERS:core.engine(e)
    ctx=mp.get_context('fork' if 'fork' in mp.get_all_start_methods() else 'spawn');tests=selftest(a.seed);twin=twins(a.seed);write(out/'structural_twins.json',twin)
    manifest=dict(seed=a.seed,train_seed=a.seed^0xD15C0,holdout_seed=a.seed^0xED123,engines=ENGINES,budget=a.budget,memory_mb=a.memory_mb,sizes=SIZES,ratios=RATIOS,repeats=a.repeats,permutations=a.permutations,primary_target='omega-v3',platform=sys.platform,python=sys.version,start_method=ctx.get_start_method(),source_sha256={Path(mod.__file__).name:hashlib.sha256(Path(mod.__file__).read_bytes()).hexdigest() for mod in (arena,arena.old,core,hardy,sys.modules[__name__])})
    write(out/'manifest.json',manifest);prior=prior_audit(a.prior) if a.prior else None
    train=run_split(ctx,out,'train',manifest['train_seed'],a.repeats,a.budget,a.memory_mb);hypothesis=propose(train,manifest['primary_target']);policy=fit_policy(train);frozen=dict(hypothesis=hypothesis,policy=policy,training_hash=sha(train));write(out/'frozen_hypothesis.json',frozen);freeze=sha(frozen);print('FROZEN BEFORE HOLDOUT:',encode(hypothesis['selected']),flush=True)
    holdout=run_split(ctx,out,'holdout',manifest['holdout_seed'],a.repeats,a.budget,a.memory_mb);assert not ({r['input_sha256'] for r in train}&{r['input_sha256'] for r in holdout});assert sha(json.loads((out/'frozen_hypothesis.json').read_text()))==freeze
    result=challenge(holdout,hypothesis,a.seed^0xFEED,a.permutations);selection=evaluate_policy(holdout,policy);replayed=replay(out)
    counts={phase:{e:dict(C.Counter(r['outcomes'][e]['status'] for r in rr)) for e in ENGINES} for phase,rr in [('train',train),('holdout',holdout)]}
    summary=dict(selftest=tests,twins=twin['status'],prior=prior,training_cases=len(train),holdout_cases=len(holdout),trials=(len(train)+len(holdout))*len(ENGINES),frozen_sha256=freeze,selected=hypothesis['selected'],holdout_test=result,policy=policy,policy_holdout=selection,counts=counts,replayed=replayed)
    write(out/'summary.json',summary);text='CORNFIELDLABS DISCOVERY | THE HYPOTHESIS LABORATORY\n'+json.dumps(summary,indent=2)+'\n\nScope: finite random 3-CNF experiments, not a complexity theorem.\nPrimary endpoint: checked completion within a wall-clock budget, not SAT truth.\nNative replay is distinct from portable evidence. Selection is simulated from matched trials.\n';(out/'discovery_results.txt').write_text(text);print(text)

if __name__=='__main__':main()
