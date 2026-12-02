#!/usr/bin/env python3
"""CornfieldLabs portable RUP checker. Standard library only; no solver imports.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
RUP: a clause follows if unit propagation on its negation finds contradiction.
"""
import json
import argparse
from pathlib import Path


def clean(cs,n):
    if type(n) is not int or n<0: raise ValueError('invalid variable count')
    out=set()
    for c in cs:
        c=tuple(c)
        if any(type(l) is not int or not 1<=abs(l)<=n for l in c):
            raise ValueError('invalid literal')
        s=set(c)
        if not any(-l in s for l in s): out.add(tuple(sorted(s)))
    return tuple(sorted(out))


def rup(db,clause,tick=lambda:None):
    """Independent propagation using a set of literals known true."""
    true=set()
    for l in clause:
        tick()
        if l in true: return True
        true.add(-l)
    while True:
        changed=False
        for c in db:
            tick()
            pending=[]
            for l in c:
                tick()
                if l in true: break
                if -l not in true: pending.append(l)
            else:
                if not pending: return True
                if len(pending)==1:
                    true.add(pending[0]);changed=True
        if not changed: return False


def check(cs,n,evidence,tick=lambda:None):
    try:
        db=list(clean(cs,n))
        if evidence['verdict']=='SAT':
            x=evidence['model']
            if not isinstance(x,list) or len(x)!=n: return False
            for v in x:
                tick()
                if type(v) is not int or v not in (0,1): return False
            for c in db:
                tick()
                for l in c:
                    tick()
                    if x[abs(l)-1]==int(l>0): break
                else: return False
            return True
        if evidence['verdict']!='UNSAT' or evidence.get('format')!='rup-v1': return False
        proof=evidence['proof']
        if not isinstance(proof,list) or not proof or proof[-1]!=[]: return False
        for c in proof:
            tick()
            if not isinstance(c,list) or any(type(l) is not int or not 1<=abs(l)<=n for l in c): return False
            if len(set(c))!=len(c) or any(-l in c for l in c): return False
            if not rup(db,c,tick): return False
            db.append(tuple(c))
        return True
    except (KeyError,TypeError,ValueError,IndexError): return False


def read_cnf(path):
    n=m=None; cs=[]; cur=[]
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        s=line.strip()
        if not s or s.startswith('c'): continue
        if s.startswith('%'): break
        if s.startswith('p'):
            p=s.split()
            if n is not None or len(p)!=4 or p[1]!='cnf': raise ValueError('bad header')
            n,m=map(int,p[2:]); continue
        if n is None: raise ValueError('missing header')
        for token in s.split():
            l=int(token)
            if l: cur.append(l)
            else: cs.append(cur);cur=[]
    if n is None or m<0 or cur or len(cs)!=m: raise ValueError('bad DIMACS')
    clean(cs,n)
    return cs,n


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cnf');p.add_argument('record');a=p.parse_args()
    cs,n=read_cnf(a.cnf);r=json.loads(Path(a.record).read_text())
    ok=check(cs,n,r.get('evidence',r));print(json.dumps({'verified':ok}))
    return 0 if ok else 1

if __name__=='__main__': raise SystemExit(main())
