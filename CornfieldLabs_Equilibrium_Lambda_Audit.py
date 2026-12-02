#!/usr/bin/env python3
"""Independent full-state minimax audit and dynamic boundary scaling.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse,copy,heapq,itertools,json,random,time
from pathlib import Path
from CornfieldLabs_Coloring_Equilibrium_Lambda import solve,auto_boundary
from CornfieldLabs_Hardy_Lambda import verify,digest,normalize

def oracle(g,fixed=False):
    n=g['n'];e={tuple(sorted(edge)) for edge in g['edges']};s=tuple(g['initial']);B=set(g['boundary']) if fixed else set()
    def E(s):return sum(s[u]==s[v] for u,v in e)
    h=E(s);q=[(h,s)];best={s:h}
    while q:
        h,s=heapq.heappop(q)
        if best[s]!=h:continue
        if E(s)==0:return h
        for u in range(n):
            if u in B:continue
            for c in range(3):
                if c==s[u]:continue
                z=s[:u]+(c,)+s[u+1:];v=max(h,E(z))
                if v<best.get(z,float('inf')):best[z]=v;heapq.heappush(q,(v,z))
    return None

def diamond(r):
    x=[0,1];e=[]
    for _ in range(r):
        u=len(x);v=u+1;x.extend([2,2]);e.extend([[0,u],[0,v],[1,u],[1,v],[u,v]])
    return {'n':len(x),'edges':e,'initial':x,'boundary':[0,1]}

def fan(r):
    return {'n':r+2,'edges':[[0,1]]+[[j,i] for i in range(2,r+2) for j in (0,1)],'initial':[0,0]+[1+i%2 for i in range(r)],'boundary':[0,1]}

def write(p,v):p.write_text(json.dumps(v,separators=(',',':'))+'\n')

def run(seed,out,large=False):
    out.mkdir(parents=True,exist_ok=True);rng=random.Random(seed)
    counts=dict(cases=0,SAT=0,UNSAT=0,optimal=0,interval=0,fixed_impossible=0,fixed_higher_than_oracle=0,strict_improvement_certified=0,lower_above_initial=0)
    examples={};scales=[]
    def check(g):
        ref=oracle(g);p,s=solve(g);assert p,(g,s);v=verify(g,p);assert v
        counts['cases']+=1;counts[v['verdict']]+=1
        if ref is None:assert v['verdict']=='UNSAT';return
        assert v['verdict']=='SAT' and v['lower']<=ref<=v['upper'],(g,p,v,ref)
        counts['optimal' if v['optimal'] else 'interval']+=1
        fixed=oracle(g,True);flags=[]
        if fixed is None:counts['fixed_impossible']+=1;flags.append('fixed-impossible')
        elif fixed>ref:
            counts['fixed_higher_than_oracle']+=1
            if fixed>v['upper']:counts['strict_improvement_certified']+=1;flags.append('strict-improvement')
        if v['lower']>v['initial_energy']:counts['lower_above_initial']+=1;flags.append('nontrivial-lower')
        if not v['optimal']:flags.append('interval')
        for flag in flags:
            if flag not in examples:
                examples[flag]={'oracle':ref,'fixed':fixed,'lower':v['lower'],'upper':v['upper'],'initial':v['initial_energy']};write(out/(flag+'.graph.json'),g);write(out/(flag+'.proof.json'),p)
    for n in range(5):
        es=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(es)):
            check({'n':n,'edges':[list(e) for i,e in enumerate(es) if mask>>i&1],'initial':[u%3 for u in range(n)],'boundary':list(range(min(n,2)))})
    for i in range(300):
        n=rng.randrange(1,8);density=rng.uniform(.1,.95)
        check({'n':n,'edges':[[u,v] for u in range(n) for v in range(u+1,n) if rng.random()<density],'initial':[rng.randrange(3) for _ in range(n)],'boundary':sorted(rng.sample(range(n),rng.randrange(min(n,3)+1)))})
    for family in (diamond,fan):
        for r in ((1,10,100,1000,10000,100000) if large else (1,10,100,1000,10000)):
            g=family(r);p,s=solve(g);assert p,s
            t=time.perf_counter();v=verify(g,p);vt=time.perf_counter()-t
            assert v and v['verdict']=='SAT' and v['optimal'] and v['lower']==(r if family==diamond else 1),(family,r,v)
            a=tuple(g['initial'][u] for u in g['boundary']);idx=3*a[0]+a[1];assert p['profile'][idx]>0
            if r>=10:assert auto_boundary(g,2)['boundary']==[0,1]
            name=f'{family.__name__}-{r}';write(out/(name+'.graph.json'),g);write(out/(name+'.proof.json'),p)
            row={'family':family.__name__,'copies':r,'vertices':g['n'],'edges':len(g['edges']),'lower':v['lower'],'upper':v['upper'],'fixed_minimum':p['profile'][idx],'certificate_bytes':(out/(name+'.proof.json')).stat().st_size,'verify_seconds':vt,**s};scales.append(row);print(json.dumps(row),flush=True)
    g={'n':4,'edges':[list(e) for e in itertools.combinations(range(4),2)],'initial':[0,0,1,2],'boundary':[0,1]}
    p,s=solve(g);assert p and verify(g,p)['verdict']=='UNSAT';write(out/'k4.graph.json',g);write(out/'k4.proof.json',p)
    rejected=0;base=diamond(5);p,_=solve(base);assert verify(base,p)
    for i in range(100):
        a=diamond(rng.randrange(1,11));perm=rng.sample(range(3),3);a['initial']=[perm[c] for c in a['initial']];b,_=solve(a);assert b;mode=i%10
        if mode==0:b['upper']+=1
        elif mode==1:b['lower']+=1
        elif mode==2:b['profile'][0]+=1
        elif mode==3:b['sha256']='0'*64
        elif mode==4:b['stages'][0]['switch']=[0,9]
        elif mode==5:b['stages'][0]['order']=[]
        elif mode==6:b['stages'][0]['paths'][0].append([0,9])
        elif mode==7:b['stages']=[]
        elif mode==8:
            a['edges'].append([0,1]);n,e,x,B,_=normalize(a);b['sha256']=digest(n,e,x,B)
        else:b['verdict']='UNSAT';b.pop('lower');b.pop('upper');b.pop('stages')
        assert verify(a,b) is None,(mode,b);rejected+=1
    controls={'solver_row_limit':solve(base,max_rows=0)[0] is None,'solver_work_limit':solve(base,max_checks=0)[0] is None,'checker_row_limit':verify(base,p,max_rows=0) is None,'checker_work_limit':verify(base,p,max_checks=0) is None};assert all(controls.values())
    # The very same repeated diamond family with one extra boundary edge
    # is non-3-colorable, even when the boundary is allowed to move.
    g=diamond(100000 if large else 10000);g['edges'].append([0,1]);p2,s2=solve(g);assert p2
    t=time.perf_counter();v2=verify(g,p2);vt2=time.perf_counter()-t
    assert v2 and v2['verdict']=='UNSAT' and v2['minimum_energy']==1
    write(out/'one-edge-obstruction.graph.json',g);write(out/'one-edge-obstruction.proof.json',p2)
    obstruction={'vertices':g['n'],'edges':len(g['edges']),'certificate_bytes':(out/'one-edge-obstruction.proof.json').stat().st_size,'verify_seconds':vt2,'minimum_energy':v2['minimum_energy'],**s2};print(json.dumps(obstruction),flush=True)
    report={'one_edge_obstruction':obstruction,'seed':seed,'oracle':counts,'examples':examples,'scaling':scales,'rejected':rejected,'controls':controls,'k4_verified':True};write(out/'report.json',report);print(json.dumps({k:v for k,v in report.items() if k!='scaling'},indent=2));return report

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seed',type=int,default=20261202);p.add_argument('--out',default='lambda_evidence');p.add_argument('--large',action='store_true');a=p.parse_args();run(a.seed,Path(a.out),a.large)
if __name__=='__main__':main()
