#!/usr/bin/env python3
"""Independent verifier for CornfieldLabs ProofBridge certificates.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
License: https://polyformproject.org/licenses/noncommercial/1.0.0
No solver imports. The existing portable checker supplies CNF parsing, model
checks and RUP verification. Hall counting and GF(2) evidence are additional
proof rules, NOT claims of short resolution/RUP proofs.
"""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import cornfieldlabs_proof_checker as portable


def json_bytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def problem_digest(clauses, n):
    return hashlib.sha256(json_bytes([n, portable.clean(clauses, n)])).hexdigest()


def _partition(groups, n):
    """Validate a list of disjoint, nonempty positive variable lists."""
    if type(groups) is not list or not groups:
        raise ValueError('invalid partition')
    owner = {}
    for i, group in enumerate(groups):
        if type(group) is not list or not group:
            raise ValueError('empty group')
        for v in group:
            if type(v) is not int or not 1 <= v <= n or v in owner:
                raise ValueError('invalid or repeated variable')
            owner[v] = i
    return owner


def check_hall(db, n, ev):
    """Each disjoint block must use a resource; no resource can serve two blocks.
    A witness needs only the deficient subset and its available resources.
    Every premise is checked directly against the supplied CNF.
    """
    blocks, resources = ev['blocks'], ev['resources']
    bo = _partition(blocks, n)
    ro = _partition(resources, n)
    if bo.keys() != ro.keys() or len(resources) >= len(blocks):
        return False
    if any(tuple(sorted(b)) not in db for b in blocks):
        return False
    for group in resources:
        for a, b in itertools.combinations(group, 2):
            if bo[a] != bo[b] and tuple(sorted((-a, -b))) not in db:
                return False
    return True


def check_xor(db, n, ev):
    """Each parity row is implied by all its forbidden-assignment clauses.
    The claimed rows must XOR to 0 = 1. Arity is capped at three so this
    verification cannot hide exponential truth-table enumeration.
    """
    rows = ev['rows']
    if type(rows) is not list or not rows:
        return False
    lhs = set()
    rhs_total = 0
    for row in rows:
        vs, rhs = row['variables'], row['rhs']
        if (type(vs) is not list or not 1 <= len(vs) <= 3
                or any(type(v) is not int or not 1 <= v <= n for v in vs)
                or len(set(vs)) != len(vs)
                or type(rhs) is not int or rhs not in (0, 1)):
            return False
        for vals in itertools.product((0, 1), repeat=len(vs)):
            if sum(vals) % 2 != rhs:
                forbidden = tuple(sorted(-v if b else v for v, b in zip(vs, vals)))
                if forbidden not in db:
                    return False
        lhs.symmetric_difference_update(vs)
        rhs_total ^= rhs
    return not lhs and rhs_total == 1


def check(clauses, n, record):
    """Check standalone evidence or a ProofBridge envelope; fail closed."""
    try:
        cs = portable.clean(clauses, n)
        if type(record) is not dict:
            return False
        ev = record.get('evidence', record)
        if type(ev) is not dict:
            return False
        if ev is not record:
            if (record.get('verdict') != ev.get('verdict')
                    or record.get('problem_sha256') != problem_digest(cs, n)):
                return False
        if ev.get('verdict') == 'SAT' or ev.get('format') == 'rup-v1':
            return portable.check(cs, n, ev)
        if ev.get('verdict') != 'UNSAT':
            return False
        if ev.get('format') == 'hall-v1':
            return check_hall(set(cs), n, ev)
        if ev.get('format') == 'xor-contradiction-v1':
            return check_xor(set(cs), n, ev)
        return False
    except (KeyError, ValueError, TypeError, IndexError, AttributeError, OverflowError):
        return False


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('cnf')
    p.add_argument('record')
    a = p.parse_args()
    cs, n = portable.read_cnf(a.cnf)
    ev = json.loads(Path(a.record).read_text(encoding='utf-8'))
    ok = check(cs, n, ev)
    print(json.dumps({'verified': ok}))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
