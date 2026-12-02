#!/usr/bin/env python3
"""Hardy Xi: recursive geometry and certificate verification.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
No solver imports. Shared recursive quotient kernel; exact local DP.
"""
import argparse, hashlib, json, math
from collections import Counter
from functools import lru_cache
from pathlib import Path
FORMAT = 'coloring-xi-v1'

def require(ok):
    if not ok: raise ValueError('invalid input, evidence or resource limit')

def load(path):
    def unique(pairs):
        d={}
        for k,v in pairs:
            require(k not in d); d[k]=v
        return d
    def bad(x): raise ValueError('nonfinite number')
    return json.loads(Path(path).read_text(), object_pairs_hook=unique, parse_constant=bad)

class Geometry:
    """Rooted forest with all edges between ancestors and descendants.
    Types are recursively canonical, retaining each ancestor-link position.
    States store colors and sparse multiplicities of child states by type.
    """
    def __init__(self,g,max_depth=12,max_dp=200000):
        n,x,raw=(g[k] for k in ('n','initial','edges'))
        require(type(n) is int and n>=0 and type(x) is list and len(x)==n)
        require(all(type(c) is int and 0<=c<3 for c in x) and type(raw) is list)
        adj=[set() for _ in range(n)]; edges=set()
        for e in raw:
            require(type(e) is list and len(e)==2 and all(type(u) is int and 0<=u<n for u in e) and e[0]!=e[1])
            u,v=sorted(e); edges.add((u,v)); adj[u].add(v);adj[v].add(u)
        if 'parent' in g:
            p=g['parent'];require(type(p) is list and len(p)==n and all(type(v) is int and -1<=v<n for v in p))
            p=p[:]
        else:
            # Deterministic iterative undirected DFS: every edge is an ancestor edge.
            p=[-2]*n
            for u in range(n):
                if p[u]!=-2:continue
                p[u]=-1;stack=[(u,iter(sorted(adj[u])))]
                while stack:
                    v,it=stack[-1];w=next(it,None)
                    if w is None:stack.pop();continue
                    if p[w]==-2:p[w]=v;stack.append((w,iter(sorted(adj[w]))))
        children=[[] for _ in range(n+1)]
        for u,v in enumerate(p):children[v if v>=0 else n].append(u)
        ancestors=[None]*n; order=[]; stack=[(u,()) for u in reversed(children[n])]
        while stack:
            u,a=stack.pop();require(ancestors[u] is None and len(a)<max_depth)
            ancestors[u]=a;order.append(u);stack.extend((v,a+(u,)) for v in reversed(children[u]))
        require(len(order)==n)
        for u,v in edges:require(u in ancestors[v] or v in ancestors[u])
        self.n=n;self.x=x;self.edges=sorted(edges);self.adj=adj;self.parent=p;self.children=children;self.order=order
        self.depth=[len(a) for a in ancestors];self.height=max(self.depth,default=-1)+1
        self.sha=hashlib.sha256(json.dumps([n,self.edges,x,p],separators=(',',':')).encode()).hexdigest()
        self.types=[];intern={};self.typ=[None]*(n+1);initial=[None]*(n+1);self.instances=[None]*(n+1)
        for u in list(reversed(order))+[n]:
            groups={}
            for v in children[u]:groups.setdefault(self.typ[v],[]).append(v)
            ids=sorted(groups);self.instances[u]=[groups[t] for t in ids]
            links=tuple(i for i,v in enumerate(ancestors[u]) if v in adj[u]) if u!=n else ()
            key=(u==n,links,tuple((t,len(groups[t])) for t in ids))
            if key not in intern:intern[key]=len(self.types);self.types.append(key)
            self.typ[u]=intern[key]
            initial[u]=(x[u] if u!=n else -1,tuple(tuple(sorted(Counter(initial[v] for v in groups[t]).items())) for t in ids))
        self.root=self.typ[n];self.start=initial[n];self.max_dp=max_dp;self.dp_calls=0
        self._energy=lru_cache(maxsize=50000)(self._energy_uncached)
        self._minimum=lru_cache(maxsize=None)(self._minimum_uncached)

    def _energy_uncached(self,t,s,a):
        pseudo,links,groups=self.types[t];c,blocks=s
        val=0 if pseudo else sum(c==a[i] for i in links); aa=a if pseudo else a+(c,)
        return val+sum(count*self._energy(ct,z,aa) for (ct,_),block in zip(groups,blocks) for z,count in block)

    def energy(self,s):return self._energy(self.root,s,())

    def _minimum_uncached(self,t,a):
        self.dp_calls+=1;require(self.dp_calls<=self.max_dp)
        pseudo,links,groups=self.types[t]
        best=None
        for c in ((-1,) if pseudo else range(3)):
            aa=a if pseudo else a+(c,)
            value=(0 if pseudo else sum(c==a[i] for i in links))+sum(r*self._minimum(ct,aa)[0] for ct,r in groups)
            pair=(value,c)
            if best is None or pair<best:best=pair
        return best

    def minimum(self):return self._minimum(self.root,())[0]

    def target(self):
        self.minimum();colors=[-1]*self.n; stack=[(u,()) for u in reversed(self.children[self.n])]
        while stack:
            u,a=stack.pop();c=self._minimum(self.typ[u],a)[1];colors[u]=c
            stack.extend((v,a+(c,)) for v in reversed(self.children[u]))
        require(sum(colors[u]==colors[v] for u,v in self.edges)==self.minimum());return colors

    def schedule(self,order):
        # Each depth is an independent set: all changes within a layer commute.
        require(type(order) is list and all(type(d) is int for d in order) and sorted(order)==list(range(self.height)))
        target=self.target();require(self.minimum()==0);x=self.x[:];e=sum(x[u]==x[v] for u,v in self.edges);peak=e;moves=0
        layers=[[] for _ in range(self.height)]
        for u,d in enumerate(self.depth):layers[d].append(u)
        for d in order:
            changes=[]
            for u in layers[d]:
                if x[u]!=target[u]:
                    delta=sum((target[u]==x[v])-(x[u]==x[v]) for v in self.adj[u]);changes.append((delta,u))
            # Energy-releasing moves precede energy-consuming moves within a layer.
            for delta,u in sorted(changes):e+=delta;x[u]=target[u];peak=max(peak,e);moves+=1
        require(e==0 and x==target);return peak,moves,x

    def _neighbors(self,t,s):
        pseudo,_,groups=self.types[t];c,blocks=s
        if not pseudo:
            for z in range(3):
                if z!=c:yield (z,blocks)
        for i,((ct,_),block) in enumerate(zip(groups,blocks)):
            for old,r in block:
                for new in self._neighbors(ct,old):
                    counts=dict(block)
                    if r==1:del counts[old]
                    else:counts[old]=r-1
                    counts[new]=counts.get(new,0)+1
                    yield (c,blocks[:i]+(tuple(sorted(counts.items())),)+blocks[i+1:])

    def neighbors(self,s):yield from self._neighbors(self.root,s)

    def valid(self,s,t=None):
        if t is None:t=self.root
        pseudo,_,groups=self.types[t];require(type(s) in (list,tuple) and len(s)==2)
        c,blocks=s;require(type(c) is int and (c==-1 if pseudo else 0<=c<3));require(type(blocks) in (list,tuple) and len(blocks)==len(groups))
        result=[]
        for (ct,r),block in zip(groups,blocks):
            require(type(block) in (list,tuple) and 1<=len(block)<=r);items=[]
            for item in block:
                require(type(item) in (list,tuple) and len(item)==2 and type(item[1]) is int and 1<=item[1]<=r)
                items.append((self.valid(item[0],ct),item[1]))
            require(sum(k for _,k in items)==r and all(items[i-1][0]<items[i][0] for i in range(1,len(items))))
            result.append(tuple(items))
        return c,tuple(result)

    def model(self,s):
        x=[-1]*self.n;stack=[(self.n,s)]
        while stack:
            u,(c,blocks)=stack.pop()
            if u!=self.n:x[u]=c
            for vertices,block in zip(self.instances[u],blocks):
                i=0
                for z,k in block:
                    for v in vertices[i:i+k]:stack.append((v,z))
                    i+=k
        require(all(0<=c<3 for c in x) and all(x[u]!=x[v] for u,v in self.edges));return x

    def count(self,cap_bits=8192):
        # Return exact count unless it becomes too expensive to represent/compute.
        counts=[]
        for pseudo,_,groups in self.types:
            q=1 if pseudo else 3
            for ct,r in groups:
                v=counts[ct]
                if v is None:return None
                k=min(r,v-1);a=max(r,v-1)
                # conservative cap: avoid enormous binomial construction
                if k>cap_bits or k*(a+1).bit_length()>cap_bits*4:return None
                q*=math.comb(r+v-1,k)
                if q.bit_length()>cap_bits:return None
            counts.append(q)
        return counts[self.root]

