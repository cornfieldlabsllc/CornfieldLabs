#!/usr/bin/env python3
"""Evidence Freezer regression laboratory. Standard library only.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse, json, tempfile, zipfile, stat, warnings, shutil
from pathlib import Path
import CornfieldLabs_Evidence_Freezer as F

def audit(hardy):
    checks=[]
    def check(name,condition):
        if not condition:raise AssertionError(name)
        checks.append(name);print('PASS',name)
    def reject(name,fn):
        try:fn()
        except (ValueError,KeyError,TypeError,OSError,zipfile.BadZipFile,RuntimeError):check(name,True)
        else:check(name,False)
    with tempfile.TemporaryDirectory() as td:
        t=Path(td);root=t/'src';root.mkdir();shutil.copyfile(hardy,root/'CornfieldLabs_Hardy.py')
        (root/'test.cnf').write_text('p cnf 1 2\n1 0\n-1 0\n')
        (root/'proof.json').write_text('{"verdict":"UNSAT","format":"rup-v1","proof":[[]]}\n')
        plan=t/'plan.json';plan.write_bytes(F.canonical([dict(id='real-rup',checker='CornfieldLabs_Hardy.py',args=['verify','@test.cnf','@proof.json'],expect='UNSAT')]))
        a=t/'a.zip';b=t/'b.zip';scope=('CornfieldLabs_Hardy.py','test.cnf','proof.json')
        seal=F.freeze(root,a,plan,scope);pin=seal['manifest_sha256'];F.freeze(root,b,plan,scope)
        check('deterministic capsule bytes in same environment',a.read_bytes()==b.read_bytes())
        check('pinned byte integrity',F.verify(a,pin)['pinned'])
        check('unbound verification is labeled unpinned',not F.verify(a)['pinned'])
        reject('wrong pin',lambda:F.verify(a,'0'*64))
        reject('overwrite',lambda:F.freeze(root,a,plan,scope))
        reject('execution without explicit trust',lambda:F.replay(a,pin))
        reject('execution without pin',lambda:F.replay(a,None,True))
        check('real archived RUP replay',F.replay(a,pin,True)['passed']==1)
        check('current checker replay',F.replay(a,pin,True,current=root)['passed']==1)
        empty=t/'empty';empty.mkdir();check('missing current checker is not silently replaced',F.replay(a,pin,True,current=empty)['results'][0]['status']=='MISSING_CHECKER')
        with zipfile.ZipFile(a) as z:original={i.filename:z.read(i) for i in z.infolist()}
        def mutate(name,changes=(),drop=(),extra=(),symlink=False):
            zpath=t/(name+'.zip')
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',UserWarning)
                with zipfile.ZipFile(zpath,'w') as z:
                    for k,v in original.items():
                        if k not in drop:F.zip_member(z,k,dict(changes).get(k,v))
                    for k,v in extra:F.zip_member(z,k,v)
                    if symlink:
                        info=zipfile.ZipInfo('link');info.create_system=3;info.external_attr=(stat.S_IFLNK|0o777)<<16;z.writestr(info,'../outside')
            return zpath
        key='snapshot/proof.json'
        for name,z in [('changed byte',mutate('changed',[(key,original[key].replace(b'UNSAT',b'XSAT!'))])),('missing member',mutate('missing',drop=[key])),('unlisted member',mutate('extra',extra=[('other.txt',b'x')])),('duplicate member',mutate('dupe',extra=[(key,original[key])])),('case collision',mutate('case',extra=[(key.upper(),b'x')])),('path traversal',mutate('traversal',extra=[('../escape',b'x')])),('absolute path',mutate('absolute',extra=[('/escape',b'x')])),('backslash path',mutate('backslash',extra=[('..\\escape',b'x')])),('symlink member',mutate('symlink',symlink=True)),('duplicate manifest key',mutate('jsonduplicate',[(F.MANIFEST,b'{"format":"x","format":"y"}\n')]))]:
            reject(name,lambda z=z:F.verify(z))
        # Demonstrate distinct integrity and truth checks: regenerate a valid
        # manifest over a satisfiable input and unchanged UNSAT evidence.
        (root/'test.cnf').write_text('p cnf 1 1\n1 0\n');bad=t/'fresh-but-false.zip';new=F.freeze(root,bad,plan,scope)
        check('new manifest is internally consistent',F.verify(bad,new['manifest_sha256'])['integrity']=='PASS')
        reject('resealed alteration fails original pin',lambda:F.verify(bad,pin))
        check('mathematically false but integrity-valid evidence rejected',F.replay(bad,new['manifest_sha256'],True)['passed']==0)
    return {'status':'PASS','checks':len(checks),'details':checks}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--hardy',default='CornfieldLabs_Hardy.py');a=p.parse_args();print(json.dumps(audit(Path(a.hardy)),indent=2))
