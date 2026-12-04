#!/usr/bin/env python3
# =============================================================================
# CornfieldLabs | Spectral Oracle X | The Living Mathematics Engine | v3.0
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0/
# Commercial licensing inquiries: CornfieldLabsllc@gmail.com
#
# Mathematics does not care how many lines your proof contains.
# Neither does the determinant.
#
# Propose. Challenge. Repair. Verify. Preserve.
#
# Welcome to CornfieldLabs.
# =============================================================================
"""Spectral Oracle X: exact finite mathematics and scoped analytic certificates.
Standalone successor to Jones Matrix Spectral Order Cone 2.0. Standard library
core; optional python-flint for ball arithmetic. No general theorem prover, no
actual global metaplectic lift, no universal RH or complexity-class certificate.
Named stages are local implementations, not imports of the earlier engines.
Run --help for the interface. Never execute input conjectures as source code.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from dataclasses import dataclass
from fractions import Fraction as Q
import json
import random
import hashlib
import itertools
import math
import sys
from pathlib import Path

ZERO = Q(0)
ONE = Q(1)


def clean(b):
    """Canonical signed measure, supported on positive rational coordinates."""
    out = defaultdict(Q)
    for x, w in b.items():
        x, w = Q(x), Q(w)
        if x <= 0:
            raise ValueError('spectral coordinates must be positive')
        out[x] += w
    return {x: w for x, w in out.items() if w}


def ramp(b, a):
    a = Q(a)
    if a < 0:
        raise ValueError('ramp threshold must be nonnegative')
    return sum((w * max(x-a, ZERO) for x, w in b.items()), ZERO)


def knots(*measures):
    return sorted({ZERO}.union(*(set(b) for b in measures)))


def cone(b):
    """Exact on the whole half-line, not merely on a sampled grid."""
    return all(ramp(b, a) >= 0 for a in knots(b))


def tent(x, h, w=1):
    x, h, w = Q(x), Q(h), Q(w)
    if not 0 < h < x or w < 0:
        raise ValueError('require 0 < h < x and w >= 0')
    return clean({x-h:w, x:-2*w, x+h:w})


def add(*measures):
    out = defaultdict(Q)
    for b in measures:
        for x,w in b.items():
            out[x] += w
    return clean(out)


def mu(n):
    if type(n) is not int or n < 1:
        raise ValueError('Mobius requires a positive integer')
    sign, p = 1, 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
        p += 1 if p == 2 else 2
    return -sign if n > 1 else sign


def mobius(D):
    if D < 1:
        raise ValueError('D must be positive')
    return {d:Q(m) for d in range(1,D+1) if (m:=mu(d))}


def transport(b, c):
    out = defaultdict(Q)
    for d,w in c.items():
        if type(d) is not int or d < 1:
            raise ValueError('dilation index must be a positive integer')
        for x,v in b.items():
            out[x/d] += Q(w)*v
    return clean(out)


def witness(c):
    """Construct a cone state disproving positivity of any negative kernel."""
    active = {d:Q(w) for d,w in c.items() if w}
    if any(type(d) is not int or d < 1 for d in active):
        raise ValueError('invalid dilation index')
    d0 = next((d for d,w in sorted(active.items()) if w < 0), None)
    if d0 is None:
        return None
    a = ONE
    h = min([Q(d0,2)] + [Q(abs(d-d0),2) for d in active if d!=d0])
    b = tent(Q(d0), h)
    value = ramp(transport(b, active), a)
    require(cone(b) and value == active[d0]*h/d0 and value < 0, 'invalid witness')
    return b, a, value


def arithmetic_state(b):
    return clean({Q(1,n):Q(w) for n,w in b.items()})


def convolution(c,b):
    out=defaultdict(Q)
    for d,w in c.items():
        for n,v in b.items():
            out[d*n] += Q(w)*Q(v)
    return {n:w for n,w in out.items() if w}


def arithmetic_ramp(b,X):
    X=Q(X)
    if X <= 0:
        raise ValueError('X must be positive')
    return X*ramp(b,ONE/X)


@dataclass(frozen=True)
class Hermitian:
    """[[u, re+i*im], [re-i*im, v]], all entries exact rationals."""
    u: Q = ZERO
    v: Q = ZERO
    re: Q = ZERO
    im: Q = ZERO

    def __add__(self, other):
        return Hermitian(self.u+other.u,self.v+other.v,self.re+other.re,self.im+other.im)

    def scale(self, w):
        return Hermitian(self.u*w,self.v*w,self.re*w,self.im*w)

    def rotate(self, re, im):
        """Conjugate by diag(re+i*im, 1)."""
        re,im=Q(re),Q(im)
        if re*re+im*im != 1:
            raise ValueError('phase must have unit modulus')
        return Hermitian(self.u,self.v,re*self.re-im*self.im,im*self.re+re*self.im)

    def det(self):
        return self.u*self.v-self.re*self.re-self.im*self.im

    def psd(self):
        return self.u>=0 and self.v>=0 and self.det()>=0


def embed(b):
    return {x:Hermitian(w,w,w,ZERO) for x,w in b.items()}


def matrix_ramp(b,a):
    a=Q(a)
    if a<0:
        raise ValueError('ramp threshold must be nonnegative')
    result=Hermitian()
    for x,m in b.items():
        result += m.scale(max(x-a,ZERO))
    return result


def matrix_cone(b):
    # PSD cone is convex: interpolation between consecutive knots stays PSD.
    return all(matrix_ramp(b,a).psd() for a in knots(b))


def phase_transport(b,kernel):
    """kernel[d]=(nonnegative weight, real phase, imaginary phase)."""
    out=defaultdict(Hermitian)
    for d,(w,re,im) in kernel.items():
        w,re,im=Q(w),Q(re),Q(im)
        if type(d) is not int or d<1 or w<0 or re*re+im*im!=1:
            raise ValueError('invalid phase kernel')
        for x,m in b.items():
            out[x/d] += m.rotate(re,im).scale(w)
    return {x:m for x,m in out.items() if m!=Hermitian()}


def signed_lift(b,c):
    return phase_transport(b,{d:(abs(w),1 if w>0 else -1,0) for d,w in c.items() if w})


def require(condition,message):
    if not condition:
        raise AssertionError(message)


def demo(D=12):
    b=arithmetic_state({2:1,3:-3,4:2})
    c=mobius(D)
    scalar=transport(b,c)
    matrix=signed_lift(embed(b),c)
    X=Q(6)
    m=matrix_ramp(matrix,ONE/X).scale(X)
    require(cone(b),'input must belong to scalar cone')
    require(arithmetic_ramp(b,X)==0,'unexpected input ramp')
    require(arithmetic_ramp(scalar,X)==-Q(1,2),'counterexample failed')
    require(matrix_cone(matrix),'matrix repair failed')
    return {'protocol':'Hardy x Ramanujan', 'D':D,'X':str(X),
            'input_ramp':str(arithmetic_ramp(b,X)), 'scalar_mobius_ramp':str(arithmetic_ramp(scalar,X)),
            'matrix_ramp':[[str(m.u),str(m.re)],[str(m.re),str(m.v)]],
            'determinant':str(m.det()),'matrix_cone':'PASS',
            'actual_theta_lift':'NOT IMPLEMENTED','RH':'UNRESOLVED'}


def selftest(trials=100,seed=20261203):
    rng=random.Random(seed)
    require(trials>=1,'trials must be positive')
    demo()
    counts={k:0 for k in ('input_cone','positive_transport','negative_kernel_witness','matrix_repair','signed_recovery','dirichlet_convolution','complex_phase','dilation_identity','general_matrix_input')}
    for _ in range(trials):
        b=add(*(tent(Q(rng.randint(3,15),10),Q(rng.randint(1,2),10),rng.randint(1,4)) for j in range(2)),{Q(1, rng.randint(1,9)):Q(rng.randint(1,3))})
        require(cone(b),'input cone'); counts['input_cone']+=1
        c=mobius(rng.randint(3,8)); pos={d:abs(w) for d,w in c.items()}
        positive=transport(b,pos); scalar=transport(b,c)
        require(cone(positive),'positive transport'); counts['positive_transport']+=1
        w=witness(c); require(w is not None,'missing negative kernel witness'); counts['negative_kernel_witness']+=1
        matrix=signed_lift(embed(b),c)
        require(matrix_cone(matrix),'matrix repair'); counts['matrix_repair']+=1
        for a in knots(matrix,positive,scalar):
            m=matrix_ramp(matrix,a)
            require(m.u==m.v==ramp(positive,a) and m.re==ramp(scalar,a) and m.im==0,'signed recovery')
            require(ramp(scalar,a)==sum((weight/d*ramp(b,d*a) for d,weight in c.items()),ZERO),'dilation identity')
        counts['signed_recovery']+=1; counts['dilation_identity']+=1
        seq={n:rng.randint(-4,4) for n in range(1,9)}
        require(transport(arithmetic_state(seq),c)==arithmetic_state(convolution(c,seq)),'Dirichlet convolution'); counts['dirichlet_convolution']+=1
        # Rational unit phases: exact toy phases, not computed Gauss sums.
        phases=[(ONE,ZERO),(ZERO,ONE),(Q(3,5),Q(4,5)),(-ONE,ZERO)]
        kernel={d:(abs(w),*rng.choice(phases)) for d,w in c.items()}
        ph=phase_transport(embed(b),kernel)
        require(matrix_cone(ph),'complex phase positivity')
        for a in knots(ph,positive):
            m=matrix_ramp(ph,a)
            r=sum((w/d*re*ramp(b,d*a) for d,(w,re,im) in kernel.items()),ZERO)
            i=sum((w/d*im*ramp(b,d*a) for d,(w,re,im) in kernel.items()),ZERO)
            require(m.u==m.v==ramp(positive,a) and m.re==r and m.im==i,'complex phase recovery')
        counts['complex_phase']+=1
        # Unequal diagonals: independent PSD rank-one directions.
        general=defaultdict(Hermitian)
        for x,wgt in b.items():
            general[x]+=Hermitian(4,1,2,0).scale(wgt)
        for x,wgt in tent(Q(1),Q(1,4)).items():
            general[x]+=Hermitian(1,1,0,1).scale(wgt)
        require(matrix_cone(general) and matrix_cone(phase_transport(general,kernel)),'general matrix input'); counts['general_matrix_input']+=1
    # Reject a non-unit phase; test nonnegative kernels have no witness.
    try:
        phase_transport(embed({ONE:ONE}),{1:(1,1,1)})
    except ValueError:
        pass
    else:
        raise AssertionError('non-unit phase accepted')
    require(witness({1:1,2:2}) is None,'positive kernel witness')
    return {'status':'PASS','seed':seed,'trials':trials,'passed_by_category':counts,'negative_control':'PASS','proof_scope':'finite rational transport','RH':'UNRESOLVED'}


# =============================================================================
# AUTOMORPHIC LAB: THE DETERMINANT IS NOT IMPRESSED BY THE PRESS RELEASE.
# A mathematical audit laboratory, not an allegation about any researcher.
# =============================================================================
VERSION = '3.0'


def primes_upto(n):
    if not 2 <= n <= 1_000_000:
        raise ValueError('prime limit must be in [2, 1000000]')
    flags = bytearray(b'\x01') * (n+1)
    flags[:2] = b'\x00\x00'
    for p in range(2, math.isqrt(n)+1):
        if flags[p]:
            flags[p*p:n+1:p] = b'\x00' * ((n-p*p)//p+1)
    return [p for p in range(2,n+1) if flags[p]]


def sextic_logs(p):
    # Explicit primitive-root certificate and complete discrete log table.
    if p < 7 or p % 6 != 1 or p not in primes_upto(p):
        raise ValueError('require prime p = 1 mod 6')
    factors = [q for q in primes_upto(p-1) if (p-1)%q == 0]
    g = next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in factors))
    logs = {}
    x = 1
    for j in range(p-1):
        logs[x] = j % 6
        x = x*g % p
    require(len(logs)==p-1 and x==1,'primitive root table')
    return g,logs


# Q(zeta_6, zeta_p). zeta_6^2 = zeta_6 - 1. For p prime >3,
# Phi_p remains irreducible over Q(zeta_6). The canonical representative
# subtracts the last coefficient using 1+x+...+x^(p-1)=0.
# Each coefficient is an exact pair a+b*zeta_6.
ROOT6 = ((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))


def c6mul(x,y):
    a,b=x; c,d=y
    return a*c-b*d, a*d+b*c+b*d


class Cyclotomic:
    def __init__(self,p):
        self.p=p

    def canon(self,v):
        a,b=v[-1]
        return tuple((x-a,y-b) for x,y in v)

    def constant(self,a=0,b=0):
        return ((a,b),)+((0,0),)*(self.p-1)

    def add(self,x,y):
        return tuple((a+c,b+d) for (a,b),(c,d) in zip(x,y))

    def scale(self,x,w):
        return tuple((a*w,b*w) for a,b in x)

    def sub(self,x,y):
        return self.add(x,self.scale(y,-1))

    def mul(self,x,y):
        p=self.p
        out=[[0,0] for _ in range(p)]
        Y=[(j,v) for j,v in enumerate(y) if v!=(0,0)]
        for i,u in enumerate(x):
            if u==(0,0): continue
            for j,v in Y:
                a,b=c6mul(u,v)
                k=(i+j)%p
                out[k][0]+=a; out[k][1]+=b
        return self.canon(out)

    def conj(self,x):
        out=[(0,0)]*self.p
        for i,(a,b) in enumerate(x):
            out[-i%self.p]=(a+b,-b)
        return self.canon(out)

    def gauss(self,logs,k):
        return self.canon([(0,0)]+[ROOT6[(k*logs[x])%6] for x in range(1,self.p)])

    def jacobi(self,logs,k,l):
        a=b=0
        for x in range(2,self.p):
            u,v=ROOT6[(k*logs[x]+l*logs[(1-x)%self.p])%6]
            a+=u; b+=v
        return self.constant(a,b)

    def abs2(self,x):
        return self.mul(x,self.conj(x))


def gauss_prime(p):
    g,logs=sextic_logs(p)
    f=Cyclotomic(p)
    G={k:f.gauss(logs,k) for k in range(1,6)}
    for k in G:
        require(f.abs2(G[k])==f.constant(p),'Gauss norm')
    j=f.jacobi(logs,2,2)
    require(f.mul(G[2],G[2])==f.mul(j,G[4]),'Gauss-Jacobi product')
    require(f.mul(G[2],G[4])==f.constant(p),'cubic conjugate product')
    phase=f.constant(*ROOT6[(-logs[4])%6])
    left=f.mul(G[1],G[4])
    right=f.mul(phase,f.mul(G[2],G[3]))
    require(left==right,'quadratic Hasse-Davenport')
    product=f.mul(G[1],G[2])
    # Derived directly from the two identities above, with exact raw sums.
    require(f.scale(product,p)==f.mul(phase,f.mul(f.mul(f.mul(G[2],G[2]),G[2]),G[3])),'sextic-cubic normalized identity')
    require(f.abs2(product)==f.constant(p*p),'unit product after dividing by p')
    # Feed computed Gauss phases (not toy rational phases) into a local Gram bank.
    z=[f.constant(1),f.scale(product,Q(1,p)),f.scale(f.mul(G[2],G[2]),Q(1,p))]
    for u in z: require(f.abs2(u)==f.constant(1),'phase unit certificate')
    # For a cone-compatible signed state, exact weights are w_d/d*S_B(d*a).
    B=add(tent(Q(2),Q(1,2)),{Q(4):ONE})
    a=Q(1,2)
    weights=[ramp(B,d*a)/d for d in (1,2,3)]
    require(cone(B) and all(w>=0 for w in weights),'Gauss bank input')
    mass=sum(weights,ZERO)
    off=f.constant()
    for w,u in zip(weights,z): off=f.add(off,f.scale(u,w))
    determinant=f.sub(f.constant(mass*mass),f.abs2(off))
    reserve=f.constant()
    for i,k in itertools.combinations(range(len(z)),2):
        reserve=f.add(reserve,f.scale(f.abs2(f.sub(z[i],z[k])),weights[i]*weights[k]))
    require(determinant==reserve,'Gauss Gram pairwise reserve')
    # Positivity certified by sum of nonnegative weights times squared complex norms.
    # This uses the chosen complex embedding; no numerical eigenvalue test needed.
    return {'p':p,'primitive_root':g,'gauss_norms':5,'jacobi':'PASS',
            'hasse_davenport':'PASS','normalized_product':'PASS',
            'phase_bank':'PASS','gram_reserve':'PASS',
            'negative_phase_free_control_rejected':left!=f.mul(G[2],G[3]),
            'gram_weights':[str(w) for w in weights],
            'gram_rank_one':determinant==f.constant()}


def gauss_audit(limit=97):
    if not 7<=limit<=1000: raise ValueError('Gauss limit must be in [7, 1000] (quadratic exact arithmetic)')
    rows=[gauss_prime(p) for p in primes_upto(limit) if p%6==1]
    return {'status':'PASS','limit':limit,'eligible_primes':len(rows),
            'norm_checks':5*len(rows),'phase_free_controls_rejected':sum(r['negative_phase_free_control_rejected'] for r in rows),
            'scope':'finite prime-field identities; not global residue-symbol normalization or Mobius automorphy','rows':rows}


def reflect(k,i,n):
    m=list(k)
    m[i]=(-2-k[i])%n
    for j in (i-1,i+1):
        if 0<=j<len(k): m[j]=(1+k[i]+k[j])%n
    return tuple(m)


def reflection_path(start,path,n):
    k=start; trace=[]
    for i in path:
        require(0<=i<len(k) and k[i]!=n-1,'excluded reflection')
        m=reflect(k,i,n)
        trace.append({'reflection':i+1,'gauss_index':k[i]+1,'from':k,'to':m})
        k=m
    return k,trace


def orbit(start,n):
    paths={start:()}; queue=deque([start])
    while queue:
        k=queue.popleft()
        for i in range(len(k)):
            m=reflect(k,i,n)
            if m not in paths:
                paths[m]=paths[k]+(i,); queue.append(m)
    return paths


def weyl_audit():
    n=6; r=4; start=(0,)*r; target=(3,0,0,1)
    paths=orbit(start,n)
    # Independent shifted-weight permutation enumeration, equation (5).
    def shifted(k):
        f=[0]*(r+1)
        for i in range(r-1,-1,-1): f[i]=f[i+1]+k[i]
        return tuple((f[i]+(r-i))%n for i in range(r+1))
    def project(f):
        return tuple((f[i]-f[i+1]-1)%n for i in range(r))
    independent={project(f) for f in itertools.permutations(shifted(start))}
    require(set(paths)==independent and len(paths)==math.factorial(r+1),'independent orbit agreement')
    relations=0
    for k in itertools.product(range(n),repeat=r):
        for i in range(r):
            require(reflect(reflect(k,i,n),i,n)==k,'involution'); relations+=1
            for j in range(i+1,r):
                if j==i+1:
                    require(reflect(reflect(reflect(k,i,n),j,n),i,n)==reflect(reflect(reflect(k,j,n),i,n),j,n),'braid')
                else:
                    require(reflect(reflect(k,i,n),j,n)==reflect(reflect(k,j,n),i,n),'commutation')
                relations+=1
    candidates=[]
    for path in itertools.product(range(r),repeat=2):
        k,trace=reflection_path(start,path,n)
        if [x['gauss_index'] for x in trace]==[1,2]: candidates.append({'target':k,'trace':trace})
    # The target's orbit is audited independently; outside origin is not vanishing.
    target_orbit=orbit(target,n)
    require(set(target_orbit)=={project(f) for f in itertools.permutations(shifted(target))},'target orbit agreement')
    return {'status':'PASS','cover':n,'rank':r,'origin_orbit_size':len(paths),
            'coxeter_relation_checks':relations,'quoted_diagonal':[4,1,1,1,0],
            'target_adjacent_differences':target,'target_in_origin_orbit':target in paths,
            'target_orbit_size':len(target_orbit),'target_shifted_residues':shifted(target),
            'two_step_cubic_sextic_candidates':candidates,
            'interpretation':'Equation (5) adjacent-difference model only. No claim of vanishing or error in the quoted Whittaker formula; convention, base coefficient and q factors require reconciliation.'}


def prime_ramp_audit(limit=10000):
    if not 10<=limit<=100000: raise ValueError('ramp limit must be in [10, 100000]')
    pp=[]
    for p in primes_upto(limit):
        n=p
        while n<=limit: pp.append((n,p)); n*=p
    pp.sort()
    grid=sorted({2,3,5,10,limit,*[10**j for j in range(1,len(str(limit))) if 10**j<=limit],*[max(2,limit*j//16) for j in range(1,17)]})
    # Float diagnostics separate from the exact coefficient certificates.
    rows=[]; h=0; A=0.; C=0.
    for X in grid:
        while h<len(pp) and pp[h][0]<=X:
            n,p=pp[h]; A+=math.log(p)/n; C+=math.log(p); h+=1
        direct=math.fsum(math.log(p)*(X/n-1) for n,p in pp[:h])
        recurrent=X*A-C
        require(math.isclose(direct,recurrent,rel_tol=1e-10,abs_tol=1e-9),'prime ramp float cross-check')
        E=direct-X*math.log(X)+(1+0.5772156649015329)*X
        rows.append({'X':X,'centered_ramp_approx':E,'E_over_sqrt_X_approx':E/math.sqrt(X)})
    # Exact coefficient of each log(p) in the ramp, on a bounded prefix.
    small=min(limit,100); exact_checks=0
    for p in primes_upto(small):
        seq={n:1 for n,q in pp if q==p and n<=small}
        B=arithmetic_state(seq)
        for X in range(1,small+1):
            expected=sum((Q(X,n)-1 for n in seq if n<=X),ZERO)
            require(arithmetic_ramp(B,X)==expected,'prime ramp exact log coefficient'); exact_checks+=1
    # Mellin of a finite arithmetic ramp: integral from n to infinity,
    # n^-s/(s(s-1)), checked via the two antiderivative terms independently.
    mellin_checks=0
    for s in range(2,9):
        for n in range(1,65):
            integral=Q(1,(s-1)*n**s)-Q(1,s*n**s)
            require(integral==Q(1,s*(s-1)*n**s),'Mellin finite kernel'); mellin_checks+=1
    return {'status':'PASS','limit':limit,'prime_powers':len(pp),'exact_log_coefficient_checks':exact_checks,
            'finite_mellin_checks':mellin_checks,'diagnostic_only':True,'rows':rows,
            'RH':'UNRESOLVED','obligation':'Uniform centered ramp O_epsilon(X^(1/2+epsilon)); finite samples cannot establish it.'}


def cancellation_audit():
    # Equal-diagonal phase transport has an exact variance reserve.
    B={Q(4):ONE}; a=Q(1,2)
    phases={1:(ONE,ONE,ZERO),2:(ONE,-ONE,ZERO),3:(ONE,Q(3,5),Q(4,5))}
    M=matrix_ramp(phase_transport(embed(B),phases),a)
    weights={d:w/d*ramp(B,d*a) for d,(w,_,_) in phases.items()}
    reserve=ZERO
    for d,e in itertools.combinations(phases,2):
        _,x,y=phases[d]; _,u,v=phases[e]
        reserve+=weights[d]*weights[e]*((x-u)**2+(y-v)**2)
    require(M.det()==reserve and reserve>0,'variance reserve')
    # Universal strict contraction impossible: isolate a single active dilation.
    T=tent(Q(2),Q(1,4)); c={1:ONE,2:-ONE,3:ONE}
    isolated=matrix_ramp(signed_lift(embed(T),c),ONE)
    require(isolated.u>0 and abs(isolated.re)==isolated.u and isolated.det()==0,'sharpness witness')
    return {'status':'PASS','variance_reserve':str(reserve),'isolated_determinant':str(isolated.det()),
            'sharpness_ratio':'1','universal_strict_contraction':'FALSIFIED',
            'interpretation':'PSD gives domination. Pairwise phase diversity with overlapping nonzero weights is needed for strict improvement.'}


def automorphic_audit(trials=100,seed=20261203,gauss_limit=97,ramp_limit=10000):
    return {'version':VERSION,'protocol':'Hardy x Ramanujan | Automorphic audit',
            'parameters':dict(trials=trials,seed=seed,gauss_limit=gauss_limit,ramp_limit=ramp_limit),
            'hardy_scalar_challenge':demo(),'ramanujan_regression':selftest(trials,seed),
            'gauss_cyclotomic':gauss_audit(gauss_limit),'weyl_traversal':weyl_audit(),
            'phase_reserve':cancellation_audit(),'prime_ramp':prime_ramp_audit(ramp_limit),
            'obligations':{'global_whittaker_normalization':'UNRESOLVED','actual_theta_lift_intertwiner':'NOT IMPLEMENTED',
                           'quantitative_orthogonality':'UNRESOLVED','RH':'UNRESOLVED'},
            'status':'PASS_SCOPED_AUDIT'}


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def seal(report):
    # The source digest binds the exact standalone implementation.
    body={'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'report':report}
    return {'body':body,'pin':digest(body)}


# =============================================================================
# INFINITE MATRIX CONE | exact Gaussian rational linear algebra
# =============================================================================
@dataclass(frozen=True)
class C:
    """Q(i), deliberately separate from Python's floating-point complex type."""
    re: Q = ZERO
    im: Q = ZERO

    def __post_init__(self):
        object.__setattr__(self, 're', Q(self.re))
        object.__setattr__(self, 'im', Q(self.im))

    def __add__(self, other):
        b = z(other)
        return C(self.re+b.re, self.im+b.im)
    __radd__ = __add__

    def __neg__(self):
        return C(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-z(other))

    def __rsub__(self, other):
        return z(other) + (-self)

    def __mul__(self, other):
        b = z(other)
        return C(self.re*b.re-self.im*b.im, self.re*b.im+self.im*b.re)
    __rmul__ = __mul__

    def __truediv__(self, other):
        b = z(other)
        n = b.norm2()
        if not n: raise ZeroDivisionError('zero Gaussian rational')
        a = self*b.conj()
        return C(a.re/n, a.im/n)

    def conj(self):
        return C(self.re, -self.im)

    def norm2(self):
        return self.re*self.re + self.im*self.im

    def __bool__(self):
        return bool(self.re or self.im)

    def wire(self):
        return [str(self.re), str(self.im)]


