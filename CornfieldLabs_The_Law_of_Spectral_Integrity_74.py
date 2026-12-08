#!/usr/bin/env python3
# -*- coding: utf-8 -*-
###############################################################################
### HEADER | CORNFIELDLABS LLC | THE LIVING MATHEMATICS
### THE LAW OF SPECTRAL INTEGRITY: 74 LAWS, ALGORITHMS AND RESEARCH PRINCIPLES
### Robert W. Jones | Practitioner / Research Edition | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial uses not permitted by the license require separate authorization.
# Commercial licensing: cornfieldlabsllc@gmail.com
# Original manuscript (September 17, 2025): The Law of Spectral Integrity:
# A Complete Operator-Theoretic Resolution of Classical and Millennium Problems.
# OSF DOI recorded in Jones's archival bibliography: 10.17605/OSF.IO/KP8BM
# https://doi.org/10.17605/OSF.IO/KP8BM
# Archival file record: https://osf.io/prb8m
# Provenance: Jones_Research_Lineage.bib and Jones_Before_the_Machine_Historical_Whitepaper.tex.
# Live DOI resolution could not be independently verified during this edition.
# The 2025 manuscript retains its original CC BY-NC 4.0 license.
# Related earlier RH manuscript cited on p. 10 of the original: 10.17605/OSF.IO/E8VFB.
# AI-assisted implementation and editorial consolidation of Discovery Runs 01–18.
# Historical novelty of individual identities is not established. Standard results
# are identified as such. No claim of a proof of Collatz or other open problems.
#
# The Living Mathematics
# Mathematics that discovers mathematics.
# Algorithms that invent algorithms.
# Proof techniques that generate proof techniques.
# Research that learns from failure and regenerates itself.
# The harvest becomes the seed. The seed becomes the harvest.
###############################################################################
"""An executable textbook, with 74 individually callable laboratories.

python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --list
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --law 25
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --all --teach --with-gi --json results.json
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --gi --json gi_results.json
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --legacy 18 -- --help
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --extract sources

Python 3.10+. NumPy for matrix laboratories; SymPy for the archived Run 03.
Install with: python -m pip install numpy sympy
The default laboratories are bounded, reproducible examples, not universal
proof searches. Universal statements are justified by the accompanying teaching
arguments and their stated hypotheses, not inferred from test passes. Conditional
and unresolved claims are explicitly marked. The original 17 available run
sources and native Agent GI v13 are included verbatim in a readable archive
at the end of this same file (recoverable with --extract). No network needed.
"""
from __future__ import annotations
import argparse
import collections
import copy
import hashlib
import heapq
import importlib.util
import itertools
import json
import math
import random
import subprocess
import sys
import tempfile
from fractions import Fraction as Q
from pathlib import Path

LAWS = {}

def require(test, message='verification failed'):
    if not bool(test):
        raise ArithmeticError(message)

def law(number, title, status='THEOREM / FINITE LAB'):
    def register(fn):
        LAWS[number] = (title, status, fn)
        return fn
    return register

def np_module():
    import numpy as np
    return np

def reserve(A):
    np = np_module(); A = np.asarray(A, dtype=float)
    if A.shape[0] > A.shape[1]: return 0.0
    return float(np.linalg.svd(A, compute_uv=False)[-1])

def gram(A): return A @ A.T

def proj(A):
    np = np_module(); return A @ np.linalg.pinv(A)

def psd(A):
    np = np_module(); return np.linalg.eigvalsh((A+A.T)/2).min() >= -1e-9

def prime_table(N):
    p = bytearray(b'\x01')*(N+1); p[:2] = b'\x00\x00'
    for i in range(2, math.isqrt(N)+1):
        if p[i]: p[i*i::i] = b'\x00'*((N-i*i)//i+1)
    return [i for i in range(2,N+1) if p[i]]

# Shortcut map T and accelerated odd map U are DIFFERENT maps.
def T(n): return (3*n+1)//2 if n&1 else n//2

def v2(n):
    if not n: raise ValueError('valuation of zero is infinite, not an integer')
    n=abs(n); return (n&-n).bit_length()-1

def oddstep(n):
    require(n>0 and n&1, 'expected positive odd input')
    z=3*n+1; a=v2(z); return z>>a,a

def walk_T(n,k):
    for _ in range(k): n=T(n)
    return n

def parity_affine(bits):
    P,C,D=1,0,1
    for b in bits:
        if int(b): P,C=3*P,3*C+D
        D*=2
    return P,C,D

def valuation_affine(word):
    P,C,D=1,0,1
    for a in word:
        require(a>=1); P,C,D=3*P,3*C+D,D*(1<<a)
    return P,C,D

def append(w,b):
    P,C,D=w; p,c,d=b; return p*P,p*C+c*D,d*D

ROOT=(1,0,1)
# Restricted map in q coordinates: n=13+18q; NOT the full Collatz map.
BRANCHES={'A':(9,1,8),'B':(27,9,16)}
N_BRANCHES={'A':(9,5,8),'B':(27,19,16)}

def affine(word, branches=BRANCHES):
    w=ROOT
    for a in word: w=append(w,branches[a])
    return w

def layers(k, branches=BRANCHES):
    cur=[('',ROOT)]
    for _ in range(k): cur=[(w+a,append(x,b)) for w,x in cur for a,b in branches.items()]
    return cur

def qres(w):
    P,C,D=w; r=(-C*pow(P,-1,D))%D; s=(C*pow(D,-1,P))%P
    require(P*r+C==D*s, 'canonical image must be in [0,P)')
    return r,s

def nres(w):
    P,C,D=w; return ((D-C)*pow(P,-1,2*D))%(2*D)

def fwd(q):
    if q<0: return None
    if q%8==7: return (9*q+1)//8
    if q%16==5: return (27*q+9)//16
    return None

def rev(q):
    if q<0: return None
    if q%9==8: return (8*q-1)//9
    if q%27==9: return (16*q-9)//27
    return None

def survives(q,k,step=fwd):
    for _ in range(k):
        q=step(q)
        if q is None: return False
    return True

def walk_q(q,k):
    for _ in range(k):
        q=fwd(q)
        if q is None: return None
    return q

def oddwalk(n,word):
    for a in word:
        n,b=oddstep(n); require(a==b,'wrong valuation word')
    return n

def crt(r,d,s,p): return r+d*((s-r)*pow(d,-1,p)%p) if p>1 else r

def stopping(N):
    todo=[('',ROOT)]; out=[]
    while todo:
        w,x=todo.pop()
        if x[2]>=N: out.append((w,x))
        else: todo.extend((w+a,append(x,b)) for a,b in BRANCHES.items())
    return out

def periodic_indicator(k,reverse=False):
    M=(27 if reverse else 16)**k; a=bytearray(M)
    for _,w in layers(k):
        r,s=qres(w); m=w[0] if reverse else w[2]; v=s if reverse else r
        require(not any(a[v::m]),'overlap'); a[v::m]=b'\x01'*(M//m)
    return a

###############################################################################
### BOOK I | STRUCTURAL INTEGRITY: RUN 01
###############################################################################
### LAW I | Arithmetic structure conservation
### EQUATIONS
# A_h=P S^h P; C=A_hk ... A_h1. Tr(C* C)=# arithmetic constellations.
### TEACHINGS
# C maps an occupied coordinate to its translated coordinate iff all intermediate
# sites are occupied. It is a partial permutation; C* C is a projection.
@law(1,'Arithmetic structure conservation')
def law_01(B=None,gaps=(2,4)):
    B=set(prime_table(100)) if B is None else set(B)
    offsets=list(itertools.accumulate((0,)+tuple(gaps)))
    survivors=sorted(n for n in B if all(n+h in B for h in offsets))
    mapping={n:n+offsets[-1] for n in survivors}
    require(len(set(mapping.values()))==len(mapping))
    return {'trace':len(mapping),'projection_support':survivors,'mapping':mapping}

### LAW II | Spectral blindness
### EQUATIONS
# spec(C)={0} for a nonempty finite-dimensional strictly positive shift;
# rank(C)=Tr(C* C) can nevertheless be positive.
### TEACHINGS
# Nilpotence sees direction, not occupancy. Use singular values and Gram rank.
@law(2,'Spectral blindness')
def law_02():
    np=np_module(); C=np.diag(np.ones(4),-1); G=C.T@C
    require(np.allclose(np.linalg.eigvals(C),0) and np.allclose(G@G,G))
    return {'eigenvalues':[0]*5,'rank':int(np.linalg.matrix_rank(C)),'trace':float(np.trace(G))}

### LAW III | Witness conservation
### EQUATIONS
# R_ij=1 iff witness j belongs to target i; RR*=diag(m_i).
### TEACHINGS
# Each witness column must belong to at most one target. A nonzero row count
# is equivalent to coverage, not to an efficient way of finding witnesses.
@law(3,'Witness conservation')
def law_03(owners=(0,0,1,2,2,2),targets=3):
    np=np_module(); R=np.zeros((targets,len(owners)))
    for j,i in enumerate(owners):
        if i is not None: R[i,j]=1
    m=R.sum(axis=1); require(np.array_equal(gram(R),np.diag(m)))
    return {'counts':m.tolist(),'rank':int(np.linalg.matrix_rank(R)),'covered':bool(all(m))}

### LAW IV | Spectral integrity reserve
### EQUATIONS
# I(R)=sqrt(lambda_min(RR*))=sqrt(min m_i).
### TEACHINGS
# The least-supported target controls the finite witness reserve.
@law(4,'Spectral integrity reserve')
def law_04(counts=(1,4,9)):
    return {'minimum_witnesses':min(counts),'reserve':math.sqrt(min(counts))}

### LAW V | Sharp integrity destruction
### EQUATIONS
# dist_2(R,{rank<n})=sigma_min(R), for full-row-rank R.
### TEACHINGS
# Singular value perturbation gives the lower bound; subtract the smallest
# singular direction for equality (classical Eckart–Young distance).
@law(5,'Sharp integrity destruction')
def law_05():
    np=np_module(); R=np.diag([1.,2.,3.]); E=np.diag([-1.,0.,0.]); d=reserve(R)
    require(np.linalg.matrix_rank(R+E)==2 and np.isclose(np.linalg.norm(E,2),d))
    return {'distance':d,'damaged_rank':2}

###############################################################################
### BOOK II | TRANSPORT: RUN 02
###############################################################################
### LAW VI | Integrity transport
### EQUATIONS
# BQ=LA => I(B)>=I(L)I(A)/||Q||, Q != 0.
### TEACHINGS
# Compare BQQ*B* to ||Q||^2 BB*, then lower-bound LAA*L*.
@law(6,'Integrity transport')
def law_06():
    np=np_module(); A=np.diag([2.,3.]); L=np.diag([1.,2.]); Qm=2*np.eye(2); B=L@A/2
    bound=reserve(A)*reserve(L)/np.linalg.norm(Qm,2)
    require(np.allclose(B@Qm,L@A) and reserve(B)>=bound-1e-10)
    return {'reserve':reserve(B),'lower_bound':bound}

### LAW VII | Defect-tolerant integrity
### EQUATIONS
# BQ=LA+E => I(B)>=max(0,I(LA)-||E||)/||Q||.
### TEACHINGS
# Error consumes reserve. The singular-value perturbation inequality is sharp.
@law(7,'Defect-tolerant integrity')
def law_07():
    np=np_module(); C=np.diag([2.,3.]); E=-.25*np.eye(2); Qm=2*np.eye(2); B=(C+E)/2
    b=max(0,reserve(C)-np.linalg.norm(E,2))/np.linalg.norm(Qm,2)
    require(reserve(B)>=b-1e-10); return {'reserve':reserve(B),'certified':b}

### LAW VIII | Collective integrity
### EQUATIONS
# Q=[Q_i], C=[BQ_i]; I(B)^2 >= lambda_min(sum C_i C_i*)/||Q||^2.
### TEACHINGS
# Common kernel zero is the exact full-coverage condition for the combined frame.
@law(8,'Collective integrity')
def law_08():
    np=np_module(); C=np.eye(3); channels=[C[:,i:i+1] for i in range(3)]
    require(all(reserve(x)==0 for x in channels)); H=sum(gram(x) for x in channels)
    require(np.array_equal(H,C)); return {'individual_reserves':[0]*3,'combined_reserve':1}

### LAW IX | Optimal integrity certificate
### EQUATIONS
# BQ=C => BB* >= C(Q*Q)^dagger C* = B P_range(Q) B*.
### TEACHINGS
# B0=C Q^dagger is compatible and attains equality; no stronger Gram bound
# follows solely from these exact consistent transport data.
@law(9,'Optimal integrity certificate')
def law_09():
    np=np_module(); B=np.array([[1.,2.,3.],[2.,1.,0.]]); Qm=np.array([[1.,0.],[0.,1.],[0.,0.]])
    C=B@Qm; G=C@np.linalg.pinv(Qm.T@Qm)@C.T; B0=C@np.linalg.pinv(Qm)
    require(psd(gram(B)-G) and np.allclose(gram(B0),G)); return {'certificate':G.tolist()}

### LAW X | Prime transport barrier
### EQUATIONS
# Forward prime edges 0<p'-p<=H; first prime gap >H blocks reachability.
# r_H(n)=(1_P_H * 1_P_H)(n).
### TEACHINGS
# A finite prime table supplies arithmetic witnesses; this is not Goldbach proof.
@law(10,'Prime transport barrier')
def law_10(H=12,N=1000):
    primes=prime_table(N)[1:]; reach=[primes[0]]
    for p in primes[1:]:
        if p-reach[-1]>H: break
        reach.append(p)
    r=collections.Counter(x+y for x in reach for y in reach)
    return {'largest_reachable_prime':reach[-1],'first_missing_even':next((n for n in range(6,N+1,2) if not r[n]),None)}

###############################################################################
### BOOK III | REGENERATION: RUN 03
###############################################################################
### LAW XI | Orthogonal integrity regeneration
### EQUATIONS
# R=(I-P_Q)T; P_[Q,T]=P_Q+P_R; G_new=G_old+B P_R B*.
### TEACHINGS
# Orthogonal residual channels contribute exactly the previously unseen directions.
@law(11,'Orthogonal integrity regeneration')
def law_11():
    np=np_module(); B=np.array([[1.,2.,3.],[2.,1.,1.]]); Qm=np.array([[1.],[0.],[0.]]); Tm=np.array([[1.],[1.],[0.]])
    P=proj(Qm); R=(np.eye(3)-P)@Tm; G=B@P@B.T; H=B@proj(R)@B.T
    require(np.allclose(B@proj(np.hstack([Qm,Tm]))@B.T,G+H)); return {'old':G.tolist(),'gain':H.tolist()}

### LAW XII | Elimination of mathematical blindness
### EQUATIONS
# ker(G+H)=ker(G) intersect ker(H) for G,H positive semidefinite.
### TEACHINGS
# A zero quadratic form for a sum of nonnegative terms forces both to vanish.
@law(12,'Elimination of mathematical blindness')
def law_12():
    np=np_module(); G=np.diag([1.,0.,0.]); H=np.diag([0.,1.,0.]); J=np.diag([0.,0.,1.])
    ranks=[int(np.linalg.matrix_rank(x)) for x in (G,G+H,G+H+J)]; require(ranks==[1,2,3]); return {'blind_dimensions':[3-r for r in ranks]}

### LAW XIII | Finite certification of infinite integrity
### EQUATIONS
# C0 in C, F_a(C) subset C, every reachable state accepting => all finite words accepted.
### TEACHINGS
# Breadth-first closure of a finite automaton gives an inductive certificate.
# The archived original Run 03 includes a full independently replayable automaton.
@law(13,'Finite certification of infinite integrity')
def law_13(patterns=('11',),k=2):
    mod=load_archive_module('spectral_integrity_frontier.py')
    cert=mod.discover(tuple(patterns),k)
    if cert['status']=='PROVED': mod.verify(tuple(patterns),k,cert)
    return {'status':cert['status'],'states':cert['states_seen'],'certificate':cert}

### LAW XIV | Counterexample-driven integrity regeneration
### EQUATIONS
# Search k, then either find target with r_k=0 or certify closure for all widths.
### TEACHINGS
# Increasing witness channels is a repair strategy, not a general termination theorem.
@law(14,'Counterexample-driven integrity regeneration','RESEARCH METHOD / BOUNDED SEARCH')
def law_14(patterns=('010','101'),cap=4):
    mod=load_archive_module('spectral_integrity_frontier.py'); out=[]
    for k in range(1,cap+1):
        cert=mod.discover(tuple(patterns),k); out.append({a:b for a,b in cert.items() if a not in ('states','edges')})
        if cert['status']=='PROVED': mod.verify(tuple(patterns),k,cert); break
    return out

###############################################################################
### BOOK IV | INFINITE-STATE COMPRESSION: RUN 04
###############################################################################
### LAW XV | Infinite affine compression
### EQUATIONS
# T^d(r+2^d q)=T^d(r)+3^s q, with s odd steps in parity prefix of r.
### TEACHINGS
# Adding a multiple of 2^d leaves d parity choices unchanged.
@law(15,'Infinite affine compression')
def law_15(r=39,d=8,q=17):
    require(0<=r<2**d); y=r;s=0
    for _ in range(d): s+=y&1;y=T(y)
    rhs=y+3**s*q; require(walk_T(r+2**d*q,d)==rhs)
    return {'r':r,'d':d,'endpoint':y,'slope':3**s,'example':rhs}

### LAW XVI | Exact integrity discharge
### EQUATIONS
# If 3^s<2^d, strict descent iff q>(T^d(r)-r)/(2^d-3^s).
### TEACHINGS
# Integer thresholds cover whole progressions, not merely sampled integers.
@law(16,'Exact integrity discharge')
def law_16(r=39,d=8):
    a=law_15(r,d,0); gap=2**d-a['slope']; require(gap>0)
    qmin=max(0,(a['endpoint']-r)//gap+1)
    require(walk_T(r+2**d*qmin,d)<r+2**d*qmin)
    return {'minimum_q':qmin,'gap':gap}

### LAW XVII | Exponential dynamics, polynomial representation
### EQUATIONS
# F_{d+1}(s)=1_{3^s>=2^{d+1}} (F_d(s)+F_d(s-1)); F_0(0)=1.
### TEACHINGS
# Count parity prefixes whose multiplier has not contracted. O(d^2) integer
# operations and O(d) counters; integer bit complexity is larger.
@law(17,'Exponential dynamics, polynomial representation')
def law_17(depth=64):
    F={0:1}
    for d in range(1,depth+1):
        G=collections.Counter()
        for s,v in F.items():
            for j in (s,s+1):
                if 3**j>=2**d: G[j]+=v
        F=dict(G)
    return {'states':len(F),'words':sum(F.values()),'density':str(Q(sum(F.values()),2**depth))}

### LAW XVIII | Vanishing spectral defect
### EQUATIONS
# D_d <= ((1+sqrt(3))/(2 sqrt(2)))^d -> 0 (Chernoff / binomial bound).
### TEACHINGS
# Recover classical Terras/Everett almost-everywhere stopping-time behavior.
# Finite affine offsets exclude at most finitely many inputs per contracting class.
# Density zero is not emptiness. The family 2^d-1 defeats a fixed horizon.
@law(18,'Vanishing spectral defect')
def law_18(depth=64):
    density=float(Q(law_17(depth)['density'])); bound=((1+math.sqrt(3))/(2*math.sqrt(2)))**depth
    require(density<=bound+1e-12); n=2**depth-1; require(walk_T(n,depth)==3**depth-1)
    return {'density':density,'bound':bound,'uniform_horizon_counterexample':n}

###############################################################################
### BOOK V | ADAPTIVE CLOSURE: RUN 05
###############################################################################
def block(n):
    require(n>0 and n&1); a=b=0;y=n
    while y&1: y=T(y);a+=1
    while not y&1: y=T(y);b+=1
    return a,b,y

### LAW XIX | Adaptive affine integrity
### EQUATIONS
# n=2^a m-1; B=(3^a m-1)/2^b; B+1=R(n+1)+1-2^-b.
### TEACHINGS
# Group maximal odd and even runs of the shortcut map. R=3^a/2^(a+b).
@law(19,'Adaptive affine integrity')
def law_19(n=39):
    a,b,y=block(n); m=(n+1)//2**a; R=Q(3**a,2**(a+b)); require(y==Q(3**a*m-1,2**b))
    require(y+1==R*(n+1)+1-Q(1,2**b)); return {'a':a,'b':b,'output':y,'multiplier':str(R)}

### LAW XX | Exact adaptive integrity reserve
### EQUATIONS
# R_ab(m)=(2^(a+b)-3^a)m-(2^b-1)=2^b(n-B(n)).
### TEACHINGS
# The sign classifies actual descent. A contracting multiplier gives weak descent
# by integrality; it is not necessarily strict at n=1.
@law(20,'Exact adaptive integrity reserve')
def law_20(n=39):
    a,b,y=block(n); m=(n+1)//2**a; r=(2**(a+b)-3**a)*m-(2**b-1)
    require(r==2**b*(n-y)); return {'reserve':r,'difference':n-y}

### LAW XXI | Automatic integrity repair
### EQUATIONS
# m=m0+2^(b+1)q; reserve=c0+c1 q. qmin=max(0,ceil((2^b-c0)/c1)).
### TEACHINGS
# Repair strict descent for c1>0; n=1 is the simplest exception.
@law(21,'Automatic integrity repair')
def law_21(a=1,b=1):
    H=2**b; m0=((1+H)*pow(3**a,-1,2*H))%(2*H); c0=(2**a*H-3**a)*m0-(H-1);c1=(2**a*H-3**a)*2*H
    require(c1>0); qmin=max(0,(H-c0+c1-1)//c1); require(c0+c1*qmin>=H)
    if qmin: require(c0+c1*(qmin-1)<H)
    return {'m0':m0,'c0':c0,'c1':c1,'q_min':qmin}

### LAW XXII | Persistent expansion geometry
### EQUATIONS
# B(n)=(9n+5)/8; B(n)+5=(9/8)(n+5); n_j=2*8^j-5.
### TEACHINGS
# Arbitrarily many consecutive expanding complete blocks occur at different
# starting integers; no single example supplies an infinite expanding orbit.
@law(22,'Persistent expansion geometry')
def law_22(k=12):
    n=2*8**k-5;y=n
    for j in range(1,k+1):
        a,b,y=block(y); require((a,b)==(2,1) and y==2*9**j*8**(k-j)-5)
    return {'start':n,'end':y,'blocks':k}

###############################################################################
### BOOK VI | COORDINATE REGENERATION: RUN 06
###############################################################################
### LAW XXIII | Spectral coordinate normalization
### EQUATIONS
# B(n)=(Pn+C)/D; kappa=C/(P-D); B(n)+kappa=(P/D)(n+kappa).
### TEACHINGS
# Translation to the affine fixed point diagonalizes each nonempty parity word.
@law(23,'Spectral coordinate normalization')
def law_23(bits='110',n=11):
    P,C,D=parity_affine(bits); k=Q(C,P-D); require(Q(P*n+C,D)+k==Q(P,D)*(n+k))
    return {'P':P,'C':C,'D':D,'translation':str(k)}

### LAW XXIV | Coordinate integrity conflict
### EQUATIONS
# (k+1)^2+(k-5)^2=2(k-2)^2+18.
### TEACHINGS
# The 10 and 110 parity words cannot share a single translating coordinate.
@law(24,'Coordinate integrity conflict')
def law_24(k=2):
    e=(k+1)**2+(k-5)**2;require(e==2*(k-2)**2+18);return {'defect':e,'minimum':18}

### LAW XXV | Exact arithmetic countdown
### EQUATIONS
# W=(D-P)n-C; W(B(n))=(P/D)W(n); K=floor(v2(W)/d), D=2^d.
### TEACHINGS
# The formula applies to a shortcut parity word, since each word has a unique
# residue modulo D. For W=0 use a separate fixed-point case.
@law(25,'Exact arithmetic countdown')
def law_25(n=2*8**8-5,bits='110'):
    P,C,D=parity_affine(bits); W=(D-P)*n-C
    if not W: return {'fixed_point':True,'budget':'infinite'}
    d=D.bit_length()-1; k=v2(W)//d;y=n
    for _ in range(k):
        for b in bits: require(y%2==int(b)); y=T(y)
    require(((D-P)*y-C)%D!=0);return {'budget':k,'endpoint':y}

### LAW XXVI | Exclusion of perpetual periodic expansion
### EQUATIONS
# Infinite repeated word => W=0 => n=C/(D-P); P>D,C>0 => n<0.
### TEACHINGS
# Positive expanding repeated motifs are impossible indefinitely; aperiodic
# trajectories and nontrivial cycles are separate questions.
@law(26,'Exclusion of perpetual periodic expansion')
def law_26(depth=8):
    count=0
    for d in range(1,depth+1):
        for bits in itertools.product((0,1),repeat=d):
            P,C,D=parity_affine(bits)
            if P>D: require(Q(C,D-P)<0); count+=1
    return {'expanding_words_checked':count}

###############################################################################
### BOOK VII | GLOBAL CONSERVATION: RUN 07
###############################################################################
### LAW XXVII | Global integrity conservation
### EQUATIONS
# 2^S x_k=3^k x_0+C; reserve=(2^S-3^k)x_0-C.
### TEACHINGS
# Compose the accelerated odd map; the reserve is exactly 2^S(x_0-x_k).
@law(27,'Global integrity conservation')
def law_27(n=27,k=20):
    x=n; w=[]
    for _ in range(k): x,a=oddstep(x);w.append(a)
    P,C,D=valuation_affine(w);r=(D-P)*n-C;require(D*x==P*n+C and r==D*(n-x))
    return {'valuation_word':w,'reserve':r,'endpoint':x}

### LAW XXVIII | Exact coordinate regeneration
### EQUATIONS
# U W_B-V W_A=CV-cU=Delta; U=D-P,V=d-p (both odd).
### TEACHINGS
# The ultrametric valuation of the sum equals the minimum for unequal
# valuations. Equal finite valuations cause cancellation, possibly zero.
@law(28,'Exact coordinate regeneration')
def law_28(n=495):
    P,C,D=N_BRANCHES['A'];p,c,d=N_BRANCHES['B'];U,V=D-P,d-p; X=U*n-C;Y=V*n-c; delta=C*V-c*U
    require(U*Y-V*X==delta)
    if X and delta and Y:
        if v2(X)!=v2(delta): require(v2(Y)==min(v2(X),v2(delta)))
        else: require(v2(Y)>v2(X))
    return {'W_A':X,'W_B':Y,'separation':delta}

### LAW XXIX | Unbounded integrity regeneration
### EQUATIONS
# For each k, a unique congruence cylinder realizes A B^k; A-budget=1.
### TEACHINGS
# The disjoint first branches prevent a second A. Also n=16 M q-5 and
# A(n)=18 M q-5 are congruent mod M, defeating residue-only strict rankings.
@law(29,'Unbounded integrity regeneration')
def law_29(k=8,M=31):
    w='A'+'B'*k;P,C,D=affine(w,N_BRANCHES);n=nres((P,C,D)); n=n or 2*D
    y=oddwalk(n,(1,2)+(1,1,2)*k); require(y==Q(P*n+C,D))
    require(v2(n+5)//3==1)
    x=16*M-5; z=(9*x+5)//8;require(z>x and z%M==x%M)
    return {'start':n,'end':y,'regenerated_blocks':k,'modular_counterexample':x}

### LAW XXX | Global cycle integrity sieve
### EQUATIONS
# For a cycle of k odd transitions, min m: 3^k < 2^S <= (3+1/m)^k.
### TEACHINGS
# Multiply transitions around the cycle. Necessary condition only; do not
# equate a surviving period with the existence of a cycle.
@law(30,'Global cycle integrity sieve')
def law_30(m=100001,limit=128):
    out=[]
    for k in range(1,limit+1):
        P=3**k; S=P.bit_length();
        if (1<<S)*m**k<=(3*m+1)**k: out.append((k,S))
    return {'periods_tested':limit,'survivors':out}

###############################################################################
### BOOK VIII | SPECTRAL DEBT: RUN 08
###############################################################################
### LAW XXXI | Global spectral debt identity
### EQUATIONS
# D_k=S_k-k log2(3); C_k=sum log2(1+1/(3x_i)); log2(x_k/x_0)=C_k-D_k.
### TEACHINGS
# The exact rational identity is primary. Logarithms are display only.
@law(31,'Global spectral debt identity')
def law_31(n=27,k=20):
    x=n;S=0;corr=Q(1)
    for _ in range(k): corr*=Q(3*x+1,3*x);x,a=oddstep(x);S+=a
    require(Q(x,n)==corr*Q(3**k,2**S)); return {'ratio':str(Q(x,n)),'debt':S-k*math.log2(3),'correction':math.log2(corr)}

### LAW XXXII | Distinct-state correction conservation
### EQUATIONS
# prod(1+1/(3x_i)) <= prod(1+1/(3b_i)), b_i smallest distinct admissible states >=m.
### TEACHINGS
# Require distinct x_i with gcd(x_i,6)=1; the initial odd input may be a
# multiple of three, so omit it or handle separately. Sorting proves sharpness
# among unrestricted sets, not among actual trajectories.
@law(32,'Distinct-state correction conservation')
def law_32(states=(7,13,31,61),m=7):
    require(len(set(states))==len(states) and all(x>=m and math.gcd(x,6)==1 for x in states))
    b=[];x=m
    while len(b)<len(states):
        if math.gcd(x,6)==1:b.append(x)
        x+=1
    a=math.prod(Q(3*x+1,3*x) for x in states);upper=math.prod(Q(3*x+1,3*x) for x in b)
    require(a<=upper);return {'actual':str(a),'upper':str(upper),'packing':b}

### LAW XXXIII | Logarithmic correction ceiling
### EQUATIONS
# (1+1/(3x))^18 <= x/(x-6), x>6. For k=2h distinct coprime states >=m>=7:
# product^9 <= (m+6(h-1))/(m-6).
### TEACHINGS
# Pair the two admissible states per six consecutive integers and telescope.
# The inequality (1+t)^18 <= 1/(1-18t) follows from the binomial
# coefficients <=18^j, for t<1/18. Thus C_k=O(log k), not a debt lower bound.
@law(33,'Logarithmic correction ceiling')
def law_33(m=7,h=20):
    require(m>=7 and h>=1); b=[x for x in range(m,m+6*h+6) if math.gcd(x,6)==1][:2*h]
    prod=math.prod(Q(3*x+1,3*x) for x in b); bound=Q(m+6*(h-1),m-6)
    require(prod**9<=bound); return {'length':2*h,'ceiling_log2':math.log2(bound)/9}

### LAW XXXIV | Spectral debt barrier
### EQUATIONS
# n_j=2*8^j-5; D_(2j)=j(3-2 log2 3) -> -infinity.
### TEACHINGS
# No uniform finite debt floor over all starting integers. This family changes
# its starting point as j grows and does not prove infinite expansion.
@law(34,'Spectral debt barrier')
def law_34(j=20):
    n=2*8**j-5; require(oddwalk(n,(1,2)*j)==2*9**j-5)
    return {'debt':j*(3-2*math.log2(3)),'start':n}

###############################################################################
### BOOK IX | ARITHMETIC ENTROPY: RUN 09
###############################################################################
### LAW XXXV | Arithmetic information conservation
### EQUATIONS
# n=3^-k(2^S-C) mod 2^(S+1); relative density among odd inputs=2^-S.
### TEACHINGS
# Odd final output fixes exact valuations, not only divisibility.
@law(35,'Arithmetic information conservation')
def law_35(word=(1,2,1,1,2)):
    P,C,D=valuation_affine(word);r=nres((P,C,D)); require(oddwalk(r,word)==Q(P*r+C,D))
    return {'residue':r,'modulus':2*D,'density':str(Q(1,D))}

### LAW XXXVI | Spectral entropy compression
### EQUATIONS
# F_k(s)=1_{s<=L_k} sum_{j<s}F_{k-1}(j); mu=sum F_k(s)2^-s.
# Chernoff upper bound mu <= (3/5)^k (4/3)^L_k.
### TEACHINGS
# L_k is a supplied necessary expenditure ceiling; the weighted count is exact.
# A finite-depth density bound does not eliminate the countable integer defect.
@law(36,'Spectral entropy compression')
def law_36(k=24,m=7):
    mod=load_archive_module('spectral_integrity_recovery_gi.py');caps=mod.caps(m,k);_,L,total,num=mod.dp_counts(caps)[-1];mu=Q(num,2**L); bound=Q(3,5)**k*Q(4,3)**L
    require(mu<=bound);return {'cap':L,'words':total,'density':str(mu),'bound':str(bound)}

### LAW XXXVII | Fractal geometry of spectral defects
### EQUATIONS
# For formal 2-adic itineraries satisfying the necessary debt ceilings:
# 1/4 <= dim_H(E) <=31/32 (Run 09 covering estimates).
### TEACHINGS
# The A/B subsystem gives a branching lower bound. The upper bound uses
# the expenditure cap and exponentially decaying Hausdorff covering sums.
# Agent GI can check the integer rate inequality, not the infinite covering theorem.
@law(37,'Fractal geometry of spectral defects','CONDITIONAL COVERING THEOREM / FINITE LAB')
def law_37(depth=7):
    require(2**520<5**160*3**96); classes=[(nres(w),2*w[2]) for _,w in layers(depth,N_BRANCHES)]
    require(len(classes)==2**depth and len(set(classes))==len(classes))
    return {'cylinders':len(classes),'dimension_bounds':['1/4','31/32']}

### LAW XXXVIII | Integer realizability barrier
### EQUATIONS
# Nested disjoint cylinders allow diagonal exclusion of every ordinary integer.
### TEACHINGS
# Every finite word is realizable, yet its infinite 2-adic limit need not be an
# ordinary integer. Choose the next branch avoiding the next integer in a list.
@law(38,'Integer realizability barrier')
def law_38(k=32):
    w=ROOT; chosen=''
    for i in range(k):
        n=0 if i==0 else ((i+1)//2)*(1 if i%2 else -1)
        for a,b in N_BRANCHES.items():
            z=append(w,b);r=nres(z)
            if n%(2*z[2])!=r: w=z;chosen+=a;break
        else: raise ArithmeticError('both disjoint children contained integer')
    return {'word':chosen,'residue':nres(w),'modulus':2*w[2],'excluded':k}

###############################################################################
### BOOK X | RESIDUE ESCAPE: RUN 10
###############################################################################
### LAW XXXIX | Exact spectral residue transport
### EQUATIONS
# r'=r+2Dt; t=((d-py-c)/2)*(pP)^(-1) mod d; y=F(r).
### TEACHINGS
# For odd-output cylinders in the original n coordinate, solve the next
# odd-output congruence for the new binary digit block t. Use integer division
# only after checking parity. No future trajectory is inferred from one step.
@law(39,'Exact spectral residue transport')
def law_39(word='ABA',a='B'):
    P,C,D=affine(word,N_BRANCHES);r=nres((P,C,D)); y=(P*r+C)//D
    p,c,d=N_BRANCHES[a];require((d-p*y-c)%2==0)
    t=((d-p*y-c)//2*pow(p*P,-1,d))%d
    new=append((P,C,D),(p,c,d));rr=r+2*D*t
    require(rr==nres(new)); yy=(p*(y+2*P*t)+c)//d;require(yy==Q(new[0]*rr+new[1],new[2]))
    return {'old_residue':r,'new_residue':rr,'expenditure':t,'endpoint':yy}

### LAW XL | Spectral information expenditure
### EQUATIONS
# r'=r+2Dt; t>=0. t>0 implies r'>=2D; infinitely many positive t => r_k -> infinity.
### TEACHINGS
# A zero expenditure means an already encoded prefix extends for free.
# Strict residue growth at every expanding step is false.
@law(40,'Spectral information expenditure')
def law_40(depth=7):
    zeros=positive=0; witness=None
    for k in range(1,depth+1):
        for w,_ in layers(k,N_BRANCHES):
            for a in N_BRANCHES:
                result=law_39(w,a);r=result['old_residue'];rr=result['new_residue'];require(rr>=r)
                if rr==r:zeros+=1; witness=w+a
                else:positive+=1
    require(zeros>0);return {'zero_extensions':zeros,'positive_extensions':positive,'zero_example':witness}

### LAW XLI | Exact fractal dimension
### EQUATIONS
# 8^-s+16^-s=1; z=2^-s solves z^3+z^4=1. Density=(3/16)^k.
### TEACHINGS
# Inverse branches on Z_2 form disjoint contraction cylinders. The dimension
# follows from the self-similar open-set argument; numerical root is display.
@law(41,'Exact fractal dimension')
def law_41(k=8):
    lo,hi=0.,1.
    for _ in range(60):
        x=(lo+hi)/2
        if 8**(-x)+16**(-x)>1:lo=x
        else:hi=x
    mu=sum((Q(1,w[2]) for _,w in layers(k,N_BRANCHES)),Q(0));require(mu==Q(3,16)**k)
    return {'dimension':(lo+hi)/2,'density':str(mu)}

### LAW XLII | Spectral residue exclusion
### EQUATIONS
# M_k=min_{|w|=k} r_w; M_(k+1)>=M_k. M_k>N excludes all n<=N.
### TEACHINGS
# Enumerate odd n cylinders at small depth. A finite lower boundary is not
# proof that M_k diverges as k increases.
@law(42,'Spectral residue exclusion')
def law_42(k=10):
    vals=[min(nres(x) for _,x in layers(j,N_BRANCHES)) for j in range(1,k+1)];require(vals==sorted(vals));return {'minima':vals}

###############################################################################
### BOOK XI | INFORMATION EXHAUSTION: RUN 11
###############################################################################
### LAW XLIII | Minimum integrity search
### EQUATIONS
# Priority queue keyed by r_w; every descendant has residue >=r_w.
### TEACHINGS
# The first complete word popped from a min-heap has the exact minimum.
# If the node budget is exhausted return UNRESOLVED, not a guessed answer.
@law(43,'Minimum integrity search')
def law_43(depth=12,cap=200000):
    root=(1,0,1); heap=[(1,'',root)];pops=0
    while heap and pops<cap:
        r,w,x=heapq.heappop(heap);pops+=1
        if len(w)==depth:return {'status':'EXACT','minimum':r,'word':w,'popped':pops}
        for a,b in N_BRANCHES.items():
            y=append(x,b);rr=nres(y);require(rr>=r);heapq.heappush(heap,(rr,w+a,y))
    return {'status':'UNRESOLVED','popped':pops,'frontier_lower_bound':heap[0][0] if heap else None}

### LAW XLIV | Exact information exclusion
### EQUATIONS
# A minimum residue certificate excludes every smaller positive starting value.
### TEACHINGS
# Cross-check priority search with exhaustive enumeration at modest depth.
# M_k>=4^k is a candidate universal bound, not an established law.
@law(44,'Exact information exclusion')
def law_44(depth=12):
    a=law_43(depth);require(a['status']=='EXACT');m=min(nres(w) for _,w in layers(depth,N_BRANCHES));require(a['minimum']==m)
    return {'minimum':m,'excluded_below':m,'candidate_4_power_holds_at_depth':m>=4**depth}

### LAW XLV | Dimension of slow information escape
### EQUATIONS
# E_beta={w:r_k<=2^(beta S_k) infinitely often}; dim_H(E_beta)<=beta.
### TEACHINGS
# Group cylinders by exponent S, count representatives <=2^(beta S), then
# sum their diameters to any power t>beta. Bounded residues have dimension 0.
@law(45,'Dimension of slow information escape')
def law_45(k=10,beta=Q(1,2)):
    counts=collections.Counter(); beta=Q(beta)
    for _,w in layers(k,N_BRANCHES):
        S=w[2].bit_length()-1;r=nres(w)
        if r**beta.denominator<=2**(beta.numerator*S):counts[S]+=1
    require(all(v**beta.denominator<=2**(beta.numerator*S) for S,v in counts.items()))
    return {'slow_counts':dict(counts),'dimension_upper_bound':str(beta)}

### LAW XLVI | Almost-sure information exhaustion
### EQUATIONS
# Uniform random A/B choices: Pr(r_k<=2^(alpha k))<=2^(-(1-alpha)k), alpha<1.
### TEACHINGS
# Distinct residues and the summable probability bound yield liminf log2(r_k)/k
# >=1 almost surely by Borel-Cantelli. Almost-sure is not universal.
@law(46,'Almost-sure information exhaustion')
def law_46(k=12,alpha=Q(1,2)):
    alpha=Q(alpha);res=[nres(w) for _,w in layers(k,N_BRANCHES)];require(len(set(res))==2**k)
    c=sum(r**alpha.denominator<=2**(alpha.numerator*k) for r in res)
    return {'empirical_exact_word_probability':str(Q(c,2**k)),'upper_bound':2**(float(alpha-1)*k)}

###############################################################################
### BOOK XII | BI-ADIC CONSERVATION: RUN 12
###############################################################################
### LAW XLVII | Reverse spectral integrity
### EQUATIONS
# X={n=13+18q:q>=0}; A_q(8t+7)=9t+8; B_q(16t+5)=27t+9.
# In n coordinates images lie in n=76 mod 81 or n=175 mod 243, within X.
### TEACHINGS
# Disjoint image classes (q=8 mod9 vs q=9 mod27) ensure a unique predecessor.
@law(47,'Reverse spectral integrity')
def law_47(limit=2000):
    edges=0
    for q in range(limit):
        y=fwd(q)
        if y is not None:require(rev(y)==q and y>q);edges+=1
        x=rev(q)
        if x is not None:require(fwd(x)==q and x<q)
    return {'checked_states':limit,'edges':edges}

### LAW XLVIII | Bi-adic information conservation
### EQUATIONS
# F(q)=(Pq+C)/D; future class r mod D; past class s mod P.
# Conditional densities within X: 1/D and 1/P; ratio=P/D.
### TEACHINGS
# Forward binary and backward ternary congruences encode complementary histories.
@law(48,'Bi-adic information conservation')
def law_48(word='ABBA'):
    P,C,D=affine(word);r,s=qres((P,C,D));require(Q(1,D)/Q(1,P)==Q(P,D))
    return {'forward':[r,D],'backward':[s,P],'density_ratio':str(Q(P,D))}

### LAW XLIX | Arithmetic past-future independence
### EQUATIONS
# mu_X(R_k intersect S_l)=(4/27)^k(3/16)^l.
### TEACHINGS
# CRT splits the finite natural-density counts because moduli 2^b and 3^a
# are coprime. This is not independence along a single fixed trajectory.
@law(49,'Arithmetic past-future independence')
def law_49(k=2,l=2):
    a=periodic_indicator(l);b=periodic_indicator(k,True);M,N=len(a),len(b)
    count=sum(a[q%M]*b[q%N] for q in range(M*N)) if M*N<=500000 else sum(a)*sum(b)
    mu=Q(count,M*N);require(mu==Q(4,27)**k*Q(3,16)**l)
    return {'joint_density':str(mu),'period':M*N}

### LAW L | Minimum-origin integrity
### EQUATIONS
# If positive odd n=4 mod9, A^(-1)(n)=(8n-5)/9<n.
# Thus global n-minimum M_k cannot be 4 mod9.
### TEACHINGS
# This minimum is over all positive odd n cylinders, not the q-restricted
# minimum. Prepending the valid A step gives a smaller eligible start.
@law(50,'Minimum-origin integrity')
def law_50(depth=9):
    minima=law_42(depth)['minima'];require(all(m%9!=4 for m in minima));return {'n_minima':minima}

###############################################################################
### BOOK XIII | BI-ADIC INTEGRITY OPERATOR: RUN 13
###############################################################################
### LAW LI | Universal finite-chain realization
### EQUATIONS
# F_w=(Pq+C)/D. q=1 mod9, q=-C/P mod16D gives a complete chain;
# CRT produces 0<=q<144D.
### TEACHINGS
# Root class has no predecessor; endpoint is 0 mod16 so no successor.
# Every finite word occurs even if every actual chain is finite.
@law(51,'Universal finite-chain realization')
def law_51(word='ABBA'):
    P,C,D=affine(word);r=(-C*pow(P,-1,16*D))%(16*D);q=crt(r,16*D,1,9);y=walk_q(q,len(word))
    require(rev(q) is None and y is not None and fwd(y) is None and y==Q(P*q+C,D));return {'start_q':q,'end_q':y,'word':word}

### LAW LII | Bi-adic spectral conservation
### EQUATIONS
# |P/D|_2=D, |P/D|_3=1/P; Jacobian J=D/P; (P/D)J=1.
### TEACHINGS
# On Z_2 x Z_3 use the componentwise affine map on the admissible domain.
# The weighted pullback sqrt(J) f(F(x)) is a partial isometry: its initial
# projection is the image, final projection is the domain. Here the finite
# calculation checks normalization, not the infinite-dimensional theorem.
@law(52,'Bi-adic spectral conservation')
def law_52(word='ABA'):
    P,C,D=affine(word);J=Q(D,P);require(Q(P,D)*J==1);return {'real_expansion':str(Q(P,D)),'Haar_Jacobian':str(J)}

### LAW LIII | Spectral radius blindness
### EQUATIONS
# Arbitrarily long complete finite chains => ||T^k||=1, rho(T)=1,
# spec(T) = closed unit disk. Approximate eigenvector v=(1,lambda,...,lambda^k).
### TEACHINGS
# The residual on a backward shift is |lambda|^(2k+2)/sum_j |lambda|^(2j).
# This does not demonstrate a genuine eigenvector on the infinite integer graph.
@law(53,'Spectral radius blindness')
def law_53(k=24,lam=Q(1,2)):
    require(abs(lam)<=1);den=sum(lam**(2*j) for j in range(k+1));res=lam**(2*k+2)/den
    return {'chain_length':k+1,'squared_normalized_residual':str(res)}

### LAW LIV | Atomic spectral integrity
### EQUATIONS
# On ell^2(N0), (Tf)(q)=f(F(q)) or 0. No infinite ray iff no nonzero point
# spectrum; E_k=T^k(T*)^k projects onto forward survivors, E_inf=strong lim E_k.
### TEACHINGS
# Terminal states force nonzero-eigenvalue functions to vanish backwards.
# On an infinite ray f(q_j)=lambda^j, 0<|lambda|<1, gives a genuine eigenvector.
# For this graph zero is indeed an eigenvalue (there are roots). The finite
# demonstration is truncated and does not decide the infinite graph.
@law(54,'Atomic spectral integrity','EQUIVALENCE / UNIVERSAL ESCAPE UNRESOLVED')
def law_54(N=1000,k=5):
    forward={q for q in range(N) if survives(q,k)}
    # Compute forward survivors without clipping endpoints; check disjoint endpoints.
    ends={walk_q(q,k) for q in forward};require(len(ends)==len(forward))
    return {'forward_projection_rank_on_sample':len(forward),'sample_size':N,'infinite_limit':'UNRESOLVED'}

###############################################################################
### BOOK XIV | ATOMIC RIGIDITY: RUN 14
###############################################################################
### LAW LV | Canonical past-future conservation
### EQUATIONS
# (9/11)(P-D)<=C<=P-D; Pr+C=Ds; F(r+Dt)=s+Pt.
### TEACHINGS
# The coefficient ratio C/(P-D) is a weighted average of the branch ratios
# 1 and 9/11 under composition. It places the image representative in [0,P).
@law(55,'Canonical past-future conservation')
def law_55(word='ABBA',t=17):
    P,C,D=affine(word);require(Q(9,11)*(P-D)<=C<=P-D);r,s=qres((P,C,D));q=r+D*t;y=walk_q(q,len(word));require(y==s+P*t and q//D==y//P)
    return {'r':r,'s':s,'shared_quotient':t}

### LAW LVI | Exact two-sided spectral defect
### EQUATIONS
# E=P-D-C; (r+1)/D-(s+1)/P=E/(PD).
# E_new=pE+(p-d-c)D; branch defects 0 (A) and 2 (B).
### TEACHINGS
# The defect distinguishes ordered words even at identical P and D.
@law(56,'Exact two-sided spectral defect')
def law_56(word='ABBA'):
    P,C,D=ROOT;E=0
    for a in word:
        p,c,d=BRANCHES[a];E=p*E+(p-d-c)*D;P,C,D=append((P,C,D),(p,c,d));require(E==P-D-C)
    r,s=qres((P,C,D));require(Q(r+1,D)-Q(s+1,P)==Q(E,P*D) and 0<=E<=Q(2,11)*(P-D));return {'defect':E,'normalized':str(Q(E,P*D))}

### LAW LVII | Universal repetition rigidity
### EQUATIONS
# Prefix u has multiplier R_u=U/H; repeated motif w=(P,C,D), L repetitions.
# D^L divides (P-D)x+C, hence q+1 >= D^L/((P-D)R_u).
### TEACHINGS
# Positive integer W provides a divisibility budget. The prefix upper bound
# x+1<=R_u(q+1) turns local arithmetic into a global starting-size constraint.
@law(57,'Universal repetition rigidity')
def law_57(prefix='AB',motif='BA',L=4):
    W=affine(prefix+motif*L);q,_=qres(W);U,_,H=affine(prefix);P,C,D=affine(motif);x=walk_q(q,len(prefix));require(((P-D)*x+C)%D**L==0)
    bound=Q(D**L*H,(P-D)*U);require(q+1>=bound);return {'start':q,'lower_bound_on_q_plus_one':str(bound)}

### LAW LVIII | Weighted spectral rigidity
### EQUATIONS
# Uncompensated T on ell^2((q+1)^alpha): ||T^k||=(8/9)^(alpha*k/2).
# On ell^2(e^q): rho(T)=0, even if a ray exists.
### TEACHINGS
# A(q)+1=(9/8)(q+1) attains the polynomial-weight bound along A^k.
# Exponential weights force rapidly decreasing norms and compactness.
# Changing the metric without transporting the operator can hide a defect.
@law(58,'Weighted spectral rigidity')
def law_58(k=5,alpha=4):
    P,C,D=affine('A'*k);r,s=qres((P,C,D));ratio=Q(r+1,s+1);require(ratio==Q(8,9)**k)
    return {'exact_squared_power_norm':str(ratio**alpha),'spectral_radius':(8/9)**(alpha/2),'exponential_radius':0}

###############################################################################
### BOOK XV | REPRESENTATION INVARIANCE: RUN 15
###############################################################################
### LAW LIX | Gauge-invariant spectral integrity
### EQUATIONS
# J_w f=sqrt(w) f; U_w=J_w^-1 T J_w; coefficient sqrt(w(F(q))/w(q)).
### TEACHINGS
# J_w is unitary from weighted space to unweighted space, even if w is
# unbounded. It is not necessarily a bounded similarity on a single space.
@law(59,'Gauge-invariant spectral integrity')
def law_59(q=7):
    y=fwd(q); require(y is not None);w=lambda x:(x+1)**4; coef2=Q(w(y),w(q));require(coef2*w(q)==w(y));return {'squared_gauge_coefficient':str(coef2)}

### LAW LX | Directional spectral integrity
### EQUATIONS
# T^k ->0 strongly always; (T*)^k ->0 strongly iff no infinite forward ray.
### TEACHINGS
# T shifts a basis vector toward its unique predecessor, which must terminate
# because it strictly decreases. T* shifts along successors. Do not interchange
# T^k(T*)^k and (T*)^k T^k.
@law(60,'Directional spectral integrity','EQUIVALENCE / UNIVERSAL ESCAPE UNRESOLVED')
def law_60(N=500,k=3):
    require(fwd(7)==8 and rev(7) is None and rev(9)==5 and fwd(9) is None)
    return {'forward':sum(survives(q,k) for q in range(N)),'backward':sum(survives(q,k,rev) for q in range(N)),'infinite_forward':'UNRESOLVED'}

### LAW LXI | Atomic trace integrity
### EQUATIONS
# G_k(z)=Tr(W_z E_k)=sum_{|w|=k} z^r/(1-z^D); W_z e_q=z^q e_q.
# z^M<=G_k(z)<=z^M/(1-z), 0<z<1.
### TEACHINGS
# Summability of the weight z^q permits dominated convergence for the
# decreasing survivor sets. G_inf(z)=0 at one interior positive z iff no infinite survivor.
@law(61,'Atomic trace integrity')
def law_61(k=2,z=Q(1,2)):
    z=Q(z);require(0<z<1);classes=[(qres(w)[0],w[2]) for _,w in layers(k)];M=min(r for r,_ in classes)
    g=sum((z**r/(1-z**d) for r,d in classes),Q(0));require(z**M<=g<=z**M/(1-z));return {'minimum_q':M,'trace':str(g)}

### LAW LXII | Arithmetic regularity obstruction
### EQUATIONS
# mu(S_k)=(3/16)^k; any progression of density 1/m exceeds this for large k.
### TEACHINGS
# Each progression contains a terminating state; continuous eigenfunctions with
# nonzero eigenvalue vanish on a dense subset and thus vanish identically.
# Rational binary-coefficient generating functions are eventually periodic;
# density zero then forces finite support, incompatible with an infinite ray.
@law(62,'Arithmetic regularity obstruction')
def law_62(m=17,r=3):
    require(m>0 and 0<=r<m);k=0
    while Q(3,16)**k>=Q(1,m):k+=1
    # CRT/periodicity guarantees a terminating state in one joint period.
    period=16**k;steps=period//math.gcd(period,m)
    witness=next(q for q in (r+m*t for t in range(steps)) if not survives(q,k))
    return {'modulus':m,'residue':r,'terminating_witness':witness,'steps_bound':k}

###############################################################################
### BOOK XVI | ANALYTIC RIGIDITY: RUN 16
###############################################################################
### LAW LXIII | Adaptive arithmetic compression
### EQUATIONS
# Stop each word when D>=N; every surviving q<N is one of the leaf residues.
### TEACHINGS
# Each leaf contains at most one candidate below N. This is a finite filter,
# not a complete proof of termination for candidates that remain.
@law(63,'Adaptive arithmetic compression')
def law_63(N=2**20):
    require(N>=1);leaves=stopping(N); candidates=sorted(qres(w)[0] for _,w in leaves if qres(w)[0]<N)
    require(len(set(candidates))==len(candidates));return {'population':N,'leaves':len(leaves),'candidate_count':len(candidates),'sample_candidates':candidates[:8]}

### LAW LXIV | Universal fractal sparsity
### EQUATIONS
# sum_leaf D^-s=1; N<=D<16N; #S_inf below N <=(16N)^s <=(16N)^(7/24).
### TEACHINGS
# Weights split exactly since 8^-s+16^-s=1. Rational exponent inequality
# certified by the integer comparisons below. The infinite population is sparse.
@law(64,'Universal fractal sparsity')
def law_64(N=2**24):
    require(9**3*11+9**4<11**4 and 2**7*9**24>11**24)
    a=law_63(N);require(a['leaves']**24<=(16*N)**7);return {'leaves':a['leaves'],'integer_power_certificate':True,'exponent':'7/24'}

### LAW LXV | Natural-boundary obstruction
### EQUATIONS
# G!=0 => radius=1 and natural boundary |z|=1 (Pólya–Carlson theorem).
# G D-finite iff G=0, for the actual infinite survivor sequence.
### TEACHINGS
# Integer coefficients, infinite support, and nonrationality are required.
# D-finite functions have only finitely many possible finite-plane singularities.
# The code demonstrates finite approximants; it does not prove D-finiteness.
@law(65,'Natural-boundary obstruction','CONDITIONAL ANALYTIC THEOREM / OPEN REGULARITY')
def law_65(k=3):
    a=periodic_indicator(k);require(sum(a)==3**k)
    return {'finite_approximant_period':len(a),'finite_approximant_is_rational':True,'limit_D_finite':'UNRESOLVED'}

### LAW LXVI | Root-ray spectral conservation
### EQUATIONS
# H(u)=sum_roots(q+1)^-u; Z(u)=sum_survivors(q+1)^-u.
# H/(1-(16/27)^u)<=Z<=H/(1-(8/9)^u), u>0.
### TEACHINGS
# On an infinite ray, 9/8 <= (q_next+1)/(q+1) <=27/16.
# For a finite length L use truncated geometric sums instead. Sparsity
# additionally implies Z(u)<infinity for u>s.
@law(66,'Root-ray spectral conservation')
def law_66(word='ABABBA',u=2):
    require(u>0 and isinstance(u,int));q=law_51(word)['start_q'];x=q;z=Q(1,(q+1)**u);h=z
    for _ in word:
        y=fwd(x);require(Q(9,8)<=Q(y+1,x+1)<=Q(27,16));x=y;z+=Q(1,(x+1)**u)
    lo=h*sum(Q(16,27)**(u*j) for j in range(len(word)+1));hi=h*sum(Q(8,9)**(u*j) for j in range(len(word)+1));require(lo<=z<=hi)
    return {'finite_chain_sum':str(z),'lower':str(lo),'upper':str(hi)}

###############################################################################
### BOOK XVII | DIFFERENTIAL CLOSURE: RUN 17
###############################################################################
### LAW LXVII | Explosive differential complexity
### EQUATIONS
# G_k has a pole at every primitive 16^k-th root; deg p_m>=16^k/2.
### TEACHINGS
# Only the all-B word has full denominator; all other terms are analytic
# there. A leading polynomial must vanish at each pole. Law LXXI strengthens
# the lower bound to the entire period.
@law(67,'Explosive differential complexity')
def law_67(k=10):
    require(k>=1);return {'primitive_poles':16**k//2,'minimum_leading_degree_lower_bound':16**k//2}

### LAW LXVIII | Odd-radix information dispersion
### EQUATIONS
# x_j=value_b(u v^j w), b odd, B=b^len(v), x_(j+1)-x_j=K B^j.
# v2(x_(2i+e)-x_(2j+e))=v2(K(B+1))+v2(i-j).
### TEACHINGS
# Lifting the exponent gives exact equidistribution of even/odd subsequences
# over their binary residue classes. Their intersection with S_k has relative
# density at most min(1,2^h(3/16)^k). This excludes an all-survivor pumped family.
@law(68,'Odd-radix information dispersion')
def law_68(b=3,u='1',v='02',w='1',k=3):
    require(b%2==1 and u and u[0]!='0' and v);B=b**len(v);x=lambda j:int(u+v*j+w,b);K=x(1)-x(0);require(K>0);h=v2(K*(B+1))
    for e in (0,1):
        for i in range(1,8): require(v2(x(2*i+e)-x(e))==h+v2(i))
    # Compute exact modular recurrence period for x_j (avoid huge strings).
    M=16**k; a=x(0)%M;d=K%M;seen={};hits=[]
    while (a,d) not in seen:
        seen[a,d]=len(hits);hits.append(int(survives(a,k)));a=(a+d)%M;d=d*B%M
    hits=hits[seen[a,d]:];density=Q(sum(hits),len(hits));bound=min(Q(1),2**h*Q(3,16)**k);require(density<=bound)
    return {'height':h,'period':len(hits),'density':str(density),'bound':str(bound)}

### LAW LXIX | Regular-language integrity obstruction
### EQUATIONS
# Infinite canonical odd-base regular subset of S_inf => pumped uv^jw,
# contradicting Law LXVIII. For an m-state infinite regular subset of S_k:
# b^(2m+1) 3^k > 16^k (a conservative lower bound).
### TEACHINGS
# Pump inside a prefix of bounded length while preserving canonical leading
# digit. The pumped family has a bounded binary height: v2(K) is unaffected
# by its odd-base suffix multiplier. This is conditional on an infinite
# recognized subset, not an assertion about the existence of S_inf.
@law(69,'Regular-language integrity obstruction')
def law_69(b=3,k=32):
    require(b>=3 and b%2==1 and k>=1);m=0
    while b**(2*m+1)*3**k<=16**k:m+=1
    return {'base':b,'survival_depth':k,'minimum_states_lower_bound':m,'infinite_regular_subset':'EXCLUDED_BY_PUMPING_ARGUMENT'}

### LAW LXX | Finite spectral section closure
### EQUATIONS
# K_b(a)={a_(b^e n+r)}; finite dimension d implies <=2^d distinct binary sections.
# For odd b>=3, finite section span of actual survivor indicator iff a=0.
### TEACHINGS
# A d-dimensional space of sequences has d evaluation coordinates separating
# its elements. Binary entries imply at most 2^d possibilities. A finite kernel
# gives a finite automaton. This is a closure criterion, not a closure proof.
@law(70,'Finite spectral section closure','EQUIVALENCE / FINITENESS UNRESOLVED')
def law_70(d=3):
    seq=list(itertools.product((0,1),repeat=d));require(len(seq)==2**d);return {'finite_binary_section_bound':2**d,'actual_survivor_kernel':'UNRESOLVED'}

###############################################################################
### BOOK XVIII | MIXED-RADIX CLOSURE: RUN 18
###############################################################################
### LAW LXXI | Full prime-power spectral visibility
### EQUATIONS
# M=p^h, H(z)=sum a_r z^r. p does not divide H(1) => H(zeta)!=0
# for all M-th roots of unity. Rank circulant=M; H/(1-z^M) has M poles.
### TEACHINGS
# If H vanished at a root of order p^j, Phi_(p^j) divides H over Z[z];
# evaluation at 1 gives p|H(1), contradiction. In the restricted forward
# system H(1)=3^k, M=16^k. Exact ODE leading degree=M, since differentiating
# (1-z^M)G=H sufficiently often gives a homogeneous equation of that degree.
# The certificate below checks cyclotomic residue groups with exact integers.
def prime_power_certificate(a,p):
    a=list(map(int,a));M=len(a);require(M>=1 and p>=2 and all(p%i for i in range(2,math.isqrt(p)+1)))
    x=M
    while x%p==0:x//=p
    require(x==1,'not a prime power');total=sum(a);require(total%p!=0,'nondivisibility premise fails');rows=[];m=M
    while m>1:
        h=m//p;j=next(i for i in range(h) if len({a[i+t*h] for t in range(p)})>1)
        rows.append({'order':m,'residue':j,'bins':[a[j+t*h] for t in range(p)]})
        a=[sum(a[i+t*h] for t in range(p)) for i in range(h)];m=h;require(sum(a)==total)
    return {'period':M,'sum':total,'exact_fourier_rank':M,'cyclotomic_witnesses':rows}

@law(71,'Full prime-power spectral visibility')
def law_71(k=3):
    a=periodic_indicator(k);require(sum(a)==3**k);return prime_power_certificate(a,2)

### LAW LXXII | Reverse spectral visibility
### EQUATIONS
# Past period N=27^k, coefficient sum=4^k not divisible by 3; Fourier rank=N.
### TEACHINGS
# Unique reverse edges imply disjoint ternary classes. The same prime-power
# certificate works for any integer-valued periodic sequence under its premise.
@law(72,'Reverse spectral visibility')
def law_72(k=3):
    a=periodic_indicator(k,True);require(sum(a)==4**k);return prime_power_certificate(a,3)

### LAW LXXIII | Two-sided spectral multiplication
### EQUATIONS
# CRT: Fourier(c)(chi2,chi3)=Fourier(a)(chi2)*Fourier(b)(chi3).
# Joint rank=16^l 27^k; mixed 2/3 section span >=16^l+27^k for k,l>=1.
### TEACHINGS
# Pure-power sections freeze one coordinate and span shifts on the other.
# The spaces intersect in constants; c itself adds a mixed-frequency vector.
# Symbolic rank uses factor certificates, not a giant materialized matrix.
@law(73,'Two-sided spectral multiplication')
def law_73(k=2,l=3):
    require(k>=1 and l>=1);f=law_71(l);r=law_72(k);M,N=f['period'],r['period'];require(math.gcd(M,N)==1)
    return {'exact_joint_rank':M*N,'accepted_residues':f['sum']*r['sum'],'mixed_section_lower_bound':M+N}

### LAW LXXIV | Matched mixed-radix integrity transport
### EQUATIONS
# a_(D_w t+r_w)=a_(P_w t+s_w); V=span matched ternary sections.
# dim V<=dim K2<=15 dim V, when dim V finite; K2 is complete binary section span.
### TEACHINGS
# At binary scale H=2^e, stop words at D>=H. D/H=m in {1,2,4,8}.
# For offset r, interleave matched sections in slots j=(r_w-r)/H.
# There are 1+2+4+8=15 distinct interleaving maps. For finite-depth indicators
# the target depth must be decreased by the word length. The full ternary
# kernel may contain unmatched sections. No claim of finite-dimensional V,
# complete ternary generation, or restricted universal escape is justified.
@law(74,'Matched mixed-radix integrity transport','CONDITIONAL DIMENSION THEOREM / CLOSURE UNRESOLVED')
def law_74(e=7,L=12,samples=12):
    H=2**e;groups=collections.defaultdict(list)
    for word,w in stopping(H):
        P,C,D=w;r,s=qres(w);m=D//H;j=r//H;require(m in (1,2,4,8) and len(word)<=L)
        groups[r%H].append((m,j,P,s,len(word)))
    checks=0
    for r in range(H):
        for t in range(samples):
            rhs=0
            for m,j,P,s,k in groups[r]:
                if t%m==j: rhs+=int(survives(s+P*((t-j)//m),L-k))
            require(rhs==int(survives(H*t+r,L)));checks+=1
    return {'finite_transport_checks':checks,'dimension_factor':15,'matched_closure':'UNRESOLVED','full_ternary_closure':'UNRESOLVED'}

###############################################################################
### NATIVE AGENT GI v13 | PROPOSE, CHALLENGE, REPAIR, PROVE, VERIFY
###############################################################################
# The embedded original engine is byte-preserved and loaded as a module, not
# replaced by assertions or a simulated solver. These jobs cover only elementary
# polynomial obligations accepted by its proof kernel. Native PROVED means that
# exact job was accepted and replayed; it does not certify the surrounding
# infinite-dimensional, number-theoretic, or analytic theorem.
_ARCHIVE = None
_MODULES = {}

def archive():
    global _ARCHIVE
    if _ARCHIVE is not None:return _ARCHIVE
    # Stored as readable comment lines; parse the complete on-disk Python file.
    out={};name=None;lines=[];expected=None
    for line in Path(__file__).read_text(encoding='utf-8').splitlines(keepends=True):
        if line.startswith('# === BEGIN ORIGINAL SOURCE: '):
            name,expected=line.rstrip('\n').split(': ',1)[1].split(' SHA256=');lines=[]
        elif line.startswith('# === END ORIGINAL SOURCE ===') and name is not None:
            raw=''.join(lines).encode('utf-8');require(hashlib.sha256(raw).hexdigest()==expected,'archive checksum mismatch: '+name);out[name]=raw;name=None
        elif name is not None and line.startswith('#| '):lines.append(line[3:])
    require(name is None and 'agent_gi13_proof_directed.py' in out,'incomplete source archive');_ARCHIVE=out;return out

def load_archive_module(name):
    if name not in _MODULES:
        import types
        key='cornfieldlabs_embedded_'+name.removesuffix('.py');m=types.ModuleType(key);m.__file__=str(Path(__file__).resolve().parent/name);sys.modules[key]=m
        exec(compile(archive()[name],m.__file__,'exec'),m.__dict__);_MODULES[name]=m
    return _MODULES[name]

def run_agent_gi():
    gi=load_archive_module('agent_gi13_proof_directed.py');jobs=[]
    def check(name,coeff,expected='PROVED'):
        job={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
        rep=gi.solve_job(job);require(rep['verdict']==expected and gi.verify_report(rep,job),name)
        bad=copy.deepcopy(rep);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});require(not gi.verify_report(bad,job),'tamper accepted')
        jobs.append({'name':name,'job':job,'report':rep,'replayed':True,'tamper_rejected':True})
    check('XXIV coordinate conflict minimum',[18,-0,2]) # variable is kappa-2
    check('XXI false strict descent at q=0',[-2,2],'DISPROVED')
    check('XXI repaired q>=1',[0,2])
    check('XXXVII covering rate',[5**160*3**96-2**520])
    check('LXIV rational dimension bracket 1',[11**4-9**3*11-9**4])
    check('LXIV rational dimension bracket 2',[2**7*9**24-11**24])
    for a,(p,c,d) in BRANCHES.items():
        r,s=qres((p,c,d));check(a+' strict growth',[s-r,p-d]);check(a+' inverse identity',[d*s-c-p*r]);check(a+' false nonexpansion',[r-s,d-p],'DISPROVED')
    check('LXXIV interleaving budget',[15-sum((1,2,4,8))])
    return {'engine_sha256':hashlib.sha256(archive()['agent_gi13_proof_directed.py']).hexdigest(),'jobs':jobs,'proved':sum(j['report']['verdict']=='PROVED' for j in jobs),'disproved':sum(j['report']['verdict']=='DISPROVED' for j in jobs),'replayed':len(jobs),'tamper_rejected':len(jobs)}

### PRACTITIONER INTERFACE
# --all runs every tutorial; --law runs one; --teach prints local equations
# and teaching commentary; --gi runs the native proof jobs; --extract recovers
# the byte-preserved drivers and available proof notes for deep reproduction.
# --legacy launches one original driver in a chosen workspace, using its own
# original settings. It is intentionally opt-in (some original runs are heavy).
RUN_FILES={2:'spectral_integrity_propagation.py',3:'spectral_integrity_frontier.py',4:'spectral_integrity_infinite_state.py',5:'spectral_integrity_adaptive_gi.py',6:'spectral_integrity_coordinate_gi.py',7:'spectral_integrity_global_gi.py',8:'spectral_integrity_debt_gi.py',9:'spectral_integrity_recovery_gi.py',10:'spectral_integrity_residue_gi.py',11:'spectral_integrity_exhaustion_gi.py',12:'spectral_integrity_biadic_gi.py',13:'spectral_integrity_operator_gi.py',14:'spectral_integrity_rigidity_gi.py',15:'spectral_integrity_invariant_gi.py',16:'spectral_integrity_analytic_gi.py',17:'spectral_integrity_differential_gi.py',18:'spectral_integrity_mixed_gi.py'}

def extract_sources(directory):
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True)
    for name,raw in archive().items():
        target=directory/name
        if target.exists() and target.read_bytes()!=raw:raise FileExistsError(str(target))
        target.write_bytes(raw)
    return directory

def teaching(n):
    import inspect
    fn=LAWS[n][2];lines=Path(__file__).read_text(encoding='utf-8').splitlines();i=inspect.getsourcelines(fn)[1]-1
    # Some sections contain helpers before their decorator. Search backward for LAW.
    while i>=0 and not lines[i].startswith('### LAW '):i-=1
    if i<0:return ''
    out=[]
    for line in lines[i:]:
        if line.startswith('@law') or line.startswith('def '):break
        if line.startswith('#'):out.append(line.lstrip('#').strip())
    return '\n'.join(out)

def main(argv=None):
    ap=argparse.ArgumentParser(description='CornfieldLabs: 74 laws, algorithms and research principles')
    g=ap.add_mutually_exclusive_group();g.add_argument('--list',action='store_true');g.add_argument('--law',type=int,choices=range(1,75));g.add_argument('--all',action='store_true');g.add_argument('--gi',action='store_true');g.add_argument('--extract',type=Path);g.add_argument('--legacy',type=int,choices=sorted(RUN_FILES))
    ap.add_argument('--teach',action='store_true');ap.add_argument('--with-gi',action='store_true',help='also run native proof jobs after tutorial labs');ap.add_argument('--json',type=Path);ap.add_argument('--workspace',type=Path,default=Path('spectral_integrity_replay'));ap.add_argument('legacy_args',nargs=argparse.REMAINDER);args=ap.parse_args(argv)
    if args.list:
        for i,(title,status,_) in sorted(LAWS.items()):print(f'{i:02d} | {title} [{status}]')
        return 0
    if args.extract:
        p=extract_sources(args.extract);print(f'Extracted {len(archive())} verified originals to {p}');return 0
    if args.legacy:
        p=extract_sources(args.workspace.resolve());extra=args.legacy_args
        if extra and extra[0]=='--':extra=extra[1:]
        return subprocess.run([sys.executable,str(p/RUN_FILES[args.legacy]),*extra],cwd=p).returncode
    if args.gi:
        result=run_agent_gi();print(json.dumps({k:v for k,v in result.items() if k!='jobs'},indent=2))
        if args.json:args.json.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
        return 0
    numbers=[args.law] if args.law else sorted(LAWS);rows=[];failures=0
    for i in numbers:
        title,status,fn=LAWS[i];print(f'\nLAW {i:02d} | {title} [{status}]')
        if args.teach:print(teaching(i))
        try:
            value=fn();row={'law':i,'title':title,'scope':status,'lab_status':'PASS','result':value}
        except Exception as exc:
            failures+=1;row={'law':i,'title':title,'scope':status,'lab_status':'FAIL','error':repr(exc)}
        rows.append(row);print(json.dumps(row,default=str,ensure_ascii=False))
    result={'scope':'Finite practitioner labs; universal closure unresolved. PASS is not an open-problem proof.','labs':rows,'passed':len(rows)-failures,'failed':failures}
    print(f'\nLAB SUMMARY: {len(rows)-failures}/{len(rows)} passed. {failures} failed. Universal Collatz: UNRESOLVED.')
    if args.with_gi:
        native=run_agent_gi();result['native_agent_gi']=native
        print('AGENT GI:',json.dumps({k:v for k,v in native.items() if k!='jobs'}))
    if args.json:args.json.write_text(json.dumps(result,indent=2,default=str)+'\n',encoding='utf-8')
    return int(bool(failures))

###############################################################################
### POSTLUDE | THE HARVEST BECOMES THE SEED
# A mathematical law earns its place through stated assumptions, proof,
# reproducible execution and an honest account of what it cannot establish.
# The remaining frontier is spectral algebraic independence: generation of
# unmatched ternary sections and finite closure without presupposing escape.
# CornfieldLabs: Where computational ideas grow.
###############################################################################

# Further reading: Eckart–Young singular-value approximation; Terras and Everett
# stopping-time results; Borel–Cantelli; Chinese remainder theorem; Pólya–Carlson;
# regular-language pumping lemma; cyclotomic polynomials and finite automata kernels.
# These are established mathematical tools, not claims of original discovery.
# The original source archive follows. Use --extract to recover exact source
# files; their SHA-256 hashes are checked before import or execution.

# === BEGIN ORIGINAL SOURCE: spectral_integrity_adaptive_gi.py SHA256=f5b4e7e889f51fa241657a81b7712a3d2c6381c83384167426c4721aac3b5fe9
#| """CornfieldLabs | Spectral Integrity Run 05: Adaptive Integrity Closure.
#| Based on Robert W. Jones, The Law of Spectral Integrity (2025).
#| New AI-assisted research driver. Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| Requires the original agent_gi13_proof_directed.py next to this file or in files/.
#| Run: python spectral_integrity_adaptive_gi.py [--max-run 32] [--sample 100000]
#| The native Agent GI proves exact rational polynomial inequalities; the driver
#| constructs the Collatz reductions. No claim of a universal Collatz proof.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json
#| from pathlib import Path
#| from fractions import Fraction
#| HERE=Path(__file__).resolve().parent
#| 
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py',HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.exists():
#|             spec=importlib.util.spec_from_file_location('native_agent_gi13',p)
#|             gi=importlib.util.module_from_spec(spec); spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI 13 source required; no fallback.')
#| 
#| def T(n): return (3*n+1)//2 if n%2 else n//2
#| 
#| def block(n):
#|     assert n>0 and n%2
#|     y=n; a=b=0
#|     while y%2: y=T(y); a+=1
#|     while not y%2: y=T(y); b+=1
#|     return a,b,y
#| 
#| def residue(a,b):
#|     return ((1+(1<<b))*pow(3**a,-1,1<<(b+1)))%(1<<(b+1))
#| 
#| def cylinder(bits):
#|     r,y,A,d=0,0,1,0
#|     for bit in bits:
#|         if y%2!=bit: r+=1<<d; y+=A
#|         assert y%2==bit
#|         y=T(y); A*=3 if bit else 1; d+=1
#|     return r,y,A
#| 
#| def main():
#|     p=argparse.ArgumentParser();p.add_argument('--max-run',type=int,default=32);p.add_argument('--sample',type=int,default=100000);p.add_argument('--out',type=Path,default=HERE/'spectral_integrity_adaptive_gi_results.json'); args=p.parse_args()
#|     gi,sha=load_gi(); reports=[]; tally=collections.Counter(); rows=[]; tamper=0
#|     def certify(name,c0,c1,expected):
#|         nonlocal tamper
#|         j={'kind':'real','coefficients':[str(c0),str(c1)],'domain':{'kind':'ray','lower':'0'}}
#|         r=gi.solve_job(j)
#|         assert gi.verify_report(r,j) and r['verdict']==expected,(name,r)
#|         bad=copy.deepcopy(r);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'})
#|         assert not gi.verify_report(bad,j);tamper+=1
#|         reports.append({'name':name,'report':r});tally[expected]+=1
#|     # Generate all exact two-run cylinders and classify the first block.
#|     for a in range(1,args.max_run+1):
#|         for b in range(1,args.max_run+1):
#|             m0=residue(a,b); stride=1<<(b+1); P=3**a; H=1<<b; D=1<<(a+b)
#|             # n=(2^a)(m0+stride*q)-1; y=(P*(m0+stride*q)-1)/H.
#|             # H*(n-y) = (D-P)*(m0+stride*q) - (H-1).
#|             c0=(D-P)*m0-(H-1); c1=(D-P)*stride
#|             # Challenge the proposed universal strict descent (integer difference >=1).
#|             expected='PROVED' if c0>=H and c1>=0 else 'DISPROVED'
#|             certify(f'block_{a}_{b}_strict_proposal',c0-H,c1,expected)
#|             if c1>0:
#|                 # Integrality forces weak descent, even when the rational bound is weak.
#|                 assert c0>=0
#|                 certify(f'block_{a}_{b}_weak',c0,c1,'PROVED')
#|                 qmin=max(0,(H-c0+c1-1)//c1)
#|                 certify(f'block_{a}_{b}_repair_q{qmin}',c0+c1*qmin-H,c1,'PROVED')
#|                 if qmin: assert c0+c1*(qmin-1)<H
#|                 tally['contracting_slope']+=1
#|                 if qmin:tally['repaired_cylinders']+=1
#|             else:
#|                 qmin=None
#|                 certify(f'block_{a}_{b}_expansion',-c0-H,-c1,'PROVED')
#|                 tally['expanding_slope']+=1
#|             for q in (0,1,2,13):
#|                 m=m0+stride*q;n=(1<<a)*m-1;y=(P*m-1)//H
#|                 assert block(n)==(a,b,y)
#|                 assert H*(n-y)==c0+c1*q
#|                 if c1>0: assert y<=n and (y<n)==(q>=qmin)
#|                 else: assert y>n
#|                 tally['direct_block_checks']+=1
#|             rows.append({'a':a,'b':b,'m0':m0,'m_stride':stride,'reserve_constant':c0,'reserve_slope':c1,'strict_qmin':qmin})
#|     # Refute the adaptive-horizon conjecture: even using complete odd/even blocks,
#|     # (odd,odd,even)^k can maintain expansion for any finite k.
#|     barriers=[]
#|     for k in range(1,65):
#|         bits=[1,1,0]*k;d=len(bits)+1; M=1<<d;r,_,_=cylinder(bits+[1])
#|         assert r==M-5  # terminal odd parity makes the final block complete
#|         y=r;s=0;ineq=[];qmin=0
#|         for j,bit in enumerate(bits,1):
#|             assert y%2==bit;s+=bit;y=T(y)
#|             c0=y-r;c1=3**s*(1<<(d-j))-M
#|             assert c1>0
#|             qmin=max(qmin,(1-c0+c1-1)//c1)
#|             ineq.append((j,c0,c1))
#|         qmin=max(qmin,0,1 if r==0 else 0)
#|         for j,c0,c1 in ineq: certify(f'barrier_{k}_prefix_{j}',c0+c1*qmin-1,c1,'PROVED')
#|         n=r+M*qmin;z=n
#|         assert qmin==0
#|         for bit in bits:
#|             assert z%2==bit;z=T(z);assert z>n;tally['barrier_step_checks']+=1
#|         assert z%2 and z==2*9**k-5
#|         zz=n
#|         for i in range(1,k+1):
#|             aa,bb,zz=block(zz);assert (aa,bb)==(2,1) and zz==2*9**i*8**(k-i)-5
#|             tally['complete_barrier_blocks']+=1
#|         barriers.append({'blocks':k,'residue':r,'modulus':M,'qmin':qmin,'example_n':n,'endpoint':z})
#|     # Independent concrete census: adaptive first descent in variable block count.
#|     hist=collections.Counter();worst=(0,0); unresolved=[]; cycle=[]
#|     for n in range(3,args.sample+1,2):
#|         a,b,y=block(n);tally['census_odd_starts']+=1
#|         if y<n: tally['first_block_descent']+=1
#|         elif y==n: tally['first_block_equal']+=1
#|         else: tally['first_block_growth']+=1
#|         z=y;k=1;seen={n}
#|         while z>=n and k<1000 and z not in seen:
#|             seen.add(z); _,_,z=block(z);k+=1
#|         if z<n:
#|             hist[k]+=1;worst=max(worst,(k,n))
#|         else: unresolved.append(n)
#|         if z in seen and z>=n: cycle.append(n)
#|     # Native abstraction subsystem test, independent of the Collatz reduction.
#|     native=gi.gi13_selftest()
#|     result={'scope':'Exact scoped block inequalities; Collatz global closure UNRESOLVED','source_sha256':sha,'native_engine':'Agent GI v13 original source loaded and executed','parameters':vars(args)|{'out':str(args.out)},'tally':dict(tally),'native_reports':len(reports),'tampered_reports_rejected':tamper,'native_abstraction_selftest':native,'cylinders':rows,'barriers':barriers,'adaptive_census':{'histogram':dict(sorted(hist.items())),'worst_blocks_and_start':worst,'unresolved':unresolved,'cycles':cycle},'reports':reports}
#|     args.out.write_text(json.dumps(result,indent=2,default=str)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('reports','cylinders','barriers')},indent=2,default=str))
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_analytic_gi.py SHA256=c5ff527037af6b76452ed53194cfd2f9d3428521639783b819f73ba3fb093aa3
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 16: spectral analytic rigidity; exact finite audit and native Agent GI jobs.
#| No claim of restricted universal escape or a proof of Collatz.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, math
#| from fractions import Fraction as Q
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| BRANCHES=((9,1,8,3),(27,9,16,4))
#| def load_gi():
#|     for p in (HERE/'files'/'agent_gi13_proof_directed.py',HERE/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_gi13',p)
#|             gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI required')
#| def fwd(q):
#|     if q%8==7:return (9*q+1)//8,3
#|     if q%16==5:return (27*q+9)//16,4
#|     return None
#| def rev(q):
#|     if q%9==8:return (8*q-1)//9
#|     if q%27==9:return (16*q-9)//27
#|     return None
#| def direct_stop(q,L):
#|     b=0
#|     while b<L:
#|         edge=fwd(q)
#|         if edge is None:return False
#|         q,d=edge;b+=d
#|     return True
#| 
#| def frontier(L):
#|     # Prefix-free stopping tree: first total denominator exponent >= L.
#|     # Each leaf is one disjoint residue cylinder.
#|     stack=[(1,0,1,0)];leaves=[];nodes=0
#|     while stack:
#|         P,C,D,b=stack.pop();nodes+=1
#|         if b>=L:
#|             r=(-C*pow(P,-1,D))%D
#|             leaves.append((r,b));continue
#|         for p,c,d,h in BRANCHES:stack.append((p*P,p*C+c*D,d*D,b+h))
#|     return leaves,nodes
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--max-bits',type=int,default=56);ap.add_argument('--census-bits',type=int,default=18);args=ap.parse_args()
#|     if not 4<=args.max_bits<=60 or not 1<=args.census_bits<=20:raise ValueError('bounds')
#|     gi,sha=load_gi();counts=collections.Counter();reports=[]
#|     def certify(name,coeff,expected='PROVED'):
#|         job={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         rep=gi.solve_job(job);assert rep['verdict']==expected and gi.verify_report(rep,job),(name,rep)
#|         bad=copy.deepcopy(rep);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,job)
#|         counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|         reports.append(dict(name=name,job=job,report=rep))
#|     # Universal affine inequalities on each branch, parameter t>=0.
#|     for p,c,d,h in BRANCHES:
#|         r=(-c*pow(p,-1,d))%d;y=(p*r+c)//d
#|         certify(f'{d}_lower_ratio',[8*(y+1)-9*(r+1),8*p-9*d])
#|         certify(f'{d}_upper_ratio',[27*(r+1)-16*(y+1),27*d-16*p])
#|         certify(f'{d}_strict_growth',[y-r,p-d])
#|     # t=9/11 gives a supercritical exponent <7/24, exact rational checks.
#|     certify('subprobability_weight',[11**4-9**3*11-9**4])
#|     certify('rational_exponent_upper',[2**7*9**24-11**24])
#|     certify('false_reverse_weight',[9**3*11+9**4-11**4],'DISPROVED')
#|     # Bracket the exact root z^3+z^4=1 using rational arithmetic.
#|     lo=Q(0);hi=Q(1)
#|     for _ in range(60):
#|         mid=(lo+hi)/2
#|         if mid**3+mid**4<1:lo=mid
#|         else:hi=mid
#|     assert lo**3+lo**4<1<hi**3+hi**4
#|     rows=[]
#|     for L in range(1,args.max_bits+1):
#|         leaves,nodes=frontier(L);N=1<<L
#|         hist=collections.Counter(b for r,b in leaves)
#|         assert all(L<=b<=L+3 for b in hist)
#|         assert len(set(leaves))==len(leaves)
#|         # Prove no congruence overlap: shorter residue cannot be prefix of another.
#|         classes={b:{r for r,h in leaves if h==b} for b in hist}
#|         for r,b in leaves:
#|             assert all((r% (1<<a)) not in classes[a] for a in hist if a<b)
#|             counts['prefix_disjointness_checks']+=1
#|         weight=sum((Q(9,11)**b*n for b,n in hist.items()),Q(0));assert weight<=1
#|         assert len(leaves)*9**(L+3)<=11**(L+3)
#|         # integer certificate for leaf_count <= 2^((L+3)*7/24)
#|         assert len(leaves)**24 <= 2**(7*(L+3))
#|         hits=[r for r,b in leaves if r<N];assert len(hits)==len(set(hits))
#|         counts['stopping_tree_nodes']+=nodes;counts['stopping_tree_leaves']+=len(leaves)
#|         if L<=args.census_bits:
#|             expected={q for q in range(N) if direct_stop(q,L)}
#|             assert expected==set(hits);counts['independent_census_checks']+=N
#|         else:
#|             for q in hits:assert direct_stop(q,L)
#|             counts['independent_hit_checks']+=len(hits)
#|         rows.append(dict(bits=L,N=N,leaves=len(leaves),nodes=nodes,hit_count=len(hits),min_hit=min(hits) if hits else None,leaf_exponents=dict(sorted(hist.items())),kraft_rational=str(weight)))
#|     # Ray decomposition: finite path census; verify all edge bounds and exact Dirichlet
#|     # sandwich at s=1 for finite chains, with a truncation-aware lower bound.
#|     cap=1<<args.census_bits
#|     roots=0;edges=0;covered=set();longest=0
#|     for q in range(cap):
#|         if rev(q) is not None:continue
#|         roots+=1;root=q;x=q;path=[]
#|         while x is not None and x<cap:
#|             assert x not in covered;covered.add(x);path.append(x)
#|             edge=fwd(x)
#|             if edge is None:break
#|             y,_=edge;assert rev(y)==x and 9*(x+1)<=8*(y+1) and 16*(y+1)<=27*(x+1);edges+=1;x=y
#|         m=len(path);longest=max(longest,m)
#|         z=sum((Q(1,v+1) for v in path),Q(0));a=Q(16,27);b=Q(8,9)
#|         assert Q(1,root+1)*(1-a**m)/(1-a)<=z<=Q(1,root+1)*(1-b**m)/(1-b)
#|         counts['finite_ray_dirichlet_checks']+=1
#|     assert len(covered)==cap
#|     counts['census_ray_states']=len(covered);counts['census_ray_edges']=edges
#|     result=dict(status='RESTRICTED_AB_ESCAPE_UNRESOLVED',parameters=vars(args),native_engine_sha256=sha,counts=dict(counts),root_z_bracket=[str(lo),str(hi)],dimension_approx=-math.log2(float((lo+hi)/2)),layers=rows,finite_ray_census=dict(roots=roots,longest_truncated_chain=longest),native_reports=reports,scope='Native GI verifies the listed polynomial subclaims only. The analytic theorems are proved in the notes; no universal escape proof.')
#|     (HERE/'spectral_integrity_analytic_gi_results.json').write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','layers')},indent=2))
#|     for row in rows:
#|         if row['bits'] in (8,16,24,32,40,48,56,args.max_bits):print({k:v for k,v in row.items() if k!='kraft_rational'})
#|     print('All executed assertions passed. Universal escape unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_biadic_gi.py SHA256=dd106bda2ab2caf3dd2e7e4f3ba98c7174eea65702dd5ced71fdf7f079ea18e2
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 12: bi-adic escape, AI-assisted driver. Restricted A/B family only."""
#| import argparse, collections, copy, hashlib, importlib.util, json
#| from fractions import Fraction as F
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| BLOCKS={'A':(9,5,8,(1,2)), 'B':(27,19,16,(1,1,2))}
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py',HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_agent_gi13',p);gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI required')
#| def forward(n):
#|     for a,(p,c,d,vals) in BLOCKS.items():
#|         x=n
#|         for v in vals:
#|             z=3*x+1
#|             if not z or (z&-z).bit_length()-1!=v:break
#|             x=z>>v
#|         else:return a,x
#|     return None
#| def backward(y):
#|     assert y>0 and y%18==13
#|     for a,(p,c,d,_) in BLOCKS.items():
#|         if (d*y-c-4*p)%(9*p)==0:
#|             x=(d*y-c)//p;assert 0<x<y and x%18==13
#|             return a,x
#|     return None
#| def length(n,fn,cap):
#|     k=0
#|     while k<cap:
#|         z=fn(n)
#|         if z is None:break
#|         n=z[1];k+=1
#|     return k
#| def layers(depth):
#|     lev=[(1,0,1,'')];yield lev
#|     for _ in range(depth):
#|         lev=[(p*P,p*C+c*D,d*D,w+a) for P,C,D,w in lev for a,(p,c,d,v) in BLOCKS.items()];yield lev
#| def fclass(P,C,D):
#|     r=((D-C)*pow(P,-1,2*D))%(2*D)
#|     return (((r-13)//2)*pow(9,-1,D))%D,D
#| def bclass(P,C,D):
#|     s=((C+4*P)*pow(D,-1,9*P))%(9*P);assert s%9==4
#|     return (((s-13)//9)*pow(2,-1,P))%P,P
#| def crt(r,d,s,p):return r+d*((s-r)*pow(d,-1,p)%p) if p>1 else r
#| def threshold(k,cap):
#|     # Any global minimum for depth k lies outside X, since A can be prepended to every y in X.
#|     N=4**k-1;stack=[(1,1,1,1,0,'')];edges=pruned=0;deep=0
#|     while stack:
#|         r,P,D,y,j,w=stack.pop();deep=max(deep,j)
#|         if j==k:
#|             n=r if r%9!=4 else r+2*D;assert n<=N and n%9!=4
#|             x=n
#|             for a in w:
#|                 z=forward(x);assert z and z[0]==a;x=z[1]
#|             return dict(depth=k,status='COUNTEREXAMPLE',n=n,word=w,edges=edges)
#|         if edges>=cap:return dict(depth=k,status='UNRESOLVED_CAP',edges=edges,max_depth=deep)
#|         for a,(p,c,d,_) in BLOCKS.items():
#|             t=((d-p*y-c)//2*pow(p*P,-1,d))%d;rr=r+2*D*t;yy=(p*(y+2*P*t)+c)//d;DD=d*D
#|             assert 0<rr<2*DD and yy%2==1
#|             edges+=1
#|             lower=rr if rr%9!=4 else rr+2*DD
#|             if lower>N:pruned+=1;continue
#|             stack.append((rr,p*P,DD,yy,j+1,w+a))
#|     return dict(depth=k,status='PROVED_FINITE_LAYER',edges=edges,pruned=pruned,max_depth=deep)
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=32);ap.add_argument('--cap',type=int,default=4000000);args=ap.parse_args()
#|     gi,sha=load_gi();reports=[];counts=collections.Counter()
#|     def certify(name,coeff,expected='PROVED'):
#|         job={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         report=gi.solve_job(job);assert report['verdict']==expected and gi.verify_report(report,job),(name,report)
#|         bad=copy.deepcopy(report);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,job)
#|         reports.append({'name':name,'job':job,'report':report});counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     for a,(p,c,d,v) in BLOCKS.items():
#|         certify(a+'_positive_growth_on_X',[13*(p-d)+c,18*(p-d)])
#|         certify(a+'_negative_X_cannot_enter_positive',[5*p-c,18*p])
#|         certify(a+'_upper_envelope',[5*(p-d)-c])
#|     certify('A_predecessor_smaller',[18,18]);certify('A_predecessor_positive',[99,144])
#|     certify('normalized_plateau_candidate',[603-4*603],'DISPROVED')
#|     fc=[];bc=[];density=[]
#|     for k,lev in enumerate(layers(12)):
#|         f=[fclass(P,C,D) for P,C,D,w in lev];b=[bclass(P,C,D) for P,C,D,w in lev]
#|         assert sum((F(1,m) for r,m in f),F(0))==F(3,16)**k and sum((F(1,m) for r,m in b),F(0))==F(4,27)**k
#|         counts['exact_density_checks']+=2;density.append(dict(depth=k,forward=str(F(3,16)**k),backward=str(F(4,27)**k)))
#|         for (P,C,D,w),(r,d),(s,p) in zip(lev,f,b):
#|             for lift in (0,1):
#|                 n=13+18*(r+d*lift);y=(P*n+C)//D
#|                 assert D*y==P*n+C and y%18==13 and ((y-13)//18)%p==s
#|                 x=n
#|                 for a in w:
#|                     z=forward(x);assert z and z[0]==a;x=z[1]
#|                 assert x==y
#|                 for a in w[::-1]:
#|                     z=backward(x);assert z and z[0]==a;x=z[1]
#|                 assert x==n;counts['two_sided_word_checks']+=1
#|         if k<=6:fc.append(f);bc.append(b)
#|     for k in range(7):
#|         for l in range(7):
#|             for r,d in fc[l]:
#|                 for s,p in bc[k]:
#|                     q=crt(r,d,s,p);assert 0<=q<d*p and q%d==r and q%p==s
#|                     n=13+18*q;assert length(n,forward,l)==l and length(n,backward,k)==k
#|                     counts['joint_crt_checks']+=1
#|             assert sum((F(1,d) for r,d in fc[l]),F(0))*sum((F(1,p) for s,p in bc[k]),F(0))==F(3,16)**l*F(4,27)**k;counts['joint_density_checks']+=1
#|     N=20000;obs=collections.Counter()
#|     for q in range(N):
#|         n=13+18*q;f=length(n,forward,7);b=length(n,backward,7);obs[b,f]+=1
#|         for j in range(1,5):
#|             assert sum(q%m==r for r,m in fc[j])==(f>=j) and sum(q%m==r for r,m in bc[j])==(b>=j);counts['census_membership_checks']+=2
#|     joint=[]
#|     for k in range(5):
#|         for l in range(5):
#|             exact=sum((N-1-q)//(d*p)+1 for r,d in fc[l] for s,p in bc[k] for q in [crt(r,d,s,p)] if q<N)
#|             actual=sum(v for (b,f),v in obs.items() if b>=k and f>=l);assert exact==actual;counts['census_joint_count_checks']+=1
#|             joint.append(dict(past=k,future=l,count=actual,density=str(F(4,27)**k*F(3,16)**l)))
#|     tests=[]
#|     for k in range(1,args.depth+1):
#|         t=threshold(k,args.cap);tests.append(t);print('threshold',t,flush=True)
#|         if t['status']=='UNRESOLVED_CAP':break
#|     result=dict(status='UNIVERSAL_ESCAPE_UNRESOLVED',native_engine_sha256=sha,parameters=vars(args),counts=dict(counts),densities=density,joint_census=joint,threshold_search=tests,native_reports=reports,scope='Restricted A/B only. Native GI checks polynomial subclaims; independent integer search proves finite thresholds.')
#|     (HERE/'spectral_integrity_biadic_gi_results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','densities','joint_census','threshold_search')},indent=2));print('All executed assertions passed. Universal escape unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_coordinate_gi.py SHA256=bd4b0278570af70e3a87ee00fd70b614275a6fc2f18d7f564a8139b8c44dade8
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 06: Spectral Coordinate Regeneration. AI-assisted standalone driver.
#| Requires original Agent GI 13; never substitutes a mock. Exact integer arithmetic.
#| Claims: affine identities, local repetition bounds, finite period census.
#| No universal Collatz proof or historical novelty claim.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, random
#| from pathlib import Path
#| from fractions import Fraction
#| HERE=Path(__file__).resolve().parent
#| 
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py', HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_agent_gi13',p)
#|             gi=importlib.util.module_from_spec(spec); spec.loader.exec_module(gi)
#|             return gi, hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI 13 required')
#| 
#| def T(n): return (3*n+1)//2 if n&1 else n//2
#| 
#| def affine(bits):
#|     P,C,D=1,0,1
#|     for b in bits:
#|         if b: P,C=3*P,3*C+D
#|         D*=2
#|     return P,C,D
#| 
#| def v2(x):
#|     if not x:return None
#|     x=abs(x);return (x&-x).bit_length()-1
#| 
#| def repeat_budget(n,P,C,D):
#|     v=v2((D-P)*n-C)
#|     return None if v is None else v//(D.bit_length()-1)
#| 
#| def direct(n,bits,limit):
#|     k=0
#|     while k<limit:
#|         y=n
#|         for b in bits:
#|             if y%2!=b:return k
#|             y=T(y)
#|         n=y;k+=1
#|     return k
#| 
#| def block(n):
#|     a=b=0;y=n
#|     while y&1:y=T(y);a+=1
#|     while not y&1:y=T(y);b+=1
#|     return (1,)*a+(0,)*b,y
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=18);ap.add_argument('--sample',type=int,default=30000);ap.add_argument('--out',type=Path,default=HERE/'spectral_integrity_coordinate_gi_results.json');args=ap.parse_args()
#|     if not 1<=args.depth<=22 or args.sample<1:raise ValueError('invalid experiment limits')
#|     gi,sha=load_gi();rng=random.Random(20261207);counts=collections.Counter();reports=[]
#|     def certify(name,coeffs,expected):
#|         j={'kind':'real','coefficients':[str(x) for x in coeffs],'domain':{'kind':'ray','lower':'0'}}
#|         r=gi.solve_job(j)
#|         if not gi.verify_report(r,j) or r['verdict']!=expected:raise AssertionError((name,r))
#|         bad=copy.deepcopy(r);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'})
#|         assert not gi.verify_report(bad,j)
#|         counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tampered_rejected']+=1
#|         reports.append({'name':name,'job':j,'report':r})
#|     # Search translations of complete blocks; disprove common shift using exact identities.
#|     coords=[]
#|     for a in range(1,17):
#|         for b in range(1,17):
#|             P,C,D=affine((1,)*a+(0,)*b)
#|             k=Fraction(C,P-D)
#|             assert (P-D)*k==C
#|             counts['coordinate_identities']+=1
#|             coords.append({'a':a,'b':b,'P':P,'C':C,'D':D,'kappa':str(k)})
#|             # All expanding affine maps have strictly positive displacement on n>=1.
#|             if P>D:certify(f'block_{a}_{b}_expansion',[P-D+C-1,P-D],'PROVED')
#|             # Every map has positive C; a nonnegative shift is impossible for contraction.
#|             if P<D:certify(f'block_{a}_{b}_no_nonnegative_shift',[C,D-P],'PROVED')
#|     # A single real coordinate shift cannot conjugate both blocks to pure dilation.
#|     # (1,1): k=-1; (2,1): k=5. Their residuals sum to a strictly positive constant
#|     # after weighting:  (k+1) + (5-k)=6.
#|     assert affine((1,0))==(3,1,4) and affine((1,1,0))==(9,5,8)
#|     certify('common_nonnegative_shift_candidate',[-1,-1],'DISPROVED') # -(k+1)>=0 necessary for first block
#|     certify('coordinate_conflict_square_floor',[8,-8,2],'PROVED') # (k+1)^2+(k-5)^2-18=2(k-2)^2
#|     certify('coordinate_conflict_negative_halfline',[8,8,2],'PROVED')
#|     certify('positive_constant_common_shift_obstruction',[6,0],'PROVED')
#|     # Enumerate every parity word, not just sampled trajectories, up to depth.
#|     # Parent coefficients extend by a single parity step. Integer cycle fixed point
#|     # candidate exists iff D>P and C divisible by D-P (positive n).
#|     level=[(1,0,0)] # P,C, word encoded with earliest bit as most significant
#|     census=[];fixed=[]
#|     for d in range(1,args.depth+1):
#|         D=1<<d;prevD=D//2;new=[];row=collections.Counter()
#|         for P,C,w in level:
#|             new.append((P,C,w<<1));new.append((3*P,3*C+prevD,(w<<1)|1))
#|         for P,C,w in new:
#|             row['words']+=1
#|             if P>D:row['expanding']+=1
#|             else:
#|                 row['contracting']+=1
#|                 if C and C%(D-P)==0:
#|                     n=C//(D-P);bits=tuple(map(int,f'{w:0{d}b}'));y=n
#|                     for bit in bits:
#|                         assert y%2==bit;y=T(y)
#|                     assert y==n
#|                     row['positive_integral_fixed_words']+=1
#|                     fixed.append({'d':d,'word':''.join(map(str,bits)),'n':n})
#|             if d<=9 and P>D:certify(f'word_{d}_{w}_expansion',[P-D+C-1,P-D],'PROVED')
#|         level=new;census.append({'d':d,**row});counts['parity_words_classified']+=row['words'];counts['positive_integral_fixed_words']+=row['positive_integral_fixed_words']
#|     # Generate repeated arbitrary words with exact admissible residues, then compare
#|     # the valuation budget with a separate step-by-step trajectory checker.
#|     cases=[]
#|     for i in range(args.sample):
#|         d=rng.randrange(1,13);bits=tuple(rng.randrange(2) for _ in range(d));P,C,D=affine(bits)
#|         k=rng.randrange(1,9);M=D**k; # compose the word k times
#|         PP,CC=1,0;DD=1
#|         for _ in range(k): PP,CC,DD=P*PP,P*CC+C*DD,D*DD
#|         assert DD==M
#|         r=(-CC*pow(PP,-1,M))%M
#|         n=r+M*rng.randrange(1,9)
#|         budget=repeat_budget(n,P,C,D)
#|         assert budget is not None and budget>=k
#|         assert direct(n,bits,budget+1)==budget
#|         w=(D-P)*n-C;y=n
#|         for b in bits:assert y%2==b;y=T(y)
#|         assert D*((D-P)*y-C)==P*w
#|         assert v2((D-P)*y-C)==v2(w)-d
#|         counts['repetition_budget_checks']+=1;counts['valuation_transport_checks']+=1
#|         if P>D:counts['expanding_repetition_cases']+=1
#|         if len(cases)<16:cases.append({'bits':''.join(map(str,bits)),'n':n,'budget':budget})
#|     # A local countdown is not global: search actual block changes where the
#|     # next block's countdown increases relative to the preceding block's budget.
#|     resets=[];expansion_resets=[]
#|     for n in range(3,100000,2):
#|         bits,y=block(n);nextbits,z=block(y);P,C,D=affine(bits);p,c,e=affine(nextbits)
#|         before=repeat_budget(n,P,C,D);after=repeat_budget(y,p,c,e)
#|         if before is not None and after is not None and bits!=nextbits and after>before:
#|             counts['finite_countdown_resets']+=1
#|             if P>D and p>e:
#|                 counts['expansion_to_expansion_resets']+=1
#|                 if len(expansion_resets)<8:expansion_resets.append({'n':n,'y':y,'z':z,'word':''.join(map(str,bits)),'next_word':''.join(map(str,nextbits)),'before':before,'after':after})
#|             if len(resets)<8:resets.append({'n':n,'y':y,'z':z,'word':''.join(map(str,bits)),'next_word':''.join(map(str,nextbits)),'before':before,'after':after})
#|         counts['block_switch_census']+=1
#|     result={'status':'GLOBAL_COLLATZ_UNRESOLVED','source_sha256':sha,'native_engine':'original Agent GI 13 loaded and executed','parameters':{'depth':args.depth,'sample':args.sample,'seed':20261207},'counts':dict(counts),'period_census':census,'fixed_words':fixed,'coordinate_table':coords,'sample_repetition_cases':cases,'countdown_reset_examples':resets,'expansion_reset_examples':expansion_resets,'native_reports':reports}
#|     args.out.write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','coordinate_table','sample_repetition_cases','fixed_words')},indent=2));print('positive fixed starts:',sorted({x['n'] for x in fixed}));print('all exact checks passed')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_debt_gi.py SHA256=26a88de2263bae3e0b02c497d4c88a8edfe6e50e6ed311121b500834f8b13d8d
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 08: Global Spectral Debt. AI-assisted research driver.
#| Requires original Agent GI v13. Exact integer certificates, no Collatz proof claim.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, math, random
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| 
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py', HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_agent_gi13',p)
#|             gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI v13 required')
#| 
#| def oddstep(x):
#|     z=3*x+1;a=(z&-z).bit_length()-1;return z>>a,a
#| 
#| def next_allowed(x):
#|     x+=2
#|     while x%3==0:x+=2
#|     return x
#| 
#| def first_allowed(m):
#|     x=m if m%2 else m+1
#|     if x%3==0:x+=2
#|     return x
#| 
#| def pair_bound(m,k):
#|     # For distinct odd states >=m, coprime to 3, m>=7:
#|     # correction product to the ninth power <= num/den.
#|     h=k//2
#|     num,den=(m+6*(h-1),m-6) if h else (1,1)
#|     if k%2:num*=m+6*h;den*=m+6*h-3
#|     return num,den
#| 
#| def poly_for_bernoulli(r,m):
#|     # x*(3x)^r - (x-r/3)*(3x+1)^r >= 0, r=9,18.
#|     # Generate in q=x-m using exact integer polynomial convolution.
#|     from math import comb
#|     A=[comb(r,i)*(3*m)**(r-i)*3**i for i in range(r+1)]
#|     B=[comb(r,i)*(3*m+1)**(r-i)*3**i for i in range(r+1)]
#|     out=[0]*(r+2)
#|     for i in range(r+1):
#|         out[i]+=m*A[i]-(m-r//3)*B[i];out[i+1]+=A[i]-B[i]
#|     return out
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--limit',type=int,default=1000001);ap.add_argument('--period',type=int,default=32768);ap.add_argument('--sample',type=int,default=5000);ap.add_argument('--out',type=Path,default=HERE/'spectral_integrity_debt_gi_results.json');args=ap.parse_args()
#|     assert args.limit>=7 and args.limit%2 and args.period>0
#|     gi,sha=load_gi();counts=collections.Counter();reports=[];rng=random.Random(20261207)
#|     def certify(name,coeffs,expected='PROVED'):
#|         j={'kind':'real','coefficients':list(map(str,coeffs)),'domain':{'kind':'ray','lower':'0'}}
#|         r=gi.solve_job(j);assert r['verdict']==expected and gi.verify_report(r,j),(name,r)
#|         bad=copy.deepcopy(r);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,j)
#|         reports.append({'name':name,'job':j,'report':r});counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     for r in (9,18):
#|         for m in (7,11,101,1001,100001):
#|             certify(f'bernoulli_power_{r}_m{m}',poly_for_bernoulli(r,m))
#|     for m in (7,11,101,1001,100001):
#|         for gap in (2,4,6,12,100):
#|             # (3x+1)(x+gap) - (3(x+gap)+1)x = gap
#|             certify(f'correction_decreases_{m}_{gap}',[gap]);certify(f'false_reverse_monotonicity_{m}_{gap}',[-gap],'DISPROVED')
#|     # Fresh descent census, not borrowed from Run 07.
#|     unresolved=[];maxsteps=0;maxstart=0
#|     for n in range(3,args.limit,2):
#|         x=n
#|         for k in range(1,10001):
#|             x,a=oddstep(x);counts['census_odd_steps']+=1
#|             if x<n:break
#|         else:unresolved.append(n);continue
#|         counts['finite_descent_starts']+=1
#|         if k>maxsteps:maxsteps,maxstart=k,n
#|     # Uniform, closed-form paired, and exact distinct-state cycle sieves.
#|     # No floats; incremental products. Store only surviving periods and S intervals.
#|     sieves=[]
#|     for m,K in [(101,min(args.period,4096)),(1001,min(args.period,4096)),(100001,args.period),(args.limit,args.period)]:
#|         P,P9,U,L,N,D=1,1,1,1,1,1;x=first_allowed(m);surv={s:[] for s in ('uniform','paired','distinct','intersection')}
#|         for k in range(1,K+1):
#|             P*=3;P9*=19683;U*=3*m+1;L*=m;N*=3*x+1;D*=x;x=next_allowed(x)
#|             S=P.bit_length();num,den=pair_bound(m,k)
#|             flags={'uniform':(L<<S)<=U,'paired':(den<<(9*S))<=P9*num,'distinct':(D<<S)<=N}
#|             flags['intersection']=all(flags.values())
#|             for name,ok in flags.items():
#|                 if ok:surv[name].append([k,S])
#|             assert not flags['distinct'] or flags['uniform']
#|             assert not flags['distinct'] or flags['paired']
#|             counts['cycle_periods_checked']+=1;counts['cycle_inequalities_checked']+=3
#|         sieves.append({'minimum_assumed':m,'period_limit':K,'survivors':surv,'counts':{n:len(v) for n,v in surv.items()},'first':{n:v[0] if v else None for n,v in surv.items()}})
#|         print('cycle sieve',m,K,sieves[-1]['counts'],flush=True)
#|     # Test exact correction and distinct bound along real prefixes, stopping at repeat/descent.
#|     # 3^k * product(1+1/(3x_i)) = 2^S*x_k/x_0.
#|     for _ in range(args.sample):
#|         n=first_allowed(rng.randrange(7,1<<30));x=n;seen=set();P=1;S=0;N=D=1;minimum=n
#|         for k in range(1,129):
#|             if x in seen or x<n:break
#|             seen.add(x);minimum=min(minimum,x);N*=3*x+1;D*=x;P*=3
#|             y,a=oddstep(x);S+=a
#|             assert N*n==(D*y)<<S
#|             num,den=pair_bound(minimum,k)
#|             assert pow(N,9)*den<=pow(D*P,9)*num
#|             counts['exact_debt_identities']+=1;counts['paired_bound_checks']+=1
#|             if y>=n:
#|                 assert (den<<(9*S))<=pow(P,9)*num
#|                 counts['survivor_debt_bounds']+=1
#|             x=y
#|     # Disprove any uniform bound on negative debt by a repeated expanding word.
#|     # A=110 has two odd accelerated steps? It has two odd shortcut steps, so S=3 per motif.
#|     # The product ratio 3^(2k)/2^(3k)=(9/8)^k. 9^k>8^k; stronger than 2^b for k=8b.
#|     witnesses=[]
#|     for b in range(1,65):
#|         k=8*b;n=2*8**k-5;x=n;S=0
#|         for j in range(2*k):
#|             x,a=oddstep(x);S+=a
#|         assert x==2*9**k-5 and S==3*k and 9**k> (8**k<<b)
#|         certify(f'false_debt_floor_minus_{b}',[(8**k<<b)-9**k],'DISPROVED')
#|         witnesses.append({'negative_debt_exceeds_bits':b,'motif_repetitions':k,'start':str(n),'end':str(x),'odd_steps':2*k,'valuation_sum':S})
#|         counts['negative_debt_witnesses']+=1
#|     result={'status':'COLLATZ_UNRESOLVED','native_engine_sha256':sha,'parameters':{'limit_exclusive':args.limit,'period':args.period,'sample':args.sample},'counts':dict(counts),'finite_descent':{'unresolved':unresolved,'max_odd_steps':maxsteps,'max_start':maxstart},'cycle_sieves':sieves,'negative_debt_witnesses':witnesses,'native_reports':reports}
#|     args.out.write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({**{k:v for k,v in result.items() if k not in ('native_reports','negative_debt_witnesses','cycle_sieves')},'cycle_sieves':[{k:v for k,v in s.items() if k!='survivors'} for s in sieves]},indent=2));print('All assertions passed; global proof remains unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_differential_gi.py SHA256=d1c377fe9825b79b32b160b023e03deeafc486fb17ae314ddc57872db3563414
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 17: Spectral differential closure via odd-radix regularity.
#| Native GI checks polynomial subclaims, not the infinite survivor problem.
#| All arithmetic experiments are exact. No proof of universal escape.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, math, random
#| from pathlib import Path
#| from fractions import Fraction as Q
#| HERE=Path(__file__).resolve().parent
#| BRANCHES=((9,1,8),(27,9,16))
#| 
#| def load_gi():
#|     for p in (HERE/'files'/'agent_gi13_proof_directed.py',HERE/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_gi13',p)
#|             gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI v13 required')
#| 
#| def v2(n):
#|     if not n: raise ValueError('zero valuation')
#|     n=abs(n);return (n&-n).bit_length()-1
#| 
#| def fwd(q):
#|     if q%8==7:return (9*q+1)//8
#|     if q%16==5:return (27*q+9)//16
#|     return None
#| 
#| def survives(q,k):
#|     for _ in range(k):
#|         q=fwd(q)
#|         if q is None:return False
#|     return True
#| 
#| def layers(depth):
#|     cur=[(1,0,1)];out=[]
#|     for _ in range(depth):
#|         cur=[(p*P,p*C+c*D,d*D) for P,C,D in cur for p,c,d in BRANCHES]
#|         a=[((-C*pow(P,-1,D))%D,D) for P,C,D in cur]
#|         assert sum((Q(1,D) for r,D in a),Q(0))==Q(3,16)**(_+1)
#|         assert len(set(a))==len(a)
#|         by=collections.defaultdict(set)
#|         for r,D in a:by[D].add(r)
#|         assert all(r%d not in rs for r,D in a for d,rs in by.items() if d<D)
#|         out.append(a)
#|     return out
#| 
#| def density(q0,h,cylinders):
#|     M=1<<h;out=Q(0)
#|     for r,D in cylinders:
#|         if (q0-r)%min(D,M)==0:
#|             out+=Q(1,max(1,D//M))
#|     return out
#| 
#| def job_runner(gi,counts,reports):
#|     def certify(name,coeff,expected='PROVED'):
#|         j={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         rep=gi.solve_job(j);assert rep['verdict']==expected and gi.verify_report(rep,j),(name,rep)
#|         bad=copy.deepcopy(rep);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,j)
#|         counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|         reports.append(dict(name=name,job=j,report=rep))
#|     return certify
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=9);ap.add_argument('--families',type=int,default=120);ap.add_argument('--audit-depth',type=int,default=4);args=ap.parse_args()
#|     if not 4<=args.depth<=12 or not 1<=args.audit_depth<=min(4,args.depth) or args.families<8:raise ValueError('bounds')
#|     gi,sha=load_gi();counts=collections.Counter();reports=[];cert=job_runner(gi,counts,reports)
#|     # Exact polynomial obligations for branch growth and inverse signatures.
#|     for p,c,d in BRANCHES:
#|         r=(-c*pow(p,-1,d))%d;y=(p*r+c)//d
#|         cert(f'{d}_strict_growth',[y-r,p-d])
#|         cert(f'{d}_inverse_identity',[d*y-p*r-c,0])
#|     # Pumping coefficient bound: p <= U-1, v <= B-1. With U=b^u,
#|     # K/b^suffix = p(B-1)+v <= U(B-1); multiplying by B+1
#|     # gives <= U(B^2-1) < U B^2. Certify symbolic factors for B>=3.
#|     cert('B_minus_one_positive',[2,1]);cert('B_squared_minus_one_positive',[8,6,1])
#|     # (B-1)(B+1)=B^2-1, B=3+t; coefficients formed separately.
#|     lhs=[2*4,2+4,1];rhs=[8,6,1]
#|     cert('geometric_product_identity',[x-y for x,y in zip(lhs,rhs)])
#|     cert('strict_gap_U_positive',[1,1])
#|     # Odd-square identity (2t+1)^2-1=4t(t+1); in particular odd square is 1 mod 8.
#|     # GI checks nonnegativity of the factors; divisibility is proved in notes.
#|     cert('odd_square_factor',[0,4,4]);cert('false_odd_growth_negative',[-1,-1],'DISPROVED')
#|     lev=layers(args.depth);counts['disjoint_cylinders']=sum(map(len,lev))
#|     pole_rows=[]
#|     for k,cy in enumerate(lev,1):
#|         M=16**k;top=[r for r,D in cy if D==M];assert len(top)==1
#|         r=top[0];assert all((M//2)%D==0 for _,D in cy if D!=M)
#|         # Every smaller-denominator contribution cancels modulo z^(M/2)+1.
#|         assert survives(r,k) and not survives((r+M//2)%M,k)
#|         counts['primitive_pole_certificates']+=1
#|         if k<=args.audit_depth:
#|             coeff=[int(survives(q,k)) for q in range(M)]
#|             rem=[(j,coeff[j]-coeff[j+M//2]) for j in range(M//2) if coeff[j]!=coeff[j+M//2]]
#|             assert rem==[(r%(M//2),1 if r<M//2 else -1)]
#|             counts['cyclotomic_coefficient_checks']+=M
#|         pole_rows.append(dict(depth=k,minimal_period=M,primitive_poles=M//2,unique_top_residue=r,leading_ode_degree_lower_bound=M//2))
#|     rng=random.Random(20261208);rows=[]
#|     for i in range(args.families):
#|         b=(3,5,7,9,11,15)[i%6];u=rng.randint(1,4);ell=rng.randint(1,4);w=rng.randint(0,3)
#|         B=b**ell;U=b**u;p=rng.randrange(b**(u-1),U);v=rng.randrange(B);suffix=rng.randrange(b**w)
#|         x0=p*b**w+suffix;K=(p*(B-1)+v)*b**w
#|         assert K>0 and K*(B+1)<b**(u+2*ell+w)
#|         # Stronger valuation bound discards the odd suffix factor.
#|         h=v2(K*(1+B));assert 2**h<b**(u+2*ell)
#|         counts['pumping_height_checks']+=1
#|         # x_{2i+e} steps are K*(1+B)*B^e times powers of B^2.
#|         for e in (0,1):
#|             q0=x0+e*K;step=K*(1+B)*B**e
#|             # Direct exact LTE for moderate indices, independent from modular census.
#|             for j in (1,2,3,4,5,8,16,31):
#|                 diff=step*((B**(2*j)-1)//(B*B-1))
#|                 assert v2(diff)==h+v2(j);counts['valuation_orbit_checks']+=1
#|             ds=[]
#|             for k,cy in enumerate(lev,1):
#|                 d=density(q0,h,cy);assert 0<=d<=1 and d<=2**h*Q(3,16)**k
#|                 ds.append(d);counts['exact_density_bounds']+=1
#|                 if k<=args.audit_depth and i<24:
#|                     L=4*k;mod=1<<L;period=1<<max(L-h,0)
#|                     x=q0%mod;inc=step%mod;seen=set();hits=0
#|                     for j in range(period):
#|                         assert x not in seen and x% (1<<min(h,L))==q0%(1<<min(h,L));seen.add(x)
#|                         hits+=survives(x,k);x=(x+inc)%mod;inc=inc*(B*B)%mod
#|                     assert x==q0%mod and Q(hits,period)==d
#|                     counts['direct_modular_orbit_states']+=period;counts['period_density_replays']+=1
#|             # Find constructive rejection at the first layer with density <1.
#|             k=next((j for j,d in enumerate(ds,1) if d<1),None)
#|             if k is not None:
#|                 # At most full period, but stop early; never claim if a cap is reached.
#|                 mod=1<<(4*k);period=1<<max(4*k-h,0);x=q0%mod;inc=step%mod
#|                 for j in range(min(period,10000)):
#|                     if not survives(x,k):
#|                         assert j<period
#|                         counts['explicit_pumped_counterexamples']+=1
#|                         # Reconstruct integer and verify actual failure, not just residue.
#|                         real=q0+step*((B**(2*j)-1)//(B*B-1));assert real%mod==x and not survives(real,k)
#|                         break
#|                     x=(x+inc)%mod;inc=inc*(B*B)%mod
#|                 else:j=None
#|             else:j=None
#|             rows.append(dict(base=b,prefix_length=u,loop_length=ell,suffix_length=w,prefix=p,loop=v,suffix=suffix,parity=e,h=h,densities=list(map(str,ds)),first_defective_layer=k,explicit_failing_pump_index=None if j is None else 2*j+e))
#|     # Exact finite-state lower-bound thresholds, using integer inequalities only.
#|     # A machine with m states accepting infinitely many canonical words has
#|     # some pump with 2^h < b^(2m+1). If all accepted words survive k steps,
#|     # 1 <= 2^h (3/16)^k < b^(2m+1)(3/16)^k.
#|     bounds=[]
#|     for b in (3,5,7,9,11,15):
#|         for k in (8,16,32,64,128,256):
#|             m=1
#|             while b**(2*m+1)*3**k<=16**k:m+=1
#|             assert b**(2*m+1)*3**k>16**k
#|             assert m==1 or b**(2*(m-1)+1)*3**k<=16**k
#|             bounds.append(dict(base=b,depth=k,minimum_states_lower_bound=m));counts['machine_bound_checks']+=1
#|     result=dict(status='DIFFERENTIAL_CLOSURE_UNRESOLVED',scope='Restricted A/B map. Native GI only verifies listed polynomial jobs. Odd-base kernel obstruction proved in notes, no proof of finite kernel or universal escape.',parameters=vars(args),native_engine_sha256=sha,counts=dict(counts),native_reports=reports,pumping_family_audit=rows,finite_state_lower_bounds=bounds,pole_certificates=pole_rows)
#|     (HERE/'spectral_integrity_differential_gi_results.json').write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','pumping_family_audit','finite_state_lower_bounds','pole_certificates')},indent=2))
#|     print('Pole certificates:',pole_rows)
#|     print('Ternary machine lower bounds:',[r for r in bounds if r['base']==3])
#|     print('All executed assertions passed. Universal escape and differential closure unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_exhaustion_gi.py SHA256=05282e7373df4d1255302e0d1e1ee9cf6598a878e0e811381e9501cd3db88995
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 11: Spectral Information Exhaustion. AI-assisted research driver.
#| Exact best-first residue search, independent bounded inverse-congruence audit,
#| finite candidate inequality tests using the original Agent GI v13. No Collatz proof.
#| """
#| import argparse, collections, copy, hashlib, heapq, importlib.util, json, math
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| BLOCKS=((9,5,8,'A',(1,2)),(27,19,16,'B',(1,1,2)))
#| 
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py',HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_agent_gi13',p)
#|             gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI v13 required')
#| 
#| # Heap item: (canonical residue, negative depth, word, P,D,y).
#| ROOT=(1,0,'',1,1,1)
#| def children(node):
#|     r,neg,w,P,D,y=node
#|     for p,c,d,label,vals in BLOCKS:
#|         delta=d-p*y-c
#|         assert delta%2==0
#|         t=(delta//2*pow(p*P,-1,d))%d
#|         rr=r+2*D*t; yy=(p*(y+2*P*t)+c)//d
#|         assert r<=rr<2*D*d and yy%2==1
#|         yield (rr,neg-1,w+label,p*P,d*D,yy),t
#| 
#| def direct(n,w):
#|     for label in w:
#|         vals=BLOCKS[label=='B'][4]
#|         for a in vals:
#|             z=3*n+1;v=(z&-z).bit_length()-1
#|             if a!=v:return None
#|             n=z>>v
#|     return n
#| 
#| def minimum_search(depth,cap):
#|     h=[ROOT]; minima={};counts=collections.Counter();peak=1
#|     while h and len(minima)<depth and counts['popped']<cap:
#|         node=heapq.heappop(h);r,neg,w,P,D,y=node;k=-neg;counts['popped']+=1
#|         if k and k not in minima:
#|             # All unexpanded nodes and descendants have residue >= this one.
#|             assert not h or h[0][0]>=r
#|             assert direct(r,w)==y
#|             minima[k]={'depth':k,'min_residue':r,'word':w,'endpoint':y,'D':D,'P':P,'popped':counts['popped'],'frontier_size':len(h),'frontier_min':h[0][0] if h else None}
#|         if k<depth:
#|             for nn,t in children(node):
#|                 heapq.heappush(h,nn);counts['edges']+=1;counts['zero_lifts']+=t==0
#|         peak=max(peak,len(h))
#|     return minima,dict(counts)|{'peak_heap':peak,'unfinished_depths':sorted(set(range(1,depth+1))-minima.keys())}
#| 
#| # Independent search using composed affine maps and modular inverse, not endpoint lift.
#| # Counts all cylinders with canonical representative <= N at the target depth.
#| def inverse_audit(depth,N):
#|     stack=[(0,1,0,1,'')];hits=[];checks=0;pruned=0
#|     while stack:
#|         k,P,C,D,w=stack.pop()
#|         if k==depth:
#|             r=((D-C)*pow(P,-1,2*D))%(2*D)
#|             hits.append((r,w));continue
#|         for p,c,d,label,vals in BLOCKS:
#|             PP,CC,DD=p*P,p*C+c*D,d*D
#|             rr=((DD-CC)*pow(PP,-1,2*DD))%(2*DD);checks+=1
#|             if rr>N:pruned+=1;continue
#|             stack.append((k+1,PP,CC,DD,w+label))
#|     return sorted(hits),checks,pruned
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=30);ap.add_argument('--cap',type=int,default=800000);ap.add_argument('--out',type=Path,default=HERE/'spectral_integrity_exhaustion_gi_results.json');args=ap.parse_args()
#|     if not 1<=args.depth<=40 or args.cap<1:raise ValueError('invalid bounds')
#|     gi,sha=load_gi();reports=[];counts=collections.Counter()
#|     def certify(name,coeff,expected):
#|         job={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         report=gi.solve_job(job)
#|         assert report['verdict']==expected and gi.verify_report(report,job),(name,report)
#|         bad=copy.deepcopy(report);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'})
#|         assert not gi.verify_report(bad,job)
#|         reports.append({'name':name,'job':job,'report':report});counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     # Uniform endpoint envelope: for x>=1, x+5 <= next+5 <= R*(x+5),
#|     # strict expansion verified for each individual block; common translation 5 is sharp for A.
#|     for p,c,d,label,vals in BLOCKS:
#|         certify(label+'_growth',[p-d+c,p-d],'PROVED')
#|         certify(label+'_envelope',[5*(p-d)-c],'PROVED')
#|     # Exact count of all distinct canonical residues <= N is <= ceil(N/2).
#|     # Certify rational exponential tail factors used in the paper's counting bounds.
#|     # If beta=1/2 per block, uniform-word slow escape probability <= 2^{-k/2} (up to rounding).
#|     # Dimension bound beta/3=1/6 is strictly smaller than A/B dimension:
#|     # 8^{-1/6}+16^{-1/6}>1 follows from each term >1/2.
#|     certify('dimension_comparison_A',[2**6-8],'PROVED')
#|     certify('dimension_comparison_B',[2**6-16],'PROVED')
#|     minima,search=minimum_search(args.depth,args.cap);audit=[];candidates=[]
#|     for k,m in sorted(minima.items()):
#|         r,D=m['min_residue'],m['D']
#|         for exponent in (1,2,3):
#|             bound=2**(exponent*k);expected='PROVED' if r>=bound else 'DISPROVED'
#|             certify(f'finite_layer_{k}_2pow{exponent}k_min_cylinder',[r-bound,2*D],expected)
#|             candidates.append({'depth':k,'exponent':exponent,'holds_at_layer_min':expected=='PROVED'})
#|         # Independent re-enumeration at selected thresholds; exact minimum certificate.
#|         if k in {8,16,20,24,28,max(minima)}:
#|             hits,checks,pruned=inverse_audit(k,r)
#|             assert hits and hits[0][0]==r and all(x[0]==r for x in hits)
#|             assert len(hits)==1 and hits[0][1]==m['word']
#|             audit.append({'depth':k,'threshold':r,'hits':hits,'checks':checks,'pruned':pruned})
#|     result={'status':'COLLATZ_UNRESOLVED','restricted_AB_infinite_escape':'UNRESOLVED','native_engine_sha256':sha,'parameters':{'depth':args.depth,'cap':args.cap},'search':search,'minima':list(minima[k] for k in sorted(minima)),'independent_audits':audit,'candidate_bounds':candidates,'native_counts':dict(counts),'native_reports':reports}
#|     args.out.write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','candidate_bounds')},indent=2));print('All verification assertions passed. Universal escape unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_frontier.py SHA256=4e1f19a4c4240cadf05ff59eb20df9190833ef371b9c6a994cee70bebb5eae5f
#| """CornfieldLabs LLC | The Law of Spectral Integrity | Discovery Run 03.
#| Based on Robert W. Jones's 2025 framework; AI-assisted research prototype.
#| Copyright 2026 Robert W. Jones / CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.
#| Exact finite-state closure and rational matrix tests. No universal theorem for all mathematics claimed.
#| Run: python spectral_integrity_frontier.py (requires sympy).
#| """
#| from itertools import product, combinations, combinations_with_replacement
#| from collections import deque, Counter
#| from functools import lru_cache
#| from pathlib import Path
#| import json, random
#| import sympy as sp
#| 
#| # Given a forbidden-pattern language, discover whether k binary summands
#| # cover every binary word of every width. Digits are read least significant
#| # first, patterns are defined in that same order, and all summands are
#| # zero-padded to the target width. Final carry must be zero.
#| def build(patterns, k):
#|     prefixes=sorted({''}|{p[:i] for p in patterns for i in range(1,len(p))},key=lambda x:(len(x),x))
#|     trans={}
#|     for s in prefixes:
#|         for bit in (0,1):
#|             t=s+str(bit)
#|             trans[s,bit]=None if any(t.endswith(p) for p in patterns) else max((p for p in prefixes if t.endswith(p)),key=len)
#|     start=(0, ('',)*k)
#|     @lru_cache(None)
#|     def step(state,bit):
#|         carry,suffix=state; result=set()
#|         for bits in product((0,1),repeat=k):
#|             total=carry+sum(bits)
#|             if total%2!=bit: continue
#|             ns=[trans[s,b] for s,b in zip(suffix,bits)]
#|             if None not in ns: result.add((total//2,tuple(sorted(ns))))
#|         return frozenset(result)
#|     @lru_cache(None)
#|     def channel(states,bit):
#|         return frozenset(t for s in states for t in step(s,bit))
#|     return start,channel
#| 
#| def discover(patterns,k,cap=4000):
#|     start,channel=build(patterns,k)
#|     initial=frozenset([start]); states=[initial]; ids={initial:0}; words=['']; edges=[]
#|     for i,s in enumerate(states):
#|         if not any(c==0 for c,_ in s):
#|             return {'status':'COUNTEREXAMPLE','word_lsb':words[i], 'value':int(words[i][::-1] or '0',2),'width':len(words[i]),'states_seen':len(states)}
#|         row=[]
#|         for bit in (0,1):
#|             t=channel(s,bit)
#|             if t not in ids:
#|                 if len(states)>=cap: return {'status':'LIMIT','states_seen':len(states)}
#|                 ids[t]=len(states); states.append(t); words.append(words[i]+str(bit))
#|             row.append(ids[t])
#|         edges.append(row)
#|     # A finite inductive certificate for every possible width.
#|     return {'status':'PROVED','states_seen':len(states),'edges':edges,
#|             'states':[[[c,list(s)] for c,s in sorted(x)] for x in states]}
#| 
#| # Independent verifier: use labelled (not symmetry-quotiented) assignments
#| # for the small per-state transition, directly implementing suffix rules.
#| def verify(patterns,k,cert):
#|     states=[frozenset((c,tuple(s)) for c,s in x) for x in cert['states']]
#|     prefixes={''}|{p[:i] for p in patterns for i in range(1,len(p))}
#|     assert states[0]==frozenset([(0,('',)*k)])
#|     assert len(set(states))==len(states)==len(cert['edges'])
#|     checks=0
#|     for i,S in enumerate(states):
#|         assert any(c==0 for c,_ in S); checks+=1
#|         for bit in (0,1):
#|             nxt=set()
#|             for c,s in S:
#|                 for mask in range(1<<k):
#|                     total=c+mask.bit_count()
#|                     if (total-bit)%2: continue
#|                     tails=[x+str((mask>>j)&1) for j,x in enumerate(s)]
#|                     if any(any(t.endswith(p) for p in patterns) for t in tails): continue
#|                     nxt.add(((total-bit)//2,tuple(sorted(max((p for p in prefixes if t.endswith(p)),key=len) for t in tails))))
#|             assert frozenset(nxt)==states[cert['edges'][i][bit]]; checks+=1
#|     return checks
#| 
#| def direct_counts(patterns,k,width):
#|     allowed=[n for n in range(1<<width) if all(p not in format(n,f'0{width}b')[::-1] for p in patterns)]
#|     # exact integer dynamic convolution, clipped to the target width
#|     counts=[0]*(1<<width); counts[0]=1
#|     for _ in range(k):
#|         nxt=[0]*len(counts)
#|         for a in allowed:
#|             for i in range(len(counts)-a): nxt[i+a]+=counts[i]
#|         counts=nxt
#|     return counts
#| 
#| # Orthogonal residual discovery: exact Gram increments and telescoping.
#| # G(Q)=B P_Q B^T; adding channels T gives residual R=(I-P_Q)T.
#| def proj(Q):
#|     cols=Q.columnspace()
#|     if not cols:return sp.zeros(Q.rows)
#|     V=sp.Matrix.hstack(*cols)
#|     return V*(V.T*V).inv()*V.T
#| 
#| def mat(r,c,rng):return sp.Matrix(r,c,[rng.randint(-3,3) for _ in range(r*c)])
#| 
#| def matrix_tests():
#|     rng=random.Random(20261207); checks=Counter(); gains=[]
#|     for _ in range(160):
#|         B=mat(3,5,rng); Q=mat(5,2,rng); T=mat(5,2,rng)
#|         P=proj(Q); R=(sp.eye(5)-P)*T; H=proj(R); P2=proj(Q.row_join(T))
#|         assert P2==P+H; checks['residual_projection']=checks['residual_projection']+1
#|         assert P*H==sp.zeros(5); checks['orthogonality']+=1
#|         G=B*P*B.T; D=B*H*B.T
#|         assert B*P2*B.T==G+D; checks['exact_gram_update']+=1
#|         assert G.rank()<= (G+D).rank(); checks['rank_monotonicity']+=1
#|         gains.append((G+D).rank()-G.rank())
#|         assert (G+D).nullspace()==(G.col_join(D)).nullspace(); checks['kernel_intersection']+=1
#|     return dict(checks),dict(Counter(gains))
#| 
#| def main():
#|     families=[(format(x,f'0{l}b'),) for l in (2,3,4) for x in range(1,1<<l)]
#|     families+=list(combinations([format(x,'03b') for x in range(1,8)],2))
#|     results=[]; checks=Counter(); certificates={}
#|     for pats in families:
#|         for k in (1,2,3):
#|             r=discover(pats,k)
#|             row={'patterns_lsb':pats,'summands':k,**{a:b for a,b in r.items() if a not in ('states','edges')}}
#|             results.append(row)
#|             if r['status']=='PROVED':
#|                 checks['inductive_certificate_checks']+=verify(pats,k,r)
#|                 certificates['+'.join(pats)+f'/{k}']=r
#|                 c=direct_counts(pats,k,8); assert min(c)>0
#|                 checks['direct_width8_target_checks']+=len(c)
#|                 row['width8_minimum_witness_count']=min(c)
#|                 break
#|             if r['status']=='COUNTEREXAMPLE' and r['width']<=12:
#|                 c=direct_counts(pats,k,r['width']); assert c[r['value']]==0
#|                 checks['direct_counterexample_checks']+=1
#|     mc,gains=matrix_tests(); checks.update(mc)
#|     out={'families':len(families),'attempts':len(results),'status_counts':dict(Counter(x['status'] for x in results)), 'checks':dict(checks),'total_checks':sum(checks.values()),'matrix_rank_gains':gains,'results':results}
#|     base=Path(__file__).parent
#|     (base/'spectral_integrity_frontier_results.json').write_text(json.dumps(out,indent=2)+'\n')
#|     (base/'spectral_integrity_frontier_certificates.json').write_text(json.dumps(certificates,indent=2)+'\n')
#|     print(json.dumps({a:b for a,b in out.items() if a!='results'},indent=2))
#|     for r in results:
#|         if r['status']=='PROVED' and r['summands']>=2: print(r)
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_global_gi.py SHA256=e5021d2ae8bea6bed0fba2a19370940afb4c86e0e22ef4301d29e41d88d10ef4
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 07: Global Integrity Conservation. AI-assisted research driver.
#| Original Agent GI v13 required; exact arithmetic. No universal Collatz claim.
#| Run python spectral_integrity_global_gi.py --help.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, math, random
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| 
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py',HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_agent_gi13',p)
#|             gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI v13 required')
#| 
#| def T(n):return (3*n+1)//2 if n&1 else n//2
#| 
#| def v2(n):
#|     if not n:return None
#|     n=abs(n);return (n&-n).bit_length()-1
#| 
#| def oddstep(n):
#|     t=3*n+1;a=v2(t);return t>>a,a
#| 
#| def affine(w):
#|     p,c,d=1,0,1
#|     for b in w:
#|         if b:p,c=3*p,3*c+d
#|         d*=2
#|     return p,c,d
#| 
#| def residue(w):
#|     p,c,d=affine(w);return (-c*pow(p,-1,d))%d
#| 
#| def follow(n,w):
#|     for b in w:
#|         assert n%2==b
#|         n=T(n)
#|     return n
#| 
#| def budget(n,w):
#|     p,c,d=affine(w);v=v2((d-p)*n-c)
#|     return None if v is None else v//len(w)
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--limit',type=int,default=100001);ap.add_argument('--period',type=int,default=4096);ap.add_argument('--sample',type=int,default=20000);ap.add_argument('--out',type=Path,default=HERE/'spectral_integrity_global_gi_results.json');args=ap.parse_args()
#|     assert args.limit>=5 and args.limit%2 and args.period>0 and args.sample>0
#|     gi,sha=load_gi();counts=collections.Counter();reports=[];rng=random.Random(20261207)
#|     def certify(name,coeffs,expected='PROVED'):
#|         j={'kind':'real','coefficients':list(map(str,coeffs)),'domain':{'kind':'ray','lower':'0'}}
#|         r=gi.solve_job(j);assert r['verdict']==expected and gi.verify_report(r,j),(name,r)
#|         bad=copy.deepcopy(r);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,j)
#|         reports.append({'name':name,'job':j,'report':r});counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     # Exact global reserve and telescoping identity for arbitrary odd-map prefixes.
#|     maxsteps=0;maxstart=0;unresolved=[];descent_records=[]
#|     for n in range(3,args.limit,2):
#|         x=n;P,D,C=1,1,0
#|         for k in range(1,10001):
#|             y,a=oddstep(x);P,C,D=3*P,3*C+D,D<<a
#|             assert D*y==P*n+C
#|             # All pre-step states >= n up to first descent: global correction bound.
#|             assert x>=n and n*(3*x+1)<=(3*n+1)*x
#|             if y>=n:
#|                 assert D*n**k<=(3*n+1)**k
#|                 counts['surviving_prefix_bounds']+=1
#|             counts['global_affine_checks']+=1;x=y
#|             if x<n:break
#|         else:unresolved.append(n);continue
#|         counts['finite_descent_starts']+=1
#|         if k>maxsteps:maxsteps,maxstart=k,n;descent_records.append([n,k,x])
#|     # Native proof of pointwise correction bound: (3m+1)(m+q)-m(3(m+q)+1)=q.
#|     for m in [1,3,5,11,101,1001,args.limit]:
#|         certify(f'correction_bound_m{m}',[0,1]);certify(f'false_strict_bound_m{m}',[-1,1],'DISPROVED')
#|         for k in range(1,9):
#|             # Polynomial coefficient certificate for scaled power ratio monotonicity.
#|             # (3m+1)^k(m+q)^k - m^k(3m+3q+1)^k >= 0.
#|             coeff=[math.comb(k,i)*((3*m+1)**k*m**(k-i)-m**k*(3*m+1)**(k-i)*3**i) for i in range(k+1)]
#|             certify(f'power_bound_m{m}_k{k}',coeff)
#|     # Finite residue ranking no-go: n=16Mq-5 and B(n)=18Mq-5.
#|     for M in range(1,129):
#|         certify(f'mod_{M}_positive_start',[16*M-5,16*M]);certify(f'mod_{M}_expansion',[2*M,2*M])
#|         for q in (1,2,3,19):
#|             n=16*M*q-5;y=follow(n,(1,1,0));assert y==18*M*q-5 and y&1 and n%M==y%M and y>n
#|             counts['modular_ranking_obstructions']+=1
#|     # Construct arbitrary countdown reset: A=110 followed by B=1110 repeated k times.
#|     A=(1,1,0);B=(1,1,1,0);resets=[]
#|     for k in range(1,129):
#|         w=A+B*k+(1,);r=residue(w);M=1<<len(w);n=r+M;y=follow(n,A);z=follow(y,B*k)
#|         assert z&1 and budget(n,A)==1 and budget(y,B)>=k and v2(y+5)==2
#|         # Parametric positivity of initial value and the two expanding block maps.
#|         certify(f'reset_k{k}_positive',[r+M,M]);certify(f'reset_k{k}_first_expansion',[n+5,M])
#|         for q in (0,1,7):
#|             x=r+M*(q+1);u=follow(x,A);v=follow(u,B*k)
#|             assert budget(x,A)==1 and budget(u,B)>=k and u>x and v>u and v&1
#|             counts['reset_family_checks']+=1
#|         resets.append({'k':k,'start':str(n),'after_A':str(y),'after_Bk':str(z),'budget_A':1,'budget_B':budget(y,B),'residue':str(r),'modulus':str(M)})
#|     # Challenge the bounded-refill hypothesis, with an explicit integer witness for each cap.
#|     for cap in range(1,65):
#|         row=resets[cap];assert row['budget_B']>cap
#|         certify(f'false_refill_cap_{cap}',[cap-row['budget_B']],'DISPROVED')
#|     # Cross-coordinate valuation law: for f_A=C/(D-P), f_B=c/(e-p),
#|     # W coordinates have odd multipliers; if valuations differ the smaller wins.
#|     words=[(1,)*a+(0,)*b for a in range(1,9) for b in range(1,9)]
#|     for _ in range(args.sample):
#|         w,v=rng.sample(words,2);P,C,D=affine(w);p,c,d=affine(v);n=rng.randrange(1,1<<40)
#|         U,V=D-P,d-p;wa,wb=U*n-C,V*n-c;delta=C*V-c*U
#|         assert U*wb-V*wa==delta
#|         t,u,h=v2(wa),v2(wb),v2(delta)
#|         if t is not None and h is not None:
#|             if t!=h:assert u==min(t,h);counts['valuation_unequal']+=1
#|             else:assert u is None or u>=t+1;counts['valuation_cancellation']+=1
#|         counts['switch_identity_checks']+=1
#|     # Necessary cycle condition 3^k < 2^S <= (3+1/m)^k, m minimum odd member.
#|     # Integer-only exact sieve. A finite descent census excludes m below args.limit.
#|     # Compare even larger minimum thresholds for transparency, not as verified census.
#|     sieves=[]
#|     for m in sorted({101,1001,10001,args.limit}):
#|         P,U,L=1,1,1;survivors=[];possible_pairs=0
#|         for k in range(1,args.period+1):
#|             P*=3;U*=3*m+1;L*=m;S=P.bit_length()
#|             if (L<<S)<=U:
#|                 hi=U.bit_length()-L.bit_length()
#|                 if (L<<hi)>U:hi-=1
#|                 assert hi>=S and (L<<hi)<=U<(L<<(hi+1))
#|                 survivors.append([k,S,hi]);possible_pairs+=hi-S+1
#|             counts['exact_cycle_sieve_checks']+=1
#|         sieves.append({'minimum_assumed':m,'period_limit':args.period,'surviving_periods':len(survivors),'possible_pairs':possible_pairs,'first_surviving_period':survivors[0][0] if survivors else None,'survivors':survivors})
#|     status='COLLATZ_UNRESOLVED';result={'status':status,'native_engine_sha256':sha,'parameters':{'min_threshold':args.limit,'max_odd_period':args.period,'sample':args.sample},'counts':dict(counts),'finite_descent':{'unresolved':unresolved,'max_odd_steps':maxsteps,'max_start':maxstart,'records':descent_records},'reset_families':resets,'cycle_sieves':sieves,'native_reports':reports}
#|     args.out.write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({**{k:v for k,v in result.items() if k not in ('native_reports','reset_families','cycle_sieves')},'cycle_sieves':[{k:v for k,v in s.items() if k!='survivors'} for s in sieves],'example_resets':[resets[i] for i in (0,1,3,7,15)]},indent=2));print('All assertions passed; global proof remains unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_infinite_state.py SHA256=529fcd2d1b868474dea5b03463c5f866f0f07b673fb9f4cab661a5ab71a66f61
#| """CornfieldLabs LLC | The Law of Spectral Integrity | Discovery Run 04
#| Infinite-state affine compression, exact first-descent certificates, and barriers.
#| Based on Robert W. Jones's 2025 framework; AI-assisted research prototype.
#| Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| Standard library only. Run: python spectral_integrity_infinite_state.py
#| Does not prove the Collatz conjecture. Uses the shortcut Collatz map.
#| """
#| from collections import defaultdict
#| from pathlib import Path
#| from fractions import Fraction
#| from math import log10
#| import json
#| 
#| 
#| def T(n):
#|     return (3*n+1)//2 if n&1 else n//2
#| 
#| 
#| def direct(n,d):
#|     """Independent concrete iteration; return endpoint, odd count, first descent."""
#|     y=n; s=0; first=None
#|     for j in range(1,d+1):
#|         s+=y&1; y=T(y)
#|         if first is None and y<n: first=j
#|     return y,s,first
#| 
#| 
#| def aggregate(limit):
#|     """Exact integer DP, merging all surviving prefixes with equal odd counts."""
#|     p3=[3**s for s in range(limit+1)]
#|     f={0:1}; rows=[]
#|     for d in range(1,limit+1):
#|         g=defaultdict(int); m=1<<d
#|         for s,c in f.items():
#|             for t in (s,s+1):
#|                 if p3[t]>=m: g[t]+=c
#|         f=dict(g); total=sum(f.values())
#|         rows.append({'depth':d,'surviving_prefixes':total,'aggregate_states':len(f),
#|                      'density':float(Fraction(total,m))})
#|     return rows
#| 
#| 
#| def tree(limit,check_depth=16):
#|     """Each record (r,y,a) describes T^d(r+2^d*q)=y+a*q.
#|     Prune at the first contracting slope and record exact finite exceptions.
#|     Positive starting integers only; n=0 excluded. Exceptions need separate work.
#|     """
#|     live=[(0,0,1)]; exceptions=set(); rows=[]; checks=0; samples=[]
#|     for d in range(1,limit+1):
#|         m=1<<d; prev=m>>1; nxt=[]; discharged=0; new_exceptions=set()
#|         for r,y,a in live:
#|             for bit in (0,1):
#|                 rr=r+bit*prev; z=y+bit*a
#|                 yy=T(z); aa=a*(3 if z&1 else 1)
#|                 # Independent direct iteration checks every generated prefix through check_depth.
#|                 if d<=check_depth:
#|                     v,s,first=direct(rr,d); assert (v,3**s)==(yy,aa)
#|                     v,s,first=direct(rr+m,d); assert (v,3**s)==(yy+aa,aa)
#|                     checks+=2
#|                 if aa>=m:
#|                     nxt.append((rr,yy,aa)); continue
#|                 discharged+=1
#|                 # yy+aa*q < rr+m*q iff q > (yy-rr)/(m-aa).
#|                 low=0 if rr else 1
#|                 qmin=max(low,(yy-rr)//(m-aa)+1)
#|                 assert yy+aa*qmin<rr+m*qmin
#|                 if qmin>low:
#|                     assert yy+aa*(qmin-1)>=rr+m*(qmin-1)
#|                 checks+=1
#|                 for q in range(low,qmin):
#|                     n=rr+m*q; new_exceptions.add(n)
#|                     assert direct(n,d)[2] is None; checks+=1
#|                 if len(samples)<12:
#|                     samples.append({'depth':d,'residue':rr,'modulus':m,'endpoint':yy,
#|                                     'multiplier':aa,'minimum_q':qmin})
#|         exceptions.update(new_exceptions)
#|         live=nxt
#|         # All first-contracting cylinders are disjoint; a prior exception is not
#|         # processed again by the slope tree. Re-evaluate those concrete exceptions.
#|         unresolved=sorted(n for n in exceptions if direct(n,d)[2] is None)
#|         rows.append({'depth':d,'surviving_prefixes':len(live),'newly_discharged_cylinders':discharged,
#|                      'new_exception_count':len(new_exceptions),'new_exceptions':sorted(new_exceptions),
#|                      'all_exceptions_seen':len(exceptions),'unresolved_exceptions':unresolved})
#|         if d<=check_depth:
#|             # Exhaustively check actual first descent vs certified residue membership
#|             # over two full periods, including exceptional small integers.
#|             survivors={r for r,_,_ in live}; ex=set(unresolved)
#|             for n in range(1,2*m+1):
#|                 assert (direct(n,d)[2] is None)==(n%m in survivors or n in ex)
#|                 checks+=1
#|     return rows,checks,samples
#| 
#| 
#| def main():
#|     dp=aggregate(1024)
#|     rows,checks,samples=tree(24)
#|     for r,t in zip(rows,dp):
#|         assert r['surviving_prefixes']==t['surviving_prefixes']; checks+=1
#|     # An explicit obstruction to any uniform finite first-descent horizon.
#|     for d in range(1,257):
#|         n=(1<<d)-1; y=n
#|         for j in range(1,d+1):
#|             y=T(y); assert y==3**j*(1<<(d-j))-1 and y>=n; checks+=1
#|     selected=[1,4,8,12,16,20,24,32,64,128,256,512,1024]
#|     out={'map':'T(n)=n/2 (even), (3n+1)/2 (odd)',
#|          'exact_checks':checks,'tree_depth':24,'dp_depth':1024,
#|          'aggregate':dp,'tree':rows,'example_cylinders':samples,
#|          'selected':[dp[d-1] for d in selected],
#|          'status':'PROVED_DENSITY_ONE_FIRST_DESCENT; COLLATZ_UNRESOLVED'}
#|     Path(__file__).with_name('spectral_integrity_infinite_state_results.json').write_text(json.dumps(out,indent=2)+'\n')
#|     print('Exact checks:',checks)
#|     for d in selected:
#|         r=dp[d-1]; print(d, r['surviving_prefixes'] if d<=32 else '(large integer)',r['aggregate_states'],r['density'])
#|     print('Exceptions:',[(r['depth'],r['new_exceptions'],r['unresolved_exceptions']) for r in rows if r['new_exception_count']])
#|     print('Final tree:',rows[-1])
#|     print('Examples:',samples)
#| 
#| if __name__=='__main__': main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_invariant_gi.py SHA256=cd9b8c809e8ec34289c4031e47e180597f2c5c3aaf17e6113880cd1b065806cf
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 15: representation-invariant integrity. AI-assisted research driver.
#| Native Agent GI is used unchanged for algebraic subclaims. Independent exact
#| checks do not certify infinite escape; see the accompanying proof notes.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, math
#| from fractions import Fraction as Q
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| BRANCHES={'A':(9,1,8),'B':(27,9,16)}
#| 
#| def load_gi():
#|     for p in (HERE/'files'/'agent_gi13_proof_directed.py',HERE/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_gi13',p)
#|             gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI required')
#| 
#| def fwd(q):
#|     if q%8==7:return (9*q+1)//8
#|     if q%16==5:return (27*q+9)//16
#|     return None
#| 
#| def rev(q):
#|     if q%9==8:return (8*q-1)//9
#|     if q%27==9:return (16*q-9)//27
#|     return None
#| 
#| def lifetime(q,cap):
#|     for k in range(cap):
#|         q=fwd(q)
#|         if q is None:return k
#|     return cap
#| 
#| def survive(q,k):return lifetime(q,k)==k
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=16);ap.add_argument('--census',type=int,default=200000);args=ap.parse_args()
#|     if not 1<=args.depth<=18 or args.census<1:raise ValueError('bounds')
#|     gi,sha=load_gi();counts=collections.Counter();reports=[]
#|     def certify(name,coeff,expected='PROVED'):
#|         job={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         rep=gi.solve_job(job);assert rep['verdict']==expected and gi.verify_report(rep,job),(name,rep)
#|         bad=copy.deepcopy(rep);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,job)
#|         counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|         reports.append(dict(name=name,job=job,report=rep))
#|     # Native algebra: positivity and forward/reverse branch consistency.
#|     for a,(p,c,d) in BRANCHES.items():
#|         r=(-c*pow(p,-1,d))%d;s=(p*r+c)//d
#|         certify(a+'_strict_growth',[s-r,p-d])
#|         certify(a+'_image_positive',[s,p])
#|         certify(a+'_inverse_identity',[d*s-c-p*r,0])
#|         certify(a+'_inverse_identity_negative',[p*r+c-d*s,0])
#|         certify(a+'_false_nonexpansion',[r-s,d-p],'DISPROVED')
#|     # Candidate forward and adjoint survival projections are not interchangeable.
#|     # q=7 has forward edge but no predecessor; q=9 has predecessor but no forward edge.
#|     assert fwd(7)==8 and rev(7) is None
#|     assert fwd(9) is None and rev(9)==5
#|     counts['orientation_counterexamples']+=2
#|     # Gauge-corrected squared coefficients on integer weights: exact rational arithmetic.
#|     # A normalized edge has |coefficient|^2=w(y)/w(q); its metric adjoint is reciprocal.
#|     for q in range(20000):
#|         y=fwd(q)
#|         if y is None:continue
#|         assert rev(y)==q
#|         for w in (lambda x:1,lambda x:x+1,lambda x:(x+1)**4,lambda x:1+x*x+x**5):
#|             a=Q(w(y),w(q));adj=Q(w(q),w(y))
#|             assert a*adj==1 and a*w(q)==w(y) and adj*w(y)==w(q)
#|             counts['gauge_metric_edge_checks']+=1
#|         # Include the rapidly varying weight that hid rays in Run 14, on a bounded sample.
#|         if q<512:
#|             a=Q(2**y,2**q);assert a*Q(2**q,2**y)==1
#|             counts['exponential_gauge_checks']+=1
#|     # Direct census of the forward survivor projections; no clipping of endpoints.
#|     hist=collections.Counter(lifetime(q,args.depth+1) for q in range(args.census))
#|     counts['direct_census_states']=args.census
#|     # Independently compute arithmetic cylinders and exact coefficients of trace series.
#|     lev=[(1,0,1)];rows=[];previous=None
#|     for k in range(1,args.depth+1):
#|         nxt=[];classes=[];mu=Q(0);n=0;minr=None
#|         for P,C,D in lev:
#|             for p,c,d in BRANCHES.values():
#|                 pp,cc,dd=p*P,p*C+c*D,d*D
#|                 r=(-cc*pow(pp,-1,dd))%dd
#|                 assert survive(r,k) and survive(r+dd,k)
#|                 assert (pp*r+cc)%dd==0
#|                 counts['independent_cylinder_checks']+=2
#|                 nxt.append((pp,cc,dd));classes.append((r,dd));mu+=Q(1,dd)
#|                 n+=max(0,(args.census-1-r)//dd+1)
#|                 minr=r if minr is None else min(minr,r)
#|         assert mu==Q(3,16)**k
#|         assert n==sum(v for j,v in hist.items() if j>=k)
#|         assert len(set(classes))==len(classes)
#|         assert previous is None or minr>=previous
#|         counts['exact_layer_density_census_checks']+=1;previous=minr
#|         # For z=1/2, 2^(-minr) <= G_k(z) <= 2^(1-minr).
#|         rows.append(dict(depth=k,cylinders=len(classes),minimum_q=minr,minimum_n=13+18*minr,relative_density=str(mu),census_survivors=n,dyadic_trace_exponent_interval=[-minr,1-minr]))
#|         # Explicit rational series coefficients and section functional identity on a fixed prefix.
#|         cap=2048;mask=[0]*cap
#|         for r,d in classes:
#|             for j in range(r,cap,d):
#|                 assert mask[j]==0;mask[j]=1
#|         for q,bit in enumerate(mask):
#|             y=fwd(q);assert bit==int(y is not None and survive(y,k-1));counts['section_coefficient_checks']+=1
#|         lev=nxt
#|     # Every arithmetic open class contains a finite-escape witness. Choose depth from density.
#|     # Count exact modular witnesses for powers of 2, powers of 3, and mixed moduli.
#|     mods=sorted({2**a*3**b for a in range(8) for b in range(5)})
#|     modrows=[]
#|     for m in mods:
#|         k=1
#|         while m*3**k>=16**k:k+=1
#|         period=math.lcm(m,16**k);maxtries=0;maxw=0
#|         for r in range(m):
#|             for q in range(r,period,m):
#|                 if not survive(q,k):break
#|             else:raise AssertionError('density witness missing')
#|             assert q%m==r and lifetime(q,k)<k
#|             counts['arithmetic_open_class_witnesses']+=1
#|             maxtries=max(maxtries,(q-r)//m+1);maxw=max(maxw,q)
#|         modrows.append(dict(modulus=m,escape_horizon=k,period=period,largest_witness_q=maxw,max_trials=maxtries))
#|     # Check projection orientations and normalized transport on finite-support basis vectors.
#|     # T e_y=e_pred(y); T* e_q=e_fwd(q). Missing edge yields zero.
#|     for q in range(10000):
#|         for k in range(1,7):
#|             x=q;y=q
#|             for _ in range(k):
#|                 x=fwd(x) if x is not None else None
#|                 y=rev(y) if y is not None else None
#|             assert (x is not None)==survive(q,k)
#|             if x is not None:
#|                 t=x
#|                 for _ in range(k):t=rev(t)
#|                 assert t==q
#|             if y is not None:
#|                 t=y
#|                 for _ in range(k):t=fwd(t)
#|                 assert t==q and y<q
#|             counts['projection_orientation_checks']+=1
#|     result=dict(status='RESTRICTED_AB_ESCAPE_UNRESOLVED',parameters=vars(args),native_engine_sha256=sha,counts=dict(counts),layers=rows,open_class_audit=modrows,census_histogram=dict(sorted(hist.items())),native_reports=reports,scope='Finite computational audit; analytic proofs in notes. Native GI checks only its stated polynomial obligations. No infinite escape claim.')
#|     (HERE/'spectral_integrity_invariant_gi_results.json').write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k!='native_reports'},indent=2));print('All executed assertions passed. Universal escape unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_mixed_gi.py SHA256=2a98f34961629e35c793bdd6502ff3517bd1a6208cfdd799b67310eb6dd868cb
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 18: Mixed-radix spectral closure. AI-assisted; native GI unchanged.
#| Exact finite Fourier certificates and section-transport audits. Not a Collatz proof.
#| """
#| import collections, copy, hashlib, importlib.util, json, argparse, math
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| BRANCHES=((9,1,8),(27,9,16))
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py',HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_gi13',p);g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
#|             return g,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('original GI13 required')
#| def fwd(q):
#|     if q%8==7:return (9*q+1)//8
#|     if q%16==5:return (27*q+9)//16
#|     return None
#| def rev(q):
#|     if q%9==8:return (8*q-1)//9
#|     if q%27==9:return (16*q-9)//27
#|     return None
#| def survives(q,k,fn=fwd):
#|     for _ in range(k):
#|         q=fn(q)
#|         if q is None:return False
#|     return True
#| def append(w,b):
#|     P,C,D=w;p,c,d=b
#|     return p*P,p*C+c*D,d*D
#| def residues(w):
#|     P,C,D=w
#|     r=(-C*pow(P,-1,D))%D;s=(C*pow(D,-1,P))%P
#|     assert P*r+C==D*s
#|     return r,s
#| 
#| def layers(k):
#|     cur=[(1,0,1)]
#|     yield cur
#|     for _ in range(k):
#|         cur=[append(w,b) for w in cur for b in BRANCHES];yield cur
#| 
#| def profile(cur,p,k,counts):
#|     M=(16 if p==2 else 27)**k
#|     arr=bytearray(M)
#|     for w in cur:
#|         r,s=residues(w);m=w[2] if p==2 else w[0];a=r if p==2 else s
#|         assert not any(arr[a::m]);arr[a::m]=b'\x01'*(M//m)
#|     total=sum(arr);assert total==(3 if p==2 else 4)**k and total%p
#|     # independent trajectory census for small layers
#|     if M<=100000:
#|         fn=fwd if p==2 else rev
#|         assert all(v==survives(i,k,fn) for i,v in enumerate(arr));counts['independent_census_states']+=M
#|     # Reduce numerator modulo each prime-power cyclotomic polynomial using
#|     # residue sums. For a primitive p^j root, cancellation iff all p bins
#|     # of every residue modulo p^(j-1) are equal.
#|     out=[];a=list(arr);m=M
#|     while m>1:
#|         h=m//p
#|         j=next((j for j in range(h) if any(a[j+i*h]!=a[j] for i in range(1,p))),None)
#|         assert j is not None
#|         vals=[a[j+i*h] for i in range(p)];out.append(dict(order=m,witness_residue=j,counts=vals))
#|         counts['cyclotomic_residue_groups_scanned']+=j+1
#|         a=[sum(a[j+i*h] for i in range(p)) for j in range(h)];assert sum(a)==total
#|         counts['exact_aggregation_cells']+=h
#|         m=h
#|     assert a==[total]
#|     return dict(base=p,depth=k,period=M,ones=total,primitive_order_witnesses=out,exact_fourier_rank=M,exact_minimum_ode_leading_degree=M),arr
#| 
#| def stopping(e):
#|     todo=[(1,0,1)];out=[]
#|     while todo:
#|         w=todo.pop()
#|         if w[2]>=2**e:out.append(w)
#|         else:todo.extend(append(w,b) for b in BRANCHES)
#|     return out
#| 
#| def transport_audit(e_max,counts):
#|     rows=[]
#|     for e in range(e_max+1):
#|         H=2**e;groups=collections.defaultdict(list);ws=stopping(e)
#|         for w in ws:
#|             P,C,D=w;r,s=residues(w);m=D//H;j=r//H;off=r%H
#|             assert m in (1,2,4,8) and j<m
#|             for t in (0,1,3,11):
#|                 q=r+D*t;y=s+P*t;assert D*y==P*q+C
#|                 counts['matched_section_transport_checks']+=1
#|             groups[off].append((m,j,P,s,(D.bit_length()-1)))
#|         # Independently check stopping-word transport on finite survival indicators:
#|         # a^(L) at q equals a^(L-len(w)) at F_w(q) if the word is admissible.
#|         # Recover word length by solving d=3a+4b, p exponent=2a+3b.
#|         def length(P,Dexp):
#|             v=0
#|             while P>1:P//=3;v+=1
#|             return Dexp-v
#|         L=e+2
#|         for r in range(H):
#|             for t in range(12):
#|                 q=H*t+r;matches=0;rhs=0
#|                 for m,j,P,s,dx in groups.get(r,()):
#|                     if t%m==j:
#|                         matches+=1;ell=length(P,dx)
#|                         assert 0<=ell<=L
#|                         rhs+=survives(P*((t-j)//m)+s,L-ell)
#|                 assert matches<=1 and rhs==survives(q,L)
#|                 counts['independent_interleaving_checks']+=1
#|         rows.append(dict(binary_exponent=e,stopping_words=len(ws),occupied_sections=len(groups),max_interleave_factor=max(w[2]//H for w in ws)))
#|     return rows
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--forward-depth',type=int,default=5);ap.add_argument('--reverse-depth',type=int,default=4);ap.add_argument('--section-exponent',type=int,default=12);args=ap.parse_args()
#|     assert 1<=args.forward_depth<=5 and 1<=args.reverse_depth<=4 and 0<=args.section_exponent<=16
#|     gi,sha=load_gi();counts=collections.Counter();reports=[]
#|     def cert(name,coef,expected='PROVED'):
#|         j={'kind':'real','coefficients':list(map(str,coef)),'domain':{'kind':'ray','lower':'0'}}
#|         rep=gi.solve_job(j);assert rep['verdict']==expected and gi.verify_report(rep,j),(name,rep)
#|         bad=copy.deepcopy(rep);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,j)
#|         reports.append(dict(name=name,job=j,report=rep));counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     for P,C,D in BRANCHES:
#|         r,s=residues((P,C,D))
#|         cert(f'branch_{D}_section_identity',[P*r+C-D*s,P*D-D*P])
#|         cert(f'branch_{D}_strict_growth',[s-r,P-D])
#|     cert('forward_count_multiplier_2_plus_1',[16//8+16//16-3])
#|     cert('reverse_count_multiplier_3_plus_1',[27//9+27//27-4])
#|     cert('binary_odd_count_induction_identity',[3-2-1,6-6])
#|     cert('ternary_unit_count_induction_identity',[4-3-1,12-12])
#|     cert('interleaving_dimension_budget',[sum((1,2,4,8))-15])
#|     cert('false_uniform_fourier_rank_bound_16_at_depth_2',[16-16**2],'DISPROVED')
#|     F=[];R=[];fa={};ra={}
#|     for k,w in enumerate(layers(args.forward_depth)):
#|         if k:
#|             row,arr=profile(w,2,k,counts);F.append(row);fa[k]=arr
#|     for k,w in enumerate(layers(args.reverse_depth)):
#|         if k:
#|             row,arr=profile(w,3,k,counts);R.append(row);ra[k]=arr
#|     joint=[]
#|     for l,a in fa.items():
#|         for k,b in ra.items():
#|             M=len(a);N=len(b);J=M*N;total=sum(a)*sum(b)
#|             # CRT bijection and Fourier product theorem certify the symbolic rank;
#|             # independently enumerate joint period where tractable.
#|             if J<=200000:
#|                 pairs=set();actual=0
#|                 for q in range(J):
#|                     pair=(q%M,q%N);assert pair not in pairs;pairs.add(pair)
#|                     actual+=a[pair[0]]*b[pair[1]]
#|                 assert len(pairs)==J and actual==total;counts['joint_crt_census_states']+=J
#|             joint.append(dict(past=k,future=l,period=J,accepted=total,exact_fourier_rank=J,exact_minimum_ode_leading_degree=J,mixed_2_3_section_rank_lower_bound=M+N))
#|             counts['symbolic_joint_certificates']+=1
#|     tr=transport_audit(args.section_exponent,counts)
#|     result=dict(status='MIXED_RADIX_UNIVERSAL_CLOSURE_UNRESOLVED',scope='Restricted A/B map in q coordinate. Native GI checks listed polynomial subclaims only.',parameters=vars(args),native_engine_sha256=sha,counts=dict(counts),native_reports=reports,forward=F,reverse=R,joint=joint,matched_section_audit=tr)
#|     (HERE/'spectral_integrity_mixed_gi_results.json').write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','forward','reverse','joint','matched_section_audit')},indent=2))
#|     for name,rows in [('forward',F),('reverse',R),('joint',joint),('interleaving',tr)]:
#|         print(name,json.dumps([{k:v for k,v in r.items() if k!='primitive_order_witnesses'} for r in rows]))
#|     print('All executed assertions passed. No infinite-survivor proof.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_operator_gi.py SHA256=c6cfaf780128b44b7612f4f472a254a3360fbe428e577dd067de87c3ede41c89
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 13: bi-adic integrity operator. AI-assisted research driver.
#| Exact certificates for the restricted expanding A/B family, not Collatz itself.
#| Original Agent GI checks algebraic subclaims; integer audits are independent.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, itertools, json, zipfile
#| from fractions import Fraction as Q
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| # n=13+18q. Each branch is (P*q+C)/D.
#| BLOCKS={'A':(9,1,8),'B':(27,9,16)}
#| 
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py', HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_gi13',p);g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
#|             return g,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI required')
#| 
#| def fwd(q):
#|     if q%8==7:return 'A',(9*q+1)//8
#|     if q%16==5:return 'B',(27*q+9)//16
#|     return None
#| 
#| def rev(q):
#|     if q%9==8:return 'A',(8*q-1)//9
#|     if q%27==9:return 'B',(16*q-9)//27
#|     return None
#| 
#| def real_collatz(n,label):
#|     for a in ((1,2) if label=='A' else (1,1,2)):
#|         z=3*n+1
#|         if (z&-z).bit_length()-1!=a:return None
#|         n=z>>a
#|     return n
#| 
#| def crt(r,d,s,p):return r+d*((s-r)*pow(d,-1,p)%p) if p>1 else r
#| 
#| def layers(depth):
#|     lev=[('',1,0,1)];yield lev
#|     for _ in range(depth):
#|         lev=[(w+a,p*P,p*C+c*D,d*D) for w,P,C,D in lev for a,(p,c,d) in BLOCKS.items()];yield lev
#| 
#| def chain_witness(w,P,C,D):
#|     # q=1 mod 9 rules out a predecessor; endpoint=0 mod16 rules out a successor.
#|     r=(-C*pow(P,-1,16*D))%(16*D)
#|     q=crt(r,16*D,1,9);assert 0<=q<144*D
#|     return q
#| 
#| def count_classes(classes,N):return sum((N-1-r)//m+1 for r,m in classes if r<N)
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=12);ap.add_argument('--census',type=int,default=100000);args=ap.parse_args()
#|     if not 0<=args.depth<=17 or args.census<1:raise ValueError('invalid bounds')
#|     gi,sha=load_gi();counts=collections.Counter();reports=[]
#|     def certify(name,coeff,expected='PROVED'):
#|         j={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         r=gi.solve_job(j);assert r['verdict']==expected and gi.verify_report(r,j),(name,r)
#|         bad=copy.deepcopy(r);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,j)
#|         reports.append({'name':name,'job':j,'report':r});counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     for a,(p,c,d) in BLOCKS.items():
#|         certify(a+'_strict_growth_numerator',[c,p-d]);certify(a+'_positive_Jacobian',[d]);certify(a+'_Jacobian_less_one',[p-d]);certify(a+'_candidate_uniform_shrink_of_q',[-c,d-p],'DISPROVED')
#|     certify('A_reverse_positivity',[63,72]);certify('B_reverse_positivity',[135,432]);certify('forward_density_defect',[13]);certify('backward_density_defect',[23])
#|     # Exact finite branch geometry, independent Collatz simulation, whole-chain witnesses.
#|     fc=[];bc=[];witnesses=[];summary=[]
#|     for k,lev in enumerate(layers(args.depth)):
#|         f=[];b=[];rootmass=Q(0);endmass=Q(0);minroot=None;maxroot=0
#|         for w,P,C,D in lev:
#|             r=(-C*pow(P,-1,D))%D;s=(C*pow(D,-1,P))%P
#|             f.append((r,D));b.append((s,P))
#|             q=chain_witness(w,P,C,D);assert q%D==r and rev(q) is None
#|             y=q
#|             for a in w:
#|                 z=fwd(y);assert z and z[0]==a and z[1]>y
#|                 assert real_collatz(13+18*y,a)==13+18*z[1]
#|                 y=z[1];counts['independent_collatz_edges']+=1
#|             assert D*y==P*q+C and y%16==0 and y%P==s and fwd(y) is None
#|             for a in reversed(w):
#|                 z=rev(y);assert z and z[0]==a and z[1]<y;y=z[1];counts['reverse_edges']+=1
#|             assert y==q;counts['whole_chain_witnesses']+=1
#|             minroot=q if minroot is None else min(minroot,q);maxroot=max(maxroot,q)
#|             # root and terminal densities are derived by CRT and conditional uniformity.
#|             rootmass+=Q(23,27)*Q(13,16)/D;endmass+=Q(23,27)*Q(13,16)/P
#|             if k<=4 or k==args.depth and w in ('A'*k,'B'*k):witnesses.append(dict(word=w,root_q=q,root_n=13+18*q,endpoint_q=(P*q+C)//D,P=P,C=C,D=D))
#|         assert sum((Q(1,d) for r,d in f),Q(0))==Q(3,16)**k
#|         assert sum((Q(1,p) for s,p in b),Q(0))==Q(4,27)**k
#|         assert rootmass==Q(23,27)*Q(13,16)*Q(3,16)**k and endmass==Q(23,27)*Q(13,16)*Q(4,27)**k
#|         counts['density_identities']+=4
#|         summary.append(dict(depth=k,words=len(lev),min_constructed_root_q=minroot,max_constructed_root_q=maxroot,root_density=str(rootmass),endpoint_density=str(endmass)))
#|         if k<=4:fc.append(f);bc.append(b)
#|     # Direct joint census and independent CRT counts (q=0,...,N-1).
#|     obs=collections.Counter();N=args.census
#|     for q in range(N):
#|         for fun in (fwd,rev):
#|             z=fun(q)
#|             if z:
#|                 inv=rev(z[1]) if fun is fwd else fwd(z[1]);assert inv==(z[0],q);counts['inverse_census_checks']+=1
#|         lens=[]
#|         for fun in (rev,fwd):
#|             x=q;k=0
#|             while k<4 and (z:=fun(x)):
#|                 x=z[1];k+=1
#|             lens.append(k)
#|         obs[tuple(lens)]+=1
#|     joint=[]
#|     for k in range(len(bc)):
#|         for l in range(len(fc)):
#|             classes=[(crt(r,d,s,p),d*p) for r,d in fc[l] for s,p in bc[k]]
#|             expected=count_classes(classes,N);actual=sum(v for (b,f),v in obs.items() if b>=k and f>=l)
#|             assert expected==actual;counts['joint_census_checks']+=1
#|             joint.append(dict(past=k,future=l,count=actual,density=str(Q(4,27)**k*Q(3,16)**l)))
#|     # Exact finite truncated counting-space operator. Partial pullback T: T e_y=e_x.
#|     # Chains in the truncated graph (both endpoints <= bound) are finite.
#|     edges={q:z[1] for q in range(N) if (z:=fwd(q)) and z[1]<N};back={y:x for x,y in edges.items()};assert len(back)==len(edges)
#|     roots=[q for q in range(N) if q not in back];sizes=collections.Counter();visited=bytearray(N)
#|     for q in roots:
#|         k=0;x=q
#|         while True:
#|             assert not visited[x];visited[x]=1;k+=1
#|             if x not in edges:break
#|             x=edges[x]
#|         sizes[k]+=1
#|     assert all(visited) and sum(k*v for k,v in sizes.items())==N and sum((k-1)*v for k,v in sizes.items())==len(edges)
#|     ranks=[]
#|     for j in range(max(sizes)+1):
#|         rank=sum(max(0,k-j)*v for k,v in sizes.items());direct=0
#|         for q in range(N):
#|             x=q
#|             for _ in range(j):
#|                 if x not in edges:break
#|                 x=edges[x]
#|             else:direct+=1
#|         assert rank==direct;counts['finite_operator_rank_checks']+=1;ranks.append(rank)
#|     # Rational approximate eigenvector residual on chain of length k+1.
#|     # At real lambda, vector coeffs 1,lambda,...,lambda^k, residual squared = lambda^(2k+2).
#|     residuals=[]
#|     for k in range(1,args.depth+1):
#|         for lam in (Q(1,4),Q(1,2),Q(3,4),Q(1)):
#|             v=[lam**j for j in range(k+1)];Tv=v[1:]+[Q(0)];diff=[a-lam*b for a,b in zip(Tv,v)]
#|             normsq=sum(x*x for x in diff)/sum(x*x for x in v)
#|             assert normsq==lam**(2*k+2)/sum(lam**(2*j) for j in range(k+1));counts['exact_approx_eigenvector_checks']+=1
#|             if k==args.depth:residuals.append(dict(lambda_=str(lam),relative_residual_squared=str(normsq)))
#|     result=dict(status='RESTRICTED_AB_ESCAPE_UNRESOLVED',scope='Bi-adic Haar model and counting-space operator; full Collatz unresolved.',parameters=vars(args),native_engine_sha256=sha,counts=dict(counts),chain_layers=summary,witness_examples=witnesses,joint_census=joint,finite_operator=dict(states=N,edges=len(edges),chain_sizes=dict(sorted(sizes.items())),ranks_of_powers=ranks),approx_eigenvectors=residuals,native_reports=reports)
#|     (HERE/'spectral_integrity_operator_gi_results.json').write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','witness_examples','joint_census')},indent=2));print('All executed assertions passed. Restricted universal escape unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_propagation.py SHA256=22d362ca771cf74098639d6b63f838f2080d28afd5d6109a2086f6dcb31cebba
#| """CornfieldLabs | Spectral Integrity propagation experiment.
#| Research prototype based on Robert W. Jones's 2025 framework.
#| Requires NumPy. No claim of historical novelty or universal coverage.
#| """
#| import numpy as np
#| from itertools import product
#| import json
#| from pathlib import Path
#| 
#| rng=np.random.default_rng(20261207)
#| TOL=1e-8
#| counts={}
#| min_ratios={}
#| def check(name, ok):
#|     if not bool(ok): raise AssertionError(name)
#|     counts[name]=counts.get(name,0)+1
#| 
#| def reserve(a):
#|     # row-space reserve, including zero if there are fewer columns than rows
#|     if a.shape[0]>a.shape[1]: return 0.0
#|     return np.linalg.svd(a,compute_uv=False)[-1]
#| 
#| def norm(a): return np.linalg.norm(a,2)
#| def track(name,a,b):
#|     if b>1e-9: min_ratios[name]=min(min_ratios.get(name,float('inf')),float(a/b))
#| 
#| def psd(a): return np.linalg.eigvalsh((a+a.T)/2)[0]>=-TOL*max(1,norm(a))
#| 
#| # B Q = L A. A has 4 rows, B has 3. Choose a transport with a right inverse
#| # to generate exact certificates without assuming B is well-conditioned.
#| for _ in range(2000):
#|     B=rng.normal(size=(3,7)); A=rng.normal(size=(4,6)); L=rng.normal(size=(3,4))
#|     C=L@A; Q=np.linalg.pinv(B)@C
#|     # add arbitrary components invisible to B
#|     Q+=(np.eye(7)-np.linalg.pinv(B)@B)@rng.normal(size=(7,6))
#|     a=reserve(B); b=reserve(L)*reserve(A)/norm(Q)
#|     check('exact_transport',a+TOL>=b); track('exact_transport',a,b)
#|     R=rng.normal(size=Q.shape)*0.1; Q2=Q+R; E=B@Q2-C
#|     b2=max(0,reserve(C)-norm(E))/norm(Q2)
#|     check('defect_tolerant_transport',a+TOL>=b2); track('defect_tolerant_transport',a,b2)
#|     C2=B@Q2; G=C2@np.linalg.pinv(Q2.T@Q2)@C2.T
#|     check('metric_certificate',psd(B@B.T-G))
#|     check('metric_equals_projected_gram',np.allclose(G,B@Q2@np.linalg.pinv(Q2)@B.T,atol=TOL))
#| 
#| # Complementary rank-one channels. Each alone is blind to a direction;
#| # their combined frame can certify all directions. Exact metric also tested.
#| for _ in range(2000):
#|     B=rng.normal(size=(3,7)); Q0=[]; C0=[]
#|     for i in range(3):
#|         c=np.eye(3)[:,i:i+1]*rng.uniform(.2,3)
#|         q=np.linalg.pinv(B)@c
#|         q+=(np.eye(7)-np.linalg.pinv(B)@B)@rng.normal(size=(7,1))
#|         Q0.append(q); C0.append(c)
#|     Q=np.hstack(Q0); C=np.hstack(C0)
#|     check('individual_channels_rank_deficient',all(reserve(c)==0 for c in C0))
#|     b=reserve(C)/norm(Q); a=reserve(B)
#|     check('complementary_channels_certify',b>0 and a+TOL>=b); track('complementary_channels',a,b)
#|     # Replace independently certified channel outputs by noisy approximations.
#|     D=rng.normal(size=C.shape)*.02; Capprox=C+D
#|     b2=max(0,reserve(Capprox)-norm(D))/norm(Q)
#|     check('stacked_defect_bound',a+TOL>=b2)
#| 
#| # Sharpness of exact / defective / metric bounds, with explicit diagonal cases.
#| for a,l,q,e in product([.25,1,3,8],[.5,2,5],[.5,1,4],[0,.1]):
#|     A=a*np.eye(3); L=l*np.eye(3); Q=q*np.eye(3); E=-e*np.eye(3)
#|     B=(L@A+E)/q
#|     bound=max(0,a*l-e)/q
#|     check('sharp_defect_bound',abs(reserve(B)-bound)<TOL)
#|     G=(B@Q)@np.linalg.pinv(Q.T@Q)@(B@Q).T
#|     check('sharp_metric_bound',np.allclose(B@B.T,G))
#| 
#| # Exact arithmetic propagation: from all ordered witnesses of n-2, shift one
#| # prime by 2 if it stays prime. This is a sufficient certificate only.
#| N=20000
#| p=np.ones(N+1,dtype=bool); p[:2]=False
#| for j in range(2,int(N**.5)+1):
#|     if p[j]:p[j*j::j]=False
#| pr=np.flatnonzero(p)
#| def gold(n): return {(int(x),int(n-x)) for x in pr[pr<n] if p[n-x]}
#| prev=gold(4); covered=0; total=0; misses=[]; exact=0; min_positive=None; max_count=0
#| for n in range(6,N+1,2):
#|     proposed={(a+2,b) for a,b in prev if p[a+2]}|{(a,b+2) for a,b in prev if p[b+2]}
#|     actual=gold(n)
#|     check('goldbach_transport_sound',proposed<=actual)
#|     total+=1; covered+=bool(proposed); exact+=proposed==actual
#|     if not proposed: misses.append(n)
#|     if proposed: min_positive=min(len(proposed),min_positive if min_positive is not None else len(proposed))
#|     max_count=max(max_count,len(proposed))
#|     prev=actual # one-step oracle refresh, explicitly not autonomous induction
#| 
#| # Fully autonomous induction from 4 with the same transport, no refresh.
#| auto={(2,2)}; auto_first=None; auto_covered=0
#| for n in range(6,N+1,2):
#|     auto={(a+2,b) for a,b in auto if p[a+2]}|{(a,b+2) for a,b in auto if p[b+2]}
#|     if auto: auto_covered+=1
#|     elif auto_first is None: auto_first=n
#|     if not auto: break
#| 
#| # Improved conditional arithmetic certificate using fixed anchor prime 3:
#| # all twin-prime endpoints reachable from n-2 need not cover n. Test a
#| # general source-shift family with lags 2,4,6,8,10,12, no new witness search.
#| # Autonomous version includes seeds at 4,6,8,10,12,14, then transports
#| # previously generated witnesses only. (The prime table is independently known.)
#| from collections import defaultdict
#| lags=(2,4,6,8,10,12)
#| seeds={n:gold(n) for n in range(4,15,2)}
#| history=dict(seeds); first_empty=None; all_empty=[]; sizes=[]
#| for n in range(16,N+1,2):
#|     prop=set()
#|     for h in lags:
#|         for a,b in history.get(n-h,()):
#|             if p[a+h]: prop.add((a+h,b))
#|             if p[b+h]: prop.add((a,b+h))
#|     history[n]=prop
#|     check('multi_lag_certificate_sound',all(a+b==n and p[a] and p[b] for a,b in prop))
#|     sizes.append(len(prop))
#|     if not prop:
#|         all_empty.append(n)
#|         if first_empty is None:first_empty=n
#|     history.pop(n-max(lags),None) # only the active window
#| 
#| # Failure-driven repair: prime transport reachability from the seed 3.
#| # With all even lags <= H, the first consecutive odd-prime gap > H is
#| # an exact barrier. The product graph generates precisely the pairs of
#| # reachable primes, with total n as a topological ordering.
#| oddpr=pr[pr>=3]
#| repair=[]
#| for H in (2,4,6,8,10,12,16,20,24,28,32,36,40,44,48,52,56,60):
#|     cut=np.flatnonzero(np.diff(oddpr)>H)
#|     reach=oddpr[:cut[0]+1] if len(cut) else oddpr
#|     # independently compute reachability by testing all allowed predecessors
#|     reachable={3}
#|     for x in oddpr[1:]:
#|         if any(int(x)-h in reachable for h in range(2,H+1,2)):
#|             reachable.add(int(x))
#|     check('prime_gap_barrier_exact',set(reach)==reachable)
#|     # Count all reachable ordered pairs by exact integer convolution.
#|     a=np.zeros(int(reach[-1])+1,dtype=np.int64); a[reach]=1
#|     conv=np.convolve(a,a)
#|     vals=np.zeros(N//2-2,dtype=np.int64)
#|     evens=np.arange(6,N+1,2); valid=evens<len(conv)
#|     vals[valid]=conv[evens[valid]]
#|     gaps=evens[vals==0]
#|     repair.append({'max_lag':H,'largest_reachable_prime':int(reach[-1]),'covered_even_targets_6_to_20000':int(np.count_nonzero(vals)), 'first_missing_even':int(gaps[0]) if len(gaps) else None,'minimum_ordered_witnesses':int(vals.min())})
#|     if not len(gaps):
#|         # independent verification against explicit prime pairs at every target
#|         for n,v in zip(evens,vals):
#|             check('repaired_pair_count_exact',v==sum(int(n-x) in reachable for x in reach[reach<n]))
#|         break
#| 
#| out={'seed':20261207,'prime_gap_repair':repair,'checks':counts,'total_checks':sum(counts.values()),'minimum_observed_ratios':min_ratios,
#|      'goldbach_single_lag_with_oracle_refresh':{'tested':total,'covered':covered,'missing_count':len(misses),'first_20_missing':misses[:20],'exact_witness_set_count':exact,'minimum_positive_witness_count':min_positive,'maximum_witness_count':max_count},
#|      'goldbach_autonomous_single_lag':{'covered_after_seed':auto_covered,'first_empty':auto_first},
#|      'goldbach_autonomous_multi_lag':{'lags':lags,'seed_targets':list(seeds),'tested':len(sizes),'covered':len(sizes)-len(all_empty),'first_empty':first_empty,'first_20_empty':all_empty[:20],'minimum_witness_count':min(sizes),'maximum_witness_count':max(sizes)}}
#| print(json.dumps(out,indent=2)); Path(__file__).with_name('spectral_integrity_propagation_results.json').write_text(json.dumps(out,indent=2)+'\n')
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_recovery_gi.py SHA256=35be4ece954544966650d3a090a4e130df31a855a5b76dae8319f3d29a80980f
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 09: Spectral Debt Recovery. AI-assisted driver, original GI v13 unmodified.
#| Exact valuation-cylinder entropy and a 2-adic expanding-tree obstruction.
#| No claim of a Collatz proof or historical novelty.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, random
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| A=(1,2); B=(1,1,2)
#| 
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py', HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_agent_gi13',p)
#|             gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI v13 required')
#| 
#| def oddstep(x):
#|     z=3*x+1; a=(z&-z).bit_length()-1; return z>>a,a
#| 
#| def append(state,a):
#|     p,c,s=state; return 3*p,3*c+(1<<s),s+a
#| 
#| def extend(state,word):
#|     for a in word:state=append(state,a)
#|     return state
#| 
#| def cylinder(state):
#|     p,c,s=state; D=1<<s; M=2*D
#|     return ((D-c)*pow(p,-1,M))%M,M
#| 
#| def check_word(n,word):
#|     x=n
#|     for a in word:
#|         x,b=oddstep(x);assert a==b
#|     return x
#| 
#| def pair_bound(m,k):
#|     h=k//2; num,den=(m+6*(h-1),m-6) if h else (1,1)
#|     if k%2:num*=m+6*h;den*=m+6*h-3
#|     return num,den
#| 
#| def caps(m,K):
#|     P=1;out=[0]
#|     for k in range(1,K+1):
#|         P*=3**9;num,den=pair_bound(m,k)
#|         out.append(((P*num//den).bit_length()-1)//9)
#|     return out
#| 
#| def dp_counts(cap):
#|     f=[1]; rows=[]
#|     for k,L in enumerate(cap[1:],1):
#|         g=[0]*(L+1);running=0
#|         for s in range(1,L+1):
#|             if s-1<len(f):running+=f[s-1]
#|             g[s]=running
#|         f=g; total=sum(f);numer=sum(v<<(L-s) for s,v in enumerate(f))
#|         rows.append((k,L,total,numer))
#|     return rows
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=1024);ap.add_argument('--limit',type=int,default=100001);ap.add_argument('--tree-depth',type=int,default=12);ap.add_argument('--out',type=Path,default=HERE/'spectral_integrity_recovery_gi_results.json');args=ap.parse_args()
#|     assert 1<=args.tree_depth<=16 and args.depth>=1 and args.limit>=7
#|     gi,sha=load_gi(); counts=collections.Counter(); reports=[]
#|     def certify(name,coeff,expected='PROVED'):
#|         job={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         r=gi.solve_job(job);assert r['verdict']==expected and gi.verify_report(r,job),(name,r)
#|         bad=copy.deepcopy(r);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,job)
#|         reports.append({'name':name,'job':job,'report':r});counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     # Rational Chernoff / Hausdorff exponent certificate: rate^160 < 1.
#|     certify('dimension_rate_31_over_32',[5**160*3**96-2**520])
#|     certify('log3_upper_8_over_5',[2**8-3**5])
#|     # Product slope P/D>1 for every nonempty prefix of the two allowed blocks.
#|     for label,word in [('A',A),('B',B)]:
#|         for k in range(1,len(word)+1):
#|             p,c,s=extend((1,0,0),word[:k]);r,M=cylinder((p,c,s));D=1<<s
#|             certify(f'{label}_prefix{k}_strict_expansion',[(p-D)*r+c,(p-D)*M]);assert p>D
#|             certify(f'{label}_prefix{k}_false_contraction',[-((p-D)*r+c),-((p-D)*M)],'DISPROVED')
#|     # Exact DP over valuation sums, with prefix caps at every step.
#|     entropy=[]; allcaps={}
#|     for m in (7,101,1000001):
#|         cap=caps(m,args.depth);allcaps[m]=cap;rows=dp_counts(cap)
#|         selected=[]
#|         for k,L,total,numer in rows:
#|             # Exact Chernoff bound conditional on odd input: measure <= (3/5)^k (4/3)^L.
#|             assert numer*5**k*3**L <= (3**k*4**L)<<L
#|             counts['entropy_bound_checks']+=1
#|             if k in (1,2,4,8,16,32,64,128,256,512,1024,args.depth):
#|                 selected.append({'k':k,'cap_S':L,'valuation_words':str(total),'measure_numerator':str(numer),'measure_denominator_power2':L,'measure_decimal':numer/(1<<L)})
#|         entropy.append({'minimum':m,'rows':selected})
#|     # Exhaustive binary block tree: distinct nested valuation cylinders, positive representatives.
#|     level=[((1,0,0),(), '')];tree_summary=[]
#|     for depth in range(1,args.tree_depth+1):
#|         new=[];seen=set()
#|         for state,word,path in level:
#|             parent_r,parent_M=cylinder(state)
#|             children=[]
#|             for char,block in [('A',A),('B',B)]:
#|                 st=extend(state,block);w=word+block;r,M=cylinder(st);p,c,s=st
#|                 assert M%parent_M==0 and r%parent_M==parent_r and (r,M) not in seen
#|                 seen.add((r,M));children.append((r,M));counts['nested_cylinder_checks']+=1
#|                 for q in (0,1):
#|                     n=r+q*M;x=check_word(n,w);assert (x<<s)==p*n+c and x>n
#|                     counts['positive_realization_checks']+=1
#|                 new.append((st,w,path+char))
#|             (r1,M1),(r2,M2)=children;assert (r1-r2)%min(M1,M2)!=0;counts['disjoint_branch_checks']+=1
#|         level=new;tree_summary.append({'blocks':depth,'cylinders':len(level),'min_modulus_bits':min(cylinder(t[0])[1].bit_length()-1 for t in level),'max_modulus_bits':max(cylinder(t[0])[1].bit_length()-1 for t in level)})
#|     # Diagonal construction excludes every ordinary integer in the infinite limit.
#|     # At stage j exclude j/2 or -(j+1)/2 in the enumeration 0,1,-1,2,-2,... .
#|     state=(1,0,0);word=();diagonal=[]
#|     for j in range(1,129):
#|         z=j//2 if j%2==0 else -(j//2)
#|         options=[(extend(state,b),b,label) for b,label in ((A,'A'),(B,'B'))]
#|         for st,b,label in options:
#|             r,M=cylinder(st)
#|             if z%M!=r:break
#|         else:raise AssertionError('disjoint branches')
#|         state=st;word+=b;p,c,s=state
#|         assert all(zz%M!=r for zz in [d['excluded'] for d in diagonal]+[z]);counts['diagonal_exclusion_checks']+=1
#|         assert check_word(r,word)>r;counts['diagonal_realization_checks']+=1
#|         certify(f'diagonal_{j}_strict_expansion',[(p-(1<<s))*r+c,(p-(1<<s))*M]);
#|         diagonal.append({'stage':j,'excluded':z,'block':label,'r':str(r),'M':str(M),'odd_steps':len(word),'S':s})
#|     # Finite actual trajectory audit. Start coprime to 6 so distinct-state packing applies.
#|     maxsteps=0;maxstart=0;unresolved=[]
#|     for n in range(7,args.limit,2):
#|         if n%3==0:continue
#|         x=n;S=0;seen=set();P=1
#|         for k in range(1,10001):
#|             if x in seen:unresolved.append([n,'repeat']);break
#|             seen.add(x);x,a=oddstep(x);S+=a;P*=3**9;counts['census_steps']+=1
#|             if x<n:
#|                 counts['finite_descent_starts']+=1
#|                 if k>maxsteps:maxsteps,maxstart=k,n
#|                 break
#|             num,den=pair_bound(n,k);assert (den<<(9*S))<=P*num;counts['actual_survivor_cap_checks']+=1
#|         else:unresolved.append([n,'step_cap'])
#|     result={'status':'COLLATZ_UNRESOLVED','native_engine_sha256':sha,'parameters':{'depth':args.depth,'limit_exclusive':args.limit,'tree_depth':args.tree_depth},'counts':dict(counts),'entropy':entropy,'tree':tree_summary,'diagonal':diagonal,'finite_descent':{'max_steps':maxsteps,'max_start':maxstart,'unresolved':unresolved},'native_reports':reports}
#|     args.out.write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','diagonal','entropy')},indent=2))
#|     for e in entropy:
#|         print('minimum',e['minimum']);print([(r['k'],r['cap_S'],r['measure_decimal']) for r in e['rows']])
#|     print('All assertions passed; Collatz remains unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_residue_gi.py SHA256=f1a67c569d61a5d9661ce64d6baed1556e566495e09471c1462069565294ba2f
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 10: Spectral Residue Escape. AI-assisted standalone driver.
#| Original Agent GI v13 loaded without modification. Exact integer checks.
#| Restricted A/B language only; no Collatz proof or novelty claim.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, math, random
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| BLOCKS={'A':(9,5,8,(1,2)), 'B':(27,19,16,(1,1,2))}
#| 
#| def load_gi():
#|     for p in (HERE/'agent_gi13_proof_directed.py', HERE/'files'/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_agent_gi13',p)
#|             gi=importlib.util.module_from_spec(spec);spec.loader.exec_module(gi)
#|             return gi,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Native Agent GI required')
#| 
#| def oddstep(n):
#|     z=3*n+1;a=(z&-z).bit_length()-1;return z>>a,a
#| 
#| def direct(n,word):
#|     for a in word:
#|         n,b=oddstep(n)
#|         if a!=b:return None
#|     return n
#| 
#| # Node = (P,C,D,r,y). n=r+2Dq, endpoint=y+2Pq.
#| ROOT=(1,0,1,1,1)
#| 
#| def child(node,block):
#|     P,C,D,r,y=node;p,c,d,word=block
#|     v=d-p*y-c
#|     assert v%2==0
#|     t=((v//2)*pow(p*P,-1,d))%d
#|     PP,CC,DD=p*P,p*C+c*D,d*D
#|     rr=r+2*D*t
#|     yy=(p*(y+2*P*t)+c)//d
#|     assert 0<rr<2*DD and rr%2==1 and yy%2==1
#|     assert DD*yy==PP*rr+CC
#|     return (PP,CC,DD,rr,yy),t
#| 
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=16);ap.add_argument('--limit',type=int,default=1000000);ap.add_argument('--out',type=Path,default=HERE/'spectral_integrity_residue_gi_results.json');args=ap.parse_args()
#|     assert 1<=args.depth<=20 and args.limit>=1
#|     gi,sha=load_gi();counts=collections.Counter();reports=[]
#|     def certify(name,coeff,expected='PROVED'):
#|         job={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         report=gi.solve_job(job);assert report['verdict']==expected and gi.verify_report(report,job),(name,report)
#|         bad=copy.deepcopy(report);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,job)
#|         reports.append({'name':name,'job':job,'report':report});counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     # Rational bounds for root z^3+z^4=1 and exact dimension.
#|     for lo,hi,den in [(8,9,10),(81,82,100),(819,820,1000),(8191,8192,10000)]:
#|         # Retain only actual valid brackets; candidate failure is recorded by GI.
#|         for lab,v,sgn in [('lo',lo,-1),('hi',hi,1)]:
#|             c=sgn*(v**3*den+v**4-den**4)
#|             certify(f'root_{lab}_{v}_{den}',[c], 'PROVED' if c>=0 else 'DISPROVED')
#|     # Explicit counterexample to strict residue growth at every block found below.
#|     level=[(ROOT,'')]; summaries=[];first_zero=None;max_zero=0; rng=random.Random(20261207)
#|     for depth in range(1,args.depth+1):
#|         nxt=[];seen=set();zero=0; minr=None; minpath=None;mass_num=0
#|         for node,path in level:
#|             P,C,D,r,y=node; siblings=[];zeros=0
#|             for label,block in BLOCKS.items():
#|                 nn,t=child(node,block);PP,CC,DD,rr,yy=nn
#|                 # Independent inverse congruence, exact lift and end-to-end block check.
#|                 assert rr==((DD-CC)*pow(PP,-1,2*DD))%(2*DD)
#|                 assert rr% (2*D)==r and rr>=r
#|                 assert (t==0)==(direct(y,block[3]) is not None)
#|                 if t==0:
#|                     zero+=1;zeros+=1
#|                     if first_zero is None:first_zero={'parent_path':path,'child_path':path+label,'r':r,'endpoint':y}
#|                 else:assert rr>=2*D
#|                 assert (rr,DD) not in seen;seen.add((rr,DD));siblings.append((rr,DD));counts['lift_checks']+=1
#|                 # Independent actual integer realization on a sampled lift of each parent.
#|                 q=rng.randrange(0,8);assert direct(r+2*D*(t+block[2]*q), tuple(a for l in path+label for a in BLOCKS[l][3]))==yy+2*PP*q
#|                 counts['trajectory_checks']+=1
#|                 if minr is None or rr<minr:minr,minpath=rr,path+label
#|                 mass_num+=(1<<(4*depth-(DD.bit_length()-1)))
#|                 nxt.append((nn,path+label))
#|             assert zeros<=1
#|             (r1,d1),(r2,d2)=siblings;assert (r1-r2)%(2*min(d1,d2))!=0
#|             counts['sibling_checks']+=1
#|         # Haar relative density (1/8+1/16)^depth = (3/16)^depth.
#|         assert mass_num==3**depth;counts['mass_checks']+=1
#|         summaries.append({'depth':depth,'nodes':len(nxt),'zero_lifts':zero,'min_residue':minr,'min_path':minpath,'density_numerator':str(mass_num),'density_denominator_power2':4*depth})
#|         # GI verifies the sharp minimum lower bound for every representative of the minimizing cylinder.
#|         certnode=next(n for n,p in nxt if p==minpath)
#|         certify(f'layer{depth}_min_cylinder_lower_bound',[certnode[3]-minr,2*certnode[2]])
#|         certify(f'layer{depth}_false_strict_lower_bound',[certnode[3]-minr-1,2*certnode[2]],'DISPROVED')
#|         level=nxt
#|     assert first_zero is not None
#|     certify('strict_residue_growth_false',[0-1],'DISPROVED')
#|     # Finite bounded-input certificate: prune cylinders once r>N. No depth cap assumed in theorem;
#|     # actual run has a safety cap, so unresolved remains possible and is reported.
#|     frontier=[(ROOT,'')];pruned=0;bounded=[];last=None
#|     for k in range(1,257):
#|         new=[];survivors=0
#|         for node,path in frontier:
#|             for label,b in BLOCKS.items():
#|                 nn,t=child(node,b);r,D=nn[3],nn[2];counts['bounded_tree_checks']+=1
#|                 if r>args.limit:pruned+=1;continue
#|                 survivors+=(args.limit-r)//(2*D)+1;new.append((nn,path+label))
#|         bounded.append({'depth':k,'cylinders':len(new),'positive_starts':survivors})
#|         if not new:break
#|         last={'depth':k,'nodes':[{'r':n[3],'D':n[2],'path':p} for n,p in new]};frontier=new
#|     # Independent census of all odd starts, matching exact cylinder counts by depth.
#|     hist=collections.Counter();cap=256
#|     for n in range(1,args.limit+1,2):
#|         x=n;length=0
#|         while length<cap:
#|             y,a=oddstep(x)
#|             if a!=1:break
#|             z,b=oddstep(y)
#|             if b==2:x=z
#|             elif b==1:
#|                 w,c=oddstep(z)
#|                 if c!=2:break
#|                 x=w
#|             else:break
#|             length+=1
#|         hist[length]+=1;counts['bounded_census_starts']+=1
#|     for row in bounded:
#|         assert row['positive_starts']==sum(v for k,v in hist.items() if k>=row['depth']);counts['bounded_census_agreement']+=1
#|     low,high=0.,1.
#|     for _ in range(60):
#|         z=(low+high)/2
#|         if z**3+z**4<1:low=z
#|         else:high=z
#|     result={'status':'COLLATZ_UNRESOLVED','native_engine_sha256':sha,'parameters':vars(args)|{'out':str(args.out)},'counts':dict(counts),'first_zero_lift':first_zero,'layers':summaries,'bounded_tree':bounded,'bounded_tree_pruned':pruned,'last_nonempty':last,'census_histogram':dict(sorted(hist.items())),'AB_dimension_approx':-math.log2((low+high)/2),'native_reports':reports}
#|     args.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='native_reports'},indent=2));print('All assertions passed. Collatz unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_rigidity_gi.py SHA256=b6d467452e83bc1068930c28ebeea29a245212d904226da45b2575bd43e7bab2
#| #!/usr/bin/env python3
#| # Copyright 2026 Robert W. Jones / CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| """Run 14: atomic spectral rigidity. AI-assisted research driver.
#| Restricted A/B Collatz family. Native GI verifies polynomial obligations only.
#| Universal arguments are in the accompanying report, not certified by finite tests.
#| """
#| import argparse, collections, copy, hashlib, importlib.util, json, itertools
#| from fractions import Fraction as Q
#| from pathlib import Path
#| HERE=Path(__file__).resolve().parent
#| BLOCKS={'A':(9,1,8),'B':(27,9,16)}
#| def load_gi():
#|     for p in (HERE/'files'/'agent_gi13_proof_directed.py', HERE/'agent_gi13_proof_directed.py'):
#|         if p.is_file():
#|             spec=importlib.util.spec_from_file_location('native_gi13',p); g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
#|             return g,hashlib.sha256(p.read_bytes()).hexdigest()
#|     raise FileNotFoundError('Original Agent GI required')
#| def fwd(q):
#|     if q%8==7:return 'A',(9*q+1)//8
#|     if q%16==5:return 'B',(27*q+9)//16
#|     return None
#| def rev(q):
#|     if q%9==8:return 'A',(8*q-1)//9
#|     if q%27==9:return 'B',(16*q-9)//27
#|     return None
#| def extend(P,C,D,a):
#|     p,c,d=BLOCKS[a];return p*P,p*C+c*D,d*D
#| def affine(w):
#|     P,C,D=1,0,1
#|     for a in w:P,C,D=extend(P,C,D,a)
#|     return P,C,D
#| def residues(P,C,D):
#|     r=(-C*pow(P,-1,D))%D if D>1 else 0
#|     s=(C*pow(D,-1,P))%P if P>1 else 0
#|     return r,s
#| def walk(q,w):
#|     for a in w:
#|         z=fwd(q);assert z is not None and z[0]==a
#|         q=z[1]
#|     return q
#| def v2(x):return (x&-x).bit_length()-1
#| def main():
#|     ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=15);ap.add_argument('--census',type=int,default=200000);args=ap.parse_args()
#|     if not 1<=args.depth<=19 or args.census<1:raise ValueError('bounds')
#|     gi,sha=load_gi();counts=collections.Counter();reports=[]
#|     def certify(name,coeff,expected='PROVED'):
#|         job={'kind':'real','coefficients':list(map(str,coeff)),'domain':{'kind':'ray','lower':'0'}}
#|         report=gi.solve_job(job);assert report['verdict']==expected and gi.verify_report(report,job),(name,report)
#|         bad=copy.deepcopy(report);bad['verdict']='DISPROVED' if expected=='PROVED' else 'PROVED';bad['sha256']=gi.digest({k:v for k,v in bad.items() if k!='sha256'});assert not gi.verify_report(bad,job)
#|         reports.append({'name':name,'job':job,'report':report});counts['native_'+expected.lower()]+=1;counts['native_replays']+=1;counts['tamper_rejected']+=1
#|     for a,(p,c,d) in BLOCKS.items():
#|         certify(a+'_upper_shifted_envelope',[p-c-d]) # p(q+1) >= p*q+c+d
#|         certify(a+'_lower_shifted_envelope',[8*(c+d)-9*d,8*p-9*d])
#|         certify(a+'_lower_translation_reserve',[11*c-9*(p-d)])
#|         certify(a+'_strict_growth',[c,p-d])
#|         certify(a+'_uniform_growth_factor_at_least_two',[p-2*d,p-2*d],'DISPROVED')
#|     # Induction for C in [9/11(P-D),P-D]: two nonnegative branch slacks.
#|     for a,(p,c,d) in BLOCKS.items():
#|         certify(a+'_upper_induction_slack',[p-c-d,p])
#|         certify(a+'_lower_induction_slack',[11*c-9*(p-d),p])
#|     lev=[('',1,0,1)];summ=[];examples=[]
#|     for k in range(1,args.depth+1):
#|         nxt=[];minr=None;maxr=0;largest_defect=Q(0)
#|         for w,P,C,D in lev:
#|             for a in BLOCKS:
#|                 p,c,d=extend(P,C,D,a);ww=w+a;r,s=residues(p,c,d)
#|                 assert 0<r<d and 0<s<p and 11*c>=9*(p-d) and c<=p-d
#|                 assert p*r+c==d*s
#|                 assert walk(r,ww)==s
#|                 x=s
#|                 for b in reversed(ww):
#|                     z=rev(x);assert z and z[0]==b;x=z[1]
#|                 assert x==r
#|                 counts['canonical_duality_checks']+=1;counts['independent_forward_edges']+=k;counts['independent_reverse_edges']+=k
#|                 for t in (0,1,3):
#|                     q=r+d*t;y=s+p*t
#|                     assert walk(q,ww)==y and q//d==y//p==t
#|                     assert 8**k*(y+1)>=9**k*(q+1) and d*(y+1)<=p*(q+1)
#|                     counts['quotient_and_growth_checks']+=1
#|                 e=p-d-c;assert 0<=11*e<=2*(p-d)
#|                 assert Q(r+1,d)-Q(s+1,p)==Q(e,p*d)
#|                 counts['normalized_defect_checks']+=1
#|                 largest_defect=max(largest_defect,Q(e,p*d));minr=r if minr is None else min(minr,r);maxr=max(maxr,r)
#|                 if k<=3 or k==args.depth and ww in ('A'*k,'B'*k):examples.append(dict(word=ww,r=r,s=s,P=p,C=c,D=d,E=e))
#|                 nxt.append((ww,p,c,d))
#|         lev=nxt;summ.append(dict(depth=k,words=len(lev),minimum_q=minr,maximum_q=maxr,max_normalized_defect=str(largest_defect)))
#|     # Generate adversarial arbitrarily long repetitions after arbitrary prefixes.
#|     # Lower bound q0+1 >= D_w^L D_u / ((P_w-D_w)P_u).
#|     witnesses=[];prefixes=['']+[''.join(w) for k in range(1,5) for w in itertools.product('AB',repeat=k)]
#|     motifs=[''.join(w) for k in range(1,5) for w in itertools.product('AB',repeat=k)]
#|     for u in prefixes:
#|         U,V,H=affine(u)
#|         for w in motifs:
#|             P,C,D=affine(w)
#|             for L in (1,2,4,8,16):
#|                 word=u+w*L;p,c,d=affine(word);r,s=residues(p,c,d);x=walk(r,u)
#|                 W=(P-D)*x+C
#|                 assert W>0 and W%(D**L)==0
#|                 budget=v2(W)//(D.bit_length()-1)
#|                 assert budget>=L
#|                 assert (r+1)*(P-D)*U>=D**L*H
#|                 assert walk(x,w*L)==s
#|                 counts['repetition_bound_checks']+=1
#|                 if u=='AB' and w in ('A','B','AB') and L in (4,16):witnesses.append(dict(prefix=u,motif=w,repetitions=L,q=r,lower_bound=str(Q(D**L*H,(P-D)*U)-1)))
#|     # Polynomial-weight operator: norm upper bound is attained by all-A chains.
#|     # For weight (q+1)^alpha, squared norm of T^k = (8/9)^(alpha*k).
#|     norms=[]
#|     for k in range(1,65):
#|         q=8**k-1;y=walk(q,'A'*k);assert y==9**k-1
#|         for alpha in (1,2,3,4):
#|             z=Q(q+1,y+1)**alpha;assert z==Q(8,9)**(alpha*k);counts['weighted_norm_sharpness_checks']+=1
#|         if k in (1,4,16,32,64):norms.append(dict(depth=k,alpha_2_norm=str(Q(8,9)**k),A_chain_root=q))
#|     # Exact census: pointwise escape lengths, no truncation of endpoints.
#|     hist=collections.Counter();repc=0
#|     for q in range(args.census):
#|         x=q;w=''
#|         while len(w)<128 and (z:=fwd(x)):
#|             a,x=z;w+=a
#|         hist[len(w)]+=1
#|         if w:
#|             P,C,D=affine(w);r,s=residues(P,C,D)
#|             assert q%D==r and x%P==s and q//D==x//P and P*q+C==D*x
#|             counts['census_duality_checks']+=1
#|             for j,a in enumerate(w):
#|                 if j and w[j-1]==a:continue
#|                 L=0
#|                 while j+L<len(w) and w[j+L]==a:L+=1
#|                 U,V,H=affine(w[:j]);p,c,d=BLOCKS[a]
#|                 assert (q+1)*(p-d)*U>=d**L*H;repc+=1
#|     counts['census_repetition_checks']=repc
#|     result=dict(status='RESTRICTED_AB_ESCAPE_UNRESOLVED',parameters=vars(args),native_engine_sha256=sha,counts=dict(counts),layers=summ,examples=examples,repetition_witnesses=witnesses,weighted_norms=norms,census_histogram=dict(sorted(hist.items())),native_reports=reports,scope='Restricted A/B; finite checks and native polynomial obligations only; universal results require accompanying mathematical proofs.')
#|     (HERE/'spectral_integrity_rigidity_gi_results.json').write_text(json.dumps(result,indent=2)+'\n')
#|     print(json.dumps({k:v for k,v in result.items() if k not in ('native_reports','examples')},indent=2));print('All executed assertions passed. Universal escape unresolved.')
#| if __name__=='__main__':main()
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_analytic_notes.txt SHA256=cb4244da60a31118465dd5d30457dad6ecaca7e7ecbeac73c5f8785d7c7f9903
#| CORNFIELDLABS LLC | THE LAW OF SPECTRAL INTEGRITY
#| Run 16: Spectral Analytic Rigidity
#| Copyright 2026 Robert W. Jones / CornfieldLabs LLC
#| SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| AI-assisted research. Original Agent GI v13 retained unchanged.
#| 
#| Scope: persistent restricted A/B Collatz system n=13+18q, q>=0.
#| F(8t+7)=9t+8 and F(16t+5)=27t+9, t>=0, undefined otherwise.
#| The branch domains are disjoint, and their images are disjoint (8 mod 9
#| versus 9 mod 27). Each transition increases q. Define S as the set of
#| nonnegative integer q with infinitely many successive F transitions.
#| For G(z)=sum_{q in S} z^q, universal restricted escape is equivalent to G=0.
#| No result below establishes G=0 unconditionally.
#| 
#| LXIII. Adaptive arithmetic stopping-tree certificate.
#| A word w has affine form (Pq+C)/D, with P a power of 3 and D a power of 2.
#| Its admissible inputs are exactly q=r_w mod D, where r_w=-C/P mod D.
#| This follows by induction on word length, or by reducing final integrality
#| modulo each prefix denominator (all remaining numerator factors are odd).
#| Given an integer L>=1, form the finite tree which stops each branch at its
#| first denominator D>=2^L. The exponent b=log2(D) of each leaf lies between
#| L and L+3 inclusive. Leaf cylinders are disjoint because branch selection
#| is deterministic. For q in [0,2^L), every leaf contains at most one q,
#| namely r_w if r_w<2^L. Any member of S must belong to one of these leaves.
#| Thus the exact number H_L of leaf residues below 2^L is an upper bound on
#| |S intersect [0,2^L)|, and the set of these residues is exactly the set of
#| starts which survive to the adaptive stopping condition. It is not an
#| exact count of infinite survivors.
#| 
#| LXIV. Fractal sparsity and trace ceiling.
#| Let s>0 be the unique root of 8^(-s)+16^(-s)=1. Splitting a tree node with
#| weight D^(-s) into its two children conserves that weight. Consequently
#| sum_{leaves} D^(-s)=1. For any integer N>=2 choose L=ceil(log2 N), or
#| stop at the first D>=N. In the latter case N<=D<16N, giving a leaf count
#| at most (16N)^s. Every such leaf has at most one nonnegative representative
#| below N, proving |S intersect [0,N)| <= (16N)^s. This proof does not require
#| assuming statistical independence of digits of ordinary integers.
#| The approximate s=0.287760787084 is from the exact algebraic equation
#| z^3+z^4=1 with z=2^(-s). This is a counting exponent upper bound, not a
#| claim of the exact counting exponent of S. For an exact rational bound,
#| t=9/11 obeys t^3+t^4<1 and t^24>2^(-7); thus s<7/24. Native GI verifies
#| these integer inequalities. The audit verifies the finite tree bounds
#| with integer arithmetic; no irrational arithmetic is needed in the checks.
#| For 0<z<1, write A(N)=|S intersect [0,N)|. The identity
#| G(z)=(1-z) sum_{m>=0} A(m+1)z^m follows by summing a geometric series.
#| The count bound gives G(z)=O((1-z)^(-s)) as z increases to 1 (compare
#| sum (m+1)^s z^m to the integral of (x+1)^s exp(-x(1-z))). This is an
#| upper bound, not proof of vanishing. If S is nonempty, choose a ray
#| q_j and let x_j=q_j+1. Then (9/8)x_j<=x_{j+1}<=(27/16)x_j, by direct
#| substitution in the two branches. For q_j<=1/(1-z), z^(q_j) is bounded
#| below by an absolute positive constant for z sufficiently near 1.
#| There are at least a constant times log(1/(1-z)) such q_j for fixed q_0.
#| Hence in the nonempty case G(z) has at least logarithmic divergence.
#| 
#| LXV. Natural-boundary obstruction.
#| If S is nonempty, it is infinite (each ray strictly increases), and G has
#| binary coefficients and radius of convergence 1 by the root test. Its
#| support has density zero by LXIV. A rational binary series has eventually
#| periodic coefficients: a linear recurrence from rationality determines
#| the next coefficient from a finite window of binary values, and there
#| are finitely many such windows. Eventual periodicity and zero density
#| would imply finite support, a contradiction. By the classical Polya-Carlson
#| theorem (Carlson 1921), an integer-coefficient series of radius 1 is
#| rational or has the unit circle as a natural boundary. Thus every point
#| of the unit circle is singular for a nonzero G. It follows that G cannot
#| be algebraic over C(z) or D-finite (satisfy a nontrivial linear differential
#| equation with polynomial coefficients), since such germs have only finitely
#| many possible finite singularities and admit continuation locally at other
#| points. Conversely G=0 is D-finite. Thus in this restricted system,
#| proving G is D-finite would be sufficient to prove universal escape. No
#| such proof was obtained. Natural boundaries are allowed for bounded
#| coefficient power series; this is an obstruction, not a contradiction.
#| Classical theorem reference: https://mathworld.wolfram.com/PowerSeries.html
#| Related antecedents in 3x+1 inverse-orbit generating functions exist;
#| no historical novelty is claimed for applying natural-boundary theory.
#| 
#| LXVI. Root-ray Dirichlet conservation.
#| The restricted graph has at most one predecessor per state; every predecessor
#| is smaller. Every surviving state therefore belongs to a unique infinite
#| ray with a nonnegative integer root (no predecessor). Let R be the set of
#| roots of infinite rays. For real u>0 define the possibly infinite sums
#| Z(u)=sum_{q in S}(q+1)^(-u), H(u)=sum_{r in R}(r+1)^(-u).
#| Every ray starting at r has (9/8)^j(r+1)<=q_j+1<=(27/16)^j(r+1).
#| Summing the resulting two geometric sequences and then summing over roots,
#| using only nonnegative terms, gives
#|  H(u)/(1-(16/27)^u) <= Z(u) <= H(u)/(1-(8/9)^u).
#| This remains valid for extended nonnegative sums. It proves that Z and H
#| have the same positive convergence thresholds; LXIV gives convergence for
#| u>s. For finitely many nonzero roots, Z(u) is of order 1/u as u decreases
#| to zero. A single infinite ray is compatible with this condition. The
#| unresolved question is whether R is empty; no upper bound that forces H
#| or Z to vanish has been established.
#| 
#| Computational reproduction:
#|  python spectral_integrity_analytic_gi.py
#| Default: adaptive stopping exponents 1..56; independent full prefix census
#| through exponent 18; truncated finite chain Dirichlet audit on 2^18 states.
#| All finite tree hits above exponent 18 are independently checked by direct
#| branch iteration. Native GI checks only the nine listed polynomial jobs,
#| not the infinite analytic arguments. The finite graph audit checks finite
#| prefixes, not membership in the infinite survivor set. See JSON and log.
#| Historical novelty not established. The full Collatz conjecture remains open.
#| The harvest becomes the seed. The seed becomes the harvest.
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_differential_notes.txt SHA256=0cd180ffb9e1e25eb9bf2337ec9119964923d2232d7db558b9b51808cd3b7ad6
#| CORNFIELDLABS LLC | THE LAW OF SPECTRAL INTEGRITY
#| Run 17: Spectral Differential Closure and Odd-Radix Rigidity
#| Copyright 2026 Robert W. Jones / CornfieldLabs LLC
#| SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| AI-assisted research; original Agent GI v13 preserved unchanged.
#| 
#| Scope. Continue Run 16 in the restricted persistent Collatz coordinate
#| n=13+18q, q>=0. The partial map F has the disjoint branches
#| F(8t+7)=9t+8, F(16t+5)=27t+9 for t>=0, undefined elsewhere.
#| Let S_k be the starts permitting at least k transitions; S=intersection S_k.
#| Write a_q=1_S(q), a^(k)_q=1_{S_k}(q), and G_k(z)=sum a^(k)_q z^q.
#| Every transition strictly increases q, so S is either empty or infinite.
#| Universal restricted escape and full Collatz remain unresolved.
#| 
#| LXVII. Exploding differential complexity of finite survivor approximants.
#| For a word w of k branches, its start cylinder is q=r_w mod D_w, where
#| D_w=8^(#A)*16^(#B). Each word occurs on exactly one residue class (final
#| integrality modulo D_w is equivalent to all prefix integrality because
#| all numerator multipliers are odd). Distinct words give disjoint classes.
#| Thus G_k(z)=sum_{|w|=k} z^r_w/(1-z^D_w). Set M=16^k. Exactly one word,
#| B^k, has D=M. Every other denominator divides M/2. At every primitive
#| M-th root of unity, only the B^k term has a pole, a simple one with
#| nonzero residue. Hence G_k has at least phi(M)=M/2 primitive poles.
#| Equivalently, the numerator P_k(z)=(1-z^M)G_k(z) is congruent to z^r_B^k
#| modulo z^(M/2)+1. The numerator is a binary polynomial of degree <M.
#| The indicator a^(k) has minimal period M: it is M-periodic, and its value
#| at the B^k residue differs from the value shifted by M/2. Any smaller
#| period would imply a period dividing M/2 (use gcd of periods on the
#| periodic extension to all integers).
#| 
#| For a nontrivial homogeneous polynomial-coefficient differential equation
#| sum_{j=0}^m p_j(z) G_k^(j)(z)=0 with p_m nonzero, every pole of G_k must be
#| a zero of p_m: if p_m were nonzero at a pole, its highest derivative would
#| have strictly greater pole order than all other terms. Thus deg p_m>=M/2,
#| regardless of differential order. This proves no uniform leading coefficient
#| degree bound for these natural approximants, NOT that G=lim G_k is non-D-finite.
#| 
#| An associated odd-radix section rank lower bound also follows. For any odd
#| b>=3 and e with b^e>=M, the M sections a^(k)_(b^e n+r), 0<=r<M, restricted
#| to 0<=n<M, form a circulant matrix up to column permutation (b^e is a unit
#| mod M). The cyclic shift matrix of a periodic sequence has rank equal to
#| the number of nonzero discrete Fourier coefficients, by diagonalization
#| with the Fourier basis. P_k is nonzero at all primitive M-th roots, so
#| that rank is >=M/2 over C. Thus the span of the odd-base section kernel of
#| a^(k) also has dimension at least M/2. This is a finite-approximant result;
#| limits of increasing complexity can be simple, including the zero series.
#| 
#| LXVIII. Exact odd-radix pumping density.
#| Take any odd integer b>=3, nonempty canonical leading word u (its first
#| digit nonzero), nonempty digit word v, and any digit suffix w. Let x_j be
#| the integer represented by u v^j w in base b, j>=0. Set ell=length(v),
#| B=b^ell, p=value(u), V=value(v), s=length(w), W=value(w). Then
#| x_j=(p B^j+V(1+B+...+B^(j-1))) b^s+W,
#| x_(j+1)-x_j=K B^j, K=(p(B-1)+V)b^s>0.
#| Define h=v2(K(B+1)), finite since K>0. For each e in {0,1},
#| x_(2i+e)-x_(2j+e) is K(B+1) times an odd power of B times
#| (1+B^2+...+B^(2(|i-j|-1))). The last factor has valuation v2(i-j):
#| B^2=1 mod 8; a sum of an odd number of odd terms is odd, and doubling the
#| number of terms multiplies the geometric sum by 1+(B^2)^m, of valuation 1.
#| Therefore v2(x_(2i+e)-x_(2j+e))=h+v2(i-j) for i!=j.
#| Modulo 2^L, i in a full period of 2^max(L-h,0) runs bijectively through
#| the congruence class of x_e modulo 2^min(L,h). The differences imply
#| periodicity and injectivity within each period; cardinalities agree.
#| 
#| For the k-step survivor cylinders q=r mod D=2^d, exact conditional density
#| in this pumping subsequence is zero if r != x_e mod 2^min(d,h), and
#| 2^-max(d-h,0) otherwise. Sum over disjoint cylinders. In particular,
#| lim_{J->infty} (1/J) #{0<=i<J: x_(2i+e) in S_k}
#|  <= min(1,2^h (3/16)^k),
#| because sum of unrestricted cylinder densities is (1/8+1/16)^k.
#| For S itself the upper natural density in the pumping indices is zero,
#| by applying the bound for each k then letting k grow. The full sequence
#| x_j also has zero upper natural survivor density. This does not mean
#| that no individual x_j belongs to S.
#| 
#| LXIX. Odd-radix regular-language obstruction and quantitative state bound.
#| Suppose an infinite regular language of canonical base-b words describes
#| a subset of S, for odd b>=3. In an m-state deterministic automaton, select
#| an accepted word of length >=m+1. Among the m+1 states after reading the
#| first through the (m+1)-st digits, two coincide. Decompose into u,v,w, with
#| u nonempty and canonical, v nonempty, |u|+|v|<=m+1, |v|<=m. Repeating the
#| loop v any number of times gives accepted words u v^j w, all canonical
#| and distinct. LXVIII says their survivor density is zero, contradiction.
#| Thus S has NO infinite regular subset in any odd base. This also applies
#| to ternary-recognizable subsets. The proof uses the binary congruence
#| structure; it does not assert that every infinite set contains a regular
#| subset or that S is automatically recognizable.
#| 
#| More quantitatively, if an m-state DFA accepts infinitely many canonical
#| base-b strings, all belonging to S_k, the same pumping family must have
#| survival density 1. Put U=b^|u|. Because b^s is odd,
#| 2^h <= (p(B-1)+V)(B+1) <= U(B^2-1) < b^(|u|+2|v|) <= b^(2m+1).
#| Therefore 1 <=2^h(3/16)^k < b^(2m+1)(3/16)^k, implying
#| b^(2m+1) 3^k > 16^k, or m > (k log_b(16/3)-1)/2.
#| This is a lower bound, not an exact minimal automaton size.
#| 
#| LXX. Finite odd-section closure forces vanishing.
#| For a sequence a, define the b-kernel to be the family of sequences
#| (a_(b^e n+r))_{n>=0}, e>=0, 0<=r<b^e. Suppose a=1_S and this family
#| spans a finite-dimensional complex vector space of dimension d.
#| There exist d evaluation coordinates whose combined evaluation map is
#| injective on that space: evaluations separate sequences, hence span the
#| dual in finite dimension. Every kernel member is binary-valued, so its
#| values on those coordinates allow at most 2^d distinct kernel members.
#| Thus the kernel is finite. Construct a finite-state automaton whose states
#| are the kernel sequences, initial state a, digit j acts on state c by
#| c -> (c_(bn+j))_{n>=0}, and accepting states satisfy c_0=1. Reading digits
#| least significant first yields exactly a_q at the end. The accepted
#| canonical words in most-significant-first order form a regular language
#| by reversal of a finite automaton and restriction to canonical strings.
#| If S were nonempty it would be infinite, contradicting LXIX. Hence
#| finite-dimensional b-kernel span (any odd b>=3) iff S empty iff G=0.
#| This is an exact sufficient analytical closure condition, separate from
#| the D-finite condition in Run 16. It neither establishes closure nor
#| proves that the binary/ternary section equations force it. In particular,
#| a nonzero hypothetical survivor series must have infinite-dimensional
#| section span for EVERY odd base, not merely fail joint binary/ternary
#| automaticity. This uses classical finite automata and elementary valuations;
#| historical novelty of the restricted-map synthesis is not established.
#| 
#| Reproduction:
#|  python spectral_integrity_differential_gi.py
#| The driver uses the original native GI source unmodified for ten polynomial
#| subclaims, including a rejected negative candidate. It replays reports and
#| checks altered-verdict rejection. The infinite analytic and automata proofs
#| are the arguments above, not native GI proof certificates. Exact finite
#| experiments use 120 deterministic seeded pumping families, both index
#| parities, all cylinders through depth 9, and full modular orbits for the
#| first 24 families through depth 4. Primitive pole bounds were derived
#| symbolically and numerator coefficient checks independently run through
#| layer 4. The huge degree bounds are exact implications of the pole count,
#| not a numerical construction of a differential equation or a matrix of
#| that size. No proof of differential closure or universal escape was found.
#| The harvest becomes the seed. The seed becomes the harvest.
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_invariant_notes.txt SHA256=55c34d2d744fb939f5c73ffbe80186b40db5c3b5e745ce1b4145db65c3981a6f
#| CORNFIELDLABS LLC | THE LAW OF SPECTRAL INTEGRITY
#| Run 15: Representation-Invariant Spectral Integrity
#| Copyright 2026 Robert W. Jones / CornfieldLabs LLC
#| SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| AI-assisted research; original Agent GI v13 source retained unchanged.
#| 
#| Scope. Restricted expanding A/B family, in the coordinate n=13+18q, q>=0.
#| F(8t+7)=9t+8; F(16t+5)=27t+9, t>=0. F is undefined elsewhere.
#| Domains are disjoint modulo 16. Images are disjoint modulo 27: A image is
#| 8 mod 9, hence 8,17,26 mod 27; B image is 9 mod 27. Every edge strictly
#| increases q. The restriction to n=13 mod 18 matters: minima here are not
#| necessarily the minima over all odd integers reported in earlier runs.
#| 
#| LIX. Gauge-invariant integrity.
#| For any weight w(q)>0 finite at each q, define H_w by sum w(q)|f(q)|^2<infinity.
#| J_w:H_w->l2, J_w f(q)=sqrt(w(q))f(q), is unitary, including for unbounded w.
#| Let T be the unweighted pullback T f(q)=f(F(q)) on its domain, zero otherwise.
#| Define U_w=J_w^{-1} T J_w, so U_w f(q)=sqrt(w(F(q))/w(q)) f(F(q)) on the domain.
#| This compensated operator is a bounded partial isometry; it is not in general the
#| same as the raw pullback on H_w. All its powers, adjoints, spectra, point spectra,
#| and strong limits are unitarily equivalent to those of T. Arbitrary bijective
#| relabelings likewise preserve the normalized construction. No such conclusion
#| is claimed for nonbijective encodings, or a raw change of operator.
#| 
#| LX. Directional spectral integrity.
#| Let S_k={q:F^k(q) exists}. Then T^k(T*)^k is multiplication by 1_{S_k}; the
#| opposite product (T*)^k T^k projects onto the k-step images. Since these sets
#| are decreasing, the forward projections converge strongly to E_infty, the
#| projection onto S_infty=intersection S_k. For each f in l2,
#| || (T*)^k f ||^2=sum_{q in S_k}|f(q)|^2 -> ||E_infty f||^2.
#| In particular no infinite ray iff (T*)^k -> 0 strongly. In contrast, T^k ->0
#| strongly regardless: T^k e_q vanishes for k>q because every predecessor is
#| strictly smaller and nonnegative, and T is a contraction, so extend from finite
#| support. The two directions cannot be interchanged. Examples: q=7 has a
#| successor 8 but no predecessor; q=9 has predecessor 5 but no successor.
#| The normalized construction from LIX preserves both statements. Arbitrarily
#| long finite paths, e.g. q=8^k-1 under k A transitions, keep ||T^k||=1.
#| 
#| LXI. Atomic trace and exact analytic escape certificate.
#| For 0<z<1, W_z e_q=z^q e_q defines a positive trace-class diagonal operator.
#| G_k(z)=Tr(W_z T^k(T*)^k)=sum_{q in S_k} z^q. Dominated convergence gives
#| G_infty(z)=sum_{q in S_infty}z^q. Thus no infinite ray iff G_infty(z)=0 for
#| any one (equivalently every) z in (0,1). Under a gauge change, carry W_z
#| and the projections by the same unitary. This is not a proof of vanishing.
#| For word w write F_w(q)=(Pq+C)/D, D a power of 2 and P a power of 3.
#| The exact admissibility class is q=r_w mod D, r_w=-CP^{-1} mod D. Indeed final
#| integrality implies the corresponding congruence at each prefix (reduce modulo
#| its denominator, using odd remaining numerator multiplier); the branch
#| classes are exactly those required for integrality at each step. Distinct words
#| of the same length have disjoint admissibility classes. Hence
#| G_k(z)=sum_{|w|=k} z^{r_w}/(1-z^{D_w}).
#| The natural density of S_k is sum 1/D_w=(1/8+1/16)^k=(3/16)^k. For
#| M_k=min S_k, z^{M_k} <= G_k(z) <= z^{M_k}/(1-z). At z=1/2 the base-two
#| logarithm is between -M_k and 1-M_k. All such trace bounds can be stored
#| exactly as exponents without creating huge rational numerators or denominators.
#| The function a(q)=1_{S_infty}(q) satisfies the section equations
#|  a(8t+7)=a(9t+8), a(16t+5)=a(27t+9), a(q)=0 off the domain.
#| The finite-depth indicators satisfy the same equations with a_k on the left
#| and a_{k-1} on the right, starting from a_0=1 everywhere. This provides an
#| exact regenerative sequence of rational generating functions.
#| 
#| LXII. Arithmetic regularity obstruction.
#| Every congruence class r mod m, m>=1, contains a state exiting by depth k if
#| (3/16)^k<1/m: otherwise S_k would have density >=1/m, contradiction.
#| A witness can be found in [0,lcm(m,16^k)), since S_k and the class are periodic
#| with that common period. Thus finite-escape states are dense in every p-adic
#| topology on the nonnegative integers and in the topology of simultaneous
#| finite congruences. If Tf=lambda f with lambda!=0, f vanishes on each
#| finite-escape state by propagating zero backwards. Hence any such f which is
#| continuous in one of these topologies is identically zero. This also holds for
#| weighted normalized eigenfunctions, since the edge coefficients never vanish.
#| In particular, any nonzero survivor indicator is discontinuous at each surviving
#| state. Ordinary integer escape does not follow from this regularity obstruction.
#| 
#| Moreover G_infty(z) cannot be a nonzero rational function. Its coefficients are
#| 0 or 1. A rational power series satisfies a fixed linear recurrence from some
#| index onward. Its finite binary coefficient windows form a finite state system,
#| with deterministic successor prescribed by the recurrence, so the coefficients
#| are eventually periodic. The support of G_infty has natural density zero since
#| it is contained in S_k for every k. An eventually periodic binary sequence of
#| zero density is eventually zero. But a nonempty S_infty contains every later
#| state along an infinite strictly increasing ray, so cannot be finite. Contradiction.
#| Equivalently, any nonzero {0,1}-valued solution to the section equations has the
#| same obstruction, since it must be supported in S_infty and be forward-invariant.
#| No historical novelty claim. These analytic statements are not proved by GI's
#| polynomial jobs; the mathematical arguments above establish the stated scope.
#| 
#| Next obligation: exclude nonrational, arithmetically discontinuous survivor
#| solutions using additional cross-scale arithmetic information. Exclusion of
#| regular solutions does not exclude those solutions and does not prove Collatz.
#| 
#| Reproduce: python spectral_integrity_invariant_gi.py
#| See JSON for all native reports, engine SHA-256, counterexamples, and exact
#| finite arithmetic audits. Default run: 16 layers, 200,000 census states.
#| The harvest becomes the seed. The seed becomes the harvest.
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_mixed_notes.txt SHA256=361517d9de67f062aa44f79bbe6b04c35747151e837c4efa9b789e7288b7ecb6
#| CORNFIELDLABS LLC | THE LAW OF SPECTRAL INTEGRITY
#| Run 18: Mixed-Radix Spectral Closure
#| Copyright 2026 Robert W. Jones / CornfieldLabs LLC
#| SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| AI-assisted research. Original Agent GI v13 source preserved unchanged.
#| 
#| Scope: the restricted partial map on nonnegative integers q, related to
#| Collatz integers by n=13+18q. A(8t+7)=9t+8 and B(16t+5)=27t+9,
#| t>=0. No assertion that these branches cover all Collatz trajectories.
#| S_k is the set permitting k forward steps. R_k is the set permitting k
#| backward steps in this restricted graph. S=intersection S_k, a=1_S.
#| The images of A and B are disjoint (8 mod 9 vs 9 mod 27), so the reverse
#| map is uniquely defined where it exists. Every transition increases q.
#| 
#| LXXI. Full prime-power spectral visibility.
#| General lemma: let f be a p^h-periodic integer sequence, p prime. Write
#| M=p^h, H(z)=sum_{r=0}^{M-1} f(r)z^r. If p does not divide H(1), then
#| H does not vanish at ANY M-th root of unity. For a nontrivial root of
#| order p^j, a zero would force Phi_(p^j) to divide H over Z[z], by
#| irreducibility and monicity. Evaluation at 1 gives p | H(1), contradiction.
#| At 1 the result follows directly. Thus all discrete Fourier coefficients
#| are nonzero and the circulant of shifts has full rank M over C. Also
#| H/(1-z^M) has exactly M simple poles. Its minimal period is M. Any
#| homogeneous polynomial-coefficient ODE annihilating it must have leading
#| coefficient degree >=M, as highest derivative pole order cannot cancel
#| at a pole where the leading coefficient is nonzero. This bound is sharp:
#| (1-z^M)G' - M z^(M-1)G=H'; differentiating M times annihilates H' and
#| retains leading coefficient 1-z^M. No historical novelty claimed.
#| 
#| Apply to forward survivors: the period is M=16^k. A word with a A's and
#| b B's, a+b=k, admits exactly one residue modulo D=8^a 16^b. Word
#| cylinders are disjoint by deterministic forward dynamics. In one period
#| the word contributes M/D=2^a ones, so the total is (2+1)^k=3^k, odd.
#| Thus every M-th root is a pole, not merely the primitive ones as Run 17
#| proved. The exact minimum leading degree is 16^k and Fourier rank is
#| 16^k. For any odd base b>=3 the entire b-kernel span has dimension M:
#| all sections are M-periodic, and at scale b^e>=M the shifts of the
#| sequence under the permutation n -> b^e n modulo M give M independent
#| sections. This is for finite-depth sequences only.
#| 
#| LXXII. Reverse spectral visibility.
#| For a word with affine map (Pq+C)/D, P=9^a 27^b and D=8^a 16^b,
#| its image is one residue class modulo P. Indeed r=-C/P mod D,
#| s=C/D mod P, 0<=r<D, 0<=s<P; Pr+C=Ds follows from 0<C<=P-D
#| (nonempty word), which gives 0<= (Pr+C)/D < P. Every image member
#| s+Pt corresponds to r+Dt for t>=0. The reverse word cylinders are
#| disjoint by uniqueness of predecessors. Over period N=27^k, each word
#| contributes N/P=3^a ones, so total (3+1)^k=4^k, coprime to 3.
#| Apply LXXI with p=3. Exact Fourier rank and minimum ODE leading degree
#| are 27^k. For any base b coprime to 3 (in particular 2), the b-kernel
#| span has exact dimension N, by the shift/permutation argument above.
#| 
#| LXXIII. Two-sided spectral multiplication.
#| Let c(q)=1_{S_l}(q)1_{R_k}(q), k,l>=1. Period J=MN, M=16^l,N=27^k.
#| Under the Chinese remainder bijection Z/J -> Z/M x Z/N, c is the
#| product of the two indicator functions. A character of the product
#| is the product of its two characters; the Fourier sum factors into
#| the two nonzero Fourier sums. Therefore every J-th root is a pole,
#| the exact Fourier rank is J, the exact minimum ODE leading degree is J
#| (by the same rational-function argument), and the number of accepted
#| residues is 3^l 4^k. This includes periods too large to enumerate: the
#| certificate factors into two prime-power counts. For any base coprime
#| to 6 the section rank is J. For the mixed kernel consisting of sections
#| c(2^e 3^f n+r), e,f>=0, 0<=r<2^e 3^f, its rank is at least M+N:
#| large pure powers of 2 freeze the binary coordinate while permitting
#| all ternary shifts, and vice versa for 3. CRT supplies all offsets.
#| These two section spaces have dimensions N and M, intersecting exactly
#| in the constants, for combined dimension M+N-1. The original c adds
#| one independent vector, because its Fourier coefficients at characters
#| nontrivial in both factors cannot occur in either single-coordinate
#| space. This is a lower bound, not an exact mixed-kernel dimension.
#| 
#| LXXIV. Matched mixed-radix transport and finite-closure equivalence.
#| For the actual infinite-survivor indicator a (possibly identically zero),
#| for any finite word w including the empty word, and t>=0,
#|   a(D_w t+r_w)=a(P_w t+s_w).
#| The forward word is admissible for all q=r_w+D_w t; its endpoint is
#| s_w+P_w t, and surviving forever is equivalent before and after any
#| finite admissible prefix. Let V=span{(a(P_w t+s_w))_{t>=0}: w finite}.
#| Let K2 be span of all binary sections (a(2^e t+r)) with 0<=r<2^e.
#| Then V is a subspace of K2 by the displayed identity. Conversely, for
#| fixed e use the full word stopping tree whose leaves first satisfy
#| D_w>=2^e. Each leaf has D_w=2^e m with m in {1,2,4,8} (including
#| m=1 for the empty word at e=0). For a fixed residue r modulo 2^e,
#| consider all leaves with r_w=r mod 2^e. Put j=(r_w-r)/2^e, 0<=j<m.
#| Define I_(m,j)(f) at n to be f((n-j)/m) when n=j mod m, zero otherwise.
#| Each q with infinite survival follows exactly one leaf, and all other
#| q not covered by any leaf cannot survive. Disjointness of leaf classes
#| gives the exact identity
#|   (a(2^e n+r))_n = sum_{compatible leaves w} I_(m,j)(a(P_w t+s_w))_n.
#| Therefore K2 is contained in the sum of the 15 images I_(m,j)V, and
#|   dim V <= dim K2 <= 15 dim V
#| when dim V is finite. Hence finite matched ternary section closure is
#| equivalent to finite binary section closure. The full ternary kernel
#| contains V but is not known to be generated by it. Run 17's odd-base
#| regular-language obstruction applies to the full ternary kernel, not
#| merely to V. Neither its finiteness nor that of V or K2 is proved.
#| This identifies exactly what is and is not supplied by the branch
#| section identities; no implicit use of Cobham's theorem is justified.
#| 
#| Tests: the driver calls the original Agent GI 13 for ten small polynomial
#| jobs and replays their reports, rejecting verdict-flipped reports even
#| after recomputing the digest. Native reports do not certify Fourier
#| analysis or infinite closure; the elementary proofs above do. The driver
#| independently audits finite periodic indicators, exact cyclotomic
#| aggregation, CRT counting and finite analogues of stopping-tree
#| interleavings (decreasing the remaining survival depth by word length).
#| Large joint ranks are symbolic corollaries, not explicit matrix ranks.
#| All claims are for this restricted system. Full Collatz and restricted
#| universal escape remain unresolved. No historical novelty search done.
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: spectral_integrity_rigidity_notes.txt SHA256=eb8775c2f15faa22ef8d1ecf018fd8399eb43e61c5296391d6681d57bd005229
#| CORNFIELDLABS LLC | THE LAW OF SPECTRAL INTEGRITY
#| Run 14: Atomic Spectral Rigidity
#| Copyright 2026 Robert W. Jones / CornfieldLabs LLC
#| SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| AI-assisted mathematical investigation. Original Agent GI source retained unchanged.
#| 
#| Scope: q >= 0, n=13+18q, with A(q)=(9q+1)/8 on q=7 mod 8 and B(q)=(27q+9)/16 on q=5 mod 16. These maps have disjoint domains and disjoint images, A image q=8 mod 9, B image q=9 mod 27. All transitions increase q strictly. The problem of excluding infinite rays in this restricted graph is unresolved.
#| 
#| LV. Canonical past-future quotient conservation.
#| Write F_w(q)=(Pq+C)/D for a word w of length k. P is a power of 3, D a power of 2. Each branch has 9(P-D)/11 <= C <= P-D; composition preserves these inequalities since C_new=p C+c D and P_new-D_new=p(P-D)+(p-d)D. The canonical forward residue r=-C/P mod D (0<=r<D) maps to an integer y in [0,P), because 0<=Pr+C<=P(D-1)+P-D=D(P-1). It is therefore the canonical reverse residue s=C/D mod P. For every t>=0, F_w(r+Dt)=s+Pt, so floor(q/D)=floor(F_w(q)/P). Integrality of the entire word follows by reduction modulo each successive power of two; the domain classes of A and B enforce the individual branches.
#| 
#| LVI. Exact two-sided normalized defect.
#| E=P-D-C satisfies 0<=E<=2(P-D)/11. Thus (r+1)/D-(s+1)/P=E/(PD), bounded above by (2/11)(1/D-1/P). The same formula holds for the shifted full endpoints. Under appending a branch (p,c,d), E_new=pE+(p-d-c)D, where p-d-c is 0 for A and 2 for B. Therefore E=0 exactly for all-A words. For an ordinary q, after D>q the quotient in LV is zero. This is a simultaneous binary/ternary stabilization requirement, not an exclusion proof.
#| 
#| LVII. Repetition rigidity.
#| For a prefix u with multiplier U/H and a nonempty repeated motif w with parameters P,C,D, put x=F_u(q), W=(P-D)x+C. If w repeats L times, the affine conjugacy W(F_w(x))=(P/D)W(x) implies D^L divides W. Since 0<W<=(P-D)(x+1), and x+1<=(U/H)(q+1) by the upper coefficient envelope, one obtains (q+1)(P-D)U >= D^L H. For any putative infinite integer itinerary, long repeated motifs must obey this bound at every prefix; fixed motifs cannot repeat indefinitely and sufficiently long proportional runs are excluded. Arbitrary aperiodic itineraries are not excluded.
#| 
#| LVIII. Weighted spectral rigidity and the artificial stability obstruction.
#| Define T f(q)=f(F(q)) on the domain and 0 elsewhere. On the Hilbert space with norm squared sum_q (q+1)^alpha |f(q)|^2, alpha>=0, the injective partial map yields ||T^k||^2=sup over k-step paths of ((q+1)/(F^k(q)+1))^alpha. The elementary one-step inequalities (9/8)(q+1)<=F(q)+1<=(27/16)(q+1) imply ||T^k||<=(8/9)^(alpha k/2). The path starting at q=8^k-1 and following k A branches attains equality. Hence rho(T)=(8/9)^(alpha/2). If there is an infinite ray, assigning f(q_j)=lambda^j gives a genuine eigenvector whenever 0<|lambda|<(16/27)^(alpha/2), by comparison with a geometric series. If all components are finite chains, every eigenvector for lambda!=0 vanishes backwards from the terminal vertex. Thus polynomially weighted point spectrum still detects infinite rays. However, on the space weighted by exp(q), ||T^k|| <= exp(-((9/8)^k-1)/2), hence rho(T)=0 regardless of whether infinite rays exist. T is compact there: truncating to finitely many source states yields finite rank and the omitted norm tends to zero since F(q)-q >= (q+1)/8 on the domain. This demonstrates that spectral stability can be manufactured by a weight without proving termination. Do not infer universal escape from it.
#| 
#| Executed audit: see JSON and log. Agent GI checked 14 polynomial jobs (12 proved, 2 disproved), replayed all reports, and rejected verdict-tampered reports. The general operator arguments are analytic proofs rather than native GI certificates. No historical novelty claim. Neither the restricted A/B escape conjecture nor the full Collatz conjecture is resolved.
#| 
#| Reproduce: python spectral_integrity_rigidity_gi.py
#| The harvest becomes the seed. The seed becomes the harvest.
# === END ORIGINAL SOURCE ===

# === BEGIN ORIGINAL SOURCE: agent_gi13_proof_directed.py SHA256=5037754d2b508b610bc61891fb02eee3bcc48afab8d06409da813d5b65d77c27
#| #!/usr/bin/env python3
#| # Agent GI v13 | The Native Jones Mathematical Kernel
#| # Robert W. Jones | CornfieldLabs LLC | November 25, 2026 (Central Time)
#| # Original Agent GI Across Number Realms, June 2025, Symbolic Intelligence Lab.
#| # Research lineage: The Jones Spectral Order Cone; Beyond the Jones Spectral
#| # Order Cone; The Last Front (August 2026).
#| # Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| # Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # License: https://polyformproject.org/licenses/noncommercial/1.0.0
#| # Commercial uses not permitted by the license require separate authorization.
#| # Commercial licensing: cornfieldlabsllc@gmail.com
#| #
#| # HOW TO USE: copy this entire file, save as agent_gi11.py, run Python 3.
#| # python agent_gi11.py --demo
#| # python agent_gi11.py --selftest
#| # python agent_gi11.py --job examples/real_repeated_irrational_roots.json --out proof.json
#| # python agent_gi11.py --verify proof.json --expected examples/real_repeated_irrational_roots.json
#| # python agent_gi11.py --prize all --rh-limit 1000
#| # python agent_gi11.py --help
#| # To use with a Python-capable AI, supply this file and say: execute it;
#| # propose candidate inequalities, challenge them, repair them, certify them,
#| # and replay the certificates. State the exact mathematical domain of each
#| # result. Never promote finite experiments to unbounded theorems.
#| # Standard library only. No external proof assistant or runtime required.
#| # This is a research kernel, not a complete formalization of mathematics.
#| # Propose. Challenge. Repair. Prove. Certify. Verify.
#| 
#| """Trusted syntax and elementary tableau rules for classical first-order logic.
#| No third-party dependencies. Terms and formulae are immutable tuples/strings.
#| Variables start with ?. User symbols cannot begin with @ (reserved witnesses).
#| """
#| import re
#| from itertools import product
#| OPS={'not','and','or','implies','iff','forall','exists','='}
#| 
#| def parse(s):
#|     if not isinstance(s,str): raise ValueError('formula must be text')
#|     tokens=re.findall(r'\(|\)|[^\s()]+',s); i=0
#|     def read():
#|         nonlocal i
#|         if i>=len(tokens): raise ValueError('unexpected end')
#|         t=tokens[i]; i+=1
#|         if t=='(':
#|             a=[]
#|             while i<len(tokens) and tokens[i]!=')': a.append(read())
#|             if i==len(tokens) or not a: raise ValueError('invalid list')
#|             i+=1; return tuple(a)
#|         if t==')': raise ValueError('unexpected )')
#|         return t
#|     f=read()
#|     if i!=len(tokens): raise ValueError('trailing tokens')
#|     return f
#| 
#| def show(x): return x if isinstance(x,str) else '('+' '.join(map(show,x))+')'
#| def ident(x): return isinstance(x,str) and bool(re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*|[0-9]+',x)) and x not in OPS
#| def var(x): return isinstance(x,str) and bool(re.fullmatch(r'\?[A-Za-z_][A-Za-z_0-9]*',x))
#| 
#| def problem(axioms,goal):
#|     if type(axioms) is not list: raise ValueError('axioms must be a list')
#|     fs,ps={},{}
#|     def add(d,n,k):
#|         if not ident(n) or (n in d and d[n]!=k): raise ValueError('bad symbol or arity: '+str(n))
#|         d[n]=k
#|     def term(t,b):
#|         if isinstance(t,str):
#|             if var(t):
#|                 if t not in b: raise ValueError('free variable: '+t)
#|             else: add(fs,t,0)
#|         else:
#|             if len(t)<2: raise ValueError('use bare constants')
#|             add(fs,t[0],len(t)-1)
#|             for z in t[1:]: term(z,b)
#|     def formula(f,b):
#|         if isinstance(f,str): add(ps,f,0); return
#|         op=f[0]; n=len(f)-1
#|         if op in {'forall','exists'}:
#|             if n!=2 or not var(f[1]): raise ValueError('invalid quantifier')
#|             formula(f[2],b|{f[1]})
#|         elif op=='not':
#|             if n!=1: raise ValueError('invalid not')
#|             formula(f[1],b)
#|         elif op in {'and','or','implies','iff'}:
#|             if n!=2: raise ValueError('binary connective')
#|             formula(f[1],b); formula(f[2],b)
#|         elif op=='=':
#|             if n!=2: raise ValueError('equality requires two terms')
#|             term(f[1],b); term(f[2],b)
#|         else:
#|             if n==0: raise ValueError('use bare zero-arity predicates')
#|             add(ps,op,n)
#|             for z in f[1:]: term(z,b)
#|     a=[parse(s) for s in axioms]; g=parse(goal)
#|     for f in a+[g]: formula(f,set())
#|     if set(fs)&set(ps): raise ValueError('function/predicate name collision')
#|     return a,g,fs,ps
#| 
#| def subst(f,x,t):
#|     # t is always ground; stopping at shadowing binders prevents capture.
#|     if isinstance(f,str): return t if f==x else f
#|     if f[0] in ('forall','exists'):
#|         return f if f[1]==x else (f[0],f[1],subst(f[2],x,t))
#|     return tuple(subst(z,x,t) for z in f)
#| 
#| def kind(sf):
#|     s,f=sf
#|     if isinstance(f,str): return 'atom'
#|     op=f[0]
#|     if op in ('forall','exists'): return 'gamma' if (op=='forall')==s else 'delta'
#|     if op=='not': return 'alpha'
#|     if op=='iff': return 'beta'
#|     if op=='and': return 'alpha' if s else 'beta'
#|     if op=='or': return 'beta' if s else 'alpha'
#|     if op=='implies': return 'beta' if s else 'alpha'
#|     return 'atom'
#| 
#| def expand(sf,t=None):
#|     s,f=sf; op=f[0]; k=kind(sf)
#|     if k in ('gamma','delta'): return [[(s,subst(f[2],f[1],t))]]
#|     if op=='not': return [[(not s,f[1])]]
#|     a,b=f[1:]
#|     if op=='iff': return [[(True,a),(s,b)],[(False,a),(not s,b)]]
#|     if op=='implies':
#|         return [[(False,a)],[(True,b)]] if s else [[(True,a),(False,b)]]
#|     return [[(s,a),(s,b)]] if k=='alpha' else [[(s,a)],[(s,b)]]
#| 
#| def ground(t,fs,constants):
#|     if isinstance(t,str): return t in constants or fs.get(t)==0
#|     return isinstance(t,tuple) and len(t)>1 and isinstance(t[0],str) and fs.get(t[0])==len(t)-1 and all(ground(z,fs,constants) for z in t[1:])
#| 
#| def append(branch,items):
#|     return branch+tuple(z for z in dict.fromkeys(items) if z not in branch)
#| 
#| def atom_parts(f): return (f,()) if isinstance(f,str) else (f[0],f[1:])
#| 
#| def closed(branch):
#|     # Ground equality congruence closure: all subterms from branch atoms.
#|     ss=set(branch)
#|     if any((not s,f) in ss for s,f in branch): return True
#|     atoms=[(s,*atom_parts(f)) for s,f in branch if kind((s,f))=='atom']
#|     terms=set()
#|     def visit(t):
#|         if t in terms: return
#|         terms.add(t)
#|         if isinstance(t,tuple):
#|             for a in t[1:]: visit(a)
#|     for s,p,args in atoms:
#|         for t in args: visit(t)
#|     parent={t:t for t in terms}
#|     def root(t):
#|         while parent[t]!=t:
#|             parent[t]=parent[parent[t]]; t=parent[t]
#|         return t
#|     def merge(a,b):
#|         a,b=root(a),root(b)
#|         if a==b: return False
#|         parent[a]=b; return True
#|     for s,p,args in atoms:
#|         if s and p=='=': merge(*args)
#|     change=True
#|     while change:
#|         change=False; seen={}
#|         for t in terms:
#|             if isinstance(t,tuple):
#|                 key=(t[0],tuple(root(a) for a in t[1:]))
#|                 if key in seen: change=merge(t,seen[key]) or change
#|                 else: seen[key]=t
#|     seen=set()
#|     for s,p,args in atoms:
#|         a=tuple(root(t) for t in args)
#|         if p=='=':
#|             if not s and a[0]==a[1]: return True
#|         else:
#|             if (not s,p,a) in seen: return True
#|             seen.add((s,p,a))
#|     return False
#| 
#| def initial(a,g): return append((),[(True,f) for f in a]+[(False,g)])
#| 
#| def eval_formula(f,model,env=None):
#|     env={} if env is None else env; n=model['size']
#|     def tv(t):
#|         if isinstance(t,str): return env[t] if var(t) else model['functions'][t][0]
#|         ix=0
#|         for arg in t[1:]: ix=ix*n+tv(arg)
#|         return model['functions'][t[0]][ix]
#|     if isinstance(f,str): return bool(model['predicates'][f][0])
#|     op=f[0]
#|     if op in ('forall','exists'):
#|         values=(eval_formula(f[2],model,{**env,f[1]:i}) for i in range(n))
#|         return all(values) if op=='forall' else any(values)
#|     if op=='not': return not eval_formula(f[1],model,env)
#|     if op in ('and','or','implies','iff'):
#|         a=eval_formula(f[1],model,env); b=eval_formula(f[2],model,env)
#|         return {'and':a and b,'or':a or b,'implies':(not a) or b,'iff':a==b}[op]
#|     if op=='=': return tv(f[1])==tv(f[2])
#|     ix=0
#|     for t in f[1:]: ix=ix*n+tv(t)
#|     return bool(model['predicates'][op][ix])
#| 
#| def valid_model(m,fs,ps):
#|     if type(m) is not dict or set(m)!={'size','functions','predicates'}: return False
#|     n=m['size']
#|     if type(n) is not int or n<1: return False
#|     for table,sig,limit in ((m['functions'],fs,n),(m['predicates'],ps,2)):
#|         if type(table) is not dict or set(table)!=set(sig): return False
#|         for k,a in sig.items():
#|             v=table[k]
#|             if type(v) is not list or len(v)!=n**a or any(type(x) is not int or not 0<=x<limit for x in v): return False
#|     return True
#| 
#| """Certificate kernel: no import of prover, no heuristic search.
#| Trusted dependencies: the shared syntax, local rules and ground equality closure.
#| A tableau is accepted only if every child required by each rule closes.
#| """
#| import argparse,json
#| from pathlib import Path
#| 
#| def check(cert,expected_axioms=None,expected_goal=None):
#|     try:
#|         if type(cert) is not dict or set(cert)!={'axioms','goal','kind','evidence'}: return False
#|         if expected_axioms is not None and cert['axioms']!=expected_axioms: return False
#|         if expected_goal is not None and cert['goal']!=expected_goal: return False
#|         a,g,fs,ps=problem(cert['axioms'],cert['goal'])
#|         if cert['kind']=='countermodel':
#|             m=cert['evidence']; return valid_model(m,fs,ps) and all(eval_formula(f,m) for f in a) and not eval_formula(g,m)
#|         if cert['kind']!='tableau': return False
#|         nodes=cert['evidence']
#|         if type(nodes) is not list or not nodes: return False
#|         stack=[(initial(a,g),frozenset({'@0'}),0)]; seen=set()
#|         while stack:
#|             b,cs,idx=stack.pop()
#|             if type(idx) is not int or not 0<=idx<len(nodes) or idx in seen: return False
#|             seen.add(idx); node=nodes[idx]
#|             if type(node) is not dict: return False
#|             if set(node)=={'close'}:
#|                 if node['close'] is not True or not closed(b): return False
#|                 continue
#|             if set(node)!={'index','term','children'}: return False
#|             i=node['index']; children=node['children']
#|             if type(i) is not int or not 0<=i<len(b) or type(children) is not list: return False
#|             k=kind(b[i]); raw=node['term']; t=None
#|             if k=='atom': return False
#|             if k=='gamma':
#|                 t=parse(raw)
#|                 if not ground(t,fs,cs): return False
#|             elif k=='delta':
#|                 t=parse(raw)
#|                 if not isinstance(t,str) or not re.fullmatch(r'@[1-9][0-9]*',t) or t in cs: return False
#|                 cs=cs|{t}
#|             elif raw is not None: return False
#|             branches=expand(b[i],t)
#|             if len(children)!=len(branches) or any(type(j) is not int or not idx<j<len(nodes) for j in children): return False
#|             stack.extend((append(b,additions),cs,child) for additions,child in zip(branches,children))
#|         return len(seen)==len(nodes)
#|     except (ValueError,TypeError,KeyError,IndexError,RecursionError,OverflowError,AttributeError): return False
#| 
#| 
#| """Agent GI universal: bounded, fair-stage first-order tableau search.
#| Proof certificates are checked by check() before verdicts are issued.
#| """
#| import argparse, itertools, json, sys, time
#| from pathlib import Path
#| from functools import lru_cache
#| 
#| class Budget(Exception): pass
#| 
#| def term_pool(fs,constants,weight,limit):
#|     # Positive symbol costs; newer witness constants cost more. For fixed
#|     # weight only finitely many terms exist even on an infinite tableau.
#|     levels=[[] for _ in range(weight+1)]
#|     for c in sorted(set(constants)|{f for f,a in fs.items() if a==0}):
#|         w=int(c[1:])+1 if c.startswith('@') else 1
#|         if w<=weight: levels[w].append(c)
#|     count=sum(map(len,levels))
#|     @lru_cache(None)
#|     def splits(total,k):
#|         if k==0: return ((),) if total==0 else ()
#|         return tuple((i,)+r for i in range(1,total-k+2) for r in splits(total-i,k-1))
#|     for w in range(2,weight+1):
#|         for f,a in sorted(fs.items()):
#|             if not a: continue
#|             for parts in splits(w-1,a):
#|                 for args in itertools.product(*(levels[i] for i in parts)):
#|                     levels[w].append((f,*args)); count+=1
#|                     if limit is not None and count>limit: raise Budget('ground term pool')
#|     return [(w,t) for w in range(1,weight+1) for t in levels[w]]
#| 
#| def tableau(a,g,fs,weight,steps,term_limit,focused=False):
#|     count=0; nodes=[]
#|     stack=[(initial(a,g),frozenset(),frozenset(),frozenset({'@0'}),None,None)]
#|     try:
#|         while stack:
#|             b,done,used,cs,parent,slot=stack.pop()
#|             count+=1
#|             if count>steps: raise Budget('tableau steps')
#|             idx=len(nodes)
#|             if parent is not None: nodes[parent]['children'][slot]=idx
#|             if closed(b): nodes.append({'close':True}); continue
#|             pick=next((i for i,sf in enumerate(b) if i not in done and kind(sf) in ('alpha','beta','delta')),None)
#|             t=None
#|             if pick is not None:
#|                 k=kind(b[pick]); done=done|{pick}
#|                 if k=='delta':
#|                     t='@'+str(len(cs)); cs=cs|{t}
#|             else:
#|                 pool=term_pool(fs,cs,weight,term_limit)
#|                 # A finite bounded heuristic stage can prefer goal witnesses.
#|                 # The unbounded fair schedule never uses this prioritization.
#|                 if focused:
#|                     atoms=[sf[1] for sf in b if kind(sf)=='atom']
#|                     pool.sort(key=lambda wt:(-sum(show(wt[1]) in show(f) for f in atoms),wt[0],show(wt[1])))
#|                     opts=((j*3+i//max(1,len(b)),i,show(t),t) for i,sf in enumerate(b) if kind(sf)=='gamma' for j,(w,t) in enumerate(pool) if (i,t) not in used)
#|                 else:
#|                     opts=((i+w,i,show(t),t) for i,sf in enumerate(b) if kind(sf)=='gamma' for w,t in pool if (i,t) not in used)
#|                 best=min(opts,default=None)
#|                 if best is None: return None,count
#|                 _,pick,_,t=best; used=used|{(pick,t)}
#|             branches=expand(b[pick],t)
#|             nodes.append({'index':pick,'term':None if t is None else show(t),'children':[None]*len(branches)})
#|             for j in reversed(range(len(branches))):
#|                 stack.append((append(b,branches[j]),done,used,cs,idx,j))
#|         return nodes,count
#|     except (Budget,RecursionError): return None,count
#| 
#| def models(a,g,fs,ps,max_size,max_models):
#|     tested=0
#|     for n in range(1,max_size+1):
#|         specs=[('functions',k,n**ar,n) for k,ar in sorted(fs.items())]+[('predicates',k,n**ar,2) for k,ar in sorted(ps.items())]
#|         # A flat mixed-radix counter avoids constructing the full model space.
#|         if sum(slots for _,_,slots,_ in specs)>100000: break
#|         ranges=[range(radix) for _,_,slots,radix in specs for _ in range(slots)]
#|         for flat in itertools.product(*ranges):
#|             if tested>=max_models: return None,tested
#|             tested+=1; m={'size':n,'functions':{},'predicates':{}}; pos=0
#|             for group,k,slots,_ in specs:
#|                 m[group][k]=list(flat[pos:pos+slots]); pos+=slots
#|             if all(eval_formula(x,m) for x in a) and not eval_formula(g,m): return m,tested
#|     return None,tested
#| 
#| def solve(axioms,goal,max_weight=4,steps=2500,max_size=2,max_models=20000,term_limit=5000,allow_focus=True):
#|     a,g,fs,ps=problem(axioms,goal); tested=0; work=0
#|     # Small adversarial search first, proof search second, remaining model budget last.
#|     m,tested=models(a,g,fs,ps,max_size,min(256,max_models))
#|     def finish(kind,value):
#|         cert={'axioms':axioms,'goal':goal,'kind':kind,'evidence':value}
#|         if not check(cert,axioms,goal): raise RuntimeError('independent certificate rejected')
#|         return {'verdict':'PROVED' if kind=='tableau' else 'DISPROVED','certificate':cert,'tableau_nodes_visited':work,'models_tested':tested}
#|     if m is not None: return finish('countermodel',m)
#|     for w,focused in ([(max_weight,True)] if allow_focus and not any(fs.values()) else [])+[(w,False) for w in range(1,max_weight+1)]:
#|         p,n=tableau(a,g,fs,w,steps,term_limit,focused); work+=n
#|         if p is not None: return finish('tableau',p)
#|     if max_models>256:
#|         m,n=models(a,g,fs,ps,max_size,max_models); tested+=n
#|         if m is not None: return finish('countermodel',m)
#|     return {'verdict':'UNRESOLVED','tableau_nodes_visited':work,'models_tested':tested,'certificate':None}
#| 
#| def solve_unbounded(axioms,goal):
#|     """Dovetail increasing finite proof and finite-model budgets.
#|     May run forever. No guarantee of a finite countermodel for non-theorems.
#|     Resource limits of the host Python runtime still apply.
#|     """
#|     for stage in itertools.count(1):
#|         budget=2**(stage+7)
#|         result=solve(axioms,goal,max_weight=stage,steps=budget,max_size=stage,max_models=budget,term_limit=None,allow_focus=False)
#|         if result['verdict']!='UNRESOLVED': return result
#| 
#| def propose(axioms,goal):
#|     """A deliberately simple signature-driven proposal grammar; no proof claim."""
#|     _,_,fs,ps=problem(axioms,goal)
#|     out=[]
#|     for p,a in sorted(ps.items()):
#|         if a==1:
#|             out += [f'(forall ?x ({p} ?x))',f'(exists ?x ({p} ?x))']
#|         if a==2:
#|             out += [f'(forall ?x ({p} ?x ?x))',f'(forall ?x (not ({p} ?x ?x)))',f'(forall ?x (forall ?y (implies ({p} ?x ?y) ({p} ?y ?x))))',f'(forall ?x (forall ?y (forall ?z (implies (and ({p} ?x ?y) ({p} ?y ?z)) ({p} ?x ?z)))))']
#|     for f,a in sorted(fs.items()):
#|         if a==1:
#|             out += [f'(forall ?x (= ({f} ({f} ?x)) ?x))',f'(forall ?x (forall ?y (implies (= ({f} ?x) ({f} ?y)) (= ?x ?y))))',f'(forall ?y (exists ?x (= ({f} ?x) ?y)))']
#|         if a==2:
#|             out += [f'(forall ?x (= ({f} ?x ?x) ?x))',f'(forall ?x (forall ?y (= ({f} ?x ?y) ({f} ?y ?x))))',f'(forall ?x (forall ?y (forall ?z (= ({f} ({f} ?x ?y) ?z) ({f} ?x ({f} ?y ?z))))))']
#|     return list(dict.fromkeys(out))
#| 
#| 
#| 
#| # --- Agent GI 9: repair search and certificate audit ---
#| FALSE = '(exists ?x (not (= ?x ?x)))'
#| 
#| def repair_candidates(axioms, goal):
#|     """Generate a small repair vocabulary from the actual parsed signature."""
#|     _, _, fs, ps = problem(axioms, goal)
#|     out = propose(axioms, goal)
#|     for p, ar in sorted(ps.items()):
#|         if ar == 2:
#|             out += [f'(forall ?x (forall ?y (implies ({p} ?x ?y) (not ({p} ?y ?x)))))',
#|                     f'(forall ?x (forall ?y (forall ?z (not (and (and ({p} ?x ?y) ({p} ?y ?z)) ({p} ?z ?x))))))']
#|     return list(dict.fromkeys(out))
#| 
#| 
#| def repair(axioms, goal, candidates=None, max_additions=2, **budget):
#|     """Search subsets of an explicit candidate language, smallest first.
#|     Accept only proof + model of repaired axioms + countermodel for each
#|     immediate deletion. This proves inclusion minimality, not weakest
#|     logical assumption or global minimum outside the supplied language.
#|     """
#|     problem(axioms, goal)
#|     candidates = list(dict.fromkeys(repair_candidates(axioms, goal) if candidates is None else candidates))
#|     candidates = [x for x in candidates if x not in axioms and parse(x)!=parse(goal)]
#|     if max_additions < 0: raise ValueError('negative repair budget')
#|     for c in candidates: problem(axioms+[c], goal)
#|     cache = {}
#|     def test(sub):
#|         sub=tuple(sub)
#|         if sub not in cache:
#|             cache[sub]=solve(axioms+list(sub),goal,**budget)
#|         return cache[sub]
#|     base=test(())
#|     found=[]; ledger=[]
#|     if base['verdict']=='PROVED':
#|         return {'base':base,'repairs':[], 'search':[], 'status':'ALREADY_PROVED'}
#|     for k in range(1,min(max_additions,len(candidates))+1):
#|         for sub in itertools.combinations(candidates,k):
#|             if any(set(r['additions']) <= set(sub) for r in found): continue
#|             trial=test(sub)
#|             entry={'additions':list(sub),'verdict':trial['verdict']}
#|             ledger.append(entry)
#|             if trial['verdict']!='PROVED': continue
#|             # Nonvacuity: exhibit a finite model of the repaired theory.
#|             consistency=solve(axioms+list(sub),FALSE,**budget)
#|             entry['consistency']=consistency['verdict']
#|             if consistency['verdict']!='DISPROVED': continue
#|             deletions=[test(sub[:i]+sub[i+1:]) for i in range(len(sub))]
#|             entry['deletions']=[d['verdict'] for d in deletions]
#|             if not all(d['verdict']=='DISPROVED' for d in deletions): continue
#|             r={'additions':list(sub),'proof':trial['certificate'],
#|                'model':consistency['certificate'],
#|                'deletions':[d['certificate'] for d in deletions]}
#|             if not verify_repair(axioms,goal,r): raise RuntimeError('repair audit failed')
#|             found.append(r)
#|     return {'base':base,'repairs':found,'search':ledger,
#|             'status':'CERTIFIED_REPAIR' if found else 'NO_CERTIFIED_REPAIR_WITHIN_BUDGET'}
#| 
#| def verify_repair(axioms,goal,r):
#|     """Recheck evidence without invoking search; shared trusted logic."""
#|     try:
#|         sub=r['additions']; proof=r['proof']; model=r['model']; ds=r['deletions']
#|         if not sub or len(set(sub))!=len(sub) or len(ds)!=len(sub): return False
#|         if proof['kind']!='tableau' or not check(proof,axioms+sub,goal): return False
#|         if model['kind']!='countermodel' or not check(model,axioms+sub,FALSE): return False
#|         return all(d['kind']=='countermodel' and check(d,axioms+sub[:i]+sub[i+1:],goal)
#|                    for i,d in enumerate(ds))
#|     except (ValueError,TypeError,KeyError,IndexError): return False
#| 
#| def demo():
#|     # Distinct triangle prohibition is weaker than transitivity without asymmetry.
#|     base=['(forall ?x (not (R ?x ?x)))',
#|           '(forall ?x (forall ?y (implies (not (= ?x ?y)) (or (R ?x ?y) (R ?y ?x)))))']
#|     goal='(forall ?x (forall ?y (forall ?z (implies (and (R ?x ?y) (R ?y ?z)) (R ?x ?z)))))'
#|     asym='(forall ?x (forall ?y (implies (R ?x ?y) (not (R ?y ?x)))))'
#|     triangle='(forall ?x (forall ?y (forall ?z (not (and (and (R ?x ?y) (R ?y ?z)) (R ?z ?x))))))'
#|     r=repair(base,goal,[asym,triangle],max_additions=2,max_size=3,max_weight=4,steps=300000,max_models=3000)
#|     print('Original:',r['base']['verdict'])
#|     for e in r['search']: print(e)
#|     print('Certified repairs:',len(r['repairs']))
#|     for x in r['repairs']:
#|         print('Verified:',verify_repair(base,goal,x))
#|         print('Deletion countermodel sizes:',[d['evidence']['size'] for d in x['deletions']])
#|     return {'axioms':base,'goal':goal,'result':r}
#| 
#| # ============================================================
#| # AGENT GI 10: EXACT, SCOPED MILLENNIUM PROBLEM ADAPTERS
#| # ============================================================
#| from fractions import Fraction as F
#| from math import isqrt
#| import random
#| 
#| # Exact rational lower/upper enclosures. No floating-point comparison
#| # is used to decide a Lagarias inequality.
#| def exp_bounds(x, terms=24):
#|     if not 0 <= x < terms+2:
#|         raise ValueError('exponential series tail not bounded')
#|     t = s = F(1)
#|     for k in range(1,terms+1):
#|         t *= x/k; s += t
#|     first=t*x/(terms+1)
#|     return s, s+first/(1-x/(terms+2))
#| 
#| def log_bounds(x, terms=24):
#|     if x<1: raise ValueError('log input below one')
#|     z=(x-1)/(x+1); z2=z*z; t=z; s=F(0)
#|     for k in range(terms):
#|         s += 2*t/(2*k+1); t *= z2
#|     return s, s+2*t/((2*terms+1)*(1-z2))
#| 
#| def sigma_sieve(N):
#|     s=[0]*(N+1)
#|     for d in range(1,N+1):
#|         for n in range(d,N+1,d): s[n]+=d
#|     return s
#| 
#| def sigma_trial(n):
#|     return sum(d+(n//d if d*d!=n else 0) for d in range(1,isqrt(n)+1) if n%d==0)
#| 
#| def margin_bounds(hlo,hhi,sigma,terms):
#|     el,_=exp_bounds(hlo,terms); _,eu=exp_bounds(hhi,terms)
#|     ll,_=log_bounds(hlo,terms); _,lu=log_bounds(hhi,terms)
#|     return hlo+el*ll-sigma, hhi+eu*lu-sigma
#| 
#| def rh_scan(N=1000):
#|     if type(N)!=int or not 1<=N<=100000: raise ValueError('choose 1..100000')
#|     scale=1<<48; lower=upper=0; rows=[]; sig=sigma_sieve(N)
#|     for n in range(1,N+1):
#|         lower+=scale//n; upper+=(scale+n-1)//n
#|         a,b=F(lower,scale),F(upper,scale)
#|         if n==1: lo=hi=F(0); terms=24
#|         else:
#|             for terms in (24,48,96,192):
#|                 lo,hi=margin_bounds(a,b,sig[n],terms)
#|                 if lo>=0 or hi<0: break
#|         verdict='HOLDS' if lo>=0 else 'VIOLATED' if hi<0 else 'UNRESOLVED'
#|         # Compact rational bounds, rounded outwards to 1e-6.
#|         low=(lo*1000000).__floor__(); high=(hi*1000000).__ceil__()
#|         # Preserve the proof sign at finer scale in rare near-zero cases.
#|         rows.append([n,sig[n],lower,upper,terms,low,high,verdict])
#|     return {'kind':'rh_lagarias_range','limit':N,'scale':scale,'rows':rows}
#| 
#| def verify_rh(c):
#|     N=c['limit']; scale=c['scale']; rows=c['rows']
#|     if type(N)!=int or not 1<=N<=100000 or scale!=1<<48 or len(rows)!=N: return False
#|     lower=upper=0
#|     for n,row in enumerate(rows,1):
#|         if len(row)!=8 or row[0]!=n: return False
#|         _,sigma,l,u,terms,low,high,verdict=row
#|         lower+=scale//n; upper+=(scale+n-1)//n
#|         if (l,u)!=(lower,upper) or sigma!=sigma_trial(n) or terms not in (24,48,96,192): return False
#|         a,b=F(l,scale),F(u,scale)
#|         if n==1: lo=hi=F(0)
#|         else: lo,hi=margin_bounds(a,b,sigma,terms)
#|         want='HOLDS' if lo>=0 else 'VIOLATED' if hi<0 else 'UNRESOLVED'
#|         if verdict!=want or low!=(lo*1000000).__floor__() or high!=(hi*1000000).__ceil__(): return False
#|     return True
#| 
#| # SAT: a full binary branching proof with falsified-clause leaves.
#| # This checks a finite instance, not a complexity-class separation.
#| def pigeonhole(h):
#|     v=lambda i,j: i*h+j+1
#|     c=[[v(i,j) for j in range(h)] for i in range(h+1)]
#|     c += [[-v(i,j),-v(k,j)] for j in range(h) for i in range(h+1) for k in range(i+1,h+1)]
#|     return h*(h+1),c
#| 
#| def sat_search(n,clauses,budget=100000):
#|     nodes=0
#|     def visit(a):
#|         nonlocal nodes
#|         nodes+=1
#|         if nodes>budget: raise Budget('SAT node budget')
#|         active=[]
#|         for i,c in enumerate(clauses):
#|             if any(a.get(abs(l))==(l>0) for l in c): continue
#|             rest=[l for l in c if abs(l) not in a]
#|             if not rest: return 'UNSAT',{'conflict':i}
#|             active.append(rest)
#|         if not active: return 'SAT',{'assignment':[int(a.get(v,False)) for v in range(1,n+1)]}
#|         v=abs(min(active,key=len)[0]); kids=[]
#|         for b in (False,True):
#|             verdict,p=visit({**a,v:b})
#|             if verdict=='SAT': return verdict,p
#|             kids.append(p)
#|         return 'UNSAT',{'var':v,'children':kids}
#|     try: verdict,proof=visit({})
#|     except Budget: verdict,proof='UNRESOLVED',None
#|     return {'kind':'sat','n':n,'clauses':clauses,'verdict':verdict,'proof':proof,'nodes':nodes}
#| 
#| def verify_sat(c):
#|     n,clauses=c['n'],c['clauses']
#|     if type(n)!=int or n<1 or any(type(l)!=int or not 1<=abs(l)<=n for cl in clauses for l in cl): return False
#|     p=c['proof']
#|     if c['verdict']=='SAT':
#|         a=p['assignment']; return len(a)==n and all(type(v)==int and v in (0,1) for v in a) and all(any(a[abs(l)-1]==int(l>0) for l in cl) for cl in clauses)
#|     if c['verdict']!='UNSAT': return False
#|     stack=[(p,{})]; count=0
#|     while stack:
#|         x,a=stack.pop(); count+=1
#|         if set(x)=={'conflict'}:
#|             i=x['conflict']
#|             if type(i)!=int or not 0<=i<len(clauses) or not all(abs(l) in a and a[abs(l)]!=(l>0) for l in clauses[i]): return False
#|         elif set(x)=={'var','children'}:
#|             v=x['var']; ch=x['children']
#|             if type(v)!=int or not 1<=v<=n or v in a or len(ch)!=2: return False
#|             stack.extend((k,{**a,v:b}) for k,b in zip(ch,(False,True)))
#|         else: return False
#|     return count==c['nodes']
#| 
#| # Exact complex integers for Fourier-Galerkin energy transfer.
#| def ga(a,b): return (a[0]+b[0],a[1]+b[1])
#| def gm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
#| def gc(a): return (a[0],-a[1])
#| def gs(a,k): return (a[0]*k,a[1]*k)
#| def gsum(it):
#|     out=(0,0)
#|     for a in it: out=ga(out,a)
#|     return out
#| 
#| def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
#| def ns_measure(rows):
#|     u={tuple(k):tuple(tuple(z) for z in v) for k,v in rows}; zero=(0,0)
#|     if len(u)!=len(rows): raise ValueError('duplicate Fourier mode')
#|     for k,v in u.items():
#|         if len(k)!=3 or len(v)!=3 or any(type(x)!=int for x in k) or any(len(z)!=2 or any(type(x)!=int for x in z) for z in v): raise ValueError('bad Fourier data')
#|         if gsum(gs(z,a) for z,a in zip(v,k))!=zero or u.get(tuple(-x for x in k))!=tuple(gc(z) for z in v): raise ValueError('not real divergence-free')
#|     N={k:[zero]*3 for k in u}
#|     for p,v in u.items():
#|         for q,w in u.items():
#|             k=tuple(a+b for a,b in zip(p,q))
#|             if k not in N: continue
#|             dot=gsum(gs(z,a) for z,a in zip(v,q))
#|             for j in range(3): N[k][j]=ga(N[k][j],gm((0,1),gm(dot,w[j])))
#|     work=sum(gm(gc(v[j]),N[k][j])[0] for k,v in u.items() for j in range(3))
#|     diss=sum(sum(x*x for x in k)*sum(gm(gc(z),z)[0] for z in v) for k,v in u.items())
#|     return {'nonlinear_energy_transfer':work,'viscous_dissipation_at_nu_1':diss,'nonzero_nonlinear_modes':sum(any(z!=zero for z in v) for v in N.values())}
#| 
#| def ns_sample(seed):
#|     rng=random.Random(seed); rows=[]
#|     for k in [(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1),(1,1,1)]:
#|         a=cross(k,[rng.randint(-3,3) for _ in range(3)]); b=cross(k,[rng.randint(-3,3) for _ in range(3)])
#|         rows.append([list(k),[[x,y] for x,y in zip(a,b)]]); rows.append([[-x for x in k],[[x,-y] for x,y in zip(a,b)]])
#|     return {'kind':'ns_fourier','rows':rows,'measurement':ns_measure(rows)}
#| 
#| # Elliptic curve local point counts, two independent counting methods.
#| def isprime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
#| def bsd_sample(a,b,P=97):
#|     if 4*a**3+27*b*b==0: raise ValueError('singular curve')
#|     rows=[]
#|     for p in range(5,P+1):
#|         if not isprime(p) or (4*a**3+27*b*b)%p==0: continue
#|         trace=0
#|         for x in range(p):
#|             t=(x**3+a*x+b)%p; z=pow(t,(p-1)//2,p)
#|             trace-=(-1 if z==p-1 else z)
#|         rows.append([p,p+1-trace,trace])
#|     return {'kind':'bsd_local','a':a,'b':b,'prime_limit':P,'rows':rows}
#| 
#| def verify_bsd(c):
#|     a,b,P=c['a'],c['b'],c['prime_limit']; rows=[]
#|     if 4*a**3+27*b*b==0 or not 5<=P<=500: return False
#|     for p in range(5,P+1):
#|         if not isprime(p) or (4*a**3+27*b*b)%p==0: continue
#|         count=1+sum((y*y-x*x*x-a*x-b)%p==0 for x in range(p) for y in range(p)); trace=p+1-count
#|         if trace*trace>4*p: return False
#|         rows.append([p,count,trace])
#|     return rows==c['rows']
#| 
#| # Hodge: exact degree-two calculation for E_i x E_i, E_i=C/(Z+iZ).
#| PAIRS=list(itertools.combinations(range(4),2))
#| def wedge(a,b): return [a[i]*b[j]-a[j]*b[i] for i,j in PAIRS]
#| def rank_q(rows):
#|     a=[list(map(F,r)) for r in rows]; k=0
#|     if not a: return 0
#|     for j in range(len(a[0])):
#|         i=next((i for i in range(k,len(a)) if a[i][j]),None)
#|         if i is None: continue
#|         a[k],a[i]=a[i],a[k]; t=a[k][j]; a[k]=[x/t for x in a[k]]
#|         for i in range(k+1,len(a)):
#|             t=a[i][j]; a[i]=[x-t*y for x,y in zip(a[i],a[k])]
#|         k+=1
#|         if k==len(a): break
#|     return k
#| 
#| def hodge_sample():
#|     e=[[int(i==j) for j in range(4)] for i in range(4)]
#|     # J* dx= -dy, J*dy=dx; similarly on second factor.
#|     je=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
#|     cols=[wedge(je[i],je[j]) for i,j in PAIRS]
#|     constraint=[[cols[j][i]-int(i==j) for j in range(6)] for i in range(6)]
#|     div=[wedge(e[0],e[1]),wedge(e[2],e[3]),wedge([-1,0,1,0],[0,-1,0,1]),wedge([0,1,1,0],[-1,0,0,1])]
#|     return {'kind':'hodge_Ei_square','constraint':constraint,'divisors':div,'invariant_dimension':6-rank_q(constraint),'divisor_rank':rank_q(div)}
#| 
#| # Yang-Mills: finite nonabelian Q8 gauge-invariance toy model.
#| # Not a continuum construction and not a mass-gap proof.
#| def qm(a,b):
#|     s=(1 if a*b>0 else -1); x,y=abs(a),abs(b)
#|     table=((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
#|     return s*table[x-1][y-1]
#| def qi(a): return a if abs(a)==1 else -a
#| def qprod(*xs):
#|     r=1
#|     for x in xs:r=qm(r,x)
#|     return r
#| 
#| def lattice_measure(links,gauge):
#|     sites=list(itertools.product(range(2),repeat=4)); idx={x:i for i,x in enumerate(sites)}
#|     def step(i,d):
#|         a=list(sites[i]); a[d]^=1; return idx[tuple(a)]
#|     if len(links)!=16 or any(len(v)!=4 for v in links) or len(gauge)!=16 or any(type(x)!=int or not 1<=abs(x)<=4 for x in gauge+[z for row in links for z in row]): raise ValueError('bad Q8 data')
#|     v=[[qprod(gauge[i],links[i][d],qi(gauge[step(i,d)])) for d in range(4)] for i in range(16)]
#|     before=after=0; mismatches=0
#|     for i in range(16):
#|         for a,b in itertools.combinations(range(4),2):
#|             def pl(U): return qprod(U[i][a],U[step(i,a)][b],qi(U[step(i,b)][a]),qi(U[i][b]))
#|             x,y=pl(links),pl(v); mismatches+=y!=qprod(gauge[i],x,qi(gauge[i]))
#|             before+=1-(x if abs(x)==1 else 0); after+=1-(y if abs(y)==1 else 0)
#|     return {'plaquettes':96,'action_before':before,'action_after':after,'conjugacy_mismatches':mismatches}
#| 
#| def ym_sample(seed):
#|     rng=random.Random(seed); g=[-4,-3,-2,-1,1,2,3,4]; U=[[rng.choice(g) for _ in range(4)] for _ in range(16)]; G=[rng.choice(g) for _ in range(16)]
#|     return {'kind':'ym_Q8_lattice','links':U,'gauge':G,'measurement':lattice_measure(U,G)}
#| 
#| # The research ledger deliberately cannot promote a finite pass to a
#| # universal theorem. The only prize-level implication encoded here is
#| # a rigorously negative Lagarias margin => RH false, using Lagarias 2002.
#| TRACKS={
#|  'rh':('All positive integers satisfy Lagarias inequality','Prove the bound uniformly or certify a negative margin.'),
#|  'pnp':('P=NP or P!=NP in the standard bit model','Universal polynomial-time SAT algorithm or unconditional lower bound; finite SAT certificates do not suffice.'),
#|  'ns':('Global smoothness or admissible blow-up for 3D Navier-Stokes','Control high-frequency tails and prove continuation or construct valid singularity; finite energy cancellation is not enough.'),
#|  'bsd':('Algebraic rank equals order of vanishing of L(E,s) at 1','Prove analytic and algebraic rank equality for every elliptic curve over Q; local counts do not determine rank alone.'),
#|  'hodge':('Rational Hodge classes are algebraic on smooth complex projective varieties','Extend beyond the explicit product of elliptic curves and prove the general cycle-class statement.'),
#|  'ym':('Construct nontrivial 4D quantum Yang-Mills with positive mass gap','Construct a continuum theory satisfying the required axioms and prove a uniform positive physical gap; finite Q8 gauge invariance is not enough.')}
#| 
#| def verify_prize_certificate(c):
#|     try:
#|         k=c['kind']
#|         if k=='rh_lagarias_range': return verify_rh(c)
#|         if k=='sat': return verify_sat(c)
#|         if k=='ns_fourier':
#|             m=ns_measure(c['rows']); return m==c['measurement'] and m['nonlinear_energy_transfer']==0
#|         if k=='bsd_local': return verify_bsd(c)
#|         if k=='hodge_Ei_square':
#|             if c!=hodge_sample(): return False
#|             return c['invariant_dimension']==c['divisor_rank']==4 and all(sum(a*b for a,b in zip(row,v))==0 for row in c['constraint'] for v in c['divisors'])
#|         if k=='ym_Q8_lattice':
#|             m=lattice_measure(c['links'],c['gauge']); return m==c['measurement'] and m['action_before']==m['action_after'] and m['conjugacy_mismatches']==0
#|         return False
#|     except (ValueError,KeyError,TypeError,IndexError,ArithmeticError,RecursionError,AttributeError): return False
#| 
#| KINDS={'rh':'rh_lagarias_range','pnp':'sat','ns':'ns_fourier','bsd':'bsd_local','hodge':'hodge_Ei_square','ym':'ym_Q8_lattice'}
#| def track_report(track,certs):
#|     if track not in TRACKS or not certs or any(c['kind']!=KINDS[track] or not verify_prize_certificate(c) for c in certs): raise ValueError('unverified or out-of-scope evidence')
#|     status='UNRESOLVED'
#|     if track=='rh' and any(row[-1]=='VIOLATED' for c in certs for row in c['rows']): status='RH_REFUTED_VIA_LAGARIAS'
#|     return {'target':TRACKS[track][0],'remaining_obligation':TRACKS[track][1],'prize_verdict':status,'certificates':certs}
#| 
#| def run_prizes(selected='all',N=1000):
#|     todo=list(TRACKS) if selected=='all' else [selected]; out={}
#|     for t in todo:
#|         if t=='rh': cs=[rh_scan(N)]
#|         elif t=='pnp': cs=[sat_search(*pigeonhole(h)) for h in range(1,5)]+[sat_search(3,[[1,2],[-1,3],[-2,-3]])]
#|         elif t=='ns': cs=[ns_sample(s) for s in range(12)]
#|         elif t=='bsd': cs=[bsd_sample(a,b) for a,b in [(-1,0),(-1,1),(-2,0),(0,1),(2,3)]]
#|         elif t=='hodge': cs=[hodge_sample()]
#|         elif t=='ym': cs=[ym_sample(s) for s in range(12)]
#|         out[t]=track_report(t,cs)
#|     return {'version':'10.0','tracks':out}
#| 
#| def verify_ledger(d):
#|     try:
#|         return set(d)=={'version','tracks'} and d['version']=='10.0' and bool(d['tracks']) and all(r==track_report(t,r['certificates']) for t,r in d['tracks'].items())
#|     except (ValueError,KeyError,TypeError,IndexError,AttributeError): return False
#| 
#| def summarize_prizes(d):
#|     for t,r in d['tracks'].items():
#|         cs=r['certificates']; print(t, r['prize_verdict'],len(cs),'verified certificates')
#|         if t=='rh':
#|             rows=cs[0]['rows']; print('  range',len(rows),'holds',sum(x[-1]=='HOLDS' for x in rows),'violations',sum(x[-1]=='VIOLATED' for x in rows),'unresolved',sum(x[-1]=='UNRESOLVED' for x in rows)); print('  closest positive-range lower margin:',min(rows[1:],key=lambda x:x[5]) if len(rows)>1 else rows[0])
#|         if t=='pnp': print('  SAT instances:',[(c['n'],c['verdict'],c['nodes']) for c in cs])
#|         if t=='ns': print('  nontrivial nonlinear examples:',sum(c['measurement']['nonzero_nonlinear_modes']>0 for c in cs))
#|         if t=='bsd': print('  local prime point counts:',sum(len(c['rows']) for c in cs))
#|         if t=='hodge': print('  invariant dimension / divisor rank:',cs[0]['invariant_dimension'],cs[0]['divisor_rank'])
#|         if t=='ym': print('  verified plaquette conjugacies:',sum(c['measurement']['plaquettes'] for c in cs))
#| 
#| # ============================================================
#| # DOMAIN-INDEPENDENT EXACT POLYNOMIAL LEMMA ENGINE
#| # ============================================================
#| # Input expressions are prefix S-expressions with +, -, *, ^,
#| # rational literals and declared real variables. Certificates establish
#| # polynomial identities or global nonnegativity as sums of squares.
#| def poly_expr(text,variables):
#|     if type(variables)!=list or len(set(variables))!=len(variables) or not all(ident(x) and not x.isdigit() for x in variables): raise ValueError('invalid variables')
#|     z=(0,)*len(variables)
#|     def add(a,b):
#|         r=dict(a)
#|         for k,v in b.items(): r[k]=r.get(k,F(0))+v
#|         return {k:v for k,v in r.items() if v}
#|     def mul(a,b):
#|         r={}
#|         for k,x in a.items():
#|             for l,y in b.items():
#|                 t=tuple(i+j for i,j in zip(k,l)); r[t]=r.get(t,F(0))+x*y
#|         return {k:v for k,v in r.items() if v}
#|     def go(f):
#|         if isinstance(f,str):
#|             if f in variables: return {tuple(int(i==variables.index(f)) for i in range(len(z))):F(1)}
#|             v=F(f); return {z:v} if v else {}
#|         op,*a=f
#|         if op=='+' and a:
#|             r={}
#|             for x in a:r=add(r,go(x))
#|             return r
#|         if op=='-' and len(a) in (1,2): return add(go(a[0]) if len(a)==2 else {},{k:-v for k,v in go(a[-1]).items()})
#|         if op=='*' and a:
#|             r={z:F(1)}
#|             for x in a:r=mul(r,go(x))
#|             return r
#|         if op=='^' and len(a)==2 and isinstance(a[1],str) and a[1].isdigit() and int(a[1])<=32:
#|             r={z:F(1)}; b=go(a[0])
#|             for _ in range(int(a[1])):r=mul(r,b)
#|             return r
#|         raise ValueError('unsupported polynomial expression')
#|     return go(parse(text))
#| 
#| def poly_value(p,point):
#|     from math import prod
#|     return sum((c*prod(x**k for x,k in zip(point,m)) for m,c in p.items()),F(0))
#| 
#| def verify_algebra(c):
#|     try:
#|         v=c['variables']; relation=c['relation']; p=poly_expr(c['expression'],v); mode=c['mode']
#|         if mode=='identity': return relation=='=' and not p
#|         if mode=='counterexample':
#|             a=list(map(F,c['point'])); y=poly_value(p,a)
#|             return len(a)==len(v) and ((relation=='=' and y!=0) or (relation=='>=' and y<0))
#|         if mode=='sos' and relation=='>=':
#|             rhs={}
#|             for weight,square in c['squares']:
#|                 w=F(weight)
#|                 if w<0:return False
#|                 t=poly_expr('(* '+str(w)+' (^ '+square+' 2))',v)
#|                 for k,a in t.items(): rhs[k]=rhs.get(k,F(0))+a
#|             return p=={k:a for k,a in rhs.items() if a}
#|         return False
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError):return False
#| 
#| def algebra_solve(p):
#|     v=p['variables']; rel=p['relation']; expr=p['expression']; t=poly_expr(expr,v)
#|     if rel not in ('=','>='):raise ValueError('relation must be = or >= (expression compared to 0)')
#|     base={'variables':v,'relation':rel,'expression':expr}
#|     def result(c):
#|         if not verify_algebra(c):raise ValueError('algebra certificate rejected')
#|         return {'verdict':'DISPROVED' if c['mode']=='counterexample' else 'PROVED','certificate':c}
#|     if rel=='=' and not t:return result({**base,'mode':'identity'})
#|     # Challenge the conjecture by exact rational points.
#|     points=[0,1,-1,2,-2,F(1,2),F(-1,2)]
#|     for a in itertools.islice(itertools.product(points,repeat=len(v)),20000):
#|         y=poly_value(t,a)
#|         if (rel=='=' and y!=0) or (rel=='>=' and y<0):return result({**base,'mode':'counterexample','point':[str(x) for x in a]})
#|     if rel=='>=':
#|         squares=p.get('squares')
#|         if squares is None and all(c>=0 and all(k%2==0 for k in m) for m,c in t.items()):
#|             squares=[]
#|             for m,c in t.items():
#|                 factors=[f'(^ {x} {k//2})' for x,k in zip(v,m) if k]
#|                 squares.append([str(c),'(* '+ ' '.join(factors)+')' if factors else '1'])
#|         if squares is not None:
#|             c={**base,'mode':'sos','squares':squares}
#|             if verify_algebra(c):return result(c)
#|     return {'verdict':'UNRESOLVED','certificate':None}
#| 
#| def algebra_demo():
#|     p=[
#|       {'name':'Lagrange identity','variables':['x','y','z','w'],'relation':'=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (+ (^ (+ (* x z) (* y w)) 2) (^ (- (* x w) (* y z)) 2)))'},
#|       {'name':'Cauchy-Schwarz 2D','variables':['x','y','z','w'],'relation':'>=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (^ (+ (* x z) (* y w)) 2))','squares':[['1','(- (* x w) (* y z))']]},
#|       {'name':'Lagarias route logarithm derivative numerator','variables':['x'],'relation':'>=','expression':'(- (^ (+ x 1) 2) (* 4 x))','squares':[['1','(- x 1)']]},
#|       {'name':'false universal inequality','variables':['x','y'],'relation':'>=','expression':'(- (^ x 2) (^ y 2))'},
#|       {'name':'automatic monomial SOS','variables':['x','y'],'relation':'>=','expression':'(+ (^ x 4) (* 2 (^ x 2) (^ y 2)) (^ y 4))'}]
#|     return [{'name':x['name'],**algebra_solve(x)} for x in p]
#| 
#| 
#| # Inherited exact spectral and centered-arithmetic kernels.
#| import json
#| from fractions import Fraction as F
#| from functools import lru_cache
#| 
#| 
#| def Q(x):
#|     if type(x) not in (int, str, F):
#|         raise ValueError('Use integers or exact rational strings')
#|     return F(x)
#| 
#| 
#| def state(atoms, densities):
#|     A = [tuple(map(Q, z)) for z in atoms]
#|     D = [tuple(map(Q, z)) for z in densities]
#|     if any(x < 0 for x, w in A) or any(l < 0 or l >= r for l,r,d in D):
#|         raise ValueError('Invalid support')
#|     return A,D
#| 
#| 
#| def hinge(x):
#|     return max(F(0), x)
#| 
#| 
#| def potential(A,D,a):
#|     return (sum(w*hinge(x-a) for x,w in A) +
#|             sum(d*(hinge(r-a)**2-hinge(l-a)**2)/2 for l,r,d in D))
#| 
#| 
#| def knots(A,D):
#|     return sorted({F(0)} | {x for x,w in A} | {x for l,r,d in D for x in (l,r)})
#| 
#| 
#| def cone_certificate(atoms,densities):
#|     A,D = state(atoms,densities)
#|     K = knots(A,D)
#|     points = set(K)
#|     for l,r in zip(K,K[1:]):
#|         m=(l+r)/2
#|         # derivative at m and constant second derivative on (l,r)
#|         slope=-sum(w for x,w in A if x>m)
#|         slope-=sum(d*(hinge(v-m)-hinge(u-m)) for u,v,d in D)
#|         curv=sum(d for u,v,d in D if u<m<v)
#|         if curv>0:
#|             t=m-slope/curv
#|             if l<t<r: points.add(t)
#|     value,a=min((potential(A,D,t),t) for t in points)
#|     return dict(atoms=[[str(x),str(w)] for x,w in A],
#|                 densities=[[str(x) for x in z] for z in D],
#|                 minimum=str(value), witness=str(a),
#|                 verdict='PROVED' if value>=0 else 'DISPROVED')
#| 
#| 
#| def verify_cone(c):
#|     # Alternative reconstruction via three samples per quadratic interval.
#|     try:
#|         A,D=state(c['atoms'],c['densities']); K=knots(A,D)
#|         values=[potential(A,D,x) for x in K]
#|         for l,r in zip(K,K[1:]):
#|             u,v,w=[potential(A,D,x) for x in (l,(l+r)/2,r)]
#|             b2=2*(u+w-2*v); b1=w-u-b2
#|             if b2>0 and 0 < -b1/(2*b2) < 1:
#|                 values.append(u-b1*b1/(4*b2))
#|         mn=min(values); x=Q(c['witness'])
#|         return (x>=0 and potential(A,D,x)==mn==Q(c['minimum']) and
#|                 c['verdict']==('PROVED' if mn>=0 else 'DISPROVED'))
#|     except (ValueError,TypeError,KeyError,ZeroDivisionError):
#|         return False
#| 
#| 
#| def propose_repairs(atoms,densities):
#|     A,D=state(atoms,densities); R=knots(A,D)[-1]+1
#|     return [cone_certificate(A+[(R,c)],D) for c in map(F,['0','1/16','1/8','1/4','1/2','1'])]
#| 
#| 
#| GRID=10**24
#| 
#| 
#| def outward(lo,hi):
#|     return F((lo*GRID).__floor__(),GRID), F((hi*GRID).__ceil__(),GRID)
#| 
#| 
#| def log_unit(x):
#|     z=(x-1)/(x+1); n=28
#|     s=2*sum(z**(2*k+1)/F(2*k+1) for k in range(n))
#|     return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))
#| 
#| 
#| @lru_cache(None)
#| def log_integer(n):
#|     if type(n)!=int or n<1: raise ValueError('positive integer required')
#|     k=n.bit_length()-1
#|     l,u=log_unit(F(n,2**k)); a,b=log_unit(F(2))
#|     return outward(l+k*a,u+k*b)
#| 
#| 
#| @lru_cache(None)
#| def gamma_bounds():
#|     n=1024; h=sum(F(1,k) for k in range(1,n+1)); l,u=log_integer(n)
#|     return outward(h-u-F(1,n),h-l)
#| 
#| 
#| def prime_powers(N):
#|     is_prime=[True]*(N+1); out=[0]*(N+1)
#|     for p in range(2,N+1):
#|         if is_prime[p]:
#|             for k in range(p*p,N+1,p): is_prime[k]=False
#|             k=p
#|             while k<=N: out[k]=p; k*=p
#|     return out
#| 
#| 
#| def centered_bounds(N):
#|     # G(x)=sum Lambda(n)*(x/n-1)_+ - x log x + (1+gamma)*x.
#|     pp=prime_powers(N); gl,gu=gamma_bounds()
#|     rl=ru=sl=su=F(0); bounds=[]
#|     for n in range(1,N+1):
#|         rl,ru=outward(rl+sl,ru+su)
#|         l,u=log_integer(n)
#|         bounds.append(outward(rl-n*u+n*(1+gl),ru-n*l+n*(1+gu)))
#|         if pp[n]:
#|             l,u=log_integer(pp[n]); sl,su=outward(sl+l/n,su+u/n)
#|     return bounds
#| 
#| 
#| def arithmetic_certificate(N,c):
#|     c=Q(c)
#|     if type(N)!=int or N<2 or c<0: raise ValueError('N>=2, c>=0 required')
#|     B=centered_bounds(N); certified=0; unknown=[]; refuted=[]
#|     for n,(l,u) in enumerate(B,1):
#|         if (l>0 and l*l>c*c*n) or (u<0 and u*u>c*c*n): refuted.append(n)
#|     for n in range(1,N):
#|         # G is concave between integers: G''=-1/x.
#|         # Its upper deviation from the chord is at most 1/(8n).
#|         # Concavity of sqrt extends endpoint bounds to the whole interval.
#|         ok=True
#|         for k in (n,n+1):
#|             l,u=B[k-1]; v=max(F(0),-l,u+F(1,8*n))
#|             ok=ok and v*v<=c*c*k
#|         if ok: certified+=1
#|         else: unknown.append(n)
#|     verdict=('DISPROVED' if refuted else 'PROVED_ON_INTERVAL' if not unknown else 'UNRESOLVED')
#|     return dict(N=N,c=str(c),domain=[1,N],verdict=verdict,
#|                 intervals_certified=certified,unresolved=unknown,counterexamples=refuted,
#|                 global_RH='UNRESOLVED')
#| 
#| 
#| def spectral_demo(N=256):
#|     cones=propose_repairs([(2,-1)],[(0,2,2)])
#|     cones.append(cone_certificate([(1,1),(2,-2),(3,1)],[]))
#|     arithmetic=[arithmetic_certificate(N,c) for c in ['1/2','1','2','3']]
#|     return dict(cones=cones,arithmetic=arithmetic)
#| 
#| 
#| def spectral_verify(d):
#|     try:
#|         return (bool(d['cones']) and bool(d['arithmetic']) and
#|                 all(verify_cone(c) for c in d['cones']) and
#|                 all(c==arithmetic_certificate(c['N'],c['c']) for c in d['arithmetic']))
#|     except (TypeError,ValueError,KeyError,ZeroDivisionError): return False
#| 
#| 
#| 
#| # ============================================================
#| # NATIVE REAL ANALYSIS: exact polynomial arithmetic and Sturm witnesses.
#| # Coefficients are ascending. The empty tuple is the zero polynomial.
#| # The trusted rule: a nonzero real polynomial is nonnegative on a
#| # connected open interval iff its sign is positive somewhere and it has
#| # no interior real roots of odd multiplicity. Continuity handles endpoints.
#| # ============================================================
#| from math import comb, factorial
#| import hashlib
#| from collections import Counter
#| 
#| 
#| def pt(a):
#|     a=list(map(Q,a))
#|     while a and not a[-1]: a.pop()
#|     return tuple(a)
#| 
#| 
#| def pa(a,b):
#|     return pt((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
#|               for i in range(max(len(a),len(b))))
#| 
#| 
#| def ps(a,c): return pt(x*c for x in a)
#| 
#| 
#| def pm(a,b):
#|     if not a or not b: return ()
#|     out=[F(0)]*(len(a)+len(b)-1)
#|     for i,x in enumerate(a):
#|         for j,y in enumerate(b): out[i+j]+=x*y
#|     return pt(out)
#| 
#| 
#| def pw(a,n):
#|     r=(F(1),)
#|     for _ in range(n): r=pm(r,a)
#|     return r
#| 
#| 
#| def pd(a): return pt(i*a[i] for i in range(1,len(a)))
#| 
#| 
#| def pe(a,x):
#|     r=F(0)
#|     for c in reversed(a): r=r*x+c
#|     return r
#| 
#| 
#| def pdiv(a,b):
#|     if not b: raise ZeroDivisionError('zero polynomial')
#|     q=[F(0)]*max(0,len(a)-len(b)+1)
#|     while a and len(a)>=len(b):
#|         k=len(a)-len(b); t=a[-1]/b[-1]; q[k]=t
#|         a=pa(a,(F(0),)*k+ps(b,-t))
#|     return pt(q),a
#| 
#| 
#| def pexact(a,b):
#|     q,r=pdiv(a,b)
#|     if r: raise ValueError('nonexact polynomial quotient')
#|     return q
#| 
#| 
#| def pgcd(a,b):
#|     while b: a,b=b,pdiv(a,b)[1]
#|     return ps(a,1/a[-1]) if a else ()
#| 
#| 
#| def pcompose(a,b):
#|     r=()
#|     for c in reversed(a): r=pa(pm(r,b),(c,))
#|     return r
#| 
#| 
#| def parity_factor(p):
#|     # Yun square-free decomposition: p = c * s^2 * o, with o square-free.
#|     c=p[-1]; f=ps(p,1/c); g=pgcd(f,pd(f)); w=pexact(f,g)
#|     s=o=(F(1),); i=1
#|     while len(w)>1:
#|         y=pgcd(w,g); z=pexact(w,y)
#|         s=pm(s,pw(z,i//2))
#|         if i%2: o=pm(o,z)
#|         w=y; g=pexact(g,y); i+=1
#|     return c,s,o
#| 
#| 
#| def sturm(p):
#|     if len(p)<2: return [p] if p else []
#|     seq=[p,pd(p)]
#|     while True:
#|         r=ps(pdiv(seq[-2],seq[-1])[1],-1)
#|         if not r: return seq
#|         # Positive rescaling preserves the sign sequence.
#|         seq.append(ps(r,1/abs(r[-1])))
#| 
#| 
#| def sign(x): return (x>0)-(x<0)
#| 
#| 
#| def variations(seq,at):
#|     if at in ('+inf','-inf'):
#|         signs=[sign(p[-1])*(-1 if at=='-inf' and (len(p)-1)%2 else 1)
#|                for p in seq]
#|     else: signs=[sign(pe(p,at)) for p in seq]
#|     signs=[s for s in signs if s]
#|     return sum(a!=b for a,b in zip(signs,signs[1:]))
#| 
#| 
#| def plist(p): return [str(x) for x in p]
#| 
#| 
#| def domain_transform(p,domain):
#|     if domain=={'kind':'real'}: return p,'real',lambda x:x
#|     if type(domain)!=dict: raise ValueError('invalid domain')
#|     if set(domain)=={'kind','lower'} and domain['kind']=='ray':
#|         a=Q(domain['lower']); return pcompose(p,(a,F(1))),'ray',lambda x:a+x
#|     if set(domain)=={'kind','lower','upper'} and domain['kind']=='interval':
#|         a,b=Q(domain['lower']),Q(domain['upper'])
#|         if a>=b: raise ValueError('interval must have positive length')
#|         d=max(0,len(p)-1); r=()
#|         for i,c in enumerate(p):
#|             r=pa(r,ps(pm(pw((a,b),i),pw((F(1),F(1)),d-i)),c))
#|         return r,'ray',lambda t:(a+b*t)/(1+t)
#|     raise ValueError('domain must be real, ray or interval')
#| 
#| 
#| def in_domain(x,d):
#|     return (d['kind']=='real' or d['kind']=='ray' and x>=Q(d['lower'])
#|             or d['kind']=='interval' and Q(d['lower'])<=x<=Q(d['upper']))
#| 
#| 
#| def root_signature(o,kind):
#|     # Strip zero roots at the finite boundary; they do not change signs
#|     # inside the positive ray. Sturm counts roots strictly inside it.
#|     if kind=='ray':
#|         while len(o)>1 and o[0]==0: o=o[1:]
#|     seq=sturm(o)
#|     return [variations(seq,'-inf' if kind=='real' else F(0)),
#|             variations(seq,'+inf')]
#| 
#| 
#| def root_bound(p):
#|     return F(2)+max((abs(x/p[-1]) for x in p[:-1]),default=F(0))
#| 
#| 
#| def negative_witness(p,o,kind,budget=512):
#|     # Rational counterexample construction. No floating-point search.
#|     B=root_bound(p); lo=-B if kind=='real' else F(0); hi=B
#|     if kind=='ray':
#|         if pe(p,lo)<0: return lo
#|         q=p
#|         while len(q)>1 and not q[0]: q=q[1:]
#|         lo=1/root_bound(tuple(reversed(q)))
#|     if pe(p,lo)<0: return lo
#|     if pe(p,hi)<0: return hi
#|     seq=sturm(o)
#|     if variations(seq,lo)==variations(seq,hi): return None
#|     for _ in range(budget):
#|         # A nonroot in the middle third. A degree-d polynomial cannot
#|         # vanish at d+1 distinct points; endpoints stay off the roots.
#|         d=len(p)
#|         t=next(lo+(hi-lo)*F(d+i,3*d) for i in range(d)
#|                if pe(p,lo+(hi-lo)*F(d+i,3*d))!=0)
#|         if pe(p,t)<0: return t
#|         if variations(seq,t)>variations(seq,hi): lo=t
#|         else: hi=t
#|     return None
#| 
#| 
#| def real_certificate(coefficients,domain):
#|     p=pt(coefficients); f,kind,back=domain_transform(p,domain)
#|     base={'coefficients':plist(p),'domain':domain}
#|     if not f: return {**base,'mode':'zero'}
#|     c,s,o=parity_factor(f); v=root_signature(o,kind)
#|     if c>0 and v[0]==v[1]:
#|         return {**base,'mode':'nonnegative','scale':str(c),'square':plist(s),
#|                 'odd':plist(o),'variations':v}
#|     t=negative_witness(f,o,kind)
#|     if t is not None:
#|         x=back(t)
#|         if pe(p,x)<0: return {**base,'mode':'negative','point':str(x)}
#|     return None
#| 
#| 
#| def verify_real(c):
#|     try:
#|         p=pt(c['coefficients']); d=c['domain']; f,k,_=domain_transform(p,d)
#|         if c['mode']=='negative':
#|             x=Q(c['point']); return in_domain(x,d) and pe(p,x)<0
#|         if c['mode']=='zero': return not f
#|         if c['mode']!='nonnegative': return False
#|         a=Q(c['scale']); s,o=pt(c['square']),pt(c['odd'])
#|         if a<=0 or not s or not o or s[-1]!=1 or o[-1]!=1: return False
#|         if ps(pm(pm(s,s),o),a)!=f or pgcd(o,pd(o))!=(F(1),): return False
#|         v=root_signature(o,k)
#|         return c['variations']==v and v[0]==v[1]
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| # ============================================================
#| # NATIVE FUNCTIONAL ANALYSIS: rational quadratic-form certificates.
#| # Completing squares supplies a Gram decomposition or exact negative
#| # direction. A positive semidefinite form is nonnegative for every real
#| # vector, not merely for vectors used in the search.
#| # ============================================================
#| 
#| def matrix_q(rows):
#|     if type(rows)!=list or not rows: raise ValueError('nonempty matrix required')
#|     A=[list(map(Q,r)) for r in rows]; n=len(A)
#|     if any(len(r)!=n for r in A) or any(A[i][j]!=A[j][i] for i in range(n) for j in range(n)):
#|         raise ValueError('symmetric square matrix required')
#|     return A
#| 
#| 
#| def form(A,x):
#|     return sum((a*x[i]*x[j] for i,r in enumerate(A) for j,a in enumerate(r)),F(0))
#| 
#| 
#| def psd_certificate(rows):
#|     A=matrix_q(rows); R=[r[:] for r in A]; n=len(A); active=set(range(n)); terms=[]
#|     base={'matrix':[plist(r) for r in A]}
#|     while active:
#|         neg=next((i for i in sorted(active) if R[i][i]<0),None)
#|         pivot=next((i for i in sorted(active) if R[i][i]>0),None)
#|         if neg is not None or pivot is None:
#|             x=[F(0)]*n
#|             if neg is not None: x[neg]=1
#|             else:
#|                 ij=next(((i,j) for i in sorted(active) for j in sorted(active) if i<j and R[i][j]),None)
#|                 if ij is None: break
#|                 i,j=ij; x[i]=1; x[j]=-sign(R[i][j])
#|             for p,w,v in reversed(terms):
#|                 x[p]=-sum(v[j]*x[j] for j in range(n) if j!=p)
#|             return {**base,'mode':'negative','point':plist(x)}
#|         p=pivot; w=R[p][p]; v=[R[p][j]/w for j in range(n)]
#|         R=[[R[i][j]-w*v[i]*v[j] for j in range(n)] for i in range(n)]
#|         terms.append((p,w,v)); active.remove(p)
#|     return {**base,'mode':'psd','terms':[[str(w),plist(v)] for p,w,v in terms]}
#| 
#| 
#| def verify_psd(c):
#|     try:
#|         A=matrix_q(c['matrix']); n=len(A)
#|         if c['mode']=='negative':
#|             x=list(map(Q,c['point'])); return len(x)==n and form(A,x)<0
#|         if c['mode']!='psd': return False
#|         terms=[(Q(w),list(map(Q,v))) for w,v in c['terms']]
#|         return (all(w>0 and len(v)==n for w,v in terms) and
#|                 all(A[i][j]==sum(w*v[i]*v[j] for w,v in terms)
#|                     for i in range(n) for j in range(n)))
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| 
#| def quadratic_matrix(variables,expression):
#|     p=poly_expr(expression,variables); n=len(variables)+1
#|     A=[[F(0)]*n for _ in range(n)]
#|     for m,c in p.items():
#|         ix=[i+1 for i,k in enumerate(m) for _ in range(k)]
#|         if len(ix)>2: raise ValueError('quadratic degree exceeded')
#|         i,j=([0]*(2-len(ix))+ix)
#|         if i==j: A[i][j]+=c
#|         else: A[i][j]+=c/2; A[j][i]+=c/2
#|     return A
#| 
#| 
#| def quadratic_certificate(v,e):
#|     A=quadratic_matrix(v,e); c=psd_certificate([plist(r) for r in A])
#|     if c['mode']=='negative':
#|         x=list(map(Q,c['point']))
#|         if not x[0]:
#|             # By continuity the negative homogeneous direction can be
#|             # perturbed to a vector whose first coordinate is nonzero.
#|             for k in range(1,1025):
#|                 x[0]=F(1,2**k)
#|                 if form(A,x)<0: break
#|             else: return None
#|         return {'variables':v,'expression':e,'mode':'negative','point':plist([z/x[0] for z in x[1:]])}
#|     return {'variables':v,'expression':e,'mode':'nonnegative','gram':c}
#| 
#| 
#| def verify_quadratic(c):
#|     try:
#|         v,e=c['variables'],c['expression']; A=quadratic_matrix(v,e)
#|         if c['mode']=='negative':
#|             x=list(map(Q,c['point'])); return len(x)==len(v) and poly_value(poly_expr(e,v),x)<0
#|         g=c['gram']
#|         return c['mode']=='nonnegative' and g['mode']=='psd' and matrix_q(g['matrix'])==A and verify_psd(g)
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| # ============================================================
#| # JONES SPECTRAL ORDER: infinite-support exponential density family.
#| # B(q)=sum c_k exp(-k q), k positive integers.
#| # S(a)=sum c_k exp(-k a)/k^2. Set y=exp(-a) in (0,1].
#| # The exact polynomial theorem replaces infinitely many thresholds.
#| # ============================================================
#| 
#| def exp_poly(rows):
#|     d={}
#|     for k,c in rows:
#|         if type(k)!=int or not 1<=k<=128: raise ValueError('integer decay 1..128 required')
#|         d[k]=d.get(k,F(0))+Q(c)/k**2
#|     return pt(d.get(i,F(0)) for i in range(max(d,default=0)+1))
#| 
#| 
#| def exp_certificate(rows):
#|     p=exp_poly(rows); c=real_certificate(plist(p),{'kind':'interval','lower':'0','upper':'1'})
#|     if c is None: return None
#|     return {'density':[[k,str(Q(w))] for k,w in rows],'polynomial':c}
#| 
#| 
#| def verify_exp(c):
#|     try:
#|         p=exp_poly(c['density']); r=c['polynomial']
#|         return (pt(r['coefficients'])==p and r['domain']=={'kind':'interval','lower':'0','upper':'1'}
#|                 and verify_real(r) and (r['mode']!='negative' or Q(r['point'])>0))
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| 
#| def optimal_atom_repair(atoms,location):
#|     # For atomic states, the ratio -S(a)/(R-a) is fractional linear
#|     # between knots, hence its maximum occurs at a knot. At R beyond
#|     # the support, one atom of precisely this mass is a global repair.
#|     A,D=state(atoms,[]); R=Q(location); K=knots(A,D)
#|     if R<=K[-1]: raise ValueError('repair atom must be beyond support')
#|     w,a=max([(F(0),F(0))]+[(-potential(A,D,x)/(R-x),x) for x in K])
#|     cert=cone_certificate(A+[(R,w)],[])
#|     return {'atoms':[[str(x),str(y)] for x,y in A],'location':str(R),
#|             'mass':str(w),'witness':str(a),'repaired':cert}
#| 
#| 
#| def verify_atom_repair(c):
#|     try:
#|         A,D=state(c['atoms'],[]); R,w,a=map(Q,[c['location'],c['mass'],c['witness']]); r=c['repaired']
#|         return (R>knots(A,D)[-1] and w>=0 and 0<=a<R and
#|                 (w==0 or potential(A,D,a)+w*(R-a)==0) and
#|                 state(r['atoms'],r['densities'])==(A+[(R,w)],[]) and
#|                 r['verdict']=='PROVED' and verify_cone(r))
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| 
#| def mixed_repair(atoms,densities,location,steps=16):
#|     # Safe upper/lower bracket on the optimal mass for mixed density.
#|     A,D=state(atoms,densities); R=Q(location); K=knots(A,D)
#|     if R<=K[-1] or type(steps)!=int or not 0<=steps<=100: raise ValueError('bad repair parameters')
#|     raw=cone_certificate(A,D); m=Q(raw['minimum'])
#|     hi=max(F(0),-m/(R-K[-1])); lo=F(0); bad=None
#|     good=cone_certificate(A+[(R,hi)],D)
#|     for _ in range(steps):
#|         mid=(lo+hi)/2; test=cone_certificate(A+[(R,mid)],D)
#|         if test['verdict']=='PROVED': hi=mid; good=test
#|         else: lo=mid; bad=test
#|     return {'atoms':[[str(x),str(w)] for x,w in A],
#|             'densities':[plist(z) for z in D],'location':str(R),
#|             'lower':str(lo),'upper':str(hi),'lower_refutation':bad,'upper_proof':good}
#| 
#| 
#| def verify_mixed_repair(c):
#|     try:
#|         A,D=state(c['atoms'],c['densities']); R,lo,hi=map(Q,[c['location'],c['lower'],c['upper']])
#|         def bound(r,w,v):
#|             return (state(r['atoms'],r['densities'])==(A+[(R,w)],D) and r['verdict']==v and verify_cone(r))
#|         return (R>knots(A,D)[-1] and 0<=lo<=hi and bound(c['upper_proof'],hi,'PROVED')
#|                 and (lo==0 and c['lower_refutation'] is None or bound(c['lower_refutation'],lo,'DISPROVED')))
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| def exp_repair_polynomial(rows,k):
#|     p=exp_poly(rows)
#|     if type(k)!=int or not 1<=k<=128 or any(p[:k]):
#|         raise ValueError('repair decay must not exceed the slowest nonzero decay')
#|     return p[k:] if len(p)>k else ()
#| 
#| 
#| def exponential_repair(rows,k,steps=20):
#|     # Adding w*exp(-kq) changes the stop-loss polynomial by w*y^k/k^2.
#|     # Divide by y^k (positive for every finite threshold). The optimal
#|     # w is k^2 max(0,-min_{0<=y<=1} P(y)/y^k). The endpoint y=0
#|     # denotes a limit; a strict negative there persists for nearby y>0.
#|     q=exp_repair_polynomial(rows,k)
#|     if type(steps)!=int or not 0<=steps<=100: raise ValueError('bad repair budget')
#|     lo,y=max([(F(0),F(0))]+[(-k*k*pe(q,t),t) for t in (F(0),F(1))])
#|     hi=k*k*sum((-x for x in q if x<0),F(0)); hi=max(hi,lo)
#|     domain={'kind':'interval','lower':'0','upper':'1'}
#|     def prove(w): return real_certificate(plist(pa(q,(w/(k*k),))),domain)
#|     trial=prove(lo)
#|     if trial is None: return None
#|     if trial['mode']!='negative': hi=lo; upper=trial
#|     else:
#|         upper=prove(hi)
#|         if upper is None or upper['mode']=='negative': raise RuntimeError('safe repair rejected')
#|         for _ in range(steps):
#|             if lo==hi: break
#|             mid=(lo+hi)/2; c=prove(mid)
#|             if c is None: break
#|             if c['mode']!='negative': hi=mid; upper=c
#|             else:
#|                 t=Q(c['point']); w=-k*k*pe(q,t)
#|                 if w>lo: lo=w; y=t
#|     return {'density':[[a,str(Q(b))] for a,b in rows],'decay':k,
#|             'lower':str(lo),'upper':str(hi),'witness_y':str(y),'upper_proof':upper}
#| 
#| 
#| def verify_exponential_repair(c):
#|     try:
#|         k=c['decay']; q=exp_repair_polynomial(c['density'],k)
#|         lo,hi,y=map(Q,[c['lower'],c['upper'],c['witness_y']]); p=c['upper_proof']
#|         return (0<=lo<=hi and 0<=y<=1 and (lo==0 or lo==-k*k*pe(q,y))
#|                 and p['domain']=={'kind':'interval','lower':'0','upper':'1'}
#|                 and pt(p['coefficients'])==pa(q,(hi/(k*k),))
#|                 and p['mode']!='negative' and verify_real(p))
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| 
#| # ============================================================
#| # CONVEX DUALITY AND COERCIVITY: pairing with normalized observables.
#| # phi(0)=phi'(0)=0; phi''>=k>=0; S>=0 implies
#| # integral phi dB >= k integral S = (k/2) integral q^2 dB.
#| # For the supported state families the moments are exact rational numbers.
#| # ============================================================
#| 
#| def moment(spec,n):
#|     if spec['kind']=='compact':
#|         A,D=state(spec['atoms'],spec['densities'])
#|         return sum((w*x**n for x,w in A),F(0))+sum((d*(r**(n+1)-l**(n+1))/(n+1) for l,r,d in D),F(0))
#|     if spec['kind']=='exponential':
#|         exp_poly(spec['density'])
#|         return sum((Q(w)*F(factorial(n),k**(n+1)) for k,w in spec['density']),F(0))
#|     raise ValueError('unknown spectral state')
#| 
#| 
#| def dual_certificate(spec,phi,k):
#|     p=pt(phi); k=Q(k)
#|     if k<0 or pe(p,F(0)) or pe(pd(p),F(0)): raise ValueError('normalized convex observable required')
#|     d=real_certificate(plist(pa(pd(pd(p)),(-k,))),{'kind':'ray','lower':'0'})
#|     s=cone_certificate(spec['atoms'],spec['densities']) if spec['kind']=='compact' else exp_certificate(spec['density'])
#|     if d is None or d['mode']=='negative' or s is None: return None
#|     if spec['kind']=='compact' and s['verdict']!='PROVED' or spec['kind']=='exponential' and s['polynomial']['mode']=='negative': return None
#|     val=sum((w*moment(spec,i) for i,w in enumerate(p)),F(0)); bound=k*moment(spec,2)/2
#|     return {'state':spec,'phi':plist(p),'curvature_floor':str(k),'curvature':d,
#|             'cone':s,'pairing':str(val),'lower_bound':str(bound)}
#| 
#| 
#| def verify_dual(c):
#|     try:
#|         p=pt(c['phi']); k=Q(c['curvature_floor']); d=c['curvature']; s=c['cone']; spec=c['state']
#|         if k<0 or pe(p,F(0)) or pe(pd(p),F(0)): return False
#|         if (d['mode']=='negative' or d['domain']!={'kind':'ray','lower':'0'} or
#|             pt(d['coefficients'])!=pa(pd(pd(p)),(-k,)) or not verify_real(d)): return False
#|         if spec['kind']=='compact':
#|             if s['verdict']!='PROVED' or state(s['atoms'],s['densities'])!=state(spec['atoms'],spec['densities']) or not verify_cone(s): return False
#|         elif spec['kind']=='exponential':
#|             if s['polynomial']['mode']=='negative' or exp_poly(s['density'])!=exp_poly(spec['density']) or not verify_exp(s): return False
#|         else: return False
#|         val=sum((w*moment(spec,i) for i,w in enumerate(p)),F(0)); bound=k*moment(spec,2)/2
#|         return Q(c['pairing'])==val and Q(c['lower_bound'])==bound and val>=bound>=0
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| # ============================================================
#| # NATIVE INDUCTION: polynomial sequence identities over all natural n.
#| # Certifies F(0)=0 and F(n+1)-F(n)=0 exactly as polynomials.
#| # The induction rule applies to the specific arithmetic statement.
#| # ============================================================
#| 
#| def induction_certificate(coefficients):
#|     p=pt(coefficients); delta=pa(pcompose(p,(F(1),F(1))),ps(p,-1))
#|     if pe(p,F(0))==0 and not delta:
#|         return {'coefficients':plist(p),'mode':'induction','base':'0','difference':[]}
#|     for n in range(len(p)+1):
#|         if pe(p,F(n))!=0: return {'coefficients':plist(p),'mode':'counterexample','n':n}
#|     return None
#| 
#| 
#| def verify_induction(c):
#|     try:
#|         p=pt(c['coefficients'])
#|         if c['mode']=='counterexample': return type(c['n'])==int and c['n']>=0 and pe(p,F(c['n']))!=0
#|         return (c['mode']=='induction' and Q(c['base'])==pe(p,F(0))==0 and
#|                 pt(c['difference'])==pa(pcompose(p,(F(1),F(1))),ps(p,-1))==())
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| # More useful induction: certify closed form for an accumulated sequence
#| # sum_{k=0}^{n-1} g(k) = F(n) with F(0)=0 and F(n+1)-F(n)=g(n).
#| def sum_certificate(term,closed_form):
#|     g,p=pt(term),pt(closed_form); diff=pa(pcompose(p,(F(1),F(1))),ps(p,-1)); base={'term':plist(g),'closed_form':plist(p)}
#|     if pe(p,F(0))==0 and diff==g: return {**base,'mode':'induction','difference':plist(diff)}
#|     acc=F(0)
#|     for n in range(max(len(p),len(g)+1)+2):
#|         if acc!=pe(p,F(n)): return {**base,'mode':'counterexample','n':n}
#|         acc+=pe(g,F(n))
#|     return None
#| 
#| 
#| def verify_sum(c):
#|     try:
#|         g,p=pt(c['term']),pt(c['closed_form'])
#|         if c['mode']=='counterexample':
#|             n=c['n']; return type(n)==int and 0<=n<=100000 and sum(pe(g,F(k)) for k in range(n))!=pe(p,F(n))
#|         return c['mode']=='induction' and pe(p,F(0))==0 and pt(c['difference'])==pa(pcompose(p,(F(1),F(1))),ps(p,-1))==g
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| 
#| def discover_sum(term):
#|     # Exact triangular elimination of the finite-difference operator.
#|     g=pt(term); r=g; p=()
#|     while r:
#|         d=len(r); z=(F(0),)*d+(r[-1]/d,)
#|         p=pa(p,z); r=pa(r,ps(pa(pcompose(z,(F(1),F(1))),ps(z,-1)),-1))
#|     return sum_certificate(plist(g),plist(p))
#| 
#| # ============================================================
#| # CENTERED ARITHMETIC: rigorous finite continuous interval search.
#| # Sharpen the Euler constant enclosure with a convergent telescoping
#| # bound: 1/(2(n+1)) <= H_n-log n-gamma <= 1/(2n).
#| # Indeed d_k=log(1+1/k)-1/(k+1)=integral_0^1 (1-t)/((k+t)(k+1)) dt,
#| # bounded between 1/(2(k+1)^2) and 1/(2k(k+1)); sum and integral compare.
#| # ============================================================
#| @lru_cache(None)
#| def gamma_bounds():
#|     n=1024; h=sum(F(1,k) for k in range(1,n+1)); l,u=log_integer(n)
#|     return outward(h-u-F(1,2*n),h-l-F(1,2*(n+1)))
#| 
#| 
#| @lru_cache(maxsize=4)
#| def centered_bounds_cached(N): return centered_bounds(N)
#| 
#| 
#| def arithmetic_certificate(N,c):
#|     c=Q(c)
#|     if type(N)!=int or not 2<=N<=100000 or c<0: raise ValueError('2<=N<=100000 and c>=0 required')
#|     B=centered_bounds_cached(N); certified=0; unknown=[]; refuted=[]
#|     for n,(l,u) in enumerate(B,1):
#|         if (l>0 and l*l>c*c*n) or (u<0 and u*u>c*c*n): refuted.append(n)
#|     for n in range(1,N):
#|         if n==1:
#|             # On [1,2], the ramp term is identically zero and
#|             # G(x)/sqrt(x)=sqrt(x)*(1+gamma-log x) is positive and
#|             # decreasing: its derivative is (gamma-1-log x)/(2 sqrt x).
#|             # The certified gamma and log(2) bounds establish these signs.
#|             gl,gu=gamma_bounds(); _,log2hi=log_integer(2)
#|             if gl>=0 and gu<1 and log2hi<1+gl and 1+gu<=c:
#|                 certified+=1; continue
#|         ok=True
#|         for k in (n,n+1):
#|             l,u=B[k-1]; v=max(F(0),-l,u+F(1,8*n)); ok=ok and v*v<=c*c*k
#|         if ok: certified+=1
#|         else: unknown.append(n)
#|     return {'N':N,'c':str(c),'domain':[1,N],'verdict':'DISPROVED' if refuted else 'PROVED_ON_INTERVAL' if not unknown else 'UNRESOLVED',
#|             'intervals_certified':certified,'unresolved':unknown,'counterexamples':refuted,'global_RH':'UNRESOLVED'}
#| 
#| 
#| def centered_discovery(N,steps=12):
#|     # Two separate searches: a lower bound requires a verified counterexample;
#|     # an upper bound requires a continuous-interval proof. UNKNOWN is not a
#|     # refutation. Brackets need not converge to zero width due to enclosures.
#|     if type(steps)!=int or not 0<=steps<=64: raise ValueError('bad step count')
#|     lo=F(0); hi=F(1); low=arithmetic_certificate(N,lo); high=arithmetic_certificate(N,hi)
#|     while high['verdict']!='PROVED_ON_INTERVAL':
#|         hi*=2; high=arithmetic_certificate(N,hi)
#|     a,b=lo,hi
#|     for _ in range(steps):
#|         mid=(a+b)/2; c=arithmetic_certificate(N,mid)
#|         if c['verdict']=='DISPROVED': lo=mid; low=c; a=mid
#|         else: b=mid
#|     a,b=lo,hi
#|     for _ in range(steps):
#|         mid=(a+b)/2; c=arithmetic_certificate(N,mid)
#|         if c['verdict']=='PROVED_ON_INTERVAL': hi=mid; high=c; b=mid
#|         else: a=mid
#|     return {'N':N,'lower':str(lo),'upper':str(hi),'refutation':low,'proof':high,'global_RH':'UNRESOLVED'}
#| 
#| 
#| def verify_centered(c):
#|     try:
#|         N=c['N']; lo,hi=Q(c['lower']),Q(c['upper']); a,b=c['refutation'],c['proof']
#|         return (0<=lo<hi and c['global_RH']=='UNRESOLVED' and a==arithmetic_certificate(N,lo)
#|                 and b==arithmetic_certificate(N,hi) and a['verdict']=='DISPROVED' and b['verdict']=='PROVED_ON_INTERVAL')
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| def centered_extremum(N):
#|     # On [1,2], |G(x)|/sqrt(x) decreases from 1+gamma. On [2,N]
#|     # a verified 3/2 bound is strictly below 1+gamma. This gives an
#|     # exact symbolic supremum, not merely a grid maximum or decimal.
#|     a=arithmetic_certificate(N,'3/2'); gl,gu=gamma_bounds(); _,lu=log_integer(2)
#|     if gl>F(1,2) and gu<1 and lu<1+gl and set(a['unresolved'])<={1}:
#|         return {'N':N,'maximum':'1+EulerGamma','attained_at':'1',
#|                 'gamma_interval':[str(gl),str(gu)],'remaining_bound':a,
#|                 'global_RH':'UNRESOLVED'}
#|     return None
#| 
#| 
#| def verify_centered_extremum(c):
#|     try:
#|         gl,gu=gamma_bounds(); _,lu=log_integer(2); a=c['remaining_bound']
#|         return (c['maximum']=='1+EulerGamma' and c['attained_at']=='1' and
#|                 c['gamma_interval']==[str(gl),str(gu)] and c['global_RH']=='UNRESOLVED' and
#|                 gl>F(1,2) and gu<1 and lu<1+gl and
#|                 a==arithmetic_certificate(c['N'],'3/2') and set(a['unresolved'])<={1})
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| 
#| # ============================================================
#| # REAL CALCULUS, OPERATOR INEQUALITIES, AND ALGEBRAIC GEOMETRY.
#| # These are native theorem rules with explicit, limited domains.
#| # ============================================================
#| def calculus_poly(job):
#|     p=pt(job['coefficients']); mode=job['property']; d=job['domain']
#|     if mode=='monotone': return [pd(p)]
#|     if mode=='convex': return [pd(pd(p))]
#|     if mode=='strong_convex':
#|         k=Q(job['constant'])
#|         if k<0: raise ValueError('negative curvature floor')
#|         return [pa(pd(pd(p)),(-k,))]
#|     if mode=='lipschitz':
#|         k=Q(job['constant'])
#|         if k<0: raise ValueError('negative Lipschitz constant')
#|         return [pa((k,),pd(p)),pa((k,),ps(pd(p),-1))]
#|     raise ValueError('unsupported calculus property')
#| 
#| 
#| def calculus_certificate(job):
#|     polys=calculus_poly(job); cs=[]
#|     for p in polys:
#|         c=real_certificate(plist(p),job['domain'])
#|         if c is None: return None
#|         cs.append(c)
#|     return {'checks':cs}
#| 
#| 
#| def verify_calculus(job,c):
#|     try:
#|         polys=calculus_poly(job); cs=c['checks']
#|         return len(cs)==len(polys) and all(pt(r['coefficients'])==p and r['domain']==job['domain'] and verify_real(r) for p,r in zip(polys,cs))
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| 
#| def rect(rows):
#|     if type(rows)!=list or not rows or not rows[0]: raise ValueError('nonempty rectangular matrix required')
#|     A=[list(map(Q,r)) for r in rows]
#|     if any(len(r)!=len(A[0]) for r in A): raise ValueError('ragged matrix')
#|     return A
#| 
#| 
#| def operator_matrix(job):
#|     A=rect(job['matrix']); k=Q(job['constant']); n=len(A[0]); mode=job['property']
#|     if k<0 or mode not in ('upper_norm','lower_norm'): raise ValueError('invalid operator bound')
#|     s=1 if mode=='upper_norm' else -1
#|     return [[s*(k*k*int(i==j)-sum(r[i]*r[j] for r in A)) for j in range(n)] for i in range(n)]
#| 
#| 
#| def hermitian_matrix(job):
#|     # Entries are [real, imaginary] rational pairs. Realification maps
#|     # z*Hz to [Re z, Im z]^T [[Re H,-Im H],[Im H,Re H]] [Re z, Im z].
#|     H=job['matrix']; n=len(H)
#|     if not n or any(len(r)!=n for r in H): raise ValueError('square matrix required')
#|     R=[[Q(z[0]) for z in r] for r in H]; I=[[Q(z[1]) for z in r] for r in H]
#|     if any(len(z)!=2 for r in H for z in r) or any(R[i][j]!=R[j][i] or I[i][j]!=-I[j][i] for i in range(n) for j in range(n)):
#|         raise ValueError('Hermitian matrix required')
#|     return [R[i]+[-x for x in I[i]] for i in range(n)]+[I[i]+R[i] for i in range(n)]
#| 
#| 
#| def poly_add_dict(a,b):
#|     c=dict(a)
#|     for m,x in b.items(): c[m]=c.get(m,F(0))+x
#|     return {m:x for m,x in c.items() if x}
#| 
#| 
#| def poly_mul_dict(a,b):
#|     c={}
#|     for m,x in a.items():
#|         for n,y in b.items():
#|             k=tuple(i+j for i,j in zip(m,n)); c[k]=c.get(k,F(0))+x*y
#|     return {m:x for m,x in c.items() if x}
#| 
#| 
#| def rational_linear_solve(A,b,n):
#|     # Solve a rectangular rational system by Gauss-Jordan elimination.
#|     M=[list(r)+[x] for r,x in zip(A,b)]; p=[]; k=0
#|     for j in range(n):
#|         i=next((i for i in range(k,len(M)) if M[i][j]),None)
#|         if i is None: continue
#|         M[k],M[i]=M[i],M[k]; t=M[k][j]; M[k]=[x/t for x in M[k]]
#|         for i in range(len(M)):
#|             if i==k or not M[i][j]: continue
#|             t=M[i][j]; M[i]=[x-t*y for x,y in zip(M[i],M[k])]
#|         p.append(j); k+=1
#|         if k==len(M): break
#|     if any(not any(r[:-1]) and r[-1] for r in M): return None
#|     x=[F(0)]*n
#|     for i,j in enumerate(p): x[j]=M[i][-1]
#|     return x
#| 
#| 
#| def monomials(n,d):
#|     if n==0:
#|         yield (); return
#|     for i in range(d+1):
#|         for tail in monomials(n-1,d-i): yield (i,)+tail
#| 
#| 
#| def monomial_text(m,v):
#|     terms=[f'(^ {x} {k})' for x,k in zip(v,m) if k]
#|     return '(* '+' '.join(terms)+')' if terms else '1'
#| 
#| 
#| def ideal_certificate(job):
#|     # A polynomial identity target=sum multiplier_i * generator_i proves
#|     # target vanishes on the common zero locus over any Q-algebra.
#|     v=job['variables']; target=poly_expr(job['target'],v); gs=[poly_expr(t,v) for t in job['generators']]
#|     d=job.get('degree',2)
#|     if type(d)!=int or not 0<=d<=8 or len(v)>8 or len(gs)>32: raise ValueError('ideal search budget exceeded')
#|     if not gs: raise ValueError('nonempty generator list required')
#|     if comb(len(v)+d,d)*len(gs)>600: return None
#|     ms=list(monomials(len(v),d)); cols=[poly_mul_dict(g,{m:F(1)}) for g in gs for m in ms]
#|     keys=sorted(set(target).union(*(set(c) for c in cols)))
#|     if len(keys)*len(cols)>200000: return None
#|     x=rational_linear_solve([[c.get(k,F(0)) for c in cols] for k in keys],[target.get(k,F(0)) for k in keys],len(cols))
#|     if x is None: return None
#|     multipliers=[]
#|     for i in range(len(gs)):
#|         terms=[f'(* {w} {monomial_text(m,v)})' for m,w in zip(ms,x[i*len(ms):(i+1)*len(ms)]) if w]
#|         multipliers.append('(+ '+' '.join(terms)+')' if terms else '0')
#|     return {'multipliers':multipliers}
#| 
#| 
#| def verify_ideal(job,c):
#|     try:
#|         v=job['variables']; gs=job['generators']; ms=c['multipliers']; out={}
#|         if not gs or len(gs)!=len(ms): return False
#|         for g,m in zip(gs,ms): out=poly_add_dict(out,poly_mul_dict(poly_expr(g,v),poly_expr(m,v)))
#|         return out==poly_expr(job['target'],v)
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False
#| 
#| # ============================================================
#| # PROOF LEDGER: exact claim binding, separate evidence replay,
#| # deterministic SHA-256 identifiers, and explicit scope.
#| # A hash is an integrity identifier, not a proof or signature.
#| # ============================================================
#| SCOPES={
#|  'real':'Univariate rational polynomial on the specified real domain.',
#|  'psd':'Quadratic form on every real vector of the specified dimension.',
#|  'quadratic':'Quadratic polynomial on all real assignments.',
#|  'cone':'Every real threshold a>=0 for the supplied compact signed state.',
#|  'exponential':'Every real threshold a>=0 for the supplied exponentially decaying signed density.',
#|  'exponential_repair':'Certified optimal mass or bracket for a slow exponential repair of the supplied state.',
#|  'atomic_repair':'Optimal nonnegative mass at the fixed location for the supplied atomic state.',
#|  'mixed_repair':'Certified bracket for optimal mass at the fixed location for the supplied mixed state.',
#|  'dual':'Normalized polynomial observable and curvature floor for the supplied spectral state.',
#|  'centered_extremum':'Exact symbolic supremum of |G(x)|/sqrt(x) on the continuous interval [1,N].',
#|  'centered':'Continuous arithmetic interval [1,N]; no unbounded conclusion.',
#|  'sum':'All nonnegative integer n for the specified polynomial sum.',
#|  'discover_sum':'All nonnegative integer n for the specified polynomial summand.',
#|  'calculus':'Specified polynomial property on the specified real domain.',
#|  'operator':'Norm inequality for every vector of the specified finite-dimensional real space.',
#|  'hermitian':'Nonnegativity for every complex vector of the specified finite dimension.',
#|  'ideal':'Target vanishes on the common zero locus of the supplied polynomial equations.',
#|  'logic':'Classical first-order consequence of exactly the supplied axioms.',
#|  'repair':'Inclusion-minimal repair within the specified candidate language, with finite consistency witness.',
#|  'algebra':'Specified polynomial identity or inequality over real assignments.',
#|  'sat':'Satisfiability of the specified finite Boolean instance.',
#|  'millennium':'Scoped research certificates; no promotion to a global prize solution.'}
#| 
#| 
#| def digest(value):
#|     return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
#| 
#| 
#| def evidence_verdict(j,c):
#|     k=j['kind']
#|     if k=='real':
#|         if pt(c['coefficients'])==pt(j['coefficients']) and c['domain']==j['domain'] and verify_real(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
#|     elif k=='psd':
#|         if matrix_q(c['matrix'])==matrix_q(j['matrix']) and verify_psd(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
#|     elif k=='quadratic':
#|         if c['variables']==j['variables'] and c['expression']==j['expression'] and verify_quadratic(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
#|     elif k=='cone':
#|         if state(c['atoms'],c['densities'])==state(j['atoms'],j['densities']) and verify_cone(c): return c['verdict']
#|     elif k=='exponential':
#|         if exp_poly(c['density'])==exp_poly(j['density']) and verify_exp(c): return 'DISPROVED' if c['polynomial']['mode']=='negative' else 'PROVED'
#|     elif k=='exponential_repair':
#|         if exp_poly(c['density'])==exp_poly(j['density']) and c['decay']==j['decay'] and verify_exponential_repair(c): return 'CERTIFIED_OPTIMAL_REPAIR' if Q(c['lower'])==Q(c['upper']) else 'CERTIFIED_REPAIR_BRACKET'
#|     elif k=='atomic_repair':
#|         if state(c['atoms'],[])==state(j['atoms'],[]) and Q(c['location'])==Q(j['location']) and verify_atom_repair(c): return 'CERTIFIED_OPTIMAL_REPAIR'
#|     elif k=='mixed_repair':
#|         if state(c['atoms'],c['densities'])==state(j['atoms'],j['densities']) and Q(c['location'])==Q(j['location']) and verify_mixed_repair(c): return 'CERTIFIED_REPAIR_BRACKET'
#|     elif k=='dual':
#|         if c['state']==j['state'] and pt(c['phi'])==pt(j['phi']) and Q(c['curvature_floor'])==Q(j['curvature_floor']) and verify_dual(c): return 'PROVED'
#|     elif k=='centered_extremum':
#|         if c['N']==j['N'] and verify_centered_extremum(c): return 'PROVED_ON_INTERVAL'
#|     elif k=='centered':
#|         if c['N']==j['N'] and verify_centered(c): return 'CERTIFIED_INTERVAL_BRACKET'
#|     elif k in ('sum','discover_sum'):
#|         if pt(c['term'])==pt(j['term']) and (k=='discover_sum' or pt(c['closed_form'])==pt(j['closed_form'])) and verify_sum(c):
#|             if k=='discover_sum' and c['mode']!='induction': return None
#|             return 'PROVED' if c['mode']=='induction' else 'DISPROVED'
#|     elif k=='calculus':
#|         if verify_calculus(j,c):
#|             # Negative derivative witnesses at an endpoint imply a negative
#|             # derivative nearby in the interval, hence a property failure.
#|             return 'DISPROVED' if any(r['mode']=='negative' for r in c['checks']) else 'PROVED'
#|     elif k in ('operator','hermitian'):
#|         A=operator_matrix(j) if k=='operator' else hermitian_matrix(j)
#|         if matrix_q(c['matrix'])==A and verify_psd(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
#|     elif k=='ideal':
#|         if verify_ideal(j,c): return 'PROVED'
#|     elif k=='logic':
#|         if check(c,j['axioms'],j['goal']): return 'PROVED' if c['kind']=='tableau' else 'DISPROVED'
#|     elif k=='repair':
#|         candidates=j.get('candidates',repair_candidates(j['axioms'],j['goal']))
#|         candidates=[x for x in candidates if x not in j['axioms'] and parse(x)!=parse(j['goal'])]
#|         if c and all(set(r['additions'])<=set(candidates) and len(r['additions'])<=j.get('max_additions',2) and verify_repair(j['axioms'],j['goal'],r) for r in c): return 'CERTIFIED_REPAIR'
#|     elif k=='algebra':
#|         if all(c[x]==j[x] for x in ('variables','expression','relation')) and verify_algebra(c): return 'DISPROVED' if c['mode']=='counterexample' else 'PROVED'
#|     elif k=='sat':
#|         if c['n']==j['n'] and c['clauses']==j['clauses'] and verify_sat(c): return c['verdict']
#|     elif k=='millennium':
#|         if verify_ledger(c) and set(c['tracks'])==(set(TRACKS) if j['track']=='all' else {j['track']}) and ('rh' not in c['tracks'] or all(x['limit']==j.get('N',1000) for x in c['tracks']['rh']['certificates'])):
#|             return 'SCOPED_RESEARCH'
#|     return None
#| 
#| 
#| def solve_job(j):
#|     k=j['kind']; c=None
#|     if k not in SCOPES: raise ValueError('unknown job kind')
#|     if k=='real': c=real_certificate(j['coefficients'],j['domain'])
#|     elif k=='psd': c=psd_certificate(j['matrix'])
#|     elif k=='quadratic': c=quadratic_certificate(j['variables'],j['expression'])
#|     elif k=='cone': c=cone_certificate(j['atoms'],j['densities'])
#|     elif k=='exponential': c=exp_certificate(j['density'])
#|     elif k=='exponential_repair': c=exponential_repair(j['density'],j['decay'],j.get('steps',20))
#|     elif k=='atomic_repair': c=optimal_atom_repair(j['atoms'],j['location'])
#|     elif k=='mixed_repair': c=mixed_repair(j['atoms'],j['densities'],j['location'],j.get('steps',16))
#|     elif k=='dual': c=dual_certificate(j['state'],j['phi'],j['curvature_floor'])
#|     elif k=='centered_extremum': c=centered_extremum(j['N'])
#|     elif k=='centered': c=centered_discovery(j['N'],j.get('steps',12))
#|     elif k=='sum': c=sum_certificate(j['term'],j['closed_form'])
#|     elif k=='discover_sum': c=discover_sum(j['term'])
#|     elif k=='calculus': c=calculus_certificate(j)
#|     elif k in ('operator','hermitian'): c=psd_certificate([plist(r) for r in (operator_matrix(j) if k=='operator' else hermitian_matrix(j))])
#|     elif k=='ideal': c=ideal_certificate(j)
#|     elif k=='logic': c=solve(j['axioms'],j['goal'],**j.get('budget',{}))['certificate']
#|     elif k=='repair': c=repair(j['axioms'],j['goal'],j.get('candidates'),j.get('max_additions',2),**j.get('budget',{}))['repairs'] or None
#|     elif k=='algebra': c=algebra_solve(j)['certificate']
#|     elif k=='sat':
#|         n,cl=j['n'],j['clauses']
#|         if type(n)!=int or n<1 or any(type(l)!=int or not 1<=abs(l)<=n for a in cl for l in a): raise ValueError('invalid SAT job')
#|         r=sat_search(n,cl,j.get('budget',100000)); c=r if r['verdict']!='UNRESOLVED' else None
#|     elif k=='millennium': c=run_prizes(j['track'],j.get('N',1000))
#|     v='UNRESOLVED' if c is None else evidence_verdict(j,c)
#|     if v is None: raise RuntimeError('native verifier rejected generated evidence')
#|     r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[k],'verdict':v,'evidence':c}
#|     return {**r,'sha256':digest(r)}
#| 
#| 
#| def verify_report(r,expected=None):
#|     try:
#|         if set(r)!={'schema','claim','scope','verdict','evidence','sha256'} or r['schema']!='agent-gi11-v1': return False
#|         if expected is not None and r['claim']!=expected: return False
#|         if digest({k:v for k,v in r.items() if k!='sha256'})!=r['sha256']: return False
#|         j=r['claim']; c=r['evidence']
#|         if r['scope']!=SCOPES[j['kind']]: return False
#|         if c is None: return r['verdict']=='UNRESOLVED'
#|         return evidence_verdict(j,c)==r['verdict'] and r['verdict'] is not None
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError,RecursionError): return False
#| 
#| # A compositional proof DAG. Each leaf is a verified native real-polynomial
#| # certificate. The only inference rules are nonnegative addition, product,
#| # and scaling. Every derived polynomial is reconstructed from its parents.
#| def verify_dag(d):
#|     try:
#|         if set(d)!={'schema','nodes','conclusion'} or d['schema']!='agent-gi11-real-dag-v1': return False
#|         proved={}
#|         for node in d['nodes']:
#|             i=node['id']; body={k:v for k,v in node.items() if k!='id'}
#|             if i!=digest(body) or i in proved: return False
#|             p=pt(node['coefficients']); dom=node['domain']; rule=node['rule']; domain_transform(p,dom)
#|             if rule=='leaf':
#|                 c=node['certificate']
#|                 if c['mode']=='negative' or not verify_real(c) or pt(c['coefficients'])!=p or c['domain']!=dom: return False
#|             elif rule in ('add','multiply','scale'):
#|                 parents=[proved[x] for x in node['parents']]
#|                 if any(d!=dom for _,d in parents): return False
#|                 if rule=='scale':
#|                     a=Q(node['scalar'])
#|                     if len(parents)!=1 or a<0 or ps(parents[0][0],a)!=p: return False
#|                 else:
#|                     if len(parents)!=2: return False
#|                     f=pa if rule=='add' else pm
#|                     if f(parents[0][0],parents[1][0])!=p: return False
#|             else: return False
#|             proved[i]=(p,dom)
#|         return bool(proved) and d['conclusion'] in proved
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError,RecursionError): return False
#| 
#| 
#| def dag_demo():
#|     dom={'kind':'real'}; nodes=[]
#|     def add_node(body):
#|         i=digest(body); nodes.append({'id':i,**body}); return i
#|     p=pt([1,-2,1]); q=pt([1,0,1]); r=pm(p,q)
#|     ids=[add_node({'rule':'leaf','coefficients':plist(x),'domain':dom,'certificate':real_certificate(plist(x),dom)}) for x in (p,q)]
#|     i=add_node({'rule':'multiply','coefficients':plist(r),'domain':dom,'parents':ids})
#|     return {'schema':'agent-gi11-real-dag-v1','nodes':nodes,'conclusion':i}
#| 
#| # ============================================================
#| # PRACTITIONER LAB: proposal, adversarial testing, verification.
#| # ============================================================
#| REAL={'kind':'real'}
#| RAY={'kind':'ray','lower':'0'}
#| UNIT={'kind':'interval','lower':'0','upper':'1'}
#| 
#| 
#| def example_jobs(N=1000):
#|     # The exponential example B=e^-q-8e^-2q+9e^-3q has
#|     # S(a)=e^-a(1-e^-a)^2, globally nonnegative despite signed density.
#|     E={'kind':'exponential','density':[[1,'1'],[2,'-8'],[3,'9']]}
#|     return [
#|       ('real_repeated_irrational_roots',{'kind':'real','coefficients':['4','0','-4','0','1'],'domain':REAL}),
#|       ('real_negative_between_roots',{'kind':'real','coefficients':['2','0','-3','0','1'],'domain':REAL}),
#|       ('real_halfline_odd_degree',{'kind':'real','coefficients':['0','1','-2','1'],'domain':RAY}),
#|       ('real_interval_nonnegative',{'kind':'real','coefficients':['0','1','-1'],'domain':UNIT}),
#|       ('real_interval_false',{'kind':'real','coefficients':['1/9','-1','1'],'domain':UNIT}),
#|       ('quadratic_auto_sos',{'kind':'quadratic','variables':['x','y'],'expression':'(+ (^ (- x y) 2) (^ (+ x 1) 2))'}),
#|       ('quadratic_false',{'kind':'quadratic','variables':['x','y'],'expression':'(+ (* x y) 1)'}),
#|       ('psd_singular',{'kind':'psd','matrix':[[1,2,3],[2,4,6],[3,6,9]]}),
#|       ('psd_indefinite',{'kind':'psd','matrix':[[2,1,0],[1,0,1],[0,1,0]]}),
#|       ('compact_signed_cone',{'kind':'cone','atoms':[[1,1],[2,-2],[3,1]],'densities':[]}),
#|       ('compact_failed_cone',{'kind':'cone','atoms':[[2,-1]],'densities':[[0,2,2]]}),
#|       ('exponential_cone',E),
#|       ('exponential_false',{'kind':'exponential','density':[[1,1],[2,-12],[3,9]]}),
#|       ('optimal_exponential_repair',{'kind':'exponential_repair','density':[[1,1],[2,-12],[3,9]],'decay':1}),
#|       ('optimal_atomic_repair',{'kind':'atomic_repair','atoms':[[1,1],[2,-2]],'location':'3'}),
#|       ('mixed_repair',{'kind':'mixed_repair','atoms':[[2,-1]],'densities':[[0,2,2]],'location':'3','steps':20}),
#|       ('dual_coercivity',{'kind':'dual','state':E,'phi':['0','0','1','0','1'],'curvature_floor':'2'}),
#|       ('centered_arithmetic',{'kind':'centered','N':N,'steps':12}),
#|       ('centered_exact_extremum',{'kind':'centered_extremum','N':N}),
#|       ('discover_sum_cubes',{'kind':'discover_sum','term':[0,0,0,1]}),
#|       ('sum_false',{'kind':'sum','term':[0,1],'closed_form':[0,0,1]}),
#|       ('strong_convexity',{'kind':'calculus','coefficients':[0,0,1,0,1],'property':'strong_convex','constant':'2','domain':REAL}),
#|       ('lipschitz_bound',{'kind':'calculus','coefficients':[0,0,1],'property':'lipschitz','constant':'2','domain':UNIT}),
#|       ('lipschitz_false',{'kind':'calculus','coefficients':[0,0,1],'property':'lipschitz','constant':'1','domain':UNIT}),
#|       ('operator_contraction',{'kind':'operator','matrix':[['3/5','4/5'],['-4/5','3/5']],'property':'upper_norm','constant':'1'}),
#|       ('operator_gap',{'kind':'operator','matrix':[[2,0],[0,3]],'property':'lower_norm','constant':'2'}),
#|       ('operator_false',{'kind':'operator','matrix':[[1,0],[0,3]],'property':'upper_norm','constant':'2'}),
#|       ('hermitian_positive',{'kind':'hermitian','matrix':[[[1,0],[0,1]],[[0,-1],[1,0]]]}),
#|       ('ideal_elimination',{'kind':'ideal','variables':['x','y'],'generators':['(- y (^ x 2))','(- (^ y 2) 1)'],'target':'(- (^ x 4) 1)','degree':2}),
#|       ('logic_injective',{'kind':'logic','axioms':['(forall ?x (= (f (f ?x)) ?x))'],'goal':'(forall ?x (forall ?y (implies (= (f ?x) (f ?y)) (= ?x ?y))))'}),
#|       ('logic_countermodel',{'kind':'logic','axioms':['(forall ?x (= (f (f ?x)) ?x))'],'goal':'(forall ?x (= (f ?x) ?x))'}),
#|       ('logic_repair',{'kind':'repair','axioms':['P'],'goal':'Q','candidates':['(implies P Q)'],'max_additions':1}),
#|       ('algebra_cauchy',{'kind':'algebra','variables':['x','y','z','w'],'relation':'>=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (^ (+ (* x z) (* y w)) 2))','squares':[['1','(- (* x w) (* y z))']]}),
#|       ('sat_unsat',{'kind':'sat','n':2,'clauses':[[1],[-1,2],[-2]]}),
#|       ('unresolved_ideal',{'kind':'ideal','variables':['x'],'generators':['(^ x 2)'],'target':'x','degree':2}),
#|       ('unresolved_logic',{'kind':'logic','axioms':['(forall ?y (exists ?x (= (f ?x) ?y)))'],'goal':'(forall ?x (forall ?y (implies (= (f ?x) (f ?y)) (= ?x ?y))))','budget':{'max_weight':2,'steps':150,'max_size':2,'max_models':100}}),
#|     ]
#| 
#| 
#| def proposal_lab(N=1000):
#|     # Propose a family of curvature and concentration hypotheses, then
#|     # attempt exact proofs or counterexamples. No statistical promotion.
#|     jobs=[]
#|     for c in range(-4,5):
#|         jobs.append((f'exponential_middle_{c}',{'kind':'exponential','density':[[1,1],[2,4*c],[3,9]]}))
#|     for c in range(0,7):
#|         jobs.append((f'quartic_curvature_{c}',{'kind':'calculus','coefficients':[0,0,2,0,1],'property':'strong_convex','constant':str(c),'domain':REAL}))
#|     jobs += [(f'centered_bound_{N}',{'kind':'centered','N':N,'steps':12})]
#|     return jobs
#| 
#| 
#| def run_jobs(jobs):
#|     out={}
#|     for name,j in jobs:
#|         r=solve_job(j)
#|         if not verify_report(r,j): raise RuntimeError('report replay failed: '+name)
#|         out[name]=r
#|     return out
#| 
#| 
#| def rehash(r):
#|     return {**r,'sha256':digest({k:v for k,v in r.items() if k!='sha256'})}
#| 
#| 
#| def selftest(N=1000,random_trials=120):
#|     import copy
#|     reports=run_jobs(example_jobs(N)); proposals=run_jobs(proposal_lab(N)); dag=dag_demo()
#|     if not verify_dag(dag): raise RuntimeError('proof DAG rejected')
#|     expected={
#|       'real_repeated_irrational_roots':'PROVED','real_negative_between_roots':'DISPROVED',
#|       'real_halfline_odd_degree':'PROVED','real_interval_nonnegative':'PROVED','real_interval_false':'DISPROVED',
#|       'quadratic_auto_sos':'PROVED','quadratic_false':'DISPROVED','psd_singular':'PROVED','psd_indefinite':'DISPROVED',
#|       'compact_signed_cone':'PROVED','compact_failed_cone':'DISPROVED','exponential_cone':'PROVED','exponential_false':'DISPROVED',
#|       'optimal_exponential_repair':'CERTIFIED_OPTIMAL_REPAIR','optimal_atomic_repair':'CERTIFIED_OPTIMAL_REPAIR','mixed_repair':'CERTIFIED_REPAIR_BRACKET','dual_coercivity':'PROVED',
#|       'centered_arithmetic':'CERTIFIED_INTERVAL_BRACKET','centered_exact_extremum':'PROVED_ON_INTERVAL','discover_sum_cubes':'PROVED','sum_false':'DISPROVED',
#|       'strong_convexity':'PROVED','lipschitz_bound':'PROVED','lipschitz_false':'DISPROVED','operator_contraction':'PROVED',
#|       'operator_gap':'PROVED','operator_false':'DISPROVED','hermitian_positive':'PROVED','ideal_elimination':'PROVED',
#|       'logic_injective':'PROVED','logic_countermodel':'DISPROVED','logic_repair':'CERTIFIED_REPAIR','algebra_cauchy':'PROVED','sat_unsat':'UNSAT',
#|       'unresolved_ideal':'UNRESOLVED','unresolved_logic':'UNRESOLVED'}
#|     assert {k:r['verdict'] for k,r in reports.items()}==expected
#|     rng=random.Random(1100); tests=Counter()
#|     # Construct polynomials with a known exact sign on R from products.
#|     # Square factors can have repeated irrational or rational roots.
#|     for i in range(random_trials):
#|         s=(F(1),); o=(F(1),)
#|         for _ in range(rng.randint(1,4)):
#|             a=rng.randint(-4,4); b=rng.randint(1,5)
#|             t=pt([a*a+b,2*a,1]); o=pm(o,t)
#|             s=pm(s,pt([rng.randint(-4,4),1]))
#|         p=pm(pm(s,s),o)
#|         if i%2: p=pm(p,pt([-rng.randint(1,4),1]))
#|         c=real_certificate(plist(p),REAL)
#|         assert c and verify_real(c) and (c['mode']=='negative')==bool(i%2)
#|         tests['known_polynomial_sign']+=1
#|         # Random symmetric matrices with guaranteed sign or constructed
#|         # negative eigen-direction, verified by exact decompositions.
#|         d=rng.randint(2,5); X=[[rng.randint(-3,3) for _ in range(d)] for _ in range(d)]
#|         A=[[sum(r[j]*r[k] for r in X) for k in range(d)] for j in range(d)]
#|         if i%2: A[0][0]=-1
#|         c=psd_certificate(A)
#|         assert verify_psd(c) and (c['mode']=='negative')==bool(i%2)
#|         tests['known_matrix_sign']+=1
#|         A=[[rng.randint(0,5),rng.randint(-4,4)] for _ in range(5)]
#|         D=[[0,3,rng.randint(-2,2)],[1,4,rng.randint(-2,2)]]
#|         c=cone_certificate(A,D); assert verify_cone(c)
#|         bad=copy.deepcopy(c); bad['minimum']=str(Q(c['minimum'])+1); assert not verify_cone(bad)
#|         tests['compact_crosscheck']+=1; tests['compact_corruption_rejected']+=1
#|         g=[rng.randint(-6,6) for _ in range(rng.randint(1,6))]
#|         c=discover_sum(g); assert c and c['mode']=='induction' and verify_sum(c)
#|         for n in range(8): assert pe(pt(c['closed_form']),F(n))==sum(pe(pt(g),F(k)) for k in range(n))
#|         tests['summation_crosscheck']+=1
#|     # Attack claim binding even after recalculating the hash.
#|     for name,r in reports.items():
#|         b=copy.deepcopy(r); b['scope']='UNIVERSAL ALL MATHEMATICS'; b=rehash(b)
#|         assert not verify_report(b); tests['scope_attack_rejected']+=1
#|         b=copy.deepcopy(r); b['verdict']='PROVED' if r['verdict']!='PROVED' else 'DISPROVED'; b=rehash(b)
#|         assert not verify_report(b); tests['verdict_attack_rejected']+=1
#|         b=copy.deepcopy(r); b['claim']['untrusted_change']=True; b=rehash(b)
#|         assert not verify_report(b,r['claim']); tests['expected_claim_attack_rejected']+=1
#|     # Mutate mathematically essential certificate fields and recompute hash.
#|     attacks=[('real_repeated_irrational_roots',lambda e:e['square'].__setitem__(0,'999')),
#|       ('real_negative_between_roots',lambda e:e.__setitem__('point','99')),
#|       ('psd_singular',lambda e:e['terms'][0].__setitem__(0,'-1')),
#|       ('exponential_cone',lambda e:e['density'][0].__setitem__(1,'-1')),
#|       ('optimal_exponential_repair',lambda e:e.__setitem__('upper','0')),
#|       ('optimal_atomic_repair',lambda e:e.__setitem__('mass','0')),
#|       ('mixed_repair',lambda e:e.__setitem__('upper','0')),
#|       ('dual_coercivity',lambda e:e.__setitem__('pairing','-1')),
#|       ('discover_sum_cubes',lambda e:e['closed_form'].__setitem__(0,'1')),
#|       ('centered_arithmetic',lambda e:e.__setitem__('global_RH','PROVED')),
#|       ('centered_exact_extremum',lambda e:e.__setitem__('N',e['N']+1)),
#|       ('ideal_elimination',lambda e:e['multipliers'].__setitem__(0,'0')),
#|       ('logic_injective',lambda e:e['evidence'].__setitem__(0,{'close':True})),
#|       ('logic_repair',lambda e:e[0].__setitem__('deletions',[])),
#|       ('sat_unsat',lambda e:e['proof'].__setitem__('var',0))]
#|     for name,f in attacks:
#|         b=copy.deepcopy(reports[name]); f(b['evidence']); b=rehash(b); assert not verify_report(b); tests['semantic_attack_rejected']+=1
#|     b=copy.deepcopy(dag); b['nodes'][-1]['coefficients']=['-1']; b['nodes'][-1]['id']=digest({k:v for k,v in b['nodes'][-1].items() if k!='id'}); b['conclusion']=b['nodes'][-1]['id']; assert not verify_dag(b); tests['dag_attack_rejected']+=1
#|     # The six historical adapters remain operational. Do not infer prizes.
#|     prizes=run_prizes('all',min(N,1000)); assert verify_ledger(prizes)
#|     for t,row in prizes['tracks'].items():
#|         b=copy.deepcopy(prizes); b['tracks'][t]['prize_verdict']='PROVED'; assert not verify_ledger(b); tests['false_prize_promotion_rejected']+=1
#|     tests['prize_certificates_replayed']=sum(len(r['certificates']) for r in prizes['tracks'].values())
#|     return {'summary':{'version':'11.0','example_verdicts':dict(Counter(r['verdict'] for r in reports.values())),
#|             'proposal_verdicts':dict(Counter(r['verdict'] for r in proposals.values())),
#|             'stress_tests':dict(tests),'dag_verified':True,'prize_statuses':{t:r['prize_verdict'] for t,r in prizes['tracks'].items()}},
#|             'reports':reports,'proposals':proposals,'dag':dag,'prizes':prizes}
#| 
#| 
#| def main():
#|     p=argparse.ArgumentParser(description='Agent GI v13 native mathematical discovery and certification kernel')
#|     g=p.add_mutually_exclusive_group()
#|     g.add_argument('--demo',action='store_true'); g.add_argument('--selftest',action='store_true')
#|     g.add_argument('--job'); g.add_argument('--verify'); g.add_argument('--verify-run'); g.add_argument('--verify-dag'); g.add_argument('--proposal-lab',action='store_true')
#|     g.add_argument('--prize',choices=['all',*TRACKS]); g.add_argument('--library',action='store_true'); g.add_argument('--write-examples')
#|     g.add_argument('--logic'); g.add_argument('--repair'); g.add_argument('--algebra'); g.add_argument('--sat'); g.add_argument('--propose')
#|     g.add_argument('--verify-prizes'); g.add_argument('--verify-logic'); g.add_argument('--verify-repair'); g.add_argument('--verify-algebra'); g.add_argument('--verify-sat'); g.add_argument('--algebra-demo',action='store_true')
#|     g.add_argument('--spectral-demo',action='store_true'); g.add_argument('--spectral-verify')
#|     p.add_argument('--expected'); p.add_argument('--rh-limit',type=int,default=1000); p.add_argument('--random-trials',type=int,default=120); p.add_argument('--out',default='gi11_results.json')
#|     args=p.parse_args()
#|     if not 2<=args.rh_limit<=100000 or not 0<=args.random_trials<=10000: p.error('invalid research budget')
#|     def load(path): return json.loads(Path(path).read_text(encoding='utf-8'))
#|     def verified(ok): print('REPLAY:',ok); return 0 if ok else 2
#|     if args.verify: return verified(verify_report(load(args.verify),load(args.expected) if args.expected else None))
#|     if args.verify_dag: return verified(verify_dag(load(args.verify_dag)))
#|     if args.verify_run:
#|         d=load(args.verify_run)
#|         return verified(bool(d['reports']) and bool(d['proposals']) and all(verify_report(r) for r in list(d['reports'].values())+list(d['proposals'].values())) and verify_dag(d['dag']) and verify_ledger(d['prizes']))
#|     if args.verify_prizes: return verified(verify_ledger(load(args.verify_prizes)))
#|     if args.verify_logic:
#|         d=load(args.verify_logic); return verified(check(d.get('certificate',d)))
#|     if args.verify_repair:
#|         d=load(args.verify_repair); rs=d['result']['repairs']; return verified(bool(rs) and all(verify_repair(d['axioms'],d['goal'],r) for r in rs))
#|     if args.verify_algebra:
#|         d=load(args.verify_algebra); cs=d if isinstance(d,list) else [d]; return verified(bool(cs) and all(verify_algebra(c.get('certificate',c)) for c in cs))
#|     if args.verify_sat: return verified(verify_sat(load(args.verify_sat)))
#|     if args.spectral_verify: return verified(spectral_verify(load(args.spectral_verify)))
#|     if args.library:
#|         print(json.dumps(SCOPES,indent=2)); return 0
#|     if args.write_examples:
#|         directory=Path(args.write_examples); directory.mkdir(parents=True,exist_ok=True)
#|         for n,j in example_jobs(args.rh_limit): (directory/(n+'.json')).write_text(json.dumps(j,indent=2)+'\n')
#|         print('Examples:',directory); return 0
#|     if args.job: d=solve_job(load(args.job)); print(d['verdict'],d['scope'])
#|     elif args.prize: d=run_prizes(args.prize,args.rh_limit); summarize_prizes(d)
#|     elif args.logic or args.repair or args.algebra or args.sat:
#|         k,path=next((k,getattr(args,k)) for k in ('logic','repair','algebra','sat') if getattr(args,k)); j=load(path); j['kind']=k; d=solve_job(j); print(d['verdict'])
#|     elif args.propose:
#|         j=load(args.propose); d=run_jobs([(str(i),{'kind':'logic','axioms':j['axioms'],'goal':x,'budget':j.get('budget',{})}) for i,x in enumerate(propose(j['axioms'],j['goal']))]); print([(k,r['verdict']) for k,r in d.items()])
#|     elif args.algebra_demo: d=algebra_demo(); print([(r['name'],r['verdict']) for r in d])
#|     elif args.spectral_demo: d=spectral_demo(args.rh_limit); print('Spectral replay:',spectral_verify(d))
#|     elif args.selftest: d=selftest(args.rh_limit,args.random_trials); print(json.dumps(d['summary'],indent=2))
#|     elif args.proposal_lab: d=run_jobs(proposal_lab(args.rh_limit)); print([(k,r['verdict']) for k,r in d.items()])
#|     else: d=run_jobs(example_jobs(args.rh_limit)); print('\n'.join(f'{k}: {r["verdict"]}' for k,r in d.items()))
#|     Path(args.out).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8'); return 0
#| 
#| 
#| # Reconstructed from the 11.1 extension printed in this conversation.
#| GI_CHAIN_SCHEMA='gi11-infinite-chain-v1'
#| GI_ERRORS=(ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError,RecursionError)
#| def gi_induction_goals(goal):
#|     f=parse(goal)
#|     if not isinstance(f,tuple) or len(f)!=3 or f[0]!='forall' or not var(f[1]): raise ValueError('induction requires (forall ?n P)')
#|     v,body=f[1:]
#|     return show(subst(body,v,'0')),show(('forall',v,('implies',body,subst(body,v,('S',v)))))
#| def gi_logic_proof(cert,axioms,goal):
#|     return isinstance(cert,dict) and cert.get('kind')=='tableau' and check(cert,axioms,goal)
#| def gi_verify_chain(c,expected=None):
#|     try:
#|         if set(c)!={'schema','foundation','axioms','goal','steps'} or c['schema']!=GI_CHAIN_SCHEMA or c['foundation'] not in ('FOL','NAT'):return False
#|         if expected is not None and any(c[k]!=expected[k] for k in ('foundation','axioms','goal')):return False
#|         ctx=list(c['axioms']);problem(c['axioms'],c['goal']);steps=c['steps']
#|         if not isinstance(steps,list) or not steps:return False
#|         for s in steps:
#|             g=s['goal'];problem(ctx,g)
#|             if s['rule']=='logic':
#|                 if set(s)!={'rule','goal','proof'} or not gi_logic_proof(s['proof'],ctx,g):return False
#|             elif s['rule']=='induction':
#|                 if c['foundation']!='NAT' or set(s)!={'rule','goal','base','step'}:return False
#|                 b,t=gi_induction_goals(g)
#|                 if not gi_logic_proof(s['base'],ctx,b) or not gi_logic_proof(s['step'],ctx,t):return False
#|             else:return False
#|             ctx.append(g)
#|         return steps[-1]['goal']==c['goal']
#|     except GI_ERRORS:return False
#| def gi_build_chain(j):
#|     foundation,axioms,goal=(j[k] for k in ('foundation','axioms','goal'))
#|     if foundation not in ('FOL','NAT'):raise ValueError('unknown foundation')
#|     problem(axioms,goal);ctx=list(axioms);plan=j.get('plan',[{'rule':'logic','goal':goal}]);steps=[]
#|     if not isinstance(plan,list) or not plan or plan[-1]['goal']!=goal:raise ValueError('invalid plan')
#|     def attempt(g):
#|         r=solve(list(ctx),g,**j.get('budget',{}));return r['certificate'] if r['verdict']=='PROVED' else None
#|     for s in plan:
#|         g=s['goal'];problem(ctx,g)
#|         if s['rule']=='logic':
#|             p=attempt(g)
#|             if p is None:return None
#|             row={'rule':'logic','goal':g,'proof':p}
#|         elif s['rule']=='induction' and foundation=='NAT':
#|             b,t=gi_induction_goals(g);bp,sp=attempt(b),attempt(t)
#|             if bp is None or sp is None:return None
#|             row={'rule':'induction','goal':g,'base':bp,'step':sp}
#|         else:raise ValueError('unsupported rule')
#|         steps.append(row);ctx.append(g)
#|     c={'schema':GI_CHAIN_SCHEMA,'foundation':foundation,'axioms':axioms,'goal':goal,'steps':steps}
#|     if not gi_verify_chain(c,j):raise RuntimeError('chain rejected')
#|     return c
#| GI_GLOBAL_CHECKERS={'native_chain':gi_verify_chain}
#| GI_PRIZE_ROUTES={}
#| def gi_verify_global(track,c):
#|     try:
#|         if set(c)!={'kind','route','proof'} or c['kind']!='gi_global_proof':return None
#|         r=GI_PRIZE_ROUTES[c['route']]
#|         if r['track']!=track or r['resolution'] not in ('PROVED','DISPROVED') or not isinstance(r['statement'],str) or not r['statement']:return None
#|         if GI_GLOBAL_CHECKERS[r['checker']](c['proof'],r['target']) is not True:return None
#|         return r['resolution']
#|     except GI_ERRORS:return None
#| _gi11_scoped_track_report=track_report
#| def track_report(track,certs):
#|     if track not in TRACKS or not isinstance(certs,list) or not certs:raise ValueError('invalid track or missing evidence')
#|     scoped=[c for c in certs if c['kind']!='gi_global_proof'];gp=[c for c in certs if c['kind']=='gi_global_proof']
#|     if not gp:return _gi11_scoped_track_report(track,certs)
#|     row=_gi11_scoped_track_report(track,scoped) if scoped else {'target':TRACKS[track][0],'remaining_obligation':TRACKS[track][1],'prize_verdict':'UNRESOLVED','certificates':[]}
#|     results={gi_verify_global(track,c) for c in gp}
#|     if None in results or len(results)!=1:raise ValueError('invalid global proof')
#|     status=results.pop()
#|     if row['prize_verdict']=='RH_REFUTED_VIA_LAGARIAS' and status!='DISPROVED':raise ValueError('conflict')
#|     row.update(prize_verdict=status,remaining_obligation='None for the registered conclusion.',global_conclusions=sorted({GI_PRIZE_ROUTES[c['route']]['statement'] for c in gp}),certificates=certs)
#|     return row
#| def gi_attach_global(ledger,track,certificate):
#|     if not verify_ledger(ledger):raise ValueError('invalid existing ledger')
#|     rows=dict(ledger['tracks']);rows[track]=track_report(track,rows.get(track,{}).get('certificates',[])+[certificate]);out={'version':ledger['version'],'tracks':rows}
#|     if not verify_ledger(out):raise RuntimeError('ledger replay failed')
#|     return out
#| 
#| 
#| # ============================================================
#| # AGENT GI 11.2: NATIVE MELLIN / ZETA ANALYSIS
#| # Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| # Insert before the final __main__ guard of Agent GI 11.1.
#| # No external dependencies. Analytic lemmas stated below are
#| # trusted mathematical rules, not mechanically derived here.
#| # ============================================================
#| from fractions import Fraction as RQ
#| from math import factorial as rh_factorial
#| 
#| RH_FUNCTION = 'centered_von_mangoldt_ramp_v1'
#| RH_ROUTE = 'rh_centered_dyadic_mellin_v1'
#| RH_TARGET = {'function': RH_FUNCTION, 'conclusion': 'RH'}
#| RH_ERRORS = (ValueError, TypeError, KeyError, IndexError,
#|              ArithmeticError, AttributeError, RecursionError)
#| 
#| 
#| def rh_q(x):
#|     if type(x) not in (int, str, RQ):
#|         raise ValueError('exact rational required')
#|     return RQ(x)
#| 
#| 
#| def rh_poly(a):
#|     a = list(map(rh_q, a))
#|     while a and not a[-1]:
#|         a.pop()
#|     return tuple(a)
#| 
#| 
#| def rh_add(a, b):
#|     return rh_poly((a[i] if i < len(a) else 0)
#|                    + (b[i] if i < len(b) else 0)
#|                    for i in range(max(len(a), len(b))))
#| 
#| 
#| def rh_mul(a, b):
#|     if not a or not b:
#|         return ()
#|     r = [RQ(0)] * (len(a) + len(b) - 1)
#|     for i, x in enumerate(a):
#|         for j, y in enumerate(b):
#|             r[i+j] += x*y
#|     return rh_poly(r)
#| 
#| 
#| def rh_pow(a, n):
#|     r = (RQ(1),)
#|     for _ in range(n):
#|         r = rh_mul(r, a)
#|     return r
#| 
#| 
#| def rh_derivative(a):
#|     return rh_poly(i*a[i] for i in range(1, len(a)))
#| 
#| 
#| def rh_rational_zero(terms):
#|     # A sum of rational functions is identically zero iff its
#|     # common numerator vanishes. Identity away from poles.
#|     num, den = (), (RQ(1),)
#|     for a, b in terms:
#|         a, b = rh_poly(a), rh_poly(b)
#|         if not b:
#|             return False
#|         num = rh_add(rh_mul(num, b), rh_mul(a, den))
#|         den = rh_mul(den, b)
#|     return not num
#| 
#| 
#| def rh_mellin_power_log(a, k):
#|     # Integral from 1 to infinity of x^(a-s-1) log(x)^k.
#|     # Trusted rule: integration and differentiation under the
#|     # integral for Re(s)>a. Check rational recurrence -d/ds.
#|     a = rh_q(a)
#|     if type(k) is not int or not 0 <= k <= 64:
#|         raise ValueError('log power must be 0..64')
#|     base = (-a, RQ(1))
#|     n, d = (RQ(1),), base
#|     for j in range(k):
#|         nn = (RQ(rh_factorial(j+1)),)
#|         dd = rh_pow(base, j+2)
#|         # nn/dd = -(n/d)' = (n*d' - n'*d)/d^2.
#|         if not rh_rational_zero([
#|             (nn, dd),
#|             (rh_mul(rh_derivative(n), d), rh_mul(d, d)),
#|             (rh_mul(tuple(-v for v in n), rh_derivative(d)),
#|              rh_mul(d, d))
#|         ]):
#|             raise ArithmeticError('Mellin recurrence failed')
#|         n, d = nn, dd
#|     return {'power': str(a), 'log_power': k,
#|             'numerator': list(map(str, n)),
#|             'denominator': list(map(str, d)),
#|             'half_plane': str(a)}
#| 
#| 
#| def rh_algebra_checks():
#|     s, t = (0, 1), (-1, 1)  # s and s-1
#|     st = rh_mul(s, t)
#|     return {
#|         'ramp_kernel': rh_rational_zero([
#|             ([1], t), ([-1], s), ([-1], st)]),
#|         'log_center': rh_mellin_power_log(1, 1),
#|         'ode_pole_cancellation': rh_rational_zero([
#|             (s, t), ([-1], t), ([-1], [1])]),
#|         # 1/(s-1)-1/s is unchanged under s -> 1-s.
#|         'theta_polar_reflection': rh_rational_zero([
#|             ([1], t), ([-1], s), ([-1], (0, -1)),
#|             ([1], (1, -1))])
#|     }
#| 
#| 
#| def rh_elementary_envelope(proof):
#|     # For j>=0 and 2^j<=x<=2^(j+1), put t=j+1.
#|     # Lambda(n)<=log(n)<=t; H_floor(x)<=t+1.
#|     # Thus |G(x)|<=x*(t^2+2*t+2)<=5*x*t^2.
#|     # Integrating dx/x on this block gives <=10*t^2*2^j.
#|     # 5*t^2-(t^2+2*t+2)=(t-1)*(4*t+2)>=0.
#|     if proof != {'rule': 'elementary-v1'}:
#|         return None
#|     if rh_add((0, -2, 4), (-2,)) != rh_mul((-1, 1), (2, 4)):
#|         return None
#|     return {'function': RH_FUNCTION, 'C': '10',
#|             'alpha': '1', 'degree': 2}
#| 
#| 
#| # Only trusted, source-defined proof checkers may enter this registry.
#| # Each must prove the actual dyadic envelope for G, for EVERY j>=0.
#| # Do not register a checker that accepts an asserted exponent or a
#| # finite list of verified blocks as a proof of the infinite envelope.
#| GI_RH_BOUND_RULES = {'elementary-v1': rh_elementary_envelope}
#| 
#| 
#| def rh_verify_bound(proof):
#|     try:
#|         e = GI_RH_BOUND_RULES[proof['rule']](proof)
#|         if not isinstance(e, dict) or set(e) != {
#|                 'function', 'C', 'alpha', 'degree'}:
#|             return None
#|         if e['function'] != RH_FUNCTION:
#|             return None
#|         C, a, d = rh_q(e['C']), rh_q(e['alpha']), e['degree']
#|         if C <= 0 or a < 0 or type(d) is not int or not 0 <= d <= 64:
#|             return None
#|         return {'function': RH_FUNCTION, 'C': str(C),
#|                 'alpha': str(a), 'degree': d}
#|     except RH_ERRORS:
#|         return None
#| 
#| 
#| def rh_mellin_tail(proof, sigma, J=0, derivative=0):
#|     # Uniform bound on the integral from 2^J to infinity of
#|     # |G(x) x^(-s-1) log(x)^derivative| for Re(s)>=sigma.
#|     e = rh_verify_bound(proof)
#|     if e is None:
#|         raise ValueError('unverified infinite envelope')
#|     sigma = rh_q(sigma)
#|     delta = sigma - rh_q(e['alpha'])
#|     if delta <= 0:
#|         raise ValueError('sigma must exceed the envelope exponent')
#|     if type(J) is not int or not 0 <= J <= 10000:
#|         raise ValueError('J out of range')
#|     if type(derivative) is not int or not 0 <= derivative <= 64:
#|         raise ValueError('derivative out of range')
#|     r = 1 / (1 + delta/2)
#|     m = e['degree'] + derivative
#|     B = (rh_q(e['C']) * (J+1)**m * r**J
#|          * rh_factorial(m) / (1-r)**(m+1))
#|     return {'sigma': str(sigma), 'start_block': J,
#|             'derivative': derivative, 'ratio_bound': str(r),
#|             'absolute_tail_upper': str(B)}
#| 
#| 
#| def rh_analysis(proof):
#|     e = rh_verify_bound(proof)
#|     if e is None:
#|         return None
#|     a = rh_q(e['alpha'])
#|     checks = rh_algebra_checks()
#|     if not all(checks[k] is True for k in (
#|             'ramp_kernel', 'ode_pole_cancellation',
#|             'theta_polar_reflection')):
#|         raise ArithmeticError('symbolic analysis check failed')
#|     # Trusted analytic inference rules (see mathematical derivation):
#|     # 1. Dyadic domination => holomorphic Mellin transform Re(s)>a.
#|     # 2. Euler product and termwise Mellin integration give the
#|     #    centered ramp identity for Re(s)>max(1,a).
#|     # 3. Z=(s-1)*zeta(s) is holomorphic on Re(s)>0; identity theorem
#|     #    extends Z'+[s(s-1)M+1-(1+gamma)s]Z=0 to Re(s)>a.
#|     # 4. A nonzero holomorphic solution of Z'+A*Z=0 cannot have a
#|     #    zero in that connected domain (order-of-vanishing argument).
#|     # 5. The completed zeta functional equation reflects zeros
#|     #    within the open critical strip across Re(s)=1/2.
#|     return {'envelope': e, 'algebra': checks,
#|             'mellin_holomorphic_Re_gt': str(a),
#|             'zeta_zero_free_in_strip_Re_gt': str(a),
#|             'zeta_zero_free_in_strip_Re_lt': str(1-a),
#|             'foundation': 'trusted classical analytic lemmas',
#|             'prize_verdict': 'PROVED' if a <= RQ(1,2) else 'UNRESOLVED'}
#| 
#| 
#| def rh_global_verify(proof, expected):
#|     try:
#|         if expected != RH_TARGET:
#|             return False
#|         if not isinstance(proof, dict) or set(proof) != {'bound'}:
#|             return False
#|         r = rh_analysis(proof['bound'])
#|         return r is not None and r['prize_verdict'] == 'PROVED'
#|     except RH_ERRORS:
#|         return False
#| 
#| 
#| # Integrate with the previous 11.1 global-resolution registry, if present.
#| # The route is active but no current bound checker can resolve RH.
#| if 'GI_GLOBAL_CHECKERS' in globals() and 'GI_PRIZE_ROUTES' in globals():
#|     GI_GLOBAL_CHECKERS['rh_mellin_native'] = rh_global_verify
#|     GI_PRIZE_ROUTES[RH_ROUTE] = {
#|         'track': 'rh', 'resolution': 'PROVED',
#|         'statement': 'All nontrivial zeta zeros have real part 1/2.',
#|         'checker': 'rh_mellin_native', 'target': RH_TARGET}
#| 
#| 
#| def rh_analysis_selftest():
#|     p = {'rule': 'elementary-v1'}
#|     r = rh_analysis(p)
#|     if r is None or r['prize_verdict'] != 'UNRESOLVED':
#|         raise RuntimeError('elementary bound incorrectly promoted')
#|     if rh_verify_bound({'rule': 'elementary-v1', 'alpha': '1/2'}) is not None:
#|         raise RuntimeError('forged exponent accepted')
#|     if rh_global_verify({'bound': p}, RH_TARGET):
#|         raise RuntimeError('false RH certificate accepted')
#|     if rh_verify_bound({'rule': 'unknown'}) is not None:
#|         raise RuntimeError('unknown rule accepted')
#|     for k in range(9):
#|         rh_mellin_power_log('1/2', k)
#|     try:
#|         rh_mellin_tail(p, '1/2')
#|     except ValueError:
#|         pass
#|     else:
#|         raise RuntimeError('tail outside convergence region accepted')
#|     r['tail_examples'] = [rh_mellin_tail(p, '2', j, d)
#|                           for j in (0, 32, 64) for d in (0, 1)]
#|     return r
#| 
#| 
#| # Preserve every existing command-line operation.
#| if 'main' in globals():
#|     _rh_previous_main = main
#| 
#|     def main():
#|         import sys, json
#|         if sys.argv[1:] == ['--rh-analysis']:
#|             print(json.dumps(rh_analysis_selftest(), indent=2))
#|             return 0
#|         return _rh_previous_main()
#| # ============================================================
#| # END AGENT GI 11.2 EXTENSION
#| # ============================================================
#| 
#| # ============================================================
#| # AGENT GI 12.0: CONTINUOUS RESEARCH CONTROLLER
#| # Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| # Insert immediately before the existing final __main__ guard.
#| # Standard library only. Run one process per research directory.
#| # ============================================================
#| import os as gi12_os
#| import sys as gi12_sys
#| import time as gi12_time
#| 
#| 
#| def gi12_write(path, value):
#|     tmp = path.with_suffix('.tmp')
#|     with tmp.open('w', encoding='utf-8') as f:
#|         json.dump(value, f, indent=2, allow_nan=False)
#|         f.flush()
#|         gi12_os.fsync(f.fileno())
#|     gi12_os.replace(tmp, path)
#| 
#| 
#| def gi12_read(path):
#|     return json.loads(path.read_text(encoding='utf-8'))
#| 
#| 
#| def gi12_math_job(job):
#|     # Ignore only computational resource budgets, not assumptions,
#|     # domains, certificate languages, or theorem statements.
#|     return {k:v for k,v in job.items()
#|             if not (k == 'budget' and job['kind'] in ('logic','sat'))}
#| 
#| 
#| def gi12_budget(stage):
#|     return {'max_weight': 2+stage, 'steps': 500+500*stage,
#|             'max_size': 2+stage//3, 'max_models': 256+512*stage,
#|             'term_limit': 1000+1000*stage}
#| 
#| 
#| def gi12_round(config, stage):
#|     if config['mode'] == 'job':
#|         j = dict(config['job'])
#|         if j['kind'] == 'infinite_chain':
#|             j['budget'] = gi12_budget(stage)
#|             if 'plan' in j:
#|                 yield {'role':'chain','job':j}
#|             else:
#|                 yield {'role':'chain','job':{**j,'plan':[{'rule':'logic','goal':j['goal']}]}}
#|                 if j['foundation']=='NAT':
#|                     yield {'role':'chain','job':{**j,'plan':[{'rule':'induction','goal':j['goal']}]}}
#|             return
#|         if j['kind'] == 'logic':
#|             j['budget'] = gi12_budget(stage)
#|         elif j['kind'] == 'sat':
#|             j['budget'] = max(j.get('budget',0), 1000*(stage+1)**2)
#|         yield {'role':'target','job':j}
#|         if j['kind'] == 'logic':
#|             for g in propose(j['axioms'],j['goal']):
#|                 if g not in j['axioms'] and g != j['goal']:
#|                     yield {'role':'lemma','job':{**j,'goal':g}}
#|             yield {'role':'compose','job':j}
#|             yield {'role':'repair','job':{
#|                 'kind':'repair','axioms':j['axioms'],'goal':j['goal'],
#|                 'max_additions':min(3,1+stage//3),'budget':j['budget']}}
#|         return
#|     tracks = config['tracks']
#|     N = min(100000, 16*(stage+1)**2)
#|     for t in tracks:
#|         yield {'role':'track','job':{'kind':'millennium','track':t,
#|                                      **({'N':N} if t=='rh' else {})}}
#|     if 'rh' in tracks:
#|         yield {'role':'experiment','job':{'kind':'centered','N':N,'steps':8}}
#|         yield {'role':'experiment','job':{'kind':'centered_extremum','N':N}}
#|         # Discover sharp fourth-power sampling constants on n >= a.
#|         # c*n^3 - ((n+1)^4-n^4) >= 0.
#|         a = stage+1
#|         c = F(4)+F(6,a)+F(4,a*a)+F(1,a**3)
#|         for b in (c,c-F(1,a**3)):
#|             yield {'role':'auxiliary','job':{'kind':'real',
#|                 'coefficients':['-1','-4','-6',str(b-4)],
#|                 'domain':{'kind':'ray','lower':str(a)}}}
#| 
#| 
#| def gi12_report_ok(r, job):
#|     return verify_report(r,job) and r['evidence'] is not None
#| 
#| 
#| def gi12_known_lemmas(root, job):
#|     # Replay every imported lemma before using it. Never add a repair
#|     # assumption or a countermodel to the theorem's premises.
#|     seen = set(job['axioms']) | {job['goal']}
#|     for p in sorted((root/'records').glob('*.json')):
#|         row = gi12_read(p)
#|         if row.get('role') != 'lemma':
#|             continue
#|         r = row.get('result') or {}
#|         j = r.get('claim',{})
#|         if (j.get('kind') == 'logic' and j.get('axioms') == job['axioms']
#|                 and j.get('goal') not in seen and r.get('verdict') == 'PROVED'
#|                 and gi12_report_ok(r,j)):
#|             seen.add(j['goal'])
#|             yield j['goal']
#| 
#| 
#| def gi12_compose(root, job):
#|     if 'gi_build_chain' not in globals():
#|         return None
#|     lemmas = list(gi12_known_lemmas(root,job))
#|     if not lemmas:
#|         return None
#|     target = {'foundation':'FOL','axioms':job['axioms'],'goal':job['goal']}
#|     plan = [{'rule':'logic','goal':g} for g in lemmas+[job['goal']]]
#|     cert = gi_build_chain({**target,'plan':plan,'budget':job['budget']})
#|     if cert is not None and not gi_verify_chain(cert,target):
#|         raise RuntimeError('composed proof rejected')
#|     return cert
#| 
#| 
#| # Additional source-defined discovery generators may be appended here.
#| # Their outputs are untrusted jobs and must pass the native verifier.
#| GI12_DISCOVERERS = [gi12_round]
#| 
#| 
#| def gi12_global_proposals(config, stage):
#|     if config['mode']=='prize' and 'rh' in config['tracks']:
#|         if 'RH_ROUTE' in globals() and 'GI_RH_BOUND_RULES' in globals():
#|             for rule in GI_RH_BOUND_RULES:
#|                 yield 'rh', {'kind':'gi_global_proof','route':RH_ROUTE,
#|                              'proof':{'bound':{'rule':rule}}}
#| 
#| 
#| # Extend with source-defined generators of complete candidate proofs.
#| GI12_GLOBAL_PROPOSERS = [gi12_global_proposals]
#| 
#| 
#| def gi12_global(track, certificate):
#|     # No new trusted verifier is loaded from a research file.
#|     if 'gi_verify_global' not in globals():
#|         return None
#|     v = gi_verify_global(track,certificate)
#|     if v not in ('PROVED','DISPROVED'):
#|         return None
#|     ledger = {'version':'10.0','tracks':{
#|         track:track_report(track,[certificate])}}
#|     if not verify_ledger(ledger):
#|         raise RuntimeError('global ledger rejected')
#|     return ledger
#| 
#| 
#| def gi12_resolution(config, row):
#|     # Only the exact requested target may terminate the controller.
#|     role, r = row['role'],row.get('result')
#|     if r is None:
#|         return {}
#|     if config['mode'] == 'job':
#|         j = config['job']
#|         if role == 'chain' and j['kind'] == 'infinite_chain':
#|             if gi_verify_chain(r,{k:j[k] for k in ('foundation','axioms','goal')}):
#|                 return {'target':'PROVED'}
#|         if role == 'compose' and j['kind'] == 'logic':
#|             target = {'foundation':'FOL','axioms':j['axioms'],'goal':j['goal']}
#|             if gi_verify_chain(r,target):
#|                 return {'target':'PROVED'}
#|         if role in ('target','submitted-job'):
#|             claim = r['claim']
#|             if (gi12_math_job(claim) == gi12_math_job(j)
#|                     and gi12_report_ok(r,claim)
#|                     and r['verdict'] != 'SCOPED_RESEARCH'):
#|                 return {'target':r['verdict']}
#|         return {}
#|     if role == 'global':
#|         t = row['track']
#|         if t in config['tracks']:
#|             ledger = gi12_global(t,r)
#|             if ledger:
#|                 return {t:ledger['tracks'][t]['prize_verdict']}
#|     if role == 'track':
#|         j = r['claim']
#|         if j['kind']=='millennium' and gi12_report_ok(r,j):
#|             t = j['track']
#|             if t in config['tracks']:
#|                 v = r['evidence']['tracks'][t]['prize_verdict']
#|                 if v == 'RH_REFUTED_VIA_LAGARIAS' and t == 'rh':
#|                     return {t:'DISPROVED'}
#|     return {}
#| 
#| 
#| def gi12_research(config, directory, rounds=0, delay=1.0):
#|     root = Path(directory)
#|     root.mkdir(parents=True,exist_ok=True)
#|     for folder in ('records','inbox','rejected'):
#|         (root/folder).mkdir(exist_ok=True)
#|     state_path = root/'state.json'
#|     if state_path.exists():
#|         state = gi12_read(state_path)
#|         if state['config'] != config:
#|             raise ValueError('different target: use a new research directory')
#|     else:
#|         state = {'config':config,'next_round':0}
#|         gi12_write(state_path,state)
#|     wanted = set(config['tracks']) if config['mode']=='prize' else {'target'}
#|     resolved = {}
#|     def absorb(row):
#|         for t,v in gi12_resolution(config,row).items():
#|             if t in resolved and resolved[t] != v:
#|                 raise RuntimeError('conflicting verified conclusions')
#|             resolved[t] = v
#|     # Resume only after replaying stored termination evidence.
#|     for p in sorted((root/'records').glob('*.json')):
#|         row = gi12_read(p)
#|         if row['role'] in ('global','track','target','compose','submitted-job','chain'):
#|             absorb(row)
#|     attempted_inbox = set()
#|     completed = 0
#|     try:
#|         while not wanted <= resolved.keys():
#|             if (root/'STOP').exists() or (rounds and completed >= rounds):
#|                 break
#|             stage = state['next_round']
#|             # Inbox accepts data, never executable source or new axioms
#|             # promoted to trusted foundations. Submit complete JSON files.
#|             for p in sorted((root/'inbox').glob('*.json')):
#|                 try:
#|                     item = gi12_read(p)
#|                     key = digest(item)
#|                     if key in attempted_inbox:
#|                         continue
#|                     attempted_inbox.add(key)
#|                     if set(item)=={'track','certificate'}:
#|                         t,c = item['track'],item['certificate']
#|                         if config['mode']!='prize' or t not in wanted or not gi12_global(t,c):
#|                             raise ValueError('unverified global certificate')
#|                         row = {'role':'global','track':t,'result':c}
#|                     elif set(item)=={'chain'}:
#|                         if 'gi_verify_chain' not in globals() or not gi_verify_chain(item['chain']):
#|                             raise ValueError('invalid chain')
#|                         row = {'role':'chain','result':item['chain']}
#|                     elif set(item)=={'job'}:
#|                         j = item['job']
#|                         r = solve_job(j)
#|                         if not verify_report(r,j):
#|                             raise ValueError('submitted job replay failed')
#|                         row = {'role':'submitted-job','result':r}
#|                     else:
#|                         raise ValueError('unknown submission format')
#|                 except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,RuntimeError,OSError,RecursionError) as e:
#|                     gi12_write(root/'rejected'/p.name,{'error':str(e)})
#|                     continue
#|                 gi12_write(root/'records'/('inbox-'+key+'.json'),row)
#|                 absorb(row)
#|             # Try global resolution candidates generated by the research
#|             # strategies, even when every finite test has already passed.
#|             for generator in GI12_GLOBAL_PROPOSERS:
#|                 for t,c in generator(config,stage):
#|                     if t not in wanted or config['mode']!='prize':
#|                         continue
#|                     ledger = gi12_global(t,c)
#|                     if ledger is not None:
#|                         row = {'role':'global','track':t,'result':c}
#|                         gi12_write(root/'records'/('global-'+digest(c)+'.json'),row)
#|                         absorb(row)
#|                     else:
#|                         gi12_write(root/'rejected'/('global-'+digest(c)+'.json'),
#|                                    {'track':t,'candidate':c,'error':'global proof not established'})
#|             for generator in GI12_DISCOVERERS:
#|                 for task in generator(config,stage):
#|                     if wanted <= resolved.keys() or (root/'STOP').exists():
#|                         break
#|                     role,j = task['role'],task['job']
#|                     # Composition depends on accumulated knowledge, so
#|                     # allow a fresh composition attempt each round.
#|                     key = digest([task,stage if role=='compose' else None])
#|                     path = root/'records'/(key+'.json')
#|                     if path.exists():
#|                         continue
#|                     # Skip previously resolved exact lemma statements,
#|                     # even when the next search budget is larger.
#|                     if role=='lemma' and gi12_lemma_done(root,j):
#|                         continue
#|                     try:
#|                         if role=='compose':
#|                             r = gi12_compose(root,j)
#|                         elif role=='chain':
#|                             r = gi_build_chain(j)
#|                             if r is not None and not gi_verify_chain(r,j):
#|                                 raise RuntimeError('chain replay failed')
#|                         else:
#|                             r = solve_job(j)
#|                         if role not in ('compose','chain') and not verify_report(r,j):
#|                             raise RuntimeError('native replay failed')
#|                         row = {'role':role,'result':r}
#|                     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,RuntimeError,RecursionError) as e:
#|                         row = {'role':role,'result':None,'error':str(e)}
#|                     gi12_write(path,row)
#|                     absorb(row)
#|                     print('ROUND',stage,'ROLE',role,'KIND',j['kind'],
#|                           'VERDICT',r.get('verdict','CHAIN') if row['result'] is not None else 'NO_CERTIFICATE',flush=True)
#|             if (root/'STOP').exists() or wanted <= resolved.keys():
#|                 break
#|             state['next_round'] = stage+1
#|             gi12_write(state_path,state)
#|             completed += 1
#|             gi12_time.sleep(delay)
#|     except KeyboardInterrupt:
#|         print('\nResearch paused. Restart to resume.',flush=True)
#|     summary = {'resolved':resolved,'remaining':sorted(wanted-resolved.keys()),
#|                'next_round':state['next_round']}
#|     gi12_write(root/'summary.json',summary)
#|     print(json.dumps(summary,indent=2),flush=True)
#|     return 0
#| 
#| 
#| def gi12_lemma_done(root,job):
#|     for p in (root/'records').glob('*.json'):
#|         row = gi12_read(p)
#|         if row.get('role')!='lemma' or row.get('result') is None:
#|             continue
#|         r = row['result']; j = r['claim']
#|         if (gi12_math_job(j)==gi12_math_job(job) and gi12_report_ok(r,j)
#|                 and r['verdict'] in ('PROVED','DISPROVED')):
#|             return True
#|     return False
#| 
#| 
#| _gi12_previous_main = main
#| 
#| def main():
#|     flags = ('--research','--research-job')
#|     if not any(a in flags or any(a.startswith(f+'=') for f in flags)
#|                for a in gi12_sys.argv[1:]):
#|         return _gi12_previous_main()
#|     p = argparse.ArgumentParser(description='Agent GI 12 continuous research')
#|     g = p.add_mutually_exclusive_group(required=True)
#|     g.add_argument('--research',choices=['all',*TRACKS])
#|     g.add_argument('--research-job')
#|     p.add_argument('--research-dir',default='gi12_research')
#|     p.add_argument('--research-rounds',type=int,default=0)
#|     p.add_argument('--research-delay',type=float,default=1.0)
#|     a = p.parse_args()
#|     if a.research_rounds<0 or not 0<=a.research_delay<=3600:
#|         p.error('invalid research limits')
#|     if a.research_job:
#|         j = gi12_read(Path(a.research_job))
#|         if j['kind'] not in set(SCOPES)|{'infinite_chain'} or j['kind']=='millennium':
#|             p.error('use --research for a Millennium track')
#|         if j['kind']=='infinite_chain' and 'gi_build_chain' not in globals():
#|             p.error('infinite_chain requires Agent GI 11.1')
#|         config = {'mode':'job','job':j}
#|     else:
#|         config = {'mode':'prize','tracks':list(TRACKS) if a.research=='all' else [a.research]}
#|     return gi12_research(config,a.research_dir,a.research_rounds,a.research_delay)
#| # ============================================================
#| # END AGENT GI 12.0 CONTINUOUS RESEARCH CONTROLLER
#| # ============================================================
#| 
#| # ============================================================
#| # AGENT GI 12.1: RECURSIVE STRATEGY DISCOVERY
#| # Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| # Insert above the final __main__ guard of Agent GI 12.0.
#| # Standard library only. Finite arithmetic is never a global proof.
#| # ============================================================
#| 
#| GI121_KIND = 'rh_dilation_filter'
#| SCOPES[GI121_KIND] = ('Finite integer recurrence inequality for U(m)=G(m)-2, '
#|                        'where G is the centered von Mangoldt ramp; no global RH conclusion.')
#| GI121_ROOT = None
#| 
#| 
#| def gi121_weight(m, q):
#|     # q^j <= sqrt(m) < q^(j+1), where q^(2j) <= m < q^(2j+2).
#|     w = 1
#|     while m >= q*q:
#|         m //= q*q
#|         w *= q
#|     return w
#| 
#| 
#| def gi121_parameters(j):
#|     if set(j) != {'kind','q','coefficients','sign','N','C'} or j['kind'] != GI121_KIND:
#|         raise ValueError('invalid filter job')
#|     q, N, sign = j['q'], j['N'], j['sign']
#|     if type(q) is not int or not 2 <= q <= 8:
#|         raise ValueError('q must be 2..8')
#|     if type(sign) is not int or sign not in (-1,1):
#|         raise ValueError('sign must be +1 or -1')
#|     if not isinstance(j['coefficients'],list) or not 1 <= len(j['coefficients']) <= 4:
#|         raise ValueError('one to four filter coefficients required')
#|     a = tuple(map(Q,j['coefficients'])); C = Q(j['C'])
#|     r = sum((v/q**i for i,v in enumerate(a,1)),F(0))
#|     start = q**(2*len(a))
#|     if any(v < 0 for v in a) or not 0 <= r < 1 or C < 0:
#|         raise ValueError('require nonnegative coefficients, C>=0 and contraction mass <1')
#|     if type(N) is not int or not start <= N <= 100000:
#|         raise ValueError('empty interval or arithmetic budget exceeded')
#|     return q,a,sign,N,C,r,start
#| 
#| 
#| def gi121_measure(j):
#|     # For m>=q^(2k), enclose the signed residual divided by w(m):
#|     # sign*[U(m)-sum_i a_i U(floor(m/q^(2i)))]/w(m), U=G-2.
#|     q,a,sign,N,C,r,start = gi121_parameters(j)
#|     B = centered_bounds_cached(N)
#|     def signed(m):
#|         l,u = B[m-1]; l -= 2; u -= 2
#|         return (l,u) if sign==1 else (-u,-l)
#|     base_upper = max([F(0)] + [signed(m)[1]/gi121_weight(m,q)
#|                                for m in range(1,start)])
#|     lower = upper = witness = None
#|     for m in range(start,N+1):
#|         l,u = signed(m)
#|         for i,v in enumerate(a,1):
#|             x,y = signed(m//q**(2*i))
#|             l -= v*y; u -= v*x
#|         w = gi121_weight(m,q); l /= w; u /= w
#|         if lower is None or l > lower: lower,witness = l,m
#|         if upper is None or u > upper: upper = u
#|     return {'lower':str(lower),'upper':str(upper),'witness':witness,
#|             'base_upper':str(base_upper),'contraction_mass':str(r),
#|             'conditional_K':str(max(base_upper,C/(1-r))),
#|             'start':start,'end':N}
#| 
#| 
#| def gi121_verdict(j,c):
#|     # Conditional induction (NOT a global certificate): if this recurrence
#|     # holds for all integers m>=start, then sign*U(m)<=K*w(m), with
#|     # K=max(base_upper,C/(1-r)). The same argument on the finite interval
#|     # is valid, since all parent indices are smaller than m.
#|     # Recompute all exact enclosures rather than trusting supplied numbers.
#|     if c != gi121_measure(j): return None
#|     C = Q(j['C'])
#|     if Q(c['lower']) > C: return 'DISPROVED'
#|     if Q(c['upper']) <= C: return 'PROVED_ON_INTERVAL'
#|     return 'UNRESOLVED'
#| 
#| 
#| _gi121_old_evidence = evidence_verdict
#| _gi121_old_solve = solve_job
#| 
#| 
#| def evidence_verdict(j,c):
#|     if j['kind'] == GI121_KIND: return gi121_verdict(j,c)
#|     return _gi121_old_evidence(j,c)
#| 
#| 
#| def solve_job(j):
#|     if j['kind'] != GI121_KIND: return _gi121_old_solve(j)
#|     c = gi121_measure(j); v = gi121_verdict(j,c)
#|     r = {'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[GI121_KIND],
#|          'verdict':v,'evidence':c}
#|     return {**r,'sha256':digest(r)}
#| 
#| 
#| def gi121_job(q,a,sign,N,C=0):
#|     return {'kind':GI121_KIND,'q':q,'coefficients':list(map(str,a)),
#|             'sign':sign,'N':N,'C':str(C)}
#| 
#| 
#| def gi121_history(root,q,sign):
#|     # Include successful and failed candidates. Reverify before reuse.
#|     if root is None: return
#|     for p in sorted((root/'records').glob('*.json')):
#|         row = gi12_read(p)
#|         if row.get('role') != 'strategy': continue
#|         r = row.get('result') or {}; j = r.get('claim',{})
#|         if (j.get('kind') == GI121_KIND and j.get('q') == q
#|                 and j.get('sign') == sign and verify_report(r,j)
#|                 and r['evidence'] is not None):
#|             yield r
#| 
#| 
#| def gi121_mutations(a,step,q,training):
#|     # Recursive mutations: change a coefficient, add a lag, delete a lag.
#|     yield a
#|     for i in range(len(a)):
#|         for d in (-step,step):
#|             b = list(a); b[i] += d; yield tuple(b)
#|     if len(a) < 4 and q**(2*(len(a)+1)) <= training:
#|         yield a+(step,)
#|     if len(a) > 1: yield a[:-1]
#| 
#| 
#| def gi121_filter_search(root,stage,q,sign,N):
#|     training = N//2
#|     if training < q*q: return
#|     past = list(gi121_history(root,q,sign))
#|     def score(r):
#|         e = r['evidence']
#|         t = max(F(0),Q(e['upper']))/(1-Q(e['contraction_mass']))
#|         return max(Q(e['base_upper']),t),t
#|     # Compare previous candidates at the largest available common horizon.
#|     H = max((r['claim']['N'] for r in past),default=0)
#|     parents = sorted((r for r in past if r['claim']['N']==H),key=score)[:2]
#|     seeds = [(F(0),),(F(q,2),)]
#|     seeds += [tuple(map(Q,r['claim']['coefficients'])) for r in parents]
#|     step = F(1,2**min(8,1+stage//6))
#|     candidates = set()
#|     for a in seeds:
#|         candidates.update(gi121_mutations(a,step,q,training))
#|     ranked = []
#|     for a in sorted(candidates):
#|         j = gi121_job(q,a,sign,training)
#|         try: gi121_parameters(j)
#|         except ValueError: continue
#|         e = gi121_measure(j)
#|         C = max(F(0),Q(e['upper']))
#|         cost = C/(1-Q(e['contraction_mass']))
#|         ranked.append((max(Q(e['base_upper']),cost),cost,a,C))
#|     if not ranked: return
#|     # Train on the prefix, then challenge on the entire larger interval.
#|     _,_,a,C = min(ranked)
#|     # Test the selected bound, a stricter version, and repair using the
#|     # measured upper endpoint. Finite repair is not universal induction.
#|     challenge = gi121_job(q,a,sign,N,C)
#|     yield challenge
#|     if C > 0: yield gi121_job(q,a,sign,N,C/2)
#|     repaired = max(F(0),Q(gi121_measure(challenge)['upper']))
#|     if repaired > C: yield gi121_job(q,a,sign,N,repaired)
#| 
#| 
#| def gi121_subgoals(f):
#|     # Decompose conjunctions/equivalences, including under universal
#|     # quantifiers and implication consequents. Preserve all binders.
#|     if not isinstance(f,tuple): return []
#|     op = f[0]
#|     if op == 'and':
#|         return [f[1],f[2]] + gi121_subgoals(f[1])+gi121_subgoals(f[2])
#|     if op == 'iff':
#|         return [('implies',f[1],f[2]),('implies',f[2],f[1])]
#|     if op == 'forall':
#|         return [('forall',f[1],g) for g in gi121_subgoals(f[2])]
#|     if op == 'implies':
#|         return [('implies',f[1],g) for g in gi121_subgoals(f[2])]
#|     return []
#| 
#| 
#| def gi121_discover(config,stage):
#|     if config['mode']=='job' and config['job']['kind']=='logic':
#|         j = config['job']; base = parse(j['goal']); seen = {base}
#|         for g in gi121_subgoals(base):
#|             if g in seen: continue
#|             seen.add(g); text = show(g)
#|             problem(j['axioms'],text)
#|             yield {'role':'lemma','job':{**j,'goal':text,'budget':gi12_budget(stage)}}
#|         return
#|     if config['mode']!='prize' or 'rh' not in config['tracks']: return
#|     q = 2+stage%3
#|     N = min(100000,max(64,16*(stage+2)**2))
#|     for sign in (1,-1):
#|         for j in gi121_filter_search(GI121_ROOT,stage,q,sign,N):
#|             yield {'role':'strategy','job':j}
#| 
#| 
#| GI12_DISCOVERERS.append(gi121_discover)
#| _gi121_old_research = gi12_research
#| 
#| 
#| def gi12_research(config,directory,rounds=0,delay=1.0):
#|     global GI121_ROOT
#|     old = GI121_ROOT; GI121_ROOT = Path(directory)
#|     try: return _gi121_old_research(config,directory,rounds,delay)
#|     finally: GI121_ROOT = old
#| 
#| 
#| # An unresolved report can contain useful evidence. It must not stop a
#| # target investigation just because that evidence replays successfully.
#| _gi121_old_resolution = gi12_resolution
#| 
#| 
#| def gi12_resolution(config,row):
#|     r = row.get('result')
#|     if isinstance(r,dict) and r.get('verdict')=='UNRESOLVED': return {}
#|     return _gi121_old_resolution(config,row)
#| 
#| 
#| def gi121_selftest():
#|     import copy
#|     # Exact weight identity required by the conditional induction rule.
#|     for q in range(2,9):
#|         for m in range(q*q,500):
#|             assert gi121_weight(m,q)==q*gi121_weight(m//(q*q),q)
#|     j = gi121_job(2,[F(1,2)],1,64,100)
#|     r = solve_job(j)
#|     assert r['verdict']=='PROVED_ON_INTERVAL' and verify_report(r,j)
#|     bad = copy.deepcopy(r); bad['evidence']['upper']='-100'
#|     bad['sha256']=digest({k:v for k,v in bad.items() if k!='sha256'})
#|     assert not verify_report(bad,j)
#|     try: solve_job(gi121_job(2,[2],1,64))
#|     except ValueError: pass
#|     else: raise RuntimeError('noncontractive filter accepted')
#|     low = solve_job(gi121_job(2,[0],-1,64,0))
#|     assert low['verdict']=='DISPROVED' and verify_report(low)
#|     e = low['evidence']; mid = (Q(e['lower'])+Q(e['upper']))/2
#|     u = gi121_job(2,[0],-1,64,mid); ur = solve_job(u)
#|     assert ur['verdict']=='UNRESOLVED' and verify_report(ur,u)
#|     assert gi12_resolution({'mode':'job','job':u},{'role':'target','result':ur})=={}
#|     s = list(gi121_filter_search(None,0,2,1,64))
#|     assert s and all(verify_report(solve_job(x),x) for x in s)
#|     g = '(forall ?x (implies (P ?x) (and (Q ?x) (R ?x))))'
#|     children = list(gi121_subgoals(parse(g)))
#|     assert len(children)==2
#|     for c in children: problem([],show(c))
#|     # A finite report is not a global RH certificate.
#|     assert gi_verify_global('rh',r) is None
#|     return {'weight_identity':'PASS','finite_replay':'PASS',
#|             'forgery_rejection':'PASS','noncontractive_rejection':'PASS',
#|             'counterexample':'PASS','strategy_search':'PASS',
#|             'logical_decomposition':'PASS','unresolved_does_not_stop':'PASS',
#|             'false_global_promotion':'REJECTED'}
#| 
#| 
#| _gi121_old_main = main
#| 
#| 
#| def main():
#|     if gi12_sys.argv[1:] == ['--strategy-test']:
#|         print(json.dumps(gi121_selftest(),indent=2)); return 0
#|     return _gi121_old_main()
#| 
#| # END AGENT GI 12.1
#| 
#| # ============================================================
#| # AGENT GI 13.0: CERTIFIED POLYNOMIAL ABSTRACTION
#| # Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| # Insert before the final __main__ guard of Agent GI 12.1.
#| # Learned definitions are data, never new trusted axioms.
#| # ============================================================
#| 
#| GI13_KIND = 'polynomial_abstraction'
#| GI13_DEGREE = 64
#| GI13_DEPTH = 8
#| GI13_MEMORY = 128
#| SCOPES[GI13_KIND] = (
#|     'Rational univariate polynomial nonnegativity on the specified '
#|     'real domain, by exact composition and certified range inclusion.'
#| )
#| 
#| 
#| def gi13_outer(p, h):
#|     # Find A such that p=A(h), or reject. Exact leading-term elimination.
#|     if len(h) < 3 or h[-1] != 1 or h[0] != 0:
#|         return None
#|     d = len(h)-1
#|     r = p
#|     a = [F(0)]*(max(0, len(p)-1)//d+1)
#|     while r:
#|         k, rem = divmod(len(r)-1, d)
#|         if rem:
#|             return None
#|         a[k] += r[-1]
#|         r = pa(r, ps(pw(h,k), -r[-1]))
#|     a = pt(a)
#|     return a if pcompose(a,h)==p else None
#| 
#| 
#| def gi13_discover_maps(p):
#|     # For p=A(h), normalize h monic with constant zero.
#|     # The top d-1 coefficients of p determine those of h,
#|     # because lower powers of h have degree at most deg(p)-d.
#|     n = len(p)-1
#|     for d in range(2,n//2+1):
#|         if n%d:
#|             continue
#|         k = n//d
#|         h = [F(0)]*d+[F(1)]
#|         for i in range(1,d):
#|             hp = pw(pt(h),k)
#|             h[d-i] = (p[n-i]/p[-1]-hp[n-i])/k
#|         h = pt(h)
#|         a = gi13_outer(p,h)
#|         if a is not None and 2 <= len(a)-1 < n:
#|             yield h
#| 
#| 
#| def gi13_nonnegative(p,dom,c):
#|     return (isinstance(c,dict) and c.get('mode') in ('zero','nonnegative')
#|             and pt(c['coefficients'])==p and c['domain']==dom
#|             and verify_real(c))
#| 
#| 
#| def gi13_range_polys(h,target):
#|     # Derive the exact inequalities needed to prove h(x) in target.
#|     domain_transform(h,target)
#|     if target['kind']=='real':
#|         return []
#|     lo = Q(target['lower'])
#|     out = [pa(h,(-lo,))]
#|     if target['kind']=='interval':
#|         out.append(pa((Q(target['upper']),),ps(h,-1)))
#|     return out
#| 
#| 
#| def gi13_verify_tree(p,dom,c,depth=0):
#|     # Trusted composition rule: h(D) subset E, A>=0 on E,
#|     # and p=A(h) imply p>=0 on D.
#|     try:
#|         if depth > GI13_DEPTH or len(p)-1 > GI13_DEGREE:
#|             return False
#|         domain_transform(p,dom)
#|         if c['rule']=='leaf':
#|             return (set(c)=={'rule','proof'} and
#|                     gi13_nonnegative(p,dom,c['proof']))
#|         if c['rule']!='compose' or set(c)!={
#|             'rule','inner','outer','image','range_proofs','outer_proof'
#|         }:
#|             return False
#|         h,a = pt(c['inner']),pt(c['outer'])
#|         if not (2<=len(h)-1<len(p)-1 and 2<=len(a)-1<len(p)-1):
#|             return False
#|         if pcompose(a,h)!=p:
#|             return False
#|         image = c['image']
#|         needed = gi13_range_polys(h,image)
#|         proofs = c['range_proofs']
#|         return (len(needed)==len(proofs) and
#|                 all(gi13_nonnegative(q,dom,r) for q,r in zip(needed,proofs)) and
#|                 gi13_verify_tree(a,image,c['outer_proof'],depth+1))
#|     except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,
#|             AttributeError,RecursionError):
#|         return False
#| 
#| 
#| def gi13_build(p,dom,learned=(),depth=0,discover=True):
#|     if depth>GI13_DEPTH or len(p)-1>GI13_DEGREE:
#|         return None
#|     domain_transform(p,dom)
#|     if depth<GI13_DEPTH:
#|         maps = list(learned)[:GI13_MEMORY]
#|         if discover:
#|             maps += sorted(gi13_discover_maps(p),key=len,reverse=True)
#|         for h in dict.fromkeys(maps):
#|             a = gi13_outer(p,h)
#|             if a is None or not (2<=len(a)-1<len(p)-1):
#|                 continue
#|             # Candidate image domains are hypotheses, not axioms.
#|             images = [{'kind':'ray','lower':'0'}, {'kind':'real'}]
#|             if dom['kind']=='interval':
#|                 images.insert(0,{'kind':'interval','lower':'0','upper':'1'})
#|             for image in images:
#|                 needed = gi13_range_polys(h,image)
#|                 proofs = [real_certificate(plist(q),dom) for q in needed]
#|                 if not all(gi13_nonnegative(q,dom,r) for q,r in zip(needed,proofs)):
#|                     continue
#|                 child = gi13_build(a,image,learned,depth+1,discover)
#|                 if child is not None:
#|                     c = {'rule':'compose','inner':plist(h),'outer':plist(a),
#|                          'image':image,'range_proofs':proofs,'outer_proof':child}
#|                     if gi13_verify_tree(p,dom,c,depth):
#|                         return c
#|     r = real_certificate(plist(p),dom)
#|     if gi13_nonnegative(p,dom,r):
#|         return {'rule':'leaf','proof':r}
#|     return None
#| 
#| 
#| def gi13_maps(c):
#|     if c.get('rule')=='compose':
#|         yield pt(c['inner'])
#|         yield from gi13_maps(c['outer_proof'])
#| 
#| 
#| def gi13_load_memory(root):
#|     # Replay old reports before extracting definitions. Even learned
#|     # definitions receive fresh range and identity checks in new contexts.
#|     out = {}
#|     if root is not None:
#|         for path in sorted(Path(root).glob('*.json')):
#|             try:
#|                 r = gi12_read(path)
#|                 if 'role' in r:
#|                     r = r.get('result') or {}
#|                 if r['claim']['kind']!=GI13_KIND or r['verdict']!='PROVED' or not verify_report(r):
#|                     continue
#|                 for h in gi13_maps(r['evidence']):
#|                     out[h]=None
#|                     if len(out)>=GI13_MEMORY:
#|                         return tuple(out)
#|             except (OSError,ValueError,TypeError,KeyError,AttributeError):
#|                 continue
#|     return tuple(out)
#| 
#| 
#| _gi13_previous_evidence = evidence_verdict
#| _gi13_previous_solve = solve_job
#| 
#| 
#| def evidence_verdict(j,c):
#|     if j['kind']!=GI13_KIND:
#|         return _gi13_previous_evidence(j,c)
#|     p,dom = pt(j['coefficients']),j['domain']
#|     if len(p)-1>GI13_DEGREE:
#|         return None
#|     if c.get('rule')=='negative':
#|         r=c['proof']
#|         if (set(c)=={'rule','proof'} and r['mode']=='negative' and
#|             pt(r['coefficients'])==p and r['domain']==dom and verify_real(r)):
#|             return 'DISPROVED'
#|         return None
#|     return 'PROVED' if gi13_verify_tree(p,dom,c) else None
#| 
#| 
#| def gi13_solve(j,learned=(),discover=True):
#|     if set(j)!={'kind','coefficients','domain'} or j['kind']!=GI13_KIND:
#|         raise ValueError('invalid abstraction job')
#|     p,dom = pt(j['coefficients']),j['domain']
#|     if len(p)-1>GI13_DEGREE:
#|         raise ValueError('abstraction degree budget exceeded')
#|     c=gi13_build(p,dom,learned,discover=discover)
#|     if c is None:
#|         r=real_certificate(plist(p),dom)
#|         if r is not None and r['mode']=='negative':
#|             c={'rule':'negative','proof':r}
#|     v='UNRESOLVED' if c is None else evidence_verdict(j,c)
#|     if v is None:
#|         raise RuntimeError('abstraction rejected by verifier')
#|     r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[GI13_KIND],
#|        'verdict':v,'evidence':c}
#|     return {**r,'sha256':digest(r)}
#| 
#| 
#| def solve_job(j):
#|     if j['kind']!=GI13_KIND:
#|         return _gi13_previous_solve(j)
#|     root = globals().get('GI121_ROOT')
#|     return gi13_solve(j,gi13_load_memory(root/'records' if root is not None else None))
#| 
#| 
#| def gi13_selftest():
#|     import copy, tempfile
#|     dom={'kind':'real'}
#|     h=pt([0,0,1,-2,1])  # (x^2-x)^2
#|     def job(p):
#|         return {'kind':GI13_KIND,'coefficients':plist(p),'domain':dom}
#|     j=job(pcompose(pt([0,1,0,1]),h))
#|     r=solve_job(j)
#|     assert r['verdict']=='PROVED' and verify_report(r,j)
#|     assert r['evidence']['rule']=='compose'
#|     assert h in tuple(gi13_maps(r['evidence']))
#|     with tempfile.TemporaryDirectory() as root:
#|         gi12_write(Path(root)/'first.json',r)
#|         learned=gi13_load_memory(root)
#|         # Disable fresh decomposition to establish actual reuse.
#|         j2=job(pcompose(pt([1,1,0,0,0,1]),h))
#|         r2=gi13_solve(j2,learned,discover=False)
#|         assert verify_report(r2,j2) and r2['evidence']['rule']=='compose'
#|         assert pt(r2['evidence']['inner'])==h
#|         assert gi13_solve(j2,(),discover=False)['evidence']['rule']=='leaf'
#|         for key,value in [('inner',['0','1','1']),('image',{'kind':'real'}),
#|                           ('range_proofs',[])]:
#|             bad=copy.deepcopy(r2); bad['evidence'][key]=value
#|             bad['sha256']=digest({k:v for k,v in bad.items() if k!='sha256'})
#|             assert not verify_report(bad,j2)
#|         bad=copy.deepcopy(r2); bad['evidence']['outer_proof']={'rule':'leaf','proof':real_certificate(['1'],{'kind':'ray','lower':'0'})}
#|         bad['sha256']=digest({k:v for k,v in bad.items() if k!='sha256'})
#|         assert not verify_report(bad,j2)
#|     neg=solve_job(job(pt([-1,0,1])))
#|     assert neg['verdict']=='DISPROVED' and verify_report(neg)
#|     return {'discovered_map':plist(h),'first_degree':len(pt(j['coefficients']))-1,
#|             'second_degree':len(pt(j2['coefficients']))-1,
#|             'learned_map_reused_without_discovery':True,
#|             'identity_range_and_child_attacks_rejected':4,
#|             'negative_witness_replayed':True,'RH':'UNRESOLVED'}
#| 
#| 
#| _gi13_previous_main=main
#| 
#| 
#| def main():
#|     if gi12_sys.argv[1:]==['--abstraction-test']:
#|         print(json.dumps(gi13_selftest(),indent=2)); return 0
#|     if gi12_sys.argv[1:2]==['--abstract']:
#|         p=argparse.ArgumentParser(description='Agent GI 13 polynomial abstraction')
#|         p.add_argument('--abstract',required=True)
#|         p.add_argument('--memory',default='gi13_language')
#|         p.add_argument('--out',default='gi13_proof.json')
#|         a=p.parse_args()
#|         root=Path(a.memory); root.mkdir(parents=True,exist_ok=True)
#|         j=gi12_read(Path(a.abstract)); r=gi13_solve(j,gi13_load_memory(root))
#|         if not verify_report(r,j):
#|             raise RuntimeError('proof replay failed')
#|         gi12_write(Path(a.out),r)
#|         gi12_write(root/(r['sha256']+'.json'),r)
#|         print(r['verdict']); return 0
#|     return _gi13_previous_main()
#| 
#| # END AGENT GI 13.0
#| 
#| 
#| 
#| # ============================================================
#| # AGENT GI v13: GENERALIZED INTEGRAL ORDER GEOMETRY
#| # Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| # The original 11.0 kernel and report schema are retained.
#| # New certificates reconstruct all obligations from the original claim.
#| # ============================================================
#| GIO_SCOPES = {
#|  'integral_order':'Global half-line integral order for compact rational atomic/piecewise-constant scalar sources, or integer-rate exponential sums.',
#|  'integral_depth':'Minimum order in a bounded search, or a certified lower bound; never an infinite-depth inference.',
#|  'integral_matrix':'All principal minors of the integrated symmetric matrix source on the half-line.',
#|  'integral_repair':'Optimal or bracketed nonnegative mass at a fixed location beyond compact support; continuous thresholds.',
#|  'integral_boundary':'Full-line nonnegative potential for compact scalar sources; sufficient premise for positive convolution, not a PDE proof.',
#|  'integral_recovery':'Exact distributional source recovery on the open half-line, with origin atom recorded separately.',
#|  'integral_semigroup':'Exact compact-source piecewise polynomial identity I_j I_k = I_(j+k).',
#|  'integral_dual':'Exact compact-source polynomial pairing, curvature floor and integrated positivity; boundary jets must vanish.',
#| }
#| SCOPES.update(GIO_SCOPES)
#| _gio_old_solve=solve_job
#| _gio_old_evidence=evidence_verdict
#| _gio_old_examples=example_jobs
#| _gio_old_selftest=selftest
#| _gio_old_main=main
#| 
#| def gio_k(j,field='order',minimum=1):
#|     k=j[field]
#|     if type(k)!=int or not minimum<=k<=32: raise ValueError('order outside 1..32 (depth includes zero)')
#|     return k
#| 
#| def gio_dom(l,r): return {'kind':'interval','lower':str(l),'upper':str(r)}
#| 
#| def gio_piece(A,D,k,t):
#|     p=()
#|     for x,w in A:
#|         if x>t: p=pa(p,ps(pw((x,F(-1)),k-1),w/factorial(k-1)))
#|     for l,r,w in D:
#|         if r>t: p=pa(p,ps(pw((r,F(-1)),k),w/factorial(k)))
#|         if l>t: p=pa(p,ps(pw((l,F(-1)),k),-w/factorial(k)))
#|     return p
#| 
#| def gio_compact(j):
#|     if j.get('source','compact')!='compact': raise ValueError('compact source required')
#|     A,D=state(j.get('atoms',[]),j.get('densities',[]))
#|     if len(A)+len(D)>256: raise ValueError('source budget exceeded')
#|     return A,D
#| 
#| def gio_specs(j,k,full=False):
#|     if j.get('source','compact')=='exponential':
#|         if full: raise ValueError('full-line exponential not supported')
#|         p=()
#|         for rate,w in j['density']:
#|             if type(rate)!=int or not 1<=rate<=128: raise ValueError('integer decay in 1..128 required')
#|             p=pa(p,(F(0),)*rate+(Q(w)/rate**k,))
#|         return [(p,gio_dom(0,1))]
#|     if j.get('source','compact')!='compact': raise ValueError('unknown source')
#|     A,D=gio_compact(j); ks=knots(A,D)
#|     if k==0:
#|         if full: raise ValueError('full-line order zero not supported')
#|         # A nonnegative measure iff its aggregated atoms and interval densities are nonnegative.
#|         return [((sum(w for x,w in A if x==z),),gio_dom(0,1)) for z in ks]+[((sum(w for l,r,w in D if l<(a+b)/2<r),),gio_dom(0,1)) for a,b in zip(ks,ks[1:])]
#|     out=[(gio_piece(A,D,k,(a+b)/2),gio_dom(a,b)) for a,b in zip(ks,ks[1:])]
#|     if full: out.append((pcompose(gio_piece(A,D,k,F(-1)),(F(0),F(-1))),{'kind':'ray','lower':'0'}))
#|     # Beyond the final knot the potential vanishes. For k=1 the convention
#|     # is strictly q>a; interval endpoint checks include both one-sided limits.
#|     return out
#| 
#| def gio_cert(specs):
#|     checks=[]
#|     for i,(p,d) in enumerate(specs):
#|         c=real_certificate(plist(p),d)
#|         if c is None: continue
#|         if c['mode']=='negative': return {'negative':i,'checks':[c]}
#|         checks.append(c)
#|     return {'checks':checks} if len(checks)==len(specs) else None
#| 
#| def gio_replay(specs,c):
#|     def match(i,r):
#|         p,d=specs[i]
#|         return pt(r['coefficients'])==pt(p) and r['domain']==d and verify_real(r)
#|     if set(c)=={'negative','checks'}:
#|         i=c['negative']; rs=c['checks']
#|         if type(i)==int and 0<=i<len(specs) and len(rs)==1 and rs[0]['mode']=='negative' and match(i,rs[0]): return 'DISPROVED'
#|     elif set(c)=={'checks'}:
#|         rs=c['checks']
#|         if len(rs)==len(specs) and all(r['mode']!='negative' and match(i,r) for i,r in enumerate(rs)): return 'PROVED'
#|     return None
#| 
#| def gio_det(M):
#|     if not M: return (F(1),)
#|     p=()
#|     for i,v in enumerate(M[0]):
#|         p=pa(p,ps(pm(v,gio_det([r[:i]+r[i+1:] for r in M[1:]])),(-1)**i))
#|     return p
#| 
#| def gio_matrix_specs(j):
#|     k=gio_k(j); n=j['dimension']
#|     if type(n)!=int or not 1<=n<=4: raise ValueError('matrix dimension 1..4')
#|     A=[]
#|     if len(j['atoms'])>64: raise ValueError('matrix source budget exceeded')
#|     for x,m in j['atoms']:
#|         x=Q(x); m=matrix_q(m)
#|         if x<0 or len(m)!=n: raise ValueError('invalid matrix atom')
#|         A.append((x,m))
#|     ks=sorted({F(0),*(x for x,m in A)}); specs=[]
#|     for l,r in zip(ks,ks[1:]):
#|         M=[[gio_piece([(x,m[i][h]) for x,m in A],[],k,(l+r)/2) for h in range(n)] for i in range(n)]
#|         for sz in range(1,n+1):
#|             for ids in itertools.combinations(range(n),sz):
#|                 specs.append((gio_det([[M[i][h] for h in ids] for i in ids]),gio_dom(l,r)))
#|     return specs
#| 
#| def gio_repair_specs(j,c):
#|     k=gio_k(j,minimum=2); A,D=gio_compact(j); R=Q(j['location'])
#|     if R<=max(knots(A,D)) or c<0: raise ValueError('repair location must be beyond support; mass nonnegative')
#|     return gio_specs({'atoms':[[str(x),str(w)] for x,w in A]+[[str(R),str(c)]], 'densities':[[str(l),str(r),str(w)] for l,r,w in D]},k)
#| 
#| def gio_repair_candidate(j):
#|     # Discover rational stationary points for low-order pieces. For higher
#|     # degrees use certified bisection; a candidate never substitutes for replay.
#|     k=gio_k(j,minimum=2); A,D=gio_compact(j); R=Q(j['location']); ks=knots(A,D)
#|     if R<=max(ks): raise ValueError('repair location must be beyond support')
#|     best=F(0)
#|     for l,r in zip(ks,ks[1:]):
#|         p=gio_piece(A,D,k,(l+r)/2)
#|         n=pa(pm((R,F(-1)),pd(p)),ps(p,k-1)); xs=[l,r]
#|         if len(n)==2:
#|             x=-n[0]/n[1]
#|             if l<x<r: xs.append(x)
#|         for x in xs: best=max(best,-factorial(k-1)*pe(p,x)/(R-x)**(k-1))
#|     return best
#| 
#| def gio_repair(j):
#|     A,D=gio_compact(j); steps=j.get('steps',16)
#|     if type(steps)!=int or not 0<=steps<=64: raise ValueError('repair steps outside 0..64')
#|     lo=F(0); lc=None
#|     def cert(x): return gio_cert(gio_repair_specs(j,x))
#|     u=gio_repair_candidate(j); uc=cert(u)
#|     if uc is not None and 'negative' not in uc:
#|         # The rational candidate came from a threshold evaluation. Recompute
#|         # its witness in verifier; a zero mass needs no negative witness.
#|         return {'lower':str(u),'upper':str(u),'upper_proof':uc,'lower_proof':None,'mode':'candidate'}
#|     hi=sum(max(-w,F(0)) for x,w in A)+sum(max(-w,F(0))*(r-l) for l,r,w in D)
#|     hc=cert(hi)
#|     if hc is None or 'negative' in hc: return None
#|     for _ in range(steps):
#|         m=(lo+hi)/2; c=cert(m)
#|         if c is None: break
#|         if 'negative' in c: lo,lc=m,c
#|         else: hi,hc=m,c
#|     return {'lower':str(lo),'upper':str(hi),'upper_proof':hc,'lower_proof':lc,'mode':'bracket'}
#| 
#| def gio_dual(j):
#|     k=gio_k(j); A,D=gio_compact(j); p=pt(j['phi']); floor=Q(j.get('floor',0)); R=max(knots(A,D))
#|     if floor<0 or any(p[i] for i in range(min(k,len(p)))): raise ValueError('nonnegative floor and vanishing boundary jets required')
#|     d=p
#|     for _ in range(k): d=pd(d)
#|     def integrate(p,l,r): return sum(c*(r**(i+1)-l**(i+1))/(i+1) for i,c in enumerate(p))
#|     lhs=sum(w*pe(p,x) for x,w in A)+sum(w*integrate(p,l,r) for l,r,w in D)
#|     ks=knots(A,D); rhs=sum(integrate(pm(d,gio_piece(A,D,k,(l+r)/2)),l,r) for l,r in zip(ks,ks[1:]))
#|     mass=sum(integrate(gio_piece(A,D,k,(l+r)/2),l,r) for l,r in zip(ks,ks[1:]))
#|     specs=gio_specs(j,k)+([(pa(d,(-floor,)),gio_dom(0,R))] if R>0 else [])
#|     return specs, {'pairing':str(lhs),'integrated_pairing':str(rhs),'potential_mass':str(mass),'lower_bound':str(floor*mass)}, lhs==rhs and lhs>=floor*mass
#| 
#| def gio_recovery(j):
#|     k=gio_k(j); A,D=gio_compact(j); ks=knots(A,D)
#|     pieces=[gio_piece(A,D,k,(l+r)/2) for l,r in zip(ks,ks[1:])]
#|     def diff(p,n):
#|         for _ in range(n): p=pd(p)
#|         return p
#|     densities=[]; atoms=[]
#|     for i,(l,r) in enumerate(zip(ks,ks[1:])):
#|         v=ps(diff(pieces[i],k),(-1)**k)
#|         expected=sum(w for a,b,w in D if a<(l+r)/2<b)
#|         if v!=pt([expected]): raise ArithmeticError('density reconstruction failed')
#|         densities.append([str(l),str(r),str(expected)])
#|         # All lower derivative jumps must vanish, or additional delta
#|         # derivatives would occur in the recovered distribution.
#|         right=pieces[i+1] if i+1<len(pieces) else ()
#|         for n in range(k-1):
#|             if pe(diff(right,n),r)!=pe(diff(pieces[i],n),r): raise ArithmeticError('unexpected lower derivative jump')
#|         jump=(-1)**k*(pe(diff(right,k-1),r)-pe(diff(pieces[i],k-1),r))
#|         if jump!=sum(w for x,w in A if x==r): raise ArithmeticError('atomic reconstruction failed')
#|         if jump: atoms.append([str(r),str(jump)])
#|     return {'knots':[str(x) for x in ks],'potential_pieces':[plist(p) for p in pieces], 'recovered_atoms':atoms,'recovered_densities':densities,'origin_atom_side_information':str(sum(w for x,w in A if x==0))}
#| 
#| def gio_semigroup(j):
#|     k=gio_k(j); h=gio_k(j,'iterations'); A,D=gio_compact(j); ks=knots(A,D)
#|     if k+h>32: raise ValueError('combined order exceeds 32')
#|     pieces=[gio_piece(A,D,k,(l+r)/2) for l,r in zip(ks,ks[1:])]
#|     for _ in range(h):
#|         tail=F(0); next_pieces=[]
#|         for i in reversed(range(len(pieces))):
#|             p=pieces[i]; l,r=ks[i:i+2]; primitive=pt([0]+[-c/(n+1) for n,c in enumerate(p)])
#|             q=pa(primitive,(tail-pe(primitive,r),)); next_pieces.append(q); tail=pe(q,l)
#|         pieces=list(reversed(next_pieces))
#|     direct=[gio_piece(A,D,k+h,(l+r)/2) for l,r in zip(ks,ks[1:])]
#|     if pieces!=direct: raise ArithmeticError('semigroup reconstruction failed')
#|     return {'knots':[str(x) for x in ks],'composed_pieces':[plist(p) for p in pieces],'direct_pieces':[plist(p) for p in direct]}
#| 
#| def gio_produce(j):
#|     kind=j['kind']
#|     if kind in ('integral_order','integral_boundary'): return gio_cert(gio_specs(j,gio_k(j),kind=='integral_boundary'))
#|     if kind=='integral_recovery': return gio_recovery(j)
#|     if kind=='integral_semigroup': return gio_semigroup(j)
#|     if kind=='integral_matrix': return gio_cert(gio_matrix_specs(j))
#|     if kind=='integral_repair': return gio_repair(j)
#|     if kind=='integral_dual':
#|         specs,values,ok=gio_dual(j); c=gio_cert(specs)
#|         if c is None or 'negative' in c or not ok: return None
#|         return {'proof':c,'values':values}
#|     if kind=='integral_depth':
#|         K=gio_k(j,'max_order',0); rows=[]
#|         for k in range(K+1):
#|             c=gio_cert(gio_specs(j,k))
#|             if c is None: break
#|             rows.append(c)
#|             if 'negative' not in c: break
#|         return {'orders':rows} if rows else None
#| 
#| def evidence_verdict(j,c):
#|     kind=j['kind']
#|     if kind not in GIO_SCOPES: return _gio_old_evidence(j,c)
#|     if kind in ('integral_order','integral_boundary'): return gio_replay(gio_specs(j,gio_k(j),kind=='integral_boundary'),c)
#|     if kind=='integral_recovery': return 'PROVED' if c==gio_recovery(j) else None
#|     if kind=='integral_semigroup': return 'PROVED' if c==gio_semigroup(j) else None
#|     if kind=='integral_matrix': return gio_replay(gio_matrix_specs(j),c)
#|     if kind=='integral_dual':
#|         specs,values,ok=gio_dual(j)
#|         if ok and c['values']==values and gio_replay(specs,c['proof'])=='PROVED': return 'PROVED'
#|     if kind=='integral_depth':
#|         rows=c['orders']; K=gio_k(j,'max_order',0)
#|         if not 1<=len(rows)<=K+1: return None
#|         v=[gio_replay(gio_specs(j,k),r) for k,r in enumerate(rows)]
#|         if v==['DISPROVED']*(len(v)-1)+['PROVED']: return 'CERTIFIED_ORDER_DEPTH'
#|         if all(x=='DISPROVED' for x in v): return 'CERTIFIED_DEPTH_LOWER_BOUND'
#|     if kind=='integral_repair':
#|         lo,hi=Q(c['lower']),Q(c['upper'])
#|         if not 0<=lo<=hi or gio_replay(gio_repair_specs(j,hi),c['upper_proof'])!='PROVED': return None
#|         if c['mode']=='candidate' and lo==hi==gio_repair_candidate(j) and c['lower_proof'] is None: return 'CERTIFIED_OPTIMAL_REPAIR'
#|         if c['mode']=='bracket' and (lo==0 and c['lower_proof'] is None or gio_replay(gio_repair_specs(j,lo),c['lower_proof'])=='DISPROVED'):
#|             return 'CERTIFIED_OPTIMAL_REPAIR' if lo==hi else 'CERTIFIED_REPAIR_BRACKET'
#|     return None
#| 
#| def solve_job(j):
#|     if j['kind'] not in GIO_SCOPES: return _gio_old_solve(j)
#|     c=gio_produce(j); v='UNRESOLVED' if c is None else evidence_verdict(j,c)
#|     if v is None: raise RuntimeError('generalized verifier rejected generated evidence')
#|     r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[j['kind']],'verdict':v,'evidence':c}
#|     return {**r,'sha256':digest(r)}
#| 
#| def gio_examples():
#|     return [
#|       ('gio_depth_8',{'kind':'integral_depth','source':'exponential','density':[[1,1],[2,-512],[3,6561]],'max_order':10}),
#|       ('gio_depth_lower',{'kind':'integral_depth','atoms':[[1,-1]],'max_order':4}),
#|       ('gio_tent',{'kind':'integral_order','atoms':[[1,1],[2,-2],[3,1]],'order':2}),
#|       ('gio_heat_boundary_failure',{'kind':'integral_boundary','atoms':[[1,-2],[2,1]],'order':2}),
#|       ('gio_heat_boundary_pass',{'kind':'integral_boundary','atoms':[[1,1],[2,-2],[3,1]],'order':2}),
#|       ('gio_repair_exact',{'kind':'integral_repair','atoms':[[1,-4],[2,-4],[3,4],[4,-1]],'order':3,'location':5}),
#|       ('gio_matrix_pass',{'kind':'integral_matrix','dimension':2,'order':2,'atoms':[[1,[[1,1],[1,1]]],[2,[[-2,-2],[-2,-2]]],[3,[[1,1],[1,1]]]]}),
#|       ('gio_matrix_fail',{'kind':'integral_matrix','dimension':2,'order':2,'atoms':[[1,[[1,2],[2,1]]]]}),
#|       ('gio_dual',{'kind':'integral_dual','atoms':[[1,1],[2,-2],[3,1]],'order':2,'phi':[0,0,1],'floor':2}),
#|       ('gio_repair_bracket',{'kind':'integral_repair','atoms':[[1,0],[2,5],[3,1],[4,-4]],'order':4,'location':5,'steps':12}),
#|       ('gio_recovery',{'kind':'integral_recovery','order':5,'atoms':[[0,-100],[1,3],[2,-2]],'densities':[[0,2,1],[1,3,-3]]}),
#|       ('gio_semigroup',{'kind':'integral_semigroup','order':3,'iterations':4,'atoms':[[1,1],[2,-2],[3,1]],'densities':[[0,2,-1]]}),
#|       ('gio_density',{'kind':'integral_order','order':2,'densities':[[0,1,1],[1,2,-2],[2,3,1]]}),
#|     ]
#| 
#| def example_jobs(N=1000): return _gio_old_examples(N)+gio_examples()
#| 
#| def gio_selftest():
#|     import copy
#|     reports=run_jobs(gio_examples()); expected=['CERTIFIED_ORDER_DEPTH','CERTIFIED_DEPTH_LOWER_BOUND','PROVED','DISPROVED','PROVED','CERTIFIED_OPTIMAL_REPAIR','PROVED','DISPROVED','PROVED','CERTIFIED_REPAIR_BRACKET','PROVED','PROVED','PROVED']
#|     assert [r['verdict'] for r in reports.values()]==expected
#|     assert reports['gio_repair_exact']['evidence']['upper']=='4/15'
#|     assert len(reports['gio_depth_8']['evidence']['orders'])==9
#|     attacks=0
#|     for r in reports.values():
#|         b=copy.deepcopy(r); b['verdict']='PROVED' if b['verdict']!='PROVED' else 'DISPROVED'; assert not verify_report(rehash(b)); attacks+=1
#|         b=copy.deepcopy(r); b['claim']['kind']='integral_matrix' if r['claim']['kind']!='integral_matrix' else 'integral_dual'; b['scope']=SCOPES[b['claim']['kind']]; assert not verify_report(rehash(b)); attacks+=1
#|     # Change meaningful evidence, then rehash: a valid checksum is not enough.
#|     for name,fn in [('gio_repair_exact',lambda e:e.update(upper='1/4',lower='1/4')),('gio_depth_8',lambda e:e['orders'].pop(0)),('gio_dual',lambda e:e['values'].update(pairing='999')),('gio_tent',lambda e:e['checks'].pop()),('gio_matrix_pass',lambda e:e['checks'].pop()),('gio_recovery',lambda e:e.update(origin_atom_side_information='0')),('gio_semigroup',lambda e:e['direct_pieces'].pop()),('gio_repair_bracket',lambda e:e.update(lower='2'))]:
#|         b=copy.deepcopy(reports[name]); fn(b['evidence']); assert not verify_report(rehash(b)); attacks+=1
#|     for k in range(1,13):
#|         j={'kind':'integral_depth','source':'exponential','density':[[1,1],[2,-2**(k+1)],[3,3**k]],'max_order':k}
#|         r=solve_job(j); assert verify_report(r,j) and r['verdict']=='CERTIFIED_ORDER_DEPTH' and len(r['evidence']['orders'])==k+1
#|         reports['gio_family_'+str(k)]=r
#|     rng=random.Random(1200); identity_checks=0
#|     for i in range(50):
#|         A=[[rng.randrange(5),rng.randint(-5,5)] for _ in range(5)]
#|         D=[[0,2,rng.randint(-5,5)],[1,4,rng.randint(-5,5)]]
#|         k=rng.randint(1,6)
#|         for kind,extra in [('integral_recovery',{}),('integral_semigroup',{'iterations':rng.randint(1,5)})]:
#|             j={'kind':kind,'order':k,'atoms':A,'densities':D,**extra}
#|             r=solve_job(j); assert verify_report(r,j) and r['verdict']=='PROVED'; identity_checks+=1
#|             reports['gio_random_'+kind+'_'+str(i)]=r
#|     return {'reports':reports,'summary':{'random_identity_checks':identity_checks,'generalized_reports':len(reports),'rehash_attacks_rejected':attacks,'verdicts':dict(Counter(r['verdict'] for r in reports.values()))}}
#| 
#| def selftest(N=1000,random_trials=120):
#|     # The inherited selftest expects exactly its original example names.
#|     global example_jobs
#|     expanded=example_jobs
#|     try:
#|         example_jobs=_gio_old_examples
#|         d=_gio_old_selftest(N,random_trials)
#|     finally:
#|         example_jobs=expanded
#|     new=gio_selftest()
#|     d['reports'].update(new['reports'])
#|     d['summary']['version']='13'
#|     d['summary']['generalized_order']=new['summary']
#|     d['summary']['strategy']=gi121_selftest()
#|     d['summary']['abstraction']=gi13_selftest()
#|     d['summary']['rh_analysis']=rh_analysis_selftest()
#|     return d
#| 
#| 
#| def main():
#|     argv=sys.argv[1:]
#|     if argv==['--version']:
#|         print('Agent GI v13'); return 0
#|     flags=('--integral-demo','--verify-integral')
#|     if any(x in flags or x.startswith('--verify-integral=') for x in argv):
#|         p=argparse.ArgumentParser(description='Agent GI v13 integral geometry')
#|         g=p.add_mutually_exclusive_group(required=True)
#|         g.add_argument('--integral-demo',action='store_true')
#|         g.add_argument('--verify-integral')
#|         p.add_argument('--out',default='gi13_integral_results.json')
#|         a=p.parse_args()
#|         if a.verify_integral:
#|             d=json.loads(Path(a.verify_integral).read_text(encoding='utf-8'))
#|             rs=d['reports']
#|             ok=bool(rs) and all(r['claim']['kind'] in GIO_SCOPES and verify_report(r) for r in rs.values())
#|             print('REPLAY:',ok); return 0 if ok else 2
#|         d=gio_selftest()
#|         Path(a.out).write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
#|         print(json.dumps(d['summary'],indent=2)); return 0
#|     return _gio_old_main()
#| 
#| # Keep exactly one executable entry point, at the end of the file.
#| # ============================================================
#| # AGENT GI v13: CERTIFIED TRANSFER, TAIL GEOMETRY, ABSTRACTION
#| # Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| # ============================================================
#| GI13_EXTRA_SCOPES = {
#|     'integral_atomic_tail': 'Finite/infinite integral order depth classification for finite signed rational atomic measures on the nonnegative half-line; explicit upper bound when finite.',
#|     'integral_abstraction': 'Exact integral cone membership via certified polynomial composition and range inclusion on every compact or exponential potential piece.',
#|     'integral_transfer': 'Positive mixtures of dilations and translations of a compact signed source, with optional order lift; exact source reconstruction and replay of the necessary positivity premise.',
#|     'integral_mellin': 'Exact nonnegative integer moments of compact signed sources and their integral potentials, with the beta-integral multiplier.'
#| }
#| SCOPES.update(GI13_EXTRA_SCOPES)
#| _gi13_extra_solve = solve_job
#| _gi13_extra_evidence = evidence_verdict
#| _gi13_extra_examples = example_jobs
#| _gi13_extra_selftest = selftest
#| _gi13_extra_main = main
#| _gi13_extra_resolution = gi12_resolution
#| 
#| # The rightmost nonzero atom decides whether the order depth is finite.
#| # If it is negative at R>0, the potential is negative immediately left
#| # of R for every k>=1. If positive, choose L<R containing all negative
#| # positive-coordinate atoms, with total negative mass M and rightmost
#| # positive mass P. Then I_k B(a)>=0 for all a>=0 whenever
#| # M*(L/R)^(k-1)<=P. Bernoulli gives a finite rational upper bound:
#| # (R/L)^n >= 1+n*(R/L-1). Origin atoms are invisible for k>=1.
#| 
#| def gi13_atomic_tail(j):
#|     A,D=gio_compact(j)
#|     if D: raise ValueError('atomic sources only')
#|     totals={}
#|     for x,w in A: totals[x]=totals.get(x,F(0))+w
#|     A=sorted((x,w) for x,w in totals.items() if w)
#|     active=[(x,w) for x,w in A if x>0]
#|     base={'aggregated':[[str(x),str(w)] for x,w in A]}
#|     if all(w>=0 for x,w in A):
#|         return {**base,'rule':'nonnegative_measure','upper_order':0}
#|     if not active:
#|         return {**base,'rule':'origin_only','upper_order':1}
#|     R,P=active[-1]
#|     if P<0:
#|         L=active[-2][0] if len(active)>1 else F(0)
#|         return {**base,'rule':'negative_tail','witness':str((L+R)/2)}
#|     neg=[(x,-w) for x,w in active if w<0]
#|     if not neg:
#|         return {**base,'rule':'nonnegative_open_halfline','upper_order':1}
#|     L=max(x for x,w in neg); M=sum(w for x,w in neg)
#|     n=max(0,((M/P-1)/(R/L-1)).__ceil__())
#|     # Prefer a sharp geometric sufficient bound when cheap; otherwise
#|     # use the unbounded Bernoulli rule without expanding giant powers.
#|     ratio=R/L; power=F(1); method='bernoulli'
#|     for i in range(min(n,128)+1):
#|         if P*power>=M:
#|             n=i; method='geometric'; break
#|         power*=ratio
#|     if method=='bernoulli' and P*(1+n*(ratio-1))<M: raise ArithmeticError('tail bound')
#|     return {**base,'rule':'positive_tail','upper_order':n+1,
#|             'R':str(R),'L':str(L),'P':str(P),'M':str(M),'method':method}
#| 
#| # Exact integer Mellin moments of the integrated compact source:
#| # int a^m I_k B(a) da = m!/(m+k)! int q^(m+k) dB(q).
#| # Valid for signed finite compact sources (including origin atoms).
#| 
#| def gi13_integral_mellin(j):
#|     k=gio_k(j); A,D=gio_compact(j); m=j['moment']
#|     if type(m)!=int or not 0<=m<=128: raise ValueError('moment 0..128')
#|     n=m+k
#|     source=sum(w*x**n for x,w in A)+sum(w*(r**(n+1)-l**(n+1))/(n+1) for l,r,w in D)
#|     ks=knots(A,D); actual=F(0)
#|     for l,r in zip(ks,ks[1:]):
#|         p=gio_piece(A,D,k,(l+r)/2)
#|         actual+=sum(c*(r**(i+m+1)-l**(i+m+1))/(i+m+1) for i,c in enumerate(p))
#|     multiplier=F(factorial(m),factorial(n))
#|     if actual!=multiplier*source: raise ArithmeticError('Mellin moment mismatch')
#|     return {'moment':m,'source_moment':str(source),'multiplier':str(multiplier),
#|             'potential_moment':str(actual)}
#| 
#| # For a pushforward q -> d*q+t with d>0 and t>=0,
#| # I_k B_new(a)=d^(k-1) I_k B((a-t)/d).
#| # A positive weighted mixture preserves order. Positive translations
#| # require full-line positivity, not merely a>=0. Higher orders follow
#| # by positive integration. Piecewise-constant densities scale by 1/d.
#| 
#| def gi13_transfer_data(j):
#|     A,D=gio_compact(j); k=gio_k(j); h=gio_k(j,'target_order')
#|     if h<k: raise ValueError('order reduction is not a positive rule')
#|     terms=j['terms']
#|     if type(terms)!=list or not 1<=len(terms)<=64: raise ValueError('mixture size 1..64')
#|     AA=[]; DD=[]; full=False
#|     for term in terms:
#|         w,d,t=map(Q,term)
#|         if w<0 or d<=0 or t<0: raise ValueError('invalid positive affine map')
#|         if not w: continue
#|         full=full or t>0
#|         AA.extend([str(d*x+t),str(w*v)] for x,v in A)
#|         DD.extend([str(d*l+t),str(d*r+t),str(w*v/d)] for l,r,v in D)
#|     if len(AA)+len(DD)>256: raise ValueError('transferred source budget exceeded')
#|     src={'kind':'integral_boundary' if full else 'integral_order','order':k,
#|          'atoms':[[str(x),str(w)] for x,w in A], 'densities':[list(map(str,z)) for z in D]}
#|     dst={'kind':'integral_order','order':h,'atoms':AA,'densities':DD}
#|     return src,dst
#| 
#| # Learn only from reverified reports. Definitions are hints, not axioms.
#| # Geometry-specific compositions can feed the existing abstraction engine.
#| _gi13_basic_memory = gi13_load_memory
#| 
#| def gi13_load_memory(root):
#|     out=dict.fromkeys(_gi13_basic_memory(root))
#|     if root is None: return tuple(out)
#|     for path in sorted(Path(root).glob('*.json')):
#|         try:
#|             r=gi12_read(path)
#|             if 'role' in r: r=r.get('result') or {}
#|             if r.get('verdict')!='PROVED' or r['claim']['kind']!='integral_abstraction' or not verify_report(r): continue
#|             for tree in r['evidence']['trees']:
#|                 for h in gi13_maps(tree):
#|                     out[h]=None
#|                     if len(out)>=GI13_MEMORY: return tuple(out)
#|         except (OSError,ValueError,TypeError,KeyError,AttributeError,ArithmeticError): continue
#|     return tuple(out)
#| 
#| def gi13_integral_abstract(j,learned=(),discover=True):
#|     specs=gio_specs(j,gio_k(j)); trees=[]
#|     for i,(p,d) in enumerate(specs):
#|         t=gi13_build(p,d,learned,discover=discover)
#|         if t is None:
#|             c=real_certificate(plist(p),d)
#|             if c is not None and c['mode']=='negative':
#|                 return {'counterexample':{'negative':i,'checks':[c]}}
#|             return None
#|         trees.append(t)
#|     return {'trees':trees}
#| 
#| def gi13_extra_produce(j):
#|     kind=j['kind']
#|     if kind=='integral_atomic_tail': return gi13_atomic_tail(j)
#|     if kind=='integral_mellin': return gi13_integral_mellin(j)
#|     if kind=='integral_transfer':
#|         src,dst=gi13_transfer_data(j)
#|         r=solve_job(src)
#|         if r['verdict']!='PROVED': return None
#|         return {'premise':r,'conclusion':dst}
#|     if kind=='integral_abstraction':
#|         root=globals().get('GI121_ROOT')
#|         return gi13_integral_abstract(j,gi13_load_memory(root/'records' if root is not None else None))
#|     return None
#| 
#| def evidence_verdict(j,c):
#|     kind=j['kind']
#|     if kind not in GI13_EXTRA_SCOPES: return _gi13_extra_evidence(j,c)
#|     if kind=='integral_atomic_tail':
#|         if c==gi13_atomic_tail(j):
#|             return 'CERTIFIED_INFINITE_DEPTH' if c['rule']=='negative_tail' else 'CERTIFIED_DEPTH_UPPER_BOUND'
#|     elif kind=='integral_mellin':
#|         if c==gi13_integral_mellin(j): return 'PROVED'
#|     elif kind=='integral_transfer':
#|         src,dst=gi13_transfer_data(j)
#|         if set(c)=={'premise','conclusion'} and c['conclusion']==dst and c['premise']['verdict']=='PROVED' and verify_report(c['premise'],src): return 'PROVED'
#|     elif kind=='integral_abstraction':
#|         specs=gio_specs(j,gio_k(j))
#|         if set(c)=={'counterexample'}:
#|             if gio_replay(specs,c['counterexample'])=='DISPROVED': return 'DISPROVED'
#|         elif set(c)=={'trees'} and len(c['trees'])==len(specs) and all(gi13_verify_tree(p,d,t) for (p,d),t in zip(specs,c['trees'])): return 'PROVED'
#|     return None
#| 
#| def solve_job(j):
#|     if j['kind'] not in GI13_EXTRA_SCOPES: return _gi13_extra_solve(j)
#|     c=gi13_extra_produce(j)
#|     v='UNRESOLVED' if c is None else evidence_verdict(j,c)
#|     if v is None: raise RuntimeError('new geometry certificate rejected')
#|     r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[j['kind']], 'verdict':v,'evidence':c}
#|     return {**r,'sha256':digest(r)}
#| 
#| def gi12_resolution(config,row):
#|     # Lower bounds on depth and repair brackets can be improved in future
#|     # rounds. Do not treat them as an exact depth/repair resolution.
#|     r=row.get('result')
#|     if isinstance(r,dict) and r.get('verdict') in ('CERTIFIED_DEPTH_LOWER_BOUND','CERTIFIED_REPAIR_BRACKET'): return {}
#|     return _gi13_extra_resolution(config,row)
#| 
#| # Research proposals are auxiliary, never target promotion. Increase
#| # repair precision and use tail certificates to guide depth search.
#| def gi13_geometry_discover(config,stage):
#|     if config['mode']!='job': return
#|     j=config['job']; kind=j['kind']
#|     if kind=='integral_depth' and j.get('source','compact')=='compact' and not j.get('densities'):
#|         t={'kind':'integral_atomic_tail','atoms':j.get('atoms',[])}
#|         yield {'role':'auxiliary','job':t}
#|         e=gi13_atomic_tail(t)
#|         if 'upper_order' in e and e['upper_order']<=32:
#|             yield {'role':'auxiliary','job':{**j,'max_order':e['upper_order']}}
#|     elif kind=='integral_repair':
#|         steps=min(64,max(j.get('steps',16),16+stage*4))
#|         if steps!=j.get('steps',16):
#|             yield {'role':'auxiliary','job':{**j,'steps':steps}}
#|     elif kind=='integral_order':
#|         yield {'role':'auxiliary','job':{**j,'kind':'integral_abstraction'}}
#| 
#| GI12_DISCOVERERS.append(gi13_geometry_discover)
#| 
#| def gi13_extra_examples():
#|     tent=[[1,1],[2,-2],[3,1]]
#|     return [
#|         ('gi13_tail_finite',{'kind':'integral_atomic_tail','atoms':[[1,-100],[2,1]]}),
#|         ('gi13_tail_infinite',{'kind':'integral_atomic_tail','atoms':[[1,100],[2,-1]]}),
#|         ('gi13_tail_origin',{'kind':'integral_atomic_tail','atoms':[[0,-1]]}),
#|         ('gi13_tail_cancel',{'kind':'integral_atomic_tail','atoms':[[2,-3],[2,3],[1,1]]}),
#|         ('gi13_mellin',{'kind':'integral_mellin','order':3,'moment':4,'atoms':tent,'densities':[[0,2,-1]]}),
#|         ('gi13_transfer',{'kind':'integral_transfer','order':2,'target_order':4,'atoms':tent,'terms':[[2,3,1],['1/2',2,0]]}),
#|         ('gi13_transfer_refused',{'kind':'integral_transfer','order':2,'target_order':2,'atoms':[[1,-2],[2,1]],'terms':[[1,1,1]]}),
#|         ('gi13_integral_abstract',{'kind':'integral_abstraction','order':2,'source':'exponential','density':[[2,4],[3,-18],[4,16],[4,16],[5,-50],[6,36]]}),
#|         ('gi13_integral_abstract_fail',{'kind':'integral_abstraction','order':2,'atoms':[[2,-1]]})]
#| 
#| def example_jobs(N=1000): return _gi13_extra_examples(N)+gi13_extra_examples()
#| 
#| def gi13_extra_selftest():
#|     import copy,tempfile
#|     reports=run_jobs(gi13_extra_examples())
#|     expected=['CERTIFIED_DEPTH_UPPER_BOUND','CERTIFIED_INFINITE_DEPTH','CERTIFIED_DEPTH_UPPER_BOUND','CERTIFIED_DEPTH_UPPER_BOUND','PROVED','PROVED','UNRESOLVED','PROVED','DISPROVED']
#|     assert [r['verdict'] for r in reports.values()]==expected
#|     assert reports['gi13_tail_finite']['evidence']['upper_order']==8
#|     assert reports['gi13_tail_origin']['evidence']['upper_order']==1
#|     assert reports['gi13_tail_cancel']['evidence']['upper_order']==0
#|     r=reports['gi13_transfer']; dst=r['evidence']['conclusion']
#|     assert solve_job(dst)['verdict']=='PROVED'
#|     attacks=0
#|     for name,field,value in [('gi13_tail_finite','upper_order',1),('gi13_tail_infinite','witness','0'),('gi13_mellin','multiplier','1'),('gi13_transfer','conclusion',{}),('gi13_integral_abstract','trees',[])]:
#|         b=copy.deepcopy(reports[name]); b['evidence'][field]=value
#|         assert not verify_report(rehash(b)); attacks+=1
#|     # Construct potential p(y)=h(y)+h(y)^3, h(y)=(y^2-y)^2.
#|     # Multiplication by rate^2 reverses the second integral on exponentials.
#|     h=pt([0,0,1,-2,1]); p=pa(h,pw(h,3))
#|     j={'kind':'integral_abstraction','source':'exponential','order':2,
#|        'density':[[i,str(c*i*i)] for i,c in enumerate(p) if c]}
#|     r=solve_job(j); assert verify_report(r,j) and r['verdict']=='PROVED'
#|     assert r['evidence']['trees'][0]['rule']=='compose'
#|     reports['gi13_geometry_language']=r
#|     with tempfile.TemporaryDirectory() as root:
#|         gi12_write(Path(root)/'geometry.json',r)
#|         learned=gi13_load_memory(root); assert h in learned
#|         p2=pa(h,pw(h,5)); j2={**j,'density':[[i,str(c*i*i)] for i,c in enumerate(p2) if c]}
#|         e=gi13_integral_abstract(j2,learned,discover=False)
#|         assert evidence_verdict(j2,e)=='PROVED' and e['trees'][0]['rule']=='compose'
#|         assert pt(e['trees'][0]['inner'])==h
#|     rng=random.Random(13); checks=0
#|     for i in range(30):
#|         A=[[rng.randrange(1,6),rng.randint(-4,4)] for _ in range(6)]
#|         j={'kind':'integral_atomic_tail','atoms':A}; r=solve_job(j)
#|         assert verify_report(r,j)
#|         e=r['evidence']; order=e.get('upper_order')
#|         if order is not None and order<=8:
#|             # For order zero use the depth engine.
#|             z=solve_job({'kind':'integral_depth','atoms':A,'max_order':order})
#|             assert z['verdict']=='CERTIFIED_ORDER_DEPTH'
#|         elif r['verdict']=='CERTIFIED_INFINITE_DEPTH':
#|             a=Q(e['witness']); aa=[(Q(x),Q(w)) for x,w in A]
#|             for k in range(1,9): assert pe(gio_piece(aa,[],k,a),a)<0
#|         j={'kind':'integral_mellin','atoms':A,'densities':[[0,2,-2],[1,4,1]],'order':rng.randint(1,6),'moment':rng.randint(0,8)}
#|         assert verify_report(solve_job(j),j); checks+=1
#|     return {'reports':reports,'summary':{'new_reports':len(reports),'random_mellin_and_tail_cases':checks,'tampered_reports_rejected':attacks,'geometry_to_abstraction_memory':'PASS'}}
#| 
#| def selftest(N=1000,random_trials=120):
#|     # The previous wrapper temporarily restores its own inherited examples.
#|     d=_gi13_extra_selftest(N,random_trials)
#|     new=gi13_extra_selftest(); d['reports'].update(new['reports'])
#|     d['summary']['version']='13'; d['summary']['transfer_and_tail']=new['summary']
#|     return d
#| 
#| def main():
#|     argv=sys.argv[1:]
#|     if argv==['--version']: print('Agent GI v13'); return 0
#|     if argv and argv[0] in ('--geometry-test','--geometry-abstract'):
#|         p=argparse.ArgumentParser(description='Agent GI v13 geometry research')
#|         g=p.add_mutually_exclusive_group(required=True)
#|         g.add_argument('--geometry-test',action='store_true'); g.add_argument('--geometry-abstract')
#|         p.add_argument('--memory',default='gi13_language'); p.add_argument('--out',default='gi13_geometry_results.json')
#|         a=p.parse_args()
#|         if a.geometry_test:
#|             d=gi13_extra_selftest(); gi12_write(Path(a.out),d); print(json.dumps(d['summary'],indent=2)); return 0
#|         j=gi12_read(Path(a.geometry_abstract))
#|         if j['kind']!='integral_abstraction': p.error('expected integral_abstraction job')
#|         root=Path(a.memory); root.mkdir(parents=True,exist_ok=True)
#|         c=gi13_integral_abstract(j,gi13_load_memory(root)); v='UNRESOLVED' if c is None else evidence_verdict(j,c)
#|         r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[j['kind']],'verdict':v,'evidence':c}; r['sha256']=digest(r)
#|         if not verify_report(r,j): raise RuntimeError('proof replay failed')
#|         gi12_write(Path(a.out),r)
#|         if v=='PROVED': gi12_write(root/(r['sha256']+'.json'),r)
#|         print(v); return 0
#|     return _gi13_extra_main()
#| 
#| # ============================================================
#| # OPERATING INSTRUCTIONS: AGENT GI v13 (NO VERSION CHANGE)
#| # python agent_gi13.py --version
#| # python agent_gi13.py --selftest
#| # python agent_gi13.py --integral-demo
#| # python agent_gi13.py --geometry-test
#| # python agent_gi13.py --write-examples examples
#| # python agent_gi13.py --geometry-abstract examples/gi13_integral_abstract.json --memory gi13_language
#| # python agent_gi13.py --job examples/gi13_tail_infinite.json --out proof.json
#| # python agent_gi13.py --verify proof.json --expected examples/gi13_tail_infinite.json
#| # python agent_gi13.py --research-job examples/gi13_transfer.json
#| # python agent_gi13.py --strategy-test
#| # python agent_gi13.py --abstraction-test
#| # python agent_gi13.py --rh-analysis
#| # python agent_gi13.py --research all --research-delay 0
#| # Integral orders <=32 for explicit polynomial certification;
#| # atomic tail theorem gives a mathematical bound beyond that limit.
#| # Infinite depth refers to the integral hierarchy, not a prize solution.
#| # Mellin moment jobs certify integer moments, not analytic continuation.
#| # Positive affine transfer is not a claim of physical equivalence.
#| # All learned maps must be independently checked on reuse.
#| # ============================================================
#| 
#| # ============================================================
#| # Agent GI v13: proof-directed arithmetic geometry extension
#| # Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
#| # SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
#| # Append before the sole __main__ guard. No prize route is promoted.
#| # ============================================================
#| PD_SCOPES = {
#|     'lattice_slope': 'Rational Euclidean lattice inclusion, injectivity, squared operator norm, and covolume inequality; finite lattice data only.',
#|     'balanced_lattice': 'Rank-one rational lattice family with a certified fractional basis cover; finite lattice data only.',
#|     'rh_cell_ramp': 'Exact symbolic-log prime-power ramp to integral potential identity on a bounded parameter interval with user-specified cell assignments.',
#|     'rh_error_balance': 'Conditional monomial exponent balance in the four-term error of Corollary M11; not the arithmetic inequality itself.'}
#| SCOPES.update(PD_SCOPES)
#| _pd_solve, _pd_evidence, _pd_main = solve_job, evidence_verdict, main
#| 
#| def pd_need(ok, message):
#|     if not ok: raise ValueError(message)
#| 
#| def pd_det(A):
#|     A = [list(r) for r in A]; n = len(A); d = F(1)
#|     for i in range(n):
#|         k = next((k for k in range(i,n) if A[k][i]), None)
#|         if k is None: return F(0)
#|         if k != i: A[i],A[k] = A[k],A[i]; d = -d
#|         a=A[i][i]; d *= a
#|         for k in range(i+1,n):
#|             t=A[k][i]/a
#|             for j in range(i+1,n): A[k][j] -= t*A[i][j]
#|             A[k][i]=F(0)
#|     return d
#| 
#| def pd_gram(G):
#|     G=matrix_q(G); n=len(G)
#|     pd_need(n<=12,'dimension limit 12')
#|     pd_need(all(pd_det([row[:i] for row in G[:i]])>0 for i in range(1,n+1)), 'metric must be positive definite')
#|     return G
#| 
#| def pd_pull(G,A):
#|     n=len(G); r=len(A[0])
#|     return [[sum(A[u][i]*G[u][v]*A[v][j] for u in range(n) for v in range(n)) for j in range(r)] for i in range(r)]
#| 
#| def pd_strings(A): return [[str(v) for v in r] for r in A]
#| 
#| def pd_slope(j):
#|     S,T=pd_gram(j['source_gram']),pd_gram(j['target_gram']); r,n=len(S),len(T)
#|     A=[list(map(Q,row)) for row in j['map']]; h=Q(j['norm_squared'])
#|     pd_need(len(A)==n and all(len(row)==r and all(v.denominator==1 for v in row) for row in A), 'map must preserve integer lattice coordinates')
#|     pd_need(h>0 and rank_q(A)==r,'positive norm bound and injection required')
#|     P=pd_pull(T,A); R=[[h*S[i][k]-P[i][k] for k in range(r)] for i in range(r)]
#|     cert=psd_certificate(pd_strings(R))
#|     if not verify_psd(cert): raise ArithmeticError('PSD certificate rejected')
#|     # The inherited certificate encodes a matrix counterexample or PSD decomposition.
#|     # Use exact principal minors to avoid depending on producer verdict naming.
#|     psd=all(pd_det([[R[i][k] for k in ix] for i in ix])>=0 for size in range(1,r+1) for ix in itertools.combinations(range(r),size))
#|     ds,di=pd_det(S),pd_det(P)
#|     upper=h**r*ds
#|     if psd and not 0<di<=upper: raise ArithmeticError('determinant inequality failed')
#|     return {'source_determinant':str(ds),'image_determinant':str(di),'upper_image_determinant':str(upper),'norm_bound_valid':psd,'norm_reserve':pd_strings(R),'norm_certificate':cert}
#| 
#| def pd_cover_search(v,w,d,budget=20000):
#|     # Find a fractional basis decomposition of w using exact rational
#|     # elimination. Caratheodory: at most N+1 basis vectors are needed.
#|     # Bounded search may fail; failure is not a proof of impossibility.
#|     N=len(v)
#|     if N>10: return None
#|     cols=[]
#|     for ids in itertools.combinations(range(N),d):
#|         if pd_det([[v[i][k] for i in ids] for k in range(d)]):
#|             cols.append(ids)
#|     tested=0; rhs=[F(1)]+w
#|     for k in range(1,min(N+1,len(cols))+1):
#|         for sub in itertools.combinations(cols,k):
#|             tested+=1
#|             if tested>budget:return None
#|             M=[[F(1)]*k+[rhs[0]]]+[[F(i in ids) for ids in sub]+[w[i]] for i in range(N)]
#|             piv=[]; row=0
#|             for c in range(k):
#|                 p=next((p for p in range(row,len(M)) if M[p][c]),None)
#|                 if p is None:break
#|                 M[row],M[p]=M[p],M[row]; z=M[row][c];M[row]=[x/z for x in M[row]]
#|                 for i in range(len(M)):
#|                     if i!=row:
#|                         z=M[i][c];M[i]=[a-z*b for a,b in zip(M[i],M[row])]
#|                 piv.append(row);row+=1
#|             if len(piv)!=k or any(not any(r[:-1]) and r[-1] for r in M):continue
#|             sol=[M[i][-1] for i in piv]
#|             if all(z>0 for z in sol):return [{'indices':list(ids),'weight':str(z)} for ids,z in zip(sub,sol)]
#|     return None
#| 
#| 
#| def pd_balanced(j):
#|     T=pd_gram(j['target_gram']); d=len(T); rows=j['lines']; N=len(rows)
#|     pd_need(1<=N<=64,'family limit 64')
#|     v=[]; a=[]; h=[]; w=[]; b=[]
#|     for row in rows:
#|         z=list(map(Q,row['vector'])); ai,hi,wi=map(Q,[row['source_squared'],row['norm_squared'],row['weight']])
#|         pd_need(len(z)==d and any(z) and all(x.denominator==1 for x in z),'nonzero integer column required')
#|         pd_need(ai>0 and hi>0 and wi>=0,'invalid positive data')
#|         bi=sum(z[u]*T[u][t]*z[t] for u in range(d) for t in range(d))
#|         pd_need(bi<=ai*hi,'norm bound fails')
#|         v.append(z);a.append(ai);h.append(hi);w.append(wi);b.append(bi)
#|     cover=j.get('bases'); cover=pd_cover_search(v,w,d) if cover is None else cover
#|     pd_need(cover is not None and 1<=len(cover)<=256,'no certified basis cover within budget')
#|     marg=[F(0)]*N; total=F(0); detT=pd_det(T); checks=[]
#|     for item in cover:
#|         ids=item['indices']; z=Q(item['weight'])
#|         pd_need(type(ids)==list and len(ids)==d and len(set(ids))==d and all(type(i)==int and 0<=i<N for i in ids) and z>0,'invalid basis')
#|         A=[[v[i][k] for i in ids] for k in range(d)]; detA=pd_det(A)
#|         pd_need(detA!=0,'dependent basis')
#|         from math import prod
#|         upper=prod(a[i]*h[i] for i in ids)
#|         image=detA**2*detT
#|         pd_need(detT<=image<=upper,'basis volume bound fails')
#|         for i in ids: marg[i]+=z
#|         total+=z;checks.append({'indices':ids,'weight':str(z),'integer_index':str(abs(detA)),'volume_squared_upper':str(upper)})
#|     pd_need(total==1 and marg==w,'basis coverage does not match declared weights')
#|     # Each basis gives det(T) <= product(a_i h_i). Taking the
#|     # weighted sum of logarithms gives the exact mean slope bound.
#|     # No floating-point logarithms or large rational powers are needed.
#|     return {'target_determinant':str(detT),'marginals':list(map(str,marg)),'basis_checks':checks,'rule':'weighted_hadamard_integer_index'}
#| 
#| def pd_cell_ramp(j):
#|     # General finite cell model of Definition M1, not a Frobenius constructor.
#|     q,d=j['q'],j['d']; A=Q(j['max_a']); weights=list(map(Q,j['weights']))
#|     pd_need(type(q)==int and type(d)==int and q!=d and 3<=q<=10000 and 3<=d<=10000 and q%2==d%2==1 and isprime(q) and isprime(d),'two distinct odd primes required')
#|     pd_need(A>0 and 1<=len(weights)<=64 and all(w>0 for w in weights),'positive weights required')
#|     N=int(A/min(weights)); pd_need(N<=10000,'prime-power search limit')
#|     # The caller supplies a cell assignment for every relevant prime power.
#|     # This checks the transform, not the geometric origin of that assignment.
#|     rows=[]; atoms={}; knots={F(0),A}; expected=set()
#|     for p in range(3,N+1,2):
#|         if p==q or not isprime(p): continue
#|         r=p
#|         while r<=N:
#|             chi=0 if r%d==0 else (1 if pow(r%d,(d-1)//2,d)==1 else -1)
#|             if chi!=1:
#|                 key=str(r); expected.add(key)
#|                 c=j['cells'].get(key); pd_need(type(c)==int and 0<=c<len(weights),'missing or invalid cell assignment')
#|                 w=weights[c]; b=(1-chi)*w; z=1/(r*w)
#|                 rows.append((p,r,w,F(1-chi)));atoms.setdefault(p,[]).append((z,b))
#|                 if 0<r*w<A: knots.add(r*w)
#|             r*=p
#|     pd_need(set(j['cells'])==expected,'unexpected cell keys')
#|     # Two independent affine representations of the coefficient of log(p).
#|     # a*w*(1/(r*w)-1/a)_+ equals (a/r-w)_+.
#|     K=sorted(knots); checks=0
#|     for l,u in zip(K,K[1:]):
#|         t=(l+u)/2; left={}; right={}
#|         for p,r,w,b in rows:
#|             if t>r*w: left[p]=pa(left.get(p,()),(-b*w,b/r))
#|         for p,ar in atoms.items():
#|             for z,b in ar:
#|                 if t*z>1: right[p]=pa(right.get(p,()),(-b,b*z))
#|         pd_need(left==right,'symbolic piece mismatch'); checks+=1
#|     return {'prime_power_terms':len(rows),'log_prime_basis':sorted(atoms),'knots':list(map(str,K)),'pieces_verified':checks,'atomic_sources':{str(p):[[str(z),str(b)] for z,b in ar] for p,ar in atoms.items()},'rule':'a_times_hinge_at_inverse_a'}
#| 
#| 
#| def pd_error(j):
#|     e,C,L=map(Q,[j['epsilon'],j['Cabs'],j['eL']])
#|     pd_need(e>0 and C>=0 and L>=0,'positive epsilon and nonnegative constants required')
#|     # Assumed size exponents: x/m <= x^(1/2+e), xm/k <= 1,
#|     # m <= x^(1/2+e), k/n^2 <= x^(1/2-e).
#|     # For x>=1 the sum is at most 4*x^(1/2+e).
#|     exponents=[F(1,2)+e,F(0),F(1,2)+e,F(1,2)-e]
#|     p=(C+L+6)*e; out=F(1,2)+(C+L+7)*e
#|     pd_need(all(p+t<=out for t in exponents),'exponent comparison failed')
#|     return {'assumed_term_exponents':list(map(str,exponents)),'prefactor_exponent':str(p),'coefficient':4,'bound_exponent':str(out),'requires':'actual scale-uniform size inequalities and main error estimate (M)'}
#| 
#| def pd_produce(j):
#|     return {'lattice_slope':pd_slope,'balanced_lattice':pd_balanced,'rh_error_balance':pd_error,'rh_cell_ramp':pd_cell_ramp}[j['kind']](j)
#| 
#| def evidence_verdict(j,c):
#|     if j['kind'] not in PD_SCOPES: return _pd_evidence(j,c)
#|     if j['kind']=='balanced_lattice' and 'bases' not in j:
#|         witness=[{'indices':r['indices'],'weight':r['weight']} for r in c['basis_checks']]
#|         expected=pd_balanced({**j,'bases':witness})
#|     else: expected=pd_produce(j)
#|     if c!=expected: return None
#|     if j['kind']=='lattice_slope': return 'PROVED' if c['norm_bound_valid'] else 'DISPROVED'
#|     return 'PROVED' # Only the scoped conditional implication or finite lattice claim.
#| 
#| def solve_job(j):
#|     if j['kind'] not in PD_SCOPES: return _pd_solve(j)
#|     try: c=pd_produce(j)
#|     except ValueError: c=None
#|     v='UNRESOLVED' if c is None else evidence_verdict(j,c)
#|     r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[j['kind']],'verdict':v,'evidence':c}
#|     r['sha256']=digest(r)
#|     if not verify_report(r,j): raise ArithmeticError('proof replay failed')
#|     return r
#| 
#| def pd_examples():
#|     S={'kind':'lattice_slope','source_gram':[[4,0],[0,1]],'target_gram':[[1,0],[0,1]],'map':[[2,0],[0,1]],'norm_squared':1}
#|     B={'kind':'balanced_lattice','target_gram':[[1,0],[0,1]],'lines':[{'vector':[1,0],'source_squared':1,'norm_squared':1,'weight':'1/2'},{'vector':[0,1],'source_squared':1,'norm_squared':1,'weight':1},{'vector':[1,0],'source_squared':1,'norm_squared':1,'weight':'1/2'}],'bases':[{'indices':[0,1],'weight':'1/2'},{'indices':[1,2],'weight':'1/2'}]}
#|     return [S,{**S,'norm_squared':'1/2'},B,{k:v for k,v in B.items() if k!='bases'},{**B,'bases':[{'indices':[0,2],'weight':1}]},{'kind':'rh_error_balance','epsilon':'1/100','Cabs':3,'eL':2},{'kind':'rh_cell_ramp','q':3,'d':7,'max_a':12,'weights':[1,2],'cells':{'5':0,'7':1}}]
#| 
#| def pd_research():
#|     # A dependency map, NOT a proof certificate. No unresolved leaf can
#|     # be supplied as a user-controlled axiom or promoted by this planner.
#|     labels=['construction and parameter control','archimedean map size','level comparison','height comparison','form counts and size controls','reference lattice slopes','integrality and glued lattice slope bounds','gain relative to prime sum and losses','mean slope inequality','range of slopes','local defect bound delta_p <= 1/2','positive ranks','uniform scale windows and compatible auxiliary primes']
#|     nodes={f'H{i}':{'status':'OPEN_NATIVE','summary':v,'dependencies':[]} for i,v in enumerate(labels)}
#|     nodes['M']={'status':'CONDITIONAL_EXTERNAL','dependencies':[f'H{i}' for i in range(12)],'reference':'Theorem M, Corollary M9, section III.11'}
#|     nodes['windows']={'status':'CONDITIONAL_EXTERNAL','dependencies':['M','H12'],'reference':'Corollary M11, including character estimates and uniformity'}
#|     nodes['RH']={'status':'CONDITIONAL_EXTERNAL','dependencies':['windows'],'reference':'Corollary M11 and analytic zero exclusion'}
#|     return {'source':'https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf','notes':'Labels are navigation summaries, not formal statements; the external proof has reported machine verification. Native reconstruction is incomplete. Scoped jobs do not discharge H0-H12.','nodes':nodes,'native_RH':'UNRESOLVED'}
#| 
#| def pd_selftest():
#|     import copy
#|     jobs=pd_examples(); reports=[solve_job(j) for j in jobs]
#|     pd_need([r['verdict'] for r in reports]==['PROVED','DISPROVED','PROVED','PROVED','UNRESOLVED','PROVED','PROVED'],'unexpected example verdicts')
#|     rng=random.Random(13)
#|     for i in range(40):
#|         a,b=[rng.randint(1,10) for _ in range(2)]; c=rng.randint(-4,4)
#|         A=[[a,c],[0,b]]; T=[[1,0],[0,1]]; P=pd_pull(pd_gram(T),[list(map(F,r)) for r in A]);
#|         j={'kind':'lattice_slope','source_gram':pd_strings(P),'target_gram':T,'map':A,'norm_squared':1}
#|         r=solve_job(j); pd_need(r['verdict']=='PROVED' and verify_report(r,j),'random slope failed'); reports.append(r)
#|     for i in range(30):
#|         j={'kind':'rh_error_balance','epsilon':str(F(i+1,1000)),'Cabs':rng.randrange(20),'eL':rng.randrange(20)}
#|         r=solve_job(j); pd_need(r['verdict']=='PROVED' and verify_report(r,j),'balance failed');reports.append(r)
#|     rejected=0
#|     for r in reports:
#|         if r['evidence'] is None: continue
#|         b=copy.deepcopy(r);b['verdict']='PROVED' if r['verdict']!='PROVED' else 'DISPROVED';b=rehash(b)
#|         pd_need(not verify_report(b),'forged verdict accepted');rejected+=1
#|         b=copy.deepcopy(r); b['evidence']['forged']=True;b=rehash(b)
#|         pd_need(not verify_report(b),'forged evidence accepted');rejected+=1
#|     pd_need(not rh_global_verify({'bound':{'rule':'elementary-v1'}},RH_TARGET),'false RH promotion')
#|     return {'reports':reports,'dependency_map':pd_research(),'summary':{'reports':len(reports),'verified':sum(verify_report(r) for r in reports),'tampering_rejected':rejected,'native_RH':'UNRESOLVED'}}
#| 
#| _pd_old_selftest=selftest
#| 
#| def selftest(N=1000,random_trials=120):
#|     d=_pd_old_selftest(N,random_trials); new=pd_selftest()
#|     d['reports'].update({'proof_directed_'+str(i):r for i,r in enumerate(new['reports'])})
#|     d['summary']['proof_directed']=new['summary']
#|     return d
#| 
#| def main():
#|     if sys.argv[1:2]==['--rh-proof-directed']:
#|         p=argparse.ArgumentParser();p.add_argument('--rh-proof-directed',action='store_true');p.add_argument('--out',default='gi13_proof_directed_results.json');a=p.parse_args();d=pd_selftest();gi12_write(Path(a.out),d);print(json.dumps(d['summary'],indent=2));return 0
#|     return _pd_main()
#| 
#| if __name__=='__main__': raise SystemExit(main())
# === END ORIGINAL SOURCE ===

if __name__ == "__main__":
    raise SystemExit(main())
