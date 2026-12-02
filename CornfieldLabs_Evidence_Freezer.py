#!/usr/bin/env python3
"""CornfieldLabs Evidence Freezer | Mathematical time capsule, v1.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Standard library only. Integrity is not authenticity or mathematical truth.
Replay executes trusted Python source; it is NOT a security sandbox.
"""
import argparse, hashlib, json, os, pathlib, re, stat, subprocess, sys, tempfile, time, zipfile
from pathlib import Path, PurePosixPath

FORMAT = 'cornfieldlabs-freezer-v1'
MANIFEST = 'FREEZER_MANIFEST.json'
MAX_FILE = 64 * 1024**2
MAX_TOTAL = 512 * 1024**2
MAX_ENTRIES = 30000
SCOPES = ('CornfieldLabs.py','README.md','LICENSE','orchestra_addon','cultivator_addon',
          'practitioner_audit','cornfieldlabs_full_audit','proofbridge_addon','hardy_addon',
          'hardy_stream','hardy_redteam','hardy_forge','classics','classics_x','cage_match',
          'cage_match_x','discovery','coloring','coloring_closure','coloring_monotone',
          'coloring_equilibrium','coloring_equilibrium_x','coloring_omega','coloring_phi',
          'coloring_psi','coloring_sigma','coloring_lambda','coloring_theta','coloring_xi',
          'coloring_delta','coloring_pi')

def require(ok, why):
    if not ok: raise ValueError(why)

def digest(b): return hashlib.sha256(b).hexdigest()
def canonical(x): return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n').encode('ascii')
def strict(b):
    def pairs(xs):
        d={}
        for k,v in xs:
            require(k not in d,'duplicate JSON key'); d[k]=v
        return d
    def bad(x): raise ValueError('nonfinite JSON number')
    return json.loads(b,object_pairs_hook=pairs,parse_constant=bad)

def safe(p):
    require(isinstance(p,str) and p and '\\' not in p and ':' not in p and all(ord(c)>=32 and ord(c)!=127 for c in p),'unsafe name')
    q=PurePosixPath(p)
    require(not q.is_absolute() and all(x not in ('','.','..') for x in p.split('/')) and str(q)==p,'unsafe path: '+p)
    # Keep the capsule portable to case-insensitive systems and Windows.
    require(all(not x.endswith((' ','.')) and x.split('.')[0].upper() not in {'CON','PRN','AUX','NUL',*[f'COM{i}' for i in range(1,10)],*[f'LPT{i}' for i in range(1,10)]} for x in q.parts),'nonportable path')
    return p

def zip_member(z,name,data):
    info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
    info.create_system=3;info.external_attr=(stat.S_IFREG|0o644)<<16
    z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)

def freeze(root,out,plan,scopes=SCOPES):
    root=Path(root).resolve();out=Path(out).resolve();plan=Path(plan)
    require(not out.exists(),'refusing to overwrite capsule')
    selected={}; missing=[]; aliases=[]
    for scope in scopes:
        safe(scope);p=root/scope
        if not p.exists(): missing.append(scope);continue
        require(not p.is_symlink(),'symlink scope')
        for f in ([p] if p.is_file() else p.rglob('*')):
            rel=f.relative_to(root)
            if any(x in ('__pycache__','.git','.pytest_cache') for x in rel.parts): continue
            if f.is_symlink() and rel.as_posix()=='coloring_monotone/monotone_evidence' and os.readlink(f)=='evidence':
                aliases.append(rel.as_posix());continue
            require(not f.is_symlink(),'symlink in scope: '+str(rel))
            if f.is_file() and f.suffix.lower() not in ('.zip','.pyc','.pyo'):
                key=safe('snapshot/'+rel.as_posix()); selected[key]=f
    selected['freezer/CornfieldLabs_Evidence_Freezer.py']=Path(__file__).resolve()
    selected['freezer/replay_plan.json']=plan.resolve()
    for name in ('CornfieldLabs_Freezer_Audit.py','README_EVIDENCE_FREEZER.md'):
        f=Path(__file__).with_name(name)
        if f.is_file():selected['freezer/'+name]=f
    require(len(selected)<=MAX_ENTRIES,'too many files')
    require(len({p.casefold() for p in selected})==len(selected),'case collision')
    rows=[];total=0
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=out.parent,delete=False) as tmp: temp=Path(tmp.name)
    try:
        with zipfile.ZipFile(temp,'w') as z:
            for name,f in sorted(selected.items()):
                require(f.stat().st_size<=MAX_FILE,'file too large: '+name)
                data=f.read_bytes();total+=len(data)
                require(len(data)<=MAX_FILE and total<=MAX_TOTAL,'byte budget exceeded')
                rows.append(dict(path=name,bytes=len(data),sha256=digest(data)))
                zip_member(z,name,data)
            m=dict(format=FORMAT,scope=list(scopes),missing_scopes=missing,
                   excluded=['nested ZIP packages','Python bytecode/cache','Git metadata'],omitted_duplicate_aliases=aliases,files=rows)
            mb=canonical(m);zip_member(z,MANIFEST,mb)
        require(not out.exists(),'output exists');os.link(temp,out)
    finally:temp.unlink(missing_ok=True)
    return dict(files=len(rows),bytes=total,manifest_sha256=digest(mb),archive_bytes=out.stat().st_size,missing_scopes=missing)