def verify(g,c,max_states=50000,max_steps=3000000,max_dp=200000):
    try:
        Q=Geometry(g,max_dp=max_dp);require(type(c) is dict and c.get('format')==FORMAT and c.get('sha256')==Q.sha)
        mode=c.get('mode');base={'format','sha256','mode','verdict'};initial=Q.energy(Q.start)
        if mode=='minimum':
            require(set(c)==base|{'minimum'} and c['verdict']=='UNSAT' and type(c['minimum']) is int and c['minimum']>0 and Q.minimum()==c['minimum'])
            return dict(verified=True,verdict='UNSAT',minimum=c['minimum'],dp_calls=Q.dp_calls)
        require(c['verdict']=='SAT')
        if mode=='schedule':
            require(set(c)==base|{'order','peak'} and type(c['peak']) is int)
            h,m,x=Q.schedule(c['order']);require(h==c['peak'])
            return dict(verified=True,verdict='SAT',peak=h,lower=initial,optimal=h==initial,moves=m,colors=x,dp_calls=Q.dp_calls)
        require(mode=='quotient' and set(c)==base|{'path','basin','peak'} and type(c['peak']) is int)
        h=c['peak'];require(initial<=h<=len(Q.edges));path=c['path'];basin=c['basin'];require(type(path) is list and type(basin) is list and len(path)<=max_states and len(basin)<=max_states)
        s=Q.start;top=initial;steps=0
        for raw in path:
            y=Q.valid(raw);found=False
            for z in Q.neighbors(s):
                steps+=1;require(steps<=max_steps)
                if z==y:found=True;break
            require(found);s=y;top=max(top,Q.energy(s))
        require(Q.energy(s)==0 and top==h);S={Q.valid(z) for z in basin};require(len(S)==len(basin))
        if initial>=h:require(not S)
        else:require(Q.start in S)
        for z in S:
            require(0<Q.energy(z)<h)
            for y in Q.neighbors(z):
                steps+=1;require(steps<=max_steps)
                if Q.energy(y)<h:require(y in S)
        return dict(verified=True,verdict='SAT',peak=h,lower=h,optimal=True,moves=len(path),basin_states=len(S),checks=steps,colors=Q.model(s))
    except (ValueError,TypeError,KeyError,IndexError,OverflowError,RecursionError):return None

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['verify']);p.add_argument('graph');p.add_argument('proof');p.add_argument('--max-states',type=int,default=50000);p.add_argument('--max-steps',type=int,default=3000000);p.add_argument('--max-dp',type=int,default=200000);p.add_argument('--model');a=p.parse_args()
    try:r=verify(load(a.graph),load(a.proof),a.max_states,a.max_steps,a.max_dp)
    except (ValueError,OSError,RecursionError):r=None
    if r is None:print('REJECTED');return 1
    if a.model and 'colors' in r:Path(a.model).write_text(json.dumps(r['colors'])+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='colors'},indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