def rational(x):
    if isinstance(x, bool) or not isinstance(x, (int, str, Q)):
        raise ValueError('use integer or rational string, not float/bool')
    return Q(x)


def z(x):
    if isinstance(x, C): return x
    if isinstance(x, (list, tuple)) and len(x) == 2:
        return C(rational(x[0]), rational(x[1]))
    return C(rational(x))


def mat(A):
    if not isinstance(A, (list, tuple)) or not A or not A[0]:
        raise ValueError('matrix must be nonempty')
    if any(len(row) != len(A[0]) for row in A): raise ValueError('ragged matrix')
    return [[z(x) for x in row] for row in A]


def zeros(m, n):
    return [[C() for _ in range(n)] for _ in range(m)]


def eye(n):
    return [[C(int(i==j)) for j in range(n)] for i in range(n)]


def adj(A):
    return [[A[i][j].conj() for i in range(len(A))] for j in range(len(A[0]))]


def mm(A, B):
    if len(A[0]) != len(B): raise ValueError('incompatible dimensions')
    return [[sum((a*b for a,b in zip(row,col)), C()) for col in zip(*B)] for row in A]


def mplus(A, B):
    if len(A)!=len(B) or len(A[0])!=len(B[0]): raise ValueError('shape mismatch')
    return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]