def checked(z,pin=None,dest=None):
    infos=z.infolist();require(len(infos)<=MAX_ENTRIES+1,'too many entries')
    seen=set();total=0
    for i in infos:
        name=safe(i.filename); folded=name.casefold()
        require(folded not in seen,'duplicate/case-colliding ZIP member');seen.add(folded)
        require(not i.is_dir() and (i.external_attr>>16)&0o170000 in (0,stat.S_IFREG),'not regular file')
        require(not i.flag_bits&1,'encrypted member')
        total+=i.file_size;require(i.file_size<=MAX_FILE and total<=MAX_TOTAL,'archive byte budget')
    mb=z.read(MANIFEST); root=digest(mb)
    if pin is not None: require(re.fullmatch('[0-9a-f]{64}',pin) is not None and pin==root,'manifest pin mismatch')
    m=strict(mb);require(m.get('format')==FORMAT and canonical(m)==mb,'invalid/noncanonical manifest')
    rows=m['files'];require(type(rows) is list,'invalid manifest rows')
    names=set();expected={MANIFEST}
    for r in rows:
        require(type(r) is dict and set(r)=={'path','bytes','sha256'},'bad manifest entry')
        p=safe(r['path']);require(p!=MANIFEST and p not in names,'duplicate or reserved manifest path');names.add(p);expected.add(p)
        require(type(r['bytes']) is int and 0<=r['bytes']<=MAX_FILE and re.fullmatch('[0-9a-f]{64}',r['sha256']) is not None,'bad manifest size/hash')
    require(expected=={i.filename for i in infos},'missing or extra archive members')
    # Refuse file/directory conflicts before extracting anything.
    folded_names={x.casefold() for x in expected}
    require(not any(str(parent).casefold() in folded_names for p in expected for parent in PurePosixPath(p).parents),'file/directory collision')
    for r in rows:
        p=r['path'];require(z.getinfo(p).file_size==r['bytes'],'size mismatch: '+p)
        b=z.read(p);require(digest(b)==r['sha256'],'digest mismatch: '+p)
        if dest is not None:
            f=dest/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
    return dict(integrity='PASS',pinned=pin is not None,manifest_sha256=root,files=len(rows),bytes=sum(r['bytes'] for r in rows),missing_scopes=m['missing_scopes'])

def verify(archive,pin=None):
    with zipfile.ZipFile(archive) as z:return checked(z,pin)

