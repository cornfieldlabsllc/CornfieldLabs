#!/usr/bin/env python3
"""Hardy Theta: independently check paths and closed transition basins.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
No solver imports. The shared quotient kernel is the trusted mathematical layer.
"""
import argparse, hashlib, itertools, json, math
from pathlib import Path
FORMAT = 'coloring-theta-v1'

def require(ok):
    if not ok: raise ValueError('invalid evidence or resource limit')

def load(path):
    def unique(pairs):
        d = {}
        for k,v in pairs:
            require(k not in d); d[k] = v
        return d
    def bad(s): raise ValueError('nonfinite JSON')
    return json.loads(Path(path).read_text(), object_pairs_hook=unique, parse_constant=bad)

class Quotient:
    """Interchangeable components, grouped by ordered local graph and boundary links.
    A state is boundary colors followed by counts for each local coloring.
    No graph-isomorphism oracle; grouping uses the sorted original vertex order.
    """
    def __init__(self,g,max_width=6,max_cells=20000):
        n,x,raw,B = (g[k] for k in ('n','initial','edges','boundary'))
        require(type(n) is int and n>=0 and type(x) is list and len(x)==n)
        require(all(type(c) is int and 0<=c<3 for c in x))
        require(type(B) is list and all(type(u) is int and 0<=u<n for u in B) and len(set(B))==len(B) and len(B)<=12)
        require(type(raw) is list); B=sorted(B); edges=set(); adj=[set() for _ in range(n)]
        for edge in raw:
            require(type(edge) is list and len(edge)==2 and all(type(u) is int and 0<=u<n for u in edge) and edge[0]!=edge[1])
            u,v=edge; edges.add(tuple(sorted(edge))); adj[u].add(v); adj[v].add(u)
        self.n=n; self.edges=sorted(edges); self.x=x; self.B=B; self.k=len(B)
        self.sha=hashlib.sha256(json.dumps([n,self.edges,x,B],separators=(',',':')).encode()).hexdigest()
        bi={u:i for i,u in enumerate(B)}; self.be=[(bi[u],bi[v]) for u,v in self.edges if u in bi and v in bi]
        left=set(range(n))-set(B); groups={}
        for u in range(n):
            if u not in left:continue
            left.remove(u); block=[u]; stack=[u]
            while stack:
                for v in adj[stack.pop()]:
                    if v in left:left.remove(v);block.append(v);stack.append(v)
            block.sort(); require(len(block)<=max_width); ix={v:i for i,v in enumerate(block)}
            local=[];links=[]
            for v in block:
                for w in adj[v]:
                    if w in bi:links.append((ix[v],bi[w]))
                    elif ix[v]<ix[w]:local.append((ix[v],ix[w]))
            key=(len(block),tuple(sorted(local)),tuple(sorted(links)))
            groups.setdefault(key,[]).append(block)
        require(sum(3**key[0] for key in groups)<=max_cells)
        self.groups=[]; initial=[x[u] for u in B]; offset=self.k; self.bound=3**self.k
        for (w,local,links),blocks in groups.items():
            colors=list(itertools.product(range(3),repeat=w)); index={z:i for i,z in enumerate(colors)}; q=len(colors)
            moves=[tuple(index[z[:j]+(c,)+z[j+1:]] for j in range(w) for c in range(3) if c!=z[j]) for z in colors]
            counts=[0]*q
            for block in blocks:counts[index[tuple(x[u] for u in block)]]+=1
            self.groups.append((offset,colors,moves,local,links,blocks))
            initial.extend(counts);offset+=q;self.bound*=math.comb(len(blocks)+q-1,q-1)
        self.start=tuple(initial); self.size=offset; self._weights={}
    def valid(self,s):
        require(type(s) in (tuple,list) and len(s)==self.size and all(type(v) is int and v>=0 for v in s))
        require(all(v<3 for v in s[:self.k]))
        for off,colors,_,_,_,blocks in self.groups:require(sum(s[off:off+len(colors)])==len(blocks))
        return tuple(s)
    def energy(self,s):
        a=s[:self.k]
        if a not in self._weights:
            w=[sum(a[u]==a[v] for u,v in self.be)]
            for _,colors,_,local,links,_ in self.groups:
                w.extend(sum(z[u]==z[v] for u,v in local)+sum(z[u]==a[j] for u,j in links) for z in colors)
            # Keep bounded auxiliary memory. Eviction is performance-only.
            if len(self._weights)>=256:self._weights.clear()
            self._weights[a]=w
        w=self._weights[a];return w[0]+sum(c*v for c,v in zip(s[self.k:],w[1:]))
    def neighbors(self,s):
        for j in range(self.k):
            for c in range(3):
                if s[j]!=c:yield s[:j]+(c,)+s[j+1:],(0,j,c,0)
        for i,(off,colors,moves,_,_,_) in enumerate(self.groups):
            for p in range(len(colors)):
                if s[off+p]:
                    for q in moves[p]:
                        y=list(s);y[off+p]-=1;y[off+q]+=1
                        yield tuple(y),(1,i,p,q)
    def apply(self,s,move):
        require(type(move) is list and len(move)==5 and all(type(v) is int for v in move))
        kind,i,p,q,r=move;require(r>=1);y=list(s)
        if kind==0:
            require(0<=i<self.k and 0<=p<3 and s[i]!=p and q==0 and r==1);y[i]=p
        else:
            require(kind==1 and 0<=i<len(self.groups));off,colors,moves,*_=self.groups[i]
            require(0<=p<len(colors) and q in moves[p] and s[off+p]>=r)
            y[off+p]-=r;y[off+q]+=r
        return tuple(y)
    def model(self,s):
        x=self.x[:]
        for u,c in zip(self.B,s[:self.k]):x[u]=c
        for off,colors,_,_,_,blocks in self.groups:
            j=0
            for p,z in enumerate(colors):
                for _ in range(s[off+p]):
                    for u,c in zip(blocks[j],z):x[u]=c
                    j+=1
        require(all(x[u]!=x[v] for u,v in self.edges));return x