def mscale(A, t):
    return [[a*t for a in row] for row in A]


def mshift(A, t):
    return mplus(A, mscale(eye(len(A)), t))


def wire(A):
    return [[a.wire() for a in row] for row in A]


def hermitian(A):
    if len(A)!=len(A[0]) or A!=adj(A): raise ValueError('expected Hermitian square matrix')
    return A


def quadratic(A, v):
    col = [[x] for x in v]
    x = mm(adj(col), mm(A,col))[0][0]
    require(x.im==0, 'nonreal Hermitian quadratic form')
    return x.re


def determinant(A):
    """Exact pivoted Gaussian elimination (also checks basis invertibility)."""
    A = [row[:] for row in A]; n=len(A); d=C(1)
    if n!=len(A[0]): raise ValueError('square matrix required')
    for k in range(n):
        p=next((i for i in range(k,n) if A[i][k]), None)
        if p is None: return C()
        if p!=k: A[p],A[k]=A[k],A[p]; d=-d
        t=A[k][k]; d=d*t
        for i in range(k+1,n):
            u=A[i][k]/t
            for j in range(k+1,n): A[i][j]=A[i][j]-u*A[k][j]
            A[i][k]=C()
    return d


def psd_produce(A):
    """Construct congruence basis for PSD, or an explicit negative vector.

    Eliminate positive pivots on a basis. A zero diagonal with nonzero coupling
    gives a two-coordinate negative witness. No tolerance, no eigenvalue guess.
    """
    A=hermitian(mat(A)); n=len(A); V=eye(n)
    def col(j): return [V[i][j] for i in range(n)]
    def neg(v):
        value=quadratic(A,v)
        require(value<0,'negative witness construction')
        return {'kind':'negative_vector','vector':[a.wire() for a in v],'value':str(value)}
    for k in range(n):
        H=mm(adj(V),mm(A,V))
        bad=next((i for i in range(k,n) if H[i][i].re<0),None)
        if bad is not None: return neg(col(bad))
        p=next((i for i in range(k,n) if H[i][i].re>0),None)
        if p is None:
            for i in range(k,n):
                for j in range(i+1,n):
                    if H[i][j]:
                        t=-H[i][j].conj()
                        return neg([x+t*y for x,y in zip(col(i),col(j))])
            break
        for row in V: row[k],row[p]=row[p],row[k]
        H=mm(adj(V),mm(A,V)); d=H[k][k].re
        for j in range(k+1,n):
            t=H[k][j]/d
            for i in range(n): V[i][j]=V[i][j]-V[i][k]*t
    H=mm(adj(V),mm(A,V))
    return {'kind':'psd_congruence','basis':wire(V),'diagonal':[str(H[i][i].re) for i in range(n)]}


def psd_verify(A, cert):
    """Verifier does not call the producer or trust its pivot choices."""
    A=hermitian(mat(A)); n=len(A)
    if cert['kind']=='negative_vector':
        v=[z(a) for a in cert['vector']]
        return len(v)==n and quadratic(A,v)==rational(cert['value'])<0
    if cert['kind']!='psd_congruence': return False
    V=mat(cert['basis']); d=[rational(x) for x in cert['diagonal']]
    if len(V)!=n or len(V[0])!=n or len(d)!=n or not determinant(V) or min(d)<0: return False
    return mm(adj(V),mm(A,V))==[[C(d[i] if i==j else 0) for j in range(n)] for i in range(n)]


def checked_psd(A):
    c=psd_produce(A)
    require(psd_verify(A,c),'independent matrix certificate verification')
    return c


def matrix_atoms(raw):
    """JSON list of {q, matrix}. Combine duplicates, reject empty support."""
    out={}; n=None
    for row in raw:
        q=rational(row['q']); A=hermitian(mat(row['matrix']))
        if q<=0: raise ValueError('positive spectral coordinates required')
        if n is None: n=len(A)
        if len(A)!=n: raise ValueError('inconsistent matrix dimension')
        out[q]=mplus(out.get(q,zeros(n,n)),A)
    if not out: raise ValueError('nonempty atomic measure required')
    return out


def atoms_wire(B):
    return [{'q':str(q),'matrix':wire(A)} for q,A in sorted(B.items())]


