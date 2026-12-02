#!/usr/bin/env python3
"""CornfieldLabs Frontier | The Computational Weather Map.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Place beside Cage Match X, Discovery and their existing dependencies.
Random clause walks, frozen hypotheses, bounded paired comparisons and replay.
"""
import argparse, collections as C, hashlib, itertools as I, json, math
import multiprocessing as mp, random, statistics as S, sys, time
from pathlib import Path
import CornfieldLabs_CageMatch_X as arena
import CornfieldLabs_Discovery as disc
import CornfieldLabs as core
import CornfieldLabs_Hardy as hardy

ENGINES=tuple(arena.BASE)
GOOD={'SAT','UNSAT'}
SIZES=(40,50,60,70)
DENSITIES=(3.8,4.26,4.7)
FEATURES=(*disc.FEATURES,'fill_width','fill_edges','sample_min','sample_sd')
SEED=20261202

def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def sha(x):return hashlib.sha256(encode(x).encode()).hexdigest()
def write(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n')
def require(ok,msg):
    if not ok:raise RuntimeError(msg)

def walks(seed,count,steps):
    """Independent uniform roots, then replace 10% of clauses per step.
    Marginals are uniform random 3-CNF with replacement; steps are correlated.
    """
    r=random.Random(seed)
    for n in SIZES:
        for ratio in DENSITIES:
            m=round(n*ratio)
            for w in range(count):
                cs=disc.random_formula(n,m,r)
                for s in range(steps):
                    if s:
                        for j in r.sample(range(m),max(1,round(m*.1))):cs[j]=disc.random_formula(n,1,r)[0]
                    yield n,m,w,s,[c[:] for c in cs]

def radar(cs,n):
    """Exact degree-wise Walsh mass, min-fill graph proxy, sampled energy.
    Neither structural width nor sampled energy is a decision certificate.
    """
    f,mass=disc.geometry(cs,n);g=[set() for _ in range(n)]
    for c in cs:
        for x,y in I.combinations([abs(l)-1 for l in c],2):g[x].add(y);g[y].add(x)
    live=set(range(n));width=fill=0
    while live:
        def key(v):return sum(y not in g[x] for x,y in I.combinations(g[v],2)),len(g[v]),v
        v=min(live,key=key);a=list(g[v]);width=max(width,len(a))
        for x,y in I.combinations(a,2):
            if y not in g[x]:g[x].add(y);g[y].add(x);fill+=1
        for x in a:g[x].remove(v)
        live.remove(v)
    r=random.Random(8273);es=[]
    for _ in range(24):
        x=[r.randrange(2) for _ in range(n)];es.append(sum(not any(x[abs(l)-1]==int(l>0) for l in c) for c in cs))
    f.update(fill_width=width,fill_edges=fill,sample_min=min(es)/len(cs),sample_sd=S.pstdev(es)/len(cs));return f,mass

def probe(cs,n):
    """Separately metered Omega-style projection; not the Omega Law itself."""
    t=time.perf_counter();r=core.engine('omega-v3').solve(cs,n,max_nodes=2000,max_work=10000)
    return dict(**{k:r.get(k) for k in ('verdict','work','allocated_nodes','peak_live_nodes','cache_hits')},eliminated=len(r.get('elimination',[])),seconds=time.perf_counter()-t)

def fit(rows):
    def count(rr,e):return sum(x['outcomes'][e]['status'] in GOOD for x in rr)
    def best(rr):return max(ENGINES,key=lambda e:(count(rr,e),-ENGINES.index(e)))
    e=best(rows);p=dict(feature=None,threshold=None,left=e,right=e,default=e,wins=count(rows,e))
    for f in FEATURES:
        vs=sorted({r['features'][f] for r in rows})
        for a,b in zip(vs,vs[1:]):
            t=(a+b)/2;lo=[r for r in rows if r['features'][f]<=t];hi=[r for r in rows if r['features'][f]>t]
            if min(len(lo),len(hi))<max(8,len(rows)//8):continue
            x,y=best(lo),best(hi);score=count(lo,x)+count(hi,y)
            if score>p['wins']:p=dict(feature=f,threshold=t,left=x,right=y,default=e,wins=score)
    return p

def choose(p,f):return p['left'] if p['feature'] is None or f[p['feature']]<=p['threshold'] else p['right']

def auc(rows,f,d,target,labels=None):
    wins=0.;pairs=0
    for rr in disc.groups(rows).values():
        a=[];b=[]
        for r in rr:
            ok=r['outcomes'][target]['status'] in GOOD if labels is None else labels[r['id']]
            (a if ok else b).append(d*r['features'][f])
        pairs+=len(a)*len(b);wins+=sum((x>y)+.5*(x==y) for x in a for y in b)
    return wins/pairs if pairs else None,pairs

def propose(rows):
    # Pre-holdout training-only endpoint selection: largest number of
    # mixed outcome pairs, then strongest feature. No holdout access.
    target=max(ENGINES,key=lambda e:auc(rows,FEATURES[0],1,e)[1])
    candidates=[]
    for f in FEATURES:
        for d in (-1,1):
            a,p=auc(rows,f,d,target)
            if a is not None:candidates.append(dict(target=target,feature=f,direction=d,auc=a,pairs=p))
    return max(candidates,key=lambda h:(h['auc'],h['pairs'],h['feature'])) if candidates else None

def challenge(rows,h,seed,reps):
    if h is None:return dict(status='NO_MIXED_TRAINING_STRATA')
    f,d,target=h['feature'],h['direction'],h['target'];a,p=auc(rows,f,d,target)
    if a is None:return dict(status='NO_MIXED_HOLDOUT_STRATA')
    blocks=[]
    for rr in disc.groups(rows).values():
        by=C.defaultdict(list)
        for r in rr:by[r['walk']].append(r)
        blocks.append([sorted(v,key=lambda r:r['step']) for v in by.values()])
    rng=random.Random(seed);exceed=0
    for _ in range(reps):
        labels={}
        for block in blocks:
            perm=block[:];rng.shuffle(perm)
            for a0,b0 in zip(block,perm):
                for x,y in zip(a0,b0):labels[x['id']]=y['outcomes'][target]['status'] in GOOD
        test,_=auc(rows,f,d,target,labels);exceed+=test>=a-1e-12
    pv=(1+exceed)/(1+reps)
    return dict(status='SUPPORTED_ON_HOLDOUT' if pv<=.05 and a>.5 else 'NOT_CONFIRMED',auc=a,pairs=p,p=pv,permutations=reps,unit='whole walk within size/density')

def save(out,cid,e,r):
    ev=r.pop('record',None)
    if ev is not None:
        name=f'{cid}.{e}.proof.json';write(out/name,ev);r.update(evidence_file=name,evidence_sha256=sha(ev))
    return r

def run_split(ctx,out,phase,seed,a,policy=None):
    ledger=out/(phase+'.jsonl');rows=read_rows(out,phase) if ledger.exists() else [];prior={r['id']:r for r in rows};tmp=out/'worker.tmp';rng=random.Random(seed^321);new=0
    for n,m,w,s,cs in walks(seed,a.walks,a.steps):
        cid=f'{phase}-{n}-{m}-{w:02d}-{s:02d}';c=dict(name=cid,n=n,cs=cs,expected=None)
        order=list(ENGINES);rng.shuffle(order)
        if cid in prior:
            require(sha(c)==prior[cid]['input_sha256'],'resume input mismatch');continue
        if a.max_new and new>=a.max_new:raise InterruptedError('checkpoint reached; resume with --resume')
        write(out/(cid+'.input.json'),c)
        t=time.perf_counter();f,mass=radar(cs,n);radar_s=time.perf_counter()-t
        row=dict(id=cid,n=n,m=m,walk=w,step=s,input_sha256=sha(c),features=f,mass64=mass,radar_s=radar_s,outcomes={})
        for e in order:row['outcomes'][e]=save(out,cid,e,arena.trial(ctx,e,c,a.budget,a.memory_mb,tmp))
        row['omega_probe']=probe(cs,n)
        if policy is not None:
            e=choose(policy,f);row['chosen_engine']=e
            # Actual rerun: pay measured radar overhead from the same budget.
            charged=radar_s if policy['feature'] is not None else 0.
            left=a.budget-charged
            r=arena.trial(ctx,e,c,left,a.memory_mb,tmp) if left>0 else dict(status='TIMEOUT',wall_s=0.)
            r['wall_s']+=charged;row['selector']=save(out,cid,'selector',r)
        entries=[*row['outcomes'].values()]+([row['selector']] if 'selector' in row else [])
        require(len({v['status'] for v in entries if v['status'] in GOOD})<=1,'cross-engine disagreement '+cid)
        require(not any(v['status'] in ('ERROR','UNVERIFIED','MISMATCH') for v in entries),'worker failure '+encode(row))
        rows.append(row);new+=1
        with (out/(phase+'.jsonl')).open('a') as fp:fp.write(encode(row)+'\n')
        if len(rows)%12==0:print(phase,len(rows),flush=True)
    tmp.unlink(missing_ok=True);return rows

def read_rows(out,phase):return [json.loads(s) for s in (out/(phase+'.jsonl')).read_text().splitlines() if s]

def replay(out):
    counts=C.Counter()
    for phase in ('train','holdout'):
        for row in read_rows(out,phase):
            c=json.loads((out/(row['id']+'.input.json')).read_text());cs,n=c['cs'],c['n'];require(sha(c)==row['input_sha256'],'input hash')
            f,mass=radar(cs,n);require(f==row['features'] and mass==row['mass64'],'radar mismatch');counts['inputs']+=1
            entries=list(row['outcomes'].values())+([row['selector']] if 'selector' in row else [])
            for r in entries:
                if r['status'] not in GOOD:continue
                ev=json.loads((out/r['evidence_file']).read_text());require(sha(ev)==r['evidence_sha256'],'evidence hash');require(ev['verdict']==r['status'],'verdict mismatch')
                if r['status']=='SAT':ok=hardy.check(cs,n,dict(verdict='SAT',model=ev.get('evidence',ev)['model']));kind='models'
                elif r['verification']=='native-replay':ok=core.verify(cs,n,ev);kind='native'
                elif ev.get('version')==arena.hp.VERSION:ok=arena.hp.verify(cs,n,ev)['verified'];kind='portable'
                else:ok=hardy.check(cs,n,ev);kind='portable'
                require(ok,'replay failure '+r['evidence_file']);counts[kind]+=1
    return dict(counts)

def gi_controls(seed):
    rng=random.Random(seed);counts=C.Counter()
    for i in range(20):
        n=7;cs=disc.random_formula(n,30+i%8,rng)
        truth=any(all(any(x[abs(l)-1]==int(l>0) for l in c) for c in cs) for x in I.product((0,1),repeat=n))
        r=core.gi_check(cs,n,100000);require(r['verdict']==('SAT' if truth else 'UNSAT'),'GI oracle disagreement');counts[r['verdict']]+=1
    return dict(counts)

def maps(rows):
    out=[]
    for (n,m),rr in sorted(disc.groups(rows).items()):
        for e in ENGINES:
            vs=[r['outcomes'][e] for r in rr];ok=[v for v in vs if v['status'] in GOOD]
            out.append(dict(n=n,m=m,ratio=m/n,engine=e,total=len(vs),completed=len(ok),mortality=1-len(ok)/len(vs),statuses=dict(C.Counter(v['status'] for v in vs)),median_completed_wall_s=S.median(v['wall_s'] for v in ok) if ok else None))
    return out

def weather(rows):
    lines=['HOLDOUT WEATHER MAP | checked completions / cases','n   m     '+ ' '.join(f'{e:>15}' for e in ENGINES)]
    for (n,m),rr in sorted(disc.groups(rows).items()):lines.append(f'{n:2} {m:3}   '+' '.join(f"{sum(r['outcomes'][e]['status'] in GOOD for r in rr):2}/{len(rr):<2}".rjust(15) for e in ENGINES))
    return '\n'.join(lines)


def fast_feature(cs,n,f):
    """Avoid building an entire weather map to make a single decision."""
    if f is None:return None
    if f=='repeated_pairs':
        counts=C.Counter(tuple(sorted((abs(x),abs(y)))) for c in cs for x,y in I.combinations(c,2))
        return sum(v*(v-1)//2 for v in counts.values())/len(cs)
    return radar(cs,n)[0][f]

def refined_replay(out,base):
    nchecks=C.Counter()
    for line in (out/'refinement.jsonl').read_text().splitlines():
        r=json.loads(line);c=json.loads((out/(r['id']+'.input.json')).read_text());require(sha(c)==r['input_sha256'],'refinement input hash')
        nchecks['inputs']+=1
        for v in r['outcomes'].values():
            if v['status'] not in GOOD:continue
            ev=json.loads((out/v['evidence_file']).read_text());require(sha(ev)==v['evidence_sha256'] and ev['verdict']==v['status'],'refinement evidence hash/verdict')
            if v['status']=='SAT':ok=hardy.check(c['cs'],c['n'],dict(verdict='SAT',model=ev.get('evidence',ev)['model']));k='models'
            elif v['verification']=='native-replay':ok=core.verify(c['cs'],c['n'],ev);k='native'
            elif ev.get('version')==arena.hp.VERSION:ok=arena.hp.verify(c['cs'],c['n'],ev)['verified'];k='portable'
            else:ok=hardy.check(c['cs'],c['n'],ev);k='portable'
            require(ok,'refinement replay failed');nchecks[k]+=1
    return dict(nchecks)

def refine(base,out,escalation_budget):
    """Post-hoc engineering correction, tested on a third, unseen split.
    Keep the original frozen policy and primary result unchanged.
    """
    out.mkdir(parents=True,exist_ok=False);m=json.loads((base/'manifest.json').read_text());frozen=json.loads((base/'frozen.json').read_text());p=frozen['policy'];feature=p['feature'];budget=m['budget'];mem=m['memory_mb'];seed=m['seed']^0xAB771
    train=read_rows(base,'train');hold=read_rows(base,'holdout');require(sha(train)==frozen['training_sha256'],'training ledger changed')
    seen=set();matches=0
    for r in train+hold:
        c=json.loads((base/(r['id']+'.input.json')).read_text());require(sha(c)==r['input_sha256'],'old input hash');seen.add(sha(c['cs']))
        if feature is not None:require(fast_feature(c['cs'],c['n'],feature)==r['features'][feature],'fast feature mismatch')
        matches+=1
    for e in ENGINES:
        if e in core.SOLVERS:core.engine(e)
    ctx=mp.get_context('fork' if 'fork' in mp.get_all_start_methods() else 'spawn');tmp=out/'worker.tmp';rows=[];rng=random.Random(seed)
    write(out/'refinement_manifest.json',dict(frozen_sha256=sha(frozen),seed=seed,walks=2,steps=2,budget=budget,escalation_budget=escalation_budget,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),memory_mb=mem,scope='post-hoc cost correction, fresh independent walks; targeted escalation uses original holdout failures'))
    def persist(r):
        vals=[v['status'] for v in r['outcomes'].values()];require(not any(v in ('ERROR','UNVERIFIED','MISMATCH') for v in vals),'refinement error');require(len(set(vals)&GOOD)<=1,'refinement disagreement');rows.append(r)
        with (out/'refinement.jsonl').open('a') as fp:fp.write(encode(r)+'\n')
    for n,k,w,s,cs in walks(seed,2,2):
        require(sha(cs) not in seen,'third split overlaps earlier split');seen.add(sha(cs))
        cid=f'fresh-{n}-{k}-{w}-{s}';c=dict(name=cid,n=n,cs=cs,expected=None);write(out/(cid+'.input.json'),c)
        t=time.perf_counter();value=fast_feature(cs,n,feature);e=p['left'] if feature is None or value<=p['threshold'] else p['right'];cost=time.perf_counter()-t
        r=dict(id=cid,phase='fresh',n=n,m=k,input_sha256=sha(c),chosen_engine=e,feature_seconds=cost,outcomes={})
        routes=[('fast-selector',e,budget-cost),('fixed-reference',p['default'],budget)];rng.shuffle(routes)
        for name,engine,left in routes:
            v=arena.trial(ctx,engine,c,left,mem,tmp) if left>0 else dict(status='TIMEOUT',wall_s=0.)
            if name=='fast-selector':v['wall_s']+=cost
            r['outcomes'][name]=save(out,cid,name,v)
        persist(r)
    unresolved=[r for r in hold if not any(v['status'] in GOOD for v in r['outcomes'].values())]
    for old in unresolved:
        c=json.loads((base/(old['id']+'.input.json')).read_text());cid='escalate-'+old['id'];write(out/(cid+'.input.json'),c);r=dict(id=cid,phase='escalate',n=c['n'],m=len(c['cs']),input_sha256=sha(c),outcomes={})
        for e in ('architecture-v2','cdcl-rup','dpll-rup'):r['outcomes'][e]=save(out,cid,e,arena.trial(ctx,e,c,escalation_budget,mem,tmp))
        persist(r)
    tmp.unlink(missing_ok=True);fresh=[r for r in rows if r['phase']=='fresh'];esc=[r for r in rows if r['phase']=='escalate']
    result=dict(feature=feature,exact_feature_matches=matches,fresh_cases=len(fresh),fresh_trials=2*len(fresh),feature_median_seconds=S.median(r['feature_seconds'] for r in fresh),fresh_status={e:dict(C.Counter(r['outcomes'][e]['status'] for r in fresh)) for e in ('fast-selector','fixed-reference')},fresh_gains=sum(r['outcomes']['fast-selector']['status'] in GOOD and r['outcomes']['fixed-reference']['status'] not in GOOD for r in fresh),fresh_losses=sum(r['outcomes']['fixed-reference']['status'] in GOOD and r['outcomes']['fast-selector']['status'] not in GOOD for r in fresh),escalation_cases=len(esc),escalation_trials=3*len(esc),escalation_status={e:dict(C.Counter(r['outcomes'][e]['status'] for r in esc)) for e in ('architecture-v2','cdcl-rup','dpll-rup')},escalation_resolved=sum(any(v['status'] in GOOD for v in r['outcomes'].values()) for r in esc),replayed=refined_replay(out,base))
    write(out/'refinement_summary.json',result);print(json.dumps(result,indent=2))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='frontier_evidence');p.add_argument('--seed',type=int,default=SEED);p.add_argument('--walks',type=int,default=2);p.add_argument('--steps',type=int,default=2);p.add_argument('--full',action='store_true');p.add_argument('--budget',type=float,default=.05);p.add_argument('--memory-mb',type=int,default=512);p.add_argument('--permutations',type=int,default=999);p.add_argument('--replay',type=Path);p.add_argument('--selftest',action='store_true');p.add_argument('--refine',type=Path,help='run separate cost-correction and targeted escalation');p.add_argument('--escalation-budget',type=float,default=.25);p.add_argument('--refinement-replay',type=Path);p.add_argument('--resume',action='store_true');p.add_argument('--max-new',type=int,default=0,help='checkpoint after this many new rows per phase');a=p.parse_args()
    if a.refinement_replay:print(json.dumps(refined_replay(a.refinement_replay,None),indent=2));return
    if a.refine:
        if not math.isfinite(a.escalation_budget) or a.escalation_budget<=0:p.error('invalid escalation budget')
        refine(a.refine,Path(a.out),a.escalation_budget);return
    if a.replay:print(json.dumps(replay(a.replay),indent=2));return
    if a.selftest:print(json.dumps(dict(geometry=disc.selftest(a.seed,120),gi=gi_controls(a.seed)),indent=2));return
    if a.full:a.walks=5;a.steps=2
    if a.walks<2 or a.steps<2 or not math.isfinite(a.budget) or a.budget<=0 or a.memory_mb<0 or a.permutations<19:p.error('invalid settings')
    out=Path(a.out);out.mkdir(parents=True,exist_ok=a.resume)
    for e in ENGINES:
        if e in core.SOLVERS:core.engine(e)
    core.engine('agent-gi11');ctx=mp.get_context('fork' if 'fork' in mp.get_all_start_methods() else 'spawn')
    tests=disc.selftest(a.seed,120);gi=gi_controls(a.seed)
    manifest=dict(seed=a.seed,train_seed=a.seed^0xB12,holdout_seed=a.seed^0xA793,walks=a.walks,steps=a.steps,budget=a.budget,memory_mb=a.memory_mb,engines=ENGINES,python=sys.version,platform=sys.platform,start_method=ctx.get_start_method(),source_sha256={Path(mod.__file__).name:hashlib.sha256(Path(mod.__file__).read_bytes()).hexdigest() for mod in (sys.modules[__name__],arena,arena.old,disc,core,hardy,arena.pb,arena.cx,arena.hp,arena.structural,arena.portable_module)})
    if a.resume:
        old=json.loads((out/'manifest.json').read_text())
        for k in ('seed','train_seed','holdout_seed','walks','steps','budget','memory_mb','engines'):
            require(encode(old[k])==encode(manifest[k]),'resume configuration mismatch '+k)
        require(all(old['source_sha256'].get(k)==v for k,v in manifest['source_sha256'].items() if k!='CornfieldLabs_Frontier.py'),'dependency changed')
        if old['source_sha256']!=manifest['source_sha256']:
            write(out/'resume_source_change.json',dict(original=old['source_sha256'],current=manifest['source_sha256'],note='Checkpoint support, training-only endpoint selection, and selector overhead accounting added before holdout. Solver worker and input generator unchanged.'))
    else:write(out/'manifest.json',manifest)
    try:
        train=run_split(ctx,out,'train',manifest['train_seed'],a);h=propose(train);policy=fit(train);frozen=dict(hypothesis=h,policy=policy,training_sha256=sha(train));pin=sha(frozen)
        if (out/'frozen.json').exists():require(sha(json.loads((out/'frozen.json').read_text()))==pin,'frozen hypothesis changed')
        else:write(out/'frozen.json',frozen)
        print('FROZEN',encode(frozen),flush=True)
        hold=run_split(ctx,out,'holdout',manifest['holdout_seed'],a,policy);require(sha(json.loads((out/'frozen.json').read_text()))==pin,'frozen hypothesis changed')
    except InterruptedError as exc:
        print(str(exc));return
    require(not ({sha(json.loads((out/(r['id']+'.input.json')).read_text())['cs']) for r in train}&{sha(json.loads((out/(r['id']+'.input.json')).read_text())['cs']) for r in hold}),'overlap')
    test=challenge(hold,h,a.seed^0xFF12,a.permutations);replayed=replay(out)
    status={phase:{e:dict(C.Counter(r['outcomes'][e]['status'] for r in rr)) for e in ENGINES} for phase,rr in [('train',train),('holdout',hold)]}
    frontier=[dict(id=r['id'],n=r['n'],m=r['m'],input_sha256=r['input_sha256']) for r in hold if not any(v['status'] in GOOD for v in r['outcomes'].values())];write(out/'unresolved.json',frontier)
    sel=dict(actual_rerun=dict(C.Counter(r['selector']['status'] for r in hold)),matched_simulation=sum(r['outcomes'][r['chosen_engine']]['status'] in GOOD for r in hold),fixed_training_winner=sum(r['outcomes'][policy['default']]['status'] in GOOD for r in hold),oracle=sum(any(v['status'] in GOOD for v in r['outcomes'].values()) for r in hold),chosen=dict(C.Counter(r['chosen_engine'] for r in hold)))
    summary=dict(training_cases=len(train),holdout_cases=len(hold),paired_trials=(len(train)+len(hold))*len(ENGINES),selector_trials=len(hold),status=status,selector=sel,unresolved=len(frontier),hypothesis=h,challenge=test,policy=policy,frozen_sha256=pin,replayed=replayed,geometry_tests=tests,gi_controls=gi,probe_status=dict(C.Counter(r['omega_probe']['verdict'] for r in train+hold)),probe_median_work=S.median(r['omega_probe']['work'] for r in train+hold))
    write(out/'summary.json',summary);write(out/'weather_map.json',maps(hold));text='CORNFIELDLABS FRONTIER | THE COMPUTATIONAL WEATHER MAP\n'+weather(hold)+'\n\n'+json.dumps(summary,indent=2)+'\n\nScope: bounded paired experiments. Native replay is distinct from portable verification. Timeout is not a mathematical verdict. Walk steps are correlated. No universal complexity claim.\n';(out/'frontier_results.txt').write_text(text);print(text)

if __name__=='__main__':main()
