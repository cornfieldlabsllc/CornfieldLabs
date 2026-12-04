#!/usr/bin/env python3
# CornfieldLabs | The Living Harvest | Omega Genesis subsystem 1.0
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# https://polyformproject.org/licenses/noncommercial/1.0.0/
# Commercial licensing: CornfieldLabsllc@gmail.com
# The harvest becomes the seed. The seed becomes the harvest.
# CornfieldLabs — Where computational ideas grow.
"""The Living Harvest: fifteen original research engines in one source file.

The companion CornfieldLabs_Omega_Genesis.py is required for execution and
must match the pinned release. Each original source is embedded byte-for-byte
and independently addressable. Native modules run in a private temporary
stack, preserving their original __file__ paths and worker interfaces.
No external proof system, AI API or competition platform is used.
Python 3.10+; standard-library launcher. Optional native hardware features
retain their original dependencies. Importing this module does not run jobs.
Run --help for commands; run selftest for the integrated native replay.
Scoped mathematical research, not a universal decision procedure or a
physical laboratory validation. Only execute trusted source and jobs.
"""
from __future__ import annotations
import argparse
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

VERSION = "living-harvest-1.0"
ROOT = Path(__file__).resolve().parent
OMEGA = {'filename': 'CornfieldLabs_Omega_Genesis.py', 'sha256': 'cb27378ae00f60b255e390ba3378963eccfb57fd21be67718bba6911929e7087', 'bytes': 1940594, 'lines': 32284}
MANIFEST = {1: {'filename': 'CornfieldLabs_01_Mathematical_Genesis.py', 'sha256': '97472c059d84a9bcff5ea640dbbc59b3aa292f26d5a52792899b4862c1c492db', 'bytes': 33692, 'lines': 560}, 2: {'filename': 'CornfieldLabs_02_Algorithm_Genesis.py', 'sha256': '54c929d2e47a88676968d685515179e22f565a95f377525703e63df6c8e7f938', 'bytes': 26937, 'lines': 464}, 3: {'filename': 'CornfieldLabs_03_Hidden_Structure.py', 'sha256': '99a7c3c5794e9f9e719d8f5135c74346ec457ccd1fedaf79127abcd9fbd5ccd4', 'bytes': 26951, 'lines': 497}, 4: {'filename': 'CornfieldLabs_04_Mathematical_Civilization.py', 'sha256': '057b2b07cf3c4f9413ab28e86b70efd95bb496741529b4fcc1dd404812fd7fda', 'bytes': 31494, 'lines': 451}, 5: {'filename': 'CornfieldLabs_05_Eternal_Research.py', 'sha256': '0bb81a9444a9e53738937b16e6fd2c8f58010b705eff7d0a1734ee9c91ea5ea4', 'bytes': 19345, 'lines': 312}, 6: {'filename': 'CornfieldLabs_06_Negative_Knowledge.py', 'sha256': 'f4a67cd037b34916dff876742904e98d3391d7d7a6e5c02afbc6cafcd0f4de6e', 'bytes': 26877, 'lines': 410}, 7: {'filename': 'CornfieldLabs_07_Cross_Domain_Resonance.py', 'sha256': '445dc99c87ed3a65450a5931a95bd585144ae0d079b80ee7e4ea5b2cca382a1d', 'bytes': 24613, 'lines': 435}, 8: {'filename': 'CornfieldLabs_08_Mathematical_Regeneration.py', 'sha256': '2852f4acb488c1a6b8be6f00d3796fb917e8e39cc7b164050a08aff97b60161d', 'bytes': 23914, 'lines': 390}, 9: {'filename': 'CornfieldLabs_09_Spectral_Cognition.py', 'sha256': 'ce4941ef4af647495c8b8eba2b0661a5d45025c94e2ae3bd000abe7d6cdd386c', 'bytes': 25925, 'lines': 434}, 10: {'filename': 'CornfieldLabs_10_Spectral_Circuit_Genesis.py', 'sha256': 'f11b0db7ec48554c81ae28b99c74d4cc9fc425c2e6562b0e807334053bfeb778', 'bytes': 23553, 'lines': 403}, 11: {'filename': 'CornfieldLabs_11_Mathematical_Language_Genesis.py', 'sha256': '720a45f092eda74ee6386c18ce1d7ee541111f2995ba749fad8b0496540f6bff', 'bytes': 18336, 'lines': 362}, 12: {'filename': 'CornfieldLabs_12_Mathematical_Incarnation.py', 'sha256': '7e0c6f4c4cc0e69f62e9c1a595ba88734ec2f4741d283113c607a03b64bcca3e', 'bytes': 22483, 'lines': 422}, 13: {'filename': 'CornfieldLabs_13_Mathematical_Immortality.py', 'sha256': '7baec48960695e8657f5bc56acd47888e8493728b7e4bf8941d0681476e80418', 'bytes': 19354, 'lines': 269}, 14: {'filename': 'CornfieldLabs_14_Cognitive_Matter.py', 'sha256': 'ccf8d77a8c4c4493dfbf8a160d6aa9139c0a8ce6cb555f7a605f47d75ffcb91d', 'bytes': 22691, 'lines': 340}, 15: {'filename': 'CornfieldLabs_15_Intelligence_Compounding.py', 'sha256': 'a4fe8d4d0a77edc04b6e4972092ce155fca91bb4cda3586e21548418815e39bd', 'bytes': 31093, 'lines': 442}}

# Original modules: one literal per original source line; exact bytes.
SOURCES = {
    # CornfieldLabs_01_Mathematical_Genesis.py
    1: (
        b'#!/usr/bin/env python3\n'
        b'# =============================================================================\n'
        b'# CornfieldLabs | Mathematical Genesis | 01 of 15\n'
        b'# The autonomous discovery of mathematical structures\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# License: https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'#\n'
        b'# Discover. Name. Prove. Generalize. Preserve.\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow.\n'
        b'# =============================================================================\n'
        b'"""Autonomous polynomial algebra discovery, with independently checked laws.\n'
        b'\n'
        b'This is module 01 of the Omega Genesis extension series. Standalone Python 3.10+\n'
        b'standard library; optional export into the actual Omega Genesis Field. Nothing\n'
        b'is imported from outside CornfieldLabs. The search space is a user-chosen finite\n'
        b'coefficient lattice, not the space of all mathematical objects. The engine\n'
        b'invents definitions and certifies properties within this language; it does not\n'
        b'claim historical novelty for the resulting mathematics.\n'
        b'\n'
        b'Producer: enumerate polynomial binary operations, reject false laws using exact\n'
        b'sample witnesses, infer neutral elements by solving coefficient equations,\n'
        b'interpolate observations, mine affine lines through discovered coefficient\n'
        b'vectors and test universal laws on their parameterized operations.\n'
        b'\n'
        b'Verifier: derive the proposed law from its definition, compute conservative\n'
        b'coordinate degrees, and test equality on a complete rational interpolation grid.\n'
        b'The tensor-product interpolation theorem establishes equality everywhere, not\n'
        b'merely on sampled inputs. An exact counterexample refutes a universal law.\n'
        b'Neither producer screening nor SHA-256 is a proof. A separate Genesis normal-form\n'
        b'checker can independently replay all exported definitions and proved laws.\n'
        b'\n'
        b'Usage:\n'
        b'  python CornfieldLabs_01_Mathematical_Genesis.py selftest\n'
        b'  python CornfieldLabs_01_Mathematical_Genesis.py --field math-field discover\n'
        b'  python CornfieldLabs_01_Mathematical_Genesis.py --field math-field list\n'
        b'  python CornfieldLabs_01_Mathematical_Genesis.py --field math-field audit\n'
        b'  python CornfieldLabs_01_Mathematical_Genesis.py --field math-field export genesis-field\n'
        b'  python CornfieldLabs_01_Mathematical_Genesis.py --field math-field observe samples.json\n'
        b'  python CornfieldLabs_01_Mathematical_Genesis.py --field math-field evaluate ID 2 3\n'
        b'\n'
        b'Observation format: {"samples":[["0","0","0"],["0","1","1"],\n'
        b' ["1","0","1"],["1","1","3"]],"degree":1}.  Degree means individual\n'
        b' x and y degree; full-rank observations are required.  A fitted polynomial\n'
        b' is a definition consistent with observations, not a proven physical law.\n'
        b'\n'
        b'Memory is single-writer and content-addressed. Use trusted local code. Search\n'
        b'bounds and interpolation budgets prevent accidental massive grid enumeration;\n'
        b'resource exhaustion is UNRESOLVED, not proof. All equalities are identities\n'
        b' over Q, and hence also over R and C by polynomial extension. Rational neutral\n'
        b' elements are proved only for the specified algebra; no general group claim.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'from collections import Counter, defaultdict\n'
        b'from fractions import Fraction as Q\n'
        b'from itertools import product, combinations\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import json\n'
        b'import math\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import random\n'
        b'import sys\n'
        b'import tempfile\n'
        b'\n'
        b"VERSION = 'mathematical-genesis-1.0'\n"
        b"KERNEL = 'cornfield-interpolation-grid-1'\n"
        b'GRID_LIMIT = 200_000\n'
        b"LAWS = ('commutative','associative','idempotent','medial','left-self-distributive','right-self-distributive','neutral')\n"
        b'\n'
        b'class Invalid(ValueError): pass\n'
        b'class Budget(ValueError): pass\n'
        b'\n'
        b"def require(cond,msg='invalid mathematical record'):\n"
        b'    if not cond: raise Invalid(msg)\n'
        b'\n'
        b"def canonical(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(x): return hashlib.sha256(canonical(x).encode()).hexdigest()\n'
        b"def seal(x): return {**x,'sha256':digest(x)}\n"
        b'def rational(v):\n'
        b"    require(type(v) in (str,int),'exact rational required')\n"
        b'    return Q(v)\n'
        b'def rs(x): return str(Q(x))\n'
        b'def read(path):\n'
        b'    def unique(pairs):\n'
        b'        d={}\n'
        b'        for k,v in pairs:\n'
        b"            require(k not in d,'duplicate JSON key');d[k]=v\n"
        b'        return d\n'
        b"    def bad(v): raise Invalid('nonfinite JSON')\n"
        b'    return json.loads(Path(path).read_text(),object_pairs_hook=unique,parse_constant=bad)\n'
        b'def atomic(path,value):\n'
        b'    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)\n'
        b'    if path.exists():\n'
        b"        require(read(path)==value,'immutable record collision');return\n"
        b"    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.pending-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'w') as f:\n"
        b"            json.dump(value,f,indent=2,sort_keys=True);f.write('\\n');f.flush();os.fsync(f.fileno())\n"
        b'        os.link(tmp,path)\n'
        b'    finally: os.unlink(tmp)\n'
        b'\n'
        b'# Polynomial expressions use the native Omega Genesis AST grammar.  No eval.\n'
        b"def c(v): return ['q',rs(v)]\n"
        b"def v(name): return ['v',name]\n"
        b"def add(a,b): return ['+',a,b]\n"
        b"def mul(a,b): return ['*',a,b]\n"
        b"def power(a,n): return ['pow',a,n]\n"
        b'\n'
        b'def validate(e):\n'
        b"    require(type(e) is list and len(e)>=2,'bad expression')\n"
        b'    op=e[0]\n'
        b"    if op=='q': require(len(e)==2 and e==c(rational(e[1])))\n"
        b"    elif op=='v': require(len(e)==2 and e[1] in ('x','y','z','w','t'))\n"
        b"    elif op in ('+','-','*'):\n"
        b'        require(len(e)==3);validate(e[1]);validate(e[2])\n'
        b"    elif op=='pow':\n"
        b'        require(len(e)==3 and type(e[2]) is int and 0<=e[2]<=64);validate(e[1])\n'
        b"    else: raise Invalid('unknown expression')\n"
        b'    return e\n'
        b'\n'
        b'def degrees(e):\n'
        b'    op=e[0]\n'
        b"    if op=='q': return {}\n"
        b"    if op=='v': return {e[1]:1}\n"
        b'    a=degrees(e[1])\n'
        b"    if op=='pow':return {k:n*e[2] for k,n in a.items()}\n"
        b"    b=degrees(e[2]);return {k:(a.get(k,0)+b.get(k,0) if op=='*' else max(a.get(k,0),b.get(k,0))) for k in a.keys()|b.keys()}\n"
        b'\n'
        b'def evaluate(e,env):\n'
        b'    op=e[0]\n'
        b"    if op=='q':return Q(e[1])\n"
        b"    if op=='v':return env[e[1]]\n"
        b'    a=evaluate(e[1],env)\n'
        b"    if op=='pow':return a**e[2]\n"
        b'    b=evaluate(e[2],env)\n'
        b"    if op=='+':return a+b\n"
        b"    if op=='-':return a-b\n"
        b"    if op=='*':return a*b\n"
        b"    raise Invalid('unknown expression')\n"
        b'\n'
        b'def substitute(e,env):\n'
        b"    if e[0]=='v':return env.get(e[1],e)\n"
        b"    if e[0]=='q':return e\n"
        b"    if e[0]=='pow':return power(substitute(e[1],env),e[2])\n"
        b'    return [e[0],substitute(e[1],env),substitute(e[2],env)]\n'
        b'\n'
        b'def polynomial(terms):\n'
        b'    """Canonical operation: terms are [x exponent,y exponent,t exponent,coefficient]."""\n'
        b'    require(type(terms) is list and len(terms)<=256)\n'
        b'    seen=set();parts=[]\n'
        b'    for row in terms:\n'
        b'        require(type(row) is list and len(row)==4)\n'
        b'        i,j,k,a=row;require(all(type(n) is int and 0<=n<=16 for n in (i,j,k)))\n'
        b'        require((i,j,k) not in seen and a==rs(rational(a)) and Q(a)!=0);seen.add((i,j,k))\n'
        b'        factors=[]\n'
        b"        for name,n in zip(('x','y','t'),(i,j,k)):\n"
        b'            if n:factors.append(v(name) if n==1 else power(v(name),n))\n'
        b"        if a!='1' or not factors:factors.insert(0,c(a))\n"
        b'        term=factors[0]\n'
        b'        for b in factors[1:]:term=mul(term,b)\n'
        b'        parts.append(term)\n'
        b"    require(terms==sorted(terms,key=lambda r:r[:3]),'noncanonical terms')\n"
        b'    if not parts:return c(0)\n'
        b'    e=parts[0]\n'
        b'    for a in parts[1:]:e=add(e,a)\n'
        b'    return e\n'
        b'\n'
        b'def terms_for(basis,coeff):\n'
        b'    return sorted([[i,j,0,rs(a)] for (i,j),a in zip(basis,coeff) if a],key=lambda r:r[:3])\n'
        b'\n'
        b'def family_terms(basis,base,direction):\n'
        b'    return sorted([[i,j,k,rs(a)] for k,vec in enumerate((base,direction)) for (i,j),a in zip(basis,vec) if a],key=lambda r:r[:3])\n'
        b'\n'
        b"def name_for(terms):return 'CF_Concept_'+digest(terms)[:16]\n"
        b'\n'
        b'def definition_job(terms):\n'
        b'    polynomial(terms)\n'
        b"    return {'kind':'definition','name':name_for(terms),'terms':terms}\n"
        b'\n'
        b'def equations(body,law,neutral=None):\n'
        b'    # Authoritative law expansion. The checker never trusts supplied equations.\n'
        b"    def f(a,b): return substitute(body,{'x':a,'y':b})\n"
        b"    x,y,z,w=map(v,('x','y','z','w'))\n"
        b"    if law=='commutative':return [(f(x,y),f(y,x))]\n"
        b"    if law=='associative':return [(f(f(x,y),z),f(x,f(y,z)))]\n"
        b"    if law=='idempotent':return [(f(x,x),x)]\n"
        b"    if law=='medial':return [(f(f(x,y),f(z,w)),f(f(x,z),f(y,w)))]\n"
        b"    if law=='left-self-distributive':return [(f(x,f(y,z)),f(f(x,y),f(x,z)))]\n"
        b"    if law=='right-self-distributive':return [(f(f(x,y),z),f(f(x,z),f(y,z)))]\n"
        b"    if law=='neutral':\n"
        b"        require(neutral is not None);validate(neutral);require(set(degrees(neutral))<={'t'})\n"
        b'        return [(f(x,neutral),x),(f(neutral,x),x)]\n'
        b"    raise Invalid('unknown law')\n"
        b'\n'
        b'def grid_spec(a,b,limit=GRID_LIMIT):\n'
        b'    da,db=degrees(a),degrees(b);names=sorted(da.keys()|db.keys())\n'
        b'    ds=[max(da.get(k,0),db.get(k,0)) for k in names]\n'
        b'    n=math.prod(d+1 for d in ds)\n'
        b"    if n>limit:raise Budget(f'interpolation grid {n} exceeds {limit}')\n"
        b'    return names,ds,n\n'
        b'\n'
        b'def prove_equations(eqs,limit=GRID_LIMIT):\n'
        b'    # The producer can screen early, but a proof requires the complete grid.\n'
        b'    reports=[]\n'
        b'    for i,(a,b) in enumerate(eqs):\n'
        b'        names,ds,n=grid_spec(a,b,limit)\n'
        b'        for point in product(*(range(d+1) for d in ds)):\n'
        b'            env=dict(zip(names,map(Q,point)));left,right=evaluate(a,env),evaluate(b,env)\n'
        b'            if left!=right:\n'
        b"                return 'REFUTED',{'equation':i,'witness':{k:rs(t) for k,t in env.items()},'left':rs(left),'right':rs(right)}\n"
        b"        reports.append({'variables':names,'degree_bounds':ds,'grid_points':n})\n"
        b"    return 'PROVED',{'rule':'tensor-product-interpolation','grids':reports}\n"
        b'\n'
        b'def verify_equations(eqs,verdict,evidence):\n'
        b'    """Independent certificate reader, not a call to the search/proof producer.\n'
        b'\n'
        b'    Difference polynomial has degree at most d_i in variable i. A univariate\n'
        b'    degree-d polynomial with d+1 distinct roots is zero. Apply this fact one\n'
        b'    coordinate at a time to prove the tensor-grid theorem. Thus full equality\n'
        b'    on the checked grid proves a universal identity, including free parameter t.\n'
        b'    """\n'
        b"    if verdict=='REFUTED':\n"
        b"        require(set(evidence)=={'equation','witness','left','right'})\n"
        b"        i=evidence['equation'];require(type(i) is int and 0<=i<len(eqs));a,b=eqs[i]\n"
        b"        env={k:rational(t) for k,t in evidence['witness'].items()};require(set(env)==set(degrees(a))|set(degrees(b)))\n"
        b'        l,r=evaluate(a,env),evaluate(b,env)\n'
        b"        require(l!=r and evidence['left']==rs(l) and evidence['right']==rs(r),'false witness');return\n"
        b"    require(verdict=='PROVED' and set(evidence)=={'rule','grids'} and evidence['rule']=='tensor-product-interpolation')\n"
        b"    require(len(evidence['grids'])==len(eqs))\n"
        b"    for (a,b),cert in zip(eqs,evidence['grids']):\n"
        b'        names,ds,n=grid_spec(a,b)\n'
        b"        require(cert=={'variables':names,'degree_bounds':ds,'grid_points':n},'false degree bound')\n"
        b'        # Traverse the grid using mixed-radix indexing rather than itertools.product.\n'
        b'        for rank in range(n):\n'
        b'            env={};r=rank\n'
        b'            for name,d in zip(names,ds):r,k=divmod(r,d+1);env[name]=Q(k)\n'
        b"            require(evaluate(a,env)==evaluate(b,env),'false universal identity')\n"
        b'\n'
        b'def law_job(definition,law,neutral=None):\n'
        b"    return {'kind':'law','definition':definition,'law':law,'neutral':neutral}\n"
        b'\n'
        b'def deps(job):\n'
        b"    if job['kind']=='definition':return []\n"
        b"    if job['kind']=='law':return [job['definition']]\n"
        b"    if job['kind']=='family':return sorted(set([job['definition'],*job['members']]))\n"
        b"    raise Invalid('unknown job')\n"
        b'\n'
        b'def body_of(records,key):\n'
        b"    node=records[key];require(node['job']['kind']=='definition' and node['verdict']=='DEFINED');return polynomial(node['job']['terms'])\n"
        b'\n'
        b'def family_evidence(job,records):\n'
        b"    require(set(job)=={'kind','definition','members','parameters'})\n"
        b"    members=job['members'];params=job['parameters'];require(type(members) is list and len(members)>=2 and len(members)==len(params) and len(set(members))==len(members));require(len(set(map(rational,params)))==len(params))\n"
        b"    body=body_of(records,job['definition']);require('t' in degrees(body),'not parameterized')\n"
        b'    reports=[]\n'
        b'    for key,t in zip(members,params):\n'
        b"        a=body_of(records,key);require('t' not in degrees(a));b=substitute(body,{'t':c(rational(t))});names,ds,n=grid_spec(a,b)\n"
        b'        for point in product(*(range(d+1) for d in ds)):\n'
        b"            env=dict(zip(names,map(Q,point)));require(evaluate(a,env)==evaluate(b,env),'incorrect family membership')\n"
        b"        reports.append({'member':key,'parameter':rs(rational(t)),'grid_points':n})\n"
        b"    return {'memberships':reports,'rule':'exact-specialization'}\n"
        b'\n'
        b'def check(node,records):\n'
        b"    require(type(node) is dict and set(node)=={'kernel','job','dependencies','verdict','evidence','sha256'})\n"
        b"    require(node['kernel']==KERNEL and node['sha256']==digest({k:v for k,v in node.items() if k!='sha256'}),'invalid seal or kernel')\n"
        b"    j=node['job'];require(node['dependencies']==deps(j) and all(k in records for k in node['dependencies']),'missing dependency')\n"
        b"    if j['kind']=='definition':\n"
        b"        require(j==definition_job(j['terms']) and node['verdict']=='DEFINED' and node['evidence']=={'body':polynomial(j['terms'])})\n"
        b"    elif j['kind']=='law':\n"
        b"        require(set(j)=={'kind','definition','law','neutral'} and j['law'] in LAWS)\n"
        b"        require((j['neutral'] is not None)==(j['law']=='neutral'))\n"
        b"        verify_equations(equations(body_of(records,j['definition']),j['law'],j['neutral']),node['verdict'],node['evidence'])\n"
        b"    elif j['kind']=='family':\n"
        b"        require(node['verdict']=='PROVED' and node['evidence']==family_evidence(j,records))\n"
        b"    else:raise Invalid('unknown job')\n"
        b'    return True\n'
        b'\n'
        b'class Field:\n'
        b'    def __init__(self,root):\n'
        b"        self.root=Path(root);self.nodes=self.root/'nodes';self.nodes.mkdir(parents=True,exist_ok=True);self.good={};self.bad={};self.scan()\n"
        b'    def scan(self):\n'
        b'        pending={};self.good={};self.bad={}\n'
        b"        for path in sorted(self.nodes.glob('*.json')):\n"
        b'            try:\n'
        b"                node=read(path);require(node['sha256']==path.stem);require(node['dependencies']==deps(node['job']));pending[path.stem]=node\n"
        b'            except Exception as e:self.bad[path.stem]=str(e)\n'
        b'        while pending:\n'
        b'            progressed=False\n'
        b'            for key,node in list(pending.items()):\n'
        b"                ds=node['dependencies']\n"
        b"                if any(d in self.bad or (d not in pending and d not in self.good) for d in ds):self.bad[key]='missing or quarantined dependency'\n"
        b'                elif any(d not in self.good for d in ds):continue\n'
        b'                else:\n'
        b'                    try:check(node,self.good);self.good[key]=node\n'
        b'                    except Exception as e:self.bad[key]=str(e)\n'
        b'                del pending[key];progressed=True\n'
        b"            if not progressed:self.bad.update({k:'cyclic dependencies' for k in pending});break\n"
        b'        return self\n'
        b'    def put(self,job,verdict,evidence):\n'
        b"        node=seal({'kernel':KERNEL,'job':job,'dependencies':deps(job),'verdict':verdict,'evidence':evidence});key=node['sha256']\n"
        b"        check(node,self.good);atomic(self.nodes/(key+'.json'),node);self.good[key]=node;return key\n"
        b"    def define(self,terms):return self.put(definition_job(terms),'DEFINED',{'body':polynomial(terms)})\n"
        b'    def law(self,key,law,neutral=None):\n'
        b'        j=law_job(key,law,neutral);verdict,evidence=prove_equations(equations(body_of(self.good,key),law,neutral));return self.put(j,verdict,evidence)\n'
        b'    def family(self,key,members,parameters):\n'
        b"        j={'kind':'family','definition':key,'members':members,'parameters':list(map(rs,parameters))};return self.put(j,'PROVED',family_evidence(j,self.good))\n"
        b'    def report(self):\n'
        b"        return {'records':len(self.good),'quarantined':self.bad,'kinds':dict(Counter(n['job']['kind'] for n in self.good.values())),'verdicts':dict(Counter(n['verdict'] for n in self.good.values())), 'definitions':[{'id':k,'name':n['job']['name'],'terms':n['job']['terms'],'laws':{l['job']['law']:l['verdict'] for l in self.good.values() if l['job']['kind']=='law' and l['job']['definition']==k}} for k,n in sorted(self.good.items()) if n['job']['kind']=='definition']}\n"
        b'\n'
        b'# -----------------------------------------------------------------------------\n'
        b'# Autonomous producer. No associativity identity is built into the candidates.\n'
        b'# The lattice is generic; any accepted operation must pass the independent grid.\n'
        b'# -----------------------------------------------------------------------------\n'
        b'def eval_coeff(basis,coeff,x,y):return sum(a*x**i*y**j for (i,j),a in zip(basis,coeff))\n'
        b'\n'
        b'def sample_associative(basis,coeff):\n'
        b'    def f(x,y):return eval_coeff(basis,coeff,x,y)\n'
        b'    for x,y,z in ((0,1,2),(1,-1,2),(-2,1,0),(2,3,-1),(1,1,0),(-1,0,1),(2,2,3)):\n'
        b'        if f(f(x,y),z)!=f(x,f(y,z)):return False\n'
        b'    return True\n'
        b'\n'
        b'def neutral_candidates(basis,coeff,radius):\n'
        b'    # Enumerate rational candidate neutral elements; not a complete solver for\n'
        b'    # arbitrary polynomial identity constraints. Include linear roots from the\n'
        b'    # coefficients of f(x,e)-x and f(e,x)-x when the equations are linear in e.\n'
        b'    candidates={Q(i,j) for j in range(1,radius+2) for i in range(-radius-1,radius+2)}\n'
        b'    for swap in (False,True):\n'
        b'        polys=defaultdict(lambda:defaultdict(Q))\n'
        b'        for (i,j),a in zip(basis,coeff):\n'
        b'            if swap:i,j=j,i\n'
        b'            polys[i][j]+=a\n'
        b'        polys[1][0]-=1\n'
        b'        for p in polys.values():\n'
        b'            if not any(a for k,a in p.items() if k>1) and p[1]:candidates.add(-p[0]/p[1])\n'
        b'    return sorted(candidates)\n'
        b'\n'
        b'def quick_law(body,law,neutral=None):\n'
        b'    eqs=equations(body,law,neutral)\n'
        b'    # Exact sampling is a rejection filter only; success is not a proof.\n'
        b'    for a,b in eqs:\n'
        b'        names=sorted(degrees(a).keys()|degrees(b).keys())\n'
        b'        for values in (tuple(0 for _ in names),tuple(range(1,len(names)+1)),tuple((-1)**i*(i+1) for i in range(len(names)))):\n'
        b'            env=dict(zip(names,map(Q,values)))\n'
        b'            if evaluate(a,env)!=evaluate(b,env):return False\n'
        b'    return True\n'
        b'\n'
        b'def classify(field,key,neutral_candidates_=(),negative=False):\n'
        b'    body=body_of(field.good,key);out={}\n'
        b'    for law in LAWS[:-1]:\n'
        b'        if quick_law(body,law) or negative:\n'
        b'            try:\n'
        b"                p=field.law(key,law);out[law]=field.good[p]['verdict']\n"
        b"            except Budget:out[law]='UNRESOLVED'\n"
        b"        else:out[law]='SCREENED_FALSE'\n"
        b'    for e in neutral_candidates_:\n'
        b'        neutral=c(e)\n'
        b"        if quick_law(body,'neutral',neutral):\n"
        b"            p=field.law(key,'neutral',neutral)\n"
        b"            if field.good[p]['verdict']=='PROVED':out['neutral']=rs(e);break\n"
        b'    return out\n'
        b'\n'
        b'def line(a,b):\n'
        b'    # Canonical affine line: pivot coordinate equals parameter t.\n'
        b'    direction=tuple(Q(y)-Q(x) for x,y in zip(a,b));pivot=next(i for i,u in enumerate(direction) if u)\n'
        b'    direction=tuple(u/direction[pivot] for u in direction);base=tuple(Q(x)-Q(a[pivot])*u for x,u in zip(a,direction))\n'
        b'    return base,direction,pivot\n'
        b'\n'
        b'def discover(field,radius=1,degree=1,max_candidates=100000,max_families=24):\n'
        b"    require(type(radius) is int and 1<=radius<=4 and degree in (1,2),'radius 1..4, individual-degree mode 1 or 2')\n"
        b"    require(not field.bad,'audit and repair field before discovery')\n"
        b'    # Mode 1 is multiaffine, mode 2 total-degree quadratic (includes xy).\n'
        b'    basis=[(0,0),(0,1),(1,0),(1,1)] if degree==1 else [(0,0),(0,1),(0,2),(1,0),(1,1),(2,0)]\n'
        b"    size=(2*radius+1)**len(basis);require(size<=max_candidates,'coefficient lattice exceeds budget')\n"
        b'    accepted={};tested=0;screened=0;law_counts=Counter()\n'
        b'    for coeff in product(range(-radius,radius+1),repeat=len(basis)):\n'
        b'        tested+=1\n'
        b'        if not sample_associative(basis,coeff):screened+=1;continue\n'
        b'        terms=terms_for(basis,coeff);body=polynomial(terms)\n'
        b"        if prove_equations(equations(body,'associative'))[0]!='PROVED':continue\n"
        b'        key=field.define(terms);laws=classify(field,key,neutral_candidates(basis,coeff,radius),negative=True)\n'
        b'        accepted[tuple(map(Q,coeff))]=(key,laws)\n'
        b"        law_counts.update(k for k,value in laws.items() if value=='PROVED' or (k=='neutral' and value not in ('UNRESOLVED','REFUTED')))\n"
        b'    lines=defaultdict(set)\n'
        b'    # Mine recurring patterns by affine interpolation of coefficient vectors.\n'
        b'    for a,b in combinations(accepted,2):\n'
        b'        key=line(a,b);lines[key].update((a,b))\n'
        b'    families=[];attempts=0\n'
        b'    for (base,direction,pivot),members in sorted(lines.items(),key=lambda item:(-len(item[1]),item[0])):\n'
        b'        if len(members)<3:continue\n'
        b'        if len(families)>=max_families:break\n'
        b'        attempts+=1;terms=family_terms(basis,base,direction);body=polynomial(terms)\n'
        b"        if not quick_law(body,'associative'):continue\n"
        b"        try: verdict,ev=prove_equations(equations(body,'associative'))\n"
        b'        except Budget:continue\n'
        b"        if verdict!='PROVED':continue\n"
        b'        key=field.define(terms);members=sorted(members);ids=[accepted[a][0] for a in members];params=[a[pivot] for a in members]\n'
        b'        membership=field.family(key,ids,params)\n'
        b'        # Common neutral elements are hypotheses; verify over ALL rational t.\n'
        b"        neutral=set.intersection(*[{l['neutral']} if 'neutral' in l else set() for _,l in (accepted[a] for a in members)])\n"
        b'        laws=classify(field,key,map(Q,sorted(neutral)),negative=True)\n'
        b"        families.append({'definition':key,'name':name_for(terms),'terms':terms,'observed_members':len(members),'membership_proof':membership,'laws':laws})\n"
        b"    return {'version':VERSION,'lattice_candidates':size,'tested':tested,'screened_nonassociative':screened,'certified_associative_operations':len(accepted),'law_counts':dict(law_counts),'parameter_families_tested':attempts,'certified_parameter_families':families,'field_records':len(field.good),'scope':'rational polynomial binary operations; no historical priority claim'}\n"
        b'\n'
        b'# -----------------------------------------------------------------------------\n'
        b'# Discovery from observations: exact interpolation without knowing coefficients.\n'
        b'# -----------------------------------------------------------------------------\n'
        b'def interpolate(samples,degree):\n'
        b'    require(type(degree) is int and 0<=degree<=4)\n'
        b'    basis=list(product(range(degree+1),repeat=2));n=len(basis)\n'
        b"    require(type(samples) is list and n<=len(samples)<=10000,'insufficient observations or sample budget exceeded')\n"
        b'    require(all(type(row) is list and len(row)==3 for row in samples))\n'
        b'    rows=[list(map(rational,row)) for row in samples]\n'
        b'    a=[[x**i*y**j for i,j in basis]+[z] for x,y,z in rows];pivot=0\n'
        b'    for col in range(n):\n'
        b'        r=next((r for r in range(pivot,len(a)) if a[r][col]),None)\n'
        b"        if r is None:raise Invalid('observations do not uniquely determine polynomial')\n"
        b'        a[pivot],a[r]=a[r],a[pivot];p=a[pivot][col];a[pivot]=[x/p for x in a[pivot]]\n'
        b'        for r in range(len(a)):\n'
        b'            if r!=pivot and a[r][col]:\n'
        b'                k=a[r][col];a[r]=[x-k*y for x,y in zip(a[r],a[pivot])]\n'
        b'        pivot+=1\n'
        b"    require(all(any(r[:n]) or not r[n] for r in a),'inconsistent observations');coeff=[a[i][n] for i in range(n)]\n"
        b"    require(all(eval_coeff(basis,coeff,x,y)==z for x,y,z in rows),'interpolation mismatch')\n"
        b'    return basis,coeff\n'
        b'\n'
        b'def observe(field,data):\n'
        b"    require(set(data)=={'samples','degree'} and not field.bad)\n"
        b"    basis,coeff=interpolate(data['samples'],data['degree']);key=field.define(terms_for(basis,coeff))\n"
        b'    laws=classify(field,key,neutral_candidates(basis,coeff,2),negative=True)\n'
        b"    receipt=seal({'kind':'observation','definition':key,'data':data,'scope':'unique polynomial fit within chosen degree; not a universal assertion about the source of samples'})\n"
        b"    atomic(field.root/'observations'/(receipt['sha256']+'.json'),receipt)\n"
        b"    return {'definition':key,'name':field.good[key]['job']['name'],'terms':field.good[key]['job']['terms'],'laws':laws,'observation_receipt':receipt['sha256']}\n"
        b'\n'
        b'# -----------------------------------------------------------------------------\n'
        b'# Native CornfieldLabs integration. Export definitions as actual Genesis macros;\n'
        b'# export only proven laws as native polynomial identities over the same macros.\n'
        b'# No external theorem system. Genesis independently normalizes the expressions.\n'
        b'# -----------------------------------------------------------------------------\n'
        b'def load_genesis(path):\n'
        b"    path=Path(path).resolve();require(path.is_file(),'Omega Genesis source not found')\n"
        b"    spec=importlib.util.spec_from_file_location('CornfieldLabs_Omega_Genesis',path);require(spec is not None and spec.loader is not None)\n"
        b'    module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module);return module\n'
        b'\n'
        b'def export(field,root,source):\n'
        b"    require(not field.bad,'quarantined field');g=load_genesis(source);native=g.Field(root);require(not native.bad,'native field has quarantined records');mapping={};law_ids=[];family_ids=[]\n"
        b'    for key,node in sorted(field.good.items()):\n'
        b"        j=node['job']\n"
        b"        if j['kind']!='definition':continue\n"
        b"        body=polynomial(j['terms']);params=sorted(degrees(body));# Include x,y even for projections/constants? Genesis requires exact free variables.\n"
        b"        native_node=native.add({'kind':'definition','name':j['name'],'params':params,'original':body,'body':body,'trace':[]});mapping[key]=native_node['sha256']\n"
        b'    def call(key,x,y,t=None):\n'
        b"        body=body_of(field.good,key);env={'x':x,'y':y,'t':v('t') if t is None else t}\n"
        b"        return ['call',mapping[key],*[env[k] for k in sorted(degrees(body))]]\n"
        b'    # Build law ASTs using calls, not expanded polynomials, to expose dependencies.\n'
        b"    x,y,z,w=map(v,('x','y','z','w'))\n"
        b'    for key,node in sorted(field.good.items()):\n'
        b"        j=node['job']\n"
        b"        if j['kind']=='law' and node['verdict']=='PROVED':\n"
        b"            f=lambda a,b:call(j['definition'],a,b)\n"
        b"            law=j['law']\n"
        b"            if law=='commutative':pairs=[(f(x,y),f(y,x))]\n"
        b"            elif law=='associative':pairs=[(f(f(x,y),z),f(x,f(y,z)))]\n"
        b"            elif law=='idempotent':pairs=[(f(x,x),x)]\n"
        b"            elif law=='medial':pairs=[(f(f(x,y),f(z,w)),f(f(x,z),f(y,w)))]\n"
        b"            elif law=='left-self-distributive':pairs=[(f(x,f(y,z)),f(f(x,y),f(x,z)))]\n"
        b"            elif law=='right-self-distributive':pairs=[(f(f(x,y),z),f(f(x,z),f(y,z)))]\n"
        b"            elif law=='neutral':pairs=[(f(x,j['neutral']),x),(f(j['neutral'],x),x)]\n"
        b"            else:raise Invalid('unrecognized law')\n"
        b'            for a,b in pairs:\n'
        b"                r=native.add({'kind':'identity','left':a,'right':b});require(r['verdict']=='PROVED','native verification failed');law_ids.append(r['sha256'])\n"
        b"        elif j['kind']=='family':\n"
        b"            for member,t in zip(j['members'],j['parameters']):\n"
        b"                r=native.add({'kind':'identity','left':call(j['definition'],x,y,c(Q(t))),'right':call(member,x,y)});require(r['verdict']=='PROVED');family_ids.append(r['sha256'])\n"
        b'    native.scan();require(not native.bad)\n'
        b"    return {'definitions':mapping,'law_records':law_ids,'specialization_records':family_ids,'native_graph':native.graph()}\n"
        b'\n'
        b'# -----------------------------------------------------------------------------\n'
        b'# Internal controls. Tests are not independent historical novelty assessments.\n'
        b'# -----------------------------------------------------------------------------\n'
        b'def selftest(source=None):\n'
        b"    with tempfile.TemporaryDirectory(prefix='cf-concept-') as tmp:\n"
        b"        field=Field(Path(tmp)/'field');r=discover(field,radius=1,max_families=24)\n"
        b"        require(r['tested']==81 and r['certified_associative_operations']>0 and r['certified_parameter_families'])\n"
        b'        # The secret coefficients are not supplied to the interpolator.\n'
        b'        hidden=lambda x,y:x+y+Q(7,3)*x*y\n'
        b"        data={'degree':1,'samples':[[rs(x),rs(y),rs(hidden(x,y))] for x,y in product((Q(-1),Q(2),Q(3,2)),repeat=2)]}\n"
        b"        obs=observe(field,data);require(obs['laws']['associative']=='PROVED' and obs['laws']['neutral']=='0')\n"
        b"        body=body_of(field.good,obs['definition']);rng=random.Random(20261204)\n"
        b'        for _ in range(100):\n'
        b"            x,y=Q(rng.randint(-9,9),rng.randint(1,9)),Q(rng.randint(-9,9),rng.randint(1,9));require(evaluate(body,{'x':x,'y':y})==hidden(x,y))\n"
        b'        # Find, rather than supply, a parameterized family; verify a held-out\n'
        b'        # rational t outside the original integer lattice using its specializations.\n'
        b'        target=None\n'
        b"        for f in r['certified_parameter_families']:\n"
        b"            if f['terms']==[[0,1,0,'1'],[1,0,0,'1'],[1,1,1,'1']]:target=f;break\n"
        b"        require(target is not None,'expected discovered family absent')\n"
        b"        specialization=field.family(target['definition'],[obs['definition'],next(k for k,n in field.good.items() if n['job']['kind']=='definition' and n['job']['terms']==[[0,1,0,'1'],[1,0,0,'1']])],[Q(7,3),0])\n"
        b'        # Explicit negative mathematical result; a hash cannot turn it into truth.\n'
        b"        badop=field.define([[0,1,0,'-1'],[1,0,0,'1']]);false_id=field.law(badop,'associative');require(field.good[false_id]['verdict']=='REFUTED')\n"
        b'        attacks=0\n'
        b'        for k,n in list(field.good.items()):\n'
        b"            if n['job']['kind']!='law':continue\n"
        b"            b=json.loads(canonical(n));b.pop('sha256');b['verdict']='PROVED' if n['verdict']=='REFUTED' else 'REFUTED'\n"
        b'            try:check(seal(b),field.good)\n'
        b'            except (ValueError,KeyError,TypeError):attacks+=1\n'
        b"            else:raise Invalid('forged verdict accepted')\n"
        b'        # Resealed incorrect mathematical proof with plausible grid metadata.\n'
        b"        n=field.good[false_id];a,b=equations(body_of(field.good,badop),'associative')[0];names,ds,points=grid_spec(a,b)\n"
        b"        forged={k:v for k,v in n.items() if k!='sha256'};forged['verdict']='PROVED';forged['evidence']={'rule':'tensor-product-interpolation','grids':[{'variables':names,'degree_bounds':ds,'grid_points':points}]}\n"
        b'        try:check(seal(forged),field.good)\n'
        b'        except Invalid:attacks+=1\n'
        b"        else:raise Invalid('false identity accepted')\n"
        b'        # A parameter law that holds at t=0 but fails generically must be refuted.\n'
        b"        p=field.define([[0,1,0,'1'],[1,0,0,'1'],[1,0,1,'1']]);pid=field.law(p,'associative');require(field.good[pid]['verdict']=='REFUTED')\n"
        b'        before=len(field.good);field=Field(field.root);require(len(field.good)==before and not field.bad)\n'
        b"        path=field.nodes/(target['definition']+'.json');saved=path.read_bytes();path.unlink();field.scan();require(specialization in field.bad and obs['definition'] in field.good);quarantine=len(field.bad);path.write_bytes(saved);field.scan();require(not field.bad and len(field.good)==before)\n"
        b"        result={'version':VERSION,'status':'PASS','lattice_candidates':r['tested'],'associative_operations':r['certified_associative_operations'],'family_count':len(r['certified_parameter_families']),'family_example':target,'unseen_rational_specialization':'7/3','interpolation_holdout_controls':100,'refuted_universal_parameter_law':'PASS','resealed_attacks_rejected':attacks,'quarantined_dependents':quarantine,'field_records':before,'restart':'PASS','historical_novelty':'NOT_ESTABLISHED'}\n"
        b'        if source is not None:\n'
        b"            ex=export(field,Path(tmp)/'genesis',source);result['native_genesis']={'definitions':len(ex['definitions']),'law_records':len(ex['law_records']),'specialization_records':len(ex['specialization_records']),'verified_nodes':ex['native_graph']['verified'],'status':'PASS'}\n"
        b'        return result\n'
        b'\n'
        b'def main():\n'
        b'    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)\n'
        b"    p.add_argument('--field',type=Path,default=Path('mathematical-genesis-field'));p.add_argument('--out',type=Path)\n"
        b"    sub=p.add_subparsers(dest='command',required=True)\n"
        b"    d=sub.add_parser('discover');d.add_argument('--radius',type=int,default=1);d.add_argument('--degree',type=int,default=1);d.add_argument('--max-candidates',type=int,default=100000);d.add_argument('--max-families',type=int,default=24)\n"
        b"    sub.add_parser('list');sub.add_parser('audit')\n"
        b"    a=sub.add_parser('observe');a.add_argument('data',type=Path)\n"
        b"    a=sub.add_parser('evaluate');a.add_argument('definition');a.add_argument('x');a.add_argument('y');a.add_argument('--t')\n"
        b"    a=sub.add_parser('law');a.add_argument('definition');a.add_argument('law',choices=LAWS);a.add_argument('--neutral')\n"
        b"    a=sub.add_parser('export');a.add_argument('directory',type=Path);a.add_argument('--genesis',type=Path,default=Path(__file__).with_name('CornfieldLabs_Omega_Genesis.py'))\n"
        b"    a=sub.add_parser('selftest');a.add_argument('--genesis',type=Path)\n"
        b'    args=p.parse_args()\n'
        b"    if args.command=='selftest':r=selftest(args.genesis)\n"
        b'    else:\n'
        b'        f=Field(args.field)\n'
        b"        if args.command=='discover':r=discover(f,args.radius,args.degree,args.max_candidates,args.max_families)\n"
        b"        elif args.command=='list':r=f.report()\n"
        b"        elif args.command=='audit':r={'verified':len(f.good),'quarantined':f.bad,'status':'QUARANTINED' if f.bad else 'PASS'}\n"
        b"        elif args.command=='observe':r=observe(f,read(args.data))\n"
        b"        elif args.command=='export':r=export(f,args.directory,args.genesis)\n"
        b"        elif args.command=='evaluate':\n"
        b"            b=body_of(f.good,args.definition);env={'x':Q(args.x),'y':Q(args.y)}\n"
        b"            if args.t is not None:env['t']=Q(args.t)\n"
        b"            require(set(degrees(b))<=set(env),'parameter required');r={'value':rs(evaluate(b,env)),'definition':args.definition}\n"
        b"        elif args.command=='law':\n"
        b"            require(not f.bad,'quarantined field');key=f.law(args.definition,args.law,c(Q(args.neutral)) if args.neutral is not None else None);r=f.good[key]\n"
        b'    if args.out:\n'
        b"        with args.out.open('x') as fp:json.dump(r,fp,indent=2,sort_keys=True);fp.write('\\n')\n"
        b'    print(json.dumps(r,indent=2,sort_keys=True));return 0\n'
        b'\n'
        b"if __name__=='__main__':\n"
        b'    try:raise SystemExit(main())\n'
        b'    except (ValueError,KeyError,TypeError,OSError,ArithmeticError) as e:\n'
        b"        print(json.dumps({'status':'INVALID_OR_UNRESOLVED','reason':str(e)}),file=sys.stderr);raise SystemExit(2)\n"
    ),
    # CornfieldLabs_02_Algorithm_Genesis.py
    2: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 02 Algorithm Genesis | Recursive Algorithm Discovery\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial inquiries: CornfieldLabsllc@gmail.com\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow. \xf0\x9f\x8c\xbd\n'
        b'"""Algorithms that become ingredients for other algorithms.\n'
        b'\n'
        b'A standalone, exact semigroup-power synthesis laboratory. Starting with a\n'
        b'single input x and an associative binary operation, discover straight-line\n'
        b'programs for x^n. The independent kernel interprets each register as a positive\n'
        b'integer exponent. Multiplication adds exponents; a call to a previously checked\n'
        b"algorithm multiplies its argument's exponent by the certified output exponent.\n"
        b'Induction over the instructions and the acyclic dependency graph proves the\n'
        b'result in EVERY associative semigroup, without assuming commutativity or an\n'
        b'identity. An arbitrary operation needs a separate associativity justification.\n'
        b'\n'
        b'Cost counts actual binary operations including expanded calls, not one per\n'
        b'macro. Lower counts do not imply lower wall-clock time, minimum chain length,\n'
        b'or a new complexity-class result. The synthesis search uses established addition\n'
        b'chains, binary powering and mixed-radix decomposition; historical novelty is\n'
        b'not asserted. No neural network, external prover or benchmark required.\n'
        b'\n'
        b'Examples (global options precede commands):\n'
        b'  python CornfieldLabs_02_Algorithm_Genesis.py selftest\n'
        b'  python CornfieldLabs_02_Algorithm_Genesis.py --field algorithm-field learn 15 255 3825\n'
        b'  python CornfieldLabs_02_Algorithm_Genesis.py --field algorithm-field list\n'
        b'  python CornfieldLabs_02_Algorithm_Genesis.py --field algorithm-field run ID 7 --mod 1009\n'
        b'  python CornfieldLabs_02_Algorithm_Genesis.py --field algorithm-field compose INNER_ID OUTER_ID\n'
        b'  python CornfieldLabs_02_Algorithm_Genesis.py --field algorithm-field audit\n'
        b'  python CornfieldLabs_02_Algorithm_Genesis.py --field algorithm-field export omega-field\n'
        b'\n'
        b'Use the same field directory to accumulate algorithms. JSON data is inert, never\n'
        b'executed as Python. Native integration imports only the trusted CornfieldLabs\n'
        b'source you specify. Records are immutable, single-writer files; missing or\n'
        b'invalid parents quarantine dependent algorithms. Finite memory, search limits,\n'
        b'integer sizes and recursion limits still apply. Use process limits for untrusted\n'
        b'or expensive inputs. This is not a sandbox or an arbitrary algorithm inventor.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'import copy\n'
        b'from fractions import Fraction as Q\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import itertools\n'
        b'import json\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import random\n'
        b'import re\n'
        b'import sys\n'
        b'import tempfile\n'
        b'\n'
        b"VERSION = 'algorithm-genesis-1.0'\n"
        b"KERNEL = 'semigroup-power-induction-v1'\n"
        b"HEX = re.compile(r'[0-9a-f]{64}\\Z')\n"
        b'\n'
        b'class Invalid(ValueError): pass\n'
        b'class SearchBudget(Exception): pass\n'
        b'\n'
        b"def need(ok, msg='invalid algorithm record'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b'\n'
        b'def integer(x, minimum=0):\n'
        b"    need(type(x) is int and x >= minimum, 'invalid integer'); return x\n"
        b'\n'
        b'def key(x):\n'
        b"    need(type(x) is str and HEX.fullmatch(x), 'invalid content address'); return x\n"
        b'\n'
        b'def keys(x, names):\n'
        b"    need(type(x) is dict and set(x) == set(names.split()), 'invalid schema')\n"
        b'\n'
        b"def canonical(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(x): return hashlib.sha256(canonical(x).encode()).hexdigest()\n'
        b"def seal(x): return {**x,'sha256':digest(x)}\n"
        b'\n'
        b'def read(path):\n'
        b'    def pairs(p):\n'
        b'        out={}\n'
        b'        for k,v in p:\n'
        b"            need(k not in out,'duplicate JSON key');out[k]=v\n"
        b'        return out\n'
        b"    def bad(x): raise Invalid('nonfinite JSON')\n"
        b'    return json.loads(Path(path).read_text(),object_pairs_hook=pairs,parse_constant=bad)\n'
        b'\n'
        b'def atomic(path,obj):\n'
        b'    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    if path.exists(): need(read(path)==obj,'immutable record conflict');return\n"
        b"    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.pending-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'w') as f:\n"
        b"            json.dump(obj,f,indent=2,sort_keys=True,allow_nan=False);f.write('\\n');f.flush();os.fsync(f.fileno())\n"
        b'        os.link(tmp,path)\n'
        b'    finally:os.unlink(tmp)\n'
        b'\n'
        b'# ---------------------------------------------------------------------------\n'
        b'# HARDY-style independent exact kernel. No calls into the producer. It checks\n'
        b'# all register references, all parent identities and every exponent/cost.\n'
        b"# A record's semantic contract is conditional on the operation's associativity.\n"
        b'# ---------------------------------------------------------------------------\n'
        b'def dependencies(program):\n'
        b"    need(type(program) is list,'program must be a list')\n"
        b'    ds=set()\n'
        b'    for op in program:\n'
        b"        need(type(op) is list and len(op)==3 and op[0] in ('mul','call'),'invalid instruction')\n"
        b"        if op[0]=='call': ds.add(key(op[1]))\n"
        b'    return sorted(ds)\n'
        b'\n'
        b'def binary_cost(n):\n'
        b'    integer(n,1);return n.bit_length()-1+n.bit_count()-1\n'
        b'\n'
        b'def semantics(program, parents):\n'
        b'    dependencies(program)\n'
        b'    exponents=[1];cost=0;uses=0;depth=0\n'
        b'    # Each instruction appends a new register. Input is register zero.\n'
        b'    def register(i):\n'
        b"        integer(i);need(i<len(exponents),'forward or missing register reference');return exponents[i]\n"
        b'    for tag,a,b in program:\n'
        b"        if tag=='mul':\n"
        b'            e=register(a)+register(b);cost+=1\n'
        b'        else:\n'
        b"            need(a in parents,'missing or quarantined macro')\n"
        b"            p=parents[a];need(p['verdict']=='PROVED' and p['kernel']==KERNEL,'unverified macro')\n"
        b"            e=p['job']['exponent']*register(b);cost+=p['evidence']['expanded_operations'];uses+=1\n"
        b"            depth=max(depth,1+p['evidence']['macro_depth'])\n"
        b'        exponents.append(e)\n'
        b'    # Reject dead code: every instruction must contribute to the result.\n'
        b'    live={len(program)}\n'
        b'    for i in range(len(program),0,-1):\n'
        b'        if i not in live:continue\n'
        b'        tag,a,b=program[i-1]\n'
        b'        live.add(b)\n'
        b"        if tag=='mul':live.add(a)\n"
        b"    need(len(live)==len(program)+1,'dead code or unused input')\n"
        b"    return {'register_exponents':exponents,'expanded_operations':cost,'macro_calls':uses,\n"
        b"            'macro_depth':depth,'registers':len(exponents),'binary_baseline':binary_cost(exponents[-1]),\n"
        b"            'rule':'positive powers in any associative semigroup'}\n"
        b'\n'
        b'def verify(node,parents):\n'
        b"    keys(node,'kernel job dependencies verdict evidence sha256')\n"
        b"    need(node['kernel']==KERNEL and node['verdict']=='PROVED','unsupported certificate')\n"
        b"    need(node['sha256']==digest({k:v for k,v in node.items() if k!='sha256'}),'hash mismatch')\n"
        b"    j=node['job'];keys(j,'kind exponent program');need(j['kind']=='semigroup-power')\n"
        b"    n=integer(j['exponent'],1);ds=dependencies(j['program']);need(node['dependencies']==ds,'dependency mismatch')\n"
        b"    need(all(d in parents for d in ds),'unavailable dependency')\n"
        b"    actual=semantics(j['program'],parents)\n"
        b"    need(actual['register_exponents'][-1]==n,'wrong output exponent')\n"
        b'    # Canonical serialization distinguishes Boolean values from integers.\n'
        b"    need(canonical(node['evidence'])==canonical(actual),'false evidence or operation count')\n"
        b'    return True\n'
        b'\n'
        b'class Field:\n'
        b'    def __init__(self,root):\n'
        b"        self.root=Path(root);self.nodes=self.root/'nodes';self.nodes.mkdir(parents=True,exist_ok=True);self.scan()\n"
        b'    def scan(self):\n'
        b'        self.good={};self.bad={};pending={}\n'
        b"        for p in sorted(self.nodes.glob('*.json')):\n"
        b'            try:\n'
        b"                n=read(p);need(n['sha256']==p.stem);key(p.stem)\n"
        b"                need(n['dependencies']==dependencies(n['job']['program']))\n"
        b'                pending[p.stem]=n\n'
        b'            except Exception as e:self.bad[p.stem]=str(e)\n'
        b'        while pending:\n'
        b'            progress=False\n'
        b'            for k,n in list(pending.items()):\n'
        b"                ds=n['dependencies']\n"
        b'                if any(d in self.bad or d not in pending and d not in self.good for d in ds):\n'
        b"                    self.bad[k]='missing or quarantined dependency'\n"
        b'                elif not all(d in self.good for d in ds):continue\n'
        b'                else:\n'
        b'                    try:verify(n,self.good);self.good[k]=n\n'
        b'                    except Exception as e:self.bad[k]=str(e)\n'
        b'                del pending[k];progress=True\n'
        b"            if not progress:self.bad.update({k:'cyclic dependencies' for k in pending});break\n"
        b'        return self\n'
        b'    def add(self,n,program):\n'
        b"        integer(n,1);j={'kind':'semigroup-power','exponent':n,'program':program}\n"
        b"        a=seal({'kernel':KERNEL,'job':j,'dependencies':dependencies(program),'verdict':'PROVED','evidence':semantics(program,self.good)})\n"
        b"        verify(a,self.good);atomic(self.nodes/(a['sha256']+'.json'),a);self.good[a['sha256']]=a;return a\n"
        b'    def library(self):\n'
        b'        out={}\n'
        b'        for k,a in sorted(self.good.items()):\n'
        b"            n=a['job']['exponent'];score=(a['evidence']['expanded_operations'],k)\n"
        b"            if n not in out or score<(self.good[out[n]]['evidence']['expanded_operations'],out[n]):out[n]=k\n"
        b'        return out\n'
        b'    def report(self):\n'
        b"        return {'verified':len(self.good),'quarantined':self.bad,'edges':[[d,k] for k,a in sorted(self.good.items()) for d in a['dependencies']],\n"
        b"                'algorithms':[{'id':k,'exponent':a['job']['exponent'],'operations':a['evidence']['expanded_operations'],'binary_baseline':a['evidence']['binary_baseline'],'macro_depth':a['evidence']['macro_depth']} for k,a in sorted(self.good.items(),key=lambda z:(z[1]['job']['exponent'],z[0]))]}\n"
        b'    def audit(self):\n'
        b'        self.scan();return self.report()\n'
        b'\n'
        b'# ---------------------------------------------------------------------------\n'
        b'# Producer. All candidate search paths are separate from the verifier.\n'
        b'# ---------------------------------------------------------------------------\n'
        b'class Builder:\n'
        b'    def __init__(self,parents):self.parents=parents;self.program=[];self.exp=[1];self.by_exp={1:0}\n'
        b'    def mul(self,a,b):\n'
        b'        e=self.exp[a]+self.exp[b]\n'
        b'        if e in self.by_exp:return self.by_exp[e]\n'
        b"        self.program.append(['mul',a,b]);self.exp.append(e);self.by_exp[e]=len(self.program);return len(self.program)\n"
        b'    def call(self,k,b):\n'
        b"        e=self.parents[k]['job']['exponent']*self.exp[b]\n"
        b'        if e in self.by_exp:return self.by_exp[e]\n'
        b"        self.program.append(['call',k,b]);self.exp.append(e);self.by_exp[e]=len(self.program);return len(self.program)\n"
        b'    def binary(self,n):\n'
        b'        integer(n,1);r=0\n'
        b'        for bit in bin(n)[3:]:\n'
        b'            r=self.mul(r,r)\n'
        b"            if bit=='1':r=self.mul(r,0)\n"
        b'        return r\n'
        b'    def available(self,n,library):\n'
        b'        if n==1:return 0\n'
        b'        k=library.get(n)\n'
        b"        if k and self.parents[k]['evidence']['expanded_operations']<=binary_cost(n):return self.call(k,0)\n"
        b'        return self.binary(n)\n'
        b'    def finish(self,r):\n'
        b'        # Compact away unused instructions; preserve sharing and topological order.\n'
        b'        live={r}\n'
        b'        for i in range(r,0,-1):\n'
        b'            if i in live:\n'
        b'                tag,a,b=self.program[i-1];live.add(b)\n'
        b"                if tag=='mul':live.add(a)\n"
        b'        rename={0:0};out=[]\n'
        b'        for i in sorted(live-{0}):\n'
        b"            tag,a,b=self.program[i-1];out.append([tag,rename[a] if tag=='mul' else a,rename[b]]);rename[i]=len(out)\n"
        b'        return out\n'
        b'\n'
        b'def binary_program(n,parents):\n'
        b'    b=Builder(parents);return b.finish(b.binary(n))\n'
        b'\n'
        b'def chain_search(n,max_visits=100000):\n'
        b'    """Bounded exact-depth search over strictly increasing addition chains.\n'
        b'    If it completes at a depth, all smaller depths have been exhausted. We\n'
        b'    report search completion, not a kernel-certified lower bound. The program\n'
        b'    itself is always independently checked. Pruning by repeated doubling is\n'
        b'    safe: a chain cannot more than double its largest entry in one step.\n'
        b'    """\n'
        b'    integer(n,1);integer(max_visits);visits=0\n'
        b"    if n==1:return [],{'visited':0,'completed':True}\n"
        b'    def dfs(chain,steps):\n'
        b'        nonlocal visits\n'
        b'        visits+=1\n'
        b'        if visits>max_visits:raise SearchBudget\n'
        b'        last=chain[-1]\n'
        b'        if last==n:return []\n'
        b'        if not steps or last<<steps<n:return None\n'
        b'        choices={}\n'
        b'        for i in range(len(chain)-1,-1,-1):\n'
        b'            for j in range(i,-1,-1):\n'
        b'                s=chain[i]+chain[j]\n'
        b'                if last<s<=n and s<<(steps-1)>=n:choices.setdefault(s,(i,j))\n'
        b'        for s,(i,j) in sorted(choices.items(),reverse=True):\n'
        b'            tail=dfs(chain+[s],steps-1)\n'
        b"            if tail is not None:return [['mul',i,j]]+tail\n"
        b'        return None\n'
        b'    try:\n'
        b'        for d in range((n-1).bit_length(),binary_cost(n)+1):\n'
        b'            result=dfs([1],d)\n'
        b"            if result is not None:return result,{'visited':visits,'completed':True,'depth':d}\n"
        b"    except SearchBudget:return None,{'visited':visits-1,'completed':False,'reason':'search budget'}\n"
        b"    return None,{'visited':visits,'completed':False}\n"
        b'\n'
        b'def synthesize(field,n,search_limit=64,max_visits=100000):\n'
        b'    integer(n,1);integer(search_limit);integer(max_visits);field.scan()\n'
        b"    need(not field.bad,'quarantined field; repair or isolate it before learning')\n"
        b'    library=field.library();candidates=[];portfolio={}\n'
        b'    def consider(label,program):\n'
        b"        e=semantics(program,field.good);need(e['register_exponents'][-1]==n,'producer error')\n"
        b'        # Prioritize actual operation count, then recursive reuse, then size.\n'
        b"        score=(e['expanded_operations'],-e['macro_depth'],-e['macro_calls'],len(program),canonical(program))\n"
        b"        candidates.append((score,label,program));portfolio[label]=e['expanded_operations']\n"
        b"    consider('binary',binary_program(n,field.good))\n"
        b"    search={'completed':False,'reason':'target beyond configured search limit'}\n"
        b'    if n<=search_limit:\n'
        b'        p,search=chain_search(n,max_visits)\n'
        b"        if p is not None:consider('addition-chain-search',p)\n"
        b"    if n in library:consider('previous-certified-program',field.good[library[n]]['job']['program'])\n"
        b'    # Learned algorithms become candidate higher-order operators. Mixed radix\n'
        b'    # n=k*q+r lets a previous algorithm for k act on a newly built x^q.\n'
        b'    # An alternative order builds x^k, then applies the algorithm for q.\n'
        b'    for k,mid in sorted(library.items()):\n'
        b'        if not 1<k<n:continue\n'
        b'        q,r=divmod(n,k)\n'
        b'        b=Builder(field.good);a=b.available(q,library);a=b.call(mid,a)\n'
        b'        if r:a=b.mul(a,b.available(r,library))\n'
        b"        consider('learned-radix-'+str(k),b.finish(a))\n"
        b'        if r==0 and q>1:\n'
        b'            b=Builder(field.good);a=b.call(mid,0)\n'
        b'            if q in library:a=b.call(library[q],a)\n'
        b'            else:\n'
        b'                origin=a\n'
        b'                for bit in bin(q)[3:]:\n'
        b'                    a=b.mul(a,a)\n'
        b"                    if bit=='1':a=b.mul(a,origin)\n"
        b"            consider('learned-factor-'+str(k),b.finish(a))\n"
        b'    score,label,p=min(candidates,key=lambda x:x[0]);node=field.add(n,p)\n'
        b"    return {'node':node,'selected':label,'candidate_costs':portfolio,'search':search,'saved_operations':binary_cost(n)-score[0]}\n"
        b'\n'
        b'def compose(field,inner,outer):\n'
        b"    field.scan();need(not field.bad,'quarantined field');a=field.good[key(inner)];b=field.good[key(outer)]\n"
        b'    # x -> x^a -> (x^a)^b. A call invokes the verified program, not a magic pow.\n'
        b"    return field.add(a['job']['exponent']*b['job']['exponent'],[['call',inner,0],['call',outer,1]])\n"
        b'\n'
        b'# ---------------------------------------------------------------------------\n'
        b'# Execution. Deliberately separate from exponent-certificate interpretation.\n'
        b'# The callback counts every actual operation, including nested calls.\n'
        b'# ---------------------------------------------------------------------------\n'
        b'def execute(node,parents,x,op):\n'
        b'    counter=0\n'
        b'    def apply(a,x):\n'
        b'        nonlocal counter\n'
        b'        regs=[x]\n'
        b"        for tag,i,j in a['job']['program']:\n"
        b"            if tag=='mul':regs.append(op(regs[i],regs[j]));counter+=1\n"
        b'            else:regs.append(apply(parents[i],regs[j]))\n'
        b'        return regs[-1]\n'
        b"    value=apply(node,x);need(counter==node['evidence']['expanded_operations'],'runtime operation mismatch')\n"
        b'    return value,counter\n'
        b'\n'
        b'def multiply_matrix(a,b):\n'
        b'    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))\n'
        b'\n'
        b'def load_module(path,name):\n'
        b"    path=Path(path).resolve();need(path.is_file(),'trusted native source not found')\n"
        b'    spec=importlib.util.spec_from_file_location(name,path);need(spec is not None and spec.loader is not None)\n'
        b'    module=importlib.util.module_from_spec(spec);sys.modules[name]=module;spec.loader.exec_module(module);return module\n'
        b'\n'
        b'def concept_run(field,algorithm,concept_source,concept_field,definition,law,x,t=None):\n'
        b'    """Apply learned algorithms to a law proved by engine 01, not merely assumed."""\n'
        b"    g=load_module(concept_source,'CornfieldLabs_01_Mathematical_Genesis');f=g.Field(concept_field)\n"
        b"    need(not f.bad,'concept field quarantined');d=f.good[key(definition)];l=f.good[key(law)]\n"
        b"    need(d['job']['kind']=='definition' and l['job']['kind']=='law' and l['job']['law']=='associative' and l['job']['definition']==definition and l['verdict']=='PROVED','associativity not established for this definition')\n"
        b"    body=g.body_of(f.good,definition);vars_=g.degrees(body);need('t' not in vars_ or t is not None,'parameter t required')\n"
        b'    def op(a,b):\n'
        b"        env={'x':a,'y':b}\n"
        b"        if t is not None:env['t']=Q(t)\n"
        b'        return g.evaluate(body,env)\n'
        b'    a=field.good[key(algorithm)];value,count=execute(a,field.good,Q(x),op)\n'
        b"    return {'value':str(value),'operations':count,'exponent':a['job']['exponent'],'concept_definition':definition,'associativity_certificate':law,'algorithm':algorithm}\n"
        b'\n'
        b'def export(field,directory,source,max_exponent=512):\n'
        b'    """Export reusable power macros and identity checks into actual Omega Genesis.\n'
        b'    Native polynomial checking establishes the rational multiplication instance;\n'
        b'    the semigroup generality and expanded call-cost remain checked here.\n'
        b'    """\n'
        b"    integer(max_exponent,1);field.scan();need(not field.bad,'quarantined field')\n"
        b"    g=load_module(source,'CornfieldLabs_Omega_Genesis');native=g.Field(directory);need(not native.bad,'native field quarantined')\n"
        b"    mapping={};proofs=[];x=['v','x']\n"
        b'    for k,a in field.good.items(): # scan insertion order is topological\n'
        b"        n=a['job']['exponent']\n"
        b"        if n>max_exponent or not all(d in mapping for d in a['dependencies']):continue\n"
        b'        regs=[x]\n'
        b"        for tag,i,j in a['job']['program']:\n"
        b"            if tag=='mul':regs.append(['pow',regs[i],2] if i==j else ['*',regs[i],regs[j]])\n"
        b"            else:regs.append(['call',mapping[i],regs[j]])\n"
        b"        r=native.add({'kind':'definition','name':'CF_Algorithm_'+k[:16],'params':['x'],'original':['pow',x,n],'body':regs[-1],'trace':[]})\n"
        b"        need(r['verdict']=='PROVED');mapping[k]=r['sha256']\n"
        b"        p=native.add({'kind':'identity','left':['call',mapping[k],x],'right':['pow',x,n]});need(p['verdict']=='PROVED');proofs.append(p['sha256'])\n"
        b"    native.scan();need(not native.bad);return {'definitions':mapping,'identities':proofs,'native_graph':native.graph(),'max_export_exponent':max_exponent}\n"
        b'\n'
        b'# ---------------------------------------------------------------------------\n'
        b'# Internal experiments and adversarial checks; no external benchmarks.\n'
        b'# ---------------------------------------------------------------------------\n'
        b'def selftest(genesis=None,concept=None):\n'
        b"    with tempfile.TemporaryDirectory(prefix='cf-algorithm-') as tmp:\n"
        b"        f=Field(Path(tmp)/'field')\n"
        b'        # First learn a small algorithm from scratch, then let it enter search.\n'
        b"        a=synthesize(f,15);b=synthesize(f,255);c=compose(f,a['node']['sha256'],b['node']['sha256'])\n"
        b"        need(a['node']['evidence']['expanded_operations']==5,'expected 15 chain')\n"
        b"        need(b['node']['evidence']['expanded_operations']<=10 and a['node']['sha256'] in b['node']['dependencies'],'learned algorithm was not reused')\n"
        b"        need(c['job']['exponent']==3825 and c['evidence']['macro_depth']>=2)\n"
        b'        targets=[1,2,3,5,7,11,13,17,19,23,29,31,37,43,63,127,511,1023]\n'
        b'        for n in targets:synthesize(f,n,search_limit=40,max_visits=30000)\n'
        b'        f.scan();need(not f.bad);rng=random.Random(20261204);mod_tests=0;matrix_tests=0\n'
        b'        for k,node in f.good.items():\n'
        b"            n=node['job']['exponent']\n"
        b'            for _ in range(20):\n'
        b'                m=rng.randrange(2,65536);x=rng.randrange(-65536,65536)\n'
        b'                y,count=execute(node,f.good,x%m,lambda u,v:(u*v)%m);need(y==pow(x,n,m));mod_tests+=1\n'
        b'            for _ in range(3):\n'
        b'                x=tuple(rng.randrange(-3,4) for _ in range(4));m=101\n'
        b'                op=lambda u,v:tuple(w%m for w in multiply_matrix(u,v));x=tuple(w%m for w in x)\n'
        b'                y,count=execute(node,f.good,x,op);z=x\n'
        b'                for j in range(1,n):z=op(z,x)\n'
        b'                need(y==z);matrix_tests+=1\n'
        b'        # Tamper with semantic fields, recompute the hash, demand rejection.\n'
        b'        rejected=0\n'
        b'        for k,node in f.good.items():\n'
        b"            original={a:v for a,v in node.items() if a!='sha256'}\n"
        b'            edits=[]\n'
        b"            d=copy.deepcopy(original);d['job']['exponent']+=1;edits.append(d)\n"
        b"            d=copy.deepcopy(original);d['evidence']['expanded_operations']+=1;edits.append(d)\n"
        b"            d=copy.deepcopy(original);d['evidence']['register_exponents'][-1]+=1;edits.append(d)\n"
        b"            d=copy.deepcopy(original);d['verdict']='FORGED';edits.append(d)\n"
        b"            d=copy.deepcopy(original);d['dependencies']=['0'*64];edits.append(d)\n"
        b"            d=copy.deepcopy(original);d['job']['program'].append(['mul',999999,0]);edits.append(d)\n"
        b'            for d in edits:\n'
        b'                try:verify(seal(d),f.good)\n'
        b'                except (ValueError,KeyError,TypeError):rejected+=1\n'
        b"                else:raise Invalid('accepted resealed forgery')\n"
        b'        # Check semantic proof rather than the digest: real dependency with wrong exponent.\n'
        b"        d=copy.deepcopy(b['node']);d.pop('sha256');d['job']['exponent']=254\n"
        b"        d['evidence']=semantics(d['job']['program'],f.good)\n"
        b'        try:verify(seal(d),f.good)\n'
        b'        except Invalid:rejected+=1\n'
        b"        else:raise Invalid('accepted invalid theorem')\n"
        b"        old=len(f.good);root=a['node']['sha256'];path=f.nodes/(root+'.json');saved=path.read_bytes();path.unlink();f.scan()\n"
        b"        need(b['node']['sha256'] in f.bad and c['sha256'] in f.bad and len(f.good)>0);quarantine=len(f.bad);survived=len(f.good)\n"
        b'        path.write_bytes(saved);f.scan();need(not f.bad and len(f.good)==old);need(len(Field(f.root).good)==old)\n'
        b"        result={'version':VERSION,'status':'PASS','learned_15':a,'learned_255':b,'composed_3825':c,\n"
        b"                'library_records':old,'modular_execution_controls':mod_tests,'matrix_execution_controls':matrix_tests,\n"
        b"                'resealed_forgery_attacks_rejected':rejected,'quarantined_descendants':quarantine,'unaffected_records':survived,\n"
        b"                'restart_and_recovery':'PASS','historical_novelty':'NOT_ESTABLISHED','scope':'positive powers in associative semigroups'}\n"
        b'        if concept is not None:\n'
        b"            g=load_module(concept,'CornfieldLabs_01_Mathematical_Genesis');cf=g.Field(Path(tmp)/'concept');discovery=g.discover(cf,radius=1,max_families=24)\n"
        b"            fam=next(z for z in discovery['certified_parameter_families'] if z['terms']==[[0,1,0,'1'],[1,0,0,'1'],[1,1,1,'1']]);definition=fam['definition']\n"
        b"            law=cf.law(definition,'associative');need(cf.good[law]['verdict']=='PROVED')\n"
        b'            # Test the *algorithm* on the independently discovered operation,\n'
        b'            # not on the ring multiplication used by the native export.\n'
        b"            cr=concept_run(f,b['node']['sha256'],concept,cf.root,definition,law,'1/2','7/3')\n"
        b'            x=Q(1,2);t=Q(7,3);z=x\n'
        b'            for _ in range(254):z=z+x+t*z*x\n'
        b"            need(Q(cr['value'])==z);result['native_concept_01']={'status':'PASS','exponent':255,'operations':cr['operations'],'parameter':'7/3','definition':definition,'associativity_certificate':law}\n"
        b'        if genesis is not None:\n'
        b"            ex=export(f,Path(tmp)/'omega',genesis,255);need(a['node']['sha256'] in ex['definitions'] and b['node']['sha256'] in ex['definitions']);result['native_omega_genesis']={'status':'PASS','definitions':len(ex['definitions']),'identity_proofs':len(ex['identities']),'graph':ex['native_graph']}\n"
        b'        return result\n'
        b'\n'
        b'def main():\n'
        b'    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)\n'
        b"    p.add_argument('--field',type=Path,default=Path('algorithm-genesis-field'));p.add_argument('--out',type=Path)\n"
        b"    sub=p.add_subparsers(dest='command',required=True)\n"
        b"    a=sub.add_parser('learn');a.add_argument('exponents',type=int,nargs='+');a.add_argument('--search-limit',type=int,default=64);a.add_argument('--max-visits',type=int,default=100000)\n"
        b"    sub.add_parser('list');sub.add_parser('audit')\n"
        b"    a=sub.add_parser('compose');a.add_argument('inner');a.add_argument('outer')\n"
        b"    a=sub.add_parser('run');a.add_argument('id');a.add_argument('x',type=int);a.add_argument('--mod',type=int)\n"
        b"    a=sub.add_parser('run-concept');a.add_argument('id');a.add_argument('concept_field',type=Path);a.add_argument('definition');a.add_argument('law');a.add_argument('x');a.add_argument('--t');a.add_argument('--concept',type=Path,default=Path(__file__).with_name('CornfieldLabs_01_Mathematical_Genesis.py'))\n"
        b"    a=sub.add_parser('export');a.add_argument('directory',type=Path);a.add_argument('--genesis',type=Path,default=Path(__file__).with_name('CornfieldLabs_Omega_Genesis.py'));a.add_argument('--max-exponent',type=int,default=512)\n"
        b"    a=sub.add_parser('selftest');a.add_argument('--genesis',type=Path);a.add_argument('--concept',type=Path)\n"
        b'    args=p.parse_args()\n'
        b"    if args.command=='selftest':r=selftest(args.genesis,args.concept)\n"
        b'    else:\n'
        b'        f=Field(args.field)\n'
        b"        if args.command=='learn':r=[synthesize(f,n,args.search_limit,args.max_visits) for n in args.exponents]\n"
        b"        elif args.command=='compose':r=compose(f,args.inner,args.outer)\n"
        b"        elif args.command=='list':r=f.report()\n"
        b"        elif args.command=='audit':r=f.audit()\n"
        b"        elif args.command=='export':r=export(f,args.directory,args.genesis,args.max_exponent)\n"
        b"        elif args.command=='run-concept':r=concept_run(f,args.id,args.concept,args.concept_field,args.definition,args.law,args.x,args.t)\n"
        b"        elif args.command=='run':\n"
        b'            a=f.good[key(args.id)];x=args.x\n'
        b'            if args.mod is not None:integer(args.mod,2);x%=args.mod;op=lambda a,b:(a*b)%args.mod\n'
        b'            else:op=lambda a,b:a*b\n'
        b"            value,count=execute(a,f.good,x,op);r={'value':str(value),'operations':count,'exponent':a['job']['exponent'],'modulus':args.mod}\n"
        b'    if args.out:\n'
        b"        with args.out.open('x') as fp:json.dump(r,fp,indent=2,sort_keys=True);fp.write('\\n')\n"
        b'    print(json.dumps(r,indent=2,sort_keys=True));return 0\n'
        b'\n'
        b"if __name__=='__main__':\n"
        b'    try:raise SystemExit(main())\n'
        b'    except (ValueError,KeyError,TypeError,OSError,ArithmeticError,RecursionError) as e:\n'
        b"        print(json.dumps({'status':'INVALID_OR_UNRESOLVED','reason':str(e)}),file=sys.stderr);raise SystemExit(2)\n"
    ),
    # CornfieldLabs_03_Hidden_Structure.py
    3: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 03 Hidden Structure | Autonomous Spectral Shortcut Discovery\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow.\n'
        b'"""Discover exact hidden translation symmetries and independent spectral blocks.\n'
        b'\n'
        b'The inputs are weighted Boolean clause and parity violations. For x in GF(2)^n,\n'
        b'V(x) is a nonnegative integer energy. Write its exact Walsh expansion as\n'
        b' V(x) = sum_a c[a] (-1)^(a dot x).\n'
        b'If W spans the nonzero frequencies with nonzero coefficients, every translation\n'
        b'in W^perp preserves V. Conversely every translation preserving V belongs to\n'
        b'W^perp, by independence of the Walsh characters. Choose an independent basis\n'
        b'b_1,...,b_r of W and set y_i=b_i dot x. The map is surjective and every fiber\n'
        b'has exactly 2^(n-r) points. Therefore the quotient preserves the entire energy\n'
        b'histogram after multiplication by this explicit fiber factor, not just #SAT.\n'
        b'No assumption about a hidden basis is needed. The basis is discovered from the\n'
        b'input, after exact cancellation of coefficients.\n'
        b'\n'
        b'If the quotient frequencies have disjoint connected coordinate blocks, energy\n'
        b'is additive over those blocks. Count each block and convolve the distributions.\n'
        b'The constant mode is counted once. Independent checking recomputes the original\n'
        b'Walsh coefficients using local truth tables, checks all basis coordinates by\n'
        b'XOR reconstruction, checks the block partition, and recomputes the histogram\n'
        b'using a separate character-evaluation implementation. The checker is exact,\n'
        b'not a heuristic; its complexity can still be exponential in clause width or\n'
        b'largest quotient block. The strongest claim is maximal *translation* symmetry,\n'
        b'not all possible symmetries or a universal fastest algorithm.\n'
        b'\n'
        b'The reflected Jones stop-loss coordinate for total weight m is\n'
        b' B = sum_v H(v) delta_(m+1-v), S_B(m)=H(0). Thus zero surviving spectral mass\n'
        b'certifies infeasibility; positive mass has an explicit reconstructed model.\n'
        b'For Boolean entailment encode premises AND the negated conclusion.\n'
        b'\n'
        b'Input: {"n":3,"constraints":[{"kind":"clause","lits":[1,-2],"weight":1},\n'
        b' {"kind":"parity","vars":[1,2,3],"rhs":0,"weight":1}]}.\n'
        b'Variable indices start at 1. An empty clause is always violated. Repeated parity\n'
        b'variables cancel. Tautological clauses are never violated. Weights are positive\n'
        b'integers. JSON is data, not executable code. No external solver, neural network,\n'
        b'network access or benchmark library. Optional --genesis checks native CNF\n'
        b'controls using the trusted Omega Genesis source. This is an additive module;\n'
        b'no older CornfieldLabs file is modified. All historical basis records are\n'
        b'rechecked on reuse. Stored bases are hints; every new proof stands independently.\n'
        b'\n'
        b'Usage (global options precede command):\n'
        b' python CornfieldLabs_03_Hidden_Structure.py selftest\n'
        b' python CornfieldLabs_03_Hidden_Structure.py --genesis CornfieldLabs_Omega_Genesis.py selftest\n'
        b' python CornfieldLabs_03_Hidden_Structure.py example --out problem.json\n'
        b' python CornfieldLabs_03_Hidden_Structure.py --field knowledge discover problem.json --out proof.json\n'
        b' python CornfieldLabs_03_Hidden_Structure.py verify problem.json proof.json\n'
        b' python CornfieldLabs_03_Hidden_Structure.py --field knowledge audit\n'
        b'\n'
        b'The arithmetic is exact, but physical resources are finite. Budget exhaustion\n'
        b'is UNRESOLVED, never a proof. Use external process limits for untrusted inputs.\n'
        b'Counts of block assignments are work proxies, not wall-clock speedup claims.\n'
        b'The Walsh transform, binary linear algebra and convolution are established\n'
        b'mathematics. No historical novelty or P=NP claim is made.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'from collections import Counter, defaultdict\n'
        b'import copy\n'
        b'from fractions import Fraction as Q\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import itertools\n'
        b'import json\n'
        b'import math\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import random\n'
        b'import sys\n'
        b'import tempfile\n'
        b'\n'
        b"VERSION = 'hidden-structure-1.0'\n"
        b"RULE = 'exact-walsh-translation-quotient-v1'\n"
        b'\n'
        b'class Invalid(ValueError): pass\n'
        b'class Budget(Exception): pass\n'
        b'\n'
        b"def need(x, msg='invalid proof or input'):\n"
        b'    if not x: raise Invalid(msg)\n'
        b'\n'
        b'def integer(x, lo=0):\n'
        b"    need(type(x) is int and x>=lo, 'invalid integer'); return x\n"
        b'\n'
        b'def keys(obj, fields):\n'
        b"    need(type(obj) is dict and set(obj)==set(fields.split()), 'invalid fields')\n"
        b'\n'
        b"def canonical(obj): return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False)\n"
        b'def digest(obj): return hashlib.sha256(canonical(obj).encode()).hexdigest()\n'
        b'def seal(obj): return dict(obj, sha256=digest(obj))\n'
        b'\n'
        b'def read(path):\n'
        b'    def pairs(p):\n'
        b'        out={}\n'
        b'        for k,v in p:\n'
        b"            need(k not in out,'duplicate JSON key'); out[k]=v\n"
        b'        return out\n'
        b"    def reject(x): raise Invalid('nonfinite number')\n"
        b'    return json.loads(Path(path).read_text(),object_pairs_hook=pairs,parse_constant=reject)\n'
        b'\n'
        b'def write(path,obj):\n'
        b"    with Path(path).open('x',encoding='utf8') as f: f.write(json.dumps(obj,indent=2,sort_keys=True)+'\\n')\n"
        b'\n'
        b'def positions(mask):\n'
        b'    while mask:\n'
        b'        b=mask&-mask; yield b.bit_length()-1; mask^=b\n'
        b'\n'
        b'def subsets(mask):\n'
        b'    s=mask\n'
        b'    while True:\n'
        b'        yield s\n'
        b'        if not s: return\n'
        b'        s=(s-1)&mask\n'
        b'\n'
        b'def parity(x): return x.bit_count()&1\n'
        b'\n'
        b'def normalize(job):\n'
        b"    keys(job,'n constraints'); n=integer(job['n']); need(type(job['constraints']) is list)\n"
        b'    result=[]\n'
        b"    for c in job['constraints']:\n"
        b'        need(type(c) is dict)\n'
        b"        kind=c.get('kind')\n"
        b"        if kind=='clause':\n"
        b"            keys(c,'kind lits weight'); w=integer(c['weight'],1)\n"
        b"            need(type(c['lits']) is list and all(type(l) is int and 0<abs(l)<=n for l in c['lits']))\n"
        b"            result.append((kind,tuple(sorted(set(c['lits']))),w))\n"
        b"        elif kind=='parity':\n"
        b"            keys(c,'kind vars rhs weight'); w=integer(c['weight'],1)\n"
        b"            need(type(c['vars']) is list and all(type(i) is int and 1<=i<=n for i in c['vars']))\n"
        b"            b=integer(c['rhs']); need(b<=1)\n"
        b'            m=0\n'
        b"            for i in c['vars']: m^=1<<(i-1)\n"
        b'            result.append((kind,(m,b),w))\n'
        b"        else: raise Invalid('unknown constraint kind')\n"
        b'    return n,result\n'
        b'\n'
        b'def energy(cs,x):\n'
        b'    total=0\n'
        b'    for kind,data,w in cs:\n'
        b"        if kind=='parity': total+=w*(parity(x&data[0])!=data[1])\n"
        b'        else: total+=w*not_clause(data,x)\n'
        b'    return total\n'
        b'\n'
        b'def not_clause(lits,x):\n'
        b'    return not any(bool(x&(1<<(abs(l)-1)))==(l>0) for l in lits)\n'
        b'\n'
        b'def width_guard(cs,limit):\n'
        b'    for kind,data,w in cs:\n'
        b"        if kind=='clause' and len(set(map(abs,data)))>limit: raise Budget('local clause width exceeds budget')\n"
        b'\n'
        b'def producer_spectrum(cs,local_limit):\n'
        b'    width_guard(cs,local_limit)\n'
        b'    f=defaultdict(Q)\n'
        b'    for kind,data,w in cs:\n'
        b"        if kind=='parity':\n"
        b'            a,b=data; f[0]+=Q(w,2); f[a]-=Q(w*(-1)**b,2)\n'
        b'        else:\n'
        b'            if any(-l in data for l in data): continue\n'
        b'            mask=sum(1<<(abs(l)-1) for l in data)\n'
        b'            # x bit 1 means true; positive literal violation at bit 0.\n'
        b'            neg=sum(1<<(abs(l)-1) for l in data if l<0)\n'
        b'            for a in subsets(mask): f[a]+=Q(w*(-1)**parity(a&neg),1<<len(data))\n'
        b'    return {a:c for a,c in f.items() if c}\n'
        b'\n'
        b'def checker_spectrum(cs,local_limit):\n'
        b'    """Independent local truth-table Fourier transform. For a parity check,\n'
        b'    use its two-valued one-coordinate quotient (no 2^width expansion)."""\n'
        b'    width_guard(cs,local_limit); out=defaultdict(Q)\n'
        b'    for kind,data,w in cs:\n'
        b"        if kind=='parity':\n"
        b'            a,b=data\n'
        b'            for t in (0,1):\n'
        b'                if t!=b:\n'
        b'                    out[0]+=Q(w,2); out[a]+=Q(w,2)*(1-2*t)\n'
        b'            continue\n'
        b'        ps=sorted(set(abs(l)-1 for l in data)); size=1<<len(ps)\n'
        b'        masks=[sum(1<<p for i,p in enumerate(ps) if z>>i&1) for z in range(size)]\n'
        b'        table=[w*not_clause(data,x) for x in masks]\n'
        b'        # Iterative in-place Walsh-Hadamard transform, independent of producer.\n'
        b'        step=1\n'
        b'        while step<size:\n'
        b'            for i in range(0,size,2*step):\n'
        b'                for j in range(i,i+step):\n'
        b'                    a,b=table[j],table[j+step]; table[j]=a+b; table[j+step]=a-b\n'
        b'            step*=2\n'
        b'        for a,c in zip(masks,table):\n'
        b'            if c: out[a]+=Q(c,size)\n'
        b'    return {a:c for a,c in out.items() if c}\n'
        b'\n'
        b'class BinaryBasis:\n'
        b'    """Row elimination with coordinate witnesses in the chosen original rows."""\n'
        b'    def __init__(self,rows=()):\n'
        b'        self.rows=[]; self.pivots={}\n'
        b"        for x in rows: need(self.add(x),'dependent basis row')\n"
        b'    def reduce(self,x):\n'
        b'        tag=0\n'
        b'        while x:\n'
        b'            p=x.bit_length()-1\n'
        b'            if p not in self.pivots: break\n'
        b'            r,t=self.pivots[p]; x^=r; tag^=t\n'
        b'        return x,tag\n'
        b'    def add(self,x):\n'
        b'        rem,tag=self.reduce(x)\n'
        b'        if not rem: return False\n'
        b'        self.pivots[rem.bit_length()-1]=(rem,tag^(1<<len(self.rows))); self.rows.append(x); return True\n'
        b'    def coord(self,x):\n'
        b"        rem,tag=self.reduce(x); need(not rem,'frequency outside basis span'); return tag\n"
        b'    def lift(self,y):\n'
        b'        x=0\n'
        b'        for p,(row,tag) in sorted(self.pivots.items()):\n'
        b'            if parity(row&x)!=parity(tag&y): x^=1<<p\n'
        b"        need(all(parity(row&x)==(y>>i&1) for i,row in enumerate(self.rows)),'invalid lift')\n"
        b'        return x\n'
        b'    def kernel(self,n):\n'
        b'        # Free-coordinate vectors corrected by a lift to kill all syndromes.\n'
        b'        return [(1<<i)^self.lift(sum(parity(row&(1<<i))<<j for j,row in enumerate(self.rows)))\n'
        b'                for i in range(n) if i not in self.pivots]\n'
        b'\n'
        b'def basis_candidates(freq,hints):\n'
        b'    support=[a for a in freq if a]\n'
        b"    orders=[('sparse',sorted(support,key=lambda a:(a.bit_count(),a))),\n"
        b"            ('magnitude',sorted(support,key=lambda a:(-abs(freq[a]),a))),\n"
        b"            ('lexicographic',sorted(support))]\n"
        b"    for hint in hints: orders.append(('learned',list(hint)+sorted(support)))\n"
        b'    actual=BinaryBasis()\n'
        b'    for a in support: actual.add(a)\n'
        b'    for name,order in orders:\n'
        b'        b=BinaryBasis()\n'
        b'        for a in order:\n'
        b'            if not actual.reduce(a)[0]: b.add(a)\n'
        b"        need(len(b.rows)==len(actual.rows),'basis incomplete')\n"
        b'        yield name,b\n'
        b'\n'
        b'def quotient(f,b): return {b.coord(a):c for a,c in f.items()}\n'
        b'\n'
        b'def components(r,f):\n'
        b'    parent=list(range(r))\n'
        b'    def root(i):\n'
        b'        while i!=parent[i]: parent[i]=parent[parent[i]]; i=parent[i]\n'
        b'        return i\n'
        b'    for a in f:\n'
        b'        ps=list(positions(a))\n'
        b'        for i in ps[1:]: parent[root(i)]=root(ps[0])\n'
        b'    blocks=defaultdict(list)\n'
        b'    for i in range(r): blocks[root(i)].append(i)\n'
        b'    return sorted(blocks.values())\n'
        b'\n'
        b'def scale_for(f): return math.lcm(*(c.denominator for c in f.values())) if f else 1\n'
        b'\n'
        b'def conv(a,b):\n'
        b'    out=Counter()\n'
        b'    for x,c in a.items():\n'
        b'        for y,d in b.items(): out[x+y]+=c*d\n'
        b'    return out\n'
        b'\n'
        b'def block_tables(f,blocks,limit):\n'
        b'    """Producer: inverse Walsh transform on each block."""\n'
        b'    scale=scale_for(f); h=Counter({int(f.get(0,0)*scale):1}); tables=[]; values=[]\n'
        b'    for block in blocks:\n'
        b'        k=len(block)\n'
        b"        if k>limit: raise Budget('quotient block width exceeds budget')\n"
        b'        mask=sum(1<<i for i in block); table=[0]*(1<<k)\n'
        b'        for a,c in f.items():\n'
        b'            if a and a&mask==a:\n'
        b'                local=sum(((a>>j)&1)<<i for i,j in enumerate(block)); table[local]=int(c*scale)\n'
        b'        step=1\n'
        b'        while step<len(table):\n'
        b'            for i in range(0,len(table),step*2):\n'
        b'                for j in range(i,i+step):\n'
        b'                    a,b=table[j],table[j+step]; table[j]=a+b; table[j+step]=a-b\n'
        b'            step*=2\n'
        b'        part=Counter(table); tables.append(part); values.append(table.index(min(table))); h=conv(h,part)\n'
        b'    return scale,h,tables,values\n'
        b'\n'
        b'def pack_spectrum(f): return [[str(a),str(c)] for a,c in sorted(f.items())]\n'
        b'def pack_hist(h): return [[v,c] for v,c in sorted(h.items())]\n'
        b'\n'
        b'def final_hist(h,scale,n,r,total):\n'
        b'    out={}\n'
        b'    for v,c in h.items():\n'
        b"        need(v%scale==0 and 0<=v//scale<=total and c>0,'invalid energy histogram')\n"
        b'        out[v//scale]=c*(1<<(n-r))\n'
        b"    need(sum(out.values())==1<<n,'mass mismatch'); return out\n"
        b'\n'
        b'def discover(job,hints=(),local_limit=12,block_limit=20):\n'
        b'    n,cs=normalize(job); f=producer_spectrum(cs,local_limit)\n'
        b'    candidates=[]\n'
        b'    for name,b in basis_candidates(f,hints):\n'
        b'        q=quotient(f,b); blocks=components(len(b.rows),q)\n'
        b"        metric=(max(map(len,blocks),default=0),sum(1<<len(a) for a in blocks),sum(a.bit_count() for a in q),0 if name=='learned' else 1)\n"
        b'        candidates.append((metric,name,b,q,blocks))\n'
        b'    metric,name,b,q,blocks=min(candidates,key=lambda t:t[0]); r=len(b.rows)\n'
        b'    scale,h,tables,values=block_tables(q,blocks,block_limit)\n'
        b'    h=final_hist(h,scale,n,r,sum(c[2] for c in cs))\n'
        b'    y=sum(((val>>i)&1)<<j for block,val in zip(blocks,values) for i,j in enumerate(block))\n'
        b'    model=b.lift(y) if h.get(0,0) else None\n'
        b"    need(model is None or energy(cs,model)==0,'model reconstruction failed')\n"
        b"    proof=seal({'version':VERSION,'rule':RULE,'job_sha256':digest(job),\n"
        b"         'basis':[str(a) for a in b.rows],'spectrum':pack_spectrum(f),'quotient':pack_spectrum(q),\n"
        b"         'blocks':blocks,'scale':scale,'block_histograms':[pack_hist(t) for t in tables],\n"
        b"         'histogram':pack_hist(h),'fiber':1<<(n-r),'rank':r,'count':h.get(0,0),\n"
        b"         'model':None if model is None else str(model),\n"
        b"         'metrics':{'original_dimensions':n,'quotient_dimensions':r,'translation_dimensions':n-r,\n"
        b"                    'largest_block':metric[0],'block_assignments':metric[1],\n"
        b"                    'basis_strategy':name,'quotient_assignments':1<<r,'original_assignments':1<<n}})\n"
        b"    need(verify(job,proof,local_limit,block_limit),'independent verification failed')\n"
        b'    return proof\n'
        b'\n'
        b'def verify(job,p,local_limit=12,block_limit=20):\n'
        b'    try:\n'
        b"        keys(p,'version rule job_sha256 basis spectrum quotient blocks scale block_histograms histogram fiber rank count model metrics sha256')\n"
        b"        need(p['version']==VERSION and p['rule']==RULE and p['job_sha256']==digest(job))\n"
        b"        need(p['sha256']==digest({k:v for k,v in p.items() if k!='sha256'}),'hash mismatch')\n"
        b'        n,cs=normalize(job); f=checker_spectrum(cs,local_limit)\n'
        b"        need(p['spectrum']==pack_spectrum(f),'spectrum mismatch')\n"
        b"        need(type(p['basis']) is list and all(type(a) is str and a.isdecimal() and str(int(a))==a for a in p['basis']))\n"
        b"        rows=list(map(int,p['basis'])); need(all(0<a<1<<n for a in rows))\n"
        b"        r=len(rows); need(type(p['rank']) is int and p['rank']==r and p['fiber']==1<<(n-r))\n"
        b'        # Independently establish that basis rows are in the original span,\n'
        b'        # and that ALL nonzero frequencies lie in the basis span.\n'
        b'        original=BinaryBasis()\n'
        b'        for a in f:\n'
        b'            if a: original.add(a)\n'
        b"        need(len(original.rows)==r and all(original.reduce(a)[0]==0 for a in rows),'not exact frequency span')\n"
        b'        b=BinaryBasis(rows); q={}\n'
        b'        for a,c in f.items():\n'
        b'            coord=b.coord(a)\n'
        b'            rebuilt=0\n'
        b'            for i in positions(coord): rebuilt^=rows[i]\n'
        b"            need(rebuilt==a,'invalid coordinate reconstruction'); q[coord]=c\n"
        b"        need(p['quotient']==pack_spectrum(q),'quotient mismatch')\n"
        b"        blocks=p['blocks']; need(type(blocks) is list and all(type(t) is list and t and all(type(i) is int for i in t) for t in blocks))\n"
        b"        need(sorted(i for t in blocks for i in t)==list(range(r)),'bad partition')\n"
        b'        masks=[sum(1<<i for i in t) for t in blocks]\n'
        b"        need(all(sum(a&mask==a for mask in masks)==1 for a in q if a),'cross-block term')\n"
        b"        scale=scale_for(q); need(type(p['scale']) is int and p['scale']==scale)\n"
        b'        # Checker evaluates each character directly rather than applying inverse WHT.\n'
        b'        h=Counter({int(q.get(0,0)*scale):1}); tables=[]\n'
        b'        for block,mask in zip(blocks,masks):\n'
        b"            if len(block)>block_limit: raise Budget('verification width budget')\n"
        b'            terms=[(a,int(c*scale)) for a,c in q.items() if a and a&mask==a]\n'
        b'            part=Counter(sum(c*(1-2*parity(a&y)) for a,c in terms) for y in subsets(mask))\n'
        b'            tables.append(pack_hist(part))\n'
        b'            # Independently accumulate via direct convolution.\n'
        b'            nxt=defaultdict(int)\n'
        b'            for k,v in h.items():\n'
        b'                for l,w in part.items(): nxt[k+l]+=v*w\n'
        b'            h=nxt\n'
        b"        need(p['block_histograms']==tables,'block histogram mismatch')\n"
        b'        h=final_hist(h,scale,n,r,sum(c[2] for c in cs))\n'
        b"        need(p['histogram']==pack_hist(h) and type(p['count']) is int and p['count']==h.get(0,0),'histogram mismatch')\n"
        b"        if p['count']:\n"
        b"            need(type(p['model']) is str and p['model'].isdecimal()); x=int(p['model']); need(0<=x<1<<n and energy(cs,x)==0,'false model')\n"
        b"        else: need(p['model'] is None)\n"
        b"        m=p['metrics']; keys(m,'original_dimensions quotient_dimensions translation_dimensions largest_block block_assignments basis_strategy quotient_assignments original_assignments')\n"
        b"        need(m=={'original_dimensions':n,'quotient_dimensions':r,'translation_dimensions':n-r,'largest_block':max(map(len,blocks),default=0),'block_assignments':sum(1<<len(t) for t in blocks),'basis_strategy':m['basis_strategy'],'quotient_assignments':1<<r,'original_assignments':1<<n})\n"
        b"        need(m['basis_strategy'] in ('sparse','magnitude','lexicographic','learned'))\n"
        b'        return True\n'
        b'    except (Invalid,ValueError,TypeError,KeyError,IndexError,OverflowError,Budget): return False\n'
        b'\n'
        b'def remember(directory,job,proof,local_limit,block_limit):\n'
        b'    need(verify(job,proof,local_limit,block_limit)); root=Path(directory); root.mkdir(parents=True,exist_ok=True)\n'
        b"    path=root/(proof['sha256']+'.json'); record={'job':job,'proof':proof}\n"
        b"    if path.exists(): need(read(path)==record,'conflicting record'); return\n"
        b'    # Single writer; publish only a fully written record.\n'
        b"    with tempfile.NamedTemporaryFile(mode='w',dir=root,delete=False,encoding='utf8') as tmp:\n"
        b"        tmp.write(canonical(record)+'\\n'); name=tmp.name\n"
        b'    try: os.link(name,path)\n'
        b'    finally: os.unlink(name)\n'
        b'\n'
        b'def audit(directory,local_limit=12,block_limit=20):\n'
        b'    valid=[]; invalid=[]\n'
        b"    for path in sorted(Path(directory).glob('*.json')):\n"
        b'        try:\n'
        b"            obj=read(path); keys(obj,'job proof'); need(path.stem==obj['proof']['sha256'])\n"
        b"            need(verify(obj['job'],obj['proof'],local_limit,block_limit)); valid.append(obj)\n"
        b'        except (OSError,ValueError,TypeError,KeyError): invalid.append(path.name)\n'
        b'    return valid,invalid\n'
        b'\n'
        b"def parity_constraint(mask,rhs,weight=1): return {'kind':'parity','vars':[i+1 for i in positions(mask)],'rhs':rhs,'weight':weight}\n"
        b"def clause_constraint(lits,weight=1): return {'kind':'clause','lits':list(lits),'weight':weight}\n"
        b'\n'
        b'def example(seed=314159,n=128,groups=6,width=3):\n'
        b'    need(n>=groups*width and width>=1 and groups>=1); rng=random.Random(seed); basis=BinaryBasis()\n'
        b'    while len(basis.rows)<groups*width: basis.add(rng.getrandbits(n))\n'
        b'    hidden=rng.getrandbits(n); cs=[]\n'
        b'    for i in range(groups):\n'
        b'        rows=basis.rows[i*width:(i+1)*width]\n'
        b'        for mask in list(rows)+[a^b for a,b in itertools.combinations(rows,2)]: cs.append(parity_constraint(mask,parity(mask&hidden)))\n'
        b"    rng.shuffle(cs); return {'n':n,'constraints':cs}\n"
        b'\n'
        b'def direct_hist(job):\n'
        b'    n,cs=normalize(job); return Counter(energy(cs,x) for x in range(1<<n))\n'
        b'\n'
        b'def native_controls(path):\n'
        b"    spec=importlib.util.spec_from_file_location('cornfield_genesis_hidden',path); need(spec and spec.loader)\n"
        b'    module=importlib.util.module_from_spec(spec); sys.modules[spec.name]=module; spec.loader.exec_module(module)\n'
        b'    rng=random.Random(21); done=0\n'
        b'    for _ in range(24):\n'
        b'        n=rng.randrange(1,7); raw=[[rng.choice((-1,1))*rng.randrange(1,n+1) for _ in range(rng.randrange(4))] for _ in range(8)]\n'
        b"        j={'n':n,'constraints':[clause_constraint(c) for c in raw]}; p=discover(j)\n"
        b'        # Actual original CornfieldLabs Living Spectral Inference engine embedded in Omega Genesis.\n'
        b'        cs=raw; h,order,_=module.L.spectral_hist(n,cs,max_width=12)\n'
        b'        t=module.L.table_hist(n,cs,order,12)\n'
        b"        need(h==t and dict(p['histogram'])=={i:v for i,v in enumerate(h) if v},'native discrepancy'); done+=1\n"
        b'    return done\n'
        b'\n'
        b'def selftest(genesis=None):\n'
        b'    rng=random.Random(20261204); random_count=0; maximal_count=0\n'
        b'    for _ in range(180):\n'
        b'        n=rng.randrange(0,9); cs=[]\n'
        b'        for _ in range(rng.randrange(13)):\n'
        b'            if rng.randrange(2) and n:\n'
        b'                cs.append(clause_constraint([rng.choice((-1,1))*rng.randrange(1,n+1) for _ in range(rng.randrange(5))],rng.randrange(1,4)))\n'
        b'            else: cs.append(parity_constraint(rng.getrandbits(n),rng.randrange(2),rng.randrange(1,4)))\n'
        b"        j={'n':n,'constraints':cs}; p=discover(j); need(dict(p['histogram'])==direct_hist(j),'brute discrepancy'); random_count+=1\n"
        b'        if n<=6:\n'
        b'            _,norm=normalize(j); vals=[energy(norm,x) for x in range(1<<n)]\n'
        b'            sym=sum(all(vals[x]==vals[x^t] for x in range(1<<n)) for t in range(1<<n))\n'
        b"            need(sym==p['fiber'],'translation maximality mismatch'); maximal_count+=1\n"
        b'    # Complete cancellation: opposite parity conditions leave constant energy.\n'
        b"    cancellation={'n':96,'constraints':[parity_constraint((1<<i)|1,b) for i in range(1,96) for b in (0,1)]}\n"
        b"    cp=discover(cancellation); need(cp['rank']==0 and cp['histogram']==[[95,1<<96]])\n"
        b'    # Dense input with no supplied latent basis; six independent rank-three blocks.\n'
        b"    j=example(); p=discover(j); need(p['rank']==18 and p['fiber']==1<<110 and p['count']==1<<110)\n"
        b"    need(sorted(map(len,p['blocks']))==[3]*6,'did not recover latent blocks')\n"
        b"    b=BinaryBasis(map(int,p['basis'])); kernel=b.kernel(128); need(len(kernel)==110)\n"
        b'    _,cs=normalize(j); tested=0\n'
        b'    for _ in range(100):\n'
        b'        x=rng.getrandbits(128); t=rng.choice(kernel); need(energy(cs,x)==energy(cs,x^t)); tested+=1\n'
        b'    # A held-out constraint from the same span: changes solution count and merges two blocks.\n'
        b'    # Force an opposite relation on one discovered nonzero frequency, leading to infeasibility.\n'
        b"    old_model=int(p['model']); cross=int(p['basis'][p['blocks'][0][0]])^int(p['basis'][p['blocks'][1][0]])\n"
        b"    j2=copy.deepcopy(j); j2['constraints'].append(parity_constraint(cross,1-parity(cross&old_model)))\n"
        b'    with tempfile.TemporaryDirectory() as td:\n'
        b'        remember(td,j,p,12,20); valid,bad=audit(td); need(len(valid)==1 and not bad)\n'
        b"        p2=discover(j2,hints=[list(map(int,v['proof']['basis'])) for v in valid]); need(p2['rank']==18 and p2['count']==0)\n"
        b'        need(verify(j2,p2)); remember(td,j2,p2,12,20); valid,bad=audit(td); need(len(valid)==2 and not bad)\n'
        b'        # Tamper with a stored record; it must not supply hints on restart.\n'
        b"        path=Path(td)/(p['sha256']+'.json'); obj=read(path); obj['proof']['count']+=1; path.write_text(canonical(obj))\n"
        b"        valid,bad=audit(td); need(len(valid)==1 and len(bad)==1 and valid[0]['proof']==p2)\n"
        b'    attacks=[]\n'
        b'    def attack(key,value):\n'
        b"        forged=copy.deepcopy(p); forged[key]=value; forged=seal({k:v for k,v in forged.items() if k!='sha256'}); need(not verify(j,forged),'forgery accepted: '+key); attacks.append(key)\n"
        b"    attack('count',p['count']+1); attack('fiber',p['fiber']//2); attack('rank',p['rank']-1)\n"
        b"    attack('basis',p['basis'][:-1]+[p['basis'][0]]); attack('basis',['1']+p['basis'][1:]); attack('blocks',[list(range(17)),[17]])\n"
        b"    attack('blocks',p['blocks'][:-1]); attack('histogram',[[0,1<<128]]); attack('scale',p['scale']+1)\n"
        b"    attack('spectrum',p['spectrum'][:-1]); attack('quotient',p['quotient'][:-1]); attack('block_histograms',p['block_histograms'][:-1]); attack('job_sha256','0'*64)\n"
        b'    for _ in range(40):\n'
        b"        bad=copy.deepcopy(p); bad['histogram'][rng.randrange(len(bad['histogram']))][1]+=rng.randrange(1,1000)\n"
        b"        bad=seal({k:v for k,v in bad.items() if k!='sha256'}); need(not verify(j,bad)); attacks.append('histogram perturbation')\n"
        b'    # CNF-only XOR edges hide a translation-invariant violation energy.\n'
        b"    cnf={'n':96,'constraints':[]}\n"
        b'    for i in range(1,96,4):\n'
        b"        cnf['constraints'] += [clause_constraint([i,-(i+1)]),clause_constraint([-i,i+1])]\n"
        b"    cn=discover(cnf); need(cn['rank']==24 and cn['count']==1<<72 and cn['metrics']['largest_block']==1)\n"
        b"    return {'version':VERSION,'status':'PASS','random_brute_histograms':random_count,'maximal_translation_controls':maximal_count,\n"
        b"            'dense_hidden_structure':p['metrics']|{'count':p['count'],'fiber':p['fiber'],'block_sizes':list(map(len,p['blocks'])),'kernel_translation_controls':tested},\n"
        b"            'held_out_constraint':p2['metrics']|{'count':p2['count'],'old_proof_replayed':True,'invalid_memory_excluded':True},\n"
        b"            'exact_cancellation':{'n':96,'rank':cp['rank'],'histogram':cp['histogram']},\n"
        b"            'cnf_only':cn['metrics']|{'count':cn['count']},'resealed_forgery_rejections':len(attacks),\n"
        b"            'native_omega_genesis_controls':native_controls(genesis) if genesis else 'NOT_REQUESTED',\n"
        b"            'scope':'exact finite energy quotient; not universal polynomial time or historical novelty'}\n"
        b'\n'
        b'def main():\n'
        b'    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)\n'
        b"    ap.add_argument('--field',default=None); ap.add_argument('--local-width',type=int,default=12); ap.add_argument('--block-width',type=int,default=20); ap.add_argument('--genesis',default=None)\n"
        b"    sub=ap.add_subparsers(dest='command',required=True)\n"
        b"    s=sub.add_parser('selftest'); s.add_argument('--out')\n"
        b"    s=sub.add_parser('example'); s.add_argument('--out')\n"
        b"    s=sub.add_parser('discover'); s.add_argument('problem'); s.add_argument('--out')\n"
        b"    s=sub.add_parser('verify'); s.add_argument('problem'); s.add_argument('proof')\n"
        b"    sub.add_parser('audit')\n"
        b'    a=ap.parse_args(); l=integer(a.local_width); w=integer(a.block_width)\n'
        b'    try:\n'
        b"        if a.command=='selftest': result=selftest(a.genesis)\n"
        b"        elif a.command=='example': result=example()\n"
        b"        elif a.command=='discover':\n"
        b'            job=read(a.problem); valid,bad=audit(a.field,l,w) if a.field else ([],[])\n'
        b"            n,_=normalize(job); hints=[list(map(int,v['proof']['basis'])) for v in valid if v['job']['n']==n]\n"
        b'            result=discover(job,hints,l,w)\n'
        b'            if a.field: remember(a.field,job,result,l,w)\n'
        b"        elif a.command=='verify':\n"
        b"            ok=verify(read(a.problem),read(a.proof),l,w); print(json.dumps({'verified':ok})); return 0 if ok else 1\n"
        b'        else:\n'
        b"            need(a.field,'--field required for audit'); valid,bad=audit(a.field,l,w); result={'verified':[v['proof']['sha256'] for v in valid],'invalid_or_unverified':bad}\n"
        b"        if getattr(a,'out',None): write(a.out,result)\n"
        b'        print(json.dumps(result,indent=2,sort_keys=True)); return 0\n'
        b"    except Budget as e: print(json.dumps({'status':'UNRESOLVED','reason':str(e)})); return 2\n"
        b"    except (Invalid,ValueError,OSError) as e: print(json.dumps({'status':'REJECTED','reason':str(e)})); return 1\n"
        b'\n'
        b"if __name__=='__main__': raise SystemExit(main())\n"
    ),
    # CornfieldLabs_04_Mathematical_Civilization.py
    4: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 04 Mathematical Civilization | The Living Mathematical World\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'"""A federated, proof-replaying, append-only mathematical knowledge civilization.\n'
        b'\n'
        b'Place beside CornfieldLabs_Omega_Genesis.py and engines 01, 02, 03.\n'
        b'Python 3.10+, standard library. No network, LLM or external theorem prover.\n'
        b'\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py selftest\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world demo\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world graph\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world audit\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world ancestry ID\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world migrate\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world import-field concept path/to/field\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world import-field algorithm path/to/field\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world import-field hidden path/to/proofs\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world import-field omega path/to/field\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world snapshot harvest\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world snapshot next --parents EPOCH_ID\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world merge united EPOCH_A EPOCH_B\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world world export harvest.json\n'
        b'    python CornfieldLabs_04_Mathematical_Civilization.py --world second receive harvest.json\n'
        b'\n'
        b'Native objects are kept intact. Federation IDs are independent of verifier\n'
        b'version and derived from engine namespace + native certificate bytes. Dependency\n'
        b'edges are derived from the native proof schema, not user-assigned truth labels.\n'
        b'A bridge instantiates a verified associative concept with a verified semigroup\n'
        b'algorithm. Each concrete rational execution is checked by a separate direct fold.\n'
        b'A second bridge derives an exact counting theorem from a verified spectral\n'
        b'histogram. It does not infer logical implication from equal histograms.\n'
        b'\n'
        b'Generations are content-addressed, parent-linked, dependency-closed snapshots.\n'
        b'A merger is a checked union, not a mathematical assertion that unrelated theories\n'
        b'are mutually consistent. Refuted conjectures remain evidence, not usable axioms.\n'
        b'Historical generations retain their identity when present-day proofs fail replay;\n'
        b'they become degraded, not silently rewritten. Migration creates replay receipts\n'
        b'with the actual checker source fingerprints. Hashes do not authenticate authors,\n'
        b'prove publication dates or prevent deletion. No claim of literal infinite memory,\n'
        b'AGI, new historical mathematical results or unrestricted proof search.\n'
        b'\n'
        b'Use trusted local source modules, one writer per world, a filesystem supporting\n'
        b'hard links, backups and external resource limits. Untrusted certificates may be\n'
        b'expensive to replay. This is not a sandbox or a distributed consensus protocol.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'from collections import Counter, defaultdict, deque\n'
        b'from contextlib import contextmanager\n'
        b'import copy\n'
        b'from fractions import Fraction as Q\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import json\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import sys\n'
        b'import tempfile\n'
        b'\n'
        b"VERSION='mathematical-civilization-1.0'\n"
        b'FILES={\n'
        b" 'concept':'CornfieldLabs_01_Mathematical_Genesis.py',\n"
        b" 'algorithm':'CornfieldLabs_02_Algorithm_Genesis.py',\n"
        b" 'hidden':'CornfieldLabs_03_Hidden_Structure.py',\n"
        b" 'omega':'CornfieldLabs_Omega_Genesis.py',\n"
        b'}\n'
        b'NATIVE=tuple(FILES)\n'
        b'FOLD_LIMIT=512\n'
        b'class Invalid(ValueError): pass\n'
        b'\n'
        b"def need(ok,msg='invalid civilization object'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b'\n'
        b"def canonical(a):return json.dumps(a,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(a):return hashlib.sha256(canonical(a).encode()).hexdigest()\n'
        b'def sha_file(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()\n'
        b'def seal(a):return dict(a,sha256=digest(a))\n'
        b"def fields(a,names):need(type(a) is dict and set(a)==set(names.split()),'unexpected schema fields')\n"
        b"def key(a):need(type(a) is str and len(a)==64 and all(c in '0123456789abcdef' for c in a),'invalid identifier');return a\n"
        b'\n'
        b'def idlist(a):\n'
        b"    need(type(a) is list and all(type(k) is str for k in a),'invalid ID list')\n"
        b"    need(a==sorted(set(a)),'noncanonical or duplicate IDs')\n"
        b'    for k in a:key(k)\n'
        b'    return a\n'
        b'\n'
        b'def unseal(a):\n'
        b"    key(a['sha256']);need(a['sha256']==digest({k:v for k,v in a.items() if k!='sha256'}),'checksum mismatch')\n"
        b'\n'
        b'def read(p):\n'
        b'    def unique(xs):\n'
        b'        out={}\n'
        b"        for k,v in xs:need(k not in out,'duplicate JSON key');out[k]=v\n"
        b'        return out\n'
        b"    def reject(x):raise Invalid('nonfinite JSON')\n"
        b"    return json.loads(Path(p).read_text(encoding='utf8'),object_pairs_hook=unique,parse_constant=reject)\n"
        b'\n'
        b'def atomic(p,a):\n'
        b'    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    if p.exists():need(canonical(read(p))==canonical(a),'immutable object collision');return\n"
        b"    fd,tmp=tempfile.mkstemp(dir=p.parent,prefix='.civilization-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'w',encoding='utf8') as f:\n"
        b"            f.write(canonical(a)+'\\n');f.flush();os.fsync(f.fileno())\n"
        b'        os.link(tmp,p)\n'
        b'    finally:os.unlink(tmp)\n'
        b'\n'
        b'def rational(x):\n'
        b"    need(type(x) in (str,int),'exact rational required');return Q(x)\n"
        b'\n'
        b'def native_id(engine,source_id):\n'
        b'    need(engine in NATIVE);key(source_id)\n'
        b"    return digest({'namespace':engine,'native_sha256':source_id})\n"
        b'\n'
        b'def node_id(engine,payload):\n'
        b'    if engine in NATIVE:\n'
        b"        source=payload['proof'] if engine=='hidden' else payload\n"
        b"        return native_id(engine,source['sha256'])\n"
        b"    need(engine=='bridge');return digest({'namespace':'bridge','payload':payload})\n"
        b'\n'
        b'def derived_deps(engine,payload):\n'
        b"    if engine=='hidden':return []\n"
        b"    if engine in NATIVE:return sorted(native_id(engine,k) for k in idlist(payload['dependencies']))\n"
        b"    need(engine=='bridge');j=payload['job'];k=j['kind']\n"
        b"    if k=='concept-power':return sorted({key(j['definition']),key(j['associativity']),key(j['algorithm'])})\n"
        b"    if k=='spectral-count':return [key(j['spectrum'])]\n"
        b"    raise Invalid('unsupported bridge')\n"
        b'\n'
        b'def wrap(engine,payload):\n'
        b"    a={'schema':1,'engine':engine,'id':node_id(engine,payload),'dependencies':derived_deps(engine,payload),'payload':payload}\n"
        b'    return seal(a)\n'
        b'\n'
        b'def envelope(a):\n'
        b"    fields(a,'schema engine id dependencies payload sha256');unseal(a)\n"
        b"    need(type(a['schema']) is int and a['schema']==1 and a['engine'] in (*NATIVE,'bridge'),'unsupported envelope')\n"
        b"    need(a['id']==node_id(a['engine'],a['payload']),'identity mismatch')\n"
        b"    need(a['dependencies']==derived_deps(a['engine'],a['payload']),'dependency mismatch')\n"
        b'    return a\n'
        b'\n'
        b'class Registry:\n'
        b'    """Only explicitly trusted local Python engines are loaded. No input eval."""\n'
        b'    def __init__(self,root):self.root=Path(root).resolve();self.mods={};self.tmp=None;self.stack=None;self.pins={}\n'
        b'    def __enter__(self):return self\n'
        b'    def __exit__(self,*args):\n'
        b'        if self.tmp:self.tmp.cleanup()\n'
        b'    def module(self,engine):\n'
        b'        need(engine in NATIVE)\n'
        b'        if engine not in self.mods:\n'
        b"            p=self.root/FILES[engine];need(p.is_file(),'missing native engine: '+str(p))\n"
        b"            pin=sha_file(p);name='_civilization_'+engine+'_'+pin[:12]\n"
        b'            spec=importlib.util.spec_from_file_location(name,p);need(spec is not None and spec.loader is not None)\n'
        b'            m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)\n'
        b'            self.mods[engine]=m;self.pins[engine]=pin\n'
        b"            if engine=='omega':\n"
        b"                self.tmp=tempfile.TemporaryDirectory(prefix='civilization-native-');self.stack=Path(self.tmp.name);m.extract_sources(self.stack)\n"
        b'        return self.mods[engine]\n'
        b'    def fingerprints(self,engines):\n'
        b'        for e in engines:\n'
        b'            if e in NATIVE:self.module(e)\n'
        b"        return {'civilization':sha_file(__file__),**{e:self.pins[e] for e in sorted(self.pins)}}\n"
        b'    def native_parents(self,engine,parents):\n'
        b"        return {a['payload']['sha256']:a['payload'] for a in parents.values() if a['engine']==engine and engine!='hidden'}\n"
        b'    def verify(self,a,good):\n'
        b"        envelope(a);need(all(d in good for d in a['dependencies']),'unavailable dependency')\n"
        b"        e=a['engine'];p=a['payload']\n"
        b"        if e=='bridge':\n"
        b"            fields(p,'job evidence');need(canonical(p['evidence'])==canonical(self.bridge(p['job'],good)),'bridge evidence mismatch');return True\n"
        b"        m=self.module(e);parents=self.native_parents(e,{d:good[d] for d in a['dependencies']})\n"
        b"        if e=='concept':need(m.check(p,parents),'concept rejected')\n"
        b"        elif e=='algorithm':need(m.verify(p,parents),'algorithm rejected')\n"
        b"        elif e=='hidden':\n"
        b"            fields(p,'job proof');need(m.verify(p['job'],p['proof']),'spectral proof rejected')\n"
        b"        elif e=='omega':need(m.check_node(p,parents,12,self.stack),'Omega proof rejected')\n"
        b'        return True\n'
        b'    def bridge(self,j,good):\n'
        b"        k=j['kind']\n"
        b"        if k=='spectral-count':\n"
        b"            fields(j,'kind spectrum');a=good[key(j['spectrum'])];need(a['engine']=='hidden','not a spectral certificate')\n"
        b"            p=a['payload']['proof'];return {'verdict':'PROVED','count':p['count'],'assignment_space':p['metrics']['original_assignments'], 'quotient_rank':p['rank'],'statement':'exact zero-energy count of the referenced weighted constraint system'}\n"
        b"        if k=='concept-power':\n"
        b"            fields(j,'kind definition associativity algorithm x t')\n"
        b"            d,l,a=(good[key(j[t])] for t in ('definition','associativity','algorithm'))\n"
        b"            need(d['engine']==l['engine']=='concept' and a['engine']=='algorithm','wrong engine types')\n"
        b"            d,l,a=d['payload'],l['payload'],a['payload']\n"
        b"            need(d['job']['kind']=='definition' and l['job']['kind']=='law' and l['job']['law']=='associative' and l['verdict']=='PROVED' and l['job']['definition']==d['sha256'],'associativity not proved for selected operation')\n"
        b"            g=self.module('concept');alg=self.module('algorithm');body=g.polynomial(d['job']['terms']);x=rational(j['x']);t=None if j['t'] is None else rational(j['t'])\n"
        b"            need('t' not in g.degrees(body) or t is not None,'missing parameter')\n"
        b"            n=a['job']['exponent'];need(1<=n<=FOLD_LIMIT,'direct fold resource limit')\n"
        b'            # The imported algorithm is checked symbolically. Compare its actual\n'
        b'            # native execution to a separate left-associated exact rational fold.\n'
        b'            def op(x,y):\n'
        b"                env={'x':x,'y':y}\n"
        b"                if t is not None:env['t']=t\n"
        b'                return g.evaluate(body,env)\n'
        b"            parents=self.native_parents('algorithm',good)\n"
        b'            value,operations=alg.execute(a,parents,x,op);reference=x\n'
        b'            for _ in range(n-1):reference=op(reference,x)\n'
        b"            need(value==reference,'native algorithm and reference fold disagree')\n"
        b"            return {'verdict':'PROVED','value':str(value),'exponent':n,'algorithm_operations':operations,'reference_operations':n-1,'rule':'verified associativity plus checked semigroup program plus exact fold'}\n"
        b"        raise Invalid('unknown bridge job')\n"
        b'\n'
        b'# Both live knowledge and historical generations are topologically replayed.\n'
        b'# Quarantine is computed, not permanently stamped onto an immutable object.\n'
        b'def replay(raw,invalid,parents,verify):\n'
        b'    good={};bad=dict(invalid);pending={k:a for k,a in raw.items() if k not in bad}\n'
        b'    children=defaultdict(list);remaining={};blocked=defaultdict(set)\n'
        b'    for k,a in pending.items():\n'
        b'        ds=parents(a);remaining[k]=sum(d in pending for d in ds)\n'
        b'        for d in ds:\n'
        b'            if d in pending:children[d].append(k)\n'
        b'            else:blocked[k].add(d)\n'
        b'    ready=deque(sorted(k for k,v in remaining.items() if v==0))\n'
        b'    while ready:\n'
        b'        k=ready.popleft();a=pending[k]\n'
        b"        if blocked[k]:bad[k]='unavailable dependencies: '+','.join(sorted(blocked[k]))\n"
        b'        else:\n'
        b'            try:verify(a,good);good[k]=a\n'
        b'            except Exception as ex:bad[k]=str(ex) or type(ex).__name__\n'
        b'        for child in sorted(children[k]):\n'
        b'            if k in bad:blocked[child].add(k)\n'
        b'            remaining[child]-=1\n'
        b'            if remaining[child]==0:ready.append(child)\n'
        b"    for k in pending.keys()-good.keys()-bad.keys():bad[k]='cyclic or blocked by cyclic dependencies'\n"
        b'    return good,bad\n'
        b'\n'
        b'def epoch_schema(a):\n'
        b"    fields(a,'schema kind label parents members sha256');unseal(a)\n"
        b"    need(type(a['schema']) is int and a['schema']==1 and a['kind']=='generation','unsupported generation')\n"
        b"    need(type(a['label']) is str and 0<len(a['label'])<=200,'invalid generation label')\n"
        b"    idlist(a['parents']);idlist(a['members']);return a\n"
        b'\n'
        b'def read_objects(root,validate,id_of):\n'
        b'    raw={};bad={}\n'
        b"    for p in sorted(Path(root).glob('*.json')):\n"
        b'        try:\n'
        b"            a=validate(read(p));need(p.stem==id_of(a),'filename identity mismatch');raw[p.stem]=a\n"
        b'        except Exception as ex:bad[p.stem]=str(ex)\n'
        b'    return raw,bad\n'
        b'\n'
        b'class World:\n'
        b'    def __init__(self,root,registry):\n'
        b"        self.root=Path(root);self.reg=registry;self.objects=self.root/'objects';self.epochs=self.root/'generations';self.receipts=self.root/'receipts'\n"
        b'        for d in (self.objects,self.epochs,self.receipts):d.mkdir(parents=True,exist_ok=True)\n'
        b'        self.scan()\n'
        b'    def scan(self):\n'
        b"        raw,invalid=read_objects(self.objects,envelope,lambda a:a['id']);self.raw=raw\n"
        b"        self.good,self.bad=replay(raw,invalid,lambda a:a['dependencies'],self.reg.verify)\n"
        b"        er,eb=read_objects(self.epochs,epoch_schema,lambda a:a['sha256'])\n"
        b'        def structural(a,parents):\n'
        b"            members=set(a['members'])\n"
        b"            for p in a['parents']:need(set(parents[p]['members'])<=members,'generation dropped parent members')\n"
        b'            # Validate closure wherever the underlying envelope remains readable.\n'
        b'            # Missing or corrupt objects degrade the epoch, not its hash identity.\n'
        b'            for k in members:\n'
        b"                if k in raw:need(set(raw[k]['dependencies'])<=members,'generation not dependency closed')\n"
        b"        self.generations,self.bad_generations=replay(er,eb,lambda a:a['parents'],structural)\n"
        b"        self.degraded={k:sorted(set(a['members'])-self.good.keys()) for k,a in self.generations.items() if not set(a['members'])<=self.good.keys()}\n"
        b'        return self\n'
        b'    def closure(self,ids,records=None):\n'
        b'        records=self.good if records is None else records;seen=set();todo=list(ids)\n'
        b'        while todo:\n'
        b"            k=key(todo.pop());need(k in records,'unknown/quarantined object: '+k)\n"
        b"            if k not in seen:seen.add(k);todo.extend(records[k]['dependencies'])\n"
        b'        return sorted(seen)\n'
        b'    def descendants(self,k):\n'
        b'        key(k);children=defaultdict(list)\n'
        b'        for c,a in self.raw.items():\n'
        b"            for d in a['dependencies']:children[d].append(c)\n"
        b'        todo=list(children[k]);seen=set()\n'
        b'        while todo:\n'
        b'            c=todo.pop()\n'
        b'            if c not in seen:seen.add(c);todo.extend(children[c])\n'
        b'        return sorted(seen)\n'
        b'    def stage(self,objects,epochs=()):\n'
        b'        """Preflight a proposed union entirely before publishing any new object."""\n'
        b'        pending={}\n'
        b'        for a in objects:\n'
        b"            envelope(a);k=a['id'];need(k not in pending or canonical(pending[k])==canonical(a),'conflicting incoming object')\n"
        b"            need(k not in self.bad,'incoming ID collides with quarantined local object')\n"
        b"            if k in self.good:need(canonical(self.good[k])==canonical(a),'conflicting native identity')\n"
        b'            else:pending[k]=a\n'
        b'        universe={**self.good,**pending}\n'
        b"        verified,bad=replay(universe,{},lambda a:a['dependencies'],self.reg.verify)\n"
        b"        need(not bad,'import replay failed: '+str(bad))\n"
        b'        ep=dict(self.generations);new_ep={}\n'
        b'        for a in epochs:\n'
        b"            epoch_schema(a);k=a['sha256'];need(k not in self.bad_generations,'generation collides with invalid local history')\n"
        b"            if k in ep:need(canonical(ep[k])==canonical(a),'epoch collision')\n"
        b'            else:new_ep[k]=a\n'
        b'        def check_epoch(a,parents):\n'
        b"            members=set(a['members']);need(members<=verified.keys(),'incoming generation contains unavailable objects')\n"
        b"            for p in a['parents']:need(set(parents[p]['members'])<=members,'missing parent history')\n"
        b"            for k in members:need(set(verified[k]['dependencies'])<=members,'epoch not dependency closed')\n"
        b'        # Existing degraded snapshots remain historical, but cannot be used as\n'
        b'        # a healthy merge parent without recovering their mathematical objects.\n'
        b'        for a in new_ep.values():\n'
        b"            for p in a['parents']:need(p not in self.degraded or set(ep[p]['members'])<=verified.keys(),'degraded parent')\n"
        b"        eg,eb=replay({**ep,**new_ep},{},lambda a:a['parents'],lambda a,ps:check_epoch(a,ps) if a['sha256'] in new_ep else None)\n"
        b"        need(not eb,'generation import failed: '+str(eb))\n"
        b"        for k in sorted(pending):atomic(self.objects/(k+'.json'),pending[k])\n"
        b"        for k in sorted(new_ep):atomic(self.epochs/(k+'.json'),new_ep[k])\n"
        b"        self.scan();return {'added':len(pending),'new_generations':len(new_ep),'ids':sorted({a['id'] for a in objects})}\n"
        b'    def import_field(self,engine,root):\n'
        b'        need(engine in NATIVE);m=self.reg.module(engine);root=Path(root)\n'
        b"        if engine=='hidden':good,bad=m.audit(root);need(not bad,'invalid spectral archive: '+str(bad));objects=[wrap(engine,a) for a in good]\n"
        b'        else:\n'
        b"            f=m.Field(root,12,self.reg.stack) if engine=='omega' else m.Field(root)\n"
        b"            need(not f.bad,'native field quarantined: '+str(f.bad));objects=[wrap(engine,a) for a in f.good.values()]\n"
        b'        return self.stage(objects)\n'
        b'    def make_bridge(self,j):\n'
        b"        p={'job':j,'evidence':self.reg.bridge(j,self.good)};a=wrap('bridge',p);self.stage([a]);return a\n"
        b'    def snapshot(self,label,parents=(),members=None):\n'
        b"        parents=sorted(set(parents));need(all(p in self.generations and p not in self.degraded for p in parents),'unknown or degraded parent')\n"
        b'        ids=list(self.good if members is None else members)\n'
        b"        for p in parents:ids.extend(self.generations[p]['members'])\n"
        b"        a=seal({'schema':1,'kind':'generation','label':label,'parents':parents,'members':self.closure(ids)})\n"
        b'        self.stage([], [a]);return a\n'
        b'    def merge(self,label,parents):\n'
        b"        need(len(set(parents))>=2,'merge requires distinct generations')\n"
        b'        return self.snapshot(label,parents,[])\n'
        b'    def export(self,path,generation=None):\n'
        b'        if generation:\n'
        b"            need(generation in self.generations and generation not in self.degraded,'generation unavailable');gids=set();todo=[generation]\n"
        b'            while todo:\n'
        b'                k=todo.pop()\n'
        b"                if k not in gids:gids.add(k);todo.extend(self.generations[k]['parents'])\n"
        b"            ids=self.generations[generation]['members']\n"
        b'        else:\n'
        b"            need(not self.bad and not self.bad_generations and not self.degraded,'export requires healthy world or selected healthy generation');gids=set(self.generations);ids=sorted(self.good)\n"
        b"        package=seal({'schema':1,'kind':'civilization-transfer','objects':[self.good[k] for k in ids],'generations':[self.generations[k] for k in sorted(gids)]});atomic(path,package);return {'objects':len(ids),'generations':len(gids),'sha256':package['sha256']}\n"
        b'    def receive(self,path):\n'
        b"        a=read(path);fields(a,'schema kind objects generations sha256');unseal(a);need(type(a['schema']) is int and a['schema']==1 and a['kind']=='civilization-transfer');need(type(a['objects']) is list and type(a['generations']) is list);return self.stage(a['objects'],a['generations'])\n"
        b'    def migrate(self):\n'
        b"        self.scan();pins=self.reg.fingerprints({a['engine'] for a in self.good.values()});out=[]\n"
        b'        for k,a in sorted(self.good.items()):\n'
        b"            r=seal({'schema':1,'kind':'replay-receipt','object':k,'envelope_sha256':a['sha256'],'verifier_fingerprints':pins,'status':'REVALIDATED'});atomic(self.receipts/(r['sha256']+'.json'),r);out.append(r['sha256'])\n"
        b"        return {'revalidated':len(out),'receipts':out,'quarantined':self.bad}\n"
        b'    def verdict(self,a):\n'
        b"        if a['engine']=='hidden':return 'PROVED'\n"
        b"        if a['engine']=='bridge':return a['payload']['evidence']['verdict']\n"
        b"        return a['payload']['verdict']\n"
        b'    def graph(self):\n'
        b"        return {'version':VERSION,'verified':len(self.good),'quarantined':self.bad,'engines':dict(Counter(a['engine'] for a in self.good.values())),'verdicts':dict(Counter(self.verdict(a) for a in self.good.values())), 'edges':[[d,k] for k,a in sorted(self.good.items()) for d in a['dependencies']], 'generations':[{'id':k,'label':a['label'],'parents':a['parents'],'members':len(a['members']),'status':'DEGRADED' if k in self.degraded else 'VERIFIED'} for k,a in sorted(self.generations.items())],'degraded_generations':self.degraded,'invalid_generations':self.bad_generations}\n"
        b'    def audit(self):\n'
        b"        self.scan();return {**self.graph(),'receipts_present':len(list(self.receipts.glob('*.json'))),'note':'Receipts are diagnostic; live replay is the authority.'}\n"
        b'\n'
        b'# Native demonstration: independent villages and their shared research ancestry.\n'
        b'def demo(w):\n'
        b"    g=w.reg.module('concept');a=w.reg.module('algorithm');h=w.reg.module('hidden');o=w.reg.module('omega')\n"
        b"    with tempfile.TemporaryDirectory(prefix='civilization-villages-') as p:\n"
        b"        p=Path(p);c=g.Field(p/'concept')\n"
        b"        d=c.define([[0,1,0,'1'],[1,0,0,'1'],[1,1,1,'1']]);law=c.law(d,'associative');c.law(d,'commutative');negative=c.law(d,'idempotent');need(c.good[negative]['verdict']=='REFUTED')\n"
        b"        w.import_field('concept',p/'concept');v1=w.snapshot('Village of Concepts',members=[native_id('concept',k) for k in c.good]);\n"
        b"        f=a.Field(p/'algorithm');p15=a.synthesize(f,15)['node'];p17=a.synthesize(f,17)['node'];p255=a.compose(f,p15['sha256'],p17['sha256']);w.import_field('algorithm',p/'algorithm')\n"
        b"        v2=w.snapshot('Village of Algorithms',members=[native_id('algorithm',k) for k in f.good])\n"
        b'        # A separate village learns a compact spectral representation.\n'
        b"        j=h.example(n=32,groups=3,width=3);proof=h.discover(j);h.remember(p/'hidden',j,proof,12,20);w.import_field('hidden',p/'hidden')\n"
        b"        count=w.make_bridge({'kind':'spectral-count','spectrum':native_id('hidden',proof['sha256'])});v3=w.snapshot('Village of Spectral Geometry',members=[count['id']])\n"
        b'        # Import the actual Omega Genesis representations, preserving the native\n'
        b'        # parent edges rather than equating distinct proof representations.\n'
        b"        og=o.Field(p/'omega',12,w.reg.stack);x=['v','x'];y=['v','y'];z=['v','z'];r=o.invent(og,'Civilization_Distributive',['+',['*',x,y],['*',x,z]])['node'];call=['call',r['sha256'],x,y,z];r2=og.add({'kind':'identity','left':call,'right':['*',x,['+',y,z]]});need(r2['verdict']=='PROVED');w.import_field('omega',p/'omega');v4=w.snapshot('Village of Omega',members=[native_id('omega',k) for k in og.good]);\n"
        b"        m=w.merge('First Federation',[v1['sha256'],v2['sha256'],v3['sha256'],v4['sha256']]);\n"
        b"        b=w.make_bridge({'kind':'concept-power','definition':native_id('concept',d),'associativity':native_id('concept',law),'algorithm':native_id('algorithm',p255['sha256']),'x':'1/2','t':'1/3'});\n"
        b"        final=w.snapshot('Second Generation: Shared Discoveries',[m['sha256']],[b['id']]);return {'villages':[v['sha256'] for v in (v1,v2,v3,v4)],'federation':m['sha256'],'generation':final['sha256'],'cross_engine_bridge':b,'spectral_count':count,'definition':native_id('concept',d),'refutation':native_id('concept',negative),'omega_definition':native_id('omega',r['sha256']),'graph':w.graph()}\n"
        b'\n'
        b'def reject(fn):\n'
        b'    try:fn()\n'
        b'    except (Invalid,ValueError,KeyError,TypeError,OSError):return 1\n'
        b"    raise AssertionError('adversarial object accepted')\n"
        b'\n'
        b'def selftest(reg):\n'
        b"    with tempfile.TemporaryDirectory(prefix='civilization-test-') as p:\n"
        b"        p=Path(p);w=World(p/'world',reg);r=demo(w);b=r['cross_engine_bridge'];n=len(w.good);edges=len(w.graph()['edges']);eg=len(w.generations);need(eg==6 and len(w.closure([b['id']]))>=5)\n"
        b"        need(w.good[r['refutation']]['payload']['verdict']=='REFUTED')\n"
        b"        pkg=p/'transfer.json';w.export(pkg,r['generation']);t=World(p/'world2',reg);transfer=t.receive(pkg);need(t.graph()==w.graph(),'transfer replay mismatch');need(t.receive(pkg)['added']==0,'not idempotent')\n"
        b'        # Construct a genuinely independent additional branch and merge the\n'
        b'        # previous generation history with it. Rejected candidates never publish.\n'
        b"        h=reg.module('hidden');j={'n':4,'constraints':[h.parity_constraint(3,0),h.parity_constraint(12,1)]};proof=h.discover(j);other=wrap('hidden',{'job':j,'proof':proof});t.stage([other]);v=t.snapshot('Independent colony',members=[other['id']]);united=t.merge('Reunited colonies',[r['generation'],v['sha256']]);need(len(united['members'])==n+1)\n"
        b"        m=t.migrate();need(m['revalidated']==n+1);need(t.migrate()==m,'migration not deterministic')\n"
        b'        rejected=0\n'
        b'        for a in list(w.good.values()):\n'
        b'            # Remove real dependencies or add a fake one, then reseal.\n'
        b"            f=copy.deepcopy(a);f.pop('sha256');f['dependencies']=['0'*64] if not f['dependencies'] else [];f=seal(f);rejected+=reject(lambda:w.stage([f]))\n"
        b'        # Independently resealed false bridge, with new content address.\n'
        b"        for k,val in [('value','0'),('algorithm_operations',0),('reference_operations',0),('verdict','REFUTED')]:\n"
        b"            payload=copy.deepcopy(b['payload']);payload['evidence'][k]=val;f=wrap('bridge',payload);rejected+=reject(lambda:w.stage([f]))\n"
        b'        # Swap a refuted law for the proved associativity premise.\n'
        b"        j=copy.deepcopy(b['payload']['job']);j['associativity']=r['refutation'];rejected+=reject(lambda:w.make_bridge(j))\n"
        b'        # Native false mathematical evidence, with a newly computed native hash.\n'
        b'        for engine in NATIVE:\n'
        b"            a=next(a for a in w.good.values() if a['engine']==engine)\n"
        b"            q=copy.deepcopy(a['payload']);target=q['proof'] if engine=='hidden' else q\n"
        b"            target.pop('sha256');\n"
        b"            if engine=='hidden':target['count']+=1\n"
        b"            else:target['evidence']={'forged':True}\n"
        b"            target['sha256']=digest(target);rejected+=reject(lambda:w.stage([wrap(engine,q)]))\n"
        b'        # Generation omission and invalid package test.\n'
        b"        g=copy.deepcopy(w.generations[r['generation']]);g.pop('sha256');g['members'].remove(r['definition']);rejected+=reject(lambda:w.stage([], [seal(g)]))\n"
        b"        g=copy.deepcopy(w.generations[r['generation']]);g.pop('sha256');g['parents']=['0'*64];rejected+=reject(lambda:w.stage([], [seal(g)]))\n"
        b"        need(len(w.good)==n and len(w.generations)==eg,'failed preflight polluted world')\n"
        b'        # Corrupt the source of a cross-engine conclusion. Descendants in both\n'
        b'        # native and federation layers must be quarantined, unrelated villages survive.\n'
        b"        k=r['definition'];path=w.objects/(k+'.json');original=path.read_bytes();desc=w.descendants(k);need(b['id'] in desc);path.write_text('{broken');w.scan();need(set(w.bad)==set([k,*desc]));need(b['id'] not in w.good and r['spectral_count']['id'] in w.good);need(r['generation'] in w.degraded)\n"
        b"        bad=len(w.bad);survive=len(w.good);degraded=len(w.degraded);rejected+=reject(lambda:w.snapshot('Invalid inheritance',[r['generation']],[]))\n"
        b'        # Recovery restores the original identity without editing descendants.\n'
        b'        path.write_bytes(original);w.scan();need(len(w.good)==n and not w.bad and not w.degraded)\n'
        b'        # Remove a different foundation (Omega) and ensure its child is blocked.\n'
        b"        k2=r['omega_definition'];q=w.objects/(k2+'.json');data=q.read_bytes();q.unlink();w.scan();need(all(k not in w.good for k in w.descendants(k2)));need(b['id'] in w.good);q.write_bytes(data);w.scan();need(len(w.good)==n)\n"
        b'        # Restart verifies persisted generations and both positive/negative records.\n'
        b'        need(World(w.root,reg).graph()==w.graph());need(World(t.root,reg).graph()==t.graph())\n'
        b"        return {'version':VERSION,'status':'PASS','native_engines':sorted(NATIVE),'initial_verified_records':n,'initial_dependency_edges':edges,'initial_generations':eg,'refuted_conjecture_preserved':True,'cross_engine_exponent':b['payload']['evidence']['exponent'],'cross_engine_operations':b['payload']['evidence']['algorithm_operations'],'independent_fold_operations':b['payload']['evidence']['reference_operations'],'spectral_count':r['spectral_count']['payload']['evidence']['count'],'exported_and_replayed_records':transfer['added'],'merged_colony_records':len(t.good),'merged_colony_generations':len(t.generations),'migration_receipts':m['revalidated'],'rejected_attacks':rejected,'cascading_quarantine':bad,'unaffected_records':survive,'degraded_generations':degraded,'recovered_records':len(w.good),'restart':'PASS','scope':'internal native proof replay; not decentralized consensus, universal reasoning or historical priority'}\n"
        b'\n'
        b'def main(argv=None):\n'
        b"    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('--stack',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--world',type=Path,default=Path('civilization'));p.add_argument('--out',type=Path)\n"
        b"    s=p.add_subparsers(dest='command',required=True)\n"
        b"    for cmd in ('selftest','demo','graph','audit','migrate'):s.add_parser(cmd)\n"
        b"    a=s.add_parser('import-field');a.add_argument('engine',choices=NATIVE);a.add_argument('directory',type=Path)\n"
        b"    a=s.add_parser('ancestry');a.add_argument('id')\n"
        b"    a=s.add_parser('bridge');a.add_argument('job',type=Path)\n"
        b"    a=s.add_parser('snapshot');a.add_argument('label');a.add_argument('--parents',nargs='*',default=[]);a.add_argument('--members',nargs='*')\n"
        b"    a=s.add_parser('merge');a.add_argument('label');a.add_argument('parents',nargs='+')\n"
        b"    a=s.add_parser('export');a.add_argument('file',type=Path);a.add_argument('--generation')\n"
        b"    a=s.add_parser('receive');a.add_argument('file',type=Path)\n"
        b'    args=p.parse_args(argv)\n'
        b'    with Registry(args.stack) as reg:\n'
        b"        if args.command=='selftest':r=selftest(reg)\n"
        b'        else:\n'
        b'            w=World(args.world,reg);c=args.command\n'
        b"            if c=='demo':r=demo(w)\n"
        b"            elif c=='graph':r=w.graph()\n"
        b"            elif c=='audit':r=w.audit()\n"
        b"            elif c=='migrate':r=w.migrate()\n"
        b"            elif c=='import-field':r=w.import_field(args.engine,args.directory)\n"
        b"            elif c=='ancestry':r={'ancestors_including_self':w.closure([args.id]),'descendants':w.descendants(args.id)}\n"
        b"            elif c=='bridge':r=w.make_bridge(read(args.job))\n"
        b"            elif c=='snapshot':r=w.snapshot(args.label,args.parents,args.members)\n"
        b"            elif c=='merge':r=w.merge(args.label,args.parents)\n"
        b"            elif c=='export':r=w.export(args.file,args.generation)\n"
        b"            elif c=='receive':r=w.receive(args.file)\n"
        b'    if args.out:atomic(args.out,r)\n'
        b'    print(json.dumps(r,indent=2,sort_keys=True));return 0\n'
        b'\n'
        b"if __name__=='__main__':\n"
        b'    try:raise SystemExit(main())\n'
        b'    except (ValueError,KeyError,TypeError,OSError) as e:\n'
        b"        print(json.dumps({'status':'INVALID_OR_UNRESOLVED','reason':str(e)}),file=sys.stderr);raise SystemExit(2)\n"
    ),
    # CornfieldLabs_05_Eternal_Research.py
    5: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 05 Eternal Research | The Living Research Observatory\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'"""Persistent fair research scheduler for the native CornfieldLabs engines.\n'
        b'\n'
        b'Four deterministic discovery streams and a fixed, user-supplied research docket\n'
        b'share successive rounds. An unresolved docket item is attempted at depth r in\n'
        b'round r; all other work receives its own subprocess deadline. Each attempt is\n'
        b'journaled in a hash chain. Only native mathematical replay, not the journal,\n'
        b'authorizes a result. Successful records are federated through engine 04.\n'
        b'\n'
        b'Run `init`, `run --rounds 2`, `status`, `audit`, `snapshot`, or `run --forever`.\n'
        b'Python 3.10+, POSIX local filesystem (flock, hard links). Trusted local stack\n'
        b'only. No network, LLM, external prover, or arbitrary conjecture execution.\n'
        b'A timeout or resource failure is not a mathematical refutation. Infinite search\n'
        b'is a scheduling policy, not a guarantee of discovery or termination.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'import collections\n'
        b'import copy\n'
        b'import fcntl\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import itertools\n'
        b'import json\n'
        b'import math\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import subprocess\n'
        b'import sys\n'
        b'import tempfile\n'
        b'from contextlib import contextmanager\n'
        b'\n'
        b"VERSION = 'eternal-research-1.0'\n"
        b'HERE = Path(__file__).resolve()\n'
        b"NATIVE = {'concept':'CornfieldLabs_01_Mathematical_Genesis.py',\n"
        b"          'algorithm':'CornfieldLabs_02_Algorithm_Genesis.py',\n"
        b"          'hidden':'CornfieldLabs_03_Hidden_Structure.py',\n"
        b"          'omega':'CornfieldLabs_Omega_Genesis.py'}\n"
        b"CIV = 'CornfieldLabs_04_Mathematical_Civilization.py'\n"
        b'STREAMS = tuple(NATIVE)\n'
        b"STATUSES = {'VERIFIED','UNRESOLVED','TIMEOUT','ERROR','SKIPPED_VERIFIED'}\n"
        b'\n'
        b'class Invalid(ValueError): pass\n'
        b'\n'
        b"def need(ok, msg='invalid research object'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b'\n'
        b"def canon(a): return json.dumps(a,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(a): return hashlib.sha256(canon(a).encode()).hexdigest()\n'
        b'def seal(a): return dict(a,sha256=digest(a))\n'
        b"def unseal(a): need(type(a) is dict and a.get('sha256')==digest({k:v for k,v in a.items() if k!='sha256'}),'invalid digest')\n"
        b'def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()\n'
        b'def read(p):\n'
        b'    def unique(xs):\n'
        b'        d={}\n'
        b'        for k,v in xs:\n'
        b"            need(k not in d,'duplicate JSON key');d[k]=v\n"
        b'        return d\n'
        b"    def reject(x): raise Invalid('nonfinite JSON')\n"
        b'    return json.loads(Path(p).read_text(),object_pairs_hook=unique,parse_constant=reject)\n'
        b'def atomic(p,a):\n'
        b'    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    if p.exists(): need(read(p)==a,'immutable collision');return\n"
        b"    fd,tmp=tempfile.mkstemp(dir=p.parent,prefix='.eternal-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'w',encoding='utf8') as f:\n"
        b"            f.write(canon(a)+'\\n');f.flush();os.fsync(f.fileno())\n"
        b'        os.link(tmp,p)\n'
        b'        d=os.open(p.parent,os.O_RDONLY)\n'
        b'        try:os.fsync(d)\n'
        b'        finally:os.close(d)\n'
        b'    finally:os.unlink(tmp)\n'
        b'\n'
        b'@contextmanager\n'
        b'def lock(root):\n'
        b'    root=Path(root);root.mkdir(parents=True,exist_ok=True)\n'
        b"    with (root/'writer.lock').open('a+b') as f:\n"
        b'        try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)\n'
        b"        except BlockingIOError:raise Invalid('another research writer is active')\n"
        b'        try:yield f.fileno()\n'
        b'        finally:fcntl.flock(f,fcntl.LOCK_UN)\n'
        b'\n'
        b'def pins(stack):\n'
        b'    return {name:sha(Path(stack)/name) for name in [*NATIVE.values(),CIV]}\n'
        b'\n'
        b'def load_civ(stack):\n'
        b"    p=Path(stack)/CIV;name='_eternal_civilization_'+sha(p)[:12]\n"
        b'    spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec)\n'
        b'    sys.modules[name]=m;spec.loader.exec_module(m);return m\n'
        b'\n'
        b'def validate_config(c,stack):\n'
        b"    unseal(c);need(set(c)=={'version','jobs','native_pins','sha256'} and c['version']==VERSION)\n"
        b"    need(c['native_pins']==pins(stack),'native sources changed; use a new lab or explicit native migration outside this scheduler')\n"
        b"    need(type(c['jobs']) is list and all(type(j) is dict and type(j.get('kind')) is str for j in c['jobs']))\n"
        b"    need(len({digest(j) for j in c['jobs']})==len(c['jobs']),'duplicate submitted job')\n"
        b'    return c\n'
        b'\n'
        b'def init(root,stack,jobs):\n'
        b"    c=seal({'version':VERSION,'jobs':jobs,'native_pins':pins(stack)})\n"
        b"    validate_config(c,stack);atomic(Path(root)/'config.json',c);return c\n"
        b'\n'
        b'def signed(n): return (n+1)//2 if n%2 else -(n//2)\n'
        b'\n'
        b'def unpair(n):\n'
        b'    w=(math.isqrt(8*n+1)-1)//2;t=w*(w+1)//2;b=n-t;return w-b,b\n'
        b'\n'
        b'def coefficients(n):\n'
        b'    # Bijection N -> Z^4, hence eventual coverage of every bilinear integer\n'
        b'    # coefficient tuple, not a claim to enumerate every mathematical operation.\n'
        b'    a,n=unpair(n);b,n=unpair(n);c,d=unpair(n)\n'
        b'    return list(map(signed,(a,b,c,d)))\n'
        b'\n'
        b'def ticket(cfg,index):\n'
        b"    span=4+len(cfg['jobs']);r,s=divmod(index,span)\n"
        b'    if s==0:\n'
        b'        terms=[[i,j,0,str(k)] for (i,j),k in zip(((0,0),(0,1),(1,0),(1,1)),coefficients(r)) if k]\n'
        b"        task={'engine':'concept','terms':terms}\n"
        b"    elif s==1:task={'engine':'algorithm','exponent':r+2}\n"
        b"    elif s==2:task={'engine':'hidden','seed':r,'n':24+r%25,'groups':2+r%3,'width':3}\n"
        b'    elif s==3:\n'
        b"        d=r//2+1;x=['v','x'];y=['v','y'];a=['*',['pow',x,d],['+',x,y]]\n"
        b"        b=['+',['pow',x,d+1],['*',['pow',x,d],y]]\n"
        b"        if r%2:b=['+',b,['q','1']]\n"
        b"        task={'engine':'omega','job':{'kind':'identity','left':a,'right':b}}\n"
        b"    else:task={'engine':'omega','job':cfg['jobs'][s-4]}\n"
        b"    return {'index':index,'round':r,'slot':s,'submitted':s>=4,'task':task}\n"
        b'\n'
        b'# The journal records control flow only. The mathematical authority is World.scan.\n'
        b'# Validate a receipt against actual native payloads and the exact scheduled task.\n'
        b'def validate_receipt(t,ids,world):\n'
        b"    need(type(ids) is list and ids==sorted(set(ids)) and ids,'missing result IDs')\n"
        b"    need(all(k in world.good for k in ids),'result is missing or quarantined')\n"
        b"    task=t['task'];e=task['engine'];objs=[world.good[k] for k in ids]\n"
        b"    need(all(a['engine']==e for a in objs),'wrong result engine')\n"
        b"    p=[a['payload'] for a in objs]\n"
        b"    if e=='concept':\n"
        b"        definitions=[a for a in p if a['job']['kind']=='definition']\n"
        b"        need(len(definitions)==1 and definitions[0]['job']['terms']==task['terms'],'wrong concept')\n"
        b"        laws=[a for a in p if a['job']['kind']=='law'];need(len(laws)==3 and {a['job']['law'] for a in laws}=={'associative','commutative','idempotent'})\n"
        b"        need(all(a['job']['definition']==definitions[0]['sha256'] for a in laws))\n"
        b"    elif e=='algorithm':need(len(p)==1 and p[0]['job']['exponent']==task['exponent'],'wrong algorithm')\n"
        b"    elif e=='hidden':\n"
        b"        h=world.reg.module('hidden');j=h.example(task['seed'],task['n'],task['groups'],task['width'])\n"
        b"        need(len(p)==1 and p[0]['job']==j,'wrong spectral problem')\n"
        b"    elif e=='omega':\n"
        b"        need(len(p)==1);j=p[0]['job'];need((j['original'] if j['kind']=='legacy' else j)==task['job'],'wrong Omega claim')\n"
        b"    return [a.get('verdict','COUNTED') for a in p]\n"
        b'\n'
        b'def journals(root,cfg,world=None):\n'
        b"    root=Path(root);prev=cfg['sha256'];events=[];solved={}\n"
        b"    for i,p in enumerate(sorted((root/'journal').glob('*.json'))):\n"
        b"        a=read(p);unseal(a);need(p.name==f'{i:016d}.json','journal gap or invalid filename')\n"
        b"        need(set(a)=={'version','previous','ticket','status','ids','sha256'},'invalid event schema')\n"
        b"        t=ticket(cfg,i);need(a['version']==VERSION and a['previous']==prev and a['ticket']==t,'journal schedule mismatch')\n"
        b"        st=a['status'];ids=a['ids'];need(st in STATUSES)\n"
        b"        if st in ('VERIFIED','SKIPPED_VERIFIED'):\n"
        b"            need(type(ids) is list and ids and ids==sorted(set(ids)),'invalid result IDs')\n"
        b'            if world is not None:validate_receipt(t,ids,world)\n'
        b"            if st=='SKIPPED_VERIFIED':need(t['submitted'] and solved.get(t['slot'])==ids,'skip without prior proof')\n"
        b"            if t['submitted']:solved[t['slot']]=ids\n"
        b"        else:need(ids==[],'unresolved event contains proof references')\n"
        b"        events.append(a);prev=a['sha256']\n"
        b'    return events,solved,prev\n'
        b'\n'
        b'def report(root,cfg,world):\n'
        b'    events,solved,prev=journals(root,cfg,world)\n'
        b"    counts=collections.Counter(a['status'] for a in events)\n"
        b"    lanes=collections.Counter(a['ticket']['task']['engine'] for a in events if a['status']!='SKIPPED_VERIFIED')\n"
        b"    verdicts=collections.Counter(a['payload'].get('verdict','COUNTED') for a in world.good.values())\n"
        b"    span=4+len(cfg['jobs']);return {'version':VERSION,'completed_rounds':len(events)//span,'next_ticket':len(events),'journal_head':prev,'events':dict(counts),'attempts_by_engine':dict(lanes),'verified_objects':len(world.good),'quarantined_objects':world.bad,'verdicts':dict(verdicts),'submitted_jobs':len(cfg['jobs']),'resolved_jobs':len(solved),'pending_jobs':[{'job':digest(j),'next_depth':len(events)//span} for i,j in enumerate(cfg['jobs'],4) if i not in solved],'scope':'native mathematical proofs only; scheduler receipts are not proofs'}\n"
        b'\n'
        b'def work(root,stack,t):\n'
        b'    """Worker: generate a candidate, verify, federate, return bound result IDs."""\n'
        b"    root=Path(root);cfg=validate_config(read(root/'config.json'),stack)\n"
        b"    need(t==ticket(cfg,t['index']));civ=load_civ(stack);task=t['task'];e=task['engine'];path=root/'villages'/e\n"
        b'    with civ.Registry(stack) as reg:\n'
        b"        world=civ.World(root/'civilization',reg);need(not world.bad,'quarantined civilization; inspect before continuing')\n"
        b'        m=reg.module(e);ids=[]\n'
        b"        if e=='concept':\n"
        b"            f=m.Field(path);need(not f.bad,'quarantined concept field');d=f.define(task['terms']);ids=[d]\n"
        b"            for law in ('associative','commutative','idempotent'):ids.append(f.law(d,law))\n"
        b"        elif e=='algorithm':\n"
        b"            f=m.Field(path);need(not f.bad,'quarantined algorithm field');r=m.synthesize(f,task['exponent'],search_limit=64,max_visits=20000);ids=[r['node']['sha256']]\n"
        b"        elif e=='hidden':\n"
        b"            j=m.example(task['seed'],task['n'],task['groups'],task['width']);p=m.discover(j);m.remember(path,j,p,12,20);ids=[p['sha256']]\n"
        b"        elif e=='omega':\n"
        b"            f=m.Field(path,12,reg.stack);need(not f.bad,'quarantined Omega field');j=task['job']\n"
        b'            # Reuse a native checked result if the previous worker was interrupted\n'
        b'            # after publication but before its scheduler receipt was committed.\n'
        b'            for k,a in sorted(f.good.items()):\n'
        b"                q=a['job'];q=q['original'] if q['kind']=='legacy' else q\n"
        b'                if q==j:ids=[k];break\n'
        b'            if not ids:\n'
        b"                n=f.add(j) if j['kind'] in m.NEW_KINDS else m.native_prove(f,j,t['round'])\n"
        b"                if n is None:return {'status':'UNRESOLVED','ids':[]}\n"
        b"                ids=[n['sha256']]\n"
        b'        world.import_field(e,path);refs=sorted(civ.native_id(e,k) for k in ids);validate_receipt(t,refs,world)\n'
        b"        return {'status':'VERIFIED','ids':refs}\n"
        b'\n'
        b'def launch(root,stack,t,seconds,fd):\n'
        b"    cmd=[sys.executable,str(HERE),'--root',str(root),'--stack',str(stack),'_worker',canon(t)]\n"
        b'    p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,pass_fds=(fd,))\n'
        b'    try:out,err=p.communicate(timeout=seconds)\n'
        b'    except subprocess.TimeoutExpired:\n'
        b"        p.kill();p.communicate();return {'status':'TIMEOUT','ids':[]}\n"
        b'    except BaseException:\n'
        b'        p.kill();p.communicate();raise\n'
        b'    if p.returncode:\n'
        b"        print('Worker error at ticket '+str(t['index'])+': '+err[-1200:],file=sys.stderr)\n"
        b"        return {'status':'ERROR','ids':[]}\n"
        b'    try:\n'
        b"        r=json.loads(out);need(r['status'] in ('VERIFIED','UNRESOLVED') and set(r)=={'status','ids'});return r\n"
        b"    except Exception:return {'status':'ERROR','ids':[]}\n"
        b'\n'
        b'def run(root,stack,rounds,seconds,cap,fd,max_tickets=None):\n'
        b"    root=Path(root);cfg=validate_config(read(root/'config.json'),stack);civ=load_civ(stack)\n"
        b'    with civ.Registry(stack) as reg:\n'
        b"        world=civ.World(root/'civilization',reg);need(not world.bad,'quarantined civilization');events,solved,prev=journals(root,cfg,world)\n"
        b"    span=4+len(cfg['jobs']);start=len(events);target=None if rounds is None else (start//span+rounds)*span\n"
        b'    if max_tickets is not None:target=min(start+max_tickets,target) if target is not None else start+max_tickets\n'
        b'    i=start\n'
        b'    while target is None or i<target:\n'
        b'        t=ticket(cfg,i)\n'
        b"        if t['submitted'] and t['slot'] in solved:r={'status':'SKIPPED_VERIFIED','ids':solved[t['slot']]}\n"
        b'        else:\n'
        b'            # Increasing per-attempt time; an optional cap trades away the\n'
        b'            # eventual ability to finish stages exceeding that deadline.\n'
        b"            budget=seconds*(t['round']+1);budget=min(budget,cap) if cap is not None else budget\n"
        b'            r=launch(root,stack,t,budget,fd)\n'
        b"        if r['status']=='VERIFIED' and t['submitted']:solved[t['slot']]=r['ids']\n"
        b"        a=seal({'version':VERSION,'previous':prev,'ticket':t,**r});atomic(root/'journal'/f'{i:016d}.json',a);prev=a['sha256'];i+=1\n"
        b'        print(f"round {t[\'round\']} | {t[\'task\'][\'engine\']} | {r[\'status\']}",file=sys.stderr,flush=True)\n'
        b"    with civ.Registry(stack) as reg:return report(root,cfg,civ.World(root/'civilization',reg))\n"
        b'\n'
        b'def audit(root,stack,snapshot=False):\n'
        b"    cfg=validate_config(read(Path(root)/'config.json'),stack);civ=load_civ(stack)\n"
        b'    with civ.Registry(stack) as reg:\n'
        b"        world=civ.World(Path(root)/'civilization',reg);r=report(root,cfg,world);need(not world.bad,'quarantined records present')\n"
        b'        if snapshot:\n'
        b"            parents=sorted(set(world.generations)-{p for a in world.generations.values() for p in a['parents']})\n"
        b"            r['generation']=world.snapshot('Eternal Research '+str(r['next_ticket']),parents=parents)['sha256']\n"
        b'        return r\n'
        b'\n'
        b'# A proof requiring a term-depth increase and a satisfiable non-refutation job.\n'
        b"CHAIN={'kind':'first-order','clauses':[[[True,'p','a']],[[False,'p','?x'],[True,'p',['f','?x']]],[[False,'p',['f',['f','a']]]]]}\n"
        b"PENDING={'kind':'first-order','clauses':[[[True,'p','a']]]}\n"
        b'\n'
        b'def selftest(stack):\n'
        b'    def exercise(root):\n'
        b"        init(root,stack,[CHAIN,PENDING]);cfg=read(root/'config.json')\n"
        b'        with lock(root) as fd:\n'
        b'            # Force an interrupted round by stopping after three tickets. The\n'
        b'            # next invocation reconstructs position from durable receipts.\n'
        b"            a=run(root,stack,1,15,60,fd,max_tickets=3);need(a['next_ticket']==3)\n"
        b"            b=run(root,stack,3,15,60,fd);need(b['completed_rounds']==3)\n"
        b'            r=audit(root,stack,True);events,solved,_=journals(root,cfg)\n'
        b"            need(r['resolved_jobs']==1 and r['pending_jobs'][0]['job']==digest(PENDING),'docket fairness control failed')\n"
        b"            need(all(r['attempts_by_engine'].get(e,0)>=3 for e in STREAMS))\n"
        b"            attempts=[a['ticket']['round'] for a in events if a['ticket']['submitted'] and a['ticket']['task']['job']==PENDING];need(attempts==[0,1,2]);need(all(a['status']=='UNRESOLVED' for a in events if a['ticket']['submitted'] and a['ticket']['task']['job']==PENDING))\n"
        b"            first=[a for a in events if a['ticket']['submitted'] and a['ticket']['task']['job']==CHAIN];need(first[0]['status']=='UNRESOLVED' and first[1]['status']=='VERIFIED' and first[2]['status']=='SKIPPED_VERIFIED')\n"
        b'            # Re-sealed journal corruption must fail scheduling/ancestry checks.\n'
        b"            path=root/'journal'/'0000000000000001.json';orig=read(path);bad=copy.deepcopy(orig);bad['ticket']['round']=99;bad=seal({k:v for k,v in bad.items() if k!='sha256'});path.write_text(canon(bad))\n"
        b'            rejected=0\n'
        b'            try:journals(root,cfg)\n'
        b'            except Invalid:rejected+=1\n'
        b"            finally:path.write_text(canon(orig)+'\\n')\n"
        b'            # Re-sealed false mathematical receipt: swap actual proof IDs.\n'
        b'            civ=load_civ(stack)\n'
        b'            with civ.Registry(stack) as reg:\n'
        b"                world=civ.World(root/'civilization',reg)\n"
        b"                try:validate_receipt(events[0]['ticket'],events[1]['ids'],world)\n"
        b'                except Invalid:rejected+=1\n'
        b"                else:raise Invalid('wrong proof admitted')\n"
        b'            need(rejected==2)\n'
        b'            # A deliberately tiny deadline isolates a worker, without claiming\n'
        b'            # that the mathematical question is false.\n'
        b"            tiny=launch(root,stack,ticket(cfg,len(events)),0.00001,fd);need(tiny=={'status':'TIMEOUT','ids':[]})\n"
        b"            return {'completed_rounds':r['completed_rounds'],'journal_events':len(events),'verified_objects':r['verified_objects'],'event_statuses':r['events'],'attempts_by_engine':r['attempts_by_engine'],'verdicts':r['verdicts'],'first_order_stages':[a['status'] for a in first],'unresolved_depths':attempts,'resume_after_ticket':a['next_ticket'] if False else 3,'rejected_attacks':rejected,'timeout_isolation':'PASS','snapshot':'PASS','generation':r['generation'],'journal_head':r['journal_head']}\n"
        b"    with tempfile.TemporaryDirectory(prefix='eternal-') as a,tempfile.TemporaryDirectory(prefix='eternal-') as b:\n"
        b"        x=exercise(Path(a));y=exercise(Path(b));need(x==y,'deterministic replay mismatch')\n"
        b"        return {'version':VERSION,'status':'PASS','deterministic_replay':'PASS',**x,'scope':'three finite research rounds per run; not infinite termination or arbitrary theorem discovery'}\n"
        b'\n'
        b'def main(argv=None):\n'
        b"    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',default='eternal_research');p.add_argument('--stack',default=str(HERE.parent));s=p.add_subparsers(dest='command',required=True)\n"
        b"    a=s.add_parser('init');a.add_argument('--jobs',help='JSON array of native Omega jobs');a.add_argument('--demo',action='store_true')\n"
        b"    a=s.add_parser('run');g=a.add_mutually_exclusive_group(required=True);g.add_argument('--rounds',type=int);g.add_argument('--forever',action='store_true');a.add_argument('--seconds',type=float,default=20);a.add_argument('--max-seconds',type=float);a.add_argument('--max-tickets',type=int)\n"
        b"    for name in ('status','audit','snapshot','selftest'):s.add_parser(name)\n"
        b"    a=s.add_parser('_worker',help=argparse.SUPPRESS);a.add_argument('ticket')\n"
        b'    a=p.parse_args(argv);root=Path(a.root).resolve();stack=Path(a.stack).resolve()\n'
        b"    if a.command=='_worker':r=work(root,stack,json.loads(a.ticket))\n"
        b"    elif a.command=='selftest':r=selftest(stack)\n"
        b'    else:\n'
        b'        with lock(root) as fd:\n'
        b"            if a.command=='init':\n"
        b"                need(not(a.demo and a.jobs),'choose demo or jobs');jobs=[CHAIN,PENDING] if a.demo else read(a.jobs) if a.jobs else [];r=init(root,stack,jobs)\n"
        b"            elif a.command=='run':\n"
        b'                need(a.forever or a.rounds>0);need(math.isfinite(a.seconds) and a.seconds>0);need(a.max_seconds is None or math.isfinite(a.max_seconds) and a.max_seconds>0);need(a.max_tickets is None or a.max_tickets>0)\n'
        b'                r=run(root,stack,None if a.forever else a.rounds,a.seconds,a.max_seconds,fd,a.max_tickets)\n'
        b"            else:r=audit(root,stack,a.command=='snapshot')\n"
        b'    print(json.dumps(r,indent=2,sort_keys=True));return 0\n'
        b'\n'
        b"if __name__=='__main__':\n"
        b'    try:raise SystemExit(main())\n'
        b"    except KeyboardInterrupt:print('Interrupted; durable receipts retained. Resume with run.',file=sys.stderr);raise SystemExit(130)\n"
        b"    except (Invalid,ValueError,OSError) as e:print('Eternal Research stopped: '+str(e),file=sys.stderr);raise SystemExit(2)\n"
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow. \xf0\x9f\x8c\xbd\n'
    ),
    # CornfieldLabs_06_Negative_Knowledge.py
    6: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 06 Negative Knowledge | The Memory of Mathematical Failure\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'"""A proof-carrying negative knowledge field for CornfieldLabs.\n'
        b'\n'
        b'Refutations are not failed searches. A verified counterexample excludes exactly\n'
        b'its stated universal claim, not every neighboring conjecture. This engine\n'
        b'retains exact rational and Boolean witnesses, transfers them to related claims\n'
        b'only after direct verification, tracks bounded search coverage, and constructs\n'
        b'explicit obstructions to histogram-only inference and finite-sample reasoning.\n'
        b'\n'
        b'Standalone standard-library core, Python 3.10+. Optional trusted native\n'
        b'Civilization/Omega/Concept engines replay and import their negative knowledge.\n'
        b'No changes to prior modules. No external prover, AI API, network or input eval.\n'
        b'Single writer; local filesystem supporting hard links. Resource limits here\n'
        b'bound particular searches, not the whole process. Use external limits for\n'
        b'untrusted inputs. An exhausted search NEVER becomes a mathematical verdict.\n'
        b'\n'
        b'Examples:\n'
        b'  python CornfieldLabs_06_Negative_Knowledge.py selftest\n'
        b'  python CornfieldLabs_06_Negative_Knowledge.py --field negative demo\n'
        b'  python CornfieldLabs_06_Negative_Knowledge.py --field negative audit\n'
        b'  python CornfieldLabs_06_Negative_Knowledge.py --field negative investigate claim.json --budget 100\n'
        b'  python CornfieldLabs_06_Negative_Knowledge.py --field negative --world lab/civilization sync\n'
        b'  python CornfieldLabs_06_Negative_Knowledge.py --field negative --world lab/civilization audit\n'
        b'\n'
        b'Claim format (variables are exact rational, assumptions are polynomials = 0):\n'
        b'  {"kind":"identity","left":["pow",["v","x"],2],"right":["v","x"],"assumptions":[]}\n'
        b'Boolean implication uses 1-based signed literals, CNF premises, and a single\n'
        b'clause goal: {"kind":"entail","n":2,"premises":[[1]],"goal":[2]}.\n'
        b'Obstruction jobs: {"kind":"finite-grid","points":["0","1","2"]}; or\n'
        b'{"kind":"histogram-entailment","n":1,"left":[[1]],"right":[[-1]]}.\n'
        b'The finite-grid certificate constructs a nonzero polynomial vanishing on the\n'
        b'specified finite samples. It does not refute interpolation with a sound degree\n'
        b'bound. Histogram collision refutes the inference from equal energy histograms\n'
        b'to model-set containment, NOT the Jones hinge implication test on F AND NOT D.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'from collections import Counter\n'
        b'from contextlib import ExitStack\n'
        b'import copy\n'
        b'from fractions import Fraction as Q\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import itertools as it\n'
        b'import json\n'
        b'import math\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import re\n'
        b'import sys\n'
        b'import tempfile\n'
        b'\n'
        b"VERSION='negative-knowledge-1.0'\n"
        b'ROOT=Path(__file__).resolve().parent\n'
        b'MAX_SEARCH=100_000\n'
        b'MAX_BOOL=16\n'
        b'MAX_POINTS=64\n'
        b'MAX_DEGREE=128\n'
        b"HEX=re.compile(r'[a-f0-9]{64}\\Z')\n"
        b"NAME=re.compile(r'[A-Za-z_][A-Za-z0-9_]{0,63}\\Z')\n"
        b'\n'
        b'class Invalid(ValueError): pass\n'
        b'\n'
        b"def need(ok,msg='invalid negative knowledge object'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b"def fields(x,names): need(type(x) is dict and set(x)==set(names.split()),'unexpected fields')\n"
        b"def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(x): return hashlib.sha256(canon(x).encode()).hexdigest()\n'
        b"def seal(x): return {**x,'sha256':digest(x)}\n"
        b"def key(x): need(type(x) is str and HEX.fullmatch(x),'invalid reference');return x\n"
        b'def rational(x):\n'
        b"    need(type(x) in (str,int),'exact rational required');return Q(x)\n"
        b'def rs(x): return str(Q(x))\n'
        b"def q(x): return ['q',rs(x)]\n"
        b"def v(x): return ['v',x]\n"
        b'def read(path):\n'
        b'    def unique(pairs):\n'
        b'        d={}\n'
        b"        for k,val in pairs:need(k not in d,'duplicate JSON key');d[k]=val\n"
        b'        return d\n'
        b"    def reject(x): raise Invalid('nonfinite JSON')\n"
        b'    return json.loads(Path(path).read_text(),object_pairs_hook=unique,parse_constant=reject)\n'
        b'def atomic(path,x):\n'
        b'    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    if path.exists():need(canon(read(path))==canon(x),'immutable conflict');return\n"
        b"    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.negative-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'w') as f:f.write(canon(x)+'\\n');f.flush();os.fsync(f.fileno())\n"
        b'        os.link(tmp,path)\n'
        b'    finally:os.unlink(tmp)\n'
        b'\n'
        b'# Exact polynomial syntax. Degree is checked structurally, not inferred by\n'
        b'# numerical sampling. Producer and checker use the same small exact evaluator;\n'
        b"# the checker never trusts a claimed result or a searcher's stopping condition.\n"
        b'def expression(e):\n'
        b"    need(type(e) is list and len(e)>0 and type(e[0]) is str,'bad expression')\n"
        b'    op=e[0]\n'
        b"    if op=='q':need(len(e)==2);return q(rational(e[1])),set(),0\n"
        b"    if op=='v':need(len(e)==2 and type(e[1]) is str and NAME.fullmatch(e[1]));return e,{e[1]},1\n"
        b"    if op=='pow':\n"
        b'        need(len(e)==3 and type(e[2]) is int and 0<=e[2]<=MAX_DEGREE)\n'
        b"        a,n,d=expression(e[1]);need(d*e[2]<=MAX_DEGREE,'degree budget');return [op,a,e[2]],n,d*e[2]\n"
        b"    need(op in ('+','-','*') and len(e)==3,'unsupported opcode')\n"
        b"    a,n,d=expression(e[1]);b,m,f=expression(e[2]);degree=d+f if op=='*' else max(d,f)\n"
        b"    need(degree<=MAX_DEGREE,'degree budget');return [op,a,b],n|m,degree\n"
        b'\n'
        b'def ev(e,env):\n'
        b'    op=e[0]\n'
        b"    if op=='q':return Q(e[1])\n"
        b"    if op=='v':return env[e[1]]\n"
        b'    a=ev(e[1],env)\n'
        b"    if op=='pow':return a**e[2]\n"
        b'    b=ev(e[2],env)\n'
        b"    if op=='+':return a+b\n"
        b"    if op=='-':return a-b\n"
        b"    if op=='*':return a*b\n"
        b"    raise Invalid('bad opcode')\n"
        b'\n'
        b'def vars_of(j):\n'
        b"    return sorted(set().union(*(expression(e)[1] for e in [j['left'],j['right'],*j['assumptions']])))\n"
        b'def cnf(n,cs):\n'
        b'    need(type(cs) is list)\n'
        b'    out=[]\n'
        b'    for c in cs:\n'
        b"        need(type(c) is list and all(type(l) is int and 0<abs(l)<=n for l in c),'bad literal')\n"
        b'        out.append(sorted(set(c)))\n'
        b'    return sorted(out)\n'
        b"def ncheck(n):need(type(n) is int and 0<=n<=MAX_BOOL,'Boolean size outside supported scope');return n\n"
        b'def normalize(j):\n'
        b"    need(type(j) is dict and type(j.get('kind')) is str);k=j['kind']\n"
        b"    if k=='identity':\n"
        b"        fields(j,'kind left right assumptions');need(type(j['assumptions']) is list)\n"
        b"        a=expression(j['left'])[0];b=expression(j['right'])[0];c=sorted([expression(x)[0] for x in j['assumptions']],key=canon)\n"
        b"        return {'kind':k,'left':a,'right':b,'assumptions':c}\n"
        b"    if k=='entail':\n"
        b"        fields(j,'kind n premises goal');n=ncheck(j['n']);return {'kind':k,'n':n,'premises':cnf(n,j['premises']),'goal':cnf(n,[j['goal']])[0]}\n"
        b"    if k=='finite-grid':\n"
        b"        fields(j,'kind points');need(type(j['points']) is list and len(j['points'])<=MAX_POINTS)\n"
        b"        return {'kind':k,'points':list(map(rs,sorted(set(map(rational,j['points'])))))}\n"
        b"    if k=='histogram-entailment':\n"
        b"        fields(j,'kind n left right');n=ncheck(j['n']);a=cnf(n,j['left']);b=cnf(n,j['right']);need(len(a)==len(b),'equal clause count required')\n"
        b"        return {'kind':k,'n':n,'left':a,'right':b}\n"
        b"    raise Invalid('unsupported claim kind')\n"
        b'\n'
        b'def clause(c,m): return any(m[abs(l)-1]==int(l>0) for l in c)\n'
        b'def energy(cs,m):return sum(not clause(c,m) for c in cs)\n'
        b"def model(m,n):need(type(m) is list and len(m)==n and all(type(a) is int and a in (0,1) for a in m),'bad model');return m\n"
        b'\n'
        b'def witness(j,w):\n'
        b'    """Return exact evidence or None; nothing inferred from absence of a witness."""\n'
        b"    if j['kind']=='identity':\n"
        b"        need(type(w) is dict and set(w)==set(vars_of(j)),'incorrect variables')\n"
        b"        env={k:rational(x) for k,x in w.items()};a,b=ev(j['left'],env),ev(j['right'],env)\n"
        b"        assumptions=[ev(e,env) for e in j['assumptions']]\n"
        b'        if a==b or any(assumptions):return None\n'
        b"        return {'witness':{k:rs(x) for k,x in sorted(env.items())},'left':rs(a),'right':rs(b),'assumption_values':list(map(rs,assumptions))}\n"
        b"    if j['kind']=='entail':\n"
        b"        m=model(w,j['n']);a=energy(j['premises'],m);b=clause(j['goal'],m)\n"
        b'        if a or b:return None\n'
        b"        return {'witness':m,'premise_violations':0,'goal_value':False}\n"
        b"    raise Invalid('not a witness claim')\n"
        b'\n'
        b'def histogram(cs,n):\n'
        b'    h=[0]*(len(cs)+1)\n'
        b'    for x in it.product((0,1),repeat=n):h[energy(cs,x)]+=1\n'
        b'    return h\n'
        b'\n'
        b'def obstruction(j):\n'
        b"    if j['kind']=='finite-grid':\n"
        b'        p=q(1)\n'
        b"        for a in j['points']:p=['*',p,['-',v('x'),q(a)]]\n"
        b"        x=(max(map(Q,j['points']))+1) if j['points'] else Q(0)\n"
        b"        values=[ev(p,{'x':Q(a)}) for a in j['points']];w=ev(p,{'x':x});need(not any(values) and w!=0)\n"
        b"        return {'polynomial':p,'degree':len(j['points']),'sample_values':list(map(rs,values)),'witness':rs(x),'witness_value':rs(w),'rule':'finite observations alone do not establish an unbounded-degree identity'}\n"
        b"    if j['kind']=='histogram-entailment':\n"
        b"        a,b=histogram(j['left'],j['n']),histogram(j['right'],j['n']);need(a==b,'histograms differ')\n"
        b"        for x in it.product((0,1),repeat=j['n']):\n"
        b"            if energy(j['left'],x)==0 and energy(j['right'],x)>0:\n"
        b"                return {'histogram':a,'witness':list(x),'left_energy':0,'right_energy':energy(j['right'],x),'rule':'equal defect spectra do not imply logical entailment'}\n"
        b"        raise Invalid('no separating assignment')\n"
        b"    raise Invalid('not an obstruction')\n"
        b'\n'
        b'# Finite deterministic search coverage. The index sequence is fixed by the\n'
        b'# explicit grid; a checkpoint is not allowed to skip unexamined assignments.\n'
        b'def domain(j,grid):\n'
        b"    if j['kind']=='identity':\n"
        b"        need(type(grid) is list and 1<=len(grid)<=MAX_POINTS,'invalid grid')\n"
        b"        vals=list(map(rs,map(rational,grid)));need(len(set(vals))==len(vals),'repeated grid coordinates');return vals,vars_of(j)\n"
        b"    need(j['kind']=='entail' and grid==[0,1]);return [0,1],list(range(j['n']))\n"
        b'def point(j,grid,index):\n'
        b'    vals,names=domain(j,grid);need(type(index) is int and 0<=index<len(vals)**len(names));digits=[]\n'
        b'    for _ in names:index,k=divmod(index,len(vals));digits.append(vals[k])\n'
        b"    return dict(zip(names,digits)) if j['kind']=='identity' else digits\n"
        b'\n'
        b'def prefix(j,grid,start,stop):\n'
        b'    vals,names=domain(j,grid);total=len(vals)**len(names)\n'
        b"    need(type(start) is type(stop) is int and 0<=start<=stop<=total and stop-start<=MAX_SEARCH,'invalid search interval')\n"
        b'    for i in range(start,stop):\n'
        b'        e=witness(j,point(j,grid,i))\n'
        b'        if e is not None:return i,e,total\n'
        b'    return stop,None,total\n'
        b'\n'
        b'def adapted(source,target):\n'
        b'    """A source witness is just a proposal. Target semantics decide validity."""\n'
        b"    if source['status']!='REFUTED' or source['job']['kind']!=target['kind']:return None\n"
        b"    w=source['evidence'].get('witness')\n"
        b"    if target['kind']=='identity' and type(w) is dict:\n"
        b"        return {k:w.get(k,'0') for k in vars_of(target)}\n"
        b"    if target['kind']=='entail' and type(w) is list:\n"
        b"        return (w+[0]*target['n'])[:target['n']]\n"
        b'    return None\n'
        b'\n'
        b'class Native:\n'
        b'    """Read-only reference to a replayed Engine 04 world; no native code changes."""\n'
        b'    def __init__(self,stack,world,ctx):\n'
        b'        self.world=None\n'
        b'        if world is not None:\n'
        b"            stack=Path(stack);p=stack/'CornfieldLabs_04_Mathematical_Civilization.py'\n"
        b"            name='_negative_civilization_'+hashlib.sha256(p.read_bytes()).hexdigest()[:12]\n"
        b'            spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)\n'
        b'            self.civ=m;reg=ctx.enter_context(m.Registry(stack));self.world=m.World(world,reg)\n'
        b'    def extract(self,ref):\n'
        b"        key(ref);need(self.world is not None and ref in self.world.good,'native ancestor missing/quarantined; specify its world')\n"
        b"        a=self.world.good[ref];p=a['payload'];need(p.get('verdict')=='REFUTED','not a native refutation');j=p['job'];e=p['evidence']\n"
        b"        if a['engine']=='omega' and j['kind']=='identity':\n"
        b"            m=self.world.reg.module('omega');parents=self.world.reg.native_parents('omega',self.world.good)\n"
        b"            left=m.expand(m.expr(j['left']),parents);right=m.expand(m.expr(j['right']),parents)\n"
        b"        elif a['engine']=='concept' and j['kind']=='law':\n"
        b"            m=self.world.reg.module('concept');parents=self.world.reg.native_parents('concept',self.world.good)\n"
        b"            body=m.body_of(parents,j['definition']);left,right=m.equations(body,j['law'],j['neutral'])[e['equation']]\n"
        b"        else:raise Invalid('native refutation type not imported by this adapter')\n"
        b"        job=normalize({'kind':'identity','left':left,'right':right,'assumptions':[]});w={k:e['witness'][k] for k in vars_of(job)};evd=witness(job,w);need(evd is not None,'native witness did not transfer');return job,evd\n"
        b'\n'
        b'# Every record has exact dependency references. Status is derived by replay.\n'
        b'def check(a,good,native):\n'
        b"    fields(a,'version job status evidence dependencies provenance sha256');need(a['version']==VERSION)\n"
        b"    need(a['sha256']==digest({k:x for k,x in a.items() if k!='sha256'}),'bad digest')\n"
        b"    j=normalize(a['job']);need(canon(j)==canon(a['job']),'noncanonical job')\n"
        b"    p=a['provenance'];need(type(p) is dict);typ=p.get('kind');d=[];e=a['evidence'];st=a['status']\n"
        b"    if typ=='witness':\n"
        b"        fields(p,'kind');need(st=='REFUTED');expected=witness(j,e['witness']);need(expected is not None and canon(expected)==canon(e),'false counterexample')\n"
        b"    elif typ=='transfer':\n"
        b"        fields(p,'kind source');s=key(p['source']);d=[s];need(s in good and st=='REFUTED','missing witness parent');w=adapted(good[s],j);need(w is not None);expected=witness(j,w);need(expected is not None and canon(expected)==canon(e),'invalid witness transfer')\n"
        b"    elif typ=='native':\n"
        b"        fields(p,'kind source');source=key(p['source']);need(st=='REFUTED');nj,ne=native.extract(source);need(canon(nj)==canon(j) and canon(ne)==canon(e),'native evidence mismatch')\n"
        b"    elif typ=='obstruction':\n"
        b"        fields(p,'kind');need(st=='OBSTRUCTION' and canon(e)==canon(obstruction(j)),'false obstruction')\n"
        b"    elif typ=='search':\n"
        b"        fields(p,'kind grid start stop previous');start,stop=p['start'],p['stop'];grid=p['grid'];vals,names=domain(j,grid);need(grid==vals,'noncanonical grid')\n"
        b"        if p['previous'] is None:need(start==0,'missing search prefix')\n"
        b'        else:\n'
        b"            s=key(p['previous']);d=[s];need(s in good,'missing search prefix');prev=good[s];pp=prev['provenance'];need(prev['status']=='NO_WITNESS_IN_PREFIX' and canon(prev['job'])==canon(j) and pp['kind']=='search' and pp['grid']==grid and pp['stop']==start,'invalid checkpoint')\n"
        b'        i,evd,total=prefix(j,grid,start,stop)\n'
        b'        if evd is None:\n'
        b"            need(st=='NO_WITNESS_IN_PREFIX' and canon(e)==canon({'checked_prefix':stop,'grid_size':total,'mathematical_verdict':'UNRESOLVED'}),'search observation promoted or forged')\n"
        b"        else:need(st=='REFUTED' and i==stop-1 and canon(e)==canon(evd),'wrong search witness or interval')\n"
        b"    else:raise Invalid('unknown provenance')\n"
        b"    need(a['dependencies']==d,'incorrect dependencies');return True\n"
        b'\n'
        b'class Field:\n'
        b'    def __init__(self,root,native):\n'
        b"        self.root=Path(root);self.nodes=self.root/'nodes';self.nodes.mkdir(parents=True,exist_ok=True);self.native=native;self.scan()\n"
        b'    def scan(self):\n'
        b'        self.good={};self.bad={};raw={}\n'
        b'        if self.native.world:self.native.world.scan()\n'
        b"        for f in sorted(self.nodes.glob('*.json')):\n"
        b'            try:\n'
        b"                a=read(f);need(a['sha256']==f.stem);key(f.stem);need(type(a['dependencies']) is list);[key(x) for x in a['dependencies']];raw[f.stem]=a\n"
        b'            except Exception as exc:self.bad[f.stem]=str(exc)\n'
        b'        self.raw=dict(raw)\n'
        b'        while raw:\n'
        b'            progress=False\n'
        b'            for k,a in list(raw.items()):\n'
        b"                ds=a['dependencies']\n"
        b"                if any(x in self.bad or x not in self.raw for x in ds):self.bad[k]='missing or quarantined dependency'\n"
        b'                elif not all(x in self.good for x in ds):continue\n'
        b'                else:\n'
        b'                    try:check(a,self.good,self.native);self.good[k]=a\n'
        b'                    except Exception as exc:self.bad[k]=str(exc)\n'
        b'                del raw[k];progress=True\n'
        b"            if not progress:self.bad.update({k:'cyclic dependency' for k in raw});break\n"
        b'        return self\n'
        b'    def put(self,j,st,e,p,ds=()):\n'
        b"        a=seal({'version':VERSION,'job':normalize(j),'status':st,'evidence':e,'provenance':p,'dependencies':list(ds)})\n"
        b"        check(a,self.good,self.native);atomic(self.nodes/(a['sha256']+'.json'),a);self.good[a['sha256']]=a;return a\n"
        b'    def refute(self,j,w):\n'
        b"        j=normalize(j);e=witness(j,w);need(e is not None,'not a counterexample');return self.put(j,'REFUTED',e,{'kind':'witness'})\n"
        b'    def obstruct(self,j):\n'
        b"        j=normalize(j);return self.put(j,'OBSTRUCTION',obstruction(j),{'kind':'obstruction'})\n"
        b'    def investigate(self,j,budget=100,grid=None,reuse=True):\n'
        b"        j=normalize(j);need(j['kind'] in ('identity','entail'));need(type(budget) is int and 1<=budget<=MAX_SEARCH,'bad budget')\n"
        b"        grid=([0,1] if j['kind']=='entail' else ['0','1','-1','2','-2','3','-3']) if grid is None else grid\n"
        b'        grid,names=domain(j,grid);total=len(grid)**len(names);checks=0\n'
        b'        for k,a in sorted(self.good.items()):\n'
        b"            if a['status']=='REFUTED' and a['job']==j:return {'record':a,'route':'exact-cache','new_search_points':0,'reuse_checks':0}\n"
        b'        if reuse:\n'
        b'            for k,a in sorted(self.good.items()):\n'
        b'                w=adapted(a,j)\n'
        b'                if w is None:continue\n'
        b'                checks+=1;e=witness(j,w)\n'
        b'                if e is not None:\n'
        b"                    node=self.put(j,'REFUTED',e,{'kind':'transfer','source':k},[k]);return {'record':node,'route':'verified-witness-transfer','new_search_points':0,'reuse_checks':checks}\n"
        b'        old=None;start=0\n'
        b'        for k,a in sorted(self.good.items()):\n'
        b"            p=a['provenance']\n"
        b"            if a['job']==j and a['status']=='NO_WITNESS_IN_PREFIX' and p['kind']=='search' and p['grid']==grid and p['stop']>start:old=k;start=p['stop']\n"
        b"        if old is not None and start==total:return {'record':self.good[old],'route':'covered-grid','new_search_points':0,'reuse_checks':checks}\n"
        b'        i,e,_=prefix(j,grid,start,min(total,start+budget));stop=i+1 if e is not None else i\n'
        b"        p={'kind':'search','grid':grid,'start':start,'stop':stop,'previous':old}\n"
        b"        a=self.put(j,'REFUTED' if e is not None else 'NO_WITNESS_IN_PREFIX',e if e is not None else {'checked_prefix':stop,'grid_size':total,'mathematical_verdict':'UNRESOLVED'},p,[] if old is None else [old])\n"
        b"        return {'record':a,'route':'resumed-grid' if old else 'new-grid','new_search_points':stop-start,'reuse_checks':checks}\n"
        b'    def sync(self):\n'
        b"        need(self.native.world is not None,'specify --world');self.scan();added=[];skipped=[]\n"
        b'        for k,a in sorted(self.native.world.good.items()):\n'
        b"            if a['payload'].get('verdict')!='REFUTED':continue\n"
        b'            try:j,e=self.native.extract(k)\n'
        b"            except (Invalid,ValueError,KeyError,TypeError) as exc:skipped.append({'source':k,'reason':str(exc)});continue\n"
        b"            added.append(self.put(j,'REFUTED',e,{'kind':'native','source':k})['sha256'])\n"
        b"        return {'imported':sorted(set(added)),'unsupported':skipped,'native_quarantined':self.native.world.bad}\n"
        b'    def report(self):\n'
        b"        return {'version':VERSION,'verified_records':len(self.good),'statuses':dict(Counter(a['status'] for a in self.good.values())),'quarantined':self.bad,'dependency_edges':[[d,k] for k,a in sorted(self.good.items()) for d in a['dependencies']], 'native_edges':[[a['provenance']['source'],k] for k,a in sorted(self.good.items()) if a['provenance']['kind']=='native'],'scope':'absence of witness is not proof; search records are bounded observations'}\n"
        b'\n'
        b'# Native test uses actual Engine 01 and Omega, not a mocked result. No external\n'
        b'# imports at all for standalone core. A bad native parent blocks its descendant.\n'
        b"def identity(a,b,assumptions=()):return {'kind':'identity','left':a,'right':b,'assumptions':list(assumptions)}\n"
        b'def demo(f):\n'
        b"    x=v('x');y=v('y');jobs=[identity(['pow',x,2],x),identity(['pow',x,3],x),identity(['+',x,y],['*',x,y]),identity(x,x)]\n"
        b"    a=f.refute(jobs[0],{'x':'2'});r=[f.investigate(j,budget=2) for j in jobs[1:]]\n"
        b"    o1=f.obstruct({'kind':'finite-grid','points':['-1','0','1','2']});o2=f.obstruct({'kind':'histogram-entailment','n':1,'left':[[1]],'right':[[-1]]})\n"
        b"    return {'seed':a['sha256'],'investigations':r,'obstructions':[o1,o2],'summary':f.report()}\n"
        b'\n'
        b'def selftest(stack,core_only=False):\n'
        b"    with tempfile.TemporaryDirectory(prefix='negative-selftest-') as td,ExitStack() as ctx:\n"
        b"        root=Path(td);native=Native(stack,None,ctx);f=Field(root/'negative',native);x=v('x');y=v('y')\n"
        b"        seed=f.refute(identity(['pow',x,2],x),{'x':'2'});transfers=0\n"
        b'        for p in range(3,35):\n'
        b"            j=identity(['pow',x,p],x);r=f.investigate(j,budget=1);need(r['route']=='verified-witness-transfer' and r['new_search_points']==0);transfers+=1\n"
        b'        # Same source witness must not refute a conditional statement if its\n'
        b'        # assumptions fail at x=2. A true identity also never becomes refuted.\n'
        b"        conditional=identity(['pow',x,2],x,[['-',x,q(1)]])\n"
        b"        r=f.investigate(conditional,budget=7);need(r['record']['status']=='NO_WITNESS_IN_PREFIX');need(r['record']['evidence']['mathematical_verdict']=='UNRESOLVED')\n"
        b"        j=identity(['*',x,y],q(0));g=['0','1','2'];r=f.investigate(j,1,g,reuse=False);need(r['record']['status']=='NO_WITNESS_IN_PREFIX');checkpoint=r['record']['sha256']\n"
        b"        f=Field(root/'negative',native);r=f.investigate(j,4,g,reuse=False);need(r['route']=='resumed-grid' and r['record']['status']=='REFUTED' and r['new_search_points']==4);resumed=r['record']['sha256']\n"
        b"        boolseed=f.refute({'kind':'entail','n':3,'premises':[[1]],'goal':[2]},[1,0,0]);booltrans=f.investigate({'kind':'entail','n':3,'premises':[[1,3]],'goal':[2,3]},1);need(booltrans['route']=='verified-witness-transfer')\n"
        b'        # Many independently generated exact separating examples.\n'
        b'        grid_checks=0\n'
        b'        for k in range(1,21):\n'
        b"            j=normalize({'kind':'finite-grid','points':[str(i) for i in range(-k,k)]});a=f.obstruct(j);need(a['evidence']['degree']==2*k);grid_checks+=1\n"
        b'        collisions=0\n'
        b'        for n in range(1,9):\n'
        b"            j={'kind':'histogram-entailment','n':n,'left':[[1]],'right':[[-1]]};a=f.obstruct(j);need(a['evidence']['histogram']==[2**(n-1)]*2);collisions+=1\n"
        b'        # Reseal mutations: hashes alone never establish validity.\n'
        b'        attacks=0\n'
        b'        for k,a in list(f.good.items()):\n'
        b'            for mode in range(3):\n'
        b"                b=copy.deepcopy(a);b.pop('sha256')\n"
        b"                if mode==0:b['status']='PROVED'\n"
        b"                elif mode==1:b['evidence']['invented']=True\n"
        b"                else:b['dependencies']=['0'*64]\n"
        b'                b=seal(b)\n'
        b'                try:check(b,f.good,native)\n'
        b'                except (Invalid,ValueError,KeyError,TypeError,IndexError):attacks+=1\n'
        b"                else:raise AssertionError('forgery accepted')\n"
        b'        # Cascading checkpoint quarantine and recovery.\n'
        b"        fp=f.nodes/(checkpoint+'.json');raw=fp.read_bytes();fp.unlink();f.scan();need(resumed in f.bad and seed['sha256'] in f.good);fp.write_bytes(raw);f.scan();need(resumed in f.good and not f.bad)\n"
        b"        native_result={'status':'NOT_RUN'}\n"
        b'        if not core_only:\n'
        b"            n=Native(stack,root/'world',ctx);w=n.world;m=w.reg.module('concept');cf=m.Field(root/'concept')\n"
        b'            # x-y is not commutative. Native producer derives the counterexample.\n'
        b"            d=cf.define([[0,1,0,'-1'],[1,0,0,'1']]);law=cf.law(d,'commutative');need(cf.good[law]['verdict']=='REFUTED');w.import_field('concept',root/'concept')\n"
        b"            om=w.reg.module('omega');of=om.Field(root/'omega',12,w.reg.stack);no=of.add({'kind':'identity','left':['pow',v('z'),2],'right':v('z')});need(no['verdict']=='REFUTED');w.import_field('omega',root/'omega')\n"
        b"            nf=Field(root/'native-negative',n);report=nf.sync();need(len(report['imported'])==2 and not report['unsupported']);need(not nf.bad)\n"
        b'            # Remove actual native concept foundation, cascade through world,\n'
        b'            # then through the Negative Knowledge native and transfer links.\n'
        b"            src=n.civ.native_id('concept',law);did=n.civ.native_id('concept',d);cid=next(k for k,a in nf.good.items() if a['provenance']['source']==src)\n"
        b"            a=nf.good[cid];j=a['job'];target=identity(['+',j['left'],q(1)],['+',j['right'],q(1)]);evd=witness(normalize(target),adapted(a,normalize(target)));child=nf.put(target,'REFUTED',evd,{'kind':'transfer','source':cid},[cid])\n"
        b"            path=w.objects/(did+'.json');old=path.read_bytes();path.unlink();nf.scan();need(cid in nf.bad and child['sha256'] in nf.bad and len(nf.good)==1);path.write_bytes(old);nf.scan();need(not nf.bad and len(nf.good)==3)\n"
        b"            native_result={'status':'PASS','imported_refutations':2,'native_cascade_quarantined':2,'native_recovery':True}\n"
        b"        return {'version':VERSION,'status':'PASS','polynomial_witness_transfers':transfers,'boolean_transfer':'PASS','conditional_scope':'PASS','finite_grid_obstructions':grid_checks,'spectral_histogram_obstructions':collisions,'resealed_mutations_rejected':attacks,'checkpoint_restart':'PASS','checkpoint_cascade_and_recovery':'PASS','native':native_result,'records':len(f.good),'scope':'supported exact rational and finite Boolean claims; no universal impossibility oracle'}\n"
        b'\n'
        b'def main(argv=None):\n'
        b"    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('--field',default='negative_knowledge');p.add_argument('--stack',default=str(ROOT));p.add_argument('--world');p.add_argument('--out');s=p.add_subparsers(dest='cmd',required=True)\n"
        b"    for c in ('demo','audit','sync'):s.add_parser(c)\n"
        b"    t=s.add_parser('selftest');t.add_argument('--core-only',action='store_true')\n"
        b"    t=s.add_parser('investigate');t.add_argument('claim');t.add_argument('--budget',type=int,default=100);t.add_argument('--grid');t.add_argument('--no-reuse',action='store_true')\n"
        b"    t=s.add_parser('refute');t.add_argument('claim');t.add_argument('witness')\n"
        b"    t=s.add_parser('obstruct');t.add_argument('claim')\n"
        b"    t=s.add_parser('show');t.add_argument('id')\n"
        b'    a=p.parse_args(argv)\n'
        b'    with ExitStack() as ctx:\n'
        b"        if a.cmd=='selftest':r=selftest(a.stack,a.core_only)\n"
        b'        else:\n'
        b'            n=Native(a.stack,a.world,ctx);f=Field(a.field,n)\n'
        b"            if a.cmd=='demo':r=demo(f)\n"
        b"            elif a.cmd=='audit':r=f.report()\n"
        b"            elif a.cmd=='sync':r=f.sync()\n"
        b"            elif a.cmd=='investigate':r=f.investigate(read(a.claim),a.budget,None if a.grid is None else read(a.grid),not a.no_reuse)\n"
        b"            elif a.cmd=='refute':r=f.refute(read(a.claim),read(a.witness))\n"
        b"            elif a.cmd=='obstruct':r=f.obstruct(read(a.claim))\n"
        b"            elif a.cmd=='show':r=f.good[key(a.id)]\n"
        b'        if a.out:atomic(Path(a.out),r)\n'
        b'        print(json.dumps(r,sort_keys=True,indent=2));return 0\n'
        b'\n'
        b"if __name__=='__main__':raise SystemExit(main())\n"
    ),
    # CornfieldLabs_07_Cross_Domain_Resonance.py
    7: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 07 Cross-Domain Resonance | The Geometry of Mathematical Duality\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow.\n'
        b'"""Exact bridges between binary codes, graph cuts, Boolean parity and Jones hinges.\n'
        b'\n'
        b'For A: GF(2)^n -> GF(2)^m and b in GF(2)^m, let V(x)=wt(Ax+b).\n'
        b'Let C=im A, r=dim C, D=C^perp. The affine weight enumerator obeys\n'
        b' G(z)=sum_x z^V(x)\n'
        b'     =2^(n-m) sum_{w in D} (-1)^(w dot b)(1+z)^(m-wt(w))(1-z)^wt(w).\n'
        b'Proof: the Fourier sum over D is |D| if y+b belongs to C, else zero.\n'
        b'Each image point has 2^(n-r) preimages. Sum the resulting indicator over y,\n'
        b'with weight z^wt(y); independence of the m coordinates gives the product.\n'
        b'This is the signed affine form of the classical binary MacWilliams transform.\n'
        b'No historical priority over this transform, graph duality or Krawtchouk\n'
        b'polynomials is claimed. The new engine is a native CornfieldLabs integration.\n'
        b'\n'
        b'For graph incidence A (each row has the two endpoint bits), C is the cut\n'
        b"space and D is the even-degree edge-subgraph (cycle) space. A graph's\n"
        b'violation histogram becomes a spin partition polynomial, an affine code\n'
        b'weight distribution and an exact Jones stop-loss measure. No hidden basis\n'
        b'is given. The producer learns primal and dual bases, chooses the cheaper\n'
        b'enumeration dimension, and performs exact integer transforms. The verifier\n'
        b'checks both basis ranks and orthogonality independently, then recomputes the\n'
        b'histogram using a different enumeration/transform implementation.\n'
        b'\n'
        b'If D contains w with w dot b=1, the associated parity equations XOR to\n'
        b'0=1; this exact obstruction proves zero models. The reflected Jones measure\n'
        b'B=sum_v H(v) delta_(m+1-v) satisfies S_B(m)=H(0). Comparing equal-size\n'
        b'histograms yields exact signed hinge comparisons, not logical entailment\n'
        b'or graph isomorphism. The optional native route imports only trusted local\n'
        b'Engine 03 and exports its independently checked proof to Engine 04.\n'
        b'\n'
        b'Input forms (zero-based indices for this module):\n'
        b' {"kind":"parity","n":3,"rows":[[0,1],[1,2]],"rhs":[0,1]}\n'
        b' {"kind":"graph","n":3,"edges":[[0,1],[1,2]],"rhs":[0,1]}\n'
        b'Repeated variables in parity rows cancel; graph edges must be simple.\n'
        b'All computations are exact and standard-library only. No neural network,\n'
        b'external prover, internet access, or execution of user-supplied code.\n'
        b'Width is a resource guard, not a proof limit: either rank or corank must fit.\n'
        b'Polynomial coefficient growth, graph size and enumeration remain finite.\n'
        b'\n'
        b'Examples:\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py selftest --native\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py example --out graph.json\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py prove graph.json --out proof.json\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py verify graph.json proof.json\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py reuse graph.json proof.json new.json\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py transport graph.json\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py compare graph.json other.json\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py --field knowledge prove graph.json\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py --field knowledge audit\n'
        b' python CornfieldLabs_07_Cross_Domain_Resonance.py federate small.json world\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse, copy, hashlib, importlib.util, itertools, json, math, os\n'
        b'import random, sys, tempfile\n'
        b'from collections import Counter\n'
        b'from pathlib import Path\n'
        b'\n'
        b"VERSION = 'cross-domain-resonance-1.0'\n"
        b'ROOT = Path(__file__).resolve().parent\n'
        b'MAX_N, MAX_M = 2048, 512\n'
        b'class Invalid(ValueError): pass\n'
        b'class Budget(Exception): pass\n'
        b'\n'
        b"def need(ok, msg='invalid input or evidence'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b'def integer(x, lo=0, hi=None):\n'
        b"    need(type(x) is int and x >= lo and (hi is None or x <= hi),'invalid integer'); return x\n"
        b"def canon(x): return json.dumps(x, sort_keys=True, separators=(',',':'), allow_nan=False)\n"
        b'def digest(x): return hashlib.sha256(canon(x).encode()).hexdigest()\n'
        b"def seal(x): return {**x,'sha256':digest(x)}\n"
        b"def fields(x, keys): need(type(x) is dict and set(x)==set(keys.split()),'unexpected schema')\n"
        b'def read(path):\n'
        b'    def pairs(seq):\n'
        b'        d={}\n'
        b'        for k,v in seq:\n'
        b"            need(k not in d,'duplicate JSON key'); d[k]=v\n"
        b'        return d\n'
        b"    def bad(s): raise Invalid('nonfinite JSON')\n"
        b'    return json.loads(Path(path).read_text(),object_pairs_hook=pairs,parse_constant=bad)\n'
        b'def write(path,x):\n'
        b"    with Path(path).open('x',encoding='utf8') as f: f.write(json.dumps(x,indent=2,sort_keys=True)+'\\n')\n"
        b'def parity(x): return x.bit_count() & 1\n'
        b'def positions(x):\n'
        b'    while x:\n'
        b'        low=x&-x; yield low.bit_length()-1; x^=low\n'
        b'\n'
        b'def normalize(job):\n'
        b"    need(type(job) is dict and job.get('kind') in ('parity','graph'))\n"
        b"    graph=job['kind']=='graph'; key='edges' if graph else 'rows'\n"
        b"    fields(job,f'kind n {key} rhs'); n=integer(job['n'],0,MAX_N)\n"
        b"    rows=job[key]; rhs=job['rhs']; need(type(rows) is list and len(rows)<=MAX_M)\n"
        b'    need(type(rhs) is list and len(rhs)==len(rows)); b=0; masks=[]; seen=set()\n'
        b'    for i,(row,bit) in enumerate(zip(rows,rhs)):\n'
        b'        integer(bit,0,1); b |= bit<<i\n'
        b"        need(type(row) is list,'row must be list'); a=0\n"
        b'        for j in row: a ^= 1<<integer(j,0,n-1)\n'
        b'        if graph:\n'
        b"            need(len(row)==2 and a.bit_count()==2 and a not in seen,'not a simple graph'); seen.add(a)\n"
        b'        masks.append(a)\n'
        b'    return n,masks,b\n'
        b'\n'
        b'def parity_job(n,rows,b):\n'
        b"    return {'kind':'parity','n':n,'rows':[list(positions(a)) for a in rows], 'rhs':[(b>>i)&1 for i in range(len(rows))]}\n"
        b'def transport(job):\n'
        b'    n,rows,b=normalize(job)\n'
        b'    j=parity_job(n,rows,b)\n'
        b"    if job['kind']=='parity':\n"
        b"        need(all(a.bit_count()==2 for a in rows) and len(set(rows))==len(rows),'not a simple graph incidence system')\n"
        b"        j['kind']='graph'; j['edges']=j.pop('rows')\n"
        b'    need(normalize(j)==(n,rows,b)); return j\n'
        b'\n'
        b'def columns(n,rows):\n'
        b'    cols=[0]*n\n'
        b'    for i,a in enumerate(rows):\n'
        b'        for j in positions(a): cols[j] |= 1<<i\n'
        b'    return cols\n'
        b'\n'
        b'def producer_basis(vectors):\n'
        b'    piv={}\n'
        b'    for a in vectors:\n'
        b'        while a:\n'
        b'            k=a.bit_length()-1\n'
        b'            if k in piv: a^=piv[k]\n'
        b'            else: piv[k]=a; break\n'
        b'    return list(piv.values())\n'
        b'\n'
        b'def discover_geometry(n,rows):\n'
        b'    # Relations between rows are tracked through row elimination, independently\n'
        b'    # from the basis of column images. Every dependent row yields a cycle.\n'
        b'    piv={}; dual=[]\n'
        b'    for i,a in enumerate(rows):\n'
        b'        w=1<<i\n'
        b'        while a:\n'
        b'            k=a.bit_length()-1\n'
        b'            if k not in piv: piv[k]=(a,w); break\n'
        b'            v,t=piv[k]; a^=v; w^=t\n'
        b'        if not a: dual.append(w)\n'
        b'    return producer_basis(columns(n,rows)),dual\n'
        b'\n'
        b'def rank_check(rows):\n'
        b'    # Verifier uses least-significant pivots and full elimination by columns.\n'
        b'    a=[x for x in rows if x]; r=0\n'
        b'    while a:\n'
        b'        k=min(x&-x for x in a); p=next(x for x in a if x&k)\n'
        b'        a=[x^p if x&k else x for x in a]; a=[x for x in a if x]; r+=1\n'
        b'    return r\n'
        b'\n'
        b'def verify_geometry(n,rows,c,d):\n'
        b'    m=len(rows); need(type(c) is list and type(d) is list)\n'
        b"    need(all(type(x) is int and 0<x<1<<m for x in c+d),'invalid basis vectors')\n"
        b'    r=rank_check(rows); need(len(c)==r and len(d)==m-r)\n'
        b"    need(rank_check(c)==r and rank_check(d)==m-r,'dependent basis')\n"
        b'    # A^T w=0 certifies D belongs to the true annihilator.\n'
        b'    for w in d:\n'
        b'        a=0\n'
        b'        for i in positions(w): a^=rows[i]\n'
        b"        need(a==0,'false dual vector')\n"
        b"    need(all(parity(u&w)==0 for u in c for w in d),'nonorthogonal bases')\n"
        b'    return r\n'
        b'\n'
        b'def gray_words(basis):\n'
        b'    x=0; yield x\n'
        b'    for i in range(1,1<<len(basis)):\n'
        b'        x ^= basis[(i&-i).bit_length()-1]; yield x\n'
        b'\n'
        b'def recursive_words(basis):\n'
        b'    words=[0]\n'
        b'    for a in basis: words += [x^a for x in words]\n'
        b'    return words\n'
        b'\n'
        b'def signed_counts(basis,b,dual,m,words):\n'
        b'    h=[0]*(m+1)\n'
        b'    for w in words(basis):\n'
        b'        if dual: h[w.bit_count()]+=1-2*parity(w&b)\n'
        b'        else: h[(w^b).bit_count()]+=1\n'
        b'    return h\n'
        b'\n'
        b'def krawtchouk(m,w):\n'
        b'    # Exact three-term recurrence for [z^j](1+z)^(m-w)(1-z)^w.\n'
        b'    k=[1]\n'
        b'    if m: k.append(m-2*w)\n'
        b'    for j in range(1,m):\n'
        b'        q,rem=divmod((m-2*w)*k[j]-(m-j+1)*k[j-1],j+1)\n'
        b"        need(rem==0,'noninteger recurrence'); k.append(q)\n"
        b'    return k\n'
        b'\n'
        b'def binomial_coefficients(m,w):\n'
        b'    # Checker expands both factors by binomial convolution, not recurrence.\n'
        b'    a=[math.comb(m-w,i) for i in range(m-w+1)]\n'
        b'    b=[(-1 if i&1 else 1)*math.comb(w,i) for i in range(w+1)]\n'
        b'    out=[0]*(m+1)\n'
        b'    for i,x in enumerate(a):\n'
        b'        for j,y in enumerate(b): out[i+j]+=x*y\n'
        b'    return out\n'
        b'\n'
        b'def transform(n,m,counts,coeff):\n'
        b'    h=[0]*(m+1)\n'
        b'    for w,a in enumerate(counts):\n'
        b'        if a:\n'
        b'            for v,k in enumerate(coeff(m,w)): h[v]+=a*k\n'
        b'    if n>=m: h=[x<<(n-m) for x in h]\n'
        b'    else:\n'
        b"        den=1<<(m-n); need(all(x%den==0 for x in h),'nonintegral transform'); h=[x//den for x in h]\n"
        b'    return h\n'
        b'\n'
        b'def check_hist(h,n,m):\n'
        b"    need(type(h) is list and len(h)==m+1 and all(type(x) is int and x>=0 for x in h) and sum(h)==1<<n,'invalid histogram')\n"
        b'def hinges(h):\n'
        b'    m=len(h)-1\n'
        b"    # S(a) at all integer knots a=0,...,m+1, with S'' recovering the atoms.\n"
        b'    return [sum(x*max(0,m+1-v-a) for v,x in enumerate(h)) for a in range(m+2)]\n'
        b'\n'
        b'def producer_hist(n,m,c,d,b,route,width):\n'
        b"    basis=c if route=='primal' else d\n"
        b"    if len(basis)>width: raise Budget('chosen code dimension exceeds enumeration budget')\n"
        b"    counts=signed_counts(basis,b,route=='dual',m,gray_words)\n"
        b"    h=[x<<(n-len(c)) for x in counts] if route=='primal' else transform(n,m,counts,krawtchouk)\n"
        b'    check_hist(h,n,m); return counts,h\n'
        b'\n'
        b"def prove(job,width=16,route='auto',geometry=None):\n"
        b'    n,rows,b=normalize(job); m=len(rows); integer(width,0,22)\n'
        b'    c,d=discover_geometry(n,rows) if geometry is None else geometry\n'
        b'    r=verify_geometry(n,rows,c,d)\n'
        b"    if route=='auto': route='primal' if r<=m-r else 'dual'\n"
        b"    need(route in ('primal','dual')); counts,h=producer_hist(n,m,c,d,b,route,width)\n"
        b'    obstruction=next((w for w in d if parity(w&b)),0)\n'
        b"    need((h[0]==0)==bool(obstruction),'obstruction mismatch')\n"
        b"    p=seal({'version':VERSION,'job_sha256':digest(job),'geometry_sha256':digest({'n':n,'rows':rows}),\n"
        b"            'rank':r,'primal_basis':c,'dual_basis':d,'route':route,'signed_or_affine_weights':counts,\n"
        b"            'histogram':h,'hinges':hinges(h),'count':h[0],'xor_obstruction':obstruction,\n"
        b"            'enumerated_codewords':1<<len(c if route=='primal' else d),'assignment_space':1<<n})\n"
        b"    need(verify(job,p,width),'independent verification failed'); return p\n"
        b'\n'
        b'def verify(job,p,width=16):\n'
        b'    try:\n'
        b'        integer(width,0,22); n,rows,b=normalize(job); m=len(rows)\n'
        b"        fields(p,'version job_sha256 geometry_sha256 rank primal_basis dual_basis route signed_or_affine_weights histogram hinges count xor_obstruction enumerated_codewords assignment_space sha256')\n"
        b"        need(p['version']==VERSION and p['job_sha256']==digest(job))\n"
        b"        need(p['geometry_sha256']==digest({'n':n,'rows':rows}))\n"
        b"        need(p['sha256']==digest({k:v for k,v in p.items() if k!='sha256'}),'hash mismatch')\n"
        b"        c,d=p['primal_basis'],p['dual_basis']; r=verify_geometry(n,rows,c,d)\n"
        b"        need(type(p['rank']) is int and p['rank']==r)\n"
        b"        route=p['route']; need(route in ('primal','dual')); basis=c if route=='primal' else d\n"
        b"        if len(basis)>width: raise Budget('verification width exceeded')\n"
        b"        counts=signed_counts(basis,b,route=='dual',m,recursive_words)\n"
        b"        h=[v*(1<<(n-r)) for v in counts] if route=='primal' else transform(n,m,counts,binomial_coefficients)\n"
        b'        check_hist(h,n,m)\n'
        b"        w=integer(p['xor_obstruction'],0,(1<<m)-1)\n"
        b'        if h[0]: need(w==0)\n'
        b'        else:\n'
        b'            a=0\n'
        b'            for i in positions(w): a^=rows[i]\n'
        b"            need(a==0 and parity(w&b)==1,'false contradiction')\n"
        b"        expected={'signed_or_affine_weights':counts,'histogram':h,'hinges':hinges(h),'count':h[0],\n"
        b"                  'enumerated_codewords':1<<len(basis),'assignment_space':1<<n}\n"
        b"        need(all(canon(p[k])==canon(v) for k,v in expected.items()),'recomputed evidence differs')\n"
        b'        return True\n'
        b'    except (Invalid,ValueError,TypeError,KeyError,IndexError,OverflowError,Budget): return False\n'
        b'\n'
        b'def reuse(old,p,new,width=16):\n'
        b"    need(verify(old,p,width),'old proof rejected'); n,a,_=normalize(old); n2,a2,_=normalize(new)\n"
        b"    need((n,a)==(n2,a2),'geometry changed; rediscover basis')\n"
        b"    return prove(new,width,geometry=(p['primal_basis'],p['dual_basis']))\n"
        b'\n'
        b'def direct_hist(job):\n'
        b"    n,rows,b=normalize(job); need(n<=18,'direct control width'); h=[0]*(len(rows)+1)\n"
        b'    for x in range(1<<n): h[sum(parity(a&x)!=((b>>i)&1) for i,a in enumerate(rows))]+=1\n'
        b'    return h\n'
        b'\n'
        b'def compare(left,right,width=16):\n'
        b"    n,a,_=normalize(left); n2,b,_=normalize(right); need((n,len(a))==(n2,len(b)),'different assignment or energy domains')\n"
        b"    p,q=prove(left,width),prove(right,width); h=[x-y for x,y in zip(p['hinges'],q['hinges'])]\n"
        b"    return {'left':p,'right':q,'signed_hinges':h,'left_dominates':min(h)>=0,'right_dominates':max(h)<=0,\n"
        b"            'equal_histograms':p['histogram']==q['histogram'],'scope':'equal spectra do not imply equivalent formulas or isomorphic graphs'}\n"
        b'\n'
        b'def graph(n,edges,rhs=None):\n'
        b"    return {'kind':'graph','n':n,'edges':[list(e) for e in edges],'rhs':[0]*len(edges) if rhs is None else rhs}\n"
        b'def example():\n'
        b'    # Connected 128-vertex tree plus three chords: rank 127, cycle rank 3.\n'
        b'    return graph(128,[(i,i+1) for i in range(127)]+[(0,3),(30,35),(70,80)])\n'
        b'def degree_profile(j):\n'
        b"    d=[0]*j['n']\n"
        b"    for u,v in j['edges']: d[u]+=1; d[v]+=1\n"
        b'    return sorted(d)\n'
        b'def collision():\n'
        b'    # Search connected graphs on five vertices with four or more edges. No\n'
        b'    # collision pair supplied. Equality of histograms + distinct degrees\n'
        b'    # proves nonisomorphism without relying on a graph-isomorphism heuristic.\n'
        b'    n=5; edges=list(itertools.combinations(range(n),2)); seen={}; tested=0\n'
        b'    for m in range(n-1,len(edges)+1):\n'
        b'        for ee in itertools.combinations(edges,m):\n'
        b'            j=graph(n,ee); _,rows,_=normalize(j)\n'
        b'            if rank_check(rows)!=n-1: continue\n'
        b"            p=prove(j); tested+=1; k=(m,tuple(p['histogram'])); deg=degree_profile(j)\n"
        b'            if k in seen and degree_profile(seen[k])!=deg:\n'
        b"                old=seen[k]; return {'tested':tested,'left_graph':old,'right_graph':j,'left_degrees':degree_profile(old),'right_degrees':deg,'comparison':compare(old,j)}\n"
        b'            seen.setdefault(k,j)\n'
        b"    raise Invalid('no collision in finite search')\n"
        b'\n'
        b'def hidden_job(job):\n'
        b'    n,rows,b=normalize(job)\n'
        b"    return {'n':n,'constraints':[{'kind':'parity','vars':[j+1 for j in positions(a)],'rhs':(b>>i)&1,'weight':1} for i,a in enumerate(rows)]}\n"
        b'def load(name,path):\n'
        b"    spec=importlib.util.spec_from_file_location(name,path); need(spec is not None and spec.loader is not None,'missing native engine')\n"
        b'    mod=importlib.util.module_from_spec(spec); sys.modules[name]=mod; spec.loader.exec_module(mod); return mod\n'
        b'\n'
        b'def native_compare(job,p,hidden):\n'
        b"    j=hidden_job(job); hp=hidden.discover(j); need(hidden.verify(j,hp),'native certificate invalid')\n"
        b"    need(dict(hp['histogram'])=={i:h for i,h in enumerate(p['histogram']) if h},'native disagreement')\n"
        b"    return {'job':j,'proof':hp}\n"
        b'def federate(job,world,stack,width=16):\n'
        b"    civ=load('_resonance_civilization',Path(stack)/'CornfieldLabs_04_Mathematical_Civilization.py')\n"
        b'    p=prove(job,width)\n'
        b'    with civ.Registry(stack) as reg:\n'
        b"        payload=native_compare(job,p,reg.module('hidden'))\n"
        b"        w=civ.World(world,reg); a=civ.wrap('hidden',payload); result=w.stage([a]); w.scan(); need(a['id'] in w.good)\n"
        b"        bridge=w.make_bridge({'kind':'spectral-count','spectrum':a['id']})\n"
        b"        need(bridge['payload']['evidence']['count']==p['count'])\n"
        b"        return {'import':result,'bridge_id':bridge['id'],'count':p['count'],'native_proof_sha256':payload['proof']['sha256'],'resonance_proof_sha256':p['sha256'],'world':w.graph(),\n"
        b"                'scope':'native equivalent parity certificate federated; resonance proof retains separate local identity'}\n"
        b'\n'
        b'def remember(directory,job,p,width):\n'
        b'    need(verify(job,p,width)); root=Path(directory); root.mkdir(parents=True,exist_ok=True)\n'
        b"    record={'job':job,'proof':p}; dest=root/(p['sha256']+'.json')\n"
        b"    if dest.exists(): need(canon(read(dest))==canon(record),'memory collision'); return\n"
        b'    # Atomic single-record publication on a local filesystem.\n'
        b"    fd,tmp=tempfile.mkstemp(dir=root,prefix='.resonance-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'w',encoding='utf8') as f: f.write(canon(record)+'\\n'); f.flush(); os.fsync(f.fileno())\n"
        b'        try: os.link(tmp,dest)\n'
        b"        except FileExistsError: need(canon(read(dest))==canon(record),'memory collision')\n"
        b'    finally: os.unlink(tmp)\n'
        b'def audit(directory,width):\n'
        b'    valid=[]; bad=[]\n'
        b"    for path in sorted(Path(directory).glob('*.json')):\n"
        b'        try:\n'
        b"            x=read(path); fields(x,'job proof'); need(path.stem==x['proof']['sha256'] and verify(x['job'],x['proof'],width)); valid.append(x)\n"
        b'        except (ValueError,TypeError,KeyError,OSError): bad.append(path.name)\n'
        b'    return valid,bad\n'
        b'\n'
        b'def selftest(native=False,stack=ROOT):\n'
        b'    rng=random.Random(20261204); comparisons=0; graph_transports=0; jobs=[]\n'
        b'    # Both routes, plus direct enumeration, agree including affine frustration,\n'
        b'    # zero columns, repeated rows, isolated vertices and empty systems.\n'
        b'    for i in range(180):\n'
        b'        n=rng.randrange(0,9); m=rng.randrange(0,11); rows=[rng.getrandbits(n) for _ in range(m)]; b=rng.getrandbits(m)\n'
        b"        j=parity_job(n,rows,b); p=prove(j,route='primal'); q=prove(j,route='dual')\n"
        b"        need(p['histogram']==q['histogram']==direct_hist(j),'three-way disagreement'); comparisons+=1\n"
        b'        jobs.append(j)\n'
        b'    for i in range(60):\n'
        b'        n=rng.randrange(1,9); ee=[e for e in itertools.combinations(range(n),2) if rng.random()<.25]; j=graph(n,ee,[rng.randrange(2) for e in ee]); k=transport(j)\n'
        b"        p,q=prove(j),prove(k); need(p['histogram']==q['histogram']==direct_hist(j)); need(normalize(transport(k))==normalize(j)); graph_transports+=1\n"
        b'        jobs.append(j)\n'
        b"    j=example(); p=prove(j); need(p['rank']==127 and len(p['dual_basis'])==3 and p['enumerated_codewords']==8 and p['count']==2)\n"
        b'    # Reuse the same cut/cycle basis after introducing contradictory parity.\n'
        b"    k=copy.deepcopy(j); k['rhs'][-1]=1; q=reuse(j,p,k); need(q['count']==0 and q['xor_obstruction'] and q['dual_basis']==p['dual_basis'])\n"
        b'    # A satisfiable affine change is produced by the boundary of a vertex set.\n'
        b"    n,rows,_=normalize(j); x=rng.getrandbits(n); k2=copy.deepcopy(j); k2['rhs']=[parity(a&x) for a in rows]\n"
        b"    q2=reuse(j,p,k2); need(q2['histogram']==p['histogram'])\n"
        b'    # Check the independently derived dual transform at noninteger rational z.\n'
        b'    # Polynomial coefficients are already exact; these are additional controls.\n'
        b'    from fractions import Fraction as Q\n'
        b'    evaluations=0\n'
        b'    for z in (Q(-2,3),Q(0),Q(1,2),Q(1),Q(2)):\n'
        b'        for job,proof in ((j,p),(k,q),(k2,q2)):\n'
        b'            n,rows,b=normalize(job); m=len(rows)\n'
        b"            lhs=sum(h*z**v for v,h in enumerate(proof['histogram']))\n"
        b"            rhs=Q(2)**(n-m)*sum((1-2*parity(w&b))*(1+z)**(m-w.bit_count())*(1-z)**w.bit_count() for w in recursive_words(proof['dual_basis']))\n"
        b'            need(lhs==rhs); evaluations+=1\n'
        b"    coll=collision(); need(coll['comparison']['equal_histograms'] and coll['left_degrees']!=coll['right_degrees'])\n"
        b'    attacks=0\n'
        b'    def reject(base,job,key,value):\n'
        b'        nonlocal attacks\n'
        b"        bad=copy.deepcopy(base); bad[key]=value; bad=seal({k:v for k,v in bad.items() if k!='sha256'}); need(not verify(job,bad),'accepted forgery: '+key); attacks+=1\n"
        b"    reject(p,j,'rank',126); reject(p,j,'primal_basis',p['primal_basis'][:-1]); reject(p,j,'dual_basis',[1,2,4]); reject(p,j,'route','primal'); reject(p,j,'job_sha256','0'*64); reject(p,j,'geometry_sha256','0'*64); reject(p,j,'count',3); reject(p,j,'xor_obstruction',1); reject(q,k,'xor_obstruction',0); reject(p,j,'enumerated_codewords',7); reject(p,j,'assignment_space',1<<127)\n"
        b'    for _ in range(60):\n'
        b"        field=rng.choice(['histogram','hinges','signed_or_affine_weights']); vals=p[field].copy(); vals[rng.randrange(len(vals))]+=rng.randrange(1,100); reject(p,j,field,vals)\n"
        b"    need(not verify(k,p),'accepted stale affine proof'); attacks+=1\n"
        b'    with tempfile.TemporaryDirectory() as td:\n'
        b'        remember(td,j,p,16); remember(td,k,q,16); good,bad=audit(td,16); need(len(good)==2 and not bad)\n'
        b"        f=Path(td)/(p['sha256']+'.json'); obj=read(f); obj['proof']['count']+=1; f.write_text(canon(obj)); good,bad=audit(td,16); need(len(good)==1 and len(bad)==1)\n"
        b"    native_count=0; federation='NOT_REQUESTED'\n"
        b'    if native:\n'
        b"        h=load('_resonance_hidden',Path(stack)/'CornfieldLabs_03_Hidden_Structure.py')\n"
        b'        for job in jobs[:30]+jobs[180:200]: native_compare(job,prove(job),h); native_count+=1\n'
        b'        with tempfile.TemporaryDirectory() as td:\n'
        b"            out=federate(coll['left_graph'],td,stack); need(out['world']['verified']==2 and out['count']==2); federation='PASS'\n"
        b"    return {'version':VERSION,'status':'PASS','three_way_exact_controls':comparisons,'graph_code_roundtrips':graph_transports,\n"
        b"            'rational_partition_evaluations':evaluations,'large_graph':{'vertices':128,'edges':130,'rank':p['rank'],'cycle_rank':len(p['dual_basis']),'enumerated_dual_codewords':p['enumerated_codewords'],'original_assignments':p['assignment_space'],'zero_energy_count':p['count'],'histogram_bins':len(p['histogram']),'frustrated_count':q['count'],'dual_contradiction_edges':list(positions(q['xor_obstruction'])),'basis_reused_for_two_offsets':True},\n"
        b"            'nonisomorphic_spectral_collision':{'graphs_examined':coll['tested'],'left_degrees':coll['left_degrees'],'right_degrees':coll['right_degrees'],'equal_histograms':True},\n"
        b"            'resealed_or_stale_attacks_rejected':attacks,'persistent_memory_tamper_excluded':'PASS','native_hidden_structure_controls':native_count,'civilization_federation':federation,\n"
        b"            'scope':'classical finite binary duality and exact graph/parity transport; no universal speedup or historical novelty claim'}\n"
        b'\n'
        b'def main(argv=None):\n'
        b"    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('--width',type=int,default=16); ap.add_argument('--field'); ap.add_argument('--stack',type=Path,default=ROOT)\n"
        b"    sub=ap.add_subparsers(dest='cmd',required=True)\n"
        b"    for cmd in ('example','collision','audit','selftest','prove','verify','reuse','transport','compare','federate'):\n"
        b"        s=sub.add_parser(cmd); s.add_argument('--out')\n"
        b"        if cmd=='selftest': s.add_argument('--native',action='store_true')\n"
        b"        if cmd in ('prove','verify','reuse','transport','compare','federate'): s.add_argument('job')\n"
        b"        if cmd in ('verify','reuse'): s.add_argument('proof')\n"
        b"        if cmd=='reuse': s.add_argument('new')\n"
        b"        if cmd=='compare': s.add_argument('other')\n"
        b"        if cmd=='federate': s.add_argument('world')\n"
        b"        if cmd=='prove': s.add_argument('--route',choices=('auto','primal','dual'),default='auto')\n"
        b'    a=ap.parse_args(argv); w=integer(a.width,0,22)\n'
        b'    try:\n'
        b"        if a.cmd=='example': r=example()\n"
        b"        elif a.cmd=='collision': r=collision()\n"
        b"        elif a.cmd=='selftest': r=selftest(a.native,a.stack)\n"
        b"        elif a.cmd=='audit':\n"
        b"            need(a.field,'--field required'); good,bad=audit(a.field,w); r={'verified':[x['proof']['sha256'] for x in good],'quarantined':bad}\n"
        b"        elif a.cmd=='prove':\n"
        b'            j=read(a.job); r=prove(j,w,a.route)\n'
        b'            if a.field: remember(a.field,j,r,w)\n'
        b"        elif a.cmd=='verify':\n"
        b"            ok=verify(read(a.job),read(a.proof),w); print(json.dumps({'verified':ok})); return 0 if ok else 1\n"
        b"        elif a.cmd=='reuse':\n"
        b'            j=read(a.new); r=reuse(read(a.job),read(a.proof),j,w)\n'
        b'            if a.field: remember(a.field,j,r,w)\n'
        b"        elif a.cmd=='transport': r=transport(read(a.job))\n"
        b"        elif a.cmd=='compare': r=compare(read(a.job),read(a.other),w)\n"
        b"        elif a.cmd=='federate': r=federate(read(a.job),a.world,a.stack,w)\n"
        b'        if a.out: write(a.out,r)\n'
        b'        print(json.dumps(r,indent=2,sort_keys=True)); return 0\n'
        b"    except Budget as e: print(json.dumps({'status':'UNRESOLVED','reason':str(e)})); return 2\n"
        b"    except (Invalid,ValueError,TypeError,KeyError,OSError) as e: print(json.dumps({'status':'REJECTED','reason':str(e)})); return 1\n"
        b"if __name__=='__main__': raise SystemExit(main())\n"
    ),
    # CornfieldLabs_08_Mathematical_Regeneration.py
    8: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 08 Mathematical Regeneration | The Self-Healing Field\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'"""Exact recovery and predictive integrity for the CornfieldLabs civilization.\n'
        b'\n'
        b'Requires the original Engine 04, its native engines 01-03 and Omega Genesis.\n'
        b'Engine 07 certificates federated through Engine 04 are also recoverable in their\n'
        b'native Hidden Structure representation. Other local stores are not modified.\n'
        b'Standard library; no external theorem prover, network, or LLM.\n'
        b'\n'
        b'Research lineage (adaptations, not literal implementations):\n'
        b'* Field Bound Documents (Jones, 27 April 2026), pp. 1-3: recoverable field\n'
        b'  projection A = D + R(phi*), metric recovery. Here static JSON carriers hold\n'
        b'  redundant quantized amplitude coordinates of exact proof bytes. This is an\n'
        b'  explicit digital erasure code, not semantic recovery from arbitrary PDFs.\n'
        b'* THE AXIS (Jones, 20 June 2026), pp. 6-9: expectation, absence pressure,\n'
        b'  uncertainty, failed futures, attention. Here a pinned healthy generation\n'
        b'  defines the expected field. Missing or invalid proofs generate attention.\n'
        b'  The pressure is diagnostic, not a mathematical truth criterion.\n'
        b'\n'
        b'Mathematics: split canonical record bytes into equal padded halves A,B; store\n'
        b'A,B,A XOR B separately. Any two authenticated shards recover A and B. For byte\n'
        b'b, render amplitude 2*b-255. Nearest-grid decoding recovers b when absolute\n'
        b'amplitude error is <1 (normalized error <1/255). Every shard and reconstructed\n'
        b'record must match an externally pinned manifest. Then all native proofs and\n'
        b'all generation relationships are replayed before a replacement is published.\n'
        b'The erasure code is not authentication by itself. Keep the manifest digest\n'
        b'outside this archive. No claim of protection against an adversary who changes\n'
        b'both the archive and the trusted digest. Loss of two shards may be unrecoverable.\n'
        b'For supported deterministic Hidden Structure and bridge recipes, re-derive\n'
        b'from the recorded job; a new proof must match the ORIGINAL immutable identity.\n'
        b'No silently changing a statement or redirecting descendants to another proof.\n'
        b'\n'
        b'Usage (place beside original engine files):\n'
        b'  python CornfieldLabs_08_Mathematical_Regeneration.py selftest\n'
        b'  python CornfieldLabs_08_Mathematical_Regeneration.py --world civilization --archive seed checkpoint\n'
        b'  # Save printed anchor separately; use it for all subsequent operations.\n'
        b'  python CornfieldLabs_08_Mathematical_Regeneration.py --world civilization --archive seed inspect ANCHOR\n'
        b'  python CornfieldLabs_08_Mathematical_Regeneration.py --world civilization --archive seed repair ANCHOR --apply\n'
        b'  python CornfieldLabs_08_Mathematical_Regeneration.py --world civilization --archive seed watch ANCHOR --rounds 5\n'
        b'\n'
        b'Repair defaults to dry run. Watch is diagnostic only. Explicit --apply repairs\n'
        b'native object/generation files, preserves damaged originals in archive/evidence,\n'
        b'and creates replay receipts. Atomic per-file publication, NOT a distributed or\n'
        b'whole-world transaction. Interrupted recovery is repeatable. Use one writer,\n'
        b'trusted local source, independent backups, and external resource limits. If a\n'
        b'native verifier changes or a proof genuinely fails, it remains quarantined.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'import base64\n'
        b'import copy\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import json\n'
        b'import math\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import random\n'
        b'import sys\n'
        b'import tempfile\n'
        b'import time\n'
        b'from collections import Counter, defaultdict\n'
        b'from fractions import Fraction as Q\n'
        b'\n'
        b"VERSION = 'mathematical-regeneration-1.0'\n"
        b'ROOT = Path(__file__).resolve().parent\n'
        b'MAX_BYTES = 16_000_000\n'
        b'class Invalid(ValueError): pass\n'
        b'\n'
        b"def need(ok, msg='invalid regeneration object'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b'\n'
        b"def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b"def encode(x): return canon(x).encode('utf8')\n"
        b'def sha(b): return hashlib.sha256(b).hexdigest()\n'
        b'def digest(x): return sha(encode(x))\n'
        b'def seal(x): return dict(x,sha256=digest(x))\n'
        b'def key(s):\n'
        b"    need(type(s) is str and len(s)==64 and all(c in '0123456789abcdef' for c in s),'bad identifier')\n"
        b'    return s\n'
        b'\n'
        b"def fields(x,s): need(type(x) is dict and set(x)==set(s.split()),'unexpected fields')\n"
        b'def unseal(x):\n'
        b"    need(type(x) is dict and key(x.get('sha256'))==digest({k:v for k,v in x.items() if k!='sha256'}),'checksum mismatch')\n"
        b'\n'
        b'def parse(b):\n'
        b'    def pairs(items):\n'
        b'        d={}\n'
        b"        for k,v in items: need(k not in d,'duplicate JSON key');d[k]=v\n"
        b'        return d\n'
        b"    def bad(x): raise Invalid('nonfinite number')\n"
        b'    return json.loads(b,object_pairs_hook=pairs,parse_constant=bad)\n'
        b'\n'
        b'def read(p): return parse(Path(p).read_bytes())\n'
        b'def put_bytes(p,b,replace=False):\n'
        b'    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    if not replace and p.exists(): need(p.read_bytes()==b,'immutable collision');return\n"
        b"    fd,tmp=tempfile.mkstemp(dir=p.parent,prefix='.regenerate-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'wb') as f: f.write(b);f.flush();os.fsync(f.fileno())\n"
        b'        if replace: os.replace(tmp,p)\n'
        b'        else: os.link(tmp,p)\n'
        b'    finally:\n'
        b'        if os.path.exists(tmp): os.unlink(tmp)\n'
        b'\n'
        b'def put(p,x,replace=False): put_bytes(p,encode(x),replace)\n'
        b'def load_civ(stack):\n'
        b"    p=Path(stack)/'CornfieldLabs_04_Mathematical_Civilization.py'\n"
        b"    name='_regeneration_civilization_'+sha(p.read_bytes())[:16]\n"
        b'    spec=importlib.util.spec_from_file_location(name,p);need(spec and spec.loader)\n'
        b'    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m\n'
        b'\n'
        b'def xor(a,b):\n'
        b"    need(len(a)==len(b),'shard length mismatch');return bytes(x^y for x,y in zip(a,b))\n"
        b'\n'
        b'def split(b):\n'
        b"    need(0<len(b)<=MAX_BYTES,'record size outside scope');n=(len(b)+1)//2\n"
        b"    a=b[:n];c=b[n:].ljust(n,b'\\0');return (a,c,xor(a,c))\n"
        b'\n'
        b'def render(b): return [2*x-255 for x in b]\n'
        b'def extract(v,n):\n'
        b"    need(type(v) is list and len(v)==n,'invalid amplitude size');out=bytearray()\n"
        b'    for x in v:\n'
        b"        need(type(x) in (int,float) and math.isfinite(x) and -256<=x<=256,'invalid amplitude')\n"
        b"        y=round((x+255)/2);need(0<=y<=255 and abs(x-(2*y-255))<1,'ambiguous amplitude');out.append(y)\n"
        b'    return bytes(out)\n'
        b'\n'
        b'def recover(shards,size):\n'
        b"    need(len(shards)>=2,'fewer than two valid carriers')\n"
        b'    if 0 in shards and 1 in shards: a,b=shards[0],shards[1]\n'
        b'    elif 0 in shards: a=shards[0];b=xor(a,shards[2])\n'
        b'    else: b=shards[1];a=xor(b,shards[2])\n'
        b'    return (a+b)[:size]\n'
        b'\n'
        b"def entry_id(e): return e['kind']+':'+e['id']\n"
        b"def live_path(w,e): return (w.objects if e['kind']=='object' else w.epochs)/(e['id']+'.json')\n"
        b"def shard_path(root,e,i): return Path(root)/('carrier-'+str(i))/e['kind']/(e['id']+'.json')\n"
        b'\n'
        b'def recipe(a):\n'
        b"    if a['engine']=='hidden': return {'kind':'hidden','job':a['payload']['job']}\n"
        b"    if a['engine']=='bridge': return {'kind':'bridge','job':a['payload']['job']}\n"
        b'    return None\n'
        b'\n'
        b'def schema_entry(e):\n'
        b"    fields(e,'kind id sha256 size shards dependencies recipe');need(e['kind'] in ('object','generation'));key(e['id']);key(e['sha256'])\n"
        b"    need(type(e['size']) is int and 0<e['size']<=MAX_BYTES)\n"
        b"    need(type(e['shards']) is list and len(e['shards'])==3);[key(k) for k in e['shards']]\n"
        b"    ds=e['dependencies'];need(type(ds) is list and ds==sorted(set(ds)));[key(k) for k in ds]\n"
        b"    if e['recipe'] is not None:\n"
        b"        fields(e['recipe'],'kind job');need(e['kind']=='object' and e['recipe']['kind'] in ('hidden','bridge'))\n"
        b'    return e\n'
        b'\n'
        b'def manifest(root,anchor):\n'
        b"    a=read(Path(root)/'manifest.json');fields(a,'version kind entries fingerprints sha256');unseal(a)\n"
        b"    need(a['sha256']==key(anchor),'manifest does not match trusted anchor');need(a['version']==VERSION and a['kind']=='regeneration-seed')\n"
        b"    need(type(a['entries']) is list);es=[schema_entry(e) for e in a['entries']];ids=[entry_id(e) for e in es]\n"
        b"    need(ids==sorted(set(ids)),'duplicate or unsorted seed entries');return a\n"
        b'\n'
        b'def checkpoint(w,root):\n'
        b"    root=Path(root);w.scan();need(not w.bad and not w.bad_generations and not w.degraded,'checkpoint requires healthy civilization')\n"
        b"    need(not (root/'manifest.json').exists(),'archive already seeded; use a fresh directory')\n"
        b'    entries=[]\n'
        b"    for kind,records in [('object',w.good),('generation',w.generations)]:\n"
        b'        for k,a in sorted(records.items()):\n'
        b'            b=encode(a);shards=split(b)\n'
        b"            e={'kind':kind,'id':k,'sha256':sha(b),'size':len(b),'shards':[sha(s) for s in shards],\n"
        b"               'dependencies':a['dependencies'] if kind=='object' else a['parents'],'recipe':recipe(a) if kind=='object' else None}\n"
        b'            for i,s in enumerate(shards):\n'
        b"                put(shard_path(root,e,i),{'kind':'quantized-field-carrier','record':entry_id(e),'index':i,'amplitudes':render(s)})\n"
        b'            entries.append(e)\n'
        b"    a=seal({'version':VERSION,'kind':'regeneration-seed','entries':sorted(entries,key=entry_id),\n"
        b"            'fingerprints':w.reg.fingerprints({a['engine'] for a in w.good.values()})})\n"
        b"    put(root/'manifest.json',a);return {'anchor':a['sha256'],'objects':len(w.good),'generations':len(w.generations),'carriers':3*len(entries)}\n"
        b'\n'
        b'def carrier(root,e,i):\n'
        b"    a=read(shard_path(root,e,i));fields(a,'kind record index amplitudes')\n"
        b"    need(a['kind']=='quantized-field-carrier' and a['record']==entry_id(e) and type(a['index']) is int and a['index']==i,'wrong carrier')\n"
        b"    b=extract(a['amplitudes'],(e['size']+1)//2);need(sha(b)==e['shards'][i],'carrier digest mismatch');return b\n"
        b'\n'
        b'def candidate(e,b,civ):\n'
        b"    need(len(b)==e['size'] and sha(b)==e['sha256'],'record digest mismatch');a=parse(b);need(encode(a)==b,'not canonical record')\n"
        b"    if e['kind']=='object':\n"
        b"        civ.envelope(a);need(a['id']==e['id'] and a['dependencies']==e['dependencies'],'object identity mismatch')\n"
        b'    else:\n'
        b"        civ.epoch_schema(a);need(a['sha256']==e['id'] and a['parents']==e['dependencies'],'generation identity mismatch')\n"
        b'    return a\n'
        b'\n'
        b'def current(w,e,civ):\n'
        b'    p=live_path(w,e)\n'
        b'    try:\n'
        b'        a=read(p);return candidate(e,encode(a),civ)\n'
        b'    except (OSError,ValueError,TypeError,KeyError,OverflowError): return None\n'
        b'\n'
        b'def candidates(w,root,a,civ):\n'
        b'    recovered={};diagnostics={};recipes=[]\n'
        b"    for e in a['entries']:\n"
        b'        eid=entry_id(e);local=current(w,e,civ);ss={};errors={}\n'
        b'        for i in range(3):\n'
        b'            try:ss[i]=carrier(root,e,i)\n'
        b'            except (OSError,ValueError,TypeError,KeyError,OverflowError) as ex:errors[str(i)]=str(ex)\n'
        b"        if local is not None: recovered[eid]=(local,'live')\n"
        b'        elif len(ss)>=2:\n'
        b"            try:recovered[eid]=(candidate(e,recover(ss,e['size']),civ),'field-recovery')\n"
        b"            except (ValueError,TypeError,KeyError) as ex:errors['reconstruction']=str(ex)\n"
        b"        if eid not in recovered and e['recipe'] is not None:recipes.append(e)\n"
        b"        diagnostics[eid]={'live_identity_matches':local is not None,'valid_carriers':len(ss),'carrier_errors':errors}\n"
        b'    return recovered,diagnostics,recipes\n'
        b'\n'
        b'def replay_objects(w,civ,found):\n'
        b'    # The anchored version wins over a damaged live copy. Non-anchored records\n'
        b'    # are replayed too, but they cannot silently substitute for anchored IDs.\n'
        b'    raw=dict(w.raw);invalid={k:v for k,v in w.bad.items() if k not in raw}\n'
        b'    for e,(a,_) in found.items():\n'
        b"        if e.startswith('object:'):raw[a['id']]=a;invalid.pop(a['id'],None)\n"
        b"    return civ.replay(raw,invalid,lambda x:x['dependencies'],w.reg.verify)\n"
        b'\n'
        b'def regenerate(w,civ,found,recipes):\n'
        b'    # Recipes are only hints. Acceptance requires byte identity AND native replay.\n'
        b'    for _ in range(len(recipes)+1):\n'
        b'        progress=False;good,_=replay_objects(w,civ,found)\n'
        b'        for e in recipes:\n'
        b'            eid=entry_id(e)\n'
        b"            if eid in found or not all(k in good for k in e['dependencies']):continue\n"
        b"            r=e['recipe']\n"
        b'            try:\n'
        b"                if r['kind']=='hidden':\n"
        b"                    h=w.reg.module('hidden');j=r['job'];p=h.discover(j);a=civ.wrap('hidden',{'job':j,'proof':p})\n"
        b'                else:\n'
        b"                    j=r['job'];a=civ.wrap('bridge',{'job':j,'evidence':w.reg.bridge(j,good)})\n"
        b"                a=candidate(e,encode(a),civ);w.reg.verify(a,good);found[eid]=(a,'native-regeneration');progress=True\n"
        b'            except (ValueError,TypeError,KeyError,RuntimeError,ArithmeticError):continue\n'
        b'        if not progress:break\n'
        b'    return found\n'
        b'\n'
        b'def replay_epochs(w,civ,found,good):\n'
        b'    raw=dict(w.generations);invalid=dict(w.bad_generations)\n'
        b'    for eid,(a,_) in found.items():\n'
        b"        if eid.startswith('generation:'):raw[a['sha256']]=a;invalid.pop(a['sha256'],None)\n"
        b'    def verify(a,parents):\n'
        b"        civ.epoch_schema(a);members=set(a['members']);need(members<=good.keys(),'unavailable generation members')\n"
        b"        for k in a['parents']:need(set(parents[k]['members'])<=members,'lost parent history')\n"
        b"        for k in members:need(set(good[k]['dependencies'])<=members,'generation not dependency closed')\n"
        b"    return civ.replay(raw,invalid,lambda a:a['parents'],verify)\n"
        b'\n'
        b'def inspect(w,root,anchor,civ):\n'
        b'    w.scan();a=manifest(root,anchor);found,di,recipes=candidates(w,root,a,civ)\n'
        b'    # THE AXIS-inspired expectation is an explicit checkpoint, not learned truth.\n'
        b'    # A missing expected record has residual 1. Descendant count increases its\n'
        b'    # attention. Low redundancy raises uncertainty, never proof confidence.\n'
        b"    entries=a['entries'];children=defaultdict(set)\n"
        b'    for e in entries:\n'
        b"        for d in e['dependencies']:children[e['kind']+':'+d].add(entry_id(e))\n"
        b'    for e in entries:\n'
        b"        eid=entry_id(e);d=di[eid];verified=(e['id'] in w.good if e['kind']=='object' else e['id'] in w.generations and e['id'] not in w.degraded)\n"
        b'        seen=set();todo=list(children[eid])\n'
        b'        while todo:\n'
        b'            k=todo.pop()\n'
        b'            if k not in seen:seen.add(k);todo.extend(children[k])\n'
        b"        observed=int(verified and d['live_identity_matches']);missing=1-observed\n"
        b"        d.update(expected=1,observed=observed,absence=missing,uncertainty=str(Q(3-d['valid_carriers'],3)),\n"
        b'                 downstream=len(seen),attention=missing*(1+len(seen)),native_replay=bool(verified),\n'
        b"                 recovery_candidate=found[eid][1] if eid in found else ('recipe' if e['recipe'] else None))\n"
        b"    return {'version':VERSION,'anchor':anchor,'expected_records':len(entries),'missing_or_invalid':sum(d['absence'] for d in di.values()),\n"
        b"            'attention_order':sorted(di,key=lambda k:(-di[k]['attention'],k)), 'diagnostics':di,\n"
        b"            'scope':'predictive diagnostic only; proof authority remains native replay'}\n"
        b'\n'
        b'def repair(w,root,anchor,civ,apply=False):\n'
        b'    w.scan();root=Path(root);a=manifest(root,anchor);found,di,recipes=candidates(w,root,a,civ)\n'
        b'    regenerate(w,civ,found,recipes);good,bad=replay_objects(w,civ,found);epochs,eb=replay_epochs(w,civ,found,good)\n'
        b'    actions=[];unresolved={}\n'
        b"    for e in a['entries']:\n"
        b"        eid=entry_id(e);valid=good if e['kind']=='object' else epochs;k=e['id']\n"
        b'        if eid not in found or k not in valid or encode(valid[k])!=encode(found[eid][0]):\n'
        b"            unresolved[eid]=(bad if e['kind']=='object' else eb).get(k,'no exact recoverable record');continue\n"
        b"        if not di[eid]['live_identity_matches']:actions.append((e,found[eid]))\n"
        b'    # Parent order follows replay order. Restore only preflight-verified objects.\n'
        b"    order={('object',k):i for i,k in enumerate(good)};order.update({('generation',k):i for i,k in enumerate(epochs)})\n"
        b"    actions.sort(key=lambda item:(item[0]['kind']!='object',order[(item[0]['kind'],item[0]['id'])]))\n"
        b'    before=inspect(w,root,anchor,civ);replaced=[]\n'
        b'    if apply:\n'
        b'        for e,(obj,route) in actions:\n'
        b'            p=live_path(w,e)\n'
        b'            if p.exists():\n'
        b"                old=p.read_bytes();put_bytes(root/'evidence'/e['kind']/e['id']/(sha(old)+'.bin'),old)\n"
        b'            put_bytes(p,encode(obj),replace=True);replaced.append(entry_id(e))\n'
        b'        w.scan()\n'
        b'        for e,_ in actions:\n'
        b"            k=e['id'];need(k in (w.good if e['kind']=='object' else w.generations) and (e['kind']!='generation' or k not in w.degraded),'post-write native replay failed')\n"
        b'    after=inspect(w,root,anchor,civ) if apply else before\n'
        b"    result={'version':VERSION,'anchor':anchor,'mode':'APPLIED' if apply else 'DRY_RUN','before_absent':before['missing_or_invalid'],\n"
        b"            'after_absent':after['missing_or_invalid'],'planned':[{'record':entry_id(e),'route':r} for e,(_,r) in actions],\n"
        b"            'restored':replaced,'unresolved':unresolved,'native_verified':len(w.good),'native_quarantined':w.bad,\n"
        b"            'scope':'exact identity and native proof replay; no mathematical proof inferred from field similarity'}\n"
        b'    if apply:\n'
        b"        receipt=seal(dict(result,verifier_fingerprints=w.reg.fingerprints({a['engine'] for a in w.good.values()})))\n"
        b"        put(root/'receipts'/(receipt['sha256']+'.json'),receipt);result['receipt']=receipt['sha256']\n"
        b'    return result\n'
        b'\n'
        b'def watch(w,root,anchor,civ,rounds,interval):\n'
        b'    need(type(rounds) is int and rounds>=1 and interval>=0);pressure={};history=[]\n'
        b'    for t in range(rounds):\n'
        b'        r=inspect(w,root,anchor,civ)\n'
        b"        for k,d in r['diagnostics'].items():pressure[k]=Q(3,4)*pressure.get(k,Q(0))+d['absence']\n"
        b"        history.append({'round':t,'missing':r['missing_or_invalid'],'pressure':{k:str(v) for k,v in sorted(pressure.items()) if v},'attention_order':r['attention_order']})\n"
        b'        if t+1<rounds:time.sleep(interval)\n'
        b"    return {'version':VERSION,'anchor':anchor,'history':history,'scope':'absence pressure only; no automatic writes'}\n"
        b'\n'
        b'def reject(fn):\n'
        b'    try:fn()\n'
        b'    except (ValueError,TypeError,KeyError,OSError):return 1\n'
        b"    raise AssertionError('invalid input accepted')\n"
        b'\n'
        b'def selftest(civ,reg):\n'
        b'    rng=random.Random(20261204);roundtrips=0\n'
        b'    for n in range(1,101):\n'
        b'        b=bytes(rng.randrange(256) for _ in range(n));s=split(b)\n'
        b'        for missing in range(3):\n'
        b'            ss={i:extract([x+rng.uniform(-.9,.9) for x in render(v)],len(v)) for i,v in enumerate(s) if i!=missing}\n'
        b"            need(recover(ss,n)==b,'noisy field roundtrip failed');roundtrips+=1\n"
        b"    rejected=reject(lambda:extract([0],1))+reject(lambda:extract([float('nan')],1))\n"
        b"    with tempfile.TemporaryDirectory(prefix='regeneration-test-') as temp:\n"
        b"        p=Path(temp);w=civ.World(p/'world',reg);demo=civ.demo(w);archive=p/'seed';snap=checkpoint(w,archive);anchor=snap['anchor'];a=manifest(archive,anchor)\n"
        b"        e={entry_id(x):x for x in a['entries']};initial=len(w.good);generations=len(w.generations)\n"
        b'        # Lose a concept foundation, a separate Omega foundation, and a generation.\n'
        b"        k=demo['definition'];k2=demo['omega_definition'];g=demo['generation'];lost=['object:'+k,'object:'+k2,'generation:'+g]\n"
        b"        live_path(w,e[lost[0]]).write_bytes(b'{damaged concept');live_path(w,e[lost[1]]).unlink();live_path(w,e[lost[2]]).unlink()\n"
        b'        # Each object loses a different shard; surviving field has bounded noise.\n'
        b'        for i,eid in enumerate(lost):\n'
        b'            ee=e[eid];shard_path(archive,ee,i).unlink()\n'
        b"            j=(i+1)%3;sp=shard_path(archive,ee,j);c=read(sp);c['amplitudes']=[v+rng.uniform(-.8,.8) for v in c['amplitudes']];put(sp,c,True)\n"
        b"        w.scan();bad_before=len(w.bad);independent=len(w.good);obs=inspect(w,archive,anchor,civ);need(obs['missing_or_invalid']>=3)\n"
        b"        pressure=watch(w,archive,anchor,civ,3,0);need(pressure['history'][-1]['pressure'][lost[0]]=='37/16')\n"
        b"        dry=repair(w,archive,anchor,civ);need(len(dry['planned'])==3 and not dry['restored'] and not dry['unresolved']);need(live_path(w,e[lost[0]]).read_bytes()==b'{damaged concept')\n"
        b"        restored=repair(w,archive,anchor,civ,True);need(len(restored['restored'])==3 and restored['after_absent']==0 and len(w.good)==initial and len(w.generations)==generations)\n"
        b"        need(any((archive/'evidence').rglob('*.bin')),'damaged original lost')\n"
        b'        # Total carrier loss on a hidden proof: exact deterministic regeneration.\n'
        b"        h=next(x for x in a['entries'] if x['recipe'] and x['recipe']['kind']=='hidden')\n"
        b'        live_path(w,h).unlink()\n'
        b'        for i in range(3):shard_path(archive,h,i).unlink()\n'
        b"        regen=repair(w,archive,anchor,civ,True);need(regen['after_absent']==0 and regen['planned']==[{'record':entry_id(h),'route':'native-regeneration'}])\n"
        b'        # One remaining carrier cannot restore a non-recipe record.\n'
        b'        target=e[lost[0]];saved=live_path(w,target).read_bytes();live_path(w,target).unlink()\n'
        b'        for i in range(3):\n'
        b'            sp=shard_path(archive,target,i)\n'
        b'            if sp.exists() and i!=2:sp.unlink()\n'
        b"        failed=repair(w,archive,anchor,civ,True);need(entry_id(target) in failed['unresolved'] and not live_path(w,target).exists() and demo['cross_engine_bridge']['id'] not in w.good)\n"
        b'        put_bytes(live_path(w,target),saved);w.scan();need(len(w.good)==initial)\n'
        b'        # A forged amplitude, a wrong anchor, and a resealed manifest must fail.\n'
        b"        ee=e[lost[1]];sp=shard_path(archive,ee,0);c=read(sp);c['amplitudes'][0]=(-253 if round((c['amplitudes'][0]+255)/2)==0 else -255);put(sp,c,True)\n"
        b"        rejected+=reject(lambda:carrier(archive,ee,0));rejected+=reject(lambda:manifest(archive,'0'*64))\n"
        b"        m=copy.deepcopy(a);m['entries'][0]['size']+=1;m.pop('sha256');m=seal(m);put(archive/'manifest.json',m,True)\n"
        b"        rejected+=reject(lambda:manifest(archive,anchor));put(archive/'manifest.json',a,True)\n"
        b'        # Verify native semantics against a well-formed but false resealed bridge.\n'
        b"        b=copy.deepcopy(demo['cross_engine_bridge']['payload']);b['evidence']['value']='0';forged=civ.wrap('bridge',b)\n"
        b'        rejected+=reject(lambda:w.reg.verify(forged,w.good))\n'
        b"        need(civ.World(w.root,reg).graph()==w.graph(),'restart failed')\n"
        b"        return {'version':VERSION,'status':'PASS','native_objects':initial,'native_generations':generations,\n"
        b"                'field_carriers_created':snap['carriers'],'noisy_erasure_roundtrips':roundtrips,'quarantined_before_repair':bad_before,\n"
        b"                'independent_objects_survived':independent,'exact_records_restored':len(restored['restored']),\n"
        b"                'all_expected_records_healthy_after_repair':restored['after_absent']==0,\n"
        b"                'native_regeneration_without_carriers':True,'unrecoverable_loss_remains_quarantined':True,\n"
        b"                'preserved_damaged_bytes':True,'predictive_absence_pressure':'PASS','rejected_invalid_controls':rejected,\n"
        b"                'restart':'PASS','physical_validation':'NOT_PERFORMED','scope':'native federation only; no new proof by approximate field recovery'}\n"
        b'\n'
        b'def main(argv=None):\n'
        b'    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)\n'
        b"    p.add_argument('--stack',type=Path,default=ROOT);p.add_argument('--world',type=Path,default=Path('civilization'));p.add_argument('--archive',type=Path,default=Path('regeneration-seed'));p.add_argument('--out',type=Path)\n"
        b"    sub=p.add_subparsers(dest='cmd',required=True);sub.add_parser('selftest');sub.add_parser('checkpoint')\n"
        b"    for cmd in ('inspect','repair','watch'):\n"
        b"        s=sub.add_parser(cmd);s.add_argument('anchor')\n"
        b"        if cmd=='repair':s.add_argument('--apply',action='store_true')\n"
        b"        if cmd=='watch':s.add_argument('--rounds',type=int,default=3);s.add_argument('--interval',type=float,default=1)\n"
        b'    args=p.parse_args(argv);civ=load_civ(args.stack)\n'
        b'    with civ.Registry(args.stack) as reg:\n'
        b"        if args.cmd=='selftest':r=selftest(civ,reg)\n"
        b'        else:\n'
        b'            w=civ.World(args.world,reg)\n'
        b"            if args.cmd=='checkpoint':r=checkpoint(w,args.archive)\n"
        b"            elif args.cmd=='inspect':r=inspect(w,args.archive,args.anchor,civ)\n"
        b"            elif args.cmd=='repair':r=repair(w,args.archive,args.anchor,civ,args.apply)\n"
        b'            else:r=watch(w,args.archive,args.anchor,civ,args.rounds,args.interval)\n'
        b'    if args.out:put(args.out,r)\n'
        b'    print(json.dumps(r,indent=2,sort_keys=True));return 0\n'
        b'\n'
        b"if __name__=='__main__':raise SystemExit(main())\n"
    ),
    # CornfieldLabs_09_Spectral_Cognition.py
    9: (
        b'#!/usr/bin/env python3\n'
        b'# =============================================================================\n'
        b'# CornfieldLabs 09 | Spectral Cognition | The Symbolic Mind | 1.0\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'# No neural network, training corpus, language-model API or external prover.\n'
        b'# Observe. Hypothesize. Predict. Experiment. Verify. Remember. Revise.\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow. \xf0\x9f\x8c\xbd\n'
        b'# =============================================================================\n'
        b'"""Active symbolic cognition in finite Boolean polynomial hypothesis spaces.\n'
        b'\n'
        b'An observation (x,y) is a linear equation in UNKNOWN polynomial coefficients,\n'
        b'not necessarily a linear function of x. The multilinear ANF basis is indexed by\n'
        b'subset masks a: chi_a(x)=1 iff a is a subset of x. All arithmetic is over GF(2).\n'
        b'For a rank-r consistent observation system with k coefficients, exactly 2**(k-r)\n'
        b'models remain. For a query, its feature row either belongs to the observed row\n'
        b'span (forced prediction) or splits this version space exactly in half. A basis\n'
        b'of feature rows thus identifies a law with k independent experiments, conditional\n'
        b'on the class assumption and accurate observations. Independent queries are\n'
        b'information-optimal in the worst case for this class; no claim is made about\n'
        b'arbitrary learning or the cost of a real experiment.\n'
        b'\n'
        b'THE AXIS (June 20, 2026) motivates expectation, violated futures, uncertainty,\n'
        b'attention and competing hypotheses. Here uncertainty is EXACT version-space\n'
        b'ambiguity, not a calibrated real-world probability. A contradiction yields an\n'
        b'XOR certificate. It does not diagnose whether the sensor, class or environment\n'
        b'changed. Revision preserves historical knowledge instead of overwriting it.\n'
        b'Field Bound Documents and Zero Phi motivate immutable addressed memory; this\n'
        b'module is digital, not a field-embedded physical document or hardware.\n'
        b'\n'
        b'CLI: demo, infer, verify, predict, learn, remember, audit, revise, native,\n'
        b'selftest. Python 3.10+; standard library only. Native integration optionally\n'
        b'loads trusted local CornfieldLabs 07, and 04/03 for federation. No eval/exec of\n'
        b'input expressions. Single writer for the local memory; resource caps are\n'
        b'practical limits, not mathematical restrictions. All claims conditional on\n'
        b'explicit observations and feature class. Unknown predictions stay UNKNOWN.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'from collections import Counter\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import itertools\n'
        b'import json\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import random\n'
        b'import sys\n'
        b'import tempfile\n'
        b'\n'
        b"VERSION = 'spectral-cognition-1.0'\n"
        b'ROOT = Path(__file__).resolve().parent\n'
        b'MAX_N = 24\n'
        b'MAX_FEATURES = 512\n'
        b'MAX_OBS = 2048\n'
        b'MAX_QUERIES = 256\n'
        b'\n'
        b'class Invalid(ValueError): pass\n'
        b'\n'
        b"def need(ok, msg='invalid cognition object'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b'\n'
        b'def integer(x, lo, hi):\n'
        b"    need(type(x) is int and lo <= x <= hi, 'integer outside scope'); return x\n"
        b'\n'
        b'def fields(x, names):\n'
        b"    need(type(x) is dict and set(x)==set(names.split()), 'unexpected fields')\n"
        b'\n'
        b"def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(x): return hashlib.sha256(canon(x).encode()).hexdigest()\n'
        b"def seal(x): return {**x,'sha256':digest(x)}\n"
        b'def unseal(x):\n'
        b"    need(type(x) is dict and x.get('sha256')==digest({k:v for k,v in x.items() if k!='sha256'}),'invalid digest')\n"
        b'def key(x):\n'
        b"    need(type(x) is str and len(x)==64 and all(c in '0123456789abcdef' for c in x),'bad record ID');return x\n"
        b'\n'
        b'def read(p):\n'
        b'    def pairs(xs):\n'
        b'        out={}\n'
        b'        for k,v in xs:\n'
        b"            need(k not in out,'duplicate key');out[k]=v\n"
        b'        return out\n'
        b"    def reject(x):raise Invalid('nonfinite number')\n"
        b'    return json.loads(Path(p).read_text(),object_pairs_hook=pairs,parse_constant=reject)\n'
        b'\n'
        b'def write(p,x):\n'
        b"    with Path(p).open('x',encoding='utf8') as f:f.write(json.dumps(x,sort_keys=True,indent=2)+'\\n')\n"
        b'\n'
        b'def atomic(p,x):\n'
        b'    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    if p.exists():need(canon(read(p))==canon(x),'immutable record collision');return\n"
        b"    fd,t=tempfile.mkstemp(dir=p.parent,prefix='.cognition-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'w',encoding='utf8') as f:f.write(canon(x)+'\\n');f.flush();os.fsync(f.fileno())\n"
        b'        os.link(t,p)\n'
        b'    finally:os.unlink(t)\n'
        b'\n'
        b'def positions(x):\n'
        b'    while x:\n'
        b'        b=x&-x;yield b.bit_length()-1;x^=b\n'
        b'\n'
        b'def feature_masks(n,d):\n'
        b'    integer(n,0,MAX_N);integer(d,0,n)\n'
        b'    a=[]\n'
        b'    for k in range(d+1):\n'
        b'        for c in itertools.combinations(range(n),k):\n'
        b"            a.append(sum(1<<i for i in c));need(len(a)<=MAX_FEATURES,'feature budget exceeded')\n"
        b'    return sorted(a,key=lambda m:(m.bit_count(),m))\n'
        b'\n'
        b'def normalize(j):\n'
        b"    fields(j,'n features observations queries');n=integer(j['n'],0,MAX_N);lim=(1<<n)-1\n"
        b"    a=j['features'];need(type(a) is list and 1<=len(a)<=MAX_FEATURES)\n"
        b"    a=[integer(x,0,lim) for x in a];need(a==sorted(set(a),key=lambda m:(m.bit_count(),m)),'features must be unique and canonical')\n"
        b"    obs=j['observations'];need(type(obs) is list and len(obs)<=MAX_OBS)\n"
        b'    for pair in obs:\n'
        b'        need(type(pair) is list and len(pair)==2);integer(pair[0],0,lim);integer(pair[1],0,1)\n'
        b"    qs=j['queries'];need(type(qs) is list and len(qs)<=MAX_QUERIES)\n"
        b'    for x in qs:integer(x,0,lim)\n'
        b"    need(len(set(qs))==len(qs),'duplicate query')\n"
        b'    return j\n'
        b'\n'
        b'def job(n,features,observations=(),queries=()):\n'
        b"    return normalize({'n':n,'features':sorted(set(features),key=lambda m:(m.bit_count(),m)),\n"
        b"                      'observations':[list(p) for p in observations],'queries':list(queries)})\n"
        b'\n'
        b'def row(a,x):return sum(1<<i for i,m in enumerate(a) if m&x==m)\n'
        b'def eval_law(terms,x):return sum(m&x==m for m in terms)&1\n'
        b'\n'
        b'class Space:\n'
        b'    """Producer: incremental packed elimination with observation ancestry."""\n'
        b'    def __init__(self,k):self.k=k;self.basis={};self.contradiction=0;self.size=0\n'
        b'    def reduce(self,r,b=0,w=0):\n'
        b'        for i in sorted(self.basis,reverse=True):\n'
        b'            if (r>>i)&1:\n'
        b'                rr,bb,ww=self.basis[i];r^=rr;b^=bb;w^=ww\n'
        b'        return r,b,w\n'
        b'    def add(self,r,b):\n'
        b'        w=1<<self.size;self.size+=1;r,b,w=self.reduce(r,b,w)\n'
        b'        if r:self.basis[r.bit_length()-1]=(r,b,w)\n'
        b'        elif b and not self.contradiction:self.contradiction=w\n'
        b'    @property\n'
        b'    def count(self):return 0 if self.contradiction else 1<<(self.k-len(self.basis))\n'
        b'    def particular(self):\n'
        b'        need(not self.contradiction);x=0\n'
        b'        for i,(r,b,_) in sorted(self.basis.items()):\n'
        b'            if ((r&x).bit_count()&1)!=b:x|=1<<i\n'
        b'        return x\n'
        b'    def predict(self,r):\n'
        b"        if self.contradiction:return {'status':'INCONSISTENT','counts':[0,0]}\n"
        b'        rem,b,w=self.reduce(r)\n'
        b"        if rem:return {'status':'UNKNOWN','counts':[self.count//2]*2}\n"
        b'        counts=[0,0];counts[b]=self.count\n'
        b"        return {'status':'FORCED','value':b,'counts':counts,'observation_xor':list(positions(w))}\n"
        b'\n'
        b'def space(j):\n'
        b"    s=Space(len(j['features']))\n"
        b"    for x,b in j['observations']:s.add(row(j['features'],x),b)\n"
        b'    return s\n'
        b'\n'
        b'def rank_matrix(rows,k):\n'
        b'    """Independent checker: ordinary bit lists, pivot columns LEFT to RIGHT.\n'
        b'    Returns rank and RREF; it does not invoke producer Space or packed row().\n'
        b'    """\n'
        b'    a=[list(r) for r in rows];p=0\n'
        b'    for col in range(k):\n'
        b'        i=next((i for i in range(p,len(a)) if a[i][col]),None)\n'
        b'        if i is None:continue\n'
        b'        a[p],a[i]=a[i],a[p]\n'
        b'        for i in range(len(a)):\n'
        b'            if i!=p and a[i][col]:a[i]=[v^w for v,w in zip(a[i],a[p])]\n'
        b'        p+=1\n'
        b'        if p==len(a):break\n'
        b'    return p,a\n'
        b'\n'
        b'def independent_row(a,x):\n'
        b'    # Deliberately different from the bitmask subset test in the producer.\n'
        b'    bits=set(positions(x));return [int(set(positions(m))<=bits) for m in a]\n'
        b'\n'
        b"def matrix(j):return [independent_row(j['features'],x)+[y] for x,y in j['observations']]\n"
        b'\n'
        b'def xor_check(j,ids):\n'
        b"    need(type(ids) is list and all(type(i) is int and 0<=i<len(j['observations']) for i in ids))\n"
        b"    need(ids==sorted(set(ids)),'noncanonical observation ancestry')\n"
        b"    r=[0]*(len(j['features'])+1)\n"
        b'    for i in ids:\n'
        b"        x,y=j['observations'][i];r=[a^b for a,b in zip(r,independent_row(j['features'],x)+[y])]\n"
        b'    return r\n'
        b'\n'
        b'def poly_terms(features,c):return [m for i,m in enumerate(features) if c>>i&1]\n'
        b'\n'
        b'def infer(j):\n'
        b"    j=normalize(j);s=space(j);k=len(j['features']);p=None if s.contradiction else s.particular()\n"
        b"    e={'version':VERSION,'job_sha256':digest(j),'rank':len(s.basis),'model_count':s.count,\n"
        b"       'status':'INCONSISTENT' if s.contradiction else ('IDENTIFIED' if s.count==1 else 'UNDERDETERMINED'),\n"
        b"       'particular_terms':None if p is None else poly_terms(j['features'],p),\n"
        b"       'contradiction':list(positions(s.contradiction)),\n"
        b"       'predictions':[{'x':x,**s.predict(row(j['features'],x))} for x in j['queries']]}\n"
        b"    e=seal(e);need(verify(j,e),'independent verification failed');return e\n"
        b'\n'
        b'def verify(j,p):\n'
        b'    try:\n'
        b"        j=normalize(j);fields(p,'version job_sha256 rank model_count status particular_terms contradiction predictions sha256');unseal(p)\n"
        b"        need(p['version']==VERSION and p['job_sha256']==digest(j));k=len(j['features']);a=matrix(j);r,b=rank_matrix(a,k)\n"
        b'        inconsistent=any(not any(t[:-1]) and t[-1] for t in b);count=0 if inconsistent else 1<<(k-r)\n'
        b"        need(type(p['rank']) is int and p['rank']==r and type(p['model_count']) is int and p['model_count']==count)\n"
        b"        need(p['status']==('INCONSISTENT' if inconsistent else ('IDENTIFIED' if count==1 else 'UNDERDETERMINED')))\n"
        b'        if inconsistent:\n'
        b"            need(p['particular_terms'] is None and xor_check(j,p['contradiction'])==[0]*k+[1])\n"
        b'        else:\n'
        b"            need(p['contradiction']==[]);t=p['particular_terms'];need(type(t) is list and all(type(x) is int and x in j['features'] for x in t))\n"
        b"            need(t==[m for m in j['features'] if m in set(t)],'invalid model terms')\n"
        b"            c=[int(m in set(t)) for m in j['features']]\n"
        b"            need(all((sum(v*w for v,w in zip(q[:-1],c))&1)==q[-1] for q in a),'model violates observations')\n"
        b"        need(type(p['predictions']) is list and len(p['predictions'])==len(j['queries']))\n"
        b"        for x,z in zip(j['queries'],p['predictions']):\n"
        b"            need(type(z) is dict and type(z.get('x')) is int and z['x']==x)\n"
        b"            q=independent_row(j['features'],x)\n"
        b"            if inconsistent:expected={'x':x,'status':'INCONSISTENT','counts':[0,0]}\n"
        b'            else:\n'
        b"                # Reduce the query with the checker's RREF, not the producer.\n"
        b'                rem=q[:];rhs=0\n'
        b'                for v in b[:r]:\n'
        b'                    i=next(i for i,u in enumerate(v[:-1]) if u)\n'
        b'                    if rem[i]:rem=[a^c for a,c in zip(rem,v[:-1])];rhs^=v[-1]\n'
        b"                if any(rem):expected={'x':x,'status':'UNKNOWN','counts':[count//2]*2}\n"
        b'                else:\n'
        b"                    fields(z,'x status counts value observation_xor');need(type(z['value']) is int and z['value']==rhs)\n"
        b"                    need(xor_check(j,z['observation_xor'])==q+[rhs]);cs=[0,0];cs[rhs]=count\n"
        b"                    expected={'x':x,'status':'FORCED','counts':cs,'value':rhs,'observation_xor':z['observation_xor']}\n"
        b"            need(canon(expected)==canon(z),'prediction differs')\n"
        b'        return True\n'
        b'    except (Invalid,ValueError,TypeError,KeyError,IndexError,OverflowError,StopIteration):return False\n'
        b'\n'
        b'# A mathematical experiment is a query of an explicit symbolic oracle or of a\n'
        b'# supplied external observation. This engine never fabricates measured data.\n'
        b'def next_experiment(j,pool=None):\n'
        b'    j=normalize(j);s=space(j)\n'
        b"    if s.contradiction:return {'status':'INCONSISTENT'}\n"
        b"    if s.count==1:return {'status':'IDENTIFIED'}\n"
        b"    pool=j['features'] if pool is None else pool\n"
        b"    seen={x for x,_ in j['observations']}\n"
        b'    candidates=[]\n'
        b'    for x in pool:\n'
        b"        integer(x,0,(1<<j['n'])-1)\n"
        b'        if x in seen:continue\n'
        b"        pred=s.predict(row(j['features'],x))\n"
        b"        if pred['status']=='UNKNOWN':candidates.append(x)\n"
        b"    if not candidates:return {'status':'NO_INFORMATIVE_QUERY_IN_POOL','remaining':s.count}\n"
        b'    # All informative queries halve a uniform affine version space. Prefer\n'
        b'    # fewer active input coordinates, an explicit intervention cost proxy.\n'
        b'    x=min(candidates,key=lambda a:(a.bit_count(),a))\n'
        b"    return {'status':'EXPERIMENT','x':x,'predicted_counts':[s.count//2]*2,'remaining_before':s.count,\n"
        b"            'worst_case_after':s.count//2,'information_bits':1,'input_weight':x.bit_count()}\n"
        b'\n'
        b'def hypotheses(j):\n'
        b'    """Nested degree hypotheses, not probabilities of mathematical truth."""\n'
        b'    j=normalize(j);out=[]\n'
        b"    for d in sorted({m.bit_count() for m in j['features']}):\n"
        b"        sub=job(j['n'],[m for m in j['features'] if m.bit_count()<=d],j['observations'],j['queries'])\n"
        b"        out.append({'max_degree':d,'job':sub,'certificate':infer(sub)})\n"
        b'    return out\n'
        b'\n'
        b'def learn(n,d,terms,queries=(),initial=(),budget=None):\n'
        b"    fs=feature_masks(n,d);need(type(terms) is list and all(type(m) is int and m in fs for m in terms) and len(set(terms))==len(terms),'oracle outside assumed class')\n"
        b"    j=job(n,fs,initial,queries);need(all(eval_law(terms,x)==y for x,y in initial),'initial observations differ from symbolic oracle')\n"
        b'    budget=len(fs) if budget is None else integer(budget,0,MAX_OBS)\n'
        b'    events=[]\n'
        b'    for _ in range(budget):\n'
        b'        e=next_experiment(j)\n'
        b"        if e['status']!='EXPERIMENT':break\n"
        b"        y=eval_law(terms,e['x']);j=job(n,fs,j['observations']+[[e['x'],y]],queries)\n"
        b"        events.append({**e,'observed':y})\n"
        b"    p=infer(j);need(p['status']!='INCONSISTENT')\n"
        b"    if p['status']=='IDENTIFIED':need(set(p['particular_terms'])==set(terms),'learned law differs from explicit oracle')\n"
        b"    return {'job':j,'certificate':p,'experiments':events,'hypotheses':hypotheses(j),\n"
        b"            'oracle_mode':'SYMBOLIC_SIMULATION','input_cube':1<<n,\n"
        b"            'feature_dimension':len(fs),'oracle_evaluations':len(events),'class_assumption':'oracle is in supplied Boolean polynomial class'}\n"
        b'\n'
        b'def assess_revision(old,p,observations):\n'
        b"    need(verify(old,p) and p['status']!='INCONSISTENT','invalid historical model');normalize(job(old['n'],old['features'],observations))\n"
        b'    s=space(old);events=[];pressure=0\n'
        b'    for x,y in observations:\n'
        b"        pred=s.predict(row(old['features'],x));forced=pred['status']=='FORCED'\n"
        b'        # AXIS-inspired absence of a predicted observation. This is a diagnostic\n'
        b'        # attention field, not a proof of physical causality or model drift.\n'
        b"        missing=int(forced and pred['value']!=y);pressure=3*pressure//4+4*missing\n"
        b"        events.append({'x':x,'observed':y,'prior_prediction':pred,'failed_future':missing,'attention_quarters':pressure})\n"
        b"    combined=job(old['n'],old['features'],old['observations']+list(observations),old['queries'])\n"
        b"    cp=infer(combined);fresh=job(old['n'],old['features'],observations,old['queries']);fp=infer(fresh)\n"
        b"    return {'events':events,'combined_job':combined,'combined_certificate':cp,'revision_job':fresh,'revision_certificate':fp,\n"
        b"            'diagnosis':'INCOMPATIBLE_OBSERVATIONS_OR_CLASS' if cp['status']=='INCONSISTENT' else 'COMPATIBLE',\n"
        b"            'historical_certificate_preserved':p['sha256']}\n"
        b'\n'
        b'class Field:\n'
        b'    """Immutable model epochs. Parent invalidation cascades; historical models\n'
        b'    are not invalidated merely by later incompatible observations. A revision\n'
        b'    is conditional on its own new observation set, never an automatic truth.\n'
        b'    """\n'
        b'    def __init__(self,root):self.root=Path(root);self.root.mkdir(parents=True,exist_ok=True);self.scan()\n'
        b'    def validate(self,a,good):\n'
        b"        fields(a,'version job certificate parent revision sha256');unseal(a);need(a['version']==VERSION and verify(a['job'],a['certificate']))\n"
        b"        if a['parent'] is None:need(a['revision'] is None)\n"
        b'        else:\n'
        b"            parent=good[key(a['parent'])];old=parent['job'];new=a['job'];need(old['n']==new['n'] and old['features']==new['features'] and old['queries']==new['queries'])\n"
        b"            expected=assess_revision(old,parent['certificate'],new['observations']);need(canon(a['revision'])==canon(expected),'revision evidence differs')\n"
        b'    def scan(self):\n'
        b'        self.good={};self.bad={};pending={}\n'
        b"        for f in sorted(self.root.glob('*.json')):\n"
        b'            try:\n'
        b"                a=read(f);need(key(f.stem)==a['sha256']);unseal(a);pending[f.stem]=a\n"
        b'            except Exception as exc:self.bad[f.stem]=str(exc)\n'
        b'        while pending:\n'
        b'            progress=False\n'
        b'            for k,a in list(pending.items()):\n'
        b"                parent=a.get('parent')\n"
        b'                if type(parent) is str and parent in pending:continue\n'
        b'                try:self.validate(a,self.good);self.good[k]=a\n'
        b'                except Exception as exc:self.bad[k]=str(exc)\n'
        b'                del pending[k];progress=True\n'
        b"            if not progress:self.bad.update({k:'cyclic ancestry' for k in pending});break\n"
        b'        return self\n'
        b'    def add(self,j,p=None,parent=None):\n'
        b'        j=normalize(j);p=infer(j) if p is None else p;rev=None\n'
        b'        if parent is not None:\n'
        b"            old=self.good[key(parent)];rev=assess_revision(old['job'],old['certificate'],j['observations'])\n"
        b"        a=seal({'version':VERSION,'job':j,'certificate':p,'parent':parent,'revision':rev});self.validate(a,self.good)\n"
        b"        atomic(self.root/(a['sha256']+'.json'),a);self.good[a['sha256']]=a;return a\n"
        b'    def audit(self):\n'
        b"        self.scan();return {'verified_records':len(self.good),'quarantined':self.bad,'statuses':dict(Counter(a['certificate']['status'] for a in self.good.values())),\n"
        b"                            'ancestry':[[a['parent'],k] for k,a in sorted(self.good.items()) if a['parent'] is not None]}\n"
        b'\n'
        b'def load(name,p):\n'
        b"    spec=importlib.util.spec_from_file_location(name,p);need(spec is not None and spec.loader is not None,'missing native engine')\n"
        b'    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m\n'
        b'\n'
        b'def native(job_,p,stack=ROOT,world=None):\n'
        b'    """Observation equations are a binary code in coefficient coordinates.\n'
        b'    Independent Engine 07 reconstructs the whole defect histogram. Optional\n'
        b'    Engine 04 federation stores an equivalent native 03 certificate, not an\n'
        b'    unsupported claim that the complete cognition epoch is imported.\n'
        b'    """\n'
        b"    need(verify(job_,p));a=job_['features'];rows=[row(a,x) for x,_ in job_['observations']];rhs=sum(y<<i for i,(_,y) in enumerate(job_['observations']))\n"
        b"    res=load('_cognition_resonance',Path(stack)/'CornfieldLabs_07_Cross_Domain_Resonance.py');j=res.parity_job(len(a),rows,rhs);rp=res.prove(j)\n"
        b"    need(res.verify(j,rp) and rp['count']==p['model_count'],'native spectral count differs')\n"
        b"    out={'cognition_certificate':p['sha256'],'job':j,'proof':rp,'matching_model_count':rp['count'],'jones_hinge':rp['hinges']}\n"
        b"    if world is not None:out['federation']=res.federate(j,world,stack)\n"
        b'    return out\n'
        b'\n'
        b'def demo():\n'
        b'    # Nonlinear target unknown to the query selector. Terms are provided to\n'
        b'    # the oracle simulator alone, never to next_experiment or infer.\n'
        b'    n=12;terms=[0,1,4,3,48,1536];qs=[0,7,123,4095]\n'
        b"    learned=learn(n,2,terms,qs);old=learned['job'];p=learned['certificate']\n"
        b'    changed=[1,4,3,48,1536,2048];new=learn(n,2,changed,qs)\n'
        b"    revision=assess_revision(old,p,new['job']['observations'])\n"
        b"    return {'learned':learned,'changed':new,'revision':revision}\n"
        b'\n'
        b'def brute(j):\n'
        b"    k=len(j['features']);need(k<=16);valid=[]\n"
        b'    for c in range(1<<k):\n'
        b"        terms=poly_terms(j['features'],c)\n"
        b"        if all(eval_law(terms,x)==y for x,y in j['observations']):valid.append(terms)\n"
        b"    return len(valid),[[sum(eval_law(t,x)==b for t in valid) for b in (0,1)] for x in j['queries']]\n"
        b'\n'
        b'def selftest(stack=ROOT,use_native=False):\n'
        b'    rng=random.Random(20261204);checks=0;attacks=0;prediction_controls=0;optimal=0\n'
        b'    for _ in range(120):\n'
        b'        n=rng.randrange(1,5);fs=feature_masks(n,min(n,2));fs=sorted(rng.sample(fs,rng.randint(1,min(8,len(fs)))),key=lambda x:(x.bit_count(),x))\n'
        b'        obs=[[rng.randrange(1<<n),rng.randrange(2)] for _ in range(rng.randrange(0,9))];q=list(range(1<<n));j=job(n,fs,obs,q);p=infer(j);c,pr=brute(j)\n'
        b"        need(p['model_count']==c and [z['counts'] for z in p['predictions']]==pr);checks+=1;prediction_controls+=len(q)\n"
        b"        for k,v in [('model_count',c+1),('rank',p['rank']+1),('job_sha256','0'*64),('status','FORGED')]:\n"
        b"            bad={a:b for a,b in p.items() if a!='sha256'};bad[k]=v;need(not verify(j,seal(bad)));attacks+=1\n"
        b"        bad=json.loads(canon(p));bad['predictions'][0]['counts'][0]+=1;bad.pop('sha256');need(not verify(j,seal(bad)));attacks+=1\n"
        b'        terms=[m for m in fs if rng.randrange(2)];j=job(n,fs);steps=0\n'
        b'        while True:\n'
        b'            e=next_experiment(j)\n'
        b"            if e['status']!='EXPERIMENT':break\n"
        b"            x=e['x'];j=job(n,fs,j['observations']+[[x,eval_law(terms,x)]]);steps+=1\n"
        b"        p=infer(j);need(steps==len(fs) and p['status']=='IDENTIFIED' and set(p['particular_terms'])==set(terms));optimal+=1\n"
        b"    d=demo();l=d['learned'];rev=d['revision'];need(l['certificate']['status']=='IDENTIFIED' and l['oracle_evaluations']==79)\n"
        b"    need(rev['combined_certificate']['status']=='INCONSISTENT' and rev['revision_certificate']['status']=='IDENTIFIED')\n"
        b"    need(any(x['failed_future'] for x in rev['events']));need(l['hypotheses'][0]['certificate']['status']=='INCONSISTENT')\n"
        b'    with tempfile.TemporaryDirectory() as t:\n'
        b"        f=Field(Path(t)/'memory');a=f.add(l['job'],l['certificate']);b=f.add(rev['revision_job'],rev['revision_certificate'],a['sha256']);c=f.add(job(2,[0,1,2],[[0,0]],[0,1]))\n"
        b"        need(f.audit()['verified_records']==3);p=Path(t)/'memory'/(a['sha256']+'.json');saved=p.read_bytes();p.write_text('{}');r=f.audit();need(len(r['quarantined'])==2 and c['sha256'] in f.good);p.write_bytes(saved);need(f.audit()['verified_records']==3)\n"
        b'        nat=None\n'
        b'        if use_native:\n'
        b'            # Full large learned system: small dual dimension, no brute-force\n'
        b'            # enumeration of the 2**79 coefficient hypotheses.\n'
        b"            nat=native(l['job'],l['certificate'],stack);need(nat['matching_model_count']==1)\n"
        b"            small=learn(4,1,[0,1,4]);z=native(small['job'],small['certificate'],stack,Path(t)/'civilization');need(z['matching_model_count']==1 and z['federation']['count']==1)\n"
        b"            neg=native(job(2,[0,1,2],[[0,0],[0,1]]),infer(job(2,[0,1,2],[[0,0],[0,1]])),stack);need(neg['matching_model_count']==0)\n"
        b"    return {'version':VERSION,'status':'PASS','random_exact_version_spaces':checks,'prediction_controls':prediction_controls,'optimal_query_design_controls':optimal,\n"
        b"            'resealed_attacks_rejected':attacks,'nonlinear_demo':{'input_variables':12,'input_cube':l['input_cube'],'initial_hypotheses':1<<79,'oracle_evaluations':l['oracle_evaluations'],\n"
        b"            'feature_dimension':79,'learned_terms':l['certificate']['particular_terms'],'smallest_consistent_degree':min(x['max_degree'] for x in l['hypotheses'] if x['certificate']['model_count']),\n"
        b"            'failed_futures':sum(x['failed_future'] for x in rev['events']),'combined_count':rev['combined_certificate']['model_count'],'new_epoch_count':rev['revision_certificate']['model_count']},\n"
        b"            'memory':{'records':3,'cascading_quarantine':2,'independent_survivors':1,'recovery':'PASS'},\n"
        b"            'native':None if nat is None else {'engine_07':'PASS','coefficient_hypotheses':1<<79,'dual_codewords':nat['proof']['enumerated_codewords'],'engine_04_federation':'PASS','inconsistent_count':'PASS'},\n"
        b"            'scope':'conditional exact Boolean polynomial learning; symbolic oracle; no neural network, general intelligence or physical validation claim'}\n"
        b'\n'
        b'def main(argv=None):\n'
        b"    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('--stack',default=str(ROOT));p.add_argument('--field',default='spectral_cognition_memory');p.add_argument('--out');sub=p.add_subparsers(dest='cmd',required=True)\n"
        b"    sub.add_parser('demo');s=sub.add_parser('selftest');s.add_argument('--native',action='store_true');sub.add_parser('audit')\n"
        b"    for name in ('infer','predict','hypotheses','experiment','remember'):\n"
        b"        s=sub.add_parser(name);s.add_argument('job')\n"
        b"    s=sub.add_parser('verify');s.add_argument('job');s.add_argument('certificate')\n"
        b"    s=sub.add_parser('learn');s.add_argument('--n',type=int,required=True);s.add_argument('--degree',type=int,required=True);s.add_argument('--terms',required=True,help='JSON list of monomial bitmasks for explicit oracle');s.add_argument('--budget',type=int)\n"
        b"    s=sub.add_parser('revise');s.add_argument('parent');s.add_argument('observations',help='JSON file of new [input, output] pairs')\n"
        b"    s=sub.add_parser('native');s.add_argument('job');s.add_argument('--world')\n"
        b'    a=p.parse_args(argv)\n'
        b'    try:\n'
        b"        if a.cmd=='demo':r=demo()\n"
        b"        elif a.cmd=='selftest':r=selftest(a.stack,a.native)\n"
        b"        elif a.cmd=='audit':r=Field(a.field).audit()\n"
        b"        elif a.cmd=='learn':r=learn(a.n,a.degree,json.loads(a.terms),budget=a.budget)\n"
        b"        elif a.cmd=='verify':r={'valid':verify(read(a.job),read(a.certificate))}\n"
        b"        elif a.cmd=='revise':\n"
        b"            f=Field(a.field);old=f.good[key(a.parent)]['job'];j=job(old['n'],old['features'],read(a.observations),old['queries']);r=f.add(j,parent=a.parent)\n"
        b'        else:\n'
        b'            j=read(a.job)\n'
        b"            if a.cmd in ('infer','predict'):r=infer(j)\n"
        b"            elif a.cmd=='hypotheses':r=hypotheses(j)\n"
        b"            elif a.cmd=='experiment':r=next_experiment(j)\n"
        b"            elif a.cmd=='remember':r=Field(a.field).add(j)\n"
        b"            elif a.cmd=='native':r=native(j,infer(j),a.stack,a.world)\n"
        b'        if a.out:write(a.out,r)\n'
        b"        print(json.dumps(r,indent=2,sort_keys=True));return 1 if a.cmd=='verify' and not r['valid'] else 0\n"
        b'    except (Invalid,ValueError,KeyError,TypeError,OSError,RuntimeError) as e:\n'
        b"        print('ERROR: '+str(e),file=sys.stderr);return 2\n"
        b'\n'
        b"if __name__=='__main__':raise SystemExit(main())\n"
    ),
    # CornfieldLabs_10_Spectral_Circuit_Genesis.py
    10: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 10 Spectral Circuit Genesis | 1.0\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow.\n'
        b'"""Proof-carrying Boolean circuit synthesis. Python 3.10+, standard library.\n'
        b'\n'
        b'Input JSON: {"n": 3, "gates": [["xor",2,3],["and",5,4]], "outputs":[6]}.\n'
        b'Wires 0 and 1 are constants, 2..n+1 are input bits, and gate i has wire n+2+i.\n'
        b'Gate basis: XOR, AND, NOT (lowercase). All references must point backwards.\n'
        b'\n'
        b'The producer explores structural rewriting, algebraic normal form (ANF),\n'
        b'recursive factoring, discovered bipartite quadratic rank decompositions,\n'
        b'and replay-verified library reuse. The checker uses packed exhaustive Boolean\n'
        b'semantics for n<=12; above that it uses a separate set-based Boolean-ring\n'
        b'normalizer. Both are exact, with explicit resource guards. For small circuits\n'
        b'an exact Walsh spectrum and Jones zero-violation hinge are also computed.\n'
        b'No claim of global optimality, universal speedup or physical timing/area.\n'
        b'Native Engine 07 checks affine equivalence miters, including non-equivalence.\n'
        b'No external solver, model API, arbitrary code input or benchmark required.\n'
        b'\n'
        b'Commands: selftest [--native]; demo; optimize INPUT [--memory DIR];\n'
        b'verify INPUT PROOF; compare LEFT RIGHT; audit DIR; learn INPUT DIR;\n'
        b'native-affine LEFT RIGHT [--stack DIR]. JSON printed to stdout. --out is\n'
        b'optional on each command and refuses overwrites. Memory is single-writer.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse, collections, copy, hashlib, importlib.util, itertools, json, os, random, sys, tempfile\n'
        b'from pathlib import Path\n'
        b'\n'
        b"VERSION='spectral-circuit-genesis-1.0'\n"
        b'ROOT=Path(__file__).resolve().parent\n'
        b'MAX_N=256; MAX_GATES=100000; MAX_TERMS=20000; MAX_PRODUCTS=2000000; EXACT_TABLE_N=12\n'
        b'class Invalid(ValueError): pass\n'
        b'class Budget(Exception): pass\n'
        b'\n'
        b"def need(ok,msg='invalid circuit or certificate'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b'def integer(x,lo,hi):\n'
        b"    need(type(x) is int and lo<=x<=hi,'integer out of bounds'); return x\n"
        b"def fields(x,names): need(type(x) is dict and set(x)==set(names.split()),'invalid schema')\n"
        b"def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(x): return hashlib.sha256(canon(x).encode()).hexdigest()\n'
        b"def seal(x): return {**x,'sha256':digest(x)}\n"
        b"def unseal(x): need(x.get('sha256')==digest({k:v for k,v in x.items() if k!='sha256'}),'checksum mismatch')\n"
        b'def read(path):\n'
        b'    def pairs(p):\n'
        b'        d={}\n'
        b"        for k,v in p: need(k not in d,'duplicate JSON key');d[k]=v\n"
        b'        return d\n'
        b"    def bad(x): raise Invalid('nonfinite JSON')\n"
        b'    return json.loads(Path(path).read_text(),object_pairs_hook=pairs,parse_constant=bad)\n'
        b'def write(path,x):\n'
        b"    with Path(path).open('x',encoding='utf8') as f: f.write(json.dumps(x,indent=2,sort_keys=True)+'\\n')\n"
        b'def bits(m):\n'
        b'    while m:\n'
        b'        b=m&-m;yield b.bit_length()-1;m^=b\n'
        b'\n'
        b'def validate(c):\n'
        b"    fields(c,'n gates outputs');n=integer(c['n'],0,MAX_N);gs=c['gates'];os_=c['outputs']\n"
        b'    need(type(gs) is list and len(gs)<=MAX_GATES and type(os_) is list and 1<=len(os_)<=1024)\n'
        b'    for i,g in enumerate(gs):\n'
        b"        need(type(g) is list and len(g)>=1 and g[0] in ('and','xor','not'))\n"
        b"        need(len(g)==(2 if g[0]=='not' else 3),'wrong arity')\n"
        b'        for a in g[1:]: integer(a,0,n+1+i)\n'
        b'    for o in os_: integer(o,0,n+1+len(gs))\n'
        b'    return c\n'
        b'\n'
        b'def live(c):\n'
        b"    validate(c);base=c['n']+2;needed=set();todo=list(c['outputs'])\n"
        b'    while todo:\n'
        b'        w=todo.pop()\n'
        b"        if w>=base and w not in needed: needed.add(w);todo.extend(c['gates'][w-base][1:])\n"
        b'    return needed\n'
        b'\n'
        b'def cost(c):\n'
        b"    l=live(c);base=c['n']+2;d=[0]*base;counts=collections.Counter()\n"
        b"    for i,g in enumerate(c['gates']):\n"
        b'        d.append(1+max(d[a] for a in g[1:]))\n'
        b'        if i+base in l: counts[g[0]]+=1\n'
        b"    return {'gates':len(l),'and':counts['and'],'xor':counts['xor'],'not':counts['not'],\n"
        b"            'depth':max(d[o] for o in c['outputs']),'stored_gates':len(c['gates'])}\n"
        b'def score(c):\n'
        b"    v=cost(c);return (v['gates'],v['and'],v['depth'],v['stored_gates'],canon(c))\n"
        b'\n'
        b'def evaluate(c,x):\n'
        b"    validate(c);integer(x,0,(1<<c['n'])-1);v=[0,1]+[(x>>i)&1 for i in range(c['n'])]\n"
        b"    for op,*a in c['gates']:\n"
        b"        v.append(1^v[a[0]] if op=='not' else (v[a[0]]&v[a[1]] if op=='and' else v[a[0]]^v[a[1]]))\n"
        b"    return [v[i] for i in c['outputs']]\n"
        b'\n'
        b'# Independent exact checker: Boolean truth-vector semantics, then explicit\n'
        b'# symmetric-difference polynomial arithmetic for larger circuits.\n'
        b'def tables(c):\n'
        b"    validate(c);n=c['n'];need(n<=EXACT_TABLE_N,'truth table width');N=1<<n;full=(1<<N)-1\n"
        b'    v=[0,full]+[sum(1<<x for x in range(N) if (x>>i)&1) for i in range(n)]\n'
        b"    for op,*a in c['gates']:\n"
        b"        v.append(full^v[a[0]] if op=='not' else (v[a[0]]&v[a[1]] if op=='and' else v[a[0]]^v[a[1]]))\n"
        b"    return [v[i] for i in c['outputs']]\n"
        b'def checker_polynomials(c):\n'
        b"    validate(c);v=[set(),{0}]+[{1<<i} for i in range(c['n'])];work=0;needed=live(c)\n"
        b"    for i,(op,*a) in enumerate(c['gates']):\n"
        b"        if i+c['n']+2 not in needed: v.append(set());continue\n"
        b"        if op=='not': t=v[a[0]]^{0}\n"
        b"        elif op=='xor':t=v[a[0]]^v[a[1]]\n"
        b'        else:\n'
        b'            t=set();work+=len(v[a[0]])*len(v[a[1]])\n'
        b"            if work>MAX_PRODUCTS: raise Budget('checker monomial product budget')\n"
        b'            for x in v[a[0]]:\n'
        b'                for y in v[a[1]]:\n'
        b'                    z=x|y\n'
        b'                    if z in t:t.remove(z)\n'
        b'                    else:t.add(z)\n'
        b"        if len(t)>MAX_TERMS:raise Budget('checker monomial budget')\n"
        b'        v.append(t)\n'
        b"    return [sorted(v[o]) for o in c['outputs']]\n"
        b'\n'
        b'# Producer: extract coefficients by Boolean M\xc3\xb6bius transform for small\n'
        b'# inputs, sparse counter-based expansion for larger inputs.\n'
        b'def producer_polynomials(c):\n'
        b"    validate(c);n=c['n']\n"
        b'    if n<=EXACT_TABLE_N:\n'
        b'        result=[]\n'
        b'        for word in tables(c):\n'
        b'            a=[(word>>x)&1 for x in range(1<<n)]\n'
        b'            for i in range(n):\n'
        b'                for x in range(1<<n):\n'
        b'                    if x&(1<<i):a[x]^=a[x^(1<<i)]\n'
        b'            result.append(frozenset(x for x,z in enumerate(a) if z))\n'
        b'        return result\n'
        b'    v=[frozenset(),frozenset([0])]+[frozenset([1<<i]) for i in range(n)];work=0;l=live(c)\n'
        b"    for i,(op,*a) in enumerate(c['gates']):\n"
        b'        if i+n+2 not in l:v.append(frozenset());continue\n'
        b'        p=v[a[0]]\n'
        b"        if op=='not':q=p^frozenset([0])\n"
        b"        elif op=='xor':q=p^v[a[1]]\n"
        b'        else:\n'
        b'            r=v[a[1]];work+=len(p)*len(r)\n'
        b"            if work>MAX_PRODUCTS:raise Budget('producer product budget')\n"
        b'            count=collections.Counter(x|y for x in p for y in r);q=frozenset(z for z,k in count.items() if k%2)\n'
        b"        if len(q)>MAX_TERMS:raise Budget('producer monomial budget')\n"
        b'        v.append(q)\n'
        b"    return [v[o] for o in c['outputs']]\n"
        b'\n'
        b'class Builder:\n'
        b'    def __init__(self,n):self.n=n;self.g=[];self.cache={};self.polycache={frozenset():0,frozenset([0]):1};self.rank_blocks=[]\n'
        b'    def gate(self,op,*a):\n'
        b"        if op=='not':return self.gate('xor',a[0],1)\n"
        b'        x,y=sorted(a)\n'
        b"        if op=='xor':\n"
        b'            if x==0:return y\n'
        b'            if x==y:return 0\n'
        b"        if op=='and':\n"
        b'            if x==0:return 0\n'
        b'            if x==1:return y\n'
        b'            if x==y:return x\n'
        b'        key=(op,x,y)\n'
        b'        if key not in self.cache:\n'
        b"            if len(self.g)>=MAX_GATES:raise Budget('synthesis gate budget')\n"
        b'            self.cache[key]=self.n+2+len(self.g);self.g.append(list(key))\n'
        b'        return self.cache[key]\n'
        b'    def fold(self,op,values):\n'
        b'        a=list(values)\n'
        b"        if op=='xor':a=sorted(w for w,k in collections.Counter(a).items() if k%2 and w!=0)\n"
        b"        if not a:return 0 if op=='xor' else 1\n"
        b'        while len(a)>1:a=[self.gate(op,a[i],a[i+1]) if i+1<len(a) else a[i] for i in range(0,len(a),2)]\n'
        b'        return a[0]\n'
        b"    def monomial(self,m):return self.fold('and',(2+i for i in bits(m)))\n"
        b"    def linear(self,m):return self.fold('xor',(2+i for i in bits(m)))\n"
        b'    def import_circuit(self,c):\n'
        b"        need(c['n']==self.n);w=list(range(self.n+2))\n"
        b"        for op,*a in c['gates']:w.append(self.gate(op,*(w[i] for i in a)))\n"
        b"        return [w[i] for i in c['outputs']]\n"
        b'    def finish(self,outputs):\n'
        b"        c={'n':self.n,'gates':self.g,'outputs':list(outputs)};l=live(c);base=self.n+2;idx={i:i for i in range(base)};out=[]\n"
        b'        for i,(op,*a) in enumerate(self.g):\n'
        b'            if i+base in l:idx[i+base]=base+len(out);out.append([op,*[idx[x] for x in a]])\n'
        b"        return {'n':self.n,'gates':out,'outputs':[idx[i] for i in outputs]}\n"
        b'    def synth(self,p,mode):\n'
        b'        p=frozenset(p)\n'
        b'        if p in self.polycache:return self.polycache[p]\n'
        b"        if mode=='rank' and max((m.bit_count() for m in p),default=0)<=2:\n"
        b'            z=self.quadratic(p)\n'
        b'            if z is not None:self.polycache[p]=z;return z\n'
        b'        freq=collections.Counter(i for m in p for i in bits(m))\n'
        b"        if mode!='flat' and freq and max(freq.values())>1:\n"
        b'            i=min(freq,key=lambda i:(-freq[i],i));b=1<<i\n'
        b'            a=frozenset(m^b for m in p if m&b);r=frozenset(m for m in p if not m&b)\n'
        b"            w=self.gate('xor',self.gate('and',i+2,self.synth(a,mode)),self.synth(r,mode))\n"
        b"        else:w=self.fold('xor',(self.monomial(m) for m in sorted(p)))\n"
        b'        self.polycache[p]=w;return w\n'
        b'    def quadratic(self,p):\n'
        b'        # Discover a bipartition of the monomial interaction graph, then\n'
        b'        # decompose each binary cross-coefficient matrix into outer products.\n'
        b'        adj=collections.defaultdict(set)\n'
        b'        for m in p:\n'
        b'            if m.bit_count()==2:\n'
        b'                a,b=bits(m);adj[a].add(b);adj[b].add(a)\n'
        b"        if not adj:return self.fold('xor',(self.monomial(m) for m in sorted(p)))\n"
        b'        color={}\n'
        b'        for start in sorted(adj):\n'
        b'            if start in color:continue\n'
        b'            color[start]=0;todo=[start]\n'
        b'            while todo:\n'
        b'                i=todo.pop()\n'
        b'                for j in sorted(adj[i]):\n'
        b'                    if j in color:\n'
        b'                        if color[j]==color[i]:return None\n'
        b'                    else:color[j]=1-color[i];todo.append(j)\n'
        b'        rows={i:sum(1<<j for j in adj[i]) for i in sorted(adj) if color[i]==0}\n'
        b'        # Greedy rank-one elimination: choose one nonzero pivot row and\n'
        b'        # remove its pivot column from every row. Each step decreases rank.\n'
        b'        terms=[];rank=0\n'
        b'        while any(rows.values()):\n'
        b'            i=next(i for i in rows if rows[i]);r=rows[i];pivot=r&-r\n'
        b'            l=sum(1<<j for j in rows if rows[j]&pivot)\n'
        b"            terms.append(self.gate('and',self.linear(l),self.linear(r)));rank+=1\n"
        b'            for j in bits(l):rows[j]^=r\n'
        b"        self.rank_blocks.append({'left':sum(v==0 for v in color.values()),'right':sum(v==1 for v in color.values()),'rank':rank})\n"
        b'        terms.extend(self.monomial(m) for m in sorted(p) if m.bit_count()<2)\n'
        b"        return self.fold('xor',terms)\n"
        b'\n'
        b'def spectrum(word,n):\n'
        b'    a=[1-2*((word>>x)&1) for x in range(1<<n)];h=1\n'
        b'    while h<len(a):\n'
        b'        for j in range(0,len(a),2*h):\n'
        b'            for k in range(j,j+h):x,y=a[k],a[k+h];a[k],a[k+h]=x+y,x-y\n'
        b'        h*=2\n'
        b'    return a\n'
        b'\n'
        b'def equivalence(left,right):\n'
        b"    validate(left);validate(right);need(left['n']==right['n'] and len(left['outputs'])==len(right['outputs']),'interface mismatch');n=left['n'];k=len(left['outputs'])\n"
        b'    if n<=EXACT_TABLE_N:\n'
        b'        diff=[a^b for a,b in zip(tables(left),tables(right))];union=0\n'
        b'        for d in diff:union|=d\n'
        b'        h=[0]*(k+1)\n'
        b'        for x in range(1<<n):h[sum((d>>x)&1 for d in diff)]+=1\n'
        b'        # Hinge at k of the reflected energy measure counts matching assignments.\n'
        b"        return {'method':'packed-truth-and-walsh','equivalent':union==0,'witness':None if not union else (union&-union).bit_length()-1,\n"
        b"                'histogram':h,'jones_hinge':h[0],'miter_walsh':spectrum(union,n),'mismatch_count':(1<<n)-h[0]}\n"
        b'    a=checker_polynomials(left);b=checker_polynomials(right);diff=[set(x)^set(y) for x,y in zip(a,b)]\n'
        b'    # A minimum-degree nonzero monomial gives a concrete witness: no\n'
        b'    # proper subset monomial survives at that input.\n'
        b'    d=next((p for p in diff if p),set());w=min(d,key=lambda m:(m.bit_count(),m)) if d else None\n'
        b"    if w is not None:need(evaluate(left,w)!=evaluate(right,w),'counterexample construction failed')\n"
        b"    return {'method':'boolean-ring-normal-form','equivalent':not d,'witness':w,'difference_terms':[sorted(p) for p in diff],\n"
        b"            'mismatch_count':0 if not d else None,'jones_hinge':1<<n if not d else None}\n"
        b'\n'
        b'def verify(c,p):\n'
        b'    try:\n'
        b"        fields(p,'version source_sha256 optimized evidence before after sha256');unseal(p);need(p['version']==VERSION and p['source_sha256']==digest(c));o=validate(p['optimized']);e=equivalence(c,o)\n"
        b"        need(e['equivalent'] and canon(e)==canon(p['evidence']));need(canon(cost(c))==canon(p['before']) and canon(cost(o))==canon(p['after']))\n"
        b"        need(score(o)<=score(c),'optimization regressed');return True\n"
        b'    except (Invalid,Budget,ValueError,TypeError,KeyError,IndexError,OverflowError):return False\n'
        b'\n'
        b'def optimize(c,library=()):\n'
        b"    validate(c);p=producer_polynomials(c);options=[('original',c,[])];b=Builder(c['n']);o=b.finish(b.import_circuit(c));options.append(('structural',o,[]))\n"
        b"    for mode in ('flat','factor','rank','library'):\n"
        b"        if mode=='library' and not library:continue\n"
        b"        b=Builder(c['n']);used=[]\n"
        b'        try:\n'
        b"            if mode=='library':\n"
        b'                # Load only relevant outputs, and only from independently replayed records.\n'
        b'                for old,cert in library:\n'
        b"                    if old['n']!=c['n'] or not verify(old,cert):continue\n"
        b"                    op=producer_polynomials(cert['optimized'])\n"
        b'                    for j,q in enumerate(op):\n'
        b'                        if q in p and q not in b.polycache:\n'
        b"                            single={**cert['optimized'],'outputs':[cert['optimized']['outputs'][j]]}\n"
        b'                            # Import only the live cone of this learned output.\n'
        b"                            livew=live(single);w={i:i for i in range(c['n']+2)}\n"
        b"                            for i,(g,*a) in enumerate(single['gates']):\n"
        b"                                ix=i+c['n']+2\n"
        b'                                if ix in livew:w[ix]=b.gate(g,*(w[z] for z in a))\n'
        b"                            b.polycache[q]=w[single['outputs'][0]];used.append(cert['sha256'])\n"
        b"            out=b.finish([b.synth(q,'rank' if mode=='library' else mode) for q in p]);options.append((mode,out,used))\n"
        b'        except (Budget,RecursionError):continue\n'
        b'    # Every accepted candidate, including any synthesized or learned circuit,\n'
        b'    # is checked against the original independent exact semantics.\n'
        b'    valid=[]\n'
        b'    for mode,o,used in options:\n'
        b'        try:\n'
        b'            e=equivalence(c,o)\n'
        b"            if e['equivalent']:valid.append((score(o),mode,o,used,e))\n"
        b'        except Budget:continue\n'
        b"    if not valid:raise Budget('no checkable candidate')\n"
        b"    _,mode,o,used,e=min(valid,key=lambda a:(a[0],0 if a[1]=='library' and a[3] else 1,a[1]))\n"
        b"    proof=seal({'version':VERSION,'source_sha256':digest(c),'optimized':o,'evidence':e,'before':cost(c),'after':cost(o)})\n"
        b"    need(verify(c,proof),'proof replay failed')\n"
        b"    return proof,{'selected':mode,'candidate_costs':{m:cost(o_) for _,m,o_,_,_ in valid},'reused_certificates':sorted(set(used))}\n"
        b'\n'
        b'# Persistent Zero Phi-inspired exact record store. Imported records are never\n'
        b'# trusted on their hash alone; bad records are listed and excluded on replay.\n'
        b'def audit(directory):\n'
        b'    d=Path(directory);good=[];bad=[]\n'
        b"    for f in sorted(d.glob('*.json')):\n"
        b'        try:\n'
        b"            r=read(f);fields(r,'source proof');need(f.stem==r['proof']['sha256'] and verify(r['source'],r['proof']));good.append((r['source'],r['proof']))\n"
        b'        except (Invalid,Budget,ValueError,TypeError,KeyError,IndexError,OSError):bad.append(f.name)\n'
        b'    return good,bad\n'
        b'\n'
        b'def remember(directory,c,p):\n'
        b"    need(verify(c,p));d=Path(directory);d.mkdir(parents=True,exist_ok=True);f=d/(p['sha256']+'.json');r={'source':c,'proof':p}\n"
        b"    if f.exists():need(canon(read(f))==canon(r),'conflicting record');return\n"
        b"    with tempfile.NamedTemporaryFile(dir=d,delete=False,mode='w',encoding='utf8') as t:\n"
        b'        tmp=Path(t.name);t.write(canon(r));t.flush();os.fsync(t.fileno())\n'
        b'    try:os.link(tmp,f)\n'
        b'    finally:tmp.unlink(missing_ok=True)\n'
        b'\n'
        b'def load_native(stack):\n'
        b"    p=Path(stack)/'CornfieldLabs_07_Cross_Domain_Resonance.py';spec=importlib.util.spec_from_file_location('_circuit_resonance',p);need(spec and spec.loader,'native engine unavailable');m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m);return m\n"
        b'\n'
        b'def native_affine(left,right,stack=ROOT):\n'
        b"    e=equivalence(left,right);a=checker_polynomials(left);b=checker_polynomials(right);d=[set(x)^set(y) for x,y in zip(a,b)];need(all(m.bit_count()<=1 for p in d for m in p),'miter outputs must be affine');n=left['n'];rows=[sum(p-{0}) for p in d];rhs=sum(int(0 in p)<<i for i,p in enumerate(d));m=load_native(stack);j=m.parity_job(n,rows,rhs);p=m.prove(j);need(m.verify(j,p) and (p['count']==1<<n)==e['equivalent']);return {'job':j,'native_proof':p,'equivalent':e['equivalent'],'matching_assignments':p['count']}\n"
        b'\n'
        b'def from_polys(n,ps):\n'
        b'    # Deliberately expanded polynomial netlist, without structural hashing.\n'
        b'    g=[]\n'
        b'    def gate(op,a,b):g.append([op,a,b]);return n+1+len(g)\n'
        b'    def fold(op,a,identity):\n'
        b'        if not a:return identity\n'
        b'        r=a[0]\n'
        b'        for v in a[1:]:r=gate(op,r,v)\n'
        b'        return r\n'
        b'    outs=[]\n'
        b'    for p in ps:\n'
        b"        terms=[fold('and',[i+2 for i in bits(m)],1) for m in sorted(p)]\n"
        b"        outs.append(fold('xor',terms,0))\n"
        b"    return {'n':n,'gates':g,'outputs':outs}\n"
        b'\n'
        b'def demo():\n'
        b'    # Two dense rank-one rectangles superposed over GF(2), with no basis\n'
        b'    # or partition supplied to the optimizer. Two related outputs share terms.\n'
        b'    n=64;ps=[]\n'
        b'    for offset in (0,1):\n'
        b'        p=set()\n'
        b'        for L,R in [(range(0,32),range(32,64)),(range(0,32,2),range(32+offset,64,2))]:\n'
        b'            p^={ (1<<i)|(1<<j) for i in L for j in R }\n'
        b'        ps.append(p)\n'
        b'    return from_polys(n,ps)\n'
        b'\n'
        b'def selftest(native=False,stack=ROOT):\n'
        b'    rng=random.Random(20261204);r={};checks=0;rejected=0\n'
        b'    for _ in range(120):\n'
        b'        n=rng.randrange(1,9);g=[]\n'
        b'        for j in range(rng.randrange(1,40)):\n'
        b"            op=rng.choice(['and','xor','not']);g.append([op,*[rng.randrange(n+2+j) for _ in range(1 if op=='not' else 2)]])\n"
        b"        c={'n':n,'gates':g,'outputs':[rng.randrange(n+2+len(g)) for _ in range(3)]};p,_=optimize(c);need(verify(c,p));need(checker_polynomials(c)==checker_polynomials(p['optimized']));need(tables(c)==tables(p['optimized']));checks+=1\n"
        b"        q=copy.deepcopy(p);q['after']['gates']+=1;q=seal({k:v for k,v in q.items() if k!='sha256'});need(not verify(c,q));rejected+=1\n"
        b"    r['random_three_way_controls']=checks\n"
        b"    c=demo();p,meta=optimize(c);need(verify(c,p));need(p['after']['gates']<p['before']['gates']);r['dense_quadratic']={'n':c['n'],'assignment_space':1<<c['n'],'before':p['before'],'after':p['after'],'selected':meta['selected'],'candidate_costs':meta['candidate_costs'],'proof_method':p['evidence']['method']}\n"
        b'    # Test each individual rank-synthesis circuit against separate checker.\n'
        b"    ps=producer_polynomials(c);b=Builder(c['n']);z=b.finish([b.synth(q,'rank') for q in ps]);need(equivalence(c,z)['equivalent']);r['discovered_quadratic_rank']=b.rank_blocks\n"
        b'    for i in range(100):\n'
        b"        x=rng.getrandbits(64);need(evaluate(c,x)==evaluate(p['optimized'],x))\n"
        b"    r['large_exact_execution_controls']=100\n"
        b'    # Exact counterexample for large inputs, and a direct Walsh/hinge control.\n'
        b"    bad=copy.deepcopy(p['optimized']);bad['outputs'][0]=0;e=equivalence(c,bad);need(not e['equivalent'] and evaluate(c,e['witness'])!=evaluate(bad,e['witness']));r['large_counterexample']=e['witness']\n"
        b"    a=from_polys(4,[{1,2}]);b=from_polys(4,[{1,4}]);e=equivalence(a,b);need(e['mismatch_count']==8 and e['jones_hinge']==8);r['walsh_hinge_control']={'matching':8,'mismatching':8}\n"
        b'    with tempfile.TemporaryDirectory() as d:\n'
        b'        remember(d,c,p);good,bad=audit(d);need(len(good)==1 and not bad)\n'
        b'        # Held-out source has an extra output; old learned output netlists are reused.\n'
        b"        new=from_polys(64,[*ps,{1,2,4}]);q,m=optimize(new,good);need(verify(new,q));need(m['reused_certificates']==[p['sha256']]);r['learned_circuit_reuse']={'new_outputs':3,'reused_certificate_count':len(m['reused_certificates']),'before':q['before']['gates'],'after':q['after']['gates']}\n"
        b"        badp=copy.deepcopy(p);badp['optimized']['outputs'][0]=0;badp=seal({k:v for k,v in badp.items() if k!='sha256'});write(Path(d)/(badp['sha256']+'.json'),{'source':c,'proof':badp});gg,bb=audit(d);need(len(gg)==1 and len(bb)==1);rejected+=1;r['memory_restart_and_quarantine']='PASS'\n"
        b"    for key,value in [('source_sha256','0'*64),('evidence',{'equivalent':True}),('optimized',from_polys(64,[set(),set()]))]:\n"
        b"        q=copy.deepcopy(p);q[key]=value;q=seal({k:v for k,v in q.items() if k!='sha256'});need(not verify(c,q));rejected+=1\n"
        b'    if native:\n'
        b"        a=from_polys(64,[{1,2,4}]);b=from_polys(64,[{1,2,4}]);q=native_affine(a,b,stack);need(q['matching_assignments']==1<<64)\n"
        b"        b=from_polys(64,[{1,2}]);q=native_affine(a,b,stack);need(q['matching_assignments']==1<<63);r['native_engine_07']='PASS'\n"
        b"    else:r['native_engine_07']='NOT_REQUESTED'\n"
        b"    return {'version':VERSION,'status':'PASS','checks':r,'resealed_mutations_rejected':rejected,'scope':'internal structured Boolean circuits; no universal optimality or physical validation'}\n"
        b'\n'
        b'def main(argv=None):\n'
        b"    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);s=p.add_subparsers(dest='command',required=True)\n"
        b"    for name in ('selftest','demo','optimize','verify','compare','audit','learn','native-affine'):\n"
        b"        a=s.add_parser(name);a.add_argument('--out')\n"
        b"        if name in ('selftest','native-affine'):a.add_argument('--stack',default=str(ROOT))\n"
        b"        if name=='selftest':a.add_argument('--native',action='store_true')\n"
        b"        if name in ('optimize','verify','learn'):a.add_argument('input')\n"
        b"        if name=='optimize':a.add_argument('--memory')\n"
        b"        if name=='verify':a.add_argument('proof')\n"
        b"        if name in ('compare','native-affine'):a.add_argument('left');a.add_argument('right')\n"
        b"        if name in ('audit','learn'):a.add_argument('directory')\n"
        b'    a=p.parse_args(argv)\n'
        b'    try:\n'
        b"        if a.command=='selftest':r=selftest(a.native,a.stack)\n"
        b"        elif a.command=='demo':r=demo()\n"
        b"        elif a.command=='verify':r={'verified':verify(read(a.input),read(a.proof))}\n"
        b"        elif a.command=='compare':r=equivalence(read(a.left),read(a.right))\n"
        b"        elif a.command=='native-affine':r=native_affine(read(a.left),read(a.right),a.stack)\n"
        b"        elif a.command=='audit':g,b=audit(a.directory);r={'verified':[p['sha256'] for _,p in g],'quarantined':b}\n"
        b'        else:\n'
        b"            c=read(a.input);d=a.directory if a.command=='learn' else a.memory;g,b=audit(d) if d else ([],[]);r,meta=optimize(c,g)\n"
        b"            if a.command=='learn':remember(d,c,r)\n"
        b"            print(json.dumps({'diagnostics':meta,'excluded_records':b},sort_keys=True),file=sys.stderr)\n"
        b'        if a.out:write(a.out,r)\n'
        b"        print(json.dumps(r,indent=2,sort_keys=True));return 1 if a.command=='verify' and not r['verified'] else 0\n"
        b'    except (Invalid,Budget,ValueError,TypeError,KeyError,IndexError,OSError,RecursionError) as e:\n'
        b"        print(json.dumps({'status':'UNRESOLVED_OR_INVALID','reason':str(e)}),file=sys.stderr);return 2\n"
        b"if __name__=='__main__':raise SystemExit(main())\n"
    ),
    # CornfieldLabs_11_Mathematical_Language_Genesis.py
    11: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 11 Mathematical Language Genesis | 1.0\n'
        b'# Robert W. Jones | CornfieldLabs LLC | Copyright 2026\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'"""Discover reusable, hierarchical mathematical vocabulary by anti-unification.\n'
        b'\n'
        b'Exact rational polynomial syntax; no eval, neural network or external prover.\n'
        b'Definitions are conservative abbreviations, not new axioms. A corpus certificate\n'
        b'checks literal expansion, with an optional independently normalized Omega Genesis\n'
        b'export. Cost is AST nodes, including definition headers and bodies, not CPU time.\n'
        b'Finite greedy search is heuristic and can miss better grammars. Resource use can\n'
        b'be exponential in expansion size. Local trusted single-writer files only.\n'
        b'\n'
        b'CLI: selftest, learn CORPUS --field DIR, encode EXPRESSION --field DIR,\n'
        b'verify CERT --field DIR, audit --field DIR, export --field DIR --native DIR.\n'
        b'Corpus is a JSON list of expressions; expressions follow Omega Genesis syntax.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'from collections import Counter\n'
        b'from fractions import Fraction\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import itertools\n'
        b'import json\n'
        b'from pathlib import Path\n'
        b'import random\n'
        b'import re\n'
        b'import sys\n'
        b'import tempfile\n'
        b'import os\n'
        b'\n'
        b"VERSION='mathematical-language-genesis-1.0'\n"
        b'ROOT=Path(__file__).resolve().parent\n'
        b'MAX_NODES=1000000\n'
        b'\n'
        b'\n'
        b"def require(ok,msg='invalid mathematical record'):\n"
        b'    if not ok: raise ValueError(msg)\n'
        b'\n'
        b'\n'
        b"def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(x): return hashlib.sha256(canon(x).encode()).hexdigest()\n'
        b'def seal(x): return dict(x,sha256=digest(x))\n'
        b'def unseal(x):\n'
        b"    require(type(x) is dict and 'sha256' in x)\n"
        b"    require(x['sha256']==digest({k:v for k,v in x.items() if k!='sha256'}),'digest mismatch')\n"
        b'def read(p):\n'
        b'    def pairs(items):\n'
        b'        d={}\n'
        b'        for k,v in items:\n'
        b"            require(k not in d,'duplicate JSON key');d[k]=v\n"
        b'        return d\n'
        b'    return json.loads(Path(p).read_text(),object_pairs_hook=pairs,\n'
        b"                      parse_constant=lambda x: (_ for _ in ()).throw(ValueError('invalid number')))\n"
        b'def save(p,obj):\n'
        b'    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    raw=json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+'\\n'\n"
        b"    if p.exists():require(p.read_text()==raw,'refusing overwrite');return\n"
        b"    with tempfile.NamedTemporaryFile(mode='w',dir=p.parent,delete=False,encoding='utf8') as f:\n"
        b'        f.write(raw);f.flush();os.fsync(f.fileno());name=f.name\n'
        b'    try:\n'
        b'        try:os.link(name,p)\n'
        b"        except FileExistsError:require(p.read_text()==raw,'conflicting record')\n"
        b'    finally:os.unlink(name)\n'
        b'\n'
        b'\n'
        b"def v(x):return ['v',x]\n"
        b"def q(x):return ['q',str(Fraction(x))]\n"
        b'def children(e):\n'
        b"    if e[0] in ('v','q'):return []\n"
        b"    if e[0]=='pow':return [e[1]]\n"
        b"    if e[0]=='call':return e[2:]\n"
        b'    return e[1:]\n'
        b'def head(e):\n'
        b"    if e[0] in ('v','q'):return tuple(e)\n"
        b"    if e[0]=='pow':return ('pow',e[2])\n"
        b"    if e[0]=='call':return ('call',e[1])\n"
        b'    return (e[0],)\n'
        b'def build(h,k):\n'
        b"    if h[0] in ('v','q'):return list(h)\n"
        b"    if h[0]=='pow':return ['pow',k[0],h[1]]\n"
        b"    if h[0]=='call':return ['call',h[1],*k]\n"
        b'    return [h[0],*k]\n'
        b'def walk(e):\n'
        b'    yield e\n'
        b'    for c in children(e):yield from walk(c)\n'
        b'def size(e):return sum(1 for _ in walk(e))\n'
        b"def variables(e):return sorted({t[1] for t in walk(e) if t[0]=='v'})\n"
        b"def refs(e):return sorted({t[1] for t in walk(e) if t[0]=='call'})\n"
        b'def valid(e,defs):\n'
        b"    require(type(e) is list and len(e)>0 and type(e[0]) is str,'bad expression')\n"
        b'    op=e[0]\n'
        b"    if op=='q':require(len(e)==2 and type(e[1]) is str and str(Fraction(e[1]))==e[1],'noncanonical rational')\n"
        b"    elif op=='v':require(len(e)==2 and type(e[1]) is str and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',e[1]) is not None,'bad name')\n"
        b"    elif op=='pow':require(len(e)==3 and type(e[2]) is int and e[2]>=0,'bad power')\n"
        b"    elif op in ('+','-','*'):require(len(e)==3,'bad binary operator')\n"
        b"    elif op=='call':require(len(e)>=2 and type(e[1]) is str and e[1] in defs and len(e)==2+len(defs[e[1]]['params']),'bad call')\n"
        b"    else:raise ValueError('unsupported expression')\n"
        b'    for c in children(e):valid(c,defs)\n'
        b'    return e\n'
        b'\n'
        b'\n'
        b'def subst(e,env):\n'
        b"    if e[0]=='v':return env.get(e[1],e)\n"
        b'    return build(head(e),[subst(c,env) for c in children(e)])\n'
        b'\n'
        b'\n'
        b'def expand(e,defs):\n'
        b'    # Checker expands definitions recursively; arguments are substituted only\n'
        b'    # for formal parameters, never interpreted as executable source.\n'
        b'    count=0\n'
        b'    def rec(t,env):\n'
        b'        nonlocal count\n'
        b"        count+=1;require(count<=MAX_NODES,'expansion budget')\n"
        b"        if t[0]=='v':return env.get(t[1],t)\n"
        b"        if t[0]=='call':\n"
        b'            d=defs[t[1]];args=[rec(c,env) for c in t[2:]]\n'
        b"            return rec(d['body'],dict(zip(d['params'],args)))\n"
        b'        return build(head(t),[rec(c,env) for c in children(t)])\n'
        b'    return rec(e,{})\n'
        b'\n'
        b'\n'
        b'def eval_exact(e,env):\n'
        b'    op=e[0]\n'
        b"    if op=='q':return Fraction(e[1])\n"
        b"    if op=='v':return Fraction(env[e[1]])\n"
        b'    a=eval_exact(e[1],env)\n'
        b"    if op=='pow':return a**e[2]\n"
        b'    b=eval_exact(e[2],env)\n'
        b"    if op=='+':return a+b\n"
        b"    if op=='-':return a-b\n"
        b"    if op=='*':return a*b\n"
        b"    raise ValueError('expected expanded polynomial')\n"
        b'\n'
        b'\n'
        b'def definition(body,defs):\n'
        b'    valid(body,defs);params=variables(body)\n'
        b"    data={'version':VERSION,'kind':'definition','params':params,'body':body,'dependencies':refs(body)}\n"
        b'    return seal(data)\n'
        b'def check_definition(d,defs):\n'
        b"    unseal(d);require(d==definition(d['body'],defs),'invalid definition')\n"
        b"    require(variables(expand(d['body'],defs))==d['params'],'unused or lost parameters')\n"
        b'    return True\n'
        b'\n'
        b"def dcost(d):return 1+len(d['params'])+size(d['body'])\n"
        b'def cost(corpus,defs):return sum(map(size,corpus))+sum(map(dcost,defs.values()))\n'
        b'\n'
        b'\n'
        b'class Field:\n'
        b'    def __init__(self,root):\n'
        b'        self.root=Path(root);self.root.mkdir(parents=True,exist_ok=True);self.scan()\n'
        b'    def scan(self):\n'
        b'        self.good={};self.bad={};pending={}\n'
        b"        for p in sorted((self.root/'definitions').glob('*.json')):\n"
        b'            try:\n'
        b"                d=read(p);unseal(d);require(p.stem==d['sha256']);pending[p.stem]=d\n"
        b'            except Exception as exc:self.bad[p.stem]=str(exc)\n'
        b'        while pending:\n'
        b'            progress=False\n'
        b'            for k,d in list(pending.items()):\n'
        b"                try:ds=refs(d['body'])\n"
        b'                except Exception as exc:self.bad[k]=str(exc);del pending[k];progress=True;continue\n'
        b'                if any(x not in self.good and x not in pending for x in ds):\n'
        b"                    self.bad[k]='missing or invalid dependency';del pending[k];progress=True;continue\n"
        b'                if not all(x in self.good for x in ds):continue\n'
        b'                try:check_definition(d,self.good);self.good[k]=d\n'
        b'                except Exception as exc:self.bad[k]=str(exc)\n'
        b'                del pending[k];progress=True\n'
        b"            if not progress:self.bad.update({k:'cyclic dependency' for k in pending});break\n"
        b'        return self\n'
        b'    def add(self,d):\n'
        b"        check_definition(d,self.good);k=d['sha256'];save(self.root/'definitions'/f'{k}.json',d);self.good[k]=d;return k\n"
        b'\n'
        b'\n'
        b'def generalize(a,b):\n'
        b'    """Least general syntactic pattern with consistent repeated holes.\n'
        b'    All variable leaves become parameters, even if their spelling agrees.\n'
        b'    Equal constants may stay literal; unequal subtrees become holes.\n'
        b'    """\n'
        b'    holes={}\n'
        b'    def hole(x,y):\n'
        b'        key=(canon(x),canon(y))\n'
        b"        if key not in holes:holes[key]=f'p{len(holes):06d}'\n"
        b'        return v(holes[key])\n'
        b'    def rec(x,y):\n'
        b"        if x[0]=='v' or y[0]=='v' or head(x)!=head(y) or len(children(x))!=len(children(y)):\n"
        b'            return hole(x,y)\n'
        b'        return build(head(x),[rec(u,w) for u,w in zip(children(x),children(y))])\n'
        b'    return rec(a,b)\n'
        b'\n'
        b'\n'
        b'def match(pattern,target,env):\n'
        b"    if pattern[0]=='v':\n"
        b'        k=pattern[1]\n'
        b'        if k in env:return env[k]==target\n'
        b'        env[k]=target;return True\n'
        b'    if head(pattern)!=head(target) or len(children(pattern))!=len(children(target)):return False\n'
        b'    return all(match(a,b,env) for a,b in zip(children(pattern),children(target)))\n'
        b'\n'
        b'\n'
        b'def rewrite(e,d):\n'
        b'    # Top-down, nonoverlapping replacements; only positive local savings.\n'
        b'    env={}\n'
        b"    if match(d['body'],e,env):\n"
        b"        call=['call',d['sha256'],*[env[p] for p in d['params']]]\n"
        b'        if size(call)<size(e):return call\n'
        b'    return build(head(e),[rewrite(c,d) for c in children(e)])\n'
        b'\n'
        b'def encode(e,defs):\n'
        b'    valid(e,defs);current=e\n'
        b'    while True:\n'
        b'        best=min([current]+[rewrite(current,d) for d in defs.values()],key=lambda x:(size(x),canon(x)))\n'
        b'        if size(best)>=size(current):return current\n'
        b'        current=best\n'
        b'\n'
        b'\n'
        b'def candidates(corpus,defs,pair_budget=12000):\n'
        b'    # Sample deterministic unique subtrees, grouped by syntactic head. First\n'
        b'    # include self pairs (alpha-renaming), then differing examples. Search is\n'
        b'    # deliberately bounded per round, without any hardcoded identity templates.\n'
        b'    groups={}\n'
        b'    for e in corpus:\n'
        b'        for t in walk(e):\n'
        b'            if size(t)>=5:groups.setdefault(head(t),{})[canon(t)]=t\n'
        b'    seen=set();used=0\n'
        b'    for _,group in sorted(groups.items(),key=lambda x:repr(x[0])):\n'
        b'        ts=sorted(group.values(),key=canon)\n'
        b'        pairs=itertools.chain(((t,t) for t in ts),itertools.combinations(ts,2))\n'
        b'        for a,b in pairs:\n'
        b'            if used>=pair_budget:return\n'
        b'            used+=1;body=generalize(a,b)\n'
        b'            if size(body)<5:continue\n'
        b"            d=definition(body,defs);k=d['sha256']\n"
        b'            if k in defs or k in seen:continue\n'
        b'            seen.add(k);yield d\n'
        b'\n'
        b'\n'
        b'def make_certificate(original,encoded,defs,initial_ids):\n'
        b"    return seal({'version':VERSION,'kind':'corpus','original':original,'encoded':encoded,\n"
        b"                 'initial_definitions':sorted(initial_ids),'definitions':sorted(defs),\n"
        b"                 'baseline':sum(map(size,original))+sum(dcost(defs[k]) for k in initial_ids),\n"
        b"                 'compressed':cost(encoded,defs)})\n"
        b'def verify_certificate(c,defs):\n'
        b"    unseal(c);require(c['version']==VERSION and c['kind']=='corpus');require(len(c['definitions'])==len(set(c['definitions'])))\n"
        b"    used={k:defs[k] for k in c['definitions']};initial=c['initial_definitions'];require(len(initial)==len(set(initial)) and set(initial)<=set(used))\n"
        b"    require(type(c['original']) is list and type(c['encoded']) is list and len(c['original'])==len(c['encoded']))\n"
        b'    # Verify all definitions with a fresh topological pass, not trusted order.\n'
        b'    good={};pending=dict(used)\n'
        b'    while pending:\n'
        b"        ready=[k for k,d in pending.items() if set(refs(d['body']))<=set(good)]\n"
        b"        require(ready,'definition cycle or missing dependency')\n"
        b'        for k in ready:\n'
        b"            d=pending.pop(k);require(d['sha256']==k);check_definition(d,good);good[k]=d\n"
        b'    old={k:used[k] for k in initial}\n'
        b"    require(all(set(refs(d['body']))<=set(old) for d in old.values()),'initial grammar not closed')\n"
        b"    for a,b in zip(c['original'],c['encoded']):\n"
        b"        valid(a,old);valid(b,used);require(expand(a,old)==expand(b,used),'changed meaning')\n"
        b"    require(c==make_certificate(c['original'],c['encoded'],used,initial),'bad certificate metrics')\n"
        b"    require(c['compressed']<=c['baseline'],'negative compression')\n"
        b'    return True\n'
        b'\n'
        b'\n'
        b'def learn(field,corpus,rounds=12,pair_budget=12000):\n'
        b"    require(not field.bad,'quarantined field; audit before learning')\n"
        b'    initial=set(field.good);original=list(corpus)\n'
        b'    for e in original:valid(e,field.good)\n'
        b'    current=[encode(e,field.good) for e in original];history=[]\n'
        b'    for _ in range(rounds):\n'
        b'        before=sum(map(size,current));best=None\n'
        b'        for d in candidates(current,field.good,pair_budget):\n'
        b'            encoded=[rewrite(e,d) for e in current];gain=before-sum(map(size,encoded))-dcost(d)\n'
        b"            if gain>0 and (best is None or (gain,d['sha256'])>(best[0],best[1]['sha256'])):best=(gain,d,encoded)\n"
        b'        if best is None:break\n'
        b"        gain,d,current=best;field.add(d);history.append({'id':d['sha256'],'net_saved_nodes':gain,'dependencies':d['dependencies']})\n"
        b'    c=make_certificate(original,current,field.good,initial);verify_certificate(c,field.good)\n'
        b'    save(field.root/\'corpora\'/f"{c[\'sha256\']}.json",c)\n'
        b"    return {'certificate':c,'discoveries':history}\n"
        b'\n'
        b'\n'
        b'def audit(field):\n'
        b'    field.scan();good=[];bad={}\n'
        b"    for p in sorted((field.root/'corpora').glob('*.json')):\n"
        b"        try:c=read(p);require(c['sha256']==p.stem);verify_certificate(c,field.good);good.append(p.stem)\n"
        b'        except Exception as exc:bad[p.stem]=str(exc)\n'
        b"    return {'definitions':len(field.good),'quarantined_definitions':field.bad,'verified_corpora':good,'quarantined_corpora':bad}\n"
        b'\n'
        b'\n'
        b"def export(field,native,source=ROOT/'CornfieldLabs_Omega_Genesis.py'):\n"
        b"    require(not field.bad,'quarantined field')\n"
        b"    spec=importlib.util.spec_from_file_location('CornfieldLabs_Omega_Genesis',source);require(spec and spec.loader,'missing native engine')\n"
        b'    g=importlib.util.module_from_spec(spec);sys.modules[spec.name]=g;spec.loader.exec_module(g)\n'
        b"    f=g.Field(native);require(not f.bad,'native field quarantined');mapping={};identities=[]\n"
        b'    def translate(e):\n'
        b"        if e[0]=='call':return ['call',mapping[e[1]],*[translate(c) for c in e[2:]]]\n"
        b'        return build(head(e),[translate(c) for c in children(e)])\n'
        b'    for k,d in field.good.items():\n'
        b"        body=translate(d['body']);plain=expand(d['body'],field.good)\n"
        b"        r=f.add({'kind':'definition','name':'CF_Word_'+k[:20],'params':d['params'],'original':plain,'body':body,'trace':[]})\n"
        b"        require(r['verdict']=='PROVED');mapping[k]=r['sha256']\n"
        b"    for p in sorted((field.root/'corpora').glob('*.json')):\n"
        b'        c=read(p);verify_certificate(c,field.good)\n'
        b"        for a,b in zip(c['original'],c['encoded']):\n"
        b"            r=f.add({'kind':'identity','left':translate(a),'right':translate(b)});require(r['verdict']=='PROVED');identities.append(r['sha256'])\n"
        b"    f.scan();require(not f.bad,'native replay failed')\n"
        b"    return {'mapping':mapping,'identities':len(identities),'native_graph':f.graph()}\n"
        b'\n'
        b'\n'
        b'def selftest(native=True):\n'
        b'    # Recurring motifs, with variable names never used in the learner itself.\n'
        b'    # Different outer wrappers allow the algorithm to reuse lower-level terms.\n'
        b"    def motif(a,b):return ['+',['pow',['-',a,b],2],['*',a,b]]\n"
        b"    def compound(a,b,c):return ['*',motif(a,b),motif(b,c)]\n"
        b'    corpus=[]\n'
        b'    for i in range(16):\n'
        b"        a,b,c=(v(f'{s}{i}') for s in 'abc')\n"
        b"        corpus.append(['+',compound(a,b,c),q(i)])\n"
        b"        corpus.append(['-',motif(a,b),q(i+19)])\n"
        b'    with tempfile.TemporaryDirectory() as tmp:\n'
        b"        f=Field(Path(tmp)/'field');r=learn(f,corpus,rounds=12);cert=r['certificate'];require(cert['compressed']<cert['baseline']);require(r['discoveries'])\n"
        b"        require(any(d['dependencies'] for d in f.good.values()),'expected hierarchical vocabulary')\n"
        b'        rng=random.Random(20261204);controls=0\n'
        b'        held=[]\n'
        b'        for i in range(30):\n'
        b"            a,b,c=(v(f'fresh{s}{i}') for s in 'abc');e=compound(a,b,c);enc=encode(e,f.good)\n"
        b'            require(size(enc)<size(e));require(expand(enc,f.good)==e);held.append((size(e),size(enc)))\n'
        b'            for _ in range(5):\n'
        b'                env={x:Fraction(rng.randint(-7,7),rng.randint(1,5)) for x in variables(e)}\n'
        b'                require(eval_exact(e,env)==eval_exact(expand(enc,f.good),env));controls+=1\n'
        b'        attacks=0\n'
        b'        import copy\n'
        b'        for i in range(len(corpus)):\n'
        b"            bad=copy.deepcopy(cert);bad['encoded'][i]=q(999);bad=seal({k:v for k,v in bad.items() if k!='sha256'})\n"
        b'            try:verify_certificate(bad,f.good)\n'
        b'            except Exception:attacks+=1\n'
        b"            else:raise ValueError('forgery accepted')\n"
        b'        for d in f.good.values():\n'
        b"            bad=copy.deepcopy(d);bad['dependencies']=['0'*64];bad=seal({k:v for k,v in bad.items() if k!='sha256'})\n"
        b'            try:check_definition(bad,f.good)\n'
        b'            except Exception:attacks+=1\n'
        b"            else:raise ValueError('definition forgery accepted')\n"
        b"        f=Field(f.root);require(not f.bad and verify_certificate(cert,f.good));native_result=export(f,Path(tmp)/'native') if native else None\n"
        b"        parent=next(d['dependencies'][0] for d in f.good.values() if d['dependencies']);p=f.root/'definitions'/f'{parent}.json';raw=p.read_bytes();p.unlink();a=audit(f);require(a['quarantined_definitions'] and a['quarantined_corpora']);p.write_bytes(raw);restored=audit(f);require(not restored['quarantined_definitions'] and not restored['quarantined_corpora'])\n"
        b"        return {'version':VERSION,'status':'PASS','corpus_expressions':len(corpus),'definitions':len(f.good),'nested_definitions':sum(bool(d['dependencies']) for d in f.good.values()),'baseline_nodes':cert['baseline'],'compressed_nodes_including_dictionary':cert['compressed'],'held_out_expressions':len(held),'held_out_original_nodes':sum(a for a,b in held),'held_out_encoded_nodes':sum(b for a,b in held),'exact_rational_controls':controls,'resealed_attacks_rejected':attacks,'quarantined_dependents':len(a['quarantined_definitions']),'quarantined_corpora':len(a['quarantined_corpora']),'recovery':'PASS','native_export':native_result,'scope':'syntactic polynomial vocabulary; not historical novelty or unrestricted language acquisition'}\n"
        b'\n'
        b'\n'
        b'def main():\n'
        b"    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['selftest','learn','encode','verify','audit','export']);p.add_argument('input',nargs='?');p.add_argument('--field',default='mathematical_language');p.add_argument('--native',default='omega_language');p.add_argument('--source',default=str(ROOT/'CornfieldLabs_Omega_Genesis.py'));p.add_argument('--rounds',type=int,default=12);p.add_argument('--pair-budget',type=int,default=12000);p.add_argument('--core-only',action='store_true');p.add_argument('--out');a=p.parse_args()\n"
        b"    if a.command=='selftest':result=selftest(not a.core_only)\n"
        b'    else:\n'
        b'        f=Field(a.field)\n'
        b"        if a.command=='learn':result=learn(f,read(a.input),a.rounds,a.pair_budget)\n"
        b"        elif a.command=='encode':\n"
        b"            e=read(a.input);b=encode(e,f.good);require(expand(e,f.good)==expand(b,f.good));result={'expression':b,'original_nodes':size(e),'encoded_nodes':size(b),'definitions':refs(b)}\n"
        b"        elif a.command=='verify':result={'verified':verify_certificate(read(a.input),f.good)}\n"
        b"        elif a.command=='audit':result=audit(f)\n"
        b'        else:result=export(f,a.native,Path(a.source))\n'
        b'    if a.out:save(a.out,result)\n'
        b'    print(json.dumps(result,indent=2,sort_keys=True))\n'
        b'\n'
        b"if __name__=='__main__':main()\n"
    ),
    # CornfieldLabs_12_Mathematical_Incarnation.py
    12: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 12 Mathematical Incarnation | 1.0\n'
        b'# Robert W. Jones | CornfieldLabs LLC | Copyright 2026\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow.\n'
        b'"""Proof-carrying compilation of learned mathematical language to standalone Python.\n'
        b'\n'
        b'Requires Engine 11 for compilation and replay. Generated programs use only the\n'
        b'Python standard library; no CornfieldLabs dependency at execution time. All\n'
        b'inputs are typed polynomial JSON, never executable source. Exact rational\n'
        b'multi-output functions and optional Jacobians, common subexpression sharing,\n'
        b'local factoring and explicit binary powers. Independent coefficient checker\n'
        b'certifies the complete emitted program, and regenerates its exact source bytes.\n'
        b'The field retains immutable proof/source pairs and rechecks their definition\n'
        b'ancestry on restart. Trusted single-writer local filesystem; not a sandbox.\n'
        b'Finite budgets and rational bit growth restrict practical problems. No general\n'
        b'compiler correctness claim beyond the supported language and Python semantics.\n'
        b'\n'
        b'Job: {"outputs":{"f":["*",["v","x"],["v","y"]]},"jacobian":true}\n'
        b'CLI: selftest, compile JOB, verify CERT SOURCE, run CERT INPUT,\n'
        b'     audit, export CERT (to native Omega Genesis). See --help.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'from collections import Counter\n'
        b'from fractions import Fraction as Q\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import itertools\n'
        b'import json\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import random\n'
        b'import re\n'
        b'import subprocess\n'
        b'import sys\n'
        b'import tempfile\n'
        b'import copy\n'
        b'\n'
        b'ROOT=Path(__file__).resolve().parent\n'
        b"VERSION='mathematical-incarnation-1.0'\n"
        b'MAX_REG=100000\n'
        b'MAX_TERMS=20000\n'
        b'MAX_DEGREE=128\n'
        b"NAME=re.compile(r'[A-Za-z][A-Za-z0-9_]*\\Z')\n"
        b'\n'
        b"def need(ok,msg='invalid incarnation evidence'):\n"
        b'    if not ok:raise ValueError(msg)\n'
        b'\n'
        b'def load(path,name):\n'
        b"    spec=importlib.util.spec_from_file_location(name,path);need(spec and spec.loader,'missing native source')\n"
        b'    mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod;spec.loader.exec_module(mod);return mod\n'
        b'\n'
        b"L=load(ROOT/'CornfieldLabs_11_Mathematical_Language_Genesis.py','incarnation_language')\n"
        b'\n'
        b"def q(x):return ['q',str(Q(x))]\n"
        b"def v(x):return ['v',x]\n"
        b"def exact_keys(x,ks):need(type(x) is dict and set(x)==set(ks.split()),'invalid keys')\n"
        b'def sha(b):return hashlib.sha256(b).hexdigest()\n'
        b'def write_bytes(path,data):\n'
        b'    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    if path.exists():need(path.read_bytes()==data,'refusing conflicting overwrite');return\n"
        b"    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.pending-')\n"
        b'    try:\n'
        b"        with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())\n"
        b'        try:os.link(tmp,path)\n'
        b"        except FileExistsError:need(path.read_bytes()==data,'conflicting file')\n"
        b'    finally:os.unlink(tmp)\n'
        b'\n'
        b'# Original statements are resolved against the current verified vocabulary.\n'
        b'# Only the transitive closure of definitions used by the job is a dependency.\n'
        b'def prepare(job,defs):\n'
        b"    exact_keys(job,'outputs jacobian');need(type(job['jacobian']) is bool)\n"
        b"    outs=job['outputs'];need(type(outs) is dict and 0<len(outs)<=100)\n"
        b'    refs=set();expanded={}\n'
        b'    for name,e in sorted(outs.items()):\n'
        b"        need(type(name) is str and NAME.fullmatch(name),'invalid output name')\n"
        b'        L.valid(e,defs);refs.update(L.refs(e));a=L.expand(e,defs)\n'
        b"        need(L.size(a)<=L.MAX_NODES,'expanded tree budget')\n"
        b'        for t in L.walk(a):\n'
        b"            need(t[0]!='pow' or t[2]<=MAX_DEGREE,'power budget')\n"
        b'        expanded[name]=a\n'
        b'    todo=list(refs)\n'
        b'    while todo:\n'
        b"        k=todo.pop();need(k in defs,'missing definition')\n"
        b"        for r in L.refs(defs[k]['body']):\n"
        b'            if r not in refs:refs.add(r);todo.append(r)\n'
        b'    vs=sorted(set(itertools.chain.from_iterable(L.variables(a) for a in expanded.values())))\n'
        b'    return expanded,vs,sorted(refs)\n'
        b'\n'
        b'# Producer: formal product rule. Checker uses coefficient differentiation.\n'
        b'def derivative(e,x):\n'
        b'    op=e[0]\n'
        b"    if op=='q':return q(0)\n"
        b"    if op=='v':return q(int(e[1]==x))\n"
        b'    a=e[1];da=derivative(a,x)\n'
        b"    if op=='pow':\n"
        b"        n=e[2];return q(0) if n==0 else ['*',['*',q(n),['pow',a,n-1]],da]\n"
        b'    b=e[2];db=derivative(b,x)\n'
        b"    if op in ('+','-'):return [op,da,db]\n"
        b"    if op=='*':return ['+',['*',da,b],['*',a,db]]\n"
        b"    raise ValueError('unexpanded derivative')\n"
        b'\n'
        b'def targets(expanded,vs,jacobian):\n'
        b"    out={('value',name,''):e for name,e in expanded.items()}\n"
        b'    if jacobian:\n'
        b'        for name,e in expanded.items():\n'
        b"            for x in vs:out['jacobian',name,x]=derivative(e,x)\n"
        b'    return out\n'
        b'\n'
        b'def simp(e):\n'
        b'    op=e[0]\n'
        b"    if op in ('v','q'):return e\n"
        b'    a=simp(e[1])\n'
        b"    if op=='pow':\n"
        b'        n=e[2]\n'
        b'        if n==0:return q(1)\n'
        b'        if n==1:return a\n'
        b"        if a[0]=='q':return q(Q(a[1])**n)\n"
        b"        return ['pow',a,n]\n"
        b'    b=simp(e[2])\n'
        b"    if a[0]==b[0]=='q':\n"
        b"        x,y=Q(a[1]),Q(b[1]);return q(x+y if op=='+' else x-y if op=='-' else x*y)\n"
        b"    if op=='+':\n"
        b'        if a==q(0):return b\n'
        b'        if b==q(0):return a\n'
        b"    if op=='-':\n"
        b'        if a==b:return q(0)\n'
        b'        if b==q(0):return a\n'
        b"    if op=='*':\n"
        b'        if q(0) in (a,b):return q(0)\n'
        b'        if a==q(1):return b\n'
        b'        if b==q(1):return a\n'
        b'    return [op,a,b]\n'
        b'\n'
        b'def factor(e):\n'
        b'    e=simp(e);op=e[0]\n'
        b"    if op in ('v','q'):return e\n"
        b"    if op=='pow':return ['pow',factor(e[1]),e[2]]\n"
        b'    a,b=map(factor,e[1:]);e=[op,a,b]\n'
        b"    if op in ('+','-') and a[0]==b[0]=='*':\n"
        b'        for i in (1,2):\n'
        b'            for j in (1,2):\n'
        b"                if a[i]==b[j]:return simp(['*',a[i],[op,a[3-i],b[3-j]]])\n"
        b'    return simp(e)\n'
        b'\n'
        b'# Explicit arithmetic register program. Every binary operation is counted;\n'
        b'# powers lowered to multiplication, no hidden exponentiation in generated code.\n'
        b'def compile_ir(ts,vs,share=True):\n'
        b'    code=[];memo={}\n'
        b'    def put(ins):\n'
        b"        if share and ins[0] in ('+','*') and ins[1]>ins[2]:ins=[ins[0],ins[2],ins[1]]\n"
        b'        k=tuple(ins)\n'
        b'        if share and k in memo:return memo[k]\n'
        b"        i=len(code);need(i<MAX_REG,'register budget');code.append(ins)\n"
        b'        if share:memo[k]=i\n'
        b'        return i\n'
        b'    def visit(e):\n'
        b'        op=e[0]\n'
        b"        if op in ('q','v'):return put([op,e[1]])\n"
        b"        if op=='pow':\n"
        b'            n=e[2]\n'
        b"            if n==0:return put(['q','1'])\n"
        b'            a=visit(e[1]);r=a\n'
        b'            for bit in bin(n)[3:]:\n'
        b"                r=put(['*',r,r])\n"
        b"                if bit=='1':r=put(['*',r,a])\n"
        b'            return r\n'
        b'        return put([op,visit(e[1]),visit(e[2])])\n'
        b'    outputs=[[list(key),visit(e)] for key,e in sorted(ts.items())]\n'
        b"    return {'inputs':vs,'code':code,'outputs':outputs}\n"
        b'\n'
        b'def stats(ir):\n'
        b"    ops=Counter(i[0] for i in ir['code'] if i[0] in ('+','-','*'))\n"
        b"    return {'arithmetic_ops':sum(ops.values()),'registers':len(ir['code']), 'additions':ops['+'],'subtractions':ops['-'],'multiplications':ops['*']}\n"
        b'\n'
        b"def program_key(ir):return (stats(ir)['arithmetic_ops'],stats(ir)['registers'],L.canon(ir))\n"
        b'\n'
        b'# Independent checker: sparse coefficient maps on exponent vectors. No use of\n'
        b'# producer simplification/factoring/derivative or numerical sampling for proof.\n'
        b'def add(a,b,sign=1):\n'
        b'    c=dict(a)\n'
        b'    for k,vv in b.items():c[k]=c.get(k,Q(0))+sign*vv\n'
        b"    c={k:vv for k,vv in c.items() if vv};need(len(c)<=MAX_TERMS,'polynomial budget');return c\n"
        b'\n'
        b'def mul(a,b):\n'
        b'    c={}\n'
        b'    for i,x in a.items():\n'
        b'        for j,y in b.items():\n'
        b"            k=tuple(u+v for u,v in zip(i,j));need(sum(k)<=MAX_DEGREE,'degree budget')\n"
        b'            z=c.get(k,Q(0))+x*y\n'
        b'            if z:c[k]=z\n'
        b'            else:c.pop(k,None)\n'
        b"            need(len(c)<=MAX_TERMS,'polynomial budget')\n"
        b'    return c\n'
        b'\n'
        b'def constant(s,n):\n'
        b'    a=Q(s);return {(0,)*n:a} if a else {}\n'
        b'def variable(x,vs):return {tuple(int(y==x) for y in vs):Q(1)}\n'
        b'def normalize(e,vs):\n'
        b'    op=e[0]\n'
        b"    if op=='q':return constant(e[1],len(vs))\n"
        b"    if op=='v':return variable(e[1],vs)\n"
        b'    a=normalize(e[1],vs)\n'
        b"    if op=='pow':\n"
        b'        b=constant(1,len(vs))\n'
        b'        # independent repeated multiplication (producer uses binary powers)\n'
        b'        for _ in range(e[2]):b=mul(b,a)\n'
        b'        return b\n'
        b'    b=normalize(e[2],vs)\n'
        b"    return mul(a,b) if op=='*' else add(a,b,1 if op=='+' else -1)\n"
        b'\n'
        b'def diff_poly(p,i):\n'
        b'    out={}\n'
        b'    for k,c in p.items():\n'
        b'        if k[i]:\n'
        b'            a=list(k);a[i]-=1;out[tuple(a)]=c*k[i]\n'
        b'    return out\n'
        b'\n'
        b'def checked_ir(ir,vs,expected):\n'
        b"    exact_keys(ir,'inputs code outputs');need(ir['inputs']==vs)\n"
        b"    code=ir['code'];need(type(code) is list and 0<len(code)<=MAX_REG)\n"
        b'    regs=[]\n'
        b'    for i,ins in enumerate(code):\n'
        b'        need(type(ins) is list and bool(ins));op=ins[0]\n'
        b"        if op=='q':\n"
        b'            need(len(ins)==2 and type(ins[1]) is str and str(Q(ins[1]))==ins[1]);p=constant(ins[1],len(vs))\n'
        b"        elif op=='v':\n"
        b'            need(len(ins)==2 and ins[1] in vs);p=variable(ins[1],vs)\n'
        b'        else:\n'
        b"            need(op in ('+','-','*') and len(ins)==3 and all(type(j) is int and 0<=j<i for j in ins[1:]),'bad register')\n"
        b"            a,b=(regs[j] for j in ins[1:]);p=mul(a,b) if op=='*' else add(a,b,1 if op=='+' else -1)\n"
        b'        regs.append(p)\n'
        b"    outs=ir['outputs'];need(type(outs) is list and len(outs)==len(expected));seen=set()\n"
        b'    for pair in outs:\n'
        b'        need(type(pair) is list and len(pair)==2);key,r=pair\n'
        b'        need(type(key) is list and len(key)==3 and all(type(x) is str for x in key));k=tuple(key)\n'
        b"        need(k in expected and k not in seen and type(r) is int and 0<=r<len(regs),'invalid output')\n"
        b"        need(regs[r]==expected[k],'semantic mismatch');seen.add(k)\n"
        b'    need(seen==set(expected));return True\n'
        b'\n'
        b'def expected_polys(expanded,vs,jacobian):\n'
        b'    out={}\n'
        b'    for name,e in expanded.items():\n'
        b"        p=normalize(e,vs);out['value',name,'']=p\n"
        b'        if jacobian:\n'
        b"            for i,x in enumerate(vs):out['jacobian',name,x]=diff_poly(p,i)\n"
        b'    return out\n'
        b'\n'
        b'# Renderer is a deterministic, tiny trusted translation of the checked IR.\n'
        b'# Source is never executed by verify/audit. Source changes, even harmless edits,\n'
        b'# require a fresh certificate (byte equality is checked, not merely a digest).\n'
        b'def render(ir):\n'
        b"    out=['#!/usr/bin/env python3', '# Generated by CornfieldLabs Mathematical Incarnation.',\n"
        b"         '# Robert W. Jones | CornfieldLabs LLC | Copyright 2026',\n"
        b"         '# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0',\n"
        b"         '# Exact polynomial software. No external dependencies.',\n"
        b"         'from fractions import Fraction as Q','import json','import sys','',\n"
        b"         'INPUTS = '+repr(tuple(ir['inputs'])),'',\n"
        b"         'def compute(values):',\n"
        b"         '    if type(values) is not dict or set(values) != set(INPUTS):',\n"
        b'         \'        raise ValueError("input variables mismatch")\',\n'
        b"         '    if any(type(x) not in (int, str) for x in values.values()):',\n"
        b'         \'        raise ValueError("use exact integers or rational strings")\']\n'
        b"    for i,ins in enumerate(ir['code']):\n"
        b'        op=ins[0]\n'
        b"        if op=='q':rhs='Q('+repr(ins[1])+')'\n"
        b"        elif op=='v':rhs='Q(values['+repr(ins[1])+'])'\n"
        b"        else:rhs=f'r{ins[1]} {op} r{ins[2]}'\n"
        b"        out.append(f'    r{i} = {rhs}')\n"
        b'    out+=[\'    result = {"values": {}, "jacobian": {}}\']\n'
        b"    for (kind,name,x),r in ir['outputs']:\n"
        b'        if kind==\'value\':out.append(f\'    result["values"][{name!r}] = str(r{r})\')\n'
        b'        else:out.append(f\'    result["jacobian"].setdefault({name!r}, {{}})[{x!r}] = str(r{r})\')\n'
        b"    out+=['    return result','','def main():','    if len(sys.argv) == 2:',\n"
        b'          \'        with open(sys.argv[1], encoding="utf8") as f: values = json.load(f)\',\n'
        b"          '    elif len(sys.argv) == 1: values = json.load(sys.stdin)',\n"
        b'          \'    else: raise SystemExit("usage: generated.py [inputs.json]")\',\n'
        b"          '    print(json.dumps(compute(values), sort_keys=True))','',\n"
        b'          \'if __name__ == "__main__": main()\',\'\']\n'
        b"    return '\\n'.join(out).encode('utf8')\n"
        b'\n'
        b'def run_ir(ir,values):\n'
        b"    need(type(values) is dict and set(values)==set(ir['inputs']) and all(type(x) in (str,int) for x in values.values()),'invalid inputs')\n"
        b'    regs=[]\n'
        b"    for ins in ir['code']:\n"
        b'        op=ins[0]\n'
        b"        if op=='q':a=Q(ins[1])\n"
        b"        elif op=='v':a=Q(values[ins[1]])\n"
        b'        else:\n'
        b"            x,y=(regs[j] for j in ins[1:]);a=x+y if op=='+' else x-y if op=='-' else x*y\n"
        b'        regs.append(a)\n'
        b"    out={'values':{},'jacobian':{}}\n"
        b"    for (k,name,x),r in ir['outputs']:\n"
        b"        if k=='value':out['values'][name]=str(regs[r])\n"
        b"        else:out['jacobian'].setdefault(name,{})[x]=str(regs[r])\n"
        b'    return out\n'
        b'\n'
        b'def generate(job,defs):\n'
        b"    expanded,vs,refs=prepare(job,defs);ts=targets(expanded,vs,job['jacobian'])\n"
        b"    expected=expected_polys(expanded,vs,job['jacobian'])\n"
        b"    candidates={'tree':compile_ir(ts,vs,False), 'shared':compile_ir(ts,vs),\n"
        b"                'simplified':compile_ir({k:simp(e) for k,e in ts.items()},vs),\n"
        b"                'factored':compile_ir({k:factor(e) for k,e in ts.items()},vs)}\n"
        b'    for a in candidates.values():checked_ir(a,vs,expected)\n'
        b'    selected=min(candidates,key=lambda k:program_key(candidates[k]));ir=candidates[selected];source=render(ir)\n'
        b'    # Report cost relative to explicit baseline; metrics are not speed claims.\n'
        b"    cert=L.seal({'version':VERSION,'kind':'compiled-polynomial','job':job,'dependencies':refs,'ir':ir,\n"
        b"                 'source_sha256':sha(source),'metrics':stats(ir),'baseline':stats(candidates['tree'])})\n"
        b'    verify(cert,source,defs);return cert,source,selected\n'
        b'\n'
        b'def verify(cert,source,defs):\n'
        b"    exact_keys(cert,'version kind job dependencies ir source_sha256 metrics baseline sha256');L.unseal(cert)\n"
        b"    need(cert['version']==VERSION and cert['kind']=='compiled-polynomial')\n"
        b"    expanded,vs,refs=prepare(cert['job'],defs);need(cert['dependencies']==refs,'dependency mismatch')\n"
        b"    expected=expected_polys(expanded,vs,cert['job']['jacobian']);ir=cert['ir'];checked_ir(ir,vs,expected)\n"
        b"    need(cert['metrics']==stats(ir),'false cost')\n"
        b'    # Reconstruct unshared baseline for diagnostic accounting. Soundness itself\n'
        b'    # depends only on checked_ir and source rendering, not candidate selection.\n'
        b"    need(cert['baseline']==stats(compile_ir(targets(expanded,vs,cert['job']['jacobian']),vs,False)),'false baseline')\n"
        b"    need(program_key(ir)[:2]<= (cert['baseline']['arithmetic_ops'],cert['baseline']['registers']),'cost exceeds baseline')\n"
        b"    need(type(source) is bytes and cert['source_sha256']==sha(source) and source==render(ir),'source mismatch')\n"
        b'    return True\n'
        b'\n'
        b'class Field:\n'
        b'    def __init__(self,root,language):\n'
        b'        self.root=Path(root);self.language=Path(language);self.root.mkdir(parents=True,exist_ok=True);self.scan()\n'
        b'    def scan(self):\n'
        b'        self.lang=L.Field(self.language);self.good={};self.bad={}\n'
        b"        for p in sorted((self.root/'proofs').glob('*.json')):\n"
        b'            try:\n'
        b"                c=L.read(p);need(c['sha256']==p.stem);verify(c,self.source(p.stem).read_bytes(),self.lang.good);self.good[p.stem]=c\n"
        b'            except Exception as exc:self.bad[p.stem]=str(exc)\n'
        b'        return self\n'
        b"    def source(self,k):return self.root/'software'/('incarnation_'+k+'.py')\n"
        b'    def add(self,job):\n'
        b"        self.scan();c,s,route=generate(job,self.lang.good);k=c['sha256'];write_bytes(self.source(k),s);L.save(self.root/'proofs'/(k+'.json'),c);self.good[k]=c\n"
        b"        return {'certificate':c,'source':str(self.source(k)),'strategy':route}\n"
        b'    def audit(self):\n'
        b"        self.scan();return {'verified':sorted(self.good),'quarantined':self.bad,'quarantined_vocabulary':self.lang.bad}\n"
        b'\n'
        b'def export_native(cert,source,defs,directory):\n'
        b'    """Native Omega identities for each result; local certificate remains the\n'
        b'    authority for binding emitted Python bytes and Engine 11 dependency IDs."""\n'
        b"    verify(cert,source,defs);G=load(ROOT/'CornfieldLabs_Omega_Genesis.py','incarnation_omega')\n"
        b"    f=G.Field(directory);need(not f.bad,'native field quarantined')\n"
        b"    expanded,vs,_=prepare(cert['job'],defs);ts=targets(expanded,vs,cert['job']['jacobian']);ir=cert['ir'];regs=[];ids=[]\n"
        b"    for ins in ir['code']:\n"
        b"        op=ins[0];regs.append(ins[:] if op in ('q','v') else [op,regs[ins[1]],regs[ins[2]]])\n"
        b"    for key,r in ir['outputs']:\n"
        b"        node=f.add({'kind':'identity','left':ts[tuple(key)],'right':regs[r]});need(node['verdict']=='PROVED');ids.append(node['sha256'])\n"
        b"    f.scan();need(not f.bad);return {'records':ids,'verified':len(ids)}\n"
        b'\n'
        b'def selftest(native=True):\n'
        b'    rng=random.Random(20261204);controls=0;attacks=0;generated_runs=0\n'
        b"    def motif(a,b):return ['+',['pow',['-',a,b],2],['*',a,b]]\n"
        b"    def compound(a,b,c):return ['*',motif(a,b),motif(b,c)]\n"
        b'    with tempfile.TemporaryDirectory() as tmp:\n'
        b"        root=Path(tmp);lang=L.Field(root/'language');corpus=[]\n"
        b'        for i in range(12):\n'
        b"            a,b,c=(v(s+str(i)) for s in 'abc');corpus.extend([['+',compound(a,b,c),q(i)],['-',motif(a,b),q(i+19)]])\n"
        b'        L.learn(lang,corpus,rounds=8);need(lang.good)\n'
        b"        a,b,c=map(v,'xyz');plain={'energy':compound(a,b,c),'sum':['+',motif(a,b),motif(b,c)],'square':['pow',compound(a,b,c),2]}\n"
        b'        encoded={k:L.encode(e,lang.good) for k,e in plain.items()};need(any(L.refs(e) for e in encoded.values()))\n'
        b"        job={'outputs':encoded,'jacobian':True};f=Field(root/'field',lang.root);res=f.add(job);cert=res['certificate'];source=f.source(cert['sha256']);need(cert['metrics']['arithmetic_ops']<cert['baseline']['arithmetic_ops'])\n"
        b'        expanded,vs,_=prepare(job,lang.good);ts=targets(expanded,vs,True)\n'
        b'        for _ in range(100):\n'
        b"            env={x:str(Q(rng.randint(-6,6),rng.randint(1,5))) for x in vs};got=run_ir(cert['ir'],env)\n"
        b'            for (kind,name,x),e in ts.items():\n'
        b"                val=got['values'][name] if kind=='value' else got['jacobian'][name][x]\n"
        b'                need(Q(val)==L.eval_exact(e,env));controls+=1\n'
        b'            if generated_runs<12:\n'
        b'                actual=json.loads(subprocess.check_output([sys.executable,str(source)],input=L.canon(env).encode(),timeout=10));need(actual==got);generated_runs+=1\n'
        b'        # Randomized independent expression controls; symbolic equality is\n'
        b'        # checked for every generated program, not inferred from samples.\n'
        b'        def randexpr(depth):\n'
        b"            if depth==0:return rng.choice([v('x'),v('y'),q(rng.randint(-3,3))])\n"
        b"            if rng.randrange(4)==0:return ['pow',randexpr(depth-1),rng.randrange(4)]\n"
        b"            return [rng.choice(['+','-','*']),randexpr(depth-1),randexpr(depth-1)]\n"
        b'        for _ in range(60):\n'
        b"            j={'outputs':{'f':randexpr(3),'g':randexpr(2)},'jacobian':True};cc,ss,_=generate(j,{});ee,vs,_=prepare(j,{})\n"
        b"            env={x:str(Q(rng.randint(-3,3),rng.randint(1,3))) for x in vs};out=run_ir(cc['ir'],env)\n"
        b'            for (kind,name,x),e in targets(ee,vs,True).items():\n'
        b"                val=out['values'][name] if kind=='value' else out['jacobian'][name][x];need(Q(val)==L.eval_exact(e,env));controls+=1\n"
        b'        def reject(cc,ss):\n'
        b'            nonlocal attacks\n'
        b'            try:verify(cc,ss,lang.good)\n'
        b'            except Exception:attacks+=1\n'
        b"            else:raise ValueError('forgery accepted')\n"
        b"        def reseal(z):return L.seal({k:v for k,v in z.items() if k!='sha256'})\n"
        b"        for i in range(len(cert['ir']['outputs'])):\n"
        b"            bad=copy.deepcopy(cert);bad['ir']['outputs'][i][1]=len(bad['ir']['code']);s=render(bad['ir']);bad['source_sha256']=sha(s);reject(reseal(bad),s)\n"
        b"        for i,ins in enumerate(cert['ir']['code']):\n"
        b"            if ins[0] in ('+','-','*'):\n"
        b"                bad=copy.deepcopy(cert);bad['ir']['code'][i][1]=i;s=render(bad['ir']);bad['metrics']=stats(bad['ir']);bad['source_sha256']=sha(s);reject(reseal(bad),s)\n"
        b'        # A well-formed, semantically false program with correct hashes/costs.\n'
        b"        bad=copy.deepcopy(cert);bad['ir']['code'].append(['q','999']);bad['ir']['outputs'][0][1]=len(bad['ir']['code'])-1;s=render(bad['ir']);bad['metrics']=stats(bad['ir']);bad['source_sha256']=sha(s);reject(reseal(bad),s)\n"
        b"        bad=copy.deepcopy(cert);bad['dependencies']=[];reject(reseal(bad),source.read_bytes())\n"
        b"        bad=copy.deepcopy(cert);bad['metrics']['arithmetic_ops']=0;reject(reseal(bad),source.read_bytes())\n"
        b"        altered=source.read_bytes()+b'# changed bytes\\n';bad=copy.deepcopy(cert);bad['source_sha256']=sha(altered);reject(reseal(bad),altered)\n"
        b"        native_report=export_native(cert,source.read_bytes(),lang.good,root/'omega') if native else None\n"
        b"        independent=f.add({'outputs':{'constant':q(7)},'jacobian':False})['certificate']['sha256'];need(len(f.audit()['verified'])==2)\n"
        b"        parent=cert['dependencies'][0];p=lang.root/'definitions'/(parent+'.json');raw=p.read_bytes();p.unlink();a=f.audit();need(cert['sha256'] in a['quarantined'] and independent in a['verified']);p.write_bytes(raw);need(len(f.audit()['verified'])==2)\n"
        b"        return {'version':VERSION,'status':'PASS','learned_definitions':len(lang.good),'used_definition_dependencies':len(cert['dependencies']),'outputs':len(cert['ir']['outputs']),'baseline':cert['baseline'],'shared_unoptimized_baseline':stats(compile_ir(ts,sorted(set(itertools.chain.from_iterable(L.variables(e) for e in expanded.values()))))), 'compiled':cert['metrics'],'strategy':res['strategy'],'exact_rational_controls':controls,'random_symbolic_compilations':60,'standalone_python_subprocesses':generated_runs,'resealed_attacks_rejected':attacks,'native_omega':native_report,'quarantine_and_recovery':'PASS','restart':'PASS','scope':'exact polynomial functions and Jacobians; operation counts not measured runtime'}\n"
        b'\n'
        b'def main():\n'
        b"    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--field',default='incarnation');p.add_argument('--language',default='mathematical_language');p.add_argument('--native',default='incarnation_omega');p.add_argument('--out');p.add_argument('--core-only',action='store_true');p.add_argument('command',choices=['selftest','compile','verify','run','audit','export']);p.add_argument('args',nargs='*');a=p.parse_args()\n"
        b"    if a.command=='selftest':need(not a.args);r=selftest(not a.core_only)\n"
        b'    else:\n'
        b'        f=Field(a.field,a.language)\n'
        b"        if a.command=='compile':need(len(a.args)==1);r=f.add(L.read(a.args[0]))\n"
        b"        elif a.command=='audit':need(not a.args);r=f.audit()\n"
        b'        else:\n'
        b"            need(len(a.args)==(1 if a.command=='export' else 2));c=L.read(a.args[0]);source=Path(a.args[1]).read_bytes() if a.command=='verify' else f.source(c['sha256']).read_bytes();verify(c,source,f.lang.good)\n"
        b"            if a.command=='verify':r={'verified':True,'source_sha256':c['source_sha256']}\n"
        b"            elif a.command=='run':r=run_ir(c['ir'],L.read(a.args[1]))\n"
        b'            else:r=export_native(c,source,f.lang.good,a.native)\n'
        b'    if a.out:L.save(a.out,r)\n'
        b'    print(json.dumps(r,sort_keys=True,indent=2))\n'
        b'\n'
        b"if __name__=='__main__':main()\n"
    ),
    # CornfieldLabs_13_Mathematical_Immortality.py
    13: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 13 Mathematical Immortality | The Driftless Archive\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# License: https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'"""Generational preservation, migration and exact identity replay.\n'
        b'\n'
        b'Based on Zero Phi Driftless Architectures and the Geometry of Persistence,\n'
        b'sections 7 and F: append-only corpus, invariant, deterministic replay, ridge\n'
        b'margin and hash ledger. A finite digital implementation, not literal immortality.\n'
        b'Uses native Engine 04 replay (which imports 01,02,03 and Omega Genesis).\n'
        b'No network, external prover, LLM or third-party dependency. Python 3.10+.\n'
        b'\n'
        b'Archive schema 1 stores lists; schema 2 stores maps keyed by native identity.\n'
        b'Both preserve the exact native envelope and generation objects. Migration never\n'
        b'rewrites the source capsule. Trusted external head IDs protect against silent\n'
        b'history substitution; hashes are not signatures or proof of authorship.\n'
        b'Native checkers must be trusted; run resource-intensive inputs with external\n'
        b'limits. One writer, local filesystem with hard-link support. Keep independent\n'
        b'backups of capsules, source versions and trusted head IDs.\n'
        b'\n'
        b'Commands (global --stack before command):\n'
        b'  selftest\n'
        b'  capture WORLD OUTPUT [--parent CAPSULE --parent-id HASH]\n'
        b'  verify CAPSULE --anchor HASH\n'
        b'  migrate CAPSULE OUTPUT --anchor HASH\n'
        b'  restore CAPSULE WORLD --anchor HASH\n'
        b'  history HEAD DIRECTORY --anchor HASH\n'
        b'  canaries BASELINE CURRENT --anchor HASH --current-anchor HASH\n'
        b'  demo DIRECTORY\n'
        b'\n'
        b'A verifier change is explicitly acknowledged by migrate. Replaying supported\n'
        b'old proofs under a trusted current verifier is required; unknown proof schemas\n'
        b'remain unavailable rather than being silently accepted. Migration here is of\n'
        b'archive schemas, not a claim to translate arbitrary native proof languages.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse, copy, hashlib, importlib.util, json, os, re, sys, tempfile\n'
        b'from fractions import Fraction as Q\n'
        b'from pathlib import Path\n'
        b'\n'
        b"VERSION='mathematical-immortality-1.0'\n"
        b'ROOT=Path(__file__).resolve().parent\n'
        b"ZERO='0'*64\n"
        b'class Invalid(ValueError): pass\n'
        b'\n'
        b"def need(ok,msg='invalid immortality evidence'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b"def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b"def digest(x): return hashlib.sha256(canon(x).encode('utf-8')).hexdigest()\n"
        b'def key(x):\n'
        b"    need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) is not None,'bad hash');return x\n"
        b'def seal(x): return dict(x,sha256=digest(x))\n'
        b'def unseal(x):\n'
        b"    need(type(x) is dict and x.get('sha256')==digest({k:v for k,v in x.items() if k!='sha256'}),'checksum mismatch')\n"
        b"def fields(x,names): need(type(x) is dict and set(x)==set(names.split()),'invalid fields')\n"
        b'def read(p):\n'
        b'    def pairs(items):\n'
        b'        d={}\n'
        b"        for k,v in items: need(k not in d,'duplicate key');d[k]=v\n"
        b'        return d\n'
        b"    def bad(s): raise Invalid('nonfinite JSON')\n"
        b"    return json.loads(Path(p).read_text(encoding='utf-8'),object_pairs_hook=pairs,parse_constant=bad)\n"
        b'def save(p,x):\n'
        b"    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);data=(canon(x)+'\\n').encode()\n"
        b"    if p.exists(): need(p.read_bytes()==data,'refuse overwrite');return\n"
        b'    fd,t=tempfile.mkstemp(dir=p.parent)\n'
        b'    try:\n'
        b"        with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())\n"
        b'        os.link(t,p)\n'
        b'    finally: os.unlink(t)\n'
        b'def load(stack):\n'
        b"    p=Path(stack).resolve()/'CornfieldLabs_04_Mathematical_Civilization.py'\n"
        b"    need(p.is_file(),'Engine 04 required')\n"
        b"    name='_immortality_civ_'+hashlib.sha256(p.read_bytes()).hexdigest()[:12]\n"
        b'    s=importlib.util.spec_from_file_location(name,p);need(s is not None and s.loader is not None)\n'
        b'    m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m\n'
        b'\n'
        b'def normalize(a,civ):\n'
        b'    """Parse both transport formats; validate IDs, exact envelope and metadata."""\n'
        b"    fields(a,'schema kind parent action objects generations invariant verifier_pins sha256');unseal(a)\n"
        b"    need(type(a['schema']) is int and a['schema'] in (1,2) and a['kind']=='driftless-capsule','unsupported capsule')\n"
        b"    key(a['parent']);key(a['invariant']);need(a['action'] in ('capture','migration'),'unknown transition')\n"
        b"    need(type(a['verifier_pins']) is dict and 'civilization' in a['verifier_pins'] and 'immortality' in a['verifier_pins'],'missing verifier pins')\n"
        b"    for k,v in a['verifier_pins'].items():need(k in (*civ.NATIVE,'civilization','immortality'),'unknown verifier');key(v)\n"
        b'    def convert(seq,idfn,check):\n'
        b'        out={}\n'
        b"        if a['schema']==1:\n"
        b'            need(type(seq) is list);pairs=((idfn(x),x) for x in seq)\n'
        b'        else:\n'
        b'            need(type(seq) is dict);pairs=seq.items()\n'
        b'        for k,x in pairs:\n'
        b"            key(k);check(x);need(k==idfn(x) and k not in out,'duplicate or wrong identity');out[k]=x\n"
        b'        return out\n'
        b"    objects=convert(a['objects'],lambda x:x['id'],civ.envelope)\n"
        b"    epochs=convert(a['generations'],lambda x:x['sha256'],civ.epoch_schema)\n"
        b"    need(a['invariant']==invariant(objects,epochs),'invariant mismatch')\n"
        b"    need(all(set(o['dependencies'])<=objects.keys() for o in objects.values()),'missing object dependency')\n"
        b"    need(all(set(e['parents'])<=epochs.keys() and set(e['members'])<=objects.keys() for e in epochs.values()),'missing epoch ancestry')\n"
        b"    need(all(set(e['members'])>=set(objects[k]['dependencies']) for e in epochs.values() for k in e['members']),'epoch closure failure')\n"
        b'    return objects,epochs\n'
        b'\n'
        b'def invariant(objects,epochs):\n'
        b'    # Identifiers AND full content hash: a proof record cannot silently change\n'
        b'    # even if a native identifier were reused. Canonical order is independent\n'
        b'    # of physical serialization and archive format.\n'
        b"    return digest({'objects':[[k,digest(v)] for k,v in sorted(objects.items())],\n"
        b"                   'generations':[[k,digest(v)] for k,v in sorted(epochs.items())]})\n"
        b'def pins(reg,objects):\n'
        b'    # Registry may have loaded unused modules; restrict the receipt to actual\n'
        b'    # engines present, plus the two archive verifiers.\n'
        b"    used={x['engine'] for x in objects.values()}-{'bridge'}\n"
        b'    p=reg.fingerprints(used)\n'
        b"    return {**{k:v for k,v in p.items() if k in used or k=='civilization'},\n"
        b"            'immortality':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}\n"
        b'def replay(a,civ,reg,anchor,allow_change=False):\n'
        b"    need(a.get('sha256')==key(anchor),'trusted anchor mismatch')\n"
        b'    objects,epochs=normalize(a,civ)\n'
        b'    current=pins(reg,objects)\n'
        b"    need(allow_change or a['verifier_pins']==current,'verifier changed: use explicit migration')\n"
        b"    good,bad=civ.replay(objects,{},lambda x:x['dependencies'],reg.verify)\n"
        b'    def epoch(e,parents):\n'
        b"        members=set(e['members']);need(members<=good.keys(),'invalid epoch member')\n"
        b"        for p in e['parents']: need(set(parents[p]['members'])<=members,'lost parent member')\n"
        b"    eg,eb=civ.replay(epochs,{},lambda e:e['parents'],epoch)\n"
        b"    need(not bad and not eb,'native replay failed: '+str({'objects':bad,'epochs':eb}))\n"
        b'    return good,eg,current\n'
        b'\n'
        b"def capsule(objects,epochs,p,previous=ZERO,action='capture',schema=2):\n"
        b'    need(schema in (1,2));key(previous)\n'
        b"    return seal({'schema':schema,'kind':'driftless-capsule','parent':previous,'action':action,\n"
        b"                 'objects':objects if schema==2 else [v for k,v in sorted(objects.items())],\n"
        b"                 'generations':epochs if schema==2 else [v for k,v in sorted(epochs.items())],\n"
        b"                 'invariant':invariant(objects,epochs),'verifier_pins':p})\n"
        b'def extends(old,new,civ):\n'
        b'    a,b=normalize(old,civ);c,d=normalize(new,civ)\n'
        b"    need(new['parent']==old['sha256'],'broken ledger link')\n"
        b"    need(all(k in c and c[k]==v for k,v in a.items()) and all(k in d and d[k]==v for k,v in b.items()),'nonmonotone history')\n"
        b"    if new['action']=='migration':need(a==c and b==d and old['invariant']==new['invariant'],'migration changed knowledge')\n"
        b'    return True\n'
        b'\n'
        b'def capture(world,civ,reg,old=None,anchor=None,schema=2):\n'
        b"    world.scan();need(not world.bad and not world.bad_generations and not world.degraded,'world is degraded')\n"
        b"    a=capsule(world.good,world.generations,pins(reg,world.good),old['sha256'] if old else ZERO,schema=schema)\n"
        b'    if old: replay(old,civ,reg,anchor);extends(old,a,civ)\n'
        b"    replay(a,civ,reg,a['sha256']);return a\n"
        b'\n'
        b'def migrate(old,civ,reg,anchor):\n'
        b'    objects,epochs,current=replay(old,civ,reg,anchor,allow_change=True)\n'
        b"    a=capsule(objects,epochs,current,old['sha256'],'migration',2);extends(old,a,civ)\n"
        b"    replay(a,civ,reg,a['sha256']);return a\n"
        b'\n'
        b'def history(head,directory,civ,reg,anchor):\n'
        b'    """Verify historical content under current trusted checkers, with explicit\n'
        b'    allowance for old recorded verifier pins. Final head must use current pins."""\n'
        b"    need(head['sha256']==key(anchor));seen=set();chain=[];a=head\n"
        b'    replay(head,civ,reg,anchor)\n'
        b'    while True:\n'
        b"        k=a['sha256'];need(k not in seen,'ledger cycle');seen.add(k);chain.append(k)\n"
        b"        if a['parent']==ZERO:need(a['action']=='capture','migration without parent');break\n"
        b"        p=read(Path(directory)/(key(a['parent'])+'.json'));replay(p,civ,reg,a['parent'],allow_change=True);extends(p,a,civ);a=p\n"
        b'    return list(reversed(chain))\n'
        b'\n'
        b'def restore(a,world,civ,reg,anchor):\n'
        b'    o,e,_=replay(a,civ,reg,anchor);return world.stage(list(o.values()),list(e.values()))\n'
        b'\n'
        b'def tokens(x):\n'
        b'    # Fixed structural features; no changing embeddings or trainable weights.\n'
        b'    if type(x) is dict:\n'
        b'        for k,v in sorted(x.items()):\n'
        b"            if k not in ('sha256','evidence','dependencies','metrics','version'):\n"
        b"                yield 'key:'+k;yield from tokens(v)\n"
        b'    elif type(x) is list:\n'
        b'        for v in x:yield from tokens(v)\n'
        b'    elif type(x) is str:\n'
        b"        if not re.fullmatch('[0-9a-f]{64}',x):yield 'word:'+x\n"
        b"    elif type(x) is int:yield 'integer:'+str(x)\n"
        b"def features(a):return frozenset(['engine:'+a['engine'],*tokens(a['payload'].get('job',a['payload']))])\n"
        b'def similarity(q,x):return Q(len(q&x),len(q|x)) if q|x else Q(1)\n'
        b'def rank(q,objects,anchor=None,rho=Q(0)):\n'
        b'    return sorted(((similarity(q,features(a))+(rho if k==anchor else 0),k) for k,a in objects.items()),key=lambda x:(-x[0],x[1]))\n'
        b'def drift_report(old,new):\n'
        b'    """Single-target ridge (not merely a ridge set). A strict margin and target\n'
        b'    availability are required. Jaccard is bounded by 1, so rho=1/100+1-s0\n'
        b'    gives strict separation from every non-target, even unseen competitors.\n'
        b"    Baseline queries are fixed from each historical object's structure; ties\n"
        b'    at baseline are resolved lexicographically, independently of insertion."""\n'
        b"    need(bool(old),'empty canary corpus');rows=[];raw_drift=anchored_drift=missing=0;flux=Q(0)\n"
        b'    for k,a in sorted(old.items()):\n'
        b'        q=features(a);b=rank(q,old);s0,target=b[0]\n'
        b'        raw=rank(q,new);raw_winner=raw[0][1] if raw else None\n'
        b'        raw_drift+=raw_winner!=target\n'
        b'        if raw:flux=max(flux,abs(raw[0][0]-s0))\n'
        b'        rho=1-s0+Q(1,100);anchored=rank(q,new,target,rho)\n'
        b'        available=target in new and new[target]==old[target]\n'
        b'        winner=anchored[0][1] if anchored and available else None\n'
        b'        if available:\n'
        b"            need(winner==target,'strict ridge margin violated')\n"
        b'            gap=anchored[0][0]-(anchored[1][0] if len(anchored)>1 else Q(0));need(gap>0)\n'
        b'        else:missing+=1;gap=None\n'
        b'        anchored_drift+=winner!=target\n'
        b"        rows.append({'canary':k,'baseline':target,'raw':raw_winner,'anchored':winner,'rho':str(rho),'strict_margin':str(gap) if gap is not None else None,'available':available})\n"
        b'    n=len(rows)\n'
        b"    return {'canaries':n,'raw_identity_drift':str(Q(raw_drift,n)),'anchored_identity_drift':str(Q(anchored_drift,n)),\n"
        b"            'raw_max_score_flux':str(flux) if new else None,'missing_targets':missing,'rows':rows,\n"
        b"            'note':'retrieval stability is not mathematical validity; native replay is required first'}\n"
        b'\n'
        b'def reject(fn):\n'
        b'    try:fn()\n'
        b'    except (ValueError,TypeError,KeyError,AttributeError,OSError):return 1\n'
        b"    raise AssertionError('invalid input accepted')\n"
        b'\n'
        b'def selftest(civ,reg):\n'
        b"    with tempfile.TemporaryDirectory(prefix='immortality-') as t:\n"
        b"        t=Path(t);w=civ.World(t/'world',reg);r=civ.demo(w)\n"
        b"        a=capture(w,civ,reg,schema=1);o,e,_=replay(a,civ,reg,a['sha256']);b=migrate(a,civ,reg,a['sha256']);need(a['invariant']==b['invariant']);need(normalize(a,civ)==normalize(b,civ))\n"
        b'        # Simulate historical checker fingerprint change, without claiming a new\n'
        b'        # mathematical verifier was installed. Explicit migration must replay.\n'
        b"        stale=copy.deepcopy(a);stale.pop('sha256');stale['verifier_pins']['immortality']=ZERO;stale=seal(stale)\n"
        b"        rejected=reject(lambda:replay(stale,civ,reg,stale['sha256']));fresh=migrate(stale,civ,reg,stale['sha256']);need(fresh['invariant']==a['invariant'])\n"
        b"        h=reg.module('hidden');j={'n':4,'constraints':[h.parity_constraint(3,0),h.parity_constraint(12,1)]};proof=h.discover(j);extra=civ.wrap('hidden',{'job':j,'proof':proof});need(extra['id'] not in w.good);w.stage([extra]);w.snapshot('Next harvest',[r['generation']],[extra['id']]);c=capture(w,civ,reg,b,b['sha256']);\n"
        b"        for cap in (a,b,c):save(t/(cap['sha256']+'.json'),cap)\n"
        b"        chain=history(c,t,civ,reg,c['sha256']);need(chain==[a['sha256'],b['sha256'],c['sha256']]);d=migrate(c,civ,reg,c['sha256']);save(t/(d['sha256']+'.json'),d);need(len(history(d,t,civ,reg,d['sha256']))==4)\n"
        b"        second=civ.World(t/'restored',reg);result=restore(d,second,civ,reg,d['sha256']);need(second.good==w.good and second.generations==w.generations);need(restore(d,second,civ,reg,d['sha256'])['added']==0)\n"
        b"        drift=drift_report(o,w.good);need(drift['anchored_identity_drift']=='0');missing=drift_report(o,{});need(missing['missing_targets']==len(o))\n"
        b'        # Isolated retrieval unit test: two deliberately equal-feature items.\n'
        b'        # Their IDs are synthetic, not proof records or admitted theorems.\n'
        b"        sample={'engine':'concept','payload':{'job':{'kind':'definition'}}}\n"
        b"        tie=drift_report({'b'*64:sample},{'a'*64:sample,'b'*64:sample})\n"
        b"        need(tie['raw_max_score_flux']=='0' and tie['raw_identity_drift']=='1' and tie['anchored_identity_drift']=='0')\n"
        b'        # Resealed modifications, lost historical objects and falsely asserted\n'
        b'        # migration invariants cannot pass native replay and lineage validation.\n'
        b'        rejected+=reject(lambda:replay(d,civ,reg,ZERO));\n'
        b"        for field,value in [('schema',99),('invariant',ZERO),('parent','invalid'),('kind','fake')]:\n"
        b"            bad=copy.deepcopy(d);bad.pop('sha256');bad[field]=value;bad=seal(bad);rejected+=reject(lambda:replay(bad,civ,reg,bad['sha256']))\n"
        b'        for k in sorted(o):\n'
        b"            bad=copy.deepcopy(d);bad.pop('sha256');bad['objects'][k]['dependencies']=['0'*64];bad['objects'][k].pop('sha256');bad['objects'][k]=seal(bad['objects'][k]);bad['invariant']=invariant(bad['objects'],bad['generations']);bad=seal(bad);rejected+=reject(lambda:replay(bad,civ,reg,bad['sha256']))\n"
        b"        lost=capsule({}, {},pins(reg,{}),c['sha256']);rejected+=reject(lambda:extends(c,lost,civ));fake=capsule(w.good,w.generations,pins(reg,w.good),a['sha256'],'migration');rejected+=reject(lambda:extends(a,fake,civ))\n"
        b'        # Native quarantine must not be bypassed by stable archive identity.\n'
        b"        k=r['definition'];p=second.objects/(k+'.json');raw=p.read_bytes();p.write_text('{broken');second.scan();bad_count=len(second.bad);need(bad_count>1);need(r['spectral_count']['id'] in second.good);rejected+=reject(lambda:capture(second,civ,reg));p.write_bytes(raw);second.scan();need(second.good==w.good)\n"
        b"        return {'version':VERSION,'status':'PASS','native_objects_initial':len(o),'native_objects_final':len(w.good),'native_generations_final':len(w.generations),'archive_generations':len(history(d,t,civ,reg,d['sha256'])),'schema_migration_identity':'PASS','stale_fingerprint_simulation':'PASS','restored_objects':result['added'],'idempotent_restore':'PASS','native_replay':'PASS','canaries':drift['canaries'],'raw_identity_drift':drift['raw_identity_drift'],'anchored_identity_drift':drift['anchored_identity_drift'],'missing_targets_detected':missing['missing_targets'],'equal_score_rival_control':{'raw_score_flux':tie['raw_max_score_flux'],'raw_drift':tie['raw_identity_drift'],'anchored_drift':tie['anchored_identity_drift']},'native_quarantined':bad_count,'rejected_attacks':rejected,'recovery':'PASS','scope':'finite digital archive, native Engine 04 supported proof types; no literal immortality or universal verifier migration'}\n"
        b'\n'
        b'def main(argv=None):\n'
        b"    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('--stack',default=str(ROOT));s=p.add_subparsers(dest='cmd',required=True);s.add_parser('selftest');q=s.add_parser('capture');q.add_argument('world');q.add_argument('output');q.add_argument('--parent');q.add_argument('--parent-id');q.add_argument('--schema',type=int,choices=(1,2),default=2)\n"
        b"    for name in ('verify','migrate','restore','history'):\n"
        b"        q=s.add_parser(name);q.add_argument('capsule');q.add_argument('--anchor',required=True)\n"
        b"        if name!='verify':q.add_argument({'migrate':'output','restore':'world','history':'directory'}[name])\n"
        b"    q=s.add_parser('canaries');q.add_argument('baseline');q.add_argument('current');q.add_argument('--anchor',required=True);q.add_argument('--current-anchor',required=True);q=s.add_parser('demo');q.add_argument('directory');args=p.parse_args(argv);civ=load(args.stack)\n"
        b'    with civ.Registry(args.stack) as reg:\n'
        b"        if args.cmd=='selftest':out=selftest(civ,reg)\n"
        b"        elif args.cmd=='capture':\n"
        b"            need(bool(args.parent)==bool(args.parent_id),'parent and anchor must be paired');a=capture(civ.World(args.world,reg),civ,reg,read(args.parent) if args.parent else None,args.parent_id,args.schema);save(args.output,a);out={'sha256':a['sha256'],'invariant':a['invariant']}\n"
        b"        elif args.cmd=='verify':\n"
        b"            a=read(args.capsule);o,e,_=replay(a,civ,reg,args.anchor);out={'status':'VERIFIED','objects':len(o),'generations':len(e),'invariant':a['invariant']}\n"
        b"        elif args.cmd=='migrate':\n"
        b"            a=migrate(read(args.capsule),civ,reg,args.anchor);save(args.output,a);out={'sha256':a['sha256'],'parent':a['parent'],'invariant':a['invariant']}\n"
        b"        elif args.cmd=='restore':out=restore(read(args.capsule),civ.World(args.world,reg),civ,reg,args.anchor)\n"
        b"        elif args.cmd=='history':out={'chain':history(read(args.capsule),args.directory,civ,reg,args.anchor)}\n"
        b"        elif args.cmd=='canaries':\n"
        b'            a,_,_=replay(read(args.baseline),civ,reg,args.anchor,allow_change=True);b,_,_=replay(read(args.current),civ,reg,args.current_anchor);out=drift_report(a,b)\n'
        b'        else:\n'
        b"            d=Path(args.directory);need(not d.exists() or not any(d.iterdir()),'demo directory must be empty');w=civ.World(d/'world',reg);civ.demo(w);a=capture(w,civ,reg,schema=1);b=migrate(a,civ,reg,a['sha256']);\n"
        b"            for x in (a,b):save(d/(x['sha256']+'.json'),x)\n"
        b"            out={'head':b['sha256'],'invariant':b['invariant'],'chain':history(b,d,civ,reg,b['sha256'])}\n"
        b'        print(json.dumps(out,indent=2,sort_keys=True));return 0\n'
        b"if __name__=='__main__':raise SystemExit(main())\n"
    ),
    # CornfieldLabs_14_Cognitive_Matter.py
    14: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 14 Cognitive Matter | Geometry, Memory and Mathematical Proof\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow.\n'
        b'"""Cognitive Matter 1.0: error-correcting physical selectors and spectral inference.\n'
        b'\n'
        b'A new layer for the existing four-sheet CornfieldLabs Spectral Computer.\n'
        b'No external theorem prover, neural network or network service. The mathematical\n'
        b'core uses standard-library Python 3.10+ and native Engine 07. Real serial I/O\n'
        b'requires optional pyserial and the existing Pico firmware (not modified).\n'
        b'\n'
        b'MATHEMATICS\n'
        b'-----------\n'
        b'Four independent four-position detents hold symbols in GF(4). With w^2=w+1,\n'
        b'encode two symbols a,b as (a,b,a+b,a+w*b). Any nonzero difference has at most\n'
        b'one zero coordinate: if a or b vanishes this follows immediately; otherwise\n'
        b'both a+b and a+w*b cannot vanish. Thus the code has minimum distance 3.\n'
        b'It corrects one changed sheet (one symbol), or two known erasures. With mixed\n'
        b'errors/erasures use the sufficient uniqueness condition 2e+s<3. Two unknown\n'
        b'errors can miscorrect. A trusted expected slot, if supplied, is checked\n'
        b'against the raw observation and cannot be replaced by nearest-neighbor logic.\n'
        b'There is no claim of unlimited retention or independent physical read errors.\n'
        b'\n'
        b'For local detent centers g_i and q_i in their basin, use the discrete ideal\n'
        b"hold model q'_i = g_i + lambda*(q_i-g_i), 0<=lambda<1. This is a sampled\n"
        b'version of an overdamped harmonic well; U=1/2 sum (q_i-g_i)^2 decreases by\n'
        b'lambda^2 each step. If |q_i-g_i|<1/2, nearest detent remains g_i forever under\n'
        b'this unforced model. No global optimization drive is applied in HOLD. This\n'
        b'is not a model of actual switch wear, thermal escape or cross-sheet coupling.\n'
        b'\n'
        b'A four-sheet codeword selects one of sixteen slots in a separately stored\n'
        b'content-addressed book. The book contains native Engine 07 parity/graph jobs\n'
        b'and proofs. Its SHA-256 root must be supplied from a trusted source. Each\n'
        b'proof is replayed using Engine 07, not accepted because of a hash or a physical\n'
        b'reading. Slot contents remain digital; 4 payload bits do not store a theorem.\n'
        b'The physical device cannot authenticate ownership or select the intended\n'
        b'slot absent a trusted expected slot or another independent check.\n'
        b'\n'
        b'For an exactly verified histogram H(v), let p_v=H(v)/sum(H). A rational\n'
        b'spectral observable Z(z)=sum p_v z^v, 0<=z<=1, is accumulated in four-channel\n'
        b'batches. For z=0, 0^0=1, so Z(0)=H(0)/2^n. The exact Jones hinge is H(0),\n'
        b'not the analog output. The host computes weights and rounds to 16-bit duty.\n'
        b'The ideal model quantizes the average to 12-bit ADC; summing B batches gives\n'
        b'an absolute error bound N/(2*65535)+2B/4095 for N populated bin positions.\n'
        b'Real PWM resolution and ADC behavior are unmeasured. `calibrate` obtains\n'
        b'reference observations only, not a guaranteed error bound. Physical\n'
        b'measurements have NO proof authority. An interval from an ideal simulation\n'
        b'is not a physical guarantee. Rare nonzero weights may fall below resolution.\n'
        b'\n'
        b'HARDWARE\n'
        b'--------\n'
        b'Reuse OMEGA_GENESIS_PHYSICAL_GUIDE.md and OMEGA_GENESIS_PICO_FIRMWARE.py from\n'
        b'Omega Genesis. Four manual detents on GP0..15; PWM GP16..19; ADC GP26.\n'
        b'Use the existing USB-powered low-voltage design only. Disconnect USB before\n'
        b'wiring. No automatic mechanical actuators. READ returns four detent symbols;\n'
        b'SUM d0 d1 d2 d3 returns ADC observations. Serial backend is optional.\n'
        b'The program never writes to GPIO or installs firmware automatically.\n'
        b'\n'
        b'Example commands (run from the CornfieldLabs repository):\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py selftest\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py demo --out book.json\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py prepare JOB.json --slot 5 --out book.json\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py verify book.json --anchor BOOK_HASH\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py encode 5\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py decode 1 1 0 3\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py scan book.json --anchor BOOK_HASH --expected 5 --sheets 1 1 0 3\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py scan book.json --anchor BOOK_HASH --expected 5 --port /dev/ttyACM0\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py measure book.json --anchor BOOK_HASH --slot 5 --z 1/2\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py measure book.json --anchor BOOK_HASH --slot 5 --z 1/2 --port /dev/ttyACM0\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py calibrate [--port /dev/ttyACM0]\n'
        b'  python CornfieldLabs_14_Cognitive_Matter.py geometry 5 --steps 12\n'
        b'Omit --port to simulate; never interpret simulation as measured hardware.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse, copy, hashlib, importlib.util, itertools, json, math, random, sys\n'
        b'from fractions import Fraction as Q\n'
        b'from pathlib import Path\n'
        b'\n'
        b"VERSION = 'cognitive-matter-1.0'\n"
        b'ROOT = Path(__file__).resolve().parent\n'
        b'class Invalid(ValueError): pass\n'
        b'\n'
        b"def need(ok, msg='invalid input or evidence'):\n"
        b'    if not ok: raise Invalid(msg)\n'
        b'def integer(x, lo, hi):\n'
        b"    need(type(x) is int and lo <= x <= hi, 'integer out of range'); return x\n"
        b"def fields(x, names): need(type(x) is dict and set(x)==set(names.split()), 'invalid fields')\n"
        b"def canon(x): return json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False)\n"
        b'def digest(x): return hashlib.sha256(canon(x).encode()).hexdigest()\n'
        b'def seal(x): return dict(x, sha256=digest(x))\n'
        b"def unseal(x): need(type(x) is dict and x.get('sha256')==digest({k:v for k,v in x.items() if k!='sha256'}), 'checksum mismatch')\n"
        b'def read(path):\n'
        b'    def pairs(p):\n'
        b'        d={}\n'
        b"        for k,v in p: need(k not in d, 'duplicate JSON key'); d[k]=v\n"
        b'        return d\n'
        b"    def bad(s): raise Invalid('nonfinite JSON')\n"
        b"    return json.loads(Path(path).read_text(encoding='utf8'), object_pairs_hook=pairs, parse_constant=bad)\n"
        b'def write(path,x):\n'
        b"    with Path(path).open('x',encoding='utf8') as f: f.write(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\\n')\n"
        b'def rat(x):\n'
        b"    need(type(x) in (int,str) or isinstance(x,Q),'rational required'); return Q(x)\n"
        b'def native(stack):\n'
        b"    p=Path(stack)/'CornfieldLabs_07_Cross_Domain_Resonance.py';need(p.is_file(),'native Engine 07 required')\n"
        b"    h=hashlib.sha256(p.read_bytes()).hexdigest(); name='_cognitive_resonance_'+h[:12]\n"
        b'    if name not in sys.modules:\n'
        b'        spec=importlib.util.spec_from_file_location(name,p);need(spec is not None and spec.loader is not None)\n'
        b'        m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)\n'
        b'    return sys.modules[name],h\n'
        b'\n'
        b'# GF(4) with polynomial basis 1,w; multiply by w modulo w^2+w+1.\n'
        b'def times_w(b):\n'
        b'    integer(b,0,3); return ((b<<1)&3) ^ (3 if b&2 else 0)\n'
        b'def encode(slot):\n'
        b'    integer(slot,0,15); a,b=divmod(slot,4);return [a,b,a^b,a^times_w(b)]\n'
        b'CODE=tuple(tuple(encode(i)) for i in range(16))\n'
        b'def observed(sheets):\n'
        b"    need(type(sheets) in (list,tuple) and len(sheets)==4,'four sheets required')\n"
        b'    for a in sheets:\n'
        b'        if a is not None: integer(a,0,3)\n'
        b'    return list(sheets)\n'
        b'def errors(a,b): return sum(x is not None and x!=y for x,y in zip(a,b))\n'
        b'def decode(sheets,expected=None):\n'
        b'    s=observed(sheets); erasures=s.count(None)\n'
        b'    candidates=[i for i,c in enumerate(CODE) if 2*errors(s,c)+erasures<3]\n'
        b'    if expected is not None:\n'
        b'        integer(expected,0,15)\n'
        b"        need(candidates==[expected],'reading does not support trusted expected slot')\n"
        b'    if len(candidates)!=1:\n'
        b"        return {'status':'UNRESOLVED','raw':s,'erasures':erasures,'slot':None,'proof_authority':False}\n"
        b'    i=candidates[0];e=errors(s,CODE[i])\n'
        b"    return {'status':'EXACT' if e==0 and erasures==0 else 'CORRECTED','raw':s,'erasures':erasures,'errors':e,'slot':i,'codeword':encode(i),'expected_checked':expected is not None,'proof_authority':False}\n"
        b'\n'
        b'def field_certificate():\n'
        b'    # Checker below independently enumerates all pairs and every observation.\n'
        b"    return seal({'version':VERSION,'codewords':[list(x) for x in CODE], 'minimum_distance':3,'payload_bits':4,'sheets':4})\n"
        b'def verify_field(p):\n'
        b'    try:\n'
        b"        fields(p,'version codewords minimum_distance payload_bits sheets sha256');unseal(p)\n"
        b"        need(p['version']==VERSION and p['payload_bits']==4 and p['sheets']==4)\n"
        b'        # independent table for multiplication by w\n'
        b'        expected=[[a,b,a^b,a^[0,2,3,1][b]] for a in range(4) for b in range(4)]\n'
        b"        need(canon(p['codewords'])==canon(expected));d=min(sum(a!=b for a,b in zip(x,y)) for x,y in itertools.combinations(expected,2))\n"
        b"        return type(p['minimum_distance']) is int and d==p['minimum_distance']==3\n"
        b'    except (Invalid,ValueError,TypeError,KeyError,IndexError):return False\n'
        b'\n'
        b'def geometry(slot,delta=None,steps=12,lam=Q(1,2)):\n'
        b'    g=encode(slot);lam=rat(lam);need(0<=lam<1);integer(steps,0,10000)\n'
        b'    delta=[Q(49,100),Q(-49,100),Q(1,3),Q(-1,3)] if delta is None else [rat(x) for x in delta]\n'
        b"    need(len(delta)==4 and all(abs(d)<Q(1,2) for d in delta),'outside certified local basin')\n"
        b'    q=[Q(x)+d for x,d in zip(g,delta)];U0=sum(d*d for d in delta)/2\n'
        b'    for _ in range(steps):q=[Q(x)+lam*(y-x) for x,y in zip(g,q)]\n'
        b'    U=sum((y-x)**2 for x,y in zip(g,q))/2\n'
        b"    need(U==U0*lam**(2*steps) and [round(x) for x in q]==g,'local invariant failed')\n"
        b"    return {'mode':'IDEAL_LOCAL_MODEL','global_drive':0,'slot':slot,'centers':g,'positions':list(map(str,q)),'energy_initial':str(U0),'energy_final':str(U),'lambda':str(lam),'steps':steps,'decoded':decode([round(x) for x in q],slot),'physical_validation':'NOT_PERFORMED'}\n"
        b'\n'
        b'# Verified digital memory book. A physical slot is a selector, not a proof.\n'
        b'def book(jobs,mod,pin,width=16):\n'
        b'    need(type(jobs) is dict and 0<len(jobs)<=16)\n'
        b'    entries={}\n'
        b'    for i,j in sorted(jobs.items()):\n'
        b'        integer(i,0,15);p=mod.prove(j,width);need(mod.verify(j,p,width))\n'
        b"        entries[str(i)]={'job':j,'proof':p}\n"
        b"    return seal({'version':VERSION,'native_source_sha256':pin,'code':field_certificate(),'entries':entries})\n"
        b'def verify_book(b,anchor,mod,pin,width=16):\n'
        b"    fields(b,'version native_source_sha256 code entries sha256');unseal(b)\n"
        b"    need(type(anchor) is str and len(anchor)==64 and b['sha256']==anchor,'trusted book root required')\n"
        b"    need(b['version']==VERSION and b['native_source_sha256']==pin and verify_field(b['code']),'verifier or code changed')\n"
        b"    need(type(b['entries']) is dict and 0<len(b['entries'])<=16)\n"
        b"    for i,r in b['entries'].items():\n"
        b"        need(i in {str(x) for x in range(16)},'invalid slot');fields(r,'job proof')\n"
        b"        need(mod.verify(r['job'],r['proof'],width),'native proof rejected')\n"
        b'    return True\n'
        b'def resolve(b,anchor,sheets,mod,pin,expected=None,width=16):\n'
        b'    verify_book(b,anchor,mod,pin,width);d=decode(sheets,expected)\n'
        b"    if d['slot'] is None or str(d['slot']) not in b['entries']:\n"
        b"        return {'selection':d,'status':'UNRESOLVED','proof_authority':False}\n"
        b"    r=b['entries'][str(d['slot'])];p=r['proof']\n"
        b"    return {'selection':d,'status':'DIGITALLY_VERIFIED','job_sha256':p['job_sha256'],'native_proof_sha256':p['sha256'],'book_sha256':anchor,'model_count':p['count'],'jones_hinge':p['histogram'][0],'physical_proof_authority':False}\n"
        b'\n'
        b'# Original firmware protocol: no automatic writes to mechanical selectors.\n'
        b'class MockBoard:\n'
        b"    mode='SIMULATED'\n"
        b'    def __init__(self,sheets=None):self.sheets=encode(0) if sheets is None else observed(sheets);self.commands=[]\n'
        b'    def command(self,cmd):\n'
        b'        self.commands.append(cmd);p=cmd.split()\n'
        b"        if p==['READ']:return {'sheets':self.sheets,'mode':'simulated-detent-read'}\n"
        b"        need(len(p)==5 and p[0]=='SUM');d=[integer(int(x),0,65535) for x in p[1:]]\n"
        b"        a=round(Q(4095*sum(d),4*65535));return {'adc_mean':float(Q(a*65535,4095)),'adc_min':float(Q(a*65535,4095)),'adc_max':float(Q(a*65535,4095)),'samples':64,'mode':'simulated-ideal-sum','ideal_adc_code':a}\n"
        b'class SerialBoard:\n'
        b"    mode='PHYSICAL_UNCALIBRATED'\n"
        b'    def __init__(self,port):self.port=port\n'
        b'    def command(self,cmd):\n'
        b'        import serial\n'
        b'        with serial.Serial(self.port,115200,timeout=3) as s:\n'
        b"            s.reset_input_buffer();s.write((cmd+'\\n').encode('ascii'));s.flush()\n"
        b'            for _ in range(8):\n'
        b"                line=s.readline().decode('ascii',errors='replace').strip()\n"
        b"                if line.startswith('OK '):return json.loads(line[3:])\n"
        b"                if line.startswith('ERR '):raise Invalid(line)\n"
        b"        raise Invalid('no valid board response')\n"
        b'def read_detents(board):\n'
        b"    r=board.command('READ');s=observed(r['sheets']);need(all(x is not None for x in s),'board must return stable detents');return s\n"
        b'\n'
        b'def spectral_plan(h,z):\n'
        b'    need(type(h) is list and h and all(type(v) is int and v>=0 for v in h) and sum(h)>0)\n'
        b"    z=rat(z);need(0<=z<=1,'z must be in [0,1]');N=sum(h)\n"
        b'    w=[Q(v,N)*z**i for i,v in enumerate(h)];d=[round(65535*x) for x in w]\n'
        b'    blocks=[(d[i:i+4]+[0]*4)[:4] for i in range(0,len(d),4)]\n'
        b'    bound=Q(len(d),2*65535)+Q(2*len(blocks),4095)\n'
        b"    return {'z':str(z),'histogram':h,'exact':str(sum(w)),'duties':blocks,'ideal_error_bound':str(bound)}\n"
        b'def observe_sum(board,block):\n'
        b'    need(type(block) is list and len(block)==4);[integer(d,0,65535) for d in block]\n'
        b"    r=board.command('SUM '+' '.join(map(str,block)))\n"
        b"    for k in ('adc_mean','adc_min','adc_max'):\n"
        b"        need(type(r[k]) in (int,float) and math.isfinite(r[k]) and 0<=r[k]<=65535,'invalid ADC reading')\n"
        b"    need(r['adc_min']<=r['adc_mean']<=r['adc_max'] and type(r['samples']) is int and r['samples']>0,'invalid ADC summary')\n"
        b"    if board.mode=='SIMULATED':\n"
        b"        a=integer(r['ideal_adc_code'],0,4095);need(a==round(Q(4095*sum(block),4*65535)),'invalid simulated ADC code');v=Q(4*a,4095)\n"
        b"    else:v=4*Q(str(r['adc_mean']))/65535\n"
        b'    return r,v\n'
        b'\n'
        b'def measure(b,anchor,slot,z,board,mod,pin,width=16):\n'
        b"    verify_book(b,anchor,mod,pin,width);integer(slot,0,15);need(str(slot) in b['entries'],'empty slot');p=b['entries'][str(slot)]['proof']\n"
        b"    plan=spectral_plan(p['histogram'],z);samples=[];total=Q(0)\n"
        b"    for d in plan['duties']:\n"
        b'        r,v=observe_sum(board,d);samples.append(r);total+=v\n'
        b"    exact=Q(plan['exact']);bound=Q(plan['ideal_error_bound']);error=abs(total-exact)\n"
        b"    if board.mode=='SIMULATED':need(error<=bound,'ideal quantization bound violated')\n"
        b"    return {'mode':board.mode,'book_sha256':anchor,'slot':slot,'plan':plan,'observations':samples,'estimated_Z':str(total),'absolute_discrepancy':str(error),'ideal_bound_pass':error<=bound if board.mode=='SIMULATED' else None,'physical_error_bound':None,'digital_model_count':p['count'],'jones_hinge':p['histogram'][0],'physical_proof_authority':False,'physical_validation':'NOT_PERFORMED' if board.mode=='SIMULATED' else 'OBSERVATIONS_ONLY'}\n"
        b'\n'
        b'def calibration(board):\n'
        b'    # Zero, individual half/full-scale channels, and combinations. Diagnostic only.\n'
        b'    blocks=[[0]*4,[32768]*4,[65535]*4]\n'
        b'    for i in range(4):\n'
        b'        for d in (16384,32768,65535):\n'
        b'            a=[0]*4;a[i]=d;blocks.append(a)\n'
        b'    out=[]\n'
        b'    for d in blocks:\n'
        b"        r,v=observe_sum(board,d);ref=Q(sum(d),65535);out.append({'duties':d,'reading':r,'scaled_sum':str(v),'ideal_pre_adc':str(ref),'discrepancy':str(v-ref)})\n"
        b"    return {'mode':board.mode,'reference_observations':out,'guaranteed_physical_error_bound':None,'proof_authority':False}\n"
        b'\n'
        b'def demo_jobs(mod):\n'
        b"    graph=mod.example();bad=copy.deepcopy(graph);bad['rhs'][-1]=1\n"
        b"    return {0:{'kind':'parity','n':3,'rows':[[0,1],[1,2]],'rhs':[0,0]},5:graph,10:bad,15:mod.graph(5,[(0,1),(1,2),(2,3),(3,4),(0,4)])}\n"
        b'def reject(fn):\n'
        b'    try:fn()\n'
        b'    except (Invalid,ValueError,TypeError,KeyError,IndexError):return 1\n'
        b"    raise AssertionError('invalid evidence accepted')\n"
        b'\n'
        b'def selftest(mod,pin,width=16):\n'
        b'    need(verify_field(field_certificate()));pairs=0\n'
        b'    for a,b in itertools.combinations(CODE,2):need(errors(a,b)>=3);pairs+=1\n'
        b'    single=erasure=0\n'
        b'    for i,c in enumerate(CODE):\n'
        b"        need(decode(list(c),i)['slot']==i)\n"
        b'        for k in range(4):\n'
        b'            for x in range(4):\n'
        b'                if x==c[k]:continue\n'
        b"                s=list(c);s[k]=x;need(decode(s,i)['slot']==i);single+=1\n"
        b'        for k,l in itertools.combinations(range(4),2):\n'
        b"            s=list(c);s[k]=s[l]=None;need(decode(s,i)['slot']==i);erasure+=1\n"
        b'    covered=0\n'
        b'    for s in itertools.product(range(4),repeat=4):\n'
        b'        d=decode(s);cand=[i for i,c in enumerate(CODE) if sum(x!=y for x,y in zip(s,c))<=1]\n'
        b"        need(len(cand)<=1 and d['slot']==(cand[0] if cand else None));covered+=bool(cand)\n"
        b'    rng=random.Random(20261204);local=0\n'
        b'    for _ in range(300):\n'
        b'        delta=[Q(rng.randint(-499,499),1000) for _ in range(4)];geometry(rng.randrange(16),delta,rng.randint(0,12),Q(rng.randrange(1,10),10));local+=1\n'
        b"    b=book(demo_jobs(mod),mod,pin,width);a=b['sha256'];need(verify_book(b,a,mod,pin,width))\n"
        b'    scans=0\n'
        b'    for i in (0,5,10,15):\n'
        b'        s=encode(i);s[2]^=3;board=MockBoard(s);r=resolve(b,a,read_detents(board),mod,pin,i,width)\n'
        b"        need(r['model_count']==b['entries'][str(i)]['proof']['count']);scans+=1\n"
        b'    # Exact native replay is done once per request, deliberately not bypassed.\n'
        b'    analog=0;maximum=Q(0);commands=0\n'
        b'    for i in (0,5,10,15):\n'
        b'        for z in (Q(0),Q(1,8),Q(1,2),Q(3,4),Q(1)):\n'
        b"            board=MockBoard();r=measure(b,a,i,z,board,mod,pin,width);need(r['ideal_bound_pass']);maximum=max(maximum,Q(r['absolute_discrepancy']));analog+=1;commands+=len(board.commands)\n"
        b'    random_analog=0\n'
        b'    for _ in range(200):\n'
        b"        h=[rng.randrange(1,10000) for _ in range(rng.randrange(1,45))];plan=spectral_plan(h,Q(rng.randrange(0,11),10));board=MockBoard();v=sum((observe_sum(board,d)[1] for d in plan['duties']),Q(0));need(abs(v-Q(plan['exact']))<=Q(plan['ideal_error_bound']));random_analog+=1\n"
        b'    attacks=0\n'
        b'    for i,c in enumerate(CODE):\n'
        b'        for k,l in itertools.combinations(range(4),2):\n'
        b'            s=list(c);s[k]^=1;s[l]^=1;attacks+=reject(lambda:decode(s,i))\n'
        b'    for i in (0,5,10,15):\n'
        b"        bad=copy.deepcopy(b);p=bad['entries'][str(i)]['proof'];p['count']+=1;p['sha256']=mod.digest({k:v for k,v in p.items() if k!='sha256'});bad=seal({k:v for k,v in bad.items() if k!='sha256'})\n"
        b"        attacks+=reject(lambda:verify_book(bad,bad['sha256'],mod,pin,width))\n"
        b"    attacks+=reject(lambda:verify_book(b,'0'*64,mod,pin,width))\n"
        b"    attacks+=reject(lambda:verify_book(b,a,mod,'0'*64,width))\n"
        b"    c=calibration(MockBoard());need(len(c['reference_observations'])==15)\n"
        b'    # Explicit two-error miscorrection control without an expected slot.\n'
        b'    miscorrect=0\n'
        b'    for i,cw in enumerate(CODE):\n'
        b'        for k,l in itertools.combinations(range(4),2):\n'
        b'            for x,y in itertools.product(range(1,4),repeat=2):\n'
        b'                s=list(cw);s[k]^=x;s[l]^=y;d=decode(s)\n'
        b"                miscorrect+=d['slot'] is not None and d['slot']!=i\n"
        b"    need(miscorrect>0,'expected ambiguity control missing')\n"
        b"    return {'status':'PASS','version':VERSION,'physical_validation':'NOT_PERFORMED','field_code':{'payload_bits':4,'raw_bits':8,'minimum_distance':3,'pairwise_distance_controls':pairs,'single_sheet_error_corrections':single,'two_erasure_recoveries':erasure,'exhaustive_received_words':256,'uniquely_decodable_words':covered,'two_unknown_errors_miscorrection_cases':miscorrect},'ideal_local_geometry_controls':local,'native_book_records':len(b['entries']),'native_corrected_slot_replays':scans,'native_model_counts':{i:r['proof']['count'] for i,r in b['entries'].items()},'native_large_graph_assignment_space':b['entries']['5']['proof']['assignment_space'],'native_large_graph_dual_words':b['entries']['5']['proof']['enumerated_codewords'],'native_analog_observables':analog,'native_simulated_sum_commands':commands,'random_analog_quantization_controls':random_analog,'maximum_native_ideal_discrepancy':str(maximum),'calibration_reference_observations':15,'invalid_expected_slot_or_resealed_evidence_rejections':attacks,'native_engine_07_sha256':pin,'physical_proof_authority':False}\n"
        b'\n'
        b'def main(argv=None):\n'
        b"    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('--stack',default=str(ROOT));p.add_argument('--width',type=int,default=16);s=p.add_subparsers(dest='cmd',required=True)\n"
        b"    def out(q):q.add_argument('--out')\n"
        b"    q=s.add_parser('selftest');out(q)\n"
        b"    q=s.add_parser('demo');out(q)\n"
        b"    q=s.add_parser('prepare');q.add_argument('job');q.add_argument('--slot',type=int,required=True);out(q)\n"
        b"    q=s.add_parser('verify');q.add_argument('book');q.add_argument('--anchor',required=True);out(q)\n"
        b"    q=s.add_parser('encode');q.add_argument('slot',type=int);out(q)\n"
        b"    q=s.add_parser('decode');q.add_argument('sheets',nargs=4);q.add_argument('--expected',type=int);out(q)\n"
        b"    q=s.add_parser('geometry');q.add_argument('slot',type=int);q.add_argument('--steps',type=int,default=12);out(q)\n"
        b"    q=s.add_parser('scan');q.add_argument('book');q.add_argument('--anchor',required=True);q.add_argument('--expected',type=int);g=q.add_mutually_exclusive_group(required=True);g.add_argument('--sheets',nargs=4);g.add_argument('--port');out(q)\n"
        b"    q=s.add_parser('measure');q.add_argument('book');q.add_argument('--anchor',required=True);q.add_argument('--slot',type=int,required=True);q.add_argument('--z',default='1/2');q.add_argument('--port');out(q)\n"
        b"    q=s.add_parser('calibrate');q.add_argument('--port');out(q)\n"
        b'    a=p.parse_args(argv);cmd=a.cmd\n'
        b"    def sheets(vals):return [None if x=='?' else int(x) for x in vals]\n"
        b"    if cmd=='encode':r={'slot':a.slot,'sheets':encode(a.slot),'code':field_certificate()}\n"
        b"    elif cmd=='decode':r=decode(sheets(a.sheets),a.expected)\n"
        b"    elif cmd=='geometry':r=geometry(a.slot,steps=a.steps)\n"
        b"    elif cmd=='calibrate':r=calibration(SerialBoard(a.port) if a.port else MockBoard())\n"
        b'    else:\n'
        b'        m,pin=native(a.stack);w=a.width\n'
        b"        if cmd=='selftest':r=selftest(m,pin,w)\n"
        b"        elif cmd=='demo':r=book(demo_jobs(m),m,pin,w)\n"
        b"        elif cmd=='prepare':r=book({a.slot:read(a.job)},m,pin,w)\n"
        b"        elif cmd=='verify':r={'verified':verify_book(read(a.book),a.anchor,m,pin,w),'book_sha256':a.anchor}\n"
        b"        elif cmd=='scan':\n"
        b"            ss=read_detents(SerialBoard(a.port)) if a.port else sheets(a.sheets);r=resolve(read(a.book),a.anchor,ss,m,pin,a.expected,w);r['read_mode']='PHYSICAL_OBSERVATION' if a.port else 'SUPPLIED_SYMBOLS'\n"
        b"        elif cmd=='measure':r=measure(read(a.book),a.anchor,a.slot,a.z,SerialBoard(a.port) if a.port else MockBoard(),m,pin,w)\n"
        b'    if a.out:write(a.out,r)\n'
        b'    print(json.dumps(r,indent=2,sort_keys=True,allow_nan=False));return 0\n'
        b"if __name__=='__main__':\n"
        b'    try:raise SystemExit(main())\n'
        b'    except (Invalid,ValueError,TypeError,KeyError,IndexError,OSError) as e:\n'
        b"        print('UNRESOLVED:',e,file=sys.stderr);raise SystemExit(2)\n"
    ),
    # CornfieldLabs_15_Intelligence_Compounding.py
    15: (
        b'#!/usr/bin/env python3\n'
        b'# CornfieldLabs | 15 Intelligence Compounding | 1.0\n'
        b'# Robert W. Jones | CornfieldLabs LLC | December 2026\n'
        b'# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.\n'
        b'# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0\n'
        b'# https://polyformproject.org/licenses/noncommercial/1.0.0/\n'
        b'# Commercial licensing: CornfieldLabsllc@gmail.com\n'
        b'# CornfieldLabs \xe2\x80\x94 Where computational ideas grow.\n'
        b'"""THE LIVING HARVEST: proof-carrying compounding across the Cornfield.\n'
        b'\n'
        b'Requires the original Omega Genesis and Engines 01\xe2\x80\x9314 beside this file (or\n'
        b'--stack pointing to those trusted sources). No external proof systems, model\n'
        b'APIs or neural network. No external benchmark libraries. Python 3.10+, POSIX\n'
        b'single-writer filesystem with hard links and flock (native Engine 05 needs it).\n'
        b'\n'
        b"A generation starts with an exact copy of its predecessor's state. The native\n"
        b'engines recheck their evidence, build new knowledge and compare warm and cold\n'
        b'computations under the same synthesis/search settings. Cost categories are\n'
        b'kept separate: semigroup multiplications, oracle calls, grid points, expression\n'
        b'nodes, circuit gates and compiled arithmetic operations. Never add these\n'
        b'heterogeneous measures or call them a general intelligence score.\n'
        b'\n'
        b'The synthetic research families are fixed, inspectable controls, not evidence\n'
        b'of learning arbitrary mathematics. No universal complexity improvement, no\n'
        b'historical novelty claim, no measured hardware acceleration. A cold comparator\n'
        b'is the same engine with an empty library, not another product. The warm learner\n'
        b'must recheck the applicability of its saved discoveries. Previous observation\n'
        b'reuse assumes the same mathematical oracle; a changed oracle requires revision.\n'
        b'\n'
        b'Every committed generation retains its exact files and a hash-linked receipt.\n'
        b'The journal binds the entire saved state, including local native proof stores.\n'
        b'Use audit --replay for a fresh end-to-end deterministic reproduction. Hashes are\n'
        b'integrity controls, not mathematical proof or author authentication. Only use\n'
        b'trusted Python source. The program is not a security sandbox. Use an external\n'
        b'resource limit for continuous research; finite memory and search budgets apply.\n'
        b'\n'
        b'Commands (global options precede command):\n'
        b'  python CornfieldLabs_15_Intelligence_Compounding.py selftest\n'
        b'  python CornfieldLabs_15_Intelligence_Compounding.py --field harvest run --rounds 3\n'
        b'  python CornfieldLabs_15_Intelligence_Compounding.py --field harvest audit --replay\n'
        b'  python CornfieldLabs_15_Intelligence_Compounding.py --field harvest run --forever\n'
        b'  python CornfieldLabs_15_Intelligence_Compounding.py --field harvest audit --anchor HASH\n'
        b'  python CornfieldLabs_15_Intelligence_Compounding.py architecture\n'
        b'A damaged state is rejected; no automatic destructive repairs of live user\n'
        b'knowledge. Native regeneration experiments occur only on disposable copies.\n'
        b'"""\n'
        b'from __future__ import annotations\n'
        b'import argparse\n'
        b'import copy\n'
        b'import hashlib\n'
        b'import importlib.util\n'
        b'import json\n'
        b'import os\n'
        b'from pathlib import Path\n'
        b'import shutil\n'
        b'import sys\n'
        b'import tempfile\n'
        b'from contextlib import ExitStack\n'
        b'from fractions import Fraction as Q\n'
        b'from collections import Counter\n'
        b'\n'
        b"VERSION='intelligence-compounding-1.0'\n"
        b'ROOT=Path(__file__).resolve().parent\n'
        b"ZERO='0'*64\n"
        b'NAMES=[\n'
        b" 'Mathematical_Genesis','Algorithm_Genesis','Hidden_Structure',\n"
        b" 'Mathematical_Civilization','Eternal_Research','Negative_Knowledge',\n"
        b" 'Cross_Domain_Resonance','Mathematical_Regeneration','Spectral_Cognition',\n"
        b" 'Spectral_Circuit_Genesis','Mathematical_Language_Genesis',\n"
        b" 'Mathematical_Incarnation','Mathematical_Immortality','Cognitive_Matter']\n"
        b"FILES={i:f'CornfieldLabs_{i:02d}_{name}.py' for i,name in enumerate(NAMES,1)}\n"
        b"OMEGA='CornfieldLabs_Omega_Genesis.py'\n"
        b'\n'
        b'class Invalid(ValueError):pass\n'
        b'\n'
        b"def need(x,msg='invalid harvest evidence'):\n"
        b'    if not x:raise Invalid(msg)\n'
        b'\n'
        b"def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)\n"
        b'def digest(x):return hashlib.sha256(canon(x).encode()).hexdigest()\n'
        b'def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()\n'
        b"def seal(x):return {**x,'sha256':digest(x)}\n"
        b'def checkseal(x):\n'
        b"    need(type(x) is dict and x.get('sha256')==digest({k:v for k,v in x.items() if k!='sha256'}),'receipt hash mismatch')\n"
        b'\n'
        b'def read(p):\n'
        b'    def pairs(xs):\n'
        b'        d={}\n'
        b'        for k,v in xs:\n'
        b"            need(k not in d,'duplicate JSON key');d[k]=v\n"
        b'        return d\n'
        b"    def fail(x):raise Invalid('nonfinite number')\n"
        b'    return json.loads(Path(p).read_text(),object_pairs_hook=pairs,parse_constant=fail)\n'
        b'\n'
        b'def write(p,x):\n'
        b'    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)\n'
        b"    with p.open('x',encoding='utf8') as f:\n"
        b"        f.write(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\\n');f.flush();os.fsync(f.fileno())\n"
        b'\n'
        b'def load(p,name):\n'
        b"    p=Path(p);need(p.is_file(),'missing trusted engine: '+str(p));spec=importlib.util.spec_from_file_location(name,p)\n"
        b'    need(spec is not None and spec.loader is not None)\n'
        b'    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m\n'
        b'\n'
        b'class Stack:\n'
        b'    def __init__(self,root):\n'
        b'        self.root=Path(root).resolve();self.modules={}\n'
        b'        self.pins={f:sha(self.root/f) for f in [OMEGA,*FILES.values()]}\n'
        b"        self.pins['engine15']=sha(__file__)\n"
        b'    def __getitem__(self,n):\n'
        b'        if n not in self.modules:\n'
        b"            p=self.root/FILES[n];self.modules[n]=load(p,'_harvest_'+str(n)+'_'+self.pins[FILES[n]][:12])\n"
        b'        return self.modules[n]\n'
        b'    def check(self):\n'
        b"        for f,h in self.pins.items():need(sha(__file__ if f=='engine15' else self.root/f)==h,'native verifier changed: '+f)\n"
        b'\n'
        b'# Immutable per-generation state. No untrusted path from JSON is used to open a\n'
        b'# file. All relative file names are derived by enumeration inside the state.\n'
        b'def tree(root):\n'
        b'    root=Path(root);out={}\n'
        b"    for p in sorted(root.rglob('*')):\n"
        b"        need(not p.is_symlink(),'symbolic link in harvest state')\n"
        b"        if p.is_file():out[p.relative_to(root).as_posix()]={'bytes':p.stat().st_size,'sha256':sha(p)}\n"
        b"        else:need(p.is_dir(),'nonregular state object')\n"
        b'    return out\n'
        b'\n'
        b"def generations(root):return Path(root)/'generations'\n"
        b"def pathof(root,i):return generations(root)/f'{i:08d}'\n"
        b'\n'
        b'def audit(root,stack,anchor=None):\n'
        b'    root=Path(root);stack.check();p=generations(root)\n'
        b'    dirs=sorted(p.iterdir()) if p.exists() else []\n'
        b'    prev=ZERO;reports=[]\n'
        b'    for i,d in enumerate(dirs):\n'
        b"        need(d.name==f'{i:08d}' and d.is_dir() and not d.is_symlink(),'generation missing or malformed')\n"
        b"        need(set(x.name for x in d.iterdir())=={'receipt.json','state'},'unexpected generation entry')\n"
        b"        r=read(d/'receipt.json');checkseal(r)\n"
        b"        need(set(r)=={'version','generation','previous','pins','state_files','report','sha256'} and r['version']==VERSION)\n"
        b"        need(type(r['generation']) is int and r['generation']==i and r['previous']==prev,'broken generation chain')\n"
        b"        need(r['pins']==stack.pins,'source version mismatch; use original stack or explicit native migration')\n"
        b"        need(r['state_files']==tree(d/'state'),'state damage detected at generation '+str(i))\n"
        b"        reports.append(r['report']);prev=r['sha256']\n"
        b"    if anchor is not None:need(prev==anchor,'trusted head mismatch')\n"
        b"    return {'status':'INTEGRITY_VERIFIED','generation_count':len(reports),'head':prev,'reports':reports,'external_anchor_checked':anchor is not None}\n"
        b'\n'
        b'# Family generator, not a predictor: reuse is only admitted on exact certificates.\n'
        b'def task(i):\n'
        b'    exponents=(15,255,3825,127,1905,32385,63,945,16065)\n'
        b"    return {'exponent':exponents[i%len(exponents)],'round':i,\n"
        b"            'modulus':65521,'oracle_terms':[0,1,3,12,24,16]}\n"
        b'\n'
        b"def q(n):return ['q',str(Q(n))]\n"
        b"def v(s):return ['v',s]\n"
        b"def motif(a,b):return ['+',['pow',['-',a,b],2],['*',a,b]]\n"
        b"def compound(a,b,c):return ['*',motif(a,b),motif(b,c)]\n"
        b'\n'
        b'def corpus(i):\n'
        b'    out=[]\n'
        b'    for j in range(10):\n'
        b"        a,b,c=(v(s+str(i)+'_'+str(j)) for s in 'abc')\n"
        b"        out.extend([['+',compound(a,b,c),q(i*20+j)],['-',motif(a,b),q(i*20+j+19)]])\n"
        b'    return out\n'
        b'\n'
        b'def stage(state,stack,i,previous_report):\n'
        b'    """One connected native research generation; all fourteen modules used.\n'
        b'\n'
        b'    Proof stores remain native. The civilization imports supported 01/02/03/\n'
        b"    Omega records. Other records remain separate and are tied to the receipt's\n"
        b'    state manifest; a hash link is not a general cross-language proof rule.\n'
        b'    """\n'
        b"    state=Path(state);t=task(i);report={'task':t,'native_engines':{},'comparison':{},'cross_engine':{}}\n"
        b"    N=report['native_engines'];C=report['comparison'];B=report['cross_engine']\n"
        b"    def mark(k,**data):N[f'{k:02d}']={'engine':NAMES[k-1],**data}\n"
        b'    g,a,h,civ,et,neg,res,regen,cog,circ,lang,inc,imm,phy=(stack[k] for k in range(1,15))\n'
        b'    # 05: actual native scheduling, not a name-only registry. A single fair\n'
        b'    # ticket per generation advances the native independent research stream.\n'
        b"    research=state/'research'\n"
        b"    if not (research/'config.json').exists():et.init(research,stack.root,[])\n"
        b'    with et.lock(research) as fd:\n'
        b'        rr=et.run(research,stack.root,None,15,30,fd,max_tickets=1)\n'
        b"    need(rr['events'].get('ERROR',0)==0 and rr['events'].get('TIMEOUT',0)==0,'native scheduler failed')\n"
        b"    mark(5,tickets=rr['next_ticket'],events=rr['events'],verified_objects=rr['verified_objects'])\n"
        b"    worldroot=research/'civilization'\n"
        b"    with tempfile.TemporaryDirectory(prefix='harvest-controls-') as temp, ExitStack() as ctx:\n"
        b'        temp=Path(temp);reg=ctx.enter_context(civ.Registry(stack.root));w=civ.World(worldroot,reg)\n'
        b"        need(not w.bad and not w.bad_generations and not w.degraded,'native civilization degraded')\n"
        b'        # 01: infer an associative operation from a small, exact observation\n'
        b'        # grid. Its identity is independent of the sample receipt.\n'
        b"        gf=g.Field(state/'concept');need(not gf.bad)\n"
        b"        opmeta=state/'learned_operation.json'\n"
        b'        if not opmeta.exists():\n'
        b'            samples=[[str(x),str(y),str(x+y+x*y)] for x in range(3) for y in range(3)]\n'
        b"            obs=g.observe(gf,{'samples':samples,'degree':1});d=obs['definition']\n"
        b"            law=gf.law(d,'associative');rf=gf.law(d,'idempotent')\n"
        b"            write(opmeta,{'definition':d,'associativity':law,'refutation':rf})\n"
        b'            fresh_observations=len(samples)\n'
        b'        else:fresh_observations=0\n'
        b"        meta=read(opmeta);d,law,rf=(meta[k] for k in ('definition','associativity','refutation'))\n"
        b"        need(gf.good[law]['verdict']=='PROVED' and gf.good[law]['job']['definition']==d and gf.good[law]['job']['law']=='associative')\n"
        b"        need(gf.good[rf]['verdict']=='REFUTED');body=g.body_of(gf.good,d)\n"
        b'        for x,y in ((-7,2),(3,4),(11,-2)):\n'
        b"            need(g.evaluate(body,{'x':Q(x),'y':Q(y)})==x+y+x*y,'learned operation control failed')\n"
        b"        w.import_field('concept',gf.root);mark(1,definition=d,associativity=law,refutation=rf,new_observations=fresh_observations)\n"
        b'        # 02: same target, same search limit, one learner carries previous\n'
        b'        # certified algorithms and the other starts with no library.\n'
        b"        af=a.Field(state/'algorithms');need(not af.bad);prior=set(af.good)\n"
        b"        n=t['exponent'];warm=a.synthesize(af,n,64,30000);coldfield=a.Field(temp/'cold-algorithm');cold=a.synthesize(coldfield,n,64,30000)\n"
        b"        wn,cn=warm['node'],cold['node'];need(a.verify(wn,af.good) and a.verify(cn,coldfield.good))\n"
        b"        wc,cc=(x['evidence']['expanded_operations'] for x in (wn,cn));need(wc<=cc,'unexpected warm portfolio regression')\n"
        b"        m=t['modulus'];x=i+2\n"
        b"        def op(u,z):return int(g.evaluate(body,{'x':Q(u),'y':Q(z)}))%m\n"
        b'        y,count=a.execute(wn,af.good,x,op);yc,coldcount=a.execute(cn,coldfield.good,x,op)\n'
        b"        need(y==yc==(pow(x+1,n,m)-1)%m and (count,coldcount)==(wc,cc),'native semigroup evaluation mismatch')\n"
        b"        w.import_field('algorithm',af.root)\n"
        b'        if n<=512:\n'
        b"            br=w.make_bridge({'kind':'concept-power','definition':civ.native_id('concept',d),'associativity':civ.native_id('concept',law),'algorithm':civ.native_id('algorithm',wn['sha256']),'x':'1/2','t':None})\n"
        b"            B['01_to_02_to_04']=br['id']\n"
        b"        C['algorithm']={'exponent':n,'cold_operations':cc,'warm_operations':wc,'saved_operations':cc-wc,\n"
        b"                        'warm_route':warm['selected'],'cold_route':cold['selected'],\n"
        b"                        'reused_prior_dependencies':sorted(set(wn['dependencies'])&prior),'value_mod_prime':y,'reference_fold_operations':n-1}\n"
        b"        mark(2,records=len(af.good),certificate=wn['sha256'])\n"
        b'        # 07 \xe2\x86\x92 03 \xe2\x86\x92 04: a fixed graph with changed right-hand sides. The\n'
        b'        # geometry is reused only if the matrix is exactly identical. Small\n'
        b'        # rank and dual dimension permit independent native cross-checks.\n'
        b'        edges=[(j,j+1) for j in range(8)]+[(0,3),(2,6),(4,8)]\n'
        b'        rhs=[(i>>j)&1 for j in range(len(edges))]\n'
        b"        job=res.graph(128,edges,rhs);sp=state/'last_resonance.json'\n"
        b'        old=read(sp) if sp.exists() else None\n'
        b"        rp=res.reuse(old['job'],old['proof'],job) if old else res.prove(job)\n"
        b"        coldp=res.prove(job);need(res.verify(job,rp) and res.verify(job,coldp) and rp['histogram']==coldp['histogram'])\n"
        b"        res.remember(state/'resonance',job,rp,16)\n"
        b'        if sp.exists():sp.unlink()\n'
        b"        write(sp,{'job':job,'proof':rp})\n"
        b"        payload=res.native_compare(job,rp,h);h.remember(state/'hidden',payload['job'],payload['proof'],12,20);w.import_field('hidden',state/'hidden')\n"
        b"        sb=w.make_bridge({'kind':'spectral-count','spectrum':civ.native_id('hidden',payload['proof']['sha256'])})\n"
        b"        need(sb['payload']['evidence']['count']==rp['count'])\n"
        b"        B['07_to_03_to_04']=sb['id'];mark(3,rank=payload['proof']['rank'],certificate=payload['proof']['sha256'])\n"
        b"        mark(7,certificate=rp['sha256'],rank=rp['rank'],codewords=rp['enumerated_codewords'],count=rp['count'],geometry_reused=old is not None)\n"
        b"        C['spectral_geometry']={'warm_basis_discoveries':int(old is None),'cold_basis_discoveries':1,'warm_codewords':rp['enumerated_codewords'],'cold_codewords':coldp['enumerated_codewords'],'same_histogram':True,'assignment_space':rp['assignment_space']}\n"
        b'        # 06: reuse native negative knowledge. Distinct false statements share\n'
        b'        # a witness; use the same explicit grid for both warm and cold searches.\n'
        b"        nv=neg.Native(stack.root,worldroot,ctx);nf=neg.Field(state/'negative',nv);need(not nf.bad)\n"
        b"        sync=nf.sync();seed=neg.identity(['pow',v('x'),2],v('x'));nf.refute(seed,{'x':'2'})\n"
        b"        nj=neg.identity(['pow',v('x'),i+3],v('x'));nr=nf.investigate(nj,grid=['0','1','2','3'],budget=4)\n"
        b"        coldneg=neg.Field(temp/'cold-negative',neg.Native(stack.root,None,ctx));nc=coldneg.investigate(nj,grid=['0','1','2','3'],budget=4)\n"
        b"        need(nr['record']['status']==nc['record']['status']=='REFUTED')\n"
        b"        C['counterexamples']={'warm_new_grid_points':nr['new_search_points'],'cold_new_grid_points':nc['new_search_points'],'warm_reuse_checks':nr['reuse_checks'],'route':nr['route']}\n"
        b"        mark(6,records=len(nf.good),native_imports=len(sync['imported']),certificate=nr['record']['sha256'])\n"
        b'        # 09: active symbolic experiments. Same law, changed prediction\n'
        b'        # queries; observation reuse is explicitly conditional on same oracle.\n'
        b"        cp=state/'last_cognition.json';priorc=read(cp) if cp.exists() else None\n"
        b"        terms=t['oracle_terms'];queries=sorted({i%32,(i*7+3)%32,31})\n"
        b"        cl=cog.learn(5,2,terms,queries,initial=priorc['job']['observations'] if priorc else ())\n"
        b"        coldcl=cog.learn(5,2,terms,queries);cj,pc=cl['job'],cl['certificate']\n"
        b"        need(cog.verify(cj,pc) and cog.verify(coldcl['job'],coldcl['certificate']) and pc['status']=='IDENTIFIED')\n"
        b"        need(pc['particular_terms']==coldcl['certificate']['particular_terms'])\n"
        b"        nativec=cog.native(cj,pc,stack.root);need(nativec['matching_model_count']==1)\n"
        b'        # Persist both local exact proof and its native equivalent.\n'
        b'        if cp.exists():cp.unlink()\n'
        b"        write(cp,{'job':cj,'certificate':pc});write(state/'cognition'/f'{i:08d}.json',{'job':cj,'certificate':pc,'native':nativec})\n"
        b"        C['cognition']={'warm_oracle_calls':cl['oracle_evaluations'],'cold_oracle_calls':coldcl['oracle_evaluations'],'new_queries':queries,'same_oracle_assumption':True,'reused_observations':len(priorc['job']['observations']) if priorc else 0}\n"
        b"        mark(9,certificate=pc['sha256'],hypotheses=pc['model_count'],native_count=nativec['matching_model_count'])\n"
        b'        # 10: the learned polynomial is compiled into a circuit, then combined\n'
        b'        # with a new output. This is an actual 09\xe2\x86\x9210 data dependency.\n'
        b"        learned=set(pc['particular_terms']);new=learned^{1<<(i%5)}\n"
        b"        circuit=circ.from_polys(5,[learned,new]);lib,bad=circ.audit(state/'circuits');need(not bad)\n"
        b'        wp,wm=circ.optimize(circuit,lib);kp,km=circ.optimize(circuit,())\n'
        b"        need(circ.verify(circuit,wp) and circ.verify(circuit,kp));circ.remember(state/'circuits',circuit,wp)\n"
        b'        for z in range(32):\n'
        b'            # Native circuit evaluate takes an integer packed assignment.\n'
        b"            need(circ.evaluate(wp['optimized'],z)==circ.evaluate(circuit,z),'circuit control disagreement')\n"
        b"        C['circuits']={'original':wp['before'],'warm':wp['after'],'cold':kp['after'],'reused_certificates':wm['reused_certificates']}\n"
        b"        mark(10,certificate=wp['sha256'],controls=32);B['09_to_10']={'law':pc['sha256'],'circuit':wp['sha256']}\n"
        b'        # 11: vocabulary trained on earlier expressions. The held-out corpus\n'
        b'        # has new variable names/constants. Compare warm encoding *before*\n'
        b'        # additional learning to a fresh dictionary, including storage costs.\n'
        b"        lf=lang.Field(state/'language');need(not lf.bad);data=corpus(i);prior_defs=dict(lf.good)\n"
        b'        held=[lang.encode(e,prior_defs) for e in data];need(all(lang.expand(b,prior_defs)==a for a,b in zip(data,held)))\n'
        b"        lr=lang.learn(lf,data,rounds=6,pair_budget=6000);lc=lr['certificate'];need(lang.verify_certificate(lc,lf.good))\n"
        b"        freshlang=lang.Field(temp/'cold-language');fc=lang.learn(freshlang,data,rounds=6,pair_budget=6000)['certificate'];need(lang.verify_certificate(fc,freshlang.good))\n"
        b'        used=sorted({k for e in held for k in lang.refs(e)})\n'
        b"        C['language']={'raw_nodes':sum(map(lang.size,data)), 'held_out_encoded_nodes_before_learning':sum(map(lang.size,held)),\n"
        b"                       'prior_dictionary_nodes':sum(map(lang.dcost,prior_defs.values())),\n"
        b"                       'warm_total_with_dictionary':lc['compressed'],'cold_total_with_dictionary':fc['compressed'],\n"
        b"                       'prior_definitions_used':used,'new_definitions':len(lr['discoveries'])}\n"
        b"        mark(11,definitions=len(lf.good),certificate=lc['sha256'])\n"
        b'        # 12: compile new expressions using learned vocabulary. Independent\n'
        b'        # monomial checker certifies the actual emitted Python byte string.\n'
        b"        x,y,z=map(v,'xyz');plain={'energy':compound(x,y,z),'sum':['+',motif(x,y),motif(y,z)],'shift':['+',compound(x,y,z),q(i)]}\n"
        b'        encoded={k:lang.encode(e,lf.good) for k,e in plain.items()}\n'
        b"        inf=inc.Field(state/'software',lf.root);need(not inf.bad)\n"
        b"        ir=inf.add({'outputs':encoded,'jacobian':True});cert=ir['certificate'];src=inf.source(cert['sha256']).read_bytes()\n"
        b"        need(inc.verify(cert,src,lf.good));freshcert,freshsrc,_=inc.generate({'outputs':plain,'jacobian':True},{})\n"
        b"        need(inc.verify(freshcert,freshsrc,{}));env={'x':'2/3','y':'-3/5','z':'7/2'}\n"
        b"        result=inc.run_ir(cert['ir'],env);need(result==inc.run_ir(freshcert['ir'],env))\n"
        b"        for k,e in plain.items():need(Q(result['values'][k])==lang.eval_exact(e,env))\n"
        b"        C['software']={'raw_tree_ops':cert['baseline']['arithmetic_ops'],'warm_compiled_ops':cert['metrics']['arithmetic_ops'],'cold_compiled_ops':freshcert['metrics']['arithmetic_ops'],'vocabulary_dependencies':cert['dependencies']}\n"
        b"        mark(12,certificate=cert['sha256'],source_sha256=cert['source_sha256'],outputs=len(cert['ir']['outputs']));B['11_to_12']={'definitions':cert['dependencies'],'software':cert['sha256']}\n"
        b'        # Transfer a polynomial identity into actual Omega, then federate.\n'
        b"        o=reg.module('omega');of=o.Field(state/'omega',12,reg.stack)\n"
        b"        j={'kind':'identity','left':['*',x,['+',y,z]],'right':['+',['*',x,y],['*',x,z]]};on=of.add(j);need(on['verdict']=='PROVED')\n"
        b"        w.import_field('omega',of.root)\n"
        b'        # 04, 13: growing native federation and exact archive-schema migration.\n'
        b"        last=state/'latest_generation.json';oldgen=read(last)['id'] if last.exists() else None\n"
        b"        epoch=w.snapshot('Harvest generation '+str(i),[oldgen] if oldgen else [])\n"
        b'        if last.exists():last.unlink()\n'
        b"        write(last,{'id':epoch['sha256']});mark(4,records=len(w.good),generations=len(w.generations),head=epoch['sha256'])\n"
        b"        archive=state/'archives';archive.mkdir(exist_ok=True);oldcap=None\n"
        b"        if i:oldcap=imm.read(archive/f'{i-1:08d}.json')\n"
        b"        cap=imm.capture(w,civ,reg,oldcap,oldcap['sha256'] if oldcap else None,schema=1 if i==0 else 2)\n"
        b"        migrated=imm.migrate(cap,civ,reg,cap['sha256']);need(cap['invariant']==migrated['invariant'])\n"
        b"        write(archive/f'{i:08d}.json',cap);write(archive/f'{i:08d}.migration.json',migrated)\n"
        b"        mark(13,archive=cap['sha256'],migration=migrated['sha256'],invariant_preserved=True)\n"
        b'        # 08: actual controlled loss/recovery, on an isolated copy only.\n'
        b"        recovery=state/'recovery'/f'{i:08d}';checkpoint=regen.checkpoint(w,recovery)\n"
        b"        clone=temp/'damaged_world';shutil.copytree(worldroot,clone);dw=civ.World(clone,reg)\n"
        b"        victim=civ.native_id('concept',d);need(victim in dw.good);(dw.objects/(victim+'.json')).unlink();dw.scan();missing=len(dw.bad)\n"
        b'        need(victim not in dw.good and missing>=1)\n'
        b"        rec=regen.repair(dw,recovery,checkpoint['anchor'],civ,apply=True);need(not rec['unresolved'] and not dw.bad and set(dw.good)==set(w.good))\n"
        b"        mark(8,checkpoint=checkpoint['anchor'],quarantined_in_copy=missing,restored=len(rec['restored']),verified_after=len(dw.good));B['04_to_08_to_13']={'recovered_identity':victim,'archive_invariant':True}\n"
        b'        # 14: the exact same graph problem is selected by geometric sheets.\n'
        b'        # Deliberately perturb one sheet; mock board only, no physical claim.\n'
        b'        rm,pin=phy.native(stack.root);bk=phy.book({i%16:job},rm,pin);slot=i%16\n'
        b'        sheets=phy.encode(slot);damaged=list(sheets);damaged[2]^=1\n'
        b"        sel=phy.resolve(bk,bk['sha256'],damaged,rm,pin,expected=slot);need(sel['status']=='DIGITALLY_VERIFIED' and sel['model_count']==rp['count'])\n"
        b"        measure=phy.measure(bk,bk['sha256'],slot,'1/2',phy.MockBoard(),rm,pin)\n"
        b"        need(measure['digital_model_count']==rp['count'] and measure['ideal_bound_pass'] and not measure['physical_proof_authority'])\n"
        b"        write(state/'geometric'/f'{i:08d}.json',{'book':bk,'selection':sel,'measurement':measure})\n"
        b"        mark(14,corrected_selection=slot,mode=measure['mode'],physical_validation='NOT_PERFORMED',digital_count=rp['count']);B['07_to_14']={'spectral_proof':rp['sha256'],'book':bk['sha256']}\n"
        b"        need(set(N)=={f'{j:02d}' for j in range(1,15)},'missing native integration')\n"
        b'    return report\n'
        b'\n'
        b'\n'
        b'def advance(root,stack,anchor=None):\n'
        b'    root=Path(root);p=generations(root);p.mkdir(parents=True,exist_ok=True)\n'
        b"    status=audit(root,stack,anchor);i=status['generation_count'];previous=status['head']\n"
        b'    # Temporary directory is outside generations, so a failed round never\n'
        b'    # presents itself as committed history. Rename is the commit boundary.\n'
        b"    with tempfile.TemporaryDirectory(prefix='.harvest-stage-',dir=root) as tmp:\n"
        b"        d=Path(tmp)/'generation';d.mkdir();state=d/'state'\n"
        b"        if i:shutil.copytree(pathof(root,i-1)/'state',state)\n"
        b'        else:state.mkdir()\n'
        b"        report=stage(state,stack,i,status['reports'][-1] if i else None);stack.check()\n"
        b"        receipt=seal({'version':VERSION,'generation':i,'previous':previous,'pins':stack.pins,'state_files':tree(state),'report':report})\n"
        b"        write(d/'receipt.json',receipt);target=pathof(root,i);need(not target.exists(),'generation collision');os.rename(d,target)\n"
        b'        return receipt\n'
        b'\n'
        b'\n'
        b'def summarize(status):\n'
        b"    out={'generation_count':status['generation_count'],'head':status['head'],'cost_categories_not_combined':True,'rounds':[]}\n"
        b"    for r in status['reports']:\n"
        b"        c=r['comparison'];out['rounds'].append({'round':r['task']['round'],'exponent':c['algorithm']['exponent'],\n"
        b"          'cold_multiplications':c['algorithm']['cold_operations'],'warm_multiplications':c['algorithm']['warm_operations'],\n"
        b"          'prior_algorithm_dependencies':len(c['algorithm']['reused_prior_dependencies']),\n"
        b"          'cold_oracle_calls':c['cognition']['cold_oracle_calls'],'warm_oracle_calls':c['cognition']['warm_oracle_calls'],\n"
        b"          'cold_grid_points':c['counterexamples']['cold_new_grid_points'],'warm_grid_points':c['counterexamples']['warm_new_grid_points'],\n"
        b"          'warm_witness_checks':c['counterexamples']['warm_reuse_checks'],\n"
        b"          'raw_expression_nodes':c['language']['raw_nodes'],'warm_expression_nodes_before_learning':c['language']['held_out_encoded_nodes_before_learning'],\n"
        b"          'warm_dictionary_inclusive_nodes':c['language']['warm_total_with_dictionary'],'cold_dictionary_inclusive_nodes':c['language']['cold_total_with_dictionary'],\n"
        b"          'warm_compiled_ops':c['software']['warm_compiled_ops'],'cold_compiled_ops':c['software']['cold_compiled_ops'],\n"
        b"          'native_engines':len(r['native_engines']),'native_world_records':r['native_engines']['04']['records']})\n"
        b'    return out\n'
        b'\n'
        b'\n'
        b'def reproduce(root,stack,anchor=None):\n'
        b"    saved=audit(root,stack,anchor);count=saved['generation_count']\n"
        b"    with tempfile.TemporaryDirectory(prefix='harvest-replay-') as td:\n"
        b'        for i in range(count):\n'
        b"            got=advance(td,stack);expected=read(pathof(root,i)/'receipt.json')\n"
        b"            need(got['report']==expected['report'],'fresh mathematical replay differs at '+str(i))\n"
        b"            need(got['state_files']==expected['state_files'],'state replay differs at '+str(i))\n"
        b"            need(got['sha256']==expected['sha256'],'receipt replay differs')\n"
        b"    return {**summarize(saved),'status':'REPRODUCED','proof_scope':'native supported mathematical fragments; deterministic internal research tasks'}\n"
        b'\n'
        b'\n'
        b'def selftest(stack):\n'
        b"    with tempfile.TemporaryDirectory(prefix='harvest-selftest-') as td:\n"
        b"        root=Path(td)/'field'\n"
        b'        # Restart between generations, using the same immutable prior state.\n'
        b'        for i in range(3):advance(root,Stack(stack.root))\n'
        b"        good=audit(root,stack);s=summarize(good);need(s['generation_count']==3)\n"
        b"        need(all(x['native_engines']==14 for x in s['rounds']))\n"
        b"        need(any(x['warm_multiplications']<x['cold_multiplications'] and x['prior_algorithm_dependencies'] for x in s['rounds'][1:]),'no certified held-out algorithm improvement')\n"
        b"        need(all(x['warm_oracle_calls']==0 and x['cold_oracle_calls']>0 for x in s['rounds'][1:]))\n"
        b"        need(all(x['warm_expression_nodes_before_learning']<x['raw_expression_nodes'] for x in s['rounds'][1:]))\n"
        b'        # Exact audit attacks: a forged state file, resealed stale receipt,\n'
        b'        # deletion of a generation, and a wrong externally retained anchor.\n'
        b'        attacks=0\n'
        b'        def reject(fn):\n'
        b'            nonlocal attacks\n'
        b'            try:fn()\n'
        b'            except (Invalid,ValueError,KeyError,OSError):attacks+=1\n'
        b"            else:raise Invalid('forged harvest accepted')\n"
        b"        rp=pathof(root,2)/'receipt.json';original=rp.read_bytes();r=read(rp)\n"
        b"        fake=copy.deepcopy(r);fake['report']['comparison']['algorithm']['warm_operations']=0\n"
        b"        rp.write_text(canon(seal({k:v for k,v in fake.items() if k!='sha256'})))\n"
        b"        reject(lambda:audit(root,stack,good['head']));rp.write_bytes(original)\n"
        b"        statefile=pathof(root,2)/'state'/'learned_operation.json';raw=statefile.read_bytes();statefile.write_bytes(raw+b' ')\n"
        b'        reject(lambda:audit(root,stack));statefile.write_bytes(raw)\n'
        b"        p=pathof(root,1);hold=root/'temporarily_removed';p.rename(hold);reject(lambda:audit(root,stack));hold.rename(p)\n"
        b"        reject(lambda:audit(root,stack,'f'*64))\n"
        b"        rep=reproduce(root,stack,good['head']);need(rep['status']=='REPRODUCED')\n"
        b"        return {'version':VERSION,'status':'PASS','native_engines_exercised':14,'generations':3,'restarted_between_generations':True,\n"
        b"                'audit_attacks_rejected':attacks,'deterministic_full_replay':'PASS','comparison':s,'reports':good['reports'],\n"
        b"                'physical_validation':'NOT_PERFORMED','general_intelligence':'NOT_ESTABLISHED',\n"
        b"                'scope':'structured synthetic tasks, native exact certificates, same-engine cold controls; no universal speedup'}\n"
        b'\n'
        b'\n'
        b'def architecture():\n'
        b"    return {'version':VERSION,'name':'The Living Harvest','native_engines':FILES,'omega':OMEGA,\n"
        b"            'cycle':['discover','verify','preserve','transfer','compare','recover','repeat'],\n"
        b"            'metrics':['semigroup operations','oracle calls','grid points and reuse checks','expression nodes with dictionary cost','Boolean gates','compiled arithmetic operations'],\n"
        b"            'scope':'fourteen native integrations; supported mathematical fragments; no external AI or proof systems'}\n"
        b'\n'
        b'\n'
        b'def main(argv=None):\n'
        b'    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)\n'
        b"    p.add_argument('--stack',default=str(ROOT));p.add_argument('--field',default='living_harvest');p.add_argument('--out');s=p.add_subparsers(dest='cmd',required=True)\n"
        b"    s.add_parser('architecture');s.add_parser('selftest');z=s.add_parser('audit');z.add_argument('--anchor');z.add_argument('--replay',action='store_true')\n"
        b"    z=s.add_parser('run');grp=z.add_mutually_exclusive_group();grp.add_argument('--rounds',type=int,default=1);grp.add_argument('--forever',action='store_true');z.add_argument('--anchor')\n"
        b'    args=p.parse_args(argv)\n'
        b"    if args.cmd=='architecture':result=architecture()\n"
        b'    else:\n'
        b'        stack=Stack(args.stack)\n'
        b"        if args.cmd=='selftest':result=selftest(stack)\n"
        b"        elif args.cmd=='audit':result=reproduce(args.field,stack,args.anchor) if args.replay else {**summarize(audit(args.field,stack,args.anchor)),'status':'INTEGRITY_VERIFIED'}\n"
        b'        else:\n'
        b'            need(args.rounds>=1);root=Path(args.field);root.mkdir(parents=True,exist_ok=True)\n'
        b'            with stack[5].lock(root):\n'
        b"                head=audit(root,stack,args.anchor)['head'];i=0\n"
        b'                while args.forever or i<args.rounds:\n'
        b"                    r=advance(root,stack,head);head=r['sha256'];i+=1\n"
        b"                    print('Harvest generation '+str(r['generation'])+' committed: '+head,file=sys.stderr,flush=True)\n"
        b"            result={**summarize(audit(root,stack,head)),'status':'COMMITTED'}\n"
        b'    if args.out:write(args.out,result)\n'
        b'    print(json.dumps(result,sort_keys=True,indent=2,allow_nan=False));return 0\n'
        b'\n'
        b"if __name__=='__main__':\n"
        b'    try:raise SystemExit(main())\n'
        b"    except KeyboardInterrupt:print('Interrupted; committed generations remain intact.',file=sys.stderr);raise SystemExit(130)\n"
        b'    except (ValueError,KeyError,TypeError,IndexError,OSError,ArithmeticError,RecursionError) as e:\n'
        b"        print(json.dumps({'status':'UNRESOLVED_OR_INVALID','reason':str(e)}),file=sys.stderr);raise SystemExit(2)\n"
    ),
}


class IntegrityError(ValueError):
    """Source pin, extraction or integrated test failure."""


def require(condition, message):
    if not condition:
        raise IntegrityError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def manifest():
    """Return fresh JSON-compatible source metadata."""
    return {"version": VERSION, "omega": dict(OMEGA),
            "engines": [{"number": n, **MANIFEST[n]} for n in sorted(MANIFEST)],
            "embedded_lines": sum(m["lines"] for m in MANIFEST.values())}


def check_sources():
    """Check every embedded byte, and compile every module without execution."""
    require(set(SOURCES) == set(MANIFEST) == set(range(1, 16)), "missing engine")
    for n, record in sorted(MANIFEST.items()):
        data = SOURCES[n]
        require(len(data) == record["bytes"] and sha(data) == record["sha256"],
                f"source pin mismatch: {n:02d}")
        require(len(data.splitlines()) == record["lines"], "line count mismatch")
        compile(data, record["filename"], "exec", dont_inherit=True)
    return {"status": "PASS", "sources_verified": 15, "sources_compiled": 15,
            "embedded_lines": manifest()["embedded_lines"]}


def omega_bytes(path=None):
    p = Path(path) if path is not None else ROOT / OMEGA["filename"]
    require(p.is_file(), "missing Omega Genesis core: " + str(p))
    data = p.read_bytes()
    require(len(data) == OMEGA["bytes"] and sha(data) == OMEGA["sha256"],
            "Omega Genesis source differs from the pinned release; use the original release")
    compile(data, OMEGA["filename"], "exec", dont_inherit=True)
    return data


def extract(directory, omega=None, include_omega=False):
    """Recover exact original files; never replace conflicting files."""
    check_sources()
    dest = Path(directory).resolve()
    dest.mkdir(parents=True, exist_ok=True)
    payload = {MANIFEST[n]["filename"]: data for n, data in SOURCES.items()}
    if include_omega:
        payload[OMEGA["filename"]] = omega_bytes(omega)
    for name, data in payload.items():
        p = dest / name
        require(not p.is_symlink(), "refusing symbolic link: " + str(p))
        if p.exists():
            require(p.is_file() and p.read_bytes() == data, "conflicting target: " + str(p))
    for name, data in payload.items():
        p = dest / name
        if not p.exists():
            with p.open("xb") as f:
                f.write(data)
        require(not p.is_symlink() and p.read_bytes() == data, "extraction mismatch: " + str(p))
    return {"status": "PASS", "directory": str(dest), "files": sorted(payload),
            "byte_preserved": len(payload)}


@contextmanager
def materialized_stack(omega=None):
    """Yield an isolated native stack directory, valid for this context only."""
    with tempfile.TemporaryDirectory(prefix="cornfield-living-harvest-") as tmp:
        dest = Path(tmp)
        extract(dest, omega=omega, include_omega=True)
        yield dest


def _launch(stack, number, arguments, *, capture_output=False, cwd=None, timeout=None):
    require(type(number) is int and number in MANIFEST, "engine must be 1 through 15")
    require(all(isinstance(a, str) for a in arguments), "arguments must be strings")
    path = Path(stack) / MANIFEST[number]["filename"]
    require(sha(path.read_bytes()) == MANIFEST[number]["sha256"], "native source mismatch")
    return subprocess.run([sys.executable, str(path), *arguments], cwd=cwd,
                          capture_output=capture_output, text=True, timeout=timeout,
                          check=False)


def run_engine(number, arguments=(), *, omega=None, capture_output=False, cwd=None, timeout=None):
    """Execute any of the 15 native CLIs; return subprocess.CompletedProcess.

    Persistent fields and output paths remain relative to caller's cwd unless
    explicitly specified. Native --stack or --source overrides are passed as
    requested; they are not attested by the embedded-source pins.
    """
    with materialized_stack(omega) as stack:
        return _launch(stack, number, list(arguments), capture_output=capture_output,
                       cwd=cwd, timeout=timeout)


def selftest(omega=None):
    """Recheck packaging, CLI dispatch and the complete native Engine 15 test."""
    report = check_sources()
    with materialized_stack(omega) as stack:
        for n, record in MANIFEST.items():
            require((stack / record["filename"]).read_bytes() == SOURCES[n], "byte drift")
        require(extract(stack, omega, True)["byte_preserved"] == 16, "re-extraction failed")
        with tempfile.TemporaryDirectory(prefix="harvest-conflict-") as tmp:
            p = Path(tmp) / MANIFEST[15]["filename"]
            p.write_bytes(b"do not overwrite")
            try:
                extract(tmp)
            except IntegrityError:
                require(p.read_bytes() == b"do not overwrite" and len(list(Path(tmp).iterdir())) == 1,
                        "conflict preflight failed")
            else:
                raise IntegrityError("conflicting extraction accepted")
        with tempfile.TemporaryDirectory(prefix="harvest-clean-cwd-") as tmp:
            for n in MANIFEST:
                proc = _launch(stack, n, ["--help"], capture_output=True, cwd=tmp, timeout=60)
                require(proc.returncode == 0 and "usage:" in proc.stdout.lower(),
                        f"engine {n:02d} CLI failed: {proc.stderr[-2000:]}")
            proc = _launch(stack, 15, ["selftest"], capture_output=True, cwd=tmp)
            require(proc.returncode == 0, "native integrated test failed: " + proc.stderr[-4000:])
            native = json.loads(proc.stdout)
            require(native.get("status") == "PASS" and native.get("native_engines_exercised") == 14
                    and native.get("deterministic_full_replay") == "PASS", "unexpected native report")
    return {**report, "version": VERSION, "native_cli_checks": 15,
            "omega_pin_verified": True, "byte_preserved_extraction": 15,
            "conflicting_extraction_rejected": True, "isolated_execution": True,
            "native_harvest": native, "physical_validation": "NOT_PERFORMED",
            "scope": "packaging checks and native structured mathematical research tests"}


def emit(data, out=None):
    text = json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n"
    if out is not None:
        with Path(out).open("x", encoding="utf-8") as fp:
            fp.write(text)
    print(text, end="")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omega", type=Path, help="path to the exact Omega Genesis companion release")
    parser.add_argument("--field", default="living_harvest", help="Engine 15 persistent research directory")
    subs = parser.add_subparsers(dest="command", required=True)
    for name in ("list", "sources", "check"):
        subs.add_parser(name)
    p = subs.add_parser("extract", help="recover all 15 byte-identical original source files")
    p.add_argument("directory", type=Path)
    p.add_argument("--with-omega", action="store_true")
    p = subs.add_parser("engine", help="dispatch a native engine's unmodified command line")
    p.add_argument("number", type=int, choices=range(1, 16))
    p.add_argument("arguments", nargs=argparse.REMAINDER)
    p = subs.add_parser("selftest", help="run package integrity tests and native Engine 15 selftest")
    p.add_argument("--out", type=Path)
    p = subs.add_parser("run", help="run the integrated Living Harvest research cycle")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--rounds", type=int, default=1)
    g.add_argument("--forever", action="store_true")
    p.add_argument("--anchor")
    p.add_argument("--out", type=Path)
    p = subs.add_parser("audit", help="verify stored harvest generations or fully reproduce them")
    p.add_argument("--anchor")
    p.add_argument("--replay", action="store_true")
    p.add_argument("--out", type=Path)
    a = parser.parse_args(argv)
    if a.command in ("list", "sources"):
        emit(manifest())
    elif a.command == "check":
        emit(check_sources())
    elif a.command == "extract":
        emit(extract(a.directory, a.omega, a.with_omega))
    elif a.command == "selftest":
        emit(selftest(a.omega), a.out)
    elif a.command == "engine":
        args = a.arguments[:]
        if args and args[0] == "--":
            args.pop(0)
        return run_engine(a.number, args, omega=a.omega).returncode
    else:
        args = ["--field", a.field]
        if a.out:
            args += ["--out", str(a.out)]
        args += [a.command]
        if a.anchor:
            args += ["--anchor", a.anchor]
        if a.command == "run":
            args += ["--forever"] if a.forever else ["--rounds", str(a.rounds)]
        elif a.replay:
            args += ["--replay"]
        return run_engine(15, args, omega=a.omega).returncode
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("Harvest interrupted.", file=sys.stderr)
        raise SystemExit(130)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "INVALID_OR_UNRESOLVED", "reason": str(exc)}), file=sys.stderr)
        raise SystemExit(2)