def nramp(B,a):
    a=Q(a)
    if a<0: raise ValueError('nonnegative threshold required')
    n=len(next(iter(B.values())))
    out=zeros(n,n)
    for q,A in B.items(): out=mplus(out,mscale(A,max(q-a,ZERO)))
    return out


def ncone_produce(B):
    rows=[]
    for a in knots(B):
        c=checked_psd(nramp(B,a)); rows.append({'a':str(a),'certificate':c})
        if c['kind']=='negative_vector': return {'kind':'outside_cone','knots':rows[-1:]}
    return {'kind':'inside_cone','knots':rows}


def ncone_verify(B, cert):
    rows=cert['knots']; thresholds=[rational(x['a']) for x in rows]
    if cert['kind']=='outside_cone':
        return (len(rows)==1 and thresholds[0] in knots(B) and rows[0]['certificate']['kind']=='negative_vector'
                and psd_verify(nramp(B,thresholds[0]),rows[0]['certificate']))
    return (cert['kind']=='inside_cone' and thresholds==knots(B) and
            all(r['certificate']['kind']=='psd_congruence' and psd_verify(nramp(B,a),r['certificate']) for a,r in zip(thresholds,rows)))


def kraus_transport(B, operations):
    """Finite sum of K B(q) K* at q/d; rectangular K permitted."""
    out={}; n=len(next(iter(B.values()))); output_dim=None
    for op in operations:
        d=op['d']; K=mat(op['K'])
        if type(d)!=int or d<1 or len(K[0])!=n: raise ValueError('bad Kraus operator')
        m=len(K)
        if output_dim is None: output_dim=m
        if m!=output_dim: raise ValueError('output dimensions differ')
        for q,A in B.items():
            x=q/d
            out[x]=mplus(out.get(x,zeros(m,m)),mm(K,mm(A,adj(K))))
    if not out: raise ValueError('at least one Kraus operator required')
    return out


def matrix_lab(seed=20261203,trials=20):
    if not 1<=trials<=10000: raise ValueError('matrix trials must be 1..10000')
    rng=random.Random(seed); counts=defaultdict(int)
    for i in range(trials):
        n=2+i%4
        V=[[C(rng.randint(-2,2),rng.randint(-2,2)) for _ in range(2)] for _ in range(n)]
        A=mm(V,adj(V)); good=checked_psd(A)
        require(good['kind']=='psd_congruence','Gram PSD'); counts['gram']+=1
        bad=checked_psd(mshift(mscale(A,-1),-1)); require(bad['kind']=='negative_vector','negative matrix'); counts['negative']+=1
        # Zero diagonal and nonzero imaginary coupling (hard singular case).
        X=[[C(),C(0,1)],[C(0,-1),C()]]
        require(checked_psd(X)['kind']=='negative_vector','zero-pivot witness'); counts['zero_pivot']+=1
        B={q:mscale(A,w) for q,w in tent(Q(2),Q(1,2)).items()}
        c=ncone_produce(B); require(c['kind']=='inside_cone' and ncone_verify(B,c),'continuum input'); counts['continuum_input']+=1
        ops=[{'d':d,'K':wire([[C(rng.randint(-1,1),rng.randint(-1,1)) for _ in range(n)] for _ in range(3)])} for d in (1,2)]
        T=kraus_transport(B,ops); c=ncone_produce(T)
        require(c['kind']=='inside_cone' and ncone_verify(T,c),'Kraus positivity'); counts['kraus_continuum']+=1
        # At all target knots independently reconstruct the dilation identity.
        for a in knots(T):
            M=zeros(3,3)
            for op in ops:
                d=op['d']; K=mat(op['K'])
                M=mplus(M,mscale(mm(K,mm(nramp(B,d*a),adj(K))),Q(1,d)))
            require(M==nramp(T,a),'Kraus ramp identity')
        counts['kraus_identity']+=1
        forged=dict(good,diagonal=['-1']*n)
        require(not psd_verify(A,forged),'forged certificate accepted'); counts['forgery_rejection']+=1
    return {'status':'PASS','trials':trials,'counts':dict(counts),'scope':'finite atomic Hermitian measures, exact full half-line certificates'}

# =============================================================================
# INFINITE HORIZON | explicit tail certificates, no numerical extrapolation
# =============================================================================
def geometric_tail(B, ratio, cutoff, dilation=2):
    """Infinite sum_j ratio^j (D_{dilation^-j})_*B. Bound ramp error in
    operator norm by first absolute moment using entrywise l1 >= spectral norm.
    If B is in cone and ratio >= 0, every partial sum and limit are PSD.
    """
    ratio=rational(ratio)
    if not 0<=ratio<1 or type(cutoff)!=int or cutoff<0 or dilation<2:
        raise ValueError('require 0 <= ratio < 1, cutoff >= 0, dilation >= 2')
    if type(dilation)!=int: raise ValueError('integer dilation required')
    M=sum((q*sum((abs(a.re)+abs(a.im) for row in A for a in row),ZERO) for q,A in B.items()),ZERO)
    norm_ratio=ratio/dilation
    tail=M*norm_ratio**cutoff/(1-norm_ratio)
    cert=ncone_produce(B); require(ncone_verify(B,cert),'base certificate')
    return {'kind':'geometric_matrix_series','ratio':str(ratio),'cutoff':cutoff,'dilation':dilation,
            'first_absolute_moment_bound':str(M),'uniform_ramp_operator_error_bound':str(tail),
            'infinite_cone_preservation':cert['kind']=='inside_cone','base_certificate':cert,
            'scope':'fixed finite matrix dimension; infinite atomic expansion, not infinite-dimensional Hilbert space'}


def zeta_interval(s,N):
    """Rigorous integral-test enclosure, integer s>1, rational endpoints."""
    if type(s)!=int or type(N)!=int or not 2<=s<=30 or not 1<=N<=3000:
        raise ValueError('require integer 2 <= s <= 30, 1 <= N <= 3000')
    partial=sum((Q(1,k**s) for k in range(1,N+1)),ZERO)
    lo=partial+Q(1,(s-1)*(N+1)**(s-1)); hi=partial+Q(1,(s-1)*N**(s-1))
    return {'s':s,'N':N,'lower':str(lo),'upper':str(hi),'width':str(hi-lo),'method':'integral test, exact rational endpoints'}


def log_interval(x,terms=30):
    """For rational x>0, atanh expansion with a uniform geometric remainder."""
    x=rational(x)
    if x<=0 or not 1<=terms<=1000: raise ValueError('invalid log interval arguments')
    t=(x-1)/(x+1)
    v=2*sum((t**(2*k+1)/ (2*k+1) for k in range(terms)),ZERO)
    e=2*abs(t)**(2*terms+1)/((2*terms+1)*(1-t*t))
    return v-e,v+e


def mellin_interval(b,s,terms=30):
    """For finite b_n, exact value at integer s>1. Finite Dirichlet polynomial
    times 1/[s(s-1)] also defines a meromorphic continuation to C.
    """
    if type(s)!=int or s<=1: raise ValueError('integer s>1 for exact integral')
    if any(type(n)!=int or n<1 for n in b): raise ValueError('positive integer support')
    v=sum((Q(w)/n**s for n,w in b.items()),ZERO)/ (s*(s-1))
    return {'value':str(v),'s':s,'formula':'sum b_n n^(-s) / (s(s-1))',
            'continuation':'meromorphic on C, possible simple poles at 0 and 1 for finite support',
            'residue_at_0':str(-sum((Q(w) for w in b.values()),ZERO)),
            'residue_at_1':str(sum((Q(w)/n for n,w in b.items()),ZERO))}


def flint_zeta(real,imag,bits=128):
    """Optional trusted-library enclosure, not an independent proof checker."""
    re=rational(real); im=rational(imag)
    if re==1 and im==0: raise ValueError('zeta has a pole at 1')
    if not 32<=bits<=4096: raise ValueError('precision must be 32..4096 bits')
    try:
        from flint import arb, acb, ctx, fmpq
    except ImportError:
        return {'status':'BACKEND_UNAVAILABLE','install':'python-flint','certificate':None}
    old=ctx.prec
    try:
        ctx.prec=bits
        s=acb(arb(fmpq(re.numerator,re.denominator)),arb(fmpq(im.numerator,im.denominator)))
        v=s.zeta()
        return {'status':'BALL_ENCLOSURE' if v.is_finite() else 'INDETERMINATE',
                's':[str(re),str(im)],'bits':bits,'ball':str(v),'backend':'python-flint/Arb',
                'scope':'trusted library enclosure at a point; not a zero proof or independent certificate'}
    finally: ctx.prec=old

# =============================================================================
# AUTOMORPHIC ENGINE | characters, Hecke coefficients, theta model, traversal
# =============================================================================
def prime_logs(p):
    if p<3 or p not in primes_upto(p): raise ValueError('odd prime required')
    factors=[q for q in primes_upto(p-1) if (p-1)%q==0]
    g=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in factors))
    log={}; x=1
    for j in range(p-1): log[x]=j; x=x*g%p
    require(len(log)==p-1 and x==1,'character log table')
    return g,log


def character_lab(p=31):
    if not 3<=p<=101: raise ValueError('character lab prime <= 101')
    g,L=prime_logs(p); m=p-1; checks=0
    # Exact roots of unity are represented by exponents mod p-1; 0 has None.
    for k in range(m):
        for a,b in itertools.product(range(1,p),repeat=2):
            require(k*L[a*b%p]%m==(k*L[a]+k*L[b])%m,'character multiplicativity'); checks+=1
    # Orthogonality via integer residue histogram for root-of-unity sums.
    # A nontrivial character has uniform multiplicities on its image subgroup.
    for k in range(1,m):
        h=math.gcd(k,m); hist=defaultdict(int)
        for j in L.values(): hist[k*j%m]+=1
        require(set(hist)==set(range(0,m,h)) and set(hist.values())=={h},'character orthogonality')
    return {'prime':p,'primitive_root':g,'characters':m,'multiplicativity_checks':checks,'orthogonality_checks':m-1,
            'representation':'root-of-unity exponents; zero character value on multiples of p'}


