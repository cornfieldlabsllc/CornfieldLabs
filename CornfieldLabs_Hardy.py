#!/usr/bin/env python3
"""CornfieldLabs HARDY 1.0.0 | Where conjecture meets proof.
Hierarchical Algorithmic Reasoning and Deductive Yield.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
License: https://polyformproject.org/licenses/noncommercial/1.0.0
Commercial licensing: CornfieldLabsllc@gmail.com

Standalone verifier. No solver imports or third-party dependencies.
Preserves the mathematical checking rules of the existing CornfieldLabs
portable and structural checkers in one independently executable file.
Supports SAT witnesses, rup-v1, hall-v1 and xor-contradiction-v1.
Checks mathematical evidence, not solver performance or flight-record history.
UNKNOWN and unsupported formats are never accepted as verified conclusions.
"""
import argparse
import hashlib
import itertools
import json
import random
from pathlib import Path

VERSION = "hardy-1.0.0"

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


def check_portable(cs,n,evidence,tick=lambda:None):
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



def json_bytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def problem_digest(clauses, n):
    return hashlib.sha256(json_bytes([n, clean(clauses, n)])).hexdigest()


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



# Unified evidence interface. Original modules remain unchanged.
def inspect(clauses, n, record):
    """Verify against the supplied CNF, including supported envelope hashes.

    Raw evidence has no declared input digest; its validity is checked from
    scratch against the supplied formula. The old Orchestra digest binds exact
    clause order; ProofBridge and Cultivator use normalized clause order.
    This is not verification of the producer's ledger or source identity.
    """
    def answer(ok, reason, verdict=None, fmt=None, binding=None):
        return dict(version=VERSION, verified=ok, reason=reason,
                    verdict=verdict, format=fmt, binding=binding)
    try:
        raw = [list(c) for c in clauses]
        cs = clean(raw, n)
        if type(record) is not dict:
            return answer(False, 'invalid record')
        ev = record.get('evidence', record)
        if type(ev) is not dict:
            return answer(False, 'invalid evidence')
        verdict = ev.get('verdict')
        if verdict not in ('SAT', 'UNSAT'):
            return answer(False, 'unresolved or unsupported verdict', verdict)
        fmt = 'model' if verdict == 'SAT' else ev.get('format')
        binding = 'direct-evidence'
        if ev is not record:
            if record.get('verdict') != verdict:
                return answer(False, 'envelope verdict mismatch', verdict, fmt)
            version = record.get('version')
            canonical = problem_digest(cs, n)
            exact = hashlib.sha256(json.dumps([n, raw], separators=(',', ':')).encode()).hexdigest()
            if version == '1.3.0-orchestra':
                expected, field, binding = exact, 'problem_sha256', 'exact-input-sha256'
            elif version == 'proofbridge-1.0.0':
                expected, field, binding = canonical, 'problem_sha256', 'normalized-input-sha256'
            elif version == '1.4.0-cultivator':
                expected, field, binding = canonical, 'problem', 'normalized-input-sha256'
            else:
                return answer(False, 'unsupported envelope version; supply raw evidence', verdict, fmt)
            if record.get(field) != expected:
                return answer(False, 'input digest mismatch', verdict, fmt, binding)
        if verdict == 'SAT' or fmt == 'rup-v1':
            ok = check_portable(cs, n, ev)
        elif fmt == 'hall-v1':
            ok = check_hall(set(cs), n, ev)
        elif fmt == 'xor-contradiction-v1':
            ok = check_xor(set(cs), n, ev)
        else:
            return answer(False, 'unsupported proof format', verdict, fmt, binding)
        return answer(ok, 'mathematical evidence accepted' if ok else 'mathematical evidence rejected', verdict, fmt, binding)
    except (KeyError, TypeError, ValueError, IndexError, AttributeError, OverflowError):
        return answer(False, 'malformed input or evidence')


def check(clauses, n, record):
    return inspect(clauses, n, record)['verified']


