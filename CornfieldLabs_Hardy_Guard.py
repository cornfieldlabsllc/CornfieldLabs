#!/usr/bin/env python3
"""HARDY GUARD 1.0 | The verifier must answer to evidence.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Strict file-boundary facade for Hardy, Hardy Stream and Hardy Parity.
Run beside those three original modules. No solver imports.
Bound certificates required by default; --allow-raw explicitly opts out.
Metadata and hashes are not signatures or proof of producer identity.
"""
import argparse
import json
import math
from pathlib import Path
import CornfieldLabs_Hardy as H
import CornfieldLabs_Hardy_Stream as S
import CornfieldLabs_Hardy_Parity as P

VERSION = 'hardy-guard-1.0.0'
BINDINGS = {'1.3.0-orchestra':'problem_sha256', 'proofbridge-1.0.0':'problem_sha256',
            '1.4.0-cultivator':'problem', S.VERSION:'file_sha256', P.VERSION:'problem_sha256'}
DIGEST_FIELDS = set(BINDINGS.values())
FORMATS = {'rup-v1':{'proof'}, 'hall-v1':{'blocks','resources'},
           'xor-contradiction-v1':{'rows'}, P.FORMAT:{'rows'}, 'empty-clause-v1':set()}

def strict_load(path, max_bytes=16*1024*1024, max_depth=64):
    with open(path,'rb') as f:
        raw=f.read(max_bytes+1)
    if len(raw)>max_bytes: raise ValueError('certificate byte budget exceeded')
    def unique(pairs):
        out={}
        for k,v in pairs:
            if k in out: raise ValueError('duplicate JSON key: '+k)
            out[k]=v
        return out
    def bad(s): raise ValueError('nonfinite JSON constant: '+s)
    def finite(s):
        v=float(s)
        if not math.isfinite(v): raise ValueError('nonfinite JSON number')
        return v
    obj=json.loads(raw.decode('utf-8'),object_pairs_hook=unique,parse_constant=bad,parse_float=finite)
    stack=[(obj,0)]
    while stack:
        x,d=stack.pop()
        if d>max_depth: raise ValueError('certificate depth budget exceeded')
        if isinstance(x,dict): stack.extend((v,d+1) for v in x.values())
        elif isinstance(x,list): stack.extend((v,d+1) for v in x)
    return obj

def schema(ev):
    if type(ev) is not dict: raise ValueError('evidence must be an object')
    verdict=ev.get('verdict')
    if verdict=='SAT':
        if set(ev)!={'verdict','model'}: raise ValueError('invalid SAT evidence fields')
        return 'model'
    if verdict!='UNSAT': raise ValueError('unsupported verdict')
    fmt=ev.get('format')
    if type(fmt) is not str or fmt not in FORMATS or set(ev)!={'verdict','format'}|FORMATS[fmt]:
        raise ValueError('unsupported or ambiguous UNSAT evidence')
    if fmt=='xor-contradiction-v1':
        if type(ev['rows']) is not list or any(type(r) is not dict or set(r)!={'variables','rhs'} for r in ev['rows']):
            raise ValueError('invalid legacy XOR row schema')
    return fmt

def verify(cnf, record, *, allow_raw=False, stream=False, max_cnf_bytes=64*1024*1024):
    """Check only mathematical evidence and input binding; not ledger metadata.
    Materialized routes have a file-size cap, not a strict RSS/CPU bound.
    The streaming route uses the original bounded-bitmap verifier.
    """
    try:
        if type(record) is not dict: raise ValueError('record must be an object')
        bound='evidence' in record
        if bound:
            v=record.get('version')
            if type(v) is not str or v not in BINDINGS: raise ValueError('unsupported envelope version')
            field=BINDINGS[v]
            if set(record)&DIGEST_FIELDS!={field}: raise ValueError('missing or conflicting digest fields')
            h=record[field]
            if type(h) is not str or len(h)!=64 or any(c not in '0123456789abcdef' for c in h):
                raise ValueError('invalid SHA-256 syntax')
            ev=record['evidence']; fmt=schema(ev)
            if record.get('verdict')!=ev['verdict']: raise ValueError('envelope verdict mismatch')
            if set(record)&{'format','model','proof','rows','blocks','resources'}: raise ValueError('ambiguous envelope evidence')
        else:
            if not allow_raw: raise ValueError('raw evidence requires --allow-raw')
            ev=record; fmt=schema(ev); v=None
        if stream and v not in (None,S.VERSION): raise ValueError('cannot override envelope binding with stream')
        if v==S.VERSION or stream:
            if fmt!='hall-v1': raise ValueError('stream supports hall-v1 only')
            if bound and set(record)!={'version','verdict','evidence','file_sha256'}:
                raise ValueError('unexpected stream envelope fields')
            result=S.verify(cnf,record)
        else:
            if Path(cnf).stat().st_size>max_cnf_bytes: raise ValueError('materialized CNF byte budget exceeded')
            # One parser, rejects percent trailers and malformed clause counts.
            cs=[]
            n,_,_=S.scan(cnf,lambda c,n:cs.append(c))
            if v==P.VERSION:
                result=P.verify(cs,n,record)
            elif fmt in (P.FORMAT,'empty-clause-v1'):
                raise ValueError('wide parity requires its original bound envelope')
            else:
                result=H.inspect(cs,n,record)
        if result.get('verified') is not True: raise ValueError(result.get('reason','mathematical rejection'))
        return dict(verified=True, verdict=ev['verdict'], format=fmt, guard=VERSION,
                    binding=BINDINGS[v] if bound else 'unbound', checker_result=result,
                    scope='mathematical evidence and supported binding only')
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,OverflowError,RecursionError,OSError,MemoryError) as e:
        return dict(verified=False,verdict='UNKNOWN',guard=VERSION,reason=str(e) or type(e).__name__)

def verify_file(cnf,proof,**opts):
    try:
        return verify(cnf,strict_load(proof),**opts)
    except (ValueError,TypeError,RecursionError,OSError,MemoryError) as e:
        return dict(verified=False,verdict='UNKNOWN',guard=VERSION,reason=str(e) or type(e).__name__)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['verify']); p.add_argument('cnf'); p.add_argument('certificate')
    p.add_argument('--allow-raw',action='store_true'); p.add_argument('--stream',action='store_true')
    p.add_argument('--max-cnf-bytes',type=int,default=64*1024*1024)
    a=p.parse_args(); r=verify_file(a.cnf,a.certificate,allow_raw=a.allow_raw,stream=a.stream,max_cnf_bytes=a.max_cnf_bytes)
    print(json.dumps(r,indent=2)); return 0 if r['verified'] else 1

if __name__=='__main__': raise SystemExit(main())