def hecke(a,p,k):
    """Trivial character, level-one T_p coefficient model; input a[0..N].
    Return only the prefix justified by input (never assume missing terms zero).
    """
    if type(p)!=int or p<2 or p not in primes_upto(p) or type(k)!=int or k<1: raise ValueError('prime p and positive integer weight')
    N=len(a)-1
    return [a[p*n]+(p**(k-1)*a[n//p] if n%p==0 else 0) for n in range(N//p+1)]


def hecke_lab(N=180,k=4):
    if not 30<=N<=10000 or not 2<=k<=16: raise ValueError('invalid Hecke lab size or weight')
    a=[Q(1)]+[Q(sum(d**(k-1) for d in range(1,n+1) if n%d==0)) for n in range(1,N+1)]
    # constant term of this toy normalization also satisfies T_p eigenvalue.
    rows=[]
    for p in (2,3,5):
        b=hecke(a,p,k); ev=1+p**(k-1)
        require(b==[ev*x for x in a[:len(b)]],'divisor-sum eigenvalue')
        rows.append({'p':p,'eigenvalue':ev,'prefix':len(b)})
    require(hecke(hecke(a,2,k),3,k)==hecke(hecke(a,3,k),2,k),'Hecke commutation')
    # Finite unary theta series: count square exponents exactly.
    theta=[0]*(N+1)
    for x in range(-math.isqrt(N),math.isqrt(N)+1): theta[x*x]+=1
    require(theta[0]==1 and sum(theta)==2*math.isqrt(N)+1,'theta count')
    return {'status':'PASS','hecke':rows,'commuting_prefix':N//6+1,'theta_nonzero':sum(bool(x) for x in theta),
            'scope':'formal q-expansion operators and unary theta coefficients; no modularity or metaplectic lift certified'}


def traversal(start,target,n=6,max_states=100000):
    """Budgeted shortest path in the finite modular Weyl state graph."""
    if not 1<=max_states<=1000000: raise ValueError('traversal budget 1..1000000')
    if not 2<=n<=30 or not 1<=len(start)<=8 or len(start)!=len(target): raise ValueError('unsupported Weyl shape')
    start=tuple(int(x)%n for x in start); target=tuple(int(x)%n for x in target)
    parent={start:None}; queue=deque([start])
    while queue:
        a=queue.popleft()
        if a==target:
            path=[]; x=a
            while parent[x] is not None: x,i=parent[x]; path.append(i)
            path.reverse(); end,trace=reflection_path(start,path,n)
            require(end==target,'path replay')
            return {'status':'FOUND','path':path,'trace':trace,'visited':len(parent),'optimality':'BFS shortest in this graph'}
        for i in range(len(a)):
            b=reflect(a,i,n)
            if b not in parent:
                if len(parent)>=max_states: return {'status':'BUDGET','visited':len(parent)}
                parent[b]=(a,i); queue.append(b)
    return {'status':'UNREACHABLE_IN_MODEL','visited':len(parent)}

# =============================================================================
# SPECTRAL ORACLE | typed conjectures, Hardy Absolute, Ramanujan Recursive
# =============================================================================
# The kernel never treats arbitrary text, a model response, a hash, or a
# successful numerical sample as a theorem. Unknown statement types stay open.
SUPPORTED = ('scalar_kernel', 'matrix_psd', 'matrix_cone', 'polynomial_identity',
             'phase_bound', 'geometric_sum', 'hecke_eigenvalue', 'strict_contraction')


def scalar_kernel(raw):
    c={}
    for d,w in raw.items():
        n=int(d)
        if n<1 or str(n)!=str(d) or n in c: raise ValueError('canonical positive integer kernel indices required')
        c[n]=rational(w)
    return {n:w for n,w in c.items() if w}


def scalar_wire(b):
    return {str(q):str(w) for q,w in sorted(b.items())}


def poly_trim(a):
    a=[rational(x) for x in a]
    while a and a[-1]==0: a.pop()
    return a


def poly_add(a,b):
    a,b=poly_trim(a),poly_trim(b); n=max(len(a),len(b))
    return poly_trim([(a[i] if i<len(a) else ZERO)+(b[i] if i<len(b) else ZERO) for i in range(n)])


def poly_mul(a,b):
    a,b=poly_trim(a),poly_trim(b)
    if not a or not b: return []
    if len(a)*len(b)>100000: raise ValueError('polynomial work budget exceeded')
    c=[ZERO]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return poly_trim(c)


def poly_expr(expr,depth=0):
    if depth>20: raise ValueError('polynomial nesting budget')
    if isinstance(expr,list): return poly_trim(expr)
    if not isinstance(expr,dict): raise ValueError('expected coefficient list or expression')
    op=expr['op']; args=expr['args']
    if op not in ('add','mul') or not 1<=len(args)<=32: raise ValueError('unsupported polynomial operation')
    c=[ZERO] if op=='add' else [ONE]
    for a in args: c=(poly_add if op=='add' else poly_mul)(c,poly_expr(a,depth+1))
    return c


def phase_data(claim):
    ts=[rational(x) for x in claim['weights']]; zs=[z(x) for x in claim['phases']]
    rho=rational(claim['rho'])
    if len(ts)!=len(zs) or not ts or min(ts)<0 or any(u.norm2()!=1 for u in zs) or not 0<=rho<=1:
        raise ValueError('nonnegative weights, unit phases, rho in [0,1] required')
    A=sum(ts,ZERO); B=sum((t*u for t,u in zip(ts,zs)),C()); R=A*A-B.norm2()
    return ts,zs,rho,A,B,R


def propose(claim):
    kind=claim['kind']
    if kind=='scalar_kernel':
        c=scalar_kernel(claim['kernel']); w=witness(c)
        if w is None: return {'rule':'positive_kernel','verdict':'PROVED'}
        b,a,v=w
        return {'rule':'negative_kernel_witness','verdict':'REFUTED','state':scalar_wire(b),'a':str(a),'value':str(v)}
    if kind=='matrix_psd':
        cert=checked_psd(claim['matrix'])
        return {'rule':'matrix_quadratic','verdict':'PROVED' if cert['kind']=='psd_congruence' else 'REFUTED','certificate':cert}
    if kind=='matrix_cone':
        B=matrix_atoms(claim['atoms']); cert=ncone_produce(B)
        return {'rule':'ramp_breakpoints','verdict':'PROVED' if cert['kind']=='inside_cone' else 'REFUTED','certificate':cert}
    if kind=='polynomial_identity':
        a,b=poly_expr(claim['left']),poly_expr(claim['right'])
        return {'rule':'coefficient_identity','verdict':'PROVED' if a==b else 'REFUTED','left':list(map(str,a)),'right':list(map(str,b))}
    if kind=='phase_bound':
        ts,zs,rho,A,B,R=phase_data(claim)
        pair=sum((ts[i]*ts[j]*(zs[i]-zs[j]).norm2() for i,j in itertools.combinations(range(len(ts)),2)),ZERO)
        require(R==pair,'phase reserve identity')
        return {'rule':'phase_variance','verdict':'PROVED' if B.norm2()<=rho*rho*A*A else 'REFUTED',
                'mass':str(A),'phase_sum':B.wire(),'reserve':str(R),'bound_squared':str(rho*rho*A*A)}
    if kind=='geometric_sum':
        r=rational(claim['ratio']); total=rational(claim['sum'])
        converges=abs(r)<1
        return {'rule':'geometric_series','verdict':'PROVED' if converges and total==1/(1-r) else 'REFUTED',
                'converges':converges,'exact_sum':str(1/(1-r)) if converges else None}
    if kind=='hecke_eigenvalue':
        a=[rational(x) for x in claim['coefficients']]; p=claim['p']; k=claim['weight']; lam=rational(claim['eigenvalue'])
        if len(a)<p+1: raise ValueError('need at least one positive-index output coefficient')
        b=hecke(a,p,k); errors=[x-lam*y for x,y in zip(b,a)]
        return {'rule':'hecke_prefix','verdict':'REFUTED' if any(errors) else 'PROVED','residuals':list(map(str,errors)),'prefix':len(b)}
    if kind=='strict_contraction':
        rho=rational(claim['rho']); c=scalar_kernel(claim['kernel'])
        if not c or not 0<=rho<1: raise ValueError('nonzero signed kernel, 0 <= rho < 1 required')
        d=min(c); h=min([Q(d,2)]+[Q(abs(e-d),2) for e in c if e!=d]); b=tent(Q(d),h)
        return {'rule':'isolated_dilation','verdict':'REFUTED','state':scalar_wire(b),'a':'1'}
    return {'rule':'unsupported','verdict':'UNRESOLVED','reason':'No trusted rule for this statement type'}


def hardy_verify(claim, cert):
    """Recheck supplied evidence without calling propose(). Proof rules are
    mathematical domain rules, not a general formal logic or trusted Lean kernel.
    """
    try:
        k=claim['kind']; rule=cert['rule']; v=cert['verdict']
        if k=='scalar_kernel':
            c=scalar_kernel(claim['kernel'])
            if rule=='positive_kernel': return v=='PROVED' and all(w>=0 for w in c.values())
            if rule!='negative_kernel_witness' or v!='REFUTED': return False
            b=clean({rational(q):rational(w) for q,w in cert['state'].items()}); a=rational(cert['a'])
            return cone(b) and ramp(transport(b,c),a)==rational(cert['value'])<0
        if k=='matrix_psd' and rule=='matrix_quadratic':
            c=cert['certificate']; return v==('PROVED' if c['kind']=='psd_congruence' else 'REFUTED') and psd_verify(claim['matrix'],c)
        if k=='matrix_cone' and rule=='ramp_breakpoints':
            c=cert['certificate']; return v==('PROVED' if c['kind']=='inside_cone' else 'REFUTED') and ncone_verify(matrix_atoms(claim['atoms']),c)
        if k=='polynomial_identity' and rule=='coefficient_identity':
            a,b=poly_expr(claim['left']),poly_expr(claim['right'])
            return cert['left']==list(map(str,a)) and cert['right']==list(map(str,b)) and v==('PROVED' if a==b else 'REFUTED')
        if k=='phase_bound' and rule=='phase_variance':
            ts,zs,rho,A,B,R=phase_data(claim)
            # Independent expansion into pairwise phase differences.
            pair=sum((ts[i]*ts[j]*(zs[i]-zs[j]).norm2() for i,j in itertools.combinations(range(len(ts)),2)),ZERO)
            return (pair==R==rational(cert['reserve']) and rational(cert['mass'])==A and z(cert['phase_sum'])==B
                    and rational(cert['bound_squared'])==rho*rho*A*A and v==('PROVED' if R>=(1-rho*rho)*A*A else 'REFUTED'))
        if k=='geometric_sum' and rule=='geometric_series':
            r=rational(claim['ratio']); total=rational(claim['sum']); yes=abs(r)<1
            return (cert['converges'] is yes and cert['exact_sum']==(str(ONE/(ONE-r)) if yes else None)
                    and v==('PROVED' if yes and (1-r)*total==1 else 'REFUTED'))
        if k=='hecke_eigenvalue' and rule=='hecke_prefix':
            a=[rational(x) for x in claim['coefficients']]; p=claim['p']; k=claim['weight']; lam=rational(claim['eigenvalue'])
            if type(p)!=int or type(k)!=int or p<2 or p not in primes_upto(p) or k<1 or len(a)<p+1: return False
            vals=[a[p*n]+(p**(k-1)*a[n//p] if n%p==0 else ZERO)-lam*a[n] for n in range((len(a)-1)//p+1)]
            return cert['prefix']==len(vals) and cert['residuals']==list(map(str,vals)) and v==('REFUTED' if any(vals) else 'PROVED')
        if k=='strict_contraction' and rule=='isolated_dilation':
            rho=rational(claim['rho']); c=scalar_kernel(claim['kernel']); b=clean({rational(q):rational(w) for q,w in cert['state'].items()}); a=rational(cert['a'])
            A=ramp(transport(b,{d:abs(w) for d,w in c.items()}),a); C0=ramp(transport(b,c),a)
            return v=='REFUTED' and 0<=rho<1 and cone(b) and A>0 and abs(C0)>rho*A
    except (KeyError,TypeError,ValueError,ZeroDivisionError,AssertionError,IndexError,OverflowError):
        return False
    return False


def repair_claim(claim,cert):
    """Generate a distinct, explicitly labeled candidate; never change the
    original verdict. Some repairs weaken the claim and are not equivalent.
    """
    k=claim['kind']; r=dict(claim)
    if k=='scalar_kernel':
        r['kernel']={str(d):str(abs(w)) for d,w in scalar_kernel(claim['kernel']).items()}
        return r,'absolute kernel; signed information can instead be retained by matrix lift'
    if k=='matrix_psd':
        A=hermitian(mat(claim['matrix']))
        shift=max([ZERO]+[sum((abs(x.re)+abs(x.im) for j,x in enumerate(row) if i!=j),ZERO)-row[i].re for i,row in enumerate(A)])
        r['matrix']=wire(mshift(A,shift))
        return r,'diagonal loading by '+str(shift)+' using Gershgorin row majorants'
    if k=='matrix_cone':
        B=matrix_atoms(claim['atoms']); q=max(B); n=len(B[q]); shift=ZERO
        # Add a PSD atom at largest support. The new ramp covers each knot.
        for a in knots(B):
            if a==q: continue
            A=nramp(B,a)
            need=max([ZERO]+[sum((abs(x.re)+abs(x.im) for j,x in enumerate(row) if i!=j),ZERO)-row[i].re for i,row in enumerate(A)])
            shift=max(shift,need/(q-a))
        B[q]=mshift(B[q],shift); r['atoms']=atoms_wire(B)
        return r,'PSD reserve at maximal spectral coordinate; weight '+str(shift)
    if k=='polynomial_identity':
        r['right']=cert['left']; return r,'correct coefficient expansion, not the original assertion'
    if k=='phase_bound':
        # Smallest feasible dyadic bound on 1/1024 grid, found by exact comparisons.
        _,_,_,A,B,_=phase_data(claim); lo,hi=0,1024
        while lo<hi:
            mid=(lo+hi)//2
            if B.norm2()<=Q(mid,1024)**2*A*A: hi=mid
            else: lo=mid+1
        r['rho']=str(Q(lo,1024)); return r,'least feasible bound on dyadic grid for these fixed phases'
    if k=='geometric_sum' and cert['converges']:
        r['sum']=cert['exact_sum']; return r,'corrected sum in the convergent domain'
    return None,None


def discover(claim,max_repairs=3):
    """A bounded autonomous propose/challenge/repair/verify cycle."""
    c=propose(claim)
    if c['verdict']=='UNRESOLVED': return {'claim':claim,'certificate':c,'verified':False,'repairs':[]}
    require(hardy_verify(claim,c),'Hardy rejected produced certificate')
    # Deliberate opposite verdict must fail; all supported rules are fail-closed.
    forged=dict(c,verdict='REFUTED' if c['verdict']=='PROVED' else 'PROVED')
    require(not hardy_verify(claim,forged),'Hardy accepted flipped verdict')
    repairs=[]; current=claim; seen={digest(claim)}; cc=c
    for _ in range(max_repairs):
        if cc['verdict']!='REFUTED': break
        fixed,why=repair_claim(current,cc)
        if fixed is None or digest(fixed) in seen: break
        seen.add(digest(fixed)); fc=propose(fixed); ok=hardy_verify(fixed,fc)
        require(ok,'repair certificate rejected')
        repairs.append({'claim':fixed,'reason':why,'certificate':fc,'verified':ok,'parent':digest(current)})
        current,cc=fixed,fc
    return {'claim':claim,'claim_id':digest(claim),'certificate':c,'verified':True,
            'adversarial_verdict_flip_rejected':True,'repairs':repairs,
            'scope':'only the declared typed statement; repaired claims are separate statements'}


def discover_verify(report):
    if not hardy_verify(report['claim'],report['certificate']) or report.get('claim_id')!=digest(report['claim']): return False
    current=report['claim']
    for r in report['repairs']:
        if r['parent']!=digest(current) or not hardy_verify(r['claim'],r['certificate']): return False
        current=r['claim']
    return True

# =============================================================================
# ZERO PHI RESEARCH MEMORY | persistent witness geometry + chained ledger
# =============================================================================
# Geometric signatures here are retrieval heuristics, not a physical memory
# substrate or an implementation of the earlier Zero Phi papers.
def signature(claim):
    k=claim.get('kind','unknown'); v=[Q(0)]*len(SUPPORTED)
    if k in SUPPORTED: v[SUPPORTED.index(k)]=ONE
    # Magnitude, sign balance and curvature-like second difference of the
    # canonical numeric feature stream. The signature is not injective.
    nums=[]
    def walk(x):
        if isinstance(x,dict):
            for key in sorted(x): walk(x[key])
        elif isinstance(x,list):
            for a in x: walk(a)
        elif isinstance(x,(int,str)) and not isinstance(x,bool):
            try: nums.append(Q(x))
            except (ValueError,ZeroDivisionError): pass
    walk(claim)
    n=len(nums); scale=ONE+sum(map(abs,nums),ZERO)
    v.extend([Q(n,n+1),sum(nums,ZERO)/scale, sum(map(abs,nums),ZERO)/scale,
              sum((abs(nums[i+2]-2*nums[i+1]+nums[i]) for i in range(n-2)),ZERO)/(4*scale)])
    return list(map(str,v))


def read_json(path):
    path=Path(path)
    if path.stat().st_size>32_000_000: raise ValueError('JSON input exceeds 32 MB budget')
    def pairs(items):
        d={}
        for k,v in items:
            if k in d: raise ValueError('duplicate JSON key: '+k)
            d[k]=v
        return d
    def bad(x): raise ValueError('nonfinite JSON number: '+x)
    return json.loads(path.read_text(encoding='utf8'),object_pairs_hook=pairs,parse_constant=bad)


def write_json(path,obj):
    with Path(path).open('x',encoding='utf8') as f:
        json.dump(obj,f,indent=2,allow_nan=False); f.write('\n')


def ledger_read(path):
    path=Path(path)
    if not path.exists(): return []
    rows=read_json(path); prev='0'*64
    for i,row in enumerate(rows):
        body=row['body']; require(body['index']==i and body['previous']==prev and row['pin']==digest(body),'ledger chain mismatch')
        require(discover_verify(body['report']),'stored evidence no longer verifies')
        require(body['signature']==signature(body['report']['claim']),'memory signature mismatch')
        prev=row['pin']
    return rows


def ledger_add(path,report):
    import os, tempfile
    path=Path(path); rows=ledger_read(path)
    require(discover_verify(report),'only verified discoveries enter memory')
    body={'index':len(rows),'previous':rows[-1]['pin'] if rows else '0'*64,
          'report':report,'signature':signature(report['claim'])}
    row={'body':body,'pin':digest(body)}; rows.append(row)
    # Atomic replace; single-writer design, not a concurrent database.
    fd,tmp=tempfile.mkstemp(prefix=path.name+'.',dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf8') as f:
            json.dump(rows,f,indent=2,allow_nan=False); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
    return {'entries':len(rows),'head_pin':row['pin']}


def ledger_query(path,claim,limit=5,expected_head=None):
    rows=ledger_read(path); head=rows[-1]['pin'] if rows else '0'*64
    if expected_head is not None: require(head==expected_head,'memory head pin mismatch')
    s=list(map(Q,signature(claim))); ranked=[]
    for row in rows:
        d=sum(((x-Q(y))**2 for x,y in zip(s,row['body']['signature'])),ZERO)
        ranked.append((d,row['body']['index'],row['body']['report']))
    ranked.sort(key=lambda x:(x[0],x[1]))
    return {'head_pin':head,'entries':len(rows),'matches':[{'distance_squared':str(d),'index':i,'report':r} for d,i,r in ranked[:limit]],
            'scope':'heuristic geometric retrieval, verified records, single writer; head pin must be trusted separately'}

# =============================================================================
# SPECTRAL MICROSCOPE | exact phase correlations and optimal repair bounds
# =============================================================================
def microscope(claim):
    ts,zs,_,A,B,R=phase_data(claim)
    pairs=[]
    for i,j in itertools.combinations(range(len(ts)),2):
        val=ts[i]*ts[j]*(zs[i]-zs[j]).norm2()
        pairs.append({'i':i,'j':j,'reserve':str(val)})
    pairs.sort(key=lambda x:-Q(x['reserve']))
    require(sum((Q(x['reserve']) for x in pairs),ZERO)==R,'microscope expansion')
    return {'mass':str(A),'phase_sum':B.wire(),'determinant':str(R),'ratio_squared':str(B.norm2()/A**2) if A else None,
            'rank':0 if not A else (1 if not R else 2),'pair_contributions':pairs,
            'dominant_pair':pairs[0] if pairs else None,'strict_cancellation':bool(R>0),
            'scope':'exact finite phase bank, not global arithmetic cancellation'}

# =============================================================================
# ADVERSARIAL BENCHMARK | independently labeled synthetic challenge families
# =============================================================================
def benchmark_case(rng,i):
    family=i%8; good=bool(rng.getrandbits(1)); a=rng.randint(1,12); b=rng.randint(1,12)
    if family==0:
        return 'kernel',{'kind':'scalar_kernel','kernel':{'1':a,'2':b if good else -b}},good
    if family==1:
        # determinant a*b - (a*b +1) via rational construction; zero pivot controls.
        x=rng.randint(-5,5); y=rng.randint(-5,5); norm=x*x+y*y
        A=[[1,[x,y]],[[x,-y],norm+(b if good else -b)]]
        return 'matrix',{'kind':'matrix_psd','matrix':A},good
    if family==2:
        # Tent ramp positive or its negative; signed atoms alone do not decide positivity.
        sg=1 if good else -1
        return 'continuum',{'kind':'matrix_cone','atoms':[{'q':1,'matrix':[[sg*a]]},{'q':2,'matrix':[[-2*sg*a]]},{'q':3,'matrix':[[sg*a]]}]},good
    if family==3:
        return 'polynomial',{'kind':'polynomial_identity','left':{'op':'mul','args':[[a,1],[b,1]]},'right':[a*b,a+b+(0 if good else 1),1]},good
    if family==4:
        # Equal-weight opposite phases exactly cancel; aligned phases cannot contract.
        return 'phase',{'kind':'phase_bound','weights':[a,a],'phases':[1,-1 if good else 1],'rho':'1/2'},good
    if family==5:
        r=Q(a,a+b); total=1/(1-r)
        return 'convergence',{'kind':'geometric_sum','ratio':str(r) if good else str(1+r),'sum':str(total)},good
    if family==6:
        # Finite q-expansion control, a_n=sigma_1(n).
        aa=[1]+[sum(d for d in range(1,n+1) if n%d==0) for n in range(1,9)]
        return 'hecke',{'kind':'hecke_eigenvalue','coefficients':aa,'p':2,'weight':2,'eigenvalue':3 if good else 4},good
    # Unsupported conjecture must stay open; these are not negative truth labels.
    return 'unsupported',{'kind':'universal_prime_cancellation','exponent':'1/2','trial':i},None


def benchmark(count=10000,seed=20261204):
    if not 1<=count<=100000: raise ValueError('benchmark count must be 1..100000')
    rng=random.Random(seed); stats=defaultdict(lambda:defaultdict(int)); examples={}; h=hashlib.sha256()
    for i in range(count):
        family,c,truth=benchmark_case(rng,i); cert=propose(c); expected='UNRESOLVED' if truth is None else ('PROVED' if truth else 'REFUTED')
        s=stats[family]; s['cases']+=1
        require(cert['verdict']==expected,'benchmark verdict mismatch at '+str(i))
        s['correct']+=1
        if truth is not None:
            require(hardy_verify(c,cert),'benchmark certificate rejected'); s['certificates']+=1
            bad=dict(cert,verdict='REFUTED' if truth else 'PROVED')
            require(not hardy_verify(c,bad),'flipped verdict accepted'); s['flips_rejected']+=1
        else:
            require(not hardy_verify(c,cert),'unsupported claim accepted'); s['unresolved']+=1
        rec={'claim':c,'expected':expected,'certificate':cert}
        h.update((digest(rec)+'\n').encode()); examples.setdefault(family,rec)
    return {'status':'PASS','seed':seed,'count':count,'families':{k:dict(v) for k,v in stats.items()},
            'case_stream_sha256':h.hexdigest(),'examples':examples,
            'scope':'synthetic in-domain generated controls; no external AI baseline, no blind benchmark, no general theorem-proving accuracy claim'}

# =============================================================================
# UNIVERSAL EVIDENCE FORGE | scoped research packages and semantic replay
# =============================================================================
def block_horizon(B, ratio, cutoff, dilation=2):
    """Certified infinite-dimensional direct sum on l2(N; C^r).

    Block j is ratio^j S_B(dilation^j a)/dilation^j. The compressed
    operator keeps blocks 0..cutoff-1 and is zero elsewhere. Positivity
    and uniform norm error follow from the direct-sum norm = sup norm.
    This is an explicit family, not a general unbounded-operator solver.
    """
    g=geometric_tail(B,ratio,cutoff,dilation)
    M=Q(g['first_absolute_moment_bound']); r=Q(g['ratio'])/dilation
    return {'kind':'infinite_direct_sum','block_dimension':len(next(iter(B.values()))),
            'compression_dimension':cutoff*len(next(iter(B.values()))),
            'uniform_operator_norm_error':str(M*r**cutoff),
            'positive_for_all_thresholds':g['infinite_cone_preservation'],
            'base_certificate':g['base_certificate'],'ratio':g['ratio'],'dilation':dilation,
            'scope':'bounded block-diagonal operators on l2; no general infinite-dimensional certification'}


def polynomial_integral(expr,left,right):
    a,b=rational(left),rational(right); c=poly_expr(expr)
    v=sum((w*(b**(j+1)-a**(j+1))/(j+1) for j,w in enumerate(c)),ZERO)
    return {'value':str(v),'coefficients':list(map(str,c)),'interval':[str(a),str(b)],
            'antiderivative':['0']+[str(w/(j+1)) for j,w in enumerate(c)],'scope':'exact polynomial integral'}


def interpolate(points):
    """Lagrange interpolation; the result is a candidate, not an extrapolation theorem."""
    pts=[(rational(x),rational(y)) for x,y in points]
    if not 1<=len(pts)<=40 or len({x for x,y in pts})!=len(pts): raise ValueError('1..40 distinct abscissas required')
    out=[]
    for i,(x,y) in enumerate(pts):
        b=[y]
        for j,(t,_) in enumerate(pts):
            if i!=j: b=poly_mul(b,[-t/(x-t),ONE/(x-t)])
        out=poly_add(out,b)
    for x,y in pts: require(sum((w*x**i for i,w in enumerate(out)),ZERO)==y,'interpolation replay')
    return list(map(str,out))


def synthesize(seed=20261203, count=20):
    """Generate identities from exact polynomial transformations and verify
    the complete coefficient identity. Interpolation is only proposal machinery.
    """
    if not 1<=count<=1000: raise ValueError('synthesis count 1..1000')
    rng=random.Random(seed); rows=[]
    for _ in range(count):
        a=[rng.randint(-5,5) for _ in range(rng.randint(2,5))]; b=[rng.randint(-5,5) for _ in range(rng.randint(2,5))]
        expr={'op':'mul','args':[a,b]}
        degree=len(a)+len(b)-2
        pts=[]
        for x in range(degree+1):
            u=sum(w*x**i for i,w in enumerate(a)); v=sum(w*x**i for i,w in enumerate(b)); pts.append((x,u*v))
        candidate=interpolate(pts)
        claim={'kind':'polynomial_identity','left':expr,'right':candidate}
        report=discover(claim); require(report['certificate']['verdict']=='PROVED' and discover_verify(report),'synthesized identity rejected')
        rows.append({'claim':claim,'certificate':report['certificate'],'sample_count':len(pts)})
    return {'status':'PASS','generated':count,'seed':seed,'identities':rows,'scope':'bounded algebraic identity synthesis, not publication novelty or an unrestricted prover'}


def dependency_graph(report):
    """Export machine-readable claim and certificate dependencies. The graph
    is descriptive; the underlying typed certificate remains the authority.
    """
    require(discover_verify(report),'cannot export unverified discovery')
    nodes=[]; edges=[]; previous=None
    for r in [report]+report['repairs']:
        claim=r['claim']; cert=r['certificate']; cid=digest(claim); eid=digest({'claim_id':cid,'certificate':cert})
        nodes.extend([{'id':cid,'type':'claim','statement':claim},{'id':eid,'type':'certificate','rule':cert['rule'],'verdict':cert['verdict'],'evidence':cert}])
        edges.append({'from':eid,'to':cid,'relation':'checks'})
        if previous is not None: edges.append({'from':cid,'to':previous,'relation':'candidate_repair_of_not_logical_implication'})
        previous=cid
    return {'nodes':nodes,'edges':edges,'scope':'typed proof dependencies, not general formal derivation'}


def extended_regression(seed=20261203):
    import tempfile
    rng=random.Random(seed); tested=0
    # Independent principal-minor criterion for small random Hermitian matrices.
    for n in range(1,5):
        for _ in range(25):
            A=zeros(n,n)
            for i in range(n):
                A[i][i]=C(rng.randint(-3,3))
                for j in range(i+1,n): A[i][j]=C(rng.randint(-2,2),rng.randint(-2,2)); A[j][i]=A[i][j].conj()
            cert=checked_psd(A); expected=True
            for k in range(1,n+1):
                for ix in itertools.combinations(range(n),k):
                    d=determinant([[A[i][j] for j in ix] for i in ix]); require(d.im==0,'Hermitian determinant'); expected=expected and d.re>=0
            require((cert['kind']=='psd_congruence')==expected,'principal-minor cross-check'); tested+=1
    # A false polynomial passes all chosen sample points, then fails exact check.
    p=[ONE]
    for i in range(12): p=poly_mul(p,[-i,1])
    require(all(sum((w*x**i for i,w in enumerate(p)),ZERO)==0 for x in range(12)),'finite sample trap')
    trap=discover({'kind':'polynomial_identity','left':list(map(str,p)),'right':[0]})
    require(trap['certificate']['verdict']=='REFUTED' and trap['repairs'][0]['certificate']['verdict']=='PROVED','sample trap')
    repairs=0
    for i in range(7):
        for _ in range(100):
            _,claim,truth=benchmark_case(rng,i)
            if truth is False: break
        report=discover(claim)
        require(discover_verify(report),'repair replay')
        for r in report['repairs']: require(r['certificate']['verdict']=='PROVED','repair not certified'); repairs+=1
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'memory.json'
        head=ledger_add(path,trap)['head_pin']; require(ledger_query(path,trap['claim'],expected_head=head)['matches'][0]['distance_squared']=='0','exact memory recall')
        rows=read_json(path); rows[0]['body']['report']['certificate']['verdict']='PROVED'; path.unlink(); write_json(path,rows)
        try: ledger_read(path)
        except AssertionError: pass
        else: raise AssertionError('tampered memory accepted')
    return {'status':'PASS','principal_minor_crosschecks':tested,'finite_sampling_trap':'REJECTED','candidate_repairs_verified':repairs,'memory_tampering':'REJECTED'}


def frontier():
    return {'matrix_cone':'FINITE_DIMENSION_CERTIFIED','infinite_series':'GEOMETRIC_FAMILY_CERTIFIED',
            'infinite_dimensional_operators':'DIRECT_SUM_FAMILY_ONLY','global_metaplectic_theta_lift':'NOT_IMPLEMENTED',
            'whittaker_global_normalization':'UNRESOLVED','uniform_square_root_cancellation':'UNRESOLVED',
            'general_symbolic_logic':'NOT_IMPLEMENTED','RH':'UNRESOLVED','P_vs_NP':'UNRESOLVED',
            'physical_Zero_Phi_memory':'NOT_IMPLEMENTED','external_stack_integration':'NOT_IMPLEMENTED'}


def oracle_run(trials=30,seed=20261203,gauss_limit=97,ramp_limit=10000,bench_count=10000):
    legacy=automorphic_audit(trials,seed,gauss_limit,ramp_limit)
    B={q:[[C(w),C(0,w)],[C(0,-w),C(w)]] for q,w in tent(Q(2),Q(1,2)).items()}
    example={'kind':'scalar_kernel','kernel':{'1':1,'2':-1,'3':1}}
    discovery=discover(example); require(discover_verify(discovery),'discovery replay')
    tail=geometric_tail(B,'1/2',10)
    lo,hi=log_interval('2',24)
    return {'version':VERSION,'protocol':'Spectral Oracle X','parameters':dict(trials=trials,seed=seed,gauss_limit=gauss_limit,ramp_limit=ramp_limit,bench_count=bench_count),
            'legacy_automorphic_lab':legacy,'matrix_lab':matrix_lab(seed,min(trials,50)),
            'infinite_horizon':{'geometric':tail,'block_direct_sum':block_horizon(B,'1/2',10),'zeta':zeta_interval(2,40),'log_2':[str(lo),str(hi)],'mellin':mellin_interval({1:1,2:-1},2)},
            'automorphic_extensions':{'characters':character_lab(),'hecke':hecke_lab(),'traversal':traversal([0,0,0,0],[3,0,1,0])},
            'discovery':discovery,'microscope':microscope({'kind':'phase_bound','weights':[2,3,5],'phases':[1,-1,["3/5","4/5"]],'rho':1}),
            'benchmark':benchmark(bench_count,seed+1),'synthesis':synthesize(seed,20),'extended_regression':extended_regression(seed),'proof_graph':dependency_graph(discovery),'frontier':frontier(),'status':'PASS_SCOPED_RESEARCH'}


def verify_envelope(path,pin,replay=False):
    obj=read_json(path); body=obj['body']
    require(obj['pin']==pin==digest(body),'evidence digest mismatch')
    require(body['source_sha256']==hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'source mismatch')
    r=body['report']
    if replay:
        if r.get('protocol')=='Spectral Oracle X': actual=oracle_run(**r['parameters'])
        elif r.get('protocol')=='Hardy x Ramanujan | Automorphic audit': actual=automorphic_audit(**r['parameters'])
        elif 'claim' in r:
            require(discover_verify(r),'invalid discovery certificate'); actual=r
        else: raise ValueError('no semantic replay rule for this envelope')
        require(digest(actual)==digest(r),'semantic replay mismatch')
    return {'status':'PASS','pin':pin,'semantic_replay':replay,'scope':'source binding and content integrity; no signature or timestamp'}


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--version',action='version',version=VERSION)
    sub=p.add_subparsers(dest='command',required=True)
    d=sub.add_parser('demo'); d.add_argument('--cutoff',type=int,default=12)
    t=sub.add_parser('selftest'); t.add_argument('--trials',type=int,default=100); t.add_argument('--seed',type=int,default=20261203)
    w=sub.add_parser('witness'); w.add_argument('weights',nargs='+')
    g=sub.add_parser('gauss'); g.add_argument('--limit',type=int,default=97)
    sub.add_parser('weyl'); sub.add_parser('reserve'); sub.add_parser('frontier')
    r=sub.add_parser('ramp'); r.add_argument('--limit',type=int,default=10000)
    for name in ('automorphic','oracle'):
        a=sub.add_parser(name); a.add_argument('--trials',type=int,default=30); a.add_argument('--seed',type=int,default=20261203)
        a.add_argument('--gauss-limit',type=int,default=97); a.add_argument('--ramp-limit',type=int,default=10000)
        a.add_argument('--out',type=Path); a.add_argument('--quiet',action='store_true')
        if name=='oracle': a.add_argument('--bench-count',type=int,default=10000)
    a=sub.add_parser('verify'); a.add_argument('file'); a.add_argument('--pin',required=True); a.add_argument('--replay',action='store_true')
    a=sub.add_parser('matrix-lab'); a.add_argument('--trials',type=int,default=20); a.add_argument('--seed',type=int,default=20261203)
    a=sub.add_parser('benchmark'); a.add_argument('--count',type=int,default=10000); a.add_argument('--seed',type=int,default=20261204); a.add_argument('--out')
    a=sub.add_parser('discover'); a.add_argument('file'); a.add_argument('--out'); a.add_argument('--memory'); a.add_argument('--repairs',type=int,default=3)
    a=sub.add_parser('check'); a.add_argument('file',help='discovery report or sealed discovery envelope')
    a=sub.add_parser('recall'); a.add_argument('memory'); a.add_argument('file'); a.add_argument('--head'); a.add_argument('--limit',type=int,default=5)
    a=sub.add_parser('microscope'); a.add_argument('file')
    a=sub.add_parser('transport'); a.add_argument('file',help='JSON with atoms and Kraus operations')
    a=sub.add_parser('horizon'); a.add_argument('file'); a.add_argument('--ratio',default='1/2'); a.add_argument('--cutoff',type=int,default=10); a.add_argument('--dilation',type=int,default=2)
    a=sub.add_parser('synthesize'); a.add_argument('--count',type=int,default=20); a.add_argument('--seed',type=int,default=20261203)
    sub.add_parser('regression')
    a=sub.add_parser('graph'); a.add_argument('file')
    a=sub.add_parser('integrate'); a.add_argument('file'); a.add_argument('--left',default='0'); a.add_argument('--right',default='1')
    a=sub.add_parser('blocks'); a.add_argument('file'); a.add_argument('--ratio',default='1/2'); a.add_argument('--cutoff',type=int,default=10); a.add_argument('--dilation',type=int,default=2)
    a=sub.add_parser('zeta'); a.add_argument('--s',type=int,default=2); a.add_argument('--terms',type=int,default=40)
    a=sub.add_parser('ball-zeta'); a.add_argument('--real',default='1/2'); a.add_argument('--imag',default='14'); a.add_argument('--bits',type=int,default=128)
    a=sub.add_parser('log'); a.add_argument('x'); a.add_argument('--terms',type=int,default=30)
    a=sub.add_parser('mellin'); a.add_argument('file'); a.add_argument('--s',type=int,default=2)
    a=sub.add_parser('characters'); a.add_argument('--prime',type=int,default=31)
    a=sub.add_parser('hecke'); a.add_argument('--terms',type=int,default=180); a.add_argument('--weight',type=int,default=4)
    a=sub.add_parser('traverse'); a.add_argument('start'); a.add_argument('target'); a.add_argument('--cover',type=int,default=6); a.add_argument('--budget',type=int,default=100000)
    args=p.parse_args(); cmd=args.command
    try:
        if cmd=='demo': result=demo(args.cutoff)
        elif cmd=='selftest': result=selftest(args.trials,args.seed)
        elif cmd=='gauss': result=gauss_audit(args.limit)
        elif cmd=='weyl': result=weyl_audit()
        elif cmd=='reserve': result=cancellation_audit()
        elif cmd=='frontier': result=frontier()
        elif cmd=='ramp': result=prime_ramp_audit(args.limit)
        elif cmd=='witness':
            pairs=[s.split(':',1) for s in args.weights]; c={int(d):Q(v) for d,v in pairs}
            if len(c)!=len(pairs): raise ValueError('duplicate kernel index')
            result=discover({'kind':'scalar_kernel','kernel':{str(d):str(v) for d,v in c.items()}})
        elif cmd in ('oracle','automorphic'):
            if not 1<=args.trials<=10000: raise ValueError('trial budget 1..10000')
            if not args.quiet:
                print('[CORNFIELDLABS SPECTRAL ORACLE X]\nMathematics does not care how many lines your proof contains.\nNeither does the determinant.\n[HARDY] Show me the certificate.\n[RAMANUJAN] Propose. Challenge. Repair. Verify. Preserve.',file=sys.stderr)
            params=dict(trials=args.trials,seed=args.seed,gauss_limit=args.gauss_limit,ramp_limit=args.ramp_limit)
            report=oracle_run(**params,bench_count=args.bench_count) if cmd=='oracle' else automorphic_audit(**params)
            result=seal(report)
            if args.out: write_json(args.out,result)
        elif cmd=='verify': result=verify_envelope(args.file,args.pin,args.replay)
        elif cmd=='matrix-lab': result=matrix_lab(args.seed,args.trials)
        elif cmd=='benchmark':
            result=benchmark(args.count,args.seed)
            if args.out: write_json(args.out,result)
        elif cmd=='discover':
            if not 0<=args.repairs<=20: raise ValueError('repair budget 0..20')
            report=discover(read_json(args.file),args.repairs); result=seal(report)
            if args.out: write_json(args.out,result)
            if args.memory and report['verified']:
                print(json.dumps(ledger_add(args.memory,report)),file=sys.stderr)
        elif cmd=='check':
            report=read_json(args.file); report=report['body']['report'] if 'body' in report else report
            require(discover_verify(report),'certificate invalid or unsupported'); result={'status':'PASS','scope':'semantic certificate check, not envelope integrity'}
        elif cmd=='recall': result=ledger_query(args.memory,read_json(args.file),args.limit,args.head)
        elif cmd=='microscope': result=microscope(read_json(args.file))
        elif cmd=='transport':
            obj=read_json(args.file); B=matrix_atoms(obj['atoms']); T=kraus_transport(B,obj['operations'])
            ci=ncone_produce(B); co=ncone_produce(T)
            require(ncone_verify(B,ci) and ncone_verify(T,co),'transport certificate')
            result={'input':ci,'output':co,'atoms':atoms_wire(T),'scope':'finite Kraus dilation'}
        elif cmd=='horizon': result=geometric_tail(matrix_atoms(read_json(args.file)['atoms']),args.ratio,args.cutoff,args.dilation)
        elif cmd=='synthesize': result=synthesize(args.seed,args.count)
        elif cmd=='regression': result=extended_regression()
        elif cmd=='graph':
            obj=read_json(args.file); result=dependency_graph(obj['body']['report'] if 'body' in obj else obj)
        elif cmd=='integrate': result=polynomial_integral(read_json(args.file),args.left,args.right)
        elif cmd=='blocks': result=block_horizon(matrix_atoms(read_json(args.file)['atoms']),args.ratio,args.cutoff,args.dilation)
        elif cmd=='zeta': result=zeta_interval(args.s,args.terms)
        elif cmd=='ball-zeta': result=flint_zeta(args.real,args.imag,args.bits)
        elif cmd=='log':
            lo,hi=log_interval(args.x,args.terms); result={'lower':str(lo),'upper':str(hi),'width':str(hi-lo)}
        elif cmd=='mellin': result=mellin_interval(scalar_kernel(read_json(args.file)),args.s)
        elif cmd=='characters': result=character_lab(args.prime)
        elif cmd=='hecke': result=hecke_lab(args.terms,args.weight)
        elif cmd=='traverse': result=traversal(list(map(int,args.start.split(','))),list(map(int,args.target.split(','))),args.cover,args.budget)
        else: raise ValueError('unknown command')
    except (ValueError,ZeroDivisionError,AssertionError,OSError,KeyError,TypeError,IndexError,OverflowError) as e:
        p.exit(1,'HARDY REFUSAL: '+str(e)+'\n')
    print(json.dumps(result,indent=2,allow_nan=False))


if __name__=='__main__':
    main()
