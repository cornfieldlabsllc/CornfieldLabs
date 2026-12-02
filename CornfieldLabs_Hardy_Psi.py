#!/usr/bin/env python3
"""Hardy Psi | Independent energy-barrier certificate checker.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Checks graph-bound paths and closed sublevel sets in the color-permutation
quotient. No solver imports. A barrier is about single-vertex moves only.
"""
import argparse
import hashlib
import json
from pathlib import Path

FORMAT = 'coloring-psi-barrier-v1'
PRODUCT = 'coloring-psi-product-v1'


def load(path):
    def unique(pairs):
        d = {}
        for k,v in pairs:
            if k in d: raise ValueError('duplicate key')
            d[k] = v
        return d
    def bad(value): raise ValueError('nonfinite number')
    return json.loads(Path(path).read_text(), object_pairs_hook=unique, parse_constant=bad)


def verify(g, cert, max_checks=10000000):
    """True only for a valid optimal barrier to energy <= target.
    The graph input includes the exact initial coloring. Bounds are on
    certificate verification, not on the complexity of finding evidence.
    """
    if type(cert) is dict and cert.get('format')==PRODUCT:
        return verify_product(g,cert,max_checks)
    try:
        n=g['n']; initial=g['initial']; edges=g['edges']
        if type(n) is not int or n<0 or type(edges) is not list: return False
        if type(initial) is not list or len(initial)!=n or any(type(c) is not int or not 0<=c<3 for c in initial): return False
        e=set()
        for a in edges:
            if type(a) is not list or len(a)!=2 or any(type(u) is not int or not 0<=u<n for u in a) or a[0]==a[1]: return False
            e.add(tuple(sorted(a)))
        e=sorted(e)
        sha=hashlib.sha256(json.dumps([n,e,initial],separators=(',',':')).encode()).hexdigest()
        if type(cert) is not dict or set(cert)!={'format','sha256','target','peak','path','cut'} or cert['format']!=FORMAT or cert['sha256']!=sha: return False
        target=cert['target']; peak=cert['peak']; path=cert['path']; cut=cert['cut']
        if type(target) is not int or type(peak) is not int or not 0<=target<=len(e) or not 0<=peak<=len(e): return False
        def canon(s):
            labels={}; out=[]
            for c in s:
                if c not in labels: labels[c]=str(len(labels))
                out.append(labels[c])
            return ''.join(out)
        def valid(s): return type(s) is str and len(s)==n and all(c in '012' for c in s) and canon(s)==s
        def energy(s): return sum(s[u]==s[v] for u,v in e)
        start=canon(''.join(map(str,initial)))
        # Explicit path uses literal colors, not quotient representatives.
        if type(path) is not list or not path or path[0]!=''.join(map(str,initial)): return False
        checks=0; top=0; prev=None
        for s in path:
            checks+=1
            if checks>max_checks or type(s) is not str or len(s)!=n or any(c not in '012' for c in s): return False
            if prev is not None and sum(a!=b for a,b in zip(prev,s))!=1: return False
            top=max(top,energy(s)); prev=s
        if top!=peak or energy(path[-1])>target: return False
        # If the initial energy already equals the peak, no cut is needed.
        if energy(start)==peak: return cut==[]
        if type(cut) is not list or not cut or len(cut)>max_checks or not all(valid(s) for s in cut): return False
        S=set(cut)
        if len(S)!=len(cut) or start not in S: return False
        for s in S:
            if not target<energy(s)<peak: return False
            for u in range(n):
                for c in '012':
                    if c==s[u]: continue
                    checks+=1
                    if checks>max_checks: return False
                    z=s[:u]+c+s[u+1:]
                    if energy(z)<peak and canon(z) not in S: return False
        return True
    except (KeyError,ValueError,TypeError,IndexError,OverflowError,RecursionError): return False


def verify_product(g, cert, max_checks=10000000):
    """Factorized optimal barrier. Verify one local proof per repeated block.
    Each positive-energy local cut must forbid *any* energy decrease below
    its starting energy before its stated peak. Otherwise reject the product.
    """
    try:
        n=g['n']; x=g['initial']; edges=g['edges']
        if type(n) is not int or n<0 or type(x) is not list or len(x)!=n or any(type(c) is not int or not 0<=c<3 for c in x) or type(edges) is not list:return False
        e=set(); adj=[set() for _ in range(n)]
        for a in edges:
            if type(a) is not list or len(a)!=2 or any(type(v) is not int or not 0<=v<n for v in a) or a[0]==a[1]:return False
            u,v=a;e.add(tuple(sorted(a)));adj[u].add(v);adj[v].add(u)
        sha=hashlib.sha256(json.dumps([n,sorted(e),x],separators=(',',':')).encode()).hexdigest()
        if set(cert)!={'format','sha256','peak','groups'} or cert['sha256']!=sha or type(cert['peak']) is not int or type(cert['groups']) is not list:return False
        seen=set(); info=[]; total=0; deltas=[]; checks=0
        for group in cert['groups']:
            if type(group) is not dict or set(group)!={'components','proof'}:return False
            blocks=group['components']; p=group['proof']
            if type(blocks) is not list or not blocks or type(p) is not dict or p.get('format')!=FORMAT or p.get('target')!=0:return False
            template=None
            for block in blocks:
                if type(block) is not list or not block or any(type(u) is not int or not 0<=u<n for u in block) or len(set(block))!=len(block):return False
                S=set(block)
                if seen&S:return False
                seen.update(S);idx={u:i for i,u in enumerate(block)}; local=[]
                for u in block:
                    if adj[u]-S:return False
                    local.extend(sorted((idx[u],idx[v])) for v in adj[u] if idx[u]<idx[v])
                gg={'n':len(block),'edges':sorted(local),'initial':[x[u] for u in block]}
                if template is None:template=gg
                elif gg!=template:return False
                checks+=len(block)+len(local)
                if checks>max_checks:return False
            if not verify(template,p,max_checks=max_checks-checks):return False
            checks+=len(p['path'])+len(p['cut'])*2*template['n']
            if checks>max_checks:return False
            def energy(s):return sum(s[u]==s[v] for u,v in template['edges'])
            E=energy(template['initial']); delta=p['peak']-E
            if E and delta:
                if any(energy(s)<E for s in p['cut']):return False
            if E:deltas.append(delta)
            info.append((len(blocks),E,delta));total+=len(blocks)*E
        if len(seen)!=n:return False
        # Until a positive block leaves its starting basin, total energy
        # cannot decrease. Its first departure costs at least its delta.
        lower=total+(min(deltas) if deltas else 0)
        upper=total; remaining=total
        for count,E,delta in info:
            upper=max(upper,remaining+delta);remaining-=count*E
        return remaining==0 and lower==upper==cert['peak']
    except (KeyError,ValueError,TypeError,IndexError,OverflowError,RecursionError):return False


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['verify']); p.add_argument('graph'); p.add_argument('certificate'); a=p.parse_args()
    try: ok=verify(load(a.graph),load(a.certificate))
    except (OSError,ValueError,RecursionError): ok=False
    print('VERIFIED' if ok else 'REJECTED'); return 0 if ok else 1

if __name__=='__main__': raise SystemExit(main())
