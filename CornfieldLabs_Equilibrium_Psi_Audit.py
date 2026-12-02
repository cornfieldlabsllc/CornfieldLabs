#!/usr/bin/env python3
"""Reproduce Psi barrier experiments with an independent literal-state oracle.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse, copy, heapq, itertools, json, random, time, hashlib
from pathlib import Path
from CornfieldLabs_Coloring_Equilibrium_Psi import solve, solve_product
from CornfieldLabs_Hardy_Psi import verify


def energy(g,x):return sum(x[u]==x[v] for u,v in g['edges'])

def oracle(g,target=0):
    # Literal-state minimax Dijkstra, no symmetry, factorization or Psi code.
    x=tuple(g['initial']); d={x:energy(g,x)}; queue=[(d[x],x)]
    while queue:
        b,s=heapq.heappop(queue)
        if b!=d[s]:continue
        if energy(g,s)<=target:return b
        for u in range(g['n']):
            for c in range(3):
                if c==s[u]:continue
                z=s[:u]+(c,)+s[u+1:]; v=max(b,energy(g,z))
                if v<d.get(z,float('inf')):d[z]=v;heapq.heappush(queue,(v,z))
    return None


def find_trap():
    r=random.Random(20261202);count=0
    for i in range(15000):
        n=r.choice([8,9,10,11,12]);planted=[r.randrange(3) for _ in range(n)];p=r.uniform(.4,.9)
        e=[(u,v) for u,v in itertools.combinations(range(n),2) if planted[u]!=planted[v] and r.random()<p];adj=[[] for _ in range(n)]
        for u,v in e:adj[u].append(v);adj[v].append(u)
        x=[r.randrange(3) for _ in range(n)]
        while True:
            moves=[(u,c) for u in range(n) for c in range(3) if c!=x[u] and sum(x[v]==c for v in adj[u])<sum(x[v]==x[u] for v in adj[u])]
            if not moves:break
            u,c=r.choice(moves);x[u]=c
        E=energy({'edges':e},x)
        if not E:continue
        count+=1;g={'n':n,'edges':[list(a) for a in e],'initial':x,'planted':planted}
        cert,st=solve(g,max_states=20000,max_moves=300000,max_peak=E+1)
        if cert and cert['peak']>E:return g,cert,st,i+1,count
    raise RuntimeError('trap search failed')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='psi_evidence');p.add_argument('--prior',default=str(Path(__file__).with_name('phi_trap.graph.json')));p.add_argument('--seed',type=int,default=20261203);a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True);r=random.Random(a.seed);start=time.perf_counter();rows=[];counts={}
    def inc(k):counts[k]=counts.get(k,0)+1
    def save(name,g,c):
        for suffix,obj in [('graph',g),('proof',c)]: (out/f'{name}.{suffix}.json').write_text(json.dumps(obj,separators=(',',':'))+'\n')
    def check(g,target=0,product=False):
        expected=oracle(g,target);c,st=solve_product(g) if product else solve(g,target)
        inc('product_oracle' if product else 'literal_oracle')
        if c:
            assert verify(g,c) and c['peak']==expected,(g,c,expected)
            inc('verified_product' if product else 'verified_literal')
        elif expected is None:inc('no_target_controls')
        else:
            if not product:raise AssertionError(('unexpected unresolved',g,expected,st))
            inc('product_unresolved')
    for n in range(5):
        all_e=list(itertools.combinations(range(n),2))
        for mask in range(1<<len(all_e)):
            g={'n':n,'edges':[list(e) for i,e in enumerate(all_e) if mask>>i&1],'initial':[r.randrange(3) for _ in range(n)]};check(g)
    for _ in range(150):
        n=r.randrange(2,8);p=r.random();g={'n':n,'edges':[list(e) for e in itertools.combinations(range(n),2) if r.random()<p],'initial':[r.randrange(3) for _ in range(n)]};check(g,min(len(g["edges"]),r.randrange(2)))
    for _ in range(100):
        n=r.randrange(2,9);split=r.randrange(1,n);g={'n':n,'edges':[list(e) for e in itertools.combinations(range(n),2) if (e[0]<split)==(e[1]<split) and r.random()<.65],'initial':[r.randrange(3) for _ in range(n)]};check(g,product=True)
    prior=json.loads(Path(a.prior).read_text());c,st=solve(prior);assert verify(prior,c) and c['peak']==oracle(prior);save('phi_trap',prior,c);rows.append({'name':'archived Phi trap','stats':st,'peak':c['peak'],'moves':len(c['path'])-1,'energies':[energy(prior,x) for x in c['path']]})
    g,c,st,attempts,traps=find_trap();assert verify(g,c) and c['peak']==oracle(g);save('uphill_trap',g,c);rows.append({'name':'strict uphill trap','stats':st,'peak':c['peak'],'moves':len(c['path'])-1,'energies':[energy(g,x) for x in c['path']],'candidate_graphs':attempts,'positive_local_minima':traps,'cut_size':len(c['cut'])})
    for k in (1,10,100,1000):
        n=g['n'];gg={'n':n*k,'edges':[[u+i*n,v+i*n] for i in range(k) for u,v in g['edges']],'initial':g['initial']*k};cc,ss=solve_product(gg);t=time.perf_counter();assert verify(gg,cc);vt=time.perf_counter()-t;assert cc['peak']==k+1;save(f'product_{k}',gg,cc);rows.append({'name':f'{k} independent copies','n':gg['n'],'m':len(gg['edges']),'peak':cc['peak'],'stats':ss,'verification_seconds':vt,'certificate_bytes':len(json.dumps(cc,separators=(',',':')).encode())})
    mutations=[]
    for key,value in [('peak',1),('peak',3),('sha256','0'*64),('cut',[]),('path',[c['path'][0],c['path'][-1]]),('target',-1)]:
        bad=copy.deepcopy(c);bad[key]=value;mutations.append((g,bad))
    for i in range(len(c['cut'])):
        bad=copy.deepcopy(c);del bad['cut'][i];mutations.append((g,bad))
    for i in range(30):
        bad=copy.deepcopy(c);j=i%len(c['path']);u=(i*7)%g['n'];z=bad['path'][j];bad['path'][j]=z[:u]+str(3+i)+z[u+1:];mutations.append((g,bad))
    big=json.loads((out/'product_10.graph.json').read_text());bc=json.loads((out/'product_10.proof.json').read_text())
    for mode in range(4):
        b=copy.deepcopy(bc)
        if mode==0:b['groups'][0]['components'].pop()
        if mode==1:b['groups'][0]['components'][1][0]=b['groups'][0]['components'][0][0]
        if mode==2:b['groups'][0]['proof']['cut']=[]
        if mode==3:b['peak']-=1
        mutations.append((big,b))
    for gg,b in mutations:assert not verify(gg,b);inc('tampered_rejected')
    # Rebind the digest after inserting a cross-block edge: graph partition must fail.
    gg=copy.deepcopy(big);gg['edges'].append([0,g['n']]);b=copy.deepcopy(bc);b['sha256']=hashlib.sha256(json.dumps([gg['n'],sorted(tuple(sorted(e)) for e in gg['edges']),gg['initial']],separators=(',',':')).encode()).hexdigest();assert not verify(gg,b);inc('tampered_rejected')
    assert solve(g,max_states=1)[0] is None;assert solve(g,max_peak=1)[0] is None;inc('budget_controls');inc('budget_controls')
    report={'seed':a.seed,'counts':counts,'experiments':rows,'seconds':time.perf_counter()-start};(out/'psi_results.txt').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

if __name__=='__main__':main()
