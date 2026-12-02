#!/usr/bin/env python3
"""HARDY PARITY | Independent checker for wide and mixed parity evidence.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
No solver imports. Standard library only. Existing Hardy remains unchanged.

wide-xor-v2: each row is implied by an explicit CNF parity truth table or
an exactly-one signed-literal constraint. The XOR of the rows must be 0=1.
A complete parity truth table is recognized by counting DISTINCT clauses,
not by enumerating absent assignments. SAT requires a full checked model.
"""
import argparse
from collections import Counter
import hashlib
import itertools
import json
from pathlib import Path

VERSION = 'hardy-parity-1.0.0'
FORMAT = 'wide-xor-v2'


def clean(clauses, n):
    if type(n) is not int or n < 0:
        raise ValueError('invalid variable count')
    db = set()
    for raw in clauses:
        c = set()
        for l in raw:
            if type(l) is not int or not 1 <= abs(l) <= n:
                raise ValueError('invalid literal')
            c.add(l)
        if not any(-l in c for l in c):
            db.add(tuple(sorted(c)))
    return db


def json_bytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def digest(db, n):
    return hashlib.sha256(json_bytes([n, sorted(db)])).hexdigest()


def read_cnf(path):
    n = m = None
    cs, cur = [], []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('c'):
                continue
            if line.startswith('p'):
                fields = line.split()
                if n is not None or len(fields) != 4 or fields[:2] != ['p', 'cnf']:
                    raise ValueError('invalid header')
                n, m = map(int, fields[2:])
                if n < 0 or m < 0:
                    raise ValueError('negative header')
                continue
            if n is None:
                raise ValueError('missing header')
            for tok in line.split():
                l = int(tok)
                if l:
                    if abs(l) > n:
                        raise ValueError('literal outside header')
                    cur.append(l)
                else:
                    cs.append(cur)
                    cur = []
                    if len(cs) > m:
                        raise ValueError('too many clauses')
    if n is None or cur or len(cs) != m:
        raise ValueError('invalid clause count or termination')
    return cs, n


def strict_json(path):
    def unique(pairs):
        d = {}
        for k, v in pairs:
            if k in d:
                raise ValueError('duplicate JSON key: ' + k)
            d[k] = v
        return d
    def bad_constant(s):
        raise ValueError('invalid JSON constant: ' + s)
    return json.loads(Path(path).read_text(encoding='utf-8'), object_pairs_hook=unique,
                      parse_constant=bad_constant)


def parity_counts(db):
    counts = Counter()
    for c in db:
        if c:
            support = tuple(sorted(abs(l) for l in c))
            counts[(support, sum(l < 0 for l in c) % 2)] += 1
    return counts


def has_full_class(count, width):
    # count == 2**(width-1), without constructing a potentially huge integer.
    return count > 0 and count.bit_length() == width and count & (count - 1) == 0


def verify(clauses, n, record):
    """Fail closed. Accept only a bound envelope and checked mathematical evidence."""
    def answer(ok, reason, **kw):
        return dict(verified=ok, checker=VERSION, reason=reason, **kw)
    try:
        db = clean(clauses, n)
        if type(record) is not dict or set(record) != {'version','problem_sha256','verdict','evidence'}:
            raise ValueError('invalid envelope fields')
        if record['version'] != VERSION or record['problem_sha256'] != digest(db, n):
            raise ValueError('version or input digest mismatch')
        ev = record['evidence']
        if type(ev) is not dict or record['verdict'] != ev.get('verdict'):
            raise ValueError('verdict mismatch')
        if ev['verdict'] == 'SAT':
            if set(ev) != {'verdict','model'}:
                raise ValueError('invalid model fields')
            x = ev['model']
            if type(x) is not list or len(x) != n or any(type(v) is not int or v not in (0,1) for v in x):
                raise ValueError('invalid model')
            if not all(any(x[abs(l)-1] == int(l > 0) for l in c) for c in db):
                raise ValueError('model violates input')
            return answer(True, 'every clause satisfied', verdict='SAT', format='model')
        if ev['verdict'] != 'UNSAT':
            raise ValueError('unresolved verdict')
        if ev.get('format') == 'empty-clause-v1':
            if set(ev) != {'verdict','format'} or () not in db:
                raise ValueError('empty clause absent')
            return answer(True, 'empty clause present', verdict='UNSAT', format=ev['format'])
        if ev.get('format') != FORMAT or set(ev) != {'verdict','format','rows'}:
            raise ValueError('unsupported proof format')
        rows = ev['rows']
        if type(rows) is not list or not rows:
            raise ValueError('no proof rows')
        counts = parity_counts(db)
        lhs = set()
        rhs_total = 0
        kinds = Counter()
        binary_count = sum(len(c) == 2 for c in db)
        for r in rows:
            if type(r) is not dict or set(r) != {'kind','literals','rhs'}:
                raise ValueError('invalid row fields')
            ls, rhs, kind = r['literals'], r['rhs'], r['kind']
            if (type(ls) is not list or not ls or any(type(l) is not int or not 1 <= abs(l) <= n for l in ls)
                    or len({abs(l) for l in ls}) != len(ls) or type(rhs) is not int or rhs not in (0,1)):
                raise ValueError('invalid row')
            vs = tuple(sorted(map(abs, ls)))
            if kind == 'truth-table':
                if any(l < 0 for l in ls) or not has_full_class(counts[(vs, 1-rhs)], len(vs)):
                    raise ValueError('incomplete parity premises')
            elif kind == 'exact-one':
                if rhs != (1 ^ (sum(l < 0 for l in ls) % 2)) or tuple(sorted(ls)) not in db:
                    raise ValueError('missing or inconsistent choice clause')
                if len(ls)*(len(ls)-1)//2 > binary_count:
                    raise ValueError('insufficient binary exclusions')
                if any(tuple(sorted((-a,-b))) not in db for a,b in itertools.combinations(ls,2)):
                    raise ValueError('missing exact-one exclusion')
            else:
                raise ValueError('unknown premise rule')
            lhs.symmetric_difference_update(vs)
            rhs_total ^= rhs
            kinds[kind] += 1
        if lhs or rhs_total != 1:
            raise ValueError('rows do not sum to 0=1')
        return answer(True, 'all premises checked; rows sum to 0=1 mod 2', verdict='UNSAT',
                      format=FORMAT, rows=len(rows), premise_kinds=dict(kinds))
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, OverflowError, RecursionError) as e:
        return answer(False, str(e))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['verify'])
    p.add_argument('cnf')
    p.add_argument('certificate')
    a = p.parse_args()
    try:
        cs,n = read_cnf(a.cnf)
        out = verify(cs,n,strict_json(a.certificate))
    except (ValueError, OSError, RecursionError) as e:
        out = dict(verified=False, reason=str(e))
    print(json.dumps(out, indent=2))
    return 0 if out['verified'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