def replay(archive,pin,trust_code=False,current=None,timeout=45,quick=False,start=0,stop=None,ledger=None):
    require(trust_code and pin,'replay needs --trust-code and independently retained --pin')
    require(timeout>0,'positive timeout required')
    if current is not None:current=Path(current).resolve();require(current.is_dir(),'current checker directory missing')
    with tempfile.TemporaryDirectory(prefix='cornfield-freezer-') as td:
        dest=Path(td)
        with zipfile.ZipFile(archive) as z:integrity=checked(z,pin,dest)
        plan=strict((dest/'freezer/replay_plan.json').read_bytes());require(type(plan) is list,'invalid plan')
        require(type(start) is int and start>=0 and (stop is None or type(stop) is int and stop>=start),'invalid replay slice')
        if quick:plan=[r for r in plan if r.get('quick') is True]
        plan=plan[start:stop]
        seen=set();results=[]; snap=dest/'snapshot'
        if ledger is not None:
            with open(ledger,'xb') as f:f.write(canonical(dict(format='cornfieldlabs-progress-v1',manifest_sha256=pin,mode='current' if current else 'frozen',planned=len(plan),python=sys.version)))
        # Explicit frozen module search paths, only for trusted replay.
        paths=[str(snap)]+[str(snap/x) for x in SCOPES if (snap/x).is_dir()]
        env={k:v for k,v in os.environ.items() if not k.startswith('PYTHON')};env['PYTHONPATH']=os.pathsep.join(paths);env['PYTHONDONTWRITEBYTECODE']='1'
        for row in plan:
            tag=row['id'];require(tag not in seen,'duplicate replay id');seen.add(tag)
            checker=snap/safe(row['checker']);args=[]
            for a in row['args']:
                if a.startswith('@'):args.append(str(snap/safe(a[1:])))
                elif a.startswith('#'):
                    rel=safe(a[1:]);source=strict((snap/rel).read_bytes());n=source['n'];cs=source['cs']
                    require(type(n) is int and n>=0 and type(cs) is list and all(type(c) is list and all(type(l) is int and 0<abs(l)<=n for l in c) for c in cs),'invalid archived CNF data')
                    generated=dest/('derived-'+digest(rel.encode())+'.cnf')
                    if not generated.exists():generated.write_text(f'p cnf {n} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs),encoding='ascii')
                    args.append(str(generated))
                else:args.append(a)
            if current is not None:
                checker=current/checker.name
                # Candidate mode uses only candidate dependencies, not a silent historical fallback.
                env['PYTHONPATH']=str(current)
            record=dict(id=tag,checker=row['checker'],expected=row.get('expect'),mode='current' if current else 'frozen')
            t=time.monotonic()
            if not checker.is_file():record.update(status='MISSING_CHECKER')
            else:
                record['checker_sha256']=digest(checker.read_bytes())
                try:
                    cp=subprocess.run([sys.executable,'-s','-B',str(checker),*args],cwd=checker.parent,env=env,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=timeout)
                    raw=cp.stdout.strip();record.update(exit=cp.returncode,stdout=raw[-4000:],stderr=cp.stderr[-2000:])
                    try:parsed=strict(raw);accepted=type(parsed) is dict and parsed.get('verified') is True;actual=parsed.get('verdict') if type(parsed) is dict else None
                    except (ValueError,TypeError):accepted=raw=='VERIFIED';actual=None
                    record['reported_verdict']=actual
                    record['status']='PASS' if cp.returncode==0 and accepted and (actual is None or row.get('expect') is None or actual==row['expect']) else 'NOT_VERIFIED'
                except subprocess.TimeoutExpired:record.update(status='TIMEOUT')
                except OSError as e:record.update(status='ERROR',stderr=str(e))
            record['seconds']=round(time.monotonic()-t,6);results.append(record)
            if ledger is not None:
                with open(ledger,'ab') as f:f.write(canonical(record))
        return dict(format='cornfieldlabs-replay-v1',integrity=integrity,python=sys.version,mode='current' if current else 'frozen',total=len(results),passed=sum(r['status']=='PASS' for r in results),results=results)

def compare(old,new):
    a=strict(Path(old).read_bytes());b=strict(Path(new).read_bytes())
    require(a['format']==b['format']=='cornfieldlabs-replay-v1','invalid replay report')
    require(a['integrity']['manifest_sha256']==b['integrity']['manifest_sha256'],'different capsule pins')
    x={r['id']:r for r in a['results']};y={r['id']:r for r in b['results']}
    require(len(x)==len(a['results']) and len(y)==len(b['results']),'duplicate replay IDs')
    common=sorted(x.keys()&y.keys());changed=[];stable=0
    for k in common:
        before,after=x[k],y[k]
        if before['status']==after['status'] and before.get('reported_verdict')==after.get('reported_verdict'):stable+=1
        else:changed.append(dict(id=k,before=before['status'],after=after['status'],before_verdict=before.get('reported_verdict'),after_verdict=after.get('reported_verdict')))
    return dict(common=len(common),stable=stable,changed=changed,missing_in_new=sorted(x.keys()-y.keys()),new_only=sorted(y.keys()-x.keys()),regressions=sum(x[k]['status']=='PASS' and y[k]['status']!='PASS' for k in common),manifest_sha256=a['integrity']['manifest_sha256'])

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    f=sub.add_parser('freeze');f.add_argument('root');f.add_argument('archive');f.add_argument('--plan',required=True);f.add_argument('--scope',action='append',help='explicit relative file/directory; repeat to override default local scopes')
    c=sub.add_parser('compare');c.add_argument('old');c.add_argument('new')
    for name in ('verify','replay'):
        v=sub.add_parser(name);v.add_argument('archive');v.add_argument('--pin')
        if name=='replay':v.add_argument('--trust-code',action='store_true');v.add_argument('--current');v.add_argument('--timeout',type=float,default=45);v.add_argument('--out');v.add_argument('--quick',action='store_true');v.add_argument('--start',type=int,default=0);v.add_argument('--stop',type=int);v.add_argument('--ledger',help='new JSONL progress file, preserved even on interruption')
    a=p.parse_args()
    try:
        if a.cmd=='freeze':r=freeze(a.root,a.archive,a.plan,tuple(a.scope) if a.scope else SCOPES)
        elif a.cmd=='verify':r=verify(a.archive,a.pin)
        elif a.cmd=='compare':r=compare(a.old,a.new)
        else:r=replay(a.archive,a.pin,a.trust_code,a.current,a.timeout,a.quick,a.start,a.stop,a.ledger)
        if getattr(a,'out',None):Path(a.out).write_bytes(canonical(r))
        print(json.dumps(r,indent=2));return int(a.cmd=='replay' and r['passed']!=r['total'])
    except (OSError,ValueError,KeyError,TypeError,RuntimeError,zipfile.BadZipFile,RecursionError) as e:
        print(json.dumps(dict(status='REJECTED',reason=str(e))));return 2
if __name__=='__main__':raise SystemExit(main())
