#!/usr/bin/env python3
"""Hardy Stream 1.0: bounded-memory Hall certificate discovery and verification.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Standard library only. Original Hardy and ProofBridge remain unchanged.
Raw hall-v1 evidence is compatible with Hardy. The optional stream envelope
binds exact file bytes, not the legacy normalized-clause digest.
"""
import argparse
import hashlib
import json
import itertools
import time
from pathlib import Path

VERSION = 'hardy-stream-1.0.0'


def scan(path, visit):
    """Strict streaming DIMACS subset: comments, multiline clauses, one header.
    Hash every byte; reject malformed or truncated inputs. No percent trailers.
    """
    h = hashlib.sha256(); n = m = None; count = 0; cur = []
    with open(path, 'rb') as f:
        for line in f:
            h.update(line)
            s = line.split()
            if not s or s[0] == b'c':
                continue
            if s[0] == b'p':
                if n is not None or len(s) != 4 or s[1] != b'cnf':
                    raise ValueError('invalid header')
                n, m = map(int, s[2:])
                if n < 0 or m < 0: raise ValueError('negative header')
                continue
            if n is None: raise ValueError('missing header')
            for token in s:
                v = int(token)
                if v:
                    if abs(v) > n: raise ValueError('literal out of range')
                    cur.append(v)
                else:
                    count += 1
                    if count > m: raise ValueError('extra clause')
                    visit(cur, n)
                    cur = []
    if n is None or cur or count != m: raise ValueError('incomplete DIMACS')
    return n, m, h.hexdigest()


def partition(groups, n):
    if type(groups) is not list or not groups: raise ValueError('invalid groups')
    owner = {}
    for i, g in enumerate(groups):
        if type(g) is not list or not g: raise ValueError('empty group')
        for v in g:
            if type(v) is not int or not 1 <= v <= n or v in owner:
                raise ValueError('invalid partition')
            owner[v] = i
    return owner


def verify(path, record, max_bitmap_bytes=64*1024*1024):
    """Independently check every Hall premise. Never call discovery.
    Distinct required pairs are tracked by triangular bit indices; duplicates
    cannot fill missing premises. Extra CNF clauses cannot invalidate UNSAT.
    """
    try:
        ev = record.get('evidence', record)
        if ev.get('verdict') != 'UNSAT' or ev.get('format') != 'hall-v1':
            raise ValueError('unsupported evidence')
        blocks, resources = ev['blocks'], ev['resources']
        # Validate labels against actual n on the scan below. This preliminary
        # bound avoids allocating anything proportional to the largest label.
        limit = max(v for g in blocks for v in g)
        bo = partition(blocks, limit); ro = partition(resources, limit)
        if bo.keys() != ro.keys() or len(resources) >= len(blocks):
            raise ValueError('not Hall deficient')
        choices = {tuple(sorted(g)) for g in blocks}; seen = set()
        pos = {}; slots = required = 0
        for g in resources:
            freq = {}
            for i, v in enumerate(g):
                pos[v] = (slots, i)
                b = bo[v]; freq[b] = freq.get(b, 0) + 1
            pairs = len(g)*(len(g)-1)//2
            slots += pairs
            required += pairs - sum(k*(k-1)//2 for k in freq.values())
        size = (slots+7)//8
        if size > max_bitmap_bytes: raise ValueError('bitmap budget exceeded')
        bits = bytearray(size); found = 0
        def visit(c, n):
            nonlocal found
            if len(c) == 2 and c[0] < 0 and c[1] < 0:
                a, b = -c[0], -c[1]
                if a not in bo or b not in bo or bo[a] == bo[b] or ro[a] != ro[b]: return
                base, i = pos[a]; _, j = pos[b]
                if i < j: i, j = j, i
                q = base + i*(i-1)//2 + j
                byte, bit = q >> 3, 1 << (q & 7)
                if not bits[byte] & bit:
                    bits[byte] |= bit; found += 1
            elif c and c[0] > 0 and all(v > 0 for v in c):
                k = tuple(sorted(set(c)))
                if k in choices: seen.add(k)
        n,m,digest = scan(path,visit)
        if limit > n: raise ValueError('label out of range')
        if ev is not record:
            if record.get('version') != VERSION or record.get('verdict') != 'UNSAT' or record.get('file_sha256') != digest:
                raise ValueError('envelope mismatch')
        ok = seen == choices and found == required
        return dict(verified=ok, verdict='UNSAT' if ok else 'UNKNOWN', format='hall-v1', variables=n, clauses=m, file_sha256=digest, bitmap_bytes=size, required_pairs=required, found_pairs=found, reason='all Hall premises checked' if ok else 'missing Hall premises')
    except (ValueError, TypeError, KeyError, AttributeError, OSError, OverflowError) as e:
        return dict(verified=False, verdict='UNKNOWN', reason=str(e))


def discover(path, max_bitmap_bytes=64*1024*1024):
    """Two discovery passes plus independent verification. Conservative:
    recognize disjoint positive blocks and cross-block exclusion components;
    only certify global resource deficiency, not arbitrary Hall subsets.
    """
    blocks = []; bo = {}; conflict = False
    def choices(c,n):
        nonlocal conflict
        if c and c[0] > 0 and all(v > 0 for v in c):
            g = sorted(set(c))
            if g and g[0] in bo and blocks[bo[g[0]]] == g: return
            if any(v in bo for v in g): conflict = True; return
            for v in g: bo[v] = len(blocks)
            blocks.append(g)
    first = scan(path,choices)
    if conflict or not blocks: return dict(verdict='UNKNOWN', reason='no disjoint choice partition')
    parent = {v:v for v in bo}; size = dict.fromkeys(bo,1)
    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]; v = parent[v]
        return v
    def edges(c,n):
        if len(c) != 2 or c[0] >= 0 or c[1] >= 0: return
        a,b = -c[0],-c[1]
        if a not in bo or b not in bo or bo[a] == bo[b]: return
        a,b = root(a),root(b)
        if a != b:
            if size[a] < size[b]: a,b = b,a
            parent[b] = a; size[a] += size[b]
    if scan(path,edges) != first: return dict(verdict='UNKNOWN', reason='input changed')
    groups = {}
    for v in bo: groups.setdefault(root(v),[]).append(v)
    resources = list(groups.values())
    if len(resources) >= len(blocks): return dict(verdict='UNKNOWN', reason='no global Hall deficiency')
    ev = dict(verdict='UNSAT', format='hall-v1', blocks=blocks, resources=resources)
    record = dict(version=VERSION, verdict='UNSAT', file_sha256=first[2], evidence=ev)
    check = verify(path,record,max_bitmap_bytes)
    if not check['verified']: return dict(verdict='UNKNOWN', reason=check['reason'])
    return record


