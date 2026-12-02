"""Fresh integration experiments for the published local CornfieldLabs files."""
import sys, tempfile, itertools, json, random, time
from pathlib import Path
# Pass the directory containing the four original project files.
sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else str(Path(__file__).resolve().parent))
import CornfieldLabs as core
import CornfieldLabs_Orchestra as o
import CornfieldLabs_Cultivator as c
import cornfieldlabs_proof_checker as ck

def main():
    result={'source_hashes':c.source_manifest(),'experiments':{}}
    out=result['experiments']
    # Every component has the same local constraints, with distinct variable labels.
    n=180; cs=[]
    for a in range(1,n+1,3):
        b,d=a+1,a+2
        cs += [[a,b],[-a,d],[-b,-d]]
    with tempfile.TemporaryDirectory() as tmp:
        r=c.cultivate(cs,n,policy='none',archive=tmp,external=(),seconds=10)
        s=c.cultivate(cs,n,policy='none',archive=tmp,seconds=10)
        assert r['verdict']==s['verdict']=='SAT' and ck.check(cs,n,r['evidence']) and ck.check(cs,n,s['evidence'])
        assert o.replay_orchestra(ck.clean(cs,n),n,r['orchestra']) and s['source']=='archive'
        out['repeated_components']=dict(n=n,clauses=len(cs),components=n//3,verdict=r['verdict'],verified=True,ledger_replay=True,raw_order_replay=o.replay_orchestra(cs,n,r['orchestra']),within_run_cache_hits=r['orchestra']['cache_hits'],worker_attempts=len(r['orchestra']['attempts']),routes=r['orchestra']['attempts'],first_seconds=r['seconds'],second_seconds=s['seconds'],second_source=s['source'],model=r['evidence']['model'],clauses_data=cs)
    # A forced gate relation plus an impossible core, with no initial empty clause.
    unsat=[[4]]+[[-4]+[v if b else -v for v,b in zip(range(1,4),bits)] for bits in itertools.product((0,1),repeat=3)]
    r=c.cultivate(unsat,4,policy='short',routes=[])
    assert r['verdict']=='UNSAT' and ck.check(unsat,4,r['evidence']) and o.replay_orchestra(ck.clean(unsat,4),4,r['orchestra'])
    tamper=dict(r['evidence'],proof=[[]]); assert not ck.check(unsat,4,tamper)
    out['portable_proof']=dict(clauses=unsat,verdict=r['verdict'],proof=r['evidence']['proof'],proof_clauses=len(r['evidence']['proof']),proof_bytes=len(c.serial(r['evidence']).encode()),verified=True,forged_empty_proof_rejected=True,ledger_replay=True)
    # The same 2-input AND gate is requested 100 times; XOR of identical outputs is false.
    spec={'inputs':2,'gates':[['and',1,2] for _ in range(100)]+[['xor',3,102]],'output':-103}
    unopt=c.compile_circuit(spec,False)[2]; opt=c.compile_circuit(spec,True)[2]
    r=c.solve_domain('circuit',spec,routes=[])
    assert r['cnf_result']['verdict']=='SAT' and c.verify_domain(r)
    out['circuit']=dict(unoptimized=unopt,optimized=opt,verified=True,assignment=r['assignment'])
    # 12 jobs; neighboring jobs and jobs 3 apart conflict, with a feasible two-color schedule.
    spec={'slots':3,'allowed':[list(range(3)) for _ in range(12)],'conflicts':[[i,(i+1)%12] for i in range(12)]+[[i,(i+3)%12] for i in range(12)]}
    r=c.solve_domain('schedule',spec,policy='none',routes=[],seconds=5)
    assert r['cnf_result']['verdict']=='SAT' and c.verify_domain(r)
    out['schedule']=dict(spec=spec,assignment=r['assignment'],encoding=r['encoding'],verified=True)
    # Noisy digital simulation: planted sparse satisfiable instances and an explicit contradiction.
    rng=random.Random(51238); counts={'SAT':0,'UNKNOWN':0}; energies=[]
    for i in range(20):
        n=20; hidden=[rng.randrange(2) for _ in range(n)]; cs=[]
        for j in range(50):
            vs=rng.sample(range(1,n+1),3); cl=[v if rng.randrange(2) else -v for v in vs]
            if not any(hidden[abs(l)-1]==int(l>0) for l in cl):cl[0]*=-1
            cs.append(cl)
        r=c.spectral_sim(cs,n,steps=800,seed=i,bits=8,noise=.03)
        counts[r['evidence']['verdict']]+=1; energies.append(r['best_energy'])
        if r['evidence']['verdict']=='SAT':assert ck.check(cs,n,r['evidence'])
    r=c.spectral_sim([[1],[-1]],1,steps=100,bits=8,noise=.1); assert r['evidence']['verdict']=='UNKNOWN'
    out['simulation']=dict(counts=counts,best_energies=energies,bits=8,noise=.03,steps=800,contradiction_verdict=r['evidence']['verdict'])
    # Challenge the exact fallback on hard connected random instances, equal budgets.
    rec=[]
    for n in (24,40,60,80):
        for seed in (3821,3822,3823):
            rng=random.Random(seed+n); cs=[[v if rng.randrange(2) else -v for v in rng.sample(range(1,n+1),3)] for _ in range(round(4.26*n))]
            r=c.cultivate(cs,n,policy='short',routes=[],work=150000,seconds=3,discovery_work=12000,store=False)
            assert r['verdict']=='UNKNOWN' or ck.check(cs,n,r['evidence'])
            rec.append(dict(n=n,seed=seed,verdict=r['verdict'],verified=r['verified'],work=r['orchestra']['work'],discovery_work=r['discovery']['work'],seconds=r['seconds']))
    out['hard_random']=rec
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