def selftest(trials=200, seed=20261201):
    """Small exhaustive controls. Enumeration is used only in the tests."""
    if type(trials) is not int or trials < 0:
        raise ValueError('invalid trials')
    rng = random.Random(seed)
    counts = dict(sat_models=0, rup_proofs=0, rejected=0, structural=0, envelopes=0)
    def require(condition):
        if not condition:
            raise RuntimeError('HARDY self-test failed')
    for _ in range(trials):
        n = rng.randint(1, 5)
        cs = [[rng.choice((-1, 1))*v for v in rng.sample(range(1, n+1), rng.randint(0, n))]
              for _ in range(rng.randint(0, 4*n))]
        truth = []
        for x in itertools.product((0,1), repeat=n):
            expected = all(any(x[abs(l)-1] == int(l>0) for l in c) for c in cs)
            require(check(cs,n,dict(verdict='SAT',model=list(x))) == expected)
            counts['sat_models'] += 1
            if expected: truth.append(x)
        if not truth:
            # Block every assignment, then eliminate a variable at a time.
            # Each line is independently checked by reverse unit propagation.
            proof = []
            for width in range(n, -1, -1):
                proof += [[v+1 if not b else -(v+1) for v,b in enumerate(x)]
                          for x in itertools.product((0,1), repeat=width)]
            require(check(cs,n,dict(verdict='UNSAT',format='rup-v1',proof=proof)))
            counts['rup_proofs'] += 1
        else:
            require(not check(cs,n,dict(verdict='UNSAT',format='rup-v1',proof=[[]])))
            counts['rejected'] += 1
    # PHP(3,2): three disjoint obligations, two exclusive resources.
    blocks = [[1,2],[3,4],[5,6]]
    resources = [[1,3,5],[2,4,6]]
    cs = blocks + [[-a,-b] for group in resources for a,b in itertools.combinations(group,2)]
    ev = dict(verdict='UNSAT',format='hall-v1',blocks=blocks,resources=resources)
    require(check(cs,6,ev)); counts['structural'] += 1
    require(not check(cs[:-1],6,ev)); counts['rejected'] += 1
    # x xor y = 0, y xor z = 0, x xor z = 1.
    rows = [dict(variables=[1,2],rhs=0),dict(variables=[2,3],rhs=0),dict(variables=[1,3],rhs=1)]
    cs = [[-v if b else v for v,b in zip(row['variables'],x)] for row in rows
          for x in itertools.product((0,1),repeat=2) if sum(x)%2 != row['rhs']]
    ev = dict(verdict='UNSAT',format='xor-contradiction-v1',rows=rows)
    require(check(cs,3,ev)); counts['structural'] += 1
    require(not check(cs[:-1],3,ev)); counts['rejected'] += 1
    require(not check(cs,3,dict(ev,rows=rows[:-1]))); counts['rejected'] += 1
    for version,field,digest in (
        ('proofbridge-1.0.0','problem_sha256',problem_digest(cs,3)),
        ('1.4.0-cultivator','problem',problem_digest(cs,3)),
        ('1.3.0-orchestra','problem_sha256',hashlib.sha256(json.dumps([3,cs],separators=(',',':')).encode()).hexdigest())):
        envelope = dict(version=version,verdict='UNSAT',evidence=ev,**{field:digest})
        require(check(cs,3,envelope)); counts['envelopes'] += 1
        require(not check(cs,3,dict(envelope,**{field:'0'*64}))); counts['rejected'] += 1
        require(not check(cs,3,dict(envelope,verdict='SAT'))); counts['rejected'] += 1
    for ev in (None,{},dict(verdict='UNKNOWN'),dict(verdict='UNSAT',format='unsupported'),
               dict(verdict='SAT',model=[True]),dict(verdict='UNSAT',format='rup-v1',proof=[[2],[]])):
        require(not check([[1]],1,ev)); counts['rejected'] += 1
    return dict(version=VERSION,status='PASS',trials=trials,seed=seed,**counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command',required=True)
    v = sub.add_parser('verify', help='check a CNF and JSON evidence record')
    v.add_argument('cnf'); v.add_argument('record'); v.add_argument('--out')
    t = sub.add_parser('selftest'); t.add_argument('--trials',type=int,default=200)
    t.add_argument('--seed',type=int,default=20261201); t.add_argument('--out')
    a = parser.parse_args()
    if a.command == 'selftest':
        result = selftest(a.trials,a.seed)
    else:
        try:
            cs,n = read_cnf(a.cnf)
            result = inspect(cs,n,json.loads(Path(a.record).read_text(encoding='utf-8')))
        except (OSError,ValueError,TypeError) as e:
            result = dict(version=VERSION,verified=False,reason=str(e))
    text = json.dumps(result,indent=2,sort_keys=True)
    if a.out: Path(a.out).write_text(text+'\n',encoding='utf-8')
    print(text)
    return 0 if result.get('verified',result.get('status')=='PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