def generate(path,p,within=True):
    if p < 2: raise ValueError('need at least two pigeons')
    h=p-1; m=p+h*p*(p-1)//2+(p*h*(h-1)//2 if within else 0)
    with open(path,'w', buffering=1024*1024) as f:
        f.write(f'p cnf {p*h} {m}\n')
        for i in range(p):
            vs=range(i*h+1,(i+1)*h+1)
            f.write(' '.join(map(str,vs))+' 0\n')
            if within:
                for a,b in itertools.combinations(vs,2): f.write(f'-{a} -{b} 0\n')
        for j in range(1,h+1):
            for a,b in itertools.combinations(range(j,p*h+1,h),2): f.write(f'-{a} -{b} 0\n')


def main():
    ap=argparse.ArgumentParser(description=__doc__); sub=ap.add_subparsers(dest='cmd',required=True)
    g=sub.add_parser('generate'); g.add_argument('pigeons',type=int); g.add_argument('cnf'); g.add_argument('--minimal',action='store_true')
    s=sub.add_parser('solve'); s.add_argument('cnf'); s.add_argument('--out',required=True)
    v=sub.add_parser('verify'); v.add_argument('cnf'); v.add_argument('proof')
    a=ap.parse_args(); t=time.perf_counter()
    if a.cmd=='generate': generate(a.cnf,a.pigeons,not a.minimal); r={'generated':a.cnf}
    elif a.cmd=='solve':
        record=discover(a.cnf); Path(a.out).write_text(json.dumps(record,separators=(',',':'))+'\n'); r={'verdict':record['verdict'],'proof':a.out,'reason':record.get('reason')}
    else: r=verify(a.cnf,json.loads(Path(a.proof).read_text()))
    r['seconds']=time.perf_counter()-t; print(json.dumps(r,indent=2)); return 0 if r.get('verified',r.get('verdict')!='UNKNOWN') else 1

if __name__=='__main__': raise SystemExit(main())