def verify(g,c,max_states=50000,max_steps=3000000):
    try:
        require(type(max_states) is int and max_states>=0 and type(max_steps) is int and max_steps>=0)
        Q=Quotient(g); require(type(c) is dict and c.get('format')==FORMAT and c.get('sha256')==Q.sha)
        verdict=c.get('verdict');require(verdict in ('SAT','UNSAT'))
        base={'format','sha256','verdict','basin'}
        require(set(c)==(base|{'peak','path'} if verdict=='SAT' else base))
        initial=Q.energy(Q.start);steps=0; basin=c['basin'];require(type(basin) is list and len(basin)<=max_states)
        S={Q.valid(s) for s in basin};require(len(S)==len(basin))
        if verdict=='SAT':
            h=c['peak'];require(type(h) is int and initial<=h<=len(Q.edges));s=Q.start;top=initial;literal=0
            path=c['path'];require(type(path) is list and len(path)<=max_states)
            for move in path:
                steps+=1;require(steps<=max_steps);s=Q.apply(s,move)
                # At fixed boundary, energy along a repeated move is affine.
                top=max(top,Q.energy(s));literal+=move[4]
            require(Q.energy(s)==0 and top==h);model=Q.model(s);threshold=h-1
        else:threshold=len(Q.edges)
        if initial>threshold:require(not S)
        else:require(Q.start in S)
        for s0 in S:
            require(0<Q.energy(s0)<=threshold)
            for y,_ in Q.neighbors(s0):
                steps+=1;require(steps<=max_steps)
                if Q.energy(y)<=threshold:require(y in S)
        result={'verified':True,'verdict':verdict,'basin_states':len(S),'checks':steps}
        if verdict=='SAT':result.update(peak=h,optimal=True,literal_moves=literal,colors=model)
        return result
    except (ValueError,KeyError,TypeError,IndexError,OverflowError,RecursionError):return None

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['verify']);p.add_argument('graph');p.add_argument('proof');p.add_argument('--max-states',type=int,default=50000);p.add_argument('--max-steps',type=int,default=3000000);p.add_argument('--model');a=p.parse_args()
    try:r=verify(load(a.graph),load(a.proof),a.max_states,a.max_steps)
    except (ValueError,OSError,RecursionError):r=None
    if r is None:print('REJECTED');return 1
    if a.model and r['verdict']=='SAT':Path(a.model).write_text(json.dumps(r['colors'])+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='colors'},indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
