#!/usr/bin/env python3
'''CornfieldLabs Harmonic Husk X | The Living Vault | 1.1 Resonance experimental
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
PolyForm Noncommercial 1.0.0: https://polyformproject.org/licenses/noncommercial/1.0.0/

Protect the kernel. Preserve the harvest. Verify the truth.
Inspired by HarmonicCrypt (Robert W. Jones, February 27, 2025).
Single-file, local-only research archive utility; not independently security-audited.
Requires Python 3.9+ and cryptography >= 46; OpenSSL 3.5+ CLI for optional
ML-KEM-768, ML-DSA-65 and offline RFC 3161 timestamp operations.
No automatic installation, network access, directory encryption, archive execution,
source deletion, or replacement of existing files. Only explicitly named inputs.
Keep backups; recovery shares are secrets. Never upload private keys or shares.
Harmonic diagnostics are NOT cryptographic security tests.
See `guide`, `--help` and `audit` for operating instructions.
'''
from __future__ import annotations
import argparse, collections, contextlib, getpass, hashlib, hmac, itertools, json
import math, os, random, shutil, struct, subprocess, sys, tempfile, time, warnings
from pathlib import Path

VERSION='1.1-resonance-experimental'
MAGIC=b'CFHUSKX\x01'
LEGACY=b'CFHUSK\x01'
CHUNK=1024*1024
MAX_SIZE=64*1024**3  # bounded per-file key usage, not an unlimited stream
MAX_HEADER=16384
ALG=('aes256gcm','chacha20poly1305')
ROOTS=('argon2id','scrypt','scrypt-mobile')
KEY_TYPES=('ED25519','ML-KEM-768','ML-DSA-65')
DOMAIN=b'CornfieldLabs-Husk-X-v1\0'


def require(condition, message):
    if not condition: raise ValueError(message)


def canon(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')


def strict_json(data):
    def pairs(items):
        result={}
        for k,v in items:
            require(k not in result,'Duplicate JSON key')
            result[k]=v
        return result
    def bad(_): raise ValueError('Nonfinite JSON number')
    return json.loads(data,object_pairs_hook=pairs,parse_constant=bad)


def read_small(path, limit=MAX_HEADER):
    with open(path,'rb') as f: data=f.read(limit+1)
    require(len(data)<=limit,'Input exceeds metadata limit')
    return data


def exact(f,n):
    b=f.read(n)
    require(len(b)==n,'Truncated input')
    return b


def sha(data): return hashlib.sha256(data).hexdigest()


def hash_file(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(CHUNK),b''): h.update(b)
    return h.hexdigest()


def pin(value):
    require(isinstance(value,str) and len(value)==64 and all(c in '0123456789abcdefABCDEF' for c in value),'Expected 64 hex digits')
    return value.lower()


def check_pin(actual,expected):
    require(hmac.compare_digest(actual,pin(expected)),'Fingerprint mismatch')


def unhex(value,n):
    require(isinstance(value,str) and len(value)==2*n,'Invalid field length')
    b=bytes.fromhex(value)
    require(len(b)==n and b.hex()==value,'Noncanonical hexadecimal field')
    return b


def no_output(path):
    require(not os.path.lexists(path),'Output already exists: '+str(path))


@contextlib.contextmanager
def atomic_output(path):
    '''Stage privately; publish by exclusive hard link only after success.
    Filesystems without hard links fail closed. No plaintext overwrite.
    A crash can leave a private staging file; this is not secure deletion.'''
    path=Path(path); no_output(path)
    fd,tmp=tempfile.mkstemp(prefix='.husk-stage-',dir=str(path.parent))
    try:
        with os.fdopen(fd,'wb') as f:
            yield f
            f.flush(); os.fsync(f.fileno())
        os.link(tmp,path)  # never overwrite, even if another process creates path
    finally:
        Path(tmp).unlink(missing_ok=True)


def write_new(path,data):
    with atomic_output(path) as f: f.write(data)


def secret(prompt='Passphrase: ',confirm=False):
    with warnings.catch_warnings():
        warnings.simplefilter('error',getpass.GetPassWarning)
        p=getpass.getpass(prompt)
        require(p and '\n' not in p and '\r' not in p and '\0' not in p,'Invalid passphrase')
        if confirm:
            require(len(p)>=16,'Use a strong unique randomly generated passphrase of at least 16 characters')
            require(p==getpass.getpass('Repeat passphrase: '),'Passphrases differ')
    return p.encode('utf-8')


def derive(password,salt,profile):
    require(isinstance(password,bytes) and password,'Passphrase required')
    if profile=='argon2id':
        from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
        return Argon2id(salt=salt,length=32,iterations=3,lanes=1,memory_cost=65536).derive(password)
    from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    require(profile in ROOTS,'Unsupported KDF')
    return Scrypt(salt=salt,length=32,n=2**(15 if profile=='scrypt-mobile' else 17),r=8,p=1).derive(password)


def aead(algorithm,key):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    require(algorithm in ALG,'Unsupported cipher')
    return AESGCM(key) if algorithm==ALG[0] else ChaCha20Poly1305(key)


def hkdf(shared,salt):
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    from cryptography.hazmat.primitives import hashes
    return HKDF(algorithm=hashes.SHA256(),length=32,salt=salt,info=DOMAIN+b'ML-KEM-768').derive(shared)


def ssl(*args,stdin=None):
    # Fixed argument vectors; no shell or external URL, no private secrets in argv.
    exe=shutil.which('openssl')
    require(exe is not None,'OpenSSL CLI not available')
    p=subprocess.run([exe,*map(str,args)],input=stdin if stdin is not None else b'',stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    require(p.returncode==0,'OpenSSL operation failed: '+str(args[0]))
    return p.stdout


def passline(password):
    require(password and b'\n' not in password and b'\r' not in password and b'\0' not in password,'Invalid key passphrase')
    return password+b'\n'


def public_type(path):
    text=ssl('pkey','-pubin','-in',Path(path).resolve(),'-text','-noout')
    for name in KEY_TYPES:
        if text.startswith(name.encode()): return name
    raise ValueError('Unsupported public key type')


def generate_keys(kind,private,public,password):
    require(kind in KEY_TYPES,'Unknown key type'); no_output(private); no_output(public)
    require(Path(private).resolve()!=Path(public).resolve(),'Use distinct output paths')
    pem=ssl('genpkey','-algorithm',kind,'-aes-256-cbc','-pass','stdin',stdin=passline(password))
    with tempfile.TemporaryDirectory(prefix='husk-key-') as td:
        p=Path(td)/'private.pem'; write_new(p,pem)
        pub=ssl('pkey','-in',p,'-passin','stdin','-pubout',stdin=passline(password))
        # Strengthen the default PKCS#8 password envelope before publication.
        pem=ssl('pkcs8','-topk8','-in',p,'-passin','stdin','-passout','stdin','-v2','aes-256-cbc','-iter','600000',stdin=passline(password)*2)
    write_new(private,pem); write_new(public,pub)
    return sha(pub)


def encapsulate(public,expected):
    check_pin(hash_file(public),expected); require(public_type(public)=='ML-KEM-768','ML-KEM-768 public key required')
    with tempfile.TemporaryDirectory(prefix='husk-kem-') as td:
        c,s=Path(td)/'ct',Path(td)/'secret'
        ssl('pkeyutl','-encap','-inkey',Path(public).resolve(),'-pubin','-out',c,'-secret',s)
        ct,shared=read_small(c,1088),read_small(s,32)
        require(len(ct)==1088 and len(shared)==32,'Unexpected KEM dimensions')
        return ct,shared


def decapsulate(private,password,ct):
    with tempfile.TemporaryDirectory(prefix='husk-kem-') as td:
        c,s=Path(td)/'ct',Path(td)/'secret'; write_new(c,ct)
        ssl('pkeyutl','-decap','-inkey',Path(private).resolve(),'-passin','stdin','-in',c,'-secret',s,stdin=passline(password))
        shared=read_small(s,32); require(len(shared)==32,'Unexpected KEM secret length')
        return shared


def create_header(size,algorithm,profile,password,recipient=None,public_pin=None):
    require(type(size) is int and 0<=size<=MAX_SIZE,'File exceeds 64 GiB policy')
    require(algorithm in ALG,'Unknown algorithm')
    data_key=os.urandom(32)
    meta={'v':1,'size':size,'chunk':CHUNK,'algorithm':algorithm,'id':os.urandom(16).hex(),
          'nonce':os.urandom(4).hex(),'salt':os.urandom(16).hex(),'wrap_nonce':os.urandom(12).hex()}
    salt=bytes.fromhex(meta['salt'])
    if recipient is None:
        require(profile in ROOTS,'Unknown KDF'); meta['root']=profile
        kek=derive(password,salt,profile)
    else:
        ct,shared=encapsulate(recipient,public_pin); meta.update(root='ml-kem-768',kem=ct.hex())
        kek=hkdf(shared,salt)
    meta['wrapped']=aead('aes256gcm',kek).encrypt(bytes.fromhex(meta['wrap_nonce']),data_key,DOMAIN+b'wrap'+canon(meta)).hex()
    raw=canon(meta); header=MAGIC+struct.pack('>I',len(raw))+raw
    return header,meta,data_key


def parse_header(f):
    require(exact(f,len(MAGIC))==MAGIC,'Not a Husk X envelope')
    n=struct.unpack('>I',exact(f,4))[0]; require(0<n<=MAX_HEADER,'Invalid header size')
    raw=exact(f,n); meta=strict_json(raw)
    require(isinstance(meta,dict) and canon(meta)==raw,'Noncanonical header')
    fields={'v','size','chunk','algorithm','id','nonce','salt','wrap_nonce','root','wrapped'}
    if meta.get('root')=='ml-kem-768': fields.add('kem')
    require(set(meta)==fields,'Unknown or missing header fields')
    require(type(meta['v']) is int and meta['v']==1 and type(meta['chunk']) is int and meta['chunk']==CHUNK,'Unsupported format')
    require(type(meta['size']) is int and 0<=meta['size']<=MAX_SIZE,'Invalid file size')
    require(meta['algorithm'] in ALG and meta['root'] in (*ROOTS,'ml-kem-768'),'Unsupported algorithm')
    for key,nbytes in [('id',16),('nonce',4),('salt',16),('wrap_nonce',12),('wrapped',48)]: unhex(meta[key],nbytes)
    if 'kem' in meta: unhex(meta['kem'],1088)
    return MAGIC+struct.pack('>I',n)+raw,meta


def unwrap(meta,password,private=None):
    salt=bytes.fromhex(meta['salt'])
    if meta['root']=='ml-kem-768':
        require(private is not None,'Recipient private key required')
        kek=hkdf(decapsulate(private,password,bytes.fromhex(meta['kem'])),salt)
    else:
        require(private is None,'This envelope uses a passphrase')
        kek=derive(password,salt,meta['root'])
    fields=dict(meta); wrapped=bytes.fromhex(fields.pop('wrapped'))
    return aead('aes256gcm',kek).decrypt(bytes.fromhex(meta['wrap_nonce']),wrapped,DOMAIN+b'wrap'+canon(fields))


def records(size):
    for i in range((size+CHUNK-1)//CHUNK): yield i,min(CHUNK,size-i*CHUNK),0
    yield (size+CHUNK-1)//CHUNK,0,1  # mandatory authenticated final record


def nonce_aad(header_hash,meta,i,n,final):
    index=struct.pack('>Q',i)
    return bytes.fromhex(meta['nonce'])+index,DOMAIN+b'record'+header_hash+index+struct.pack('>IB',n,final)


def encrypt_stream(chunks,out,header,meta,key):
    out.write(header); hh=hashlib.sha256(header).digest(); cipher=aead(meta['algorithm'],key); h=hashlib.sha256()
    it=iter(chunks)
    for i,n,final in records(meta['size']):
        if final:
            require(next(it,None) is None,'Input size changed'); data=b''
        else:
            data=next(it,None); require(data is not None and len(data)==n,'Input size changed'); h.update(data)
        nonce,aad=nonce_aad(hh,meta,i,n,final); out.write(cipher.encrypt(nonce,data,aad))
    return h.hexdigest()


def decrypt_stream(f,header,meta,key):
    hh=hashlib.sha256(header).digest(); cipher=aead(meta['algorithm'],key)
    for i,n,final in records(meta['size']):
        nonce,aad=nonce_aad(hh,meta,i,n,final)
        data=cipher.decrypt(nonce,exact(f,n+16),aad)
        if final: require(not f.read(1),'Trailing data')
        else: yield data


def seal(source,destination,password=None,algorithm=ALG[0],profile=ROOTS[0],recipient=None,public_pin=None):
    no_output(destination)
    with open(source,'rb') as f:
        size=os.fstat(f.fileno()).st_size
        header,meta,key=create_header(size,algorithm,profile,password,recipient,public_pin)
        with atomic_output(destination) as out:
            digest=encrypt_stream(iter(lambda:f.read(CHUNK),b''),out,header,meta,key)
    return {'kernel_sha256':digest,'husk_sha256':hash_file(destination),'bytes':size,'archive_id':meta['id']}


def restore(source,destination=None,password=None,expected=None,private=None,recovery=None):
    if destination is not None: no_output(destination)
    with open(source,'rb') as f:
        header,meta=parse_header(f)
        key=unwrap(meta,password,private) if recovery is None else recover_key(recovery,meta['id'])
        h=hashlib.sha256()
        with (atomic_output(destination) if destination is not None else contextlib.nullcontext(None)) as out:
            for b in decrypt_stream(f,header,meta,key):
                h.update(b)
                if out is not None: out.write(b)
            digest=h.hexdigest()
            if expected is not None: check_pin(digest,expected)
    return {'authenticated':True,'kernel_sha256':digest,'bytes':meta['size'],'archive_id':meta['id']}


def rotate(source,destination,old_password,new_password,profile=ROOTS[0],algorithm=ALG[0],private=None):
    no_output(destination)
    with open(source,'rb') as f:
        old,meta=parse_header(f); key=unwrap(meta,old_password,private)
        new,nm,nk=create_header(meta['size'],algorithm,profile,new_password)
        with atomic_output(destination) as out:
            digest=encrypt_stream(decrypt_stream(f,old,meta,key),out,new,nm,nk)
    return {'kernel_sha256':digest,'new_archive_id':nm['id'],'old_husk_retained':True}


def legacy_open(source,destination,password,expected=None):
    blob=read_small(source,64*1024**2+64)
    require(blob.startswith(LEGACY) and len(blob)>=len(LEGACY)+1+16+12+16,'Not an original Husk v1 envelope')
    i=len(LEGACY); alg=blob[i]; require(alg in (1,2),'Unsupported legacy cipher')
    salt=blob[i+1:i+17]; nonce=blob[i+17:i+29]; header=blob[:i+29]
    data=aead(ALG[alg-1],derive(password,salt,'scrypt')).decrypt(nonce,blob[i+29:],header)
    if expected is not None: check_pin(sha(data),expected)
    write_new(destination,data); return {'kernel_sha256':sha(data),'bytes':len(data)}

# Distributed Harvest: experimental Shamir sharing over GF(256), AES polynomial.
# Recovery is authenticated by the original envelope, not by the share checksum.
# Shares are plaintext SECRET material; use independently protected locations.
def gf_mul(a,b):
    result=0
    for _ in range(8):
        if b&1: result^=a
        a=((a<<1)^ (0x11b if a&128 else 0))&255; b>>=1
    return result


def gf_pow(a,n):
    r=1
    while n:
        if n&1:r=gf_mul(r,a)
        a=gf_mul(a,a); n>>=1
    return r


def split_key(key,t,n):
    require(type(t) is int and type(n) is int and 2<=t<=n<=16,'Require 2 <= threshold <= shares <= 16')
    polys=[bytes([b])+os.urandom(t-1) for b in key]
    def eval_poly(p,x):
        y=0
        for coefficient in reversed(p): y=gf_mul(y,x)^coefficient
        return y
    return [(x,bytes(eval_poly(p,x) for p in polys)) for x in range(1,n+1)]


def interpolate(points,x=0):
    result=bytearray(32)
    for i,(xi,yi) in enumerate(points):
        num=den=1
        for j,(xj,_) in enumerate(points):
            if i!=j: num=gf_mul(num,x^xj); den=gf_mul(den,xi^xj)
        require(den!=0,'Duplicate share index')
        coef=gf_mul(num,gf_pow(den,254))
        for k,b in enumerate(yi): result[k]^=gf_mul(b,coef)
    return bytes(result)


def make_shares(source,directory,t,n,password,private=None):
    require(2<=t<=n<=16,'Invalid threshold'); no_output(directory)
    with open(source,'rb') as f:
        header,meta=parse_header(f); key=unwrap(meta,password,private)
        for _ in decrypt_stream(f,header,meta,key): pass
    directory=Path(directory); directory.mkdir(mode=0o700)
    set_id=os.urandom(16).hex()
    for x,y in split_key(key,t,n):
        obj={'format':'husk-x-share-v1','id':meta['id'],'set_id':set_id,'t':t,'n':n,'x':x,'y':y.hex()}
        obj['checksum']=sha(canon(obj)); write_new(directory/f'secret-share-{x:02}.json',canon(obj))
    return {'archive_id':meta['id'],'threshold':t,'shares':n,'warning':'SECRET shares: store separately; never publish'}


def recover_key(paths,archive_id):
    require(2<=len(paths)<=16,'Invalid number of share files'); points=[]; params=None
    for path in paths:
        obj=strict_json(read_small(path,4096))
        require(isinstance(obj,dict) and set(obj)=={'format','id','set_id','t','n','x','y','checksum'},'Invalid share fields')
        checksum=obj.pop('checksum'); check_pin(sha(canon(obj)),checksum)
        require(obj['format']=='husk-x-share-v1' and obj['id']==archive_id,'Share belongs to another envelope')
        t,n,x=obj['t'],obj['n'],obj['x']; require(all(type(v) is int for v in (t,n,x)) and 2<=t<=n<=16 and 1<=x<=n,'Invalid share parameters')
        unhex(obj['set_id'],16)
        if params is None: params=(t,n,obj['set_id'])
        require(params==(t,n,obj['set_id']) and x not in [p[0] for p in points],'Conflicting or duplicate share')
        points.append((x,unhex(obj['y'],32)))
    t,n,_=params; require(len(points)>=t,'Insufficient shares')
    basis=points[:t]
    for x,y in points[t:]: require(hmac.compare_digest(interpolate(basis,x),y),'Inconsistent extra share')
    return interpolate(basis)

# Regenerative Kernel: two data stripes and a single XOR parity stripe.
# Operates on encrypted bytes only; one known missing/corrupt shard recoverable.
def xor_bytes(a,b): return (int.from_bytes(a,'little')^int.from_bytes(b,'little')).to_bytes(len(a),'little')


def shard(source,directory):
    with open(source,'rb') as f:
        header,meta=parse_header(f)
        expected=len(header)+meta['size']+16*((meta['size']+CHUNK-1)//CHUNK+1)
        require(os.fstat(f.fileno()).st_size==expected,'Invalid encrypted envelope length')
    no_output(directory); directory=Path(directory); directory.mkdir(mode=0o700)
    names=['data-0.bin','data-1.bin','parity.bin']; h=hashlib.sha256(); size=0
    with contextlib.ExitStack() as stack:
        f=stack.enter_context(open(source,'rb')); outs=[stack.enter_context(atomic_output(directory/x)) for x in names]
        while True:
            a=f.read(CHUNK)
            if not a: break
            b=f.read(CHUNK); h.update(a); h.update(b); size+=len(a)+len(b)
            a=a.ljust(CHUNK,b'\0'); b=b.ljust(CHUNK,b'\0')
            for out,part in zip(outs,(a,b,xor_bytes(a,b))): out.write(part)
    obj={'format':'husk-x-parity-v1','size':size,'chunk':CHUNK,'source_sha256':h.hexdigest(),'shards':{name:hash_file(directory/name) for name in names}}
    raw=canon(obj); write_new(directory/'manifest.json',raw)
    return {'manifest_sha256':sha(raw),'husk_sha256':h.hexdigest(),'bytes':size}


def repair(directory,destination,manifest_pin):
    directory=Path(directory); raw=read_small(directory/'manifest.json'); check_pin(sha(raw),manifest_pin); obj=strict_json(raw)
    names=['data-0.bin','data-1.bin','parity.bin']
    require(set(obj)=={'format','size','chunk','source_sha256','shards'} and obj['format']=='husk-x-parity-v1' and obj['chunk']==CHUNK and set(obj['shards'])==set(names),'Invalid shard manifest')
    size=obj['size']; require(type(size) is int and 0<size<=MAX_SIZE+2*1024**2,'Invalid shard size')
    rows=(size+2*CHUNK-1)//(2*CHUNK); bad=[]
    for i,name in enumerate(names):
        p=directory/name
        if not p.is_file() or p.stat().st_size!=rows*CHUNK or hash_file(p)!=pin(obj['shards'][name]): bad.append(i)
    require(len(bad)<=1,'More than one missing or corrupt shard')
    h=hashlib.sha256(); remaining=size
    with contextlib.ExitStack() as stack:
        fs=[None if i in bad else stack.enter_context(open(directory/name,'rb')) for i,name in enumerate(names)]
        out=stack.enter_context(atomic_output(destination))
        for _ in range(rows):
            chunks=[exact(f,CHUNK) if f is not None else None for f in fs]
            if 0 in bad: chunks[0]=xor_bytes(chunks[1],chunks[2])
            if 1 in bad: chunks[1]=xor_bytes(chunks[0],chunks[2])
            for b in chunks[:2]:
                part=b[:min(remaining,CHUNK)]; remaining-=len(part); h.update(part); out.write(part)
        require(remaining==0,'Incomplete repair'); check_pin(h.hexdigest(),obj['source_sha256'])
    return {'husk_sha256':h.hexdigest(),'repaired_shards':len(bad)}

# Eternal Seal: detached signatures of a domain-separated SHA-512 file digest.
# Application format, not standardized Ed25519ph or HashML-DSA.
def signature_msg(source):
    h=hashlib.sha512()
    with open(source,'rb') as f:
        for b in iter(lambda:f.read(CHUNK),b''): h.update(b)
    return DOMAIN+b'detached-signature\0'+h.digest()


def sign(source,private,destination,password):
    no_output(destination)
    with tempfile.TemporaryDirectory(prefix='husk-sign-') as td:
        m,s=Path(td)/'message',Path(td)/'sig'; write_new(m,signature_msg(source))
        ssl('pkeyutl','-sign','-rawin','-in',m,'-inkey',Path(private).resolve(),'-passin','stdin','-out',s,stdin=passline(password))
        sig=read_small(s,4096); require(len(sig) in (64,3309),'Unsupported signature algorithm')
        write_new(destination,sig)
    return {'signature_bytes':len(sig),'source_sha256':hash_file(source)}


def verify_signature(source,public,signature,expected):
    check_pin(hash_file(public),expected); kind=public_type(public)
    require(kind in ('ED25519','ML-DSA-65'),'Signing public key required')
    sig=read_small(signature,4096); require(len(sig)==(64 if kind=='ED25519' else 3309),'Unexpected signature size')
    with tempfile.TemporaryDirectory(prefix='husk-sign-') as td:
        m=Path(td)/'message'; write_new(m,signature_msg(source))
        ssl('pkeyutl','-verify','-rawin','-in',m,'-inkey',Path(public).resolve(),'-pubin','-sigfile',Path(signature).resolve())
    return {'signature_verified':True,'algorithm':kind}


def timestamp_request(source,destination):
    query=ssl('ts','-query','-data',Path(source).resolve(),'-sha256','-cert'); write_new(destination,query)
    return {'request_created':True,'source_sha256':hash_file(source),'note':'No request sent; obtain response separately from a trusted TSA'}


def timestamp_verify(source,response,ca,ca_pin):
    check_pin(hash_file(ca),ca_pin)
    ssl('ts','-verify','-data',Path(source).resolve(),'-in',Path(response).resolve(),'-CAfile',Path(ca).resolve())
    return {'timestamp_verified':True,'note':'Relative to supplied trust anchor and OpenSSL certificate validation; retain timestamp response and chain'}

# Harmonic Microscope: public/synthetic data only. Histogram DFT plus ordered
# statistics, demonstrating why a histogram spectrum cannot certify randomness.
def spectrum(source):
    counts=[0]*256; n=0; transitions=0; prev=None; sx=sy=sxx=syy=sxy=0; pairs=0
    block_entropy=[]
    with open(source,'rb') as f:
        for data in iter(lambda:f.read(CHUNK),b''):
            local=collections.Counter(data); n+=len(data)
            for b,c in local.items(): counts[b]+=c
            block_entropy.append(-sum((c/len(data))*math.log2(c/len(data)) for c in local.values()))
            for b in data:
                if prev is not None:
                    pairs+=1; transitions+=b!=prev; sx+=prev; sy+=b; sxx+=prev*prev; syy+=b*b; sxy+=prev*b
                prev=b
    require(n>0,'Empty input')
    modes=[]
    for k in range(256):
        re=sum(c*math.cos(math.tau*k*j/256) for j,c in enumerate(counts))/n
        im=sum(c*math.sin(math.tau*k*j/256) for j,c in enumerate(counts))/n
        modes.append(re*re+im*im)
    rhs=256*sum(c*c for c in counts)/(n*n)
    den=(pairs*sxx-sx*sx)*(pairs*syy-sy*sy)
    correlation=(pairs*sxy-sx*sy)/math.sqrt(den) if den>0 else None
    return {'bytes':n,'entropy_bits_per_byte':-sum(c/n*math.log2(c/n) for c in counts if c),'spectral_energy':sum(modes),'parseval_rhs':rhs,'parseval_error':abs(sum(modes)-rhs),'non_dc_energy':sum(modes[1:]),'lag1_correlation':correlation,'transition_fraction':transitions/pairs if pairs else None,'block_entropy_min':min(block_entropy),'block_entropy_max':max(block_entropy),'warning':'Descriptive public-data diagnostics, not evidence of cryptographic security'}

# ---------------------------------------------------------------------------
# HarmonicCrypt Laboratory: historical mathematical reproduction only.
# Source: Robert W. Jones, HarmonicCrypt, 2025-02-27, Appendix A.1/A.2/A.3.
# No function in this section participates in seal/open/rotate/key derivation.
# Deliberately retains the historical weaknesses for public synthetic research.
# ---------------------------------------------------------------------------
def _lab_numpy():
    import numpy as np
    return np


def harmonic_2025_key(values, benchmark=False):
    """Appendix A.1 (SHA-512) or A.2 (SHA-256); not a secure KDF."""
    np = _lab_numpy()
    x = np.asarray(values)
    require(x.ndim == 1 and x.size > 0 and np.isfinite(x).all(), 'Finite nonempty vector required')
    encoded = np.clip((np.sin(x)+np.cos(x))*127+128,0,255).astype(np.uint8)
    return (hashlib.sha256 if benchmark else hashlib.sha512)(encoded.tobytes()).digest()


def harmonic_2025_transform(data, key):
    """Historical A.1/A.2 waveform XOR, including the original length dependence."""
    np = _lab_numpy()
    data = bytes(data)
    wave = (np.sin(np.linspace(0,np.pi,len(data)))*127+128).astype(np.uint8)
    stream = np.frombuffer(hashlib.shake_256(key).digest(len(data)), dtype=np.uint8)
    return (np.frombuffer(data,dtype=np.uint8)^stream^wave).tobytes()


def harmonic_2025_encrypt(data,key):
    """Historical padded A.1/A.2 encryption. PUBLIC EXPERIMENT ONLY."""
    data=bytes(data); pad=32-len(data)%32
    return harmonic_2025_transform(data+bytes([pad])*pad,key)


def harmonic_2025_decrypt(data,key):
    """Historical valid-data inverse, with added strict padding validation."""
    require(len(data)>0 and len(data)%32==0,'Invalid historical ciphertext length')
    plain=harmonic_2025_transform(data,key); pad=plain[-1]
    require(1<=pad<=32 and plain.endswith(bytes([pad])*pad),'Invalid historical padding')
    return plain[:-pad]


def harmonic_50_stream(values,size):
    """Appendix A.3: SHA-256 of raw NumPy waveform bytes, repeated to size.
    Dtype/platform matter in this historical encoding. NOT a secure stream.
    """
    np=_lab_numpy(); x=np.asarray(values)
    require(x.ndim==1 and x.size>0 and np.isfinite(x).all(),'Finite nonempty vector required')
    require(type(size) is int and 0<=size<=4*1024**2,'Laboratory size limit')
    material=hashlib.sha256((np.sin(x)+np.cos(x)).tobytes()).digest()
    return material*(size//32)+material[:size%32]


def harmonic_50_pack(message,values,layers=(),embedded=b''):
    """Historical A.3 layered XOR representation; no secrecy guarantee."""
    def transform(blob): return bytes(a^b for a,b in zip(blob,harmonic_50_stream(values,len(blob))))
    pieces=[bytes(message)]+[bytes(x).hex().encode('ascii') for x in layers]
    if embedded: pieces.append(bytes(embedded).hex().encode('ascii'))
    return b''.join(transform(x) for x in pieces)


def harmonic_50_unpack(blob,values,message_length,layer_lengths=(),embedded_length=0):
    """A.3 valid-input reconstruction, fixing offset initialization and strict hex parsing.
    Layer lengths and embedded length denote encoded byte lengths.
    """
    lengths=[message_length,*layer_lengths,embedded_length]
    require(all(type(x) is int and x>=0 for x in lengths) and sum(lengths)==len(blob),'Invalid layer lengths')
    out=[]; offset=0
    for size in lengths:
        part=blob[offset:offset+size]; offset+=size
        out.append(bytes(a^b for a,b in zip(part,harmonic_50_stream(values,size))))
    return out[0],[bytes.fromhex(x.decode('ascii')) for x in out[1:-1]],bytes.fromhex(out[-1].decode('ascii'))


def prime_gap_sequence(count):
    """First count genuine consecutive-prime differences, not a list of primes."""
    require(type(count) is int and 1<=count<=4096,'Prime-gap count must be 1..4096')
    primes=[2]; candidate=3
    while len(primes)<=count:
        if all(candidate%p for p in primes if p*p<=candidate): primes.append(candidate)
        candidate+=2
    return [b-a for a,b in zip(primes,primes[1:])]


def waveform_diagnostics(values):
    """Positional Fourier energy and multiscale Haar energy; real public vectors only."""
    np=_lab_numpy(); x=np.asarray(values,dtype=np.float64)
    require(x.ndim==1 and 2<=x.size<=65536 and np.isfinite(x).all(),'Finite diagnostic vector of length 2..65536 required')
    n=x.size; centered=x-x.mean(); power=np.abs(np.fft.fft(centered))**2/n
    e=float(np.dot(centered,centered)); detail=[]; y=x.copy()
    # Carry an unmatched sample unchanged to preserve the orthonormal energy identity.
    while len(y)>1:
        even=len(y)//2*2; a=y[:even:2]; b=y[1:even:2]
        d=(a-b)/math.sqrt(2); detail.append(float(np.dot(d,d)))
        y=np.concatenate(((a+b)/math.sqrt(2),y[even:]))
    haar=sum(detail)+float(np.dot(y,y)); raw=float(np.dot(x,x))
    peak=int(np.argmax(power[1:n//2+1]))+1
    return {'length':int(n),'centered_energy':e,'fft_energy':float(power.sum()),
            'fft_parseval_error':abs(float(power.sum())-e),'dominant_non_dc_bin':peak,
            'dominant_power_fraction':float(power[peak]/e) if e else 0.0,
            'haar_detail_energies':detail,'haar_energy_error':abs(haar-raw),
            'lag1_centered_product':float(np.dot(centered[:-1],centered[1:])/(n-1)),
            'position_power':power}


def harmonic_lab(seed=20261202):
    """Reproduce the historical algorithms on generated PUBLIC fixtures only.
    No file inputs, credentials, network calls, or modifications of the freezer.
    """
    np=_lab_numpy(); rng=random.Random(seed); checks=[]; start=time.perf_counter()
    def ok(name,condition):
        require(bool(condition),'Harmonic laboratory check failed: '+name); checks.append(name)
    sample=np.array([2,3,5,7,11,13,17,19,23,29])
    values=np.array([2,3,5,7,11,13])
    for benchmark in (False,True):
        key=harmonic_2025_key(sample,benchmark)
        for n in (0,1,31,32,33,64,257,4096):
            plain=rng.randbytes(n); enc=harmonic_2025_encrypt(plain,key)
            ok(f'A.1/A.2 historical roundtrip {benchmark} {n}',harmonic_2025_decrypt(enc,key)==plain)
            # Independent scalar XOR of NumPy waveform and SHAKE bytes.
            pad=32-n%32; padded=plain+bytes([pad])*pad
            wave=(np.sin(np.linspace(0,np.pi,len(padded)))*127+128).astype(np.uint8).tobytes()
            ref=bytes(a^b^c for a,b,c in zip(padded,hashlib.shake_256(key).digest(len(padded)),wave))
            ok(f'A.1/A.2 reference equality {benchmark} {n}',enc==ref)
    try: harmonic_2025_decrypt(b'',key)
    except ValueError: ok('invalid empty historical ciphertext rejected',True)
    else: ok('invalid empty historical ciphertext rejected',False)
    for layers,embedded in [((),b''),((b'public layer',b'\x00\xff'),b''),((),b'public demo key'),((b'layer one',b'layer two'),b'public demo key')]:
        message=b'Public HarmonicCrypt 2025 fixture'
        packed=harmonic_50_pack(message,values,layers,embedded)
        recovered=harmonic_50_unpack(packed,values,len(message),[2*len(x) for x in layers],2*len(embedded))
        ok('A.3 layered reconstruction',recovered==(message,list(layers),embedded))
    ok('A.3 repeated 32 byte pattern (historical limitation)',harmonic_50_stream(values,96)==harmonic_50_stream(values,32)*3)
    p=b'A'*64; q=b'B'*64; c=harmonic_2025_encrypt(p,key); d=harmonic_2025_encrypt(q,key)
    ok('A.1 reused public fixture mask (historical limitation)',bytes(a^b for a,b in zip(c,d))[:64]==bytes(a^b for a,b in zip(p,q)))
    gaps=prime_gap_sequence(1024); ok('first prime gaps',gaps[:10]==[1,2,2,4,2,4,2,4,6,2])
    gapwave=np.sin(np.array(gaps))+np.cos(np.array(gaps)); shuffled=list(gaps); rng.shuffle(shuffled)
    shuffled_wave=np.sin(np.array(shuffled))+np.cos(np.array(shuffled))
    n=1024; t=np.arange(n)/n; phase_signal=0.7*np.sin(math.tau*7*t+0.4)+0.3*np.cos(math.tau*19*t-0.7)
    signal_metrics=waveform_diagnostics(phase_signal)
    ok('known sinusoidal frequency',signal_metrics['dominant_non_dc_bin']==7)
    ok('known sinusoidal energy',abs(signal_metrics['centered_energy']-n*(0.7**2+0.3**2)/2)<1e-9)
    samples={'original_prime_list':np.sin(sample)+np.cos(sample),'true_prime_gaps':gapwave,'shuffled_prime_gaps':shuffled_wave,
             'phase_signal':phase_signal,'ordered_bytes':np.tile(np.arange(256),64),'grouped_bytes':np.repeat(np.arange(256),64),
             'odd_length_control':np.array([1,3,2,7,0])}
    metrics={}; powers={}
    for name,vec in samples.items():
        result=waveform_diagnostics(vec); powers[name]=result.pop('position_power'); metrics[name]=result
        scale=max(1,float(np.dot(vec.astype(float),vec.astype(float))))
        ok(name+' FFT Parseval',result['fft_parseval_error']<1e-10*scale)
        ok(name+' Haar energy identity',result['haar_energy_error']<1e-10*scale)
    ok('prime-gap multiset conserved under shuffle',sorted(gaps)==sorted(shuffled))
    ok('prime-gap spectral ordering difference',not np.allclose(powers['true_prime_gaps'],powers['shuffled_prime_gaps']))
    ok('byte histogram twins',np.array_equal(np.sort(samples['ordered_bytes']),np.sort(samples['grouped_bytes'])))
    ok('positional spectrum distinguishes histogram twins',not np.allclose(powers['ordered_bytes'],powers['grouped_bytes']))
    # Many-to-one clipping/quantization study over a public integer grid.
    grid=np.arange(4096); waveform=np.sin(grid)+np.cos(grid); codes=np.clip(waveform*127+128,0,255).astype(np.uint8)
    occupied=int(len(np.unique(codes))); ok('historical quantization is many-to-one',occupied<grid.size)
    return {'version':VERSION,'seed':seed,'numpy':np.__version__,'passed':len(checks),'checks':checks,
            'seconds':round(time.perf_counter()-start,3),'scope':'Historical experimental reproduction on synthetic/public inputs only; NOT security validation',
            'prime_gap_first_ten':gaps[:10],'prime_gap_count':len(gaps),'quantization':{'public_inputs':int(grid.size),'distinct_byte_codes':occupied,'clipped_low':int(np.sum(waveform*127+128<0)),'clipped_high':int(np.sum(waveform*127+128>255))},'waveform_metrics':metrics,
            'historical_corrections':['A.1/A.2 demo class-name typo corrected by functional interface','Strict padding validation added','A.3 offset initialized even without hidden layers; explicit byte lengths and strict hexadecimal decoding','Original raw NumPy dtype-dependent representation retained in A.3'],
            'warning':'No historical cipher is wired into production envelope operations. Never use these historical routines for private data.'}


GUIDE=r'''
CORNFIELDLABS HARMONIC HUSK X — THE LIVING VAULT
Roots derive. Kernel contains. Husk protects. Harvest recovers. Seal authenticates.

INSTALL: Python >=3.9; install a compatible cryptography >=46 separately.
Optional OpenSSL >=3.5 CLI for recipient encryption, signatures and timestamps.
Use a trusted local filesystem supporting exclusive hard links; on Android this
may require app-private storage rather than Downloads. No network calls.

BASIC WORKFLOW (replace placeholders; passphrases prompted, never in argv):
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py seal research.zip research.huskx
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py check research.huskx --expected ORIGINAL_SHA256
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py open research.huskx restored.zip --expected ORIGINAL_SHA256
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py rotate research.huskx rotated.huskx
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py legacy-open old.husk restored.zip

ROOTS: --root argon2id (default, 64 MiB, 3 passes, 1 lane), scrypt (128 MiB),
  or scrypt-mobile (32 MiB, weaker profile; use strong random passphrase).
  --algorithm aes256gcm or chacha20poly1305. 1 MiB authenticated records,
  random per-file data key, counter nonces, authenticated header and end record.
  64 GiB per-envelope policy limit. Each archive has a fresh random key.
  Rotate authenticates the entire old envelope and writes a separate new one;
  the old envelope and old keys remain usable. It does not revoke old copies.

QUANTUM HUSK (optional OpenSSL 3.5+):
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py keygen ML-KEM-768 private.pem public.pem
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py seal research.zip research.huskx --recipient public.pem --public-key-sha256 TRUSTED_PUBLIC_KEY_SHA256
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py open research.huskx restored.zip --private-key private.pem
  ML-KEM-768 encapsulates a secret; HKDF-SHA256 derives the wrapping key.
  This is recipient mode, not a hybrid or an additional password factor.
  The recipient key must be independently authenticated. Do not publish private.pem.

DISTRIBUTED HARVEST (experimental Shamir sharing, not an audited secret store):
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py shares research.huskx secret_shares --threshold 3 --count 5
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py recover research.huskx restored.zip secret_shares/secret-share-01.json secret_shares/secret-share-03.json secret_shares/secret-share-05.json
  Store individual secret shares in separately protected locations. Anyone with
  the threshold can decrypt. Shares bypass password/recipient controls by design.
  Share checksums detect accidents only; AEAD checks recovered keys. Corrupt
  shares are rejected, not automatically located or corrected. New envelopes
  require new shares. Never publish shares, keys, or private kernels.

REGENERATIVE KERNEL (encrypted bytes, single-shard erasure recovery):
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py shard research.huskx protected_shards
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py repair protected_shards rebuilt.huskx --manifest-pin TRUSTED_MANIFEST_SHA256
  Two data stripes and one XOR parity stripe, with individually hashed shards.
  Retain the printed manifest pin independently. Up to one missing or corrupted
  shard is recoverable; two failed shards are not. Authenticate rebuilt.huskx
  with `check` or `open`. This is not general Reed-Solomon coding.

ETERNAL SEAL (optional OpenSSL):
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py keygen ED25519 signing.pem signer.pem
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py keygen ML-DSA-65 pq-signing.pem pq-signer.pem
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py sign research.huskx signing.pem research.sig
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py verify-signature research.huskx signer.pem research.sig --public-key-sha256 TRUSTED_PUBLIC_KEY_SHA256
  The detached signature covers a domain-separated SHA-512 file digest.
  Generated private PEMs use PKCS#8 AES-256-CBC with 600,000 PBKDF2 iterations.
  It establishes authenticity relative to a trusted key, not a mathematical proof.
  This custom signature format is not Ed25519ph or HashML-DSA.
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py timestamp-request research.huskx research.tsq
  Obtain an RFC 3161 response from a trusted authority separately (not automated).
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py timestamp-verify research.huskx research.tsr trusted-ca.pem --ca-sha256 TRUSTED_CA_SHA256
  This checks response binding and chain relative to the supplied trust anchor.
  For long-term validation retain the response, chain and revocation evidence;
  the command is not a long-term validation or legal timestamp service.

HARMONIC MICROSCOPE / HARDY / FORGE:
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py spectrum-public public-synthetic.bin
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py report  # recorded 1 GiB run
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py audit
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py audit --large-mib 1024
  The audit uses ONLY temporary synthetic files and keys. It is not a security
  audit. Spectrum computes all 256 histogram modes, Parseval consistency,
  entropy, lag-one correlation, transition rate and block entropy range.
  Equal histograms can conceal different order; none of these measures proves
  secrecy, unpredictability or mathematical truth. No raw byte statistics printed
  for encrypted private archives unless you explicitly select such a file.
  `check` independently authenticates the stream and optional kernel fingerprint
  without writing a plaintext file. To check a restored Evidence Freezer capsule:
  python CornfieldLabs_Evidence_Freezer.py verify restored.zip --pin MANIFEST_SHA256
  Run mathematical replays separately using trusted source and explicit consent.
  Husk X never runs archived code or silently launches another project module.

HARMONICCRYPT LABORATORY (optional NumPy):
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py harmonic-lab
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py harmonic-lab --seed 20261203
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py resonance-report
  python CornfieldLabs_Harmonic_Husk_X_Resonance.py audit --with-harmonic-lab
  Reproduces Appendix A.1, A.2 and A.3 from HarmonicCrypt (2025), on public
  fixtures only. Genuine prime gaps, positional FFT and multiscale Haar energy.
  NumPy is needed only for the laboratory. Historical ciphers are deliberately
  NOT wired into the vault encryption, and are not safe for confidential data.

LIMITS: Experimental custom envelope and recovery formats, not independently
security-reviewed. The original 2026 capsule is unchanged. Keep the original
public archive, manifest pin, signing trust roots and backups separately. The
program cannot erase Python memory or guarantee secure deletion. Staged plaintext
and temporary key files may remain after crashes; use a trusted encrypted local
filesystem. No protection against a compromised device or simultaneous input
modification; do not run on files that another process is changing. Secret output
directories must not exist. Partial share/shard sets may remain after interruption.
Do not publish private plaintext fingerprints or audit output revealing private
file details unless disclosure is intended. Never treat successful regression
tests as a proof of security. No automatic
networking, source deletion, in-place encryption or directory scanning.
References: https://cryptography.io/en/stable/hazmat/primitives/aead/
https://docs.openssl.org/3.5/man1/openssl-pkeyutl/
https://docs.openssl.org/3.5/man1/openssl-ts/
https://www.rfc-editor.org/rfc/rfc8439
'''


def audit(large_mib=96):
    '''Local synthetic regression; no production archive or real credentials.'''
    from cryptography.exceptions import InvalidTag
    require(type(large_mib) is int and 0<=large_mib<=4096,'Audit size must be between 0 and 4096 MiB')
    import cryptography
    tests=[]; skipped=[]; metrics={}; start=time.perf_counter()
    def ok(name,condition=True):
        require(condition,'Audit failed: '+name); tests.append(name)
    def reject(name,fn):
        try: fn()
        except (ValueError,OSError,InvalidTag,subprocess.SubprocessError,TypeError,KeyError,OverflowError): tests.append(name)
        else: raise AssertionError('Expected rejection: '+name)
    pw=b'synthetic-test-only-password-7821'; pw2=b'synthetic-rotated-password-6741'
    rng=random.Random(20261202)
    # Known-answer tests for the library primitives (not a validation of this envelope).
    ok('AES-256-GCM zero key/IV empty-message known answer',aead(ALG[0],bytes(32)).encrypt(bytes(12),b'',b'').hex()=='530f8afbc74536b9a963b4f1c4cb738b')
    rfc_key=bytes(range(0x80,0xa0)); rfc_nonce=bytes.fromhex('070000004041424344454647'); rfc_aad=bytes.fromhex('50515253c0c1c2c3c4c5c6c7')
    rfc_plain=b"Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the future, sunscreen would be it."
    rfc_cipher=bytes.fromhex('d31a8d34648e60db7b86afbc53ef7ec2a4aded51296e08fea9e2b5a736ee62d63dbea45e8ca9671282fafb69da92728b1a71de0a9e060b2905d6a5b67ecd3b3692ddbd7f2d778b8c9803aee328091b58fab324e4fad675945585808b4831d7bc3ff4def08e4b7a9de576d26586cec64b61161ae10b594f09e26a7e902ecbd0600691')
    ok('RFC 8439 section 2.8.2 encryption known answer',aead(ALG[1],rfc_key).encrypt(rfc_nonce,rfc_plain,rfc_aad)==rfc_cipher)
    ok('RFC 8439 section 2.8.2 decryption known answer',aead(ALG[1],rfc_key).decrypt(rfc_nonce,rfc_cipher,rfc_aad)==rfc_plain)
    with tempfile.TemporaryDirectory(prefix='husk-x-audit-') as td:
        d=Path(td); source=d/'synthetic.bin'; payload=rng.randbytes(2*CHUNK+37); source.write_bytes(payload); digest=sha(payload)
        for algorithm in ALG:
            for profile in ROOTS:
                out=d/(algorithm+profile); restored=d/(out.name+'.restored')
                result=seal(source,out,pw,algorithm,profile)
                ok('seal '+out.name,result['kernel_sha256']==digest)
                ok('check '+out.name,restore(out,password=pw,expected=digest)['authenticated'])
                restore(out,restored,pw,digest); ok('restore '+out.name,restored.read_bytes()==payload)
        vault=d/'aes256gcmscrypt-mobile'; raw=vault.read_bytes()
        with vault.open('rb') as f: header,meta=parse_header(f)
        second=d/'fresh'; seal(source,second,pw,profile='scrypt-mobile')
        with second.open('rb') as f: _,other=parse_header(f)
        ok('fresh archive salt/key/nonce context',meta['salt']!=other['salt'] and meta['id']!=other['id'] and raw!=second.read_bytes())
        reject('wrong password',lambda:restore(vault,password=pw2))
        reject('wrong kernel fingerprint',lambda:restore(vault,d/'wrongpin',pw,'0'*64)); ok('wrong pin publishes nothing',not (d/'wrongpin').exists())
        reject('existing destination',lambda:restore(vault,source,pw)); ok('source unchanged',source.read_bytes()==payload)
        for name,blob in [('truncated header',raw[:10]),('truncated final tag',raw[:-1]),('missing final record',raw[:-16]),('trailing byte',raw+b'X'),('middle bit flip',raw[:len(header)+100]+bytes([raw[len(header)+100]^1])+raw[len(header)+101:]),('final tag flip',raw[:-1]+bytes([raw[-1]^1])),('reordered records',header+raw[len(header)+CHUNK+16:len(header)+2*(CHUNK+16)]+raw[len(header):len(header)+CHUNK+16]+raw[len(header)+2*(CHUNK+16):])]:
            bad=d/('bad-'+name.replace(' ','-')); bad.write_bytes(blob); target=d/'bad-output'
            reject(name,lambda:restore(bad,target,pw)); ok(name+' no published output',not target.exists())
        for name,value in [('oversize',MAX_SIZE+1),('negative',-1),('boolean',True)]:
            m=dict(meta,size=value); body=canon(m); bad=d/('header-'+name); bad.write_bytes(MAGIC+struct.pack('>I',len(body))+body)
            reject('invalid size '+name,lambda:restore(bad,password=pw))
        m=dict(meta,algorithm='unknown'); body=canon(m); bad=d/'header-alg'; bad.write_bytes(MAGIC+struct.pack('>I',len(body))+body)
        reject('unknown algorithm',lambda:restore(bad,password=pw))
        body=canon(meta)[:-1]+b',"v":1}'; bad=d/'duplicate'; bad.write_bytes(MAGIC+struct.pack('>I',len(body))+body)
        reject('duplicate header key',lambda:restore(bad,password=pw))
        m=dict(meta,id='0'*32); body=canon(m); bad=d/'header-auth'; bad.write_bytes(MAGIC+struct.pack('>I',len(body))+body+raw[len(header):])
        reject('authenticated header alteration',lambda:restore(bad,password=pw))
        empty=d/'empty'; empty.touch(); ev=d/'empty-vault'; seal(empty,ev,pw,profile='scrypt-mobile'); ok('empty input mandatory final record',restore(ev,password=pw)['kernel_sha256']==sha(b''))
        exact_source=d/'exact-size'; exact_source.write_bytes(payload[:CHUNK]); ex=d/'exact-vault'; seal(exact_source,ex,pw,profile='scrypt-mobile'); ok('exact chunk size',restore(ex,password=pw)['bytes']==CHUNK)
        rot=d/'rotation'; rotate(vault,rot,pw,pw2,'scrypt-mobile',ALG[1]); ok('rotated vault',restore(rot,password=pw2)['kernel_sha256']==digest); reject('old password not valid on rotated vault',lambda:restore(rot,password=pw)); ok('old vault retained',vault.read_bytes()==raw)
        reject('rotation of tampered source',lambda:rotate(bad,d/'bad-rotation',pw,pw2,'scrypt-mobile')); ok('failed rotation no output',not (d/'bad-rotation').exists())
        legacy=d/'legacy'; salt=os.urandom(16); nonce=os.urandom(12); hdr=LEGACY+b'\x01'+salt+nonce
        legacy.write_bytes(hdr+aead(ALG[0],derive(pw,salt,'scrypt')).encrypt(nonce,payload,hdr)); dest=d/'legacy-out'; legacy_open(legacy,dest,pw,digest); ok('original Husk v1 compatibility',dest.read_bytes()==payload)
        # Check elementary finite field identities against independent polynomial division.
        def oracle_mul(a,b):
            result=0
            for i in range(8):
                if b&(1<<i): result^=a<<i
            for i in range(14,7,-1):
                if result&(1<<i): result^=0x11b<<(i-8)
            return result
        ok('all 65536 GF(256) products',all(gf_mul(a,b)==oracle_mul(a,b) for a in range(256) for b in range(256)))
        for t,n in [(2,3),(3,5),(4,6),(5,7)]:
            k=os.urandom(32); pts=split_key(k,t,n)
            for subset in itertools.combinations(pts,t): ok(f'Shamir {t}/{n} subset '+str(tuple(x for x,_ in subset)),interpolate(subset)==k)
        shares=d/'shares'; make_shares(vault,shares,3,5,pw); sp=sorted(shares.iterdir())
        for subset in itertools.combinations(sp,3): ok('authenticated share recovery '+str(tuple(p.name for p in subset)),restore(vault,recovery=subset)['kernel_sha256']==digest)
        other_shares=d/'other-shares'; make_shares(vault,other_shares,3,5,pw)
        reject('mixed independent share sets',lambda:restore(vault,recovery=[*sp[:2],other_shares/'secret-share-03.json']))
        reject('insufficient shares',lambda:restore(vault,recovery=sp[:2])); reject('duplicate share',lambda:restore(vault,recovery=[sp[0],sp[0],sp[1]])); reject('wrong archive shares',lambda:restore(rot,recovery=sp[:3]))
        altered=d/'altered-share'; obj=strict_json(sp[0].read_bytes()); obj['y']='00'*32; obj.pop('checksum'); obj['checksum']=sha(canon(obj)); altered.write_bytes(canon(obj))
        reject('forged share with recomputed checksum',lambda:restore(vault,recovery=[altered,*sp[1:3]])); reject('inconsistent extra share',lambda:restore(vault,recovery=[*sp[1:],altered]))
        shards=d/'shards'; info=shard(vault,shards); manifest_pin=info['manifest_sha256']
        for name in ('data-0.bin','data-1.bin','parity.bin'):
            p=shards/name; original=p.read_bytes(); p.unlink(); rebuilt=d/('repaired-'+name); repair(shards,rebuilt,manifest_pin); ok('missing shard '+name,rebuilt.read_bytes()==raw); p.write_bytes(original)
            p.write_bytes(bytes([original[0]^1])+original[1:]); repaired=d/('corrupt-'+name); repair(shards,repaired,manifest_pin); ok('corrupt shard '+name,repaired.read_bytes()==raw); p.write_bytes(original)
        reject('incorrect shard manifest pin',lambda:repair(shards,d/'invalid-repair','0'*64))
        (shards/'data-0.bin').unlink(); (shards/'data-1.bin').unlink(); reject('two shard losses',lambda:repair(shards,d/'double-loss',manifest_pin))
        uniform=d/'uniform'; grouped=d/'grouped'; uniform.write_bytes(bytes(range(256))*64); grouped.write_bytes(b''.join(bytes([i])*64 for i in range(256)))
        s1,s2=spectrum(uniform),spectrum(grouped)
        ok('uniform histogram entropy',abs(s1['entropy_bits_per_byte']-8)<1e-12)
        ok('Parseval identity',max(s1['parseval_error'],s2['parseval_error'])<1e-10)
        ok('histogram twins with different transitions',s1['spectral_energy']==s2['spectral_energy'] and abs(s1['transition_fraction']-s2['transition_fraction'])>0.9)
        metrics['harmonic_twins']={'entropy':s1['entropy_bits_per_byte'],'spectral_energy':s1['spectral_energy'],'ordered_transitions':s1['transition_fraction'],'grouped_transitions':s2['transition_fraction']}
        if shutil.which('openssl'):
            metrics['openssl']=ssl('version').decode().strip()
            for kind in ('ED25519','ML-DSA-65'):
                priv,pub,sig=(d/(kind+x) for x in ('.private','.public','.sig'))
                if kind=='ML-DSA-65' and b'ML-DSA-65' not in ssl('list','-signature-algorithms'):
                    skipped.append('ML-DSA-65 unavailable'); continue
                p=generate_keys(kind,priv,pub,pw); ok(kind+' encrypted private key',b'ENCRYPTED PRIVATE KEY' in priv.read_bytes()); sign(vault,priv,sig,pw)
                ok(kind+' signature',verify_signature(vault,pub,sig,p)['signature_verified'])
                reject(kind+' wrong source',lambda:verify_signature(second,pub,sig,p)); reject(kind+' wrong pin',lambda:verify_signature(vault,pub,sig,'0'*64))
                b=sig.read_bytes(); sig.write_bytes(bytes([b[0]^1])+b[1:]); reject(kind+' forged signature',lambda:verify_signature(vault,pub,sig,p))
            if b'ML-KEM-768' in ssl('list','-kem-algorithms'):
                priv,pub=d/'kem-private',d/'kem-public'; p=generate_keys('ML-KEM-768',priv,pub,pw); pq=d/'pq-vault'
                seal(source,pq,recipient=pub,public_pin=p,algorithm=ALG[1]); ok('ML-KEM-768 roundtrip',restore(pq,password=pw,private=priv)['kernel_sha256']==digest)
                reject('ML-KEM wrong public pin',lambda:seal(source,d/'bad-pq',recipient=pub,public_pin='0'*64))
                reject('ML-KEM wrong private password',lambda:restore(pq,password=pw2,private=priv))
                alt_priv,alt_pub=d/'alt-private',d/'alt-public'; generate_keys('ML-KEM-768',alt_priv,alt_pub,pw)
                reject('ML-KEM wrong recipient key',lambda:restore(pq,password=pw,private=alt_priv))
            else: skipped.append('ML-KEM-768 unavailable')
            # Local synthetic TSA fixture. No network or claim of real trusted time.
            ca,ca_key,ts_cert,ts_key,csr=(d/x for x in ('ca.pem','ca-key.pem','tsa.pem','tsa-key.pem','tsa.csr'))
            ssl('req','-x509','-newkey','rsa:2048','-nodes','-subj','/CN=Synthetic Test Root','-days','2','-keyout',ca_key,'-out',ca,'-addext','basicConstraints=critical,CA:TRUE')
            ssl('req','-new','-newkey','rsa:2048','-nodes','-subj','/CN=Synthetic Timestamp Test','-keyout',ts_key,'-out',csr)
            ext=d/'tsa.ext'; ext.write_text('basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature\nextendedKeyUsage=critical,timeStamping\n')
            ssl('x509','-req','-in',csr,'-CA',ca,'-CAkey',ca_key,'-CAcreateserial','-days','1','-extfile',ext,'-out',ts_cert)
            serial=d/'ts.serial'; serial.write_text('01\n'); cfg=d/'ts.cnf'; cfg.write_text(f'''[tsa]\ndefault_tsa = test\n[test]\nserial = {serial}\ncrypto_device = builtin\nsigner_cert = {ts_cert}\ncerts = {ca}\nsigner_key = {ts_key}\nsigner_digest = sha256\ndefault_policy = 1.2.3.4.1\nother_policies = 1.2.3.4.2\ness_cert_id_alg = sha256\ndigests = sha256\naccuracy = secs:1\nordering = yes\ntsa_name = yes\ness_cert_id_chain = no\n''')
            query,resp=d/'test.tsq',d/'test.tsr'; timestamp_request(vault,query); ssl('ts','-reply','-config',cfg,'-queryfile',query,'-out',resp)
            ok('synthetic RFC3161 timestamp',timestamp_verify(vault,resp,ca,hash_file(ca))['timestamp_verified'])
            reject('timestamp wrong source',lambda:timestamp_verify(second,resp,ca,hash_file(ca))); reject('timestamp wrong trust anchor pin',lambda:timestamp_verify(vault,resp,ca,'0'*64))
            wrong_ca,wrong_ca_key=d/'wrong-ca.pem',d/'wrong-ca-key.pem'
            ssl('req','-x509','-newkey','rsa:2048','-nodes','-subj','/CN=Unrelated Synthetic Root','-days','2','-keyout',wrong_ca_key,'-out',wrong_ca,'-addext','basicConstraints=critical,CA:TRUE')
            reject('timestamp unrelated trust anchor',lambda:timestamp_verify(vault,resp,wrong_ca,hash_file(wrong_ca)))
        else: skipped.append('OpenSSL optional features unavailable')
        if large_mib:
            large=d/'large-synthetic'; large_vault=d/'large-vault'; large_out=d/'large-restored'; h=hashlib.sha256()
            block=rng.randbytes(CHUNK)
            with large.open('wb') as f:
                for _ in range(large_mib): f.write(block); h.update(block)
            t=time.perf_counter(); seal(large,large_vault,pw,profile='scrypt-mobile'); t1=time.perf_counter(); restore(large_vault,large_out,pw,h.hexdigest()); t2=time.perf_counter()
            ok('large streaming roundtrip',hash_file(large_out)==h.hexdigest()); metrics['large_stream']={'MiB':large_mib,'seal_seconds':round(t1-t,3),'restore_seconds':round(t2-t1,3)}
        ok('original synthetic input unchanged',hash_file(source)==digest)
    try:
        import resource
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        metrics['peak_rss_MiB']=round(rss/(1024**2 if sys.platform=='darwin' else 1024),2)
    except ImportError: pass
    return {'version':VERSION,'python':sys.version.split()[0],'cryptography':cryptography.__version__,'passed':len(tests),'skipped':skipped,'seconds':round(time.perf_counter()-start,3),'metrics':metrics,'checks':tests,'scope':'Synthetic local regression, not a security audit'}


# Frozen, reproducible engineering evidence; this is not a signed audit report.
RECORDED_REPORT = '{\n  "version": "1.0-experimental",\n  "python": "3.13.5",\n  "cryptography": "46.0.4",\n  "passed": 152,\n  "skipped": [],\n  "seconds": 15.034,\n  "metrics": {\n    "harmonic_twins": {\n      "entropy": 8.0,\n      "spectral_energy": 1.0,\n      "ordered_transitions": 1.0,\n      "grouped_transitions": 0.015564914850759934\n    },\n    "openssl": "OpenSSL 3.5.5 27 Jan 2026 (Library: OpenSSL 3.5.5 27 Jan 2026)",\n    "large_stream": {\n      "MiB": 1024,\n      "seal_seconds": 2.759,\n      "restore_seconds": 1.641\n    },\n    "peak_rss_MiB": 251.28\n  },\n  "checks": [\n    "AES-256-GCM zero key/IV empty-message known answer",\n    "RFC 8439 section 2.8.2 encryption known answer",\n    "RFC 8439 section 2.8.2 decryption known answer",\n    "seal aes256gcmargon2id",\n    "check aes256gcmargon2id",\n    "restore aes256gcmargon2id",\n    "seal aes256gcmscrypt",\n    "check aes256gcmscrypt",\n    "restore aes256gcmscrypt",\n    "seal aes256gcmscrypt-mobile",\n    "check aes256gcmscrypt-mobile",\n    "restore aes256gcmscrypt-mobile",\n    "seal chacha20poly1305argon2id",\n    "check chacha20poly1305argon2id",\n    "restore chacha20poly1305argon2id",\n    "seal chacha20poly1305scrypt",\n    "check chacha20poly1305scrypt",\n    "restore chacha20poly1305scrypt",\n    "seal chacha20poly1305scrypt-mobile",\n    "check chacha20poly1305scrypt-mobile",\n    "restore chacha20poly1305scrypt-mobile",\n    "fresh archive salt/key/nonce context",\n    "wrong password",\n    "wrong kernel fingerprint",\n    "wrong pin publishes nothing",\n    "existing destination",\n    "source unchanged",\n    "truncated header",\n    "truncated header no published output",\n    "truncated final tag",\n    "truncated final tag no published output",\n    "missing final record",\n    "missing final record no published output",\n    "trailing byte",\n    "trailing byte no published output",\n    "middle bit flip",\n    "middle bit flip no published output",\n    "final tag flip",\n    "final tag flip no published output",\n    "reordered records",\n    "reordered records no published output",\n    "invalid size oversize",\n    "invalid size negative",\n    "invalid size boolean",\n    "unknown algorithm",\n    "duplicate header key",\n    "authenticated header alteration",\n    "empty input mandatory final record",\n    "exact chunk size",\n    "rotated vault",\n    "old password not valid on rotated vault",\n    "old vault retained",\n    "rotation of tampered source",\n    "failed rotation no output",\n    "original Husk v1 compatibility",\n    "all 65536 GF(256) products",\n    "Shamir 2/3 subset (1, 2)",\n    "Shamir 2/3 subset (1, 3)",\n    "Shamir 2/3 subset (2, 3)",\n    "Shamir 3/5 subset (1, 2, 3)",\n    "Shamir 3/5 subset (1, 2, 4)",\n    "Shamir 3/5 subset (1, 2, 5)",\n    "Shamir 3/5 subset (1, 3, 4)",\n    "Shamir 3/5 subset (1, 3, 5)",\n    "Shamir 3/5 subset (1, 4, 5)",\n    "Shamir 3/5 subset (2, 3, 4)",\n    "Shamir 3/5 subset (2, 3, 5)",\n    "Shamir 3/5 subset (2, 4, 5)",\n    "Shamir 3/5 subset (3, 4, 5)",\n    "Shamir 4/6 subset (1, 2, 3, 4)",\n    "Shamir 4/6 subset (1, 2, 3, 5)",\n    "Shamir 4/6 subset (1, 2, 3, 6)",\n    "Shamir 4/6 subset (1, 2, 4, 5)",\n    "Shamir 4/6 subset (1, 2, 4, 6)",\n    "Shamir 4/6 subset (1, 2, 5, 6)",\n    "Shamir 4/6 subset (1, 3, 4, 5)",\n    "Shamir 4/6 subset (1, 3, 4, 6)",\n    "Shamir 4/6 subset (1, 3, 5, 6)",\n    "Shamir 4/6 subset (1, 4, 5, 6)",\n    "Shamir 4/6 subset (2, 3, 4, 5)",\n    "Shamir 4/6 subset (2, 3, 4, 6)",\n    "Shamir 4/6 subset (2, 3, 5, 6)",\n    "Shamir 4/6 subset (2, 4, 5, 6)",\n    "Shamir 4/6 subset (3, 4, 5, 6)",\n    "Shamir 5/7 subset (1, 2, 3, 4, 5)",\n    "Shamir 5/7 subset (1, 2, 3, 4, 6)",\n    "Shamir 5/7 subset (1, 2, 3, 4, 7)",\n    "Shamir 5/7 subset (1, 2, 3, 5, 6)",\n    "Shamir 5/7 subset (1, 2, 3, 5, 7)",\n    "Shamir 5/7 subset (1, 2, 3, 6, 7)",\n    "Shamir 5/7 subset (1, 2, 4, 5, 6)",\n    "Shamir 5/7 subset (1, 2, 4, 5, 7)",\n    "Shamir 5/7 subset (1, 2, 4, 6, 7)",\n    "Shamir 5/7 subset (1, 2, 5, 6, 7)",\n    "Shamir 5/7 subset (1, 3, 4, 5, 6)",\n    "Shamir 5/7 subset (1, 3, 4, 5, 7)",\n    "Shamir 5/7 subset (1, 3, 4, 6, 7)",\n    "Shamir 5/7 subset (1, 3, 5, 6, 7)",\n    "Shamir 5/7 subset (1, 4, 5, 6, 7)",\n    "Shamir 5/7 subset (2, 3, 4, 5, 6)",\n    "Shamir 5/7 subset (2, 3, 4, 5, 7)",\n    "Shamir 5/7 subset (2, 3, 4, 6, 7)",\n    "Shamir 5/7 subset (2, 3, 5, 6, 7)",\n    "Shamir 5/7 subset (2, 4, 5, 6, 7)",\n    "Shamir 5/7 subset (3, 4, 5, 6, 7)",\n    "authenticated share recovery (\'secret-share-01.json\', \'secret-share-02.json\', \'secret-share-03.json\')",\n    "authenticated share recovery (\'secret-share-01.json\', \'secret-share-02.json\', \'secret-share-04.json\')",\n    "authenticated share recovery (\'secret-share-01.json\', \'secret-share-02.json\', \'secret-share-05.json\')",\n    "authenticated share recovery (\'secret-share-01.json\', \'secret-share-03.json\', \'secret-share-04.json\')",\n    "authenticated share recovery (\'secret-share-01.json\', \'secret-share-03.json\', \'secret-share-05.json\')",\n    "authenticated share recovery (\'secret-share-01.json\', \'secret-share-04.json\', \'secret-share-05.json\')",\n    "authenticated share recovery (\'secret-share-02.json\', \'secret-share-03.json\', \'secret-share-04.json\')",\n    "authenticated share recovery (\'secret-share-02.json\', \'secret-share-03.json\', \'secret-share-05.json\')",\n    "authenticated share recovery (\'secret-share-02.json\', \'secret-share-04.json\', \'secret-share-05.json\')",\n    "authenticated share recovery (\'secret-share-03.json\', \'secret-share-04.json\', \'secret-share-05.json\')",\n    "mixed independent share sets",\n    "insufficient shares",\n    "duplicate share",\n    "wrong archive shares",\n    "forged share with recomputed checksum",\n    "inconsistent extra share",\n    "missing shard data-0.bin",\n    "corrupt shard data-0.bin",\n    "missing shard data-1.bin",\n    "corrupt shard data-1.bin",\n    "missing shard parity.bin",\n    "corrupt shard parity.bin",\n    "incorrect shard manifest pin",\n    "two shard losses",\n    "uniform histogram entropy",\n    "Parseval identity",\n    "histogram twins with different transitions",\n    "ED25519 encrypted private key",\n    "ED25519 signature",\n    "ED25519 wrong source",\n    "ED25519 wrong pin",\n    "ED25519 forged signature",\n    "ML-DSA-65 encrypted private key",\n    "ML-DSA-65 signature",\n    "ML-DSA-65 wrong source",\n    "ML-DSA-65 wrong pin",\n    "ML-DSA-65 forged signature",\n    "ML-KEM-768 roundtrip",\n    "ML-KEM wrong public pin",\n    "ML-KEM wrong private password",\n    "ML-KEM wrong recipient key",\n    "synthetic RFC3161 timestamp",\n    "timestamp wrong source",\n    "timestamp wrong trust anchor pin",\n    "timestamp unrelated trust anchor",\n    "large streaming roundtrip",\n    "original synthetic input unchanged"\n  ],\n  "scope": "Synthetic local regression, not a security audit",\n  "record_note": "Recorded local 1 GiB synthetic run, not a new audit. Runtime and peak RSS are host-dependent. All fixtures temporary. No original archive was processed."\n}'

RESONANCE_REPORT='{\n  "note": "Recorded fresh local tests, not a new execution. All inputs public or synthetic. The historical 1 GiB test is available separately via report; this revision reran 96 MiB.",\n  "source_pdf_sha256": "a6367d88acfb6d87fccc53876bce622a8a9ee49b0118e8ba48d1a981dad11ee3",\n  "cross_version_roundtrips_passed": 2,\n  "unchanged_original_function_bodies": 50,\n  "records": {\n    "lab_run.json": {\n      "version": "1.1-resonance-experimental",\n      "seed": 20261202,\n      "numpy": "2.3.5",\n      "passed": 61,\n      "checks": [\n        "A.1/A.2 historical roundtrip False 0",\n        "A.1/A.2 reference equality False 0",\n        "A.1/A.2 historical roundtrip False 1",\n        "A.1/A.2 reference equality False 1",\n        "A.1/A.2 historical roundtrip False 31",\n        "A.1/A.2 reference equality False 31",\n        "A.1/A.2 historical roundtrip False 32",\n        "A.1/A.2 reference equality False 32",\n        "A.1/A.2 historical roundtrip False 33",\n        "A.1/A.2 reference equality False 33",\n        "A.1/A.2 historical roundtrip False 64",\n        "A.1/A.2 reference equality False 64",\n        "A.1/A.2 historical roundtrip False 257",\n        "A.1/A.2 reference equality False 257",\n        "A.1/A.2 historical roundtrip False 4096",\n        "A.1/A.2 reference equality False 4096",\n        "A.1/A.2 historical roundtrip True 0",\n        "A.1/A.2 reference equality True 0",\n        "A.1/A.2 historical roundtrip True 1",\n        "A.1/A.2 reference equality True 1",\n        "A.1/A.2 historical roundtrip True 31",\n        "A.1/A.2 reference equality True 31",\n        "A.1/A.2 historical roundtrip True 32",\n        "A.1/A.2 reference equality True 32",\n        "A.1/A.2 historical roundtrip True 33",\n        "A.1/A.2 reference equality True 33",\n        "A.1/A.2 historical roundtrip True 64",\n        "A.1/A.2 reference equality True 64",\n        "A.1/A.2 historical roundtrip True 257",\n        "A.1/A.2 reference equality True 257",\n        "A.1/A.2 historical roundtrip True 4096",\n        "A.1/A.2 reference equality True 4096",\n        "invalid empty historical ciphertext rejected",\n        "A.3 layered reconstruction",\n        "A.3 layered reconstruction",\n        "A.3 layered reconstruction",\n        "A.3 layered reconstruction",\n        "A.3 repeated 32 byte pattern (historical limitation)",\n        "A.1 reused public fixture mask (historical limitation)",\n        "first prime gaps",\n        "known sinusoidal frequency",\n        "known sinusoidal energy",\n        "original_prime_list FFT Parseval",\n        "original_prime_list Haar energy identity",\n        "true_prime_gaps FFT Parseval",\n        "true_prime_gaps Haar energy identity",\n        "shuffled_prime_gaps FFT Parseval",\n        "shuffled_prime_gaps Haar energy identity",\n        "phase_signal FFT Parseval",\n        "phase_signal Haar energy identity",\n        "ordered_bytes FFT Parseval",\n        "ordered_bytes Haar energy identity",\n        "grouped_bytes FFT Parseval",\n        "grouped_bytes Haar energy identity",\n        "odd_length_control FFT Parseval",\n        "odd_length_control Haar energy identity",\n        "prime-gap multiset conserved under shuffle",\n        "prime-gap spectral ordering difference",\n        "byte histogram twins",\n        "positional spectrum distinguishes histogram twins",\n        "historical quantization is many-to-one"\n      ],\n      "seconds": 0.031,\n      "scope": "Historical experimental reproduction on synthetic/public inputs only; NOT security validation",\n      "prime_gap_first_ten": [\n        1,\n        2,\n        2,\n        4,\n        2,\n        4,\n        2,\n        4,\n        6,\n        2\n      ],\n      "prime_gap_count": 1024,\n      "quantization": {\n        "public_inputs": 4096,\n        "distinct_byte_codes": 256,\n        "clipped_low": 1015,\n        "clipped_high": 1025\n      },\n      "waveform_metrics": {\n        "original_prime_list": {\n          "length": 10,\n          "centered_energy": 12.4103550355268,\n          "fft_energy": 12.410355035526797,\n          "fft_parseval_error": 3.552713678800501e-15,\n          "dominant_non_dc_bin": 4,\n          "dominant_power_fraction": 0.25384853588957074,\n          "haar_detail_energies": [\n            8.596288559721048,\n            0.34399156281654986,\n            0.0026584647871966635,\n            2.39898654426581\n          ],\n          "haar_energy_error": 3.552713678800501e-15,\n          "lag1_centered_product": -0.7243028115175125\n        },\n        "true_prime_gaps": {\n          "length": 1024,\n          "centered_energy": 911.7796776884938,\n          "fft_energy": 911.779677688494,\n          "fft_parseval_error": 1.1368683772161603e-13,\n          "dominant_non_dc_bin": 512,\n          "dominant_power_fraction": 0.011566163865655042,\n          "haar_detail_energies": [\n            662.6246246667569,\n            154.84689063668657,\n            63.69578691835645,\n            18.487826003306314,\n            6.670306641466781,\n            3.6413559625032788,\n            1.467405453995227,\n            0.2990647886804392,\n            0.01398404717409093,\n            0.032432569567663855\n          ],\n          "haar_energy_error": 3.410605131648481e-13,\n          "lag1_centered_product": -0.40146563662426843\n        },\n        "shuffled_prime_gaps": {\n          "length": 1024,\n          "centered_energy": 911.7796776884938,\n          "fft_energy": 911.779677688494,\n          "fft_parseval_error": 1.1368683772161603e-13,\n          "dominant_non_dc_bin": 178,\n          "dominant_power_fraction": 0.008729019359332136,\n          "haar_detail_energies": [\n            493.93222059074986,\n            228.68333756182176,\n            93.23468712291076,\n            39.747506873512194,\n            23.049553868225225,\n            14.158216422307257,\n            5.719211060738174,\n            11.836219873126286,\n            1.0911350017789623,\n            0.3275893133230466\n          ],\n          "haar_energy_error": 5.684341886080801e-13,\n          "lag1_centered_product": -0.03409682397943389\n        },\n        "phase_signal": {\n          "length": 1024,\n          "centered_energy": 296.9599999999999,\n          "fft_energy": 296.96,\n          "fft_parseval_error": 5.684341886080802e-14,\n          "dominant_non_dc_bin": 7,\n          "dominant_power_fraction": 0.42241379310344834,\n          "haar_detail_energies": [\n            0.2720865203384968,\n            1.083680081391909,\n            4.261107625478481,\n            15.930912960916642,\n            49.44801812239114,\n            97.17229777056025,\n            123.22167910531908,\n            0.12604372320926815,\n            0.9733004164420865,\n            4.4708736739523625\n          ],\n          "haar_energy_error": 2.2737367544323206e-13,\n          "lag1_centered_product": 0.2895306650079253\n        },\n        "ordered_bytes": {\n          "length": 16384,\n          "centered_energy": 89477120.0,\n          "fft_energy": 89477120.0,\n          "fft_parseval_error": 0.0,\n          "dominant_non_dc_bin": 64,\n          "dominant_power_fraction": 0.30398344859499654,\n          "haar_detail_energies": [\n            4095.9999999999995,\n            16383.999999999978,\n            65535.99999999994,\n            262144.0000000001,\n            1048575.9999999981,\n            4194303.9999999925,\n            16777215.99999998,\n            67108863.999999955,\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            0.0\n          ],\n          "haar_energy_error": 5.960464477539062e-07,\n          "lag1_centered_product": 5335.0678294573645\n        },\n        "grouped_bytes": {\n          "length": 16384,\n          "centered_energy": 89477120.0,\n          "fft_energy": 89477120.00000003,\n          "fft_parseval_error": 2.9802322387695312e-08,\n          "dominant_non_dc_bin": 1,\n          "dominant_power_fraction": 0.3039681928388399,\n          "haar_detail_energies": [\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            4095.9999999999864,\n            16383.999999999924,\n            65535.99999999982,\n            262144.0000000002,\n            1048575.9999999985,\n            4194303.999999992,\n            16777215.999999957,\n            67108863.999999896\n          ],\n          "haar_energy_error": 5.960464477539062e-07,\n          "lag1_centered_product": 5460.583302813892\n        },\n        "odd_length_control": {\n          "length": 5,\n          "centered_energy": 29.200000000000006,\n          "fft_energy": 29.199999999999996,\n          "fft_parseval_error": 1.0658141036401503e-14,\n          "dominant_non_dc_bin": 2,\n          "dominant_power_fraction": 0.303604369323625,\n          "haar_detail_energies": [\n            14.499999999999998,\n            6.25,\n            21.12499999999999\n          ],\n          "haar_energy_error": 2.842170943040401e-14,\n          "lag1_centered_product": -3.7400000000000007\n        }\n      },\n      "historical_corrections": [\n        "A.1/A.2 demo class-name typo corrected by functional interface",\n        "Strict padding validation added",\n        "A.3 offset initialized even without hidden layers; explicit byte lengths and strict hexadecimal decoding",\n        "Original raw NumPy dtype-dependent representation retained in A.3"\n      ],\n      "warning": "No historical cipher is wired into production envelope operations. Never use these historical routines for private data."\n    },\n    "lab_holdout.json": {\n      "version": "1.1-resonance-experimental",\n      "seed": 20261203,\n      "numpy": "2.3.5",\n      "passed": 61,\n      "checks": [\n        "A.1/A.2 historical roundtrip False 0",\n        "A.1/A.2 reference equality False 0",\n        "A.1/A.2 historical roundtrip False 1",\n        "A.1/A.2 reference equality False 1",\n        "A.1/A.2 historical roundtrip False 31",\n        "A.1/A.2 reference equality False 31",\n        "A.1/A.2 historical roundtrip False 32",\n        "A.1/A.2 reference equality False 32",\n        "A.1/A.2 historical roundtrip False 33",\n        "A.1/A.2 reference equality False 33",\n        "A.1/A.2 historical roundtrip False 64",\n        "A.1/A.2 reference equality False 64",\n        "A.1/A.2 historical roundtrip False 257",\n        "A.1/A.2 reference equality False 257",\n        "A.1/A.2 historical roundtrip False 4096",\n        "A.1/A.2 reference equality False 4096",\n        "A.1/A.2 historical roundtrip True 0",\n        "A.1/A.2 reference equality True 0",\n        "A.1/A.2 historical roundtrip True 1",\n        "A.1/A.2 reference equality True 1",\n        "A.1/A.2 historical roundtrip True 31",\n        "A.1/A.2 reference equality True 31",\n        "A.1/A.2 historical roundtrip True 32",\n        "A.1/A.2 reference equality True 32",\n        "A.1/A.2 historical roundtrip True 33",\n        "A.1/A.2 reference equality True 33",\n        "A.1/A.2 historical roundtrip True 64",\n        "A.1/A.2 reference equality True 64",\n        "A.1/A.2 historical roundtrip True 257",\n        "A.1/A.2 reference equality True 257",\n        "A.1/A.2 historical roundtrip True 4096",\n        "A.1/A.2 reference equality True 4096",\n        "invalid empty historical ciphertext rejected",\n        "A.3 layered reconstruction",\n        "A.3 layered reconstruction",\n        "A.3 layered reconstruction",\n        "A.3 layered reconstruction",\n        "A.3 repeated 32 byte pattern (historical limitation)",\n        "A.1 reused public fixture mask (historical limitation)",\n        "first prime gaps",\n        "known sinusoidal frequency",\n        "known sinusoidal energy",\n        "original_prime_list FFT Parseval",\n        "original_prime_list Haar energy identity",\n        "true_prime_gaps FFT Parseval",\n        "true_prime_gaps Haar energy identity",\n        "shuffled_prime_gaps FFT Parseval",\n        "shuffled_prime_gaps Haar energy identity",\n        "phase_signal FFT Parseval",\n        "phase_signal Haar energy identity",\n        "ordered_bytes FFT Parseval",\n        "ordered_bytes Haar energy identity",\n        "grouped_bytes FFT Parseval",\n        "grouped_bytes Haar energy identity",\n        "odd_length_control FFT Parseval",\n        "odd_length_control Haar energy identity",\n        "prime-gap multiset conserved under shuffle",\n        "prime-gap spectral ordering difference",\n        "byte histogram twins",\n        "positional spectrum distinguishes histogram twins",\n        "historical quantization is many-to-one"\n      ],\n      "seconds": 0.029,\n      "scope": "Historical experimental reproduction on synthetic/public inputs only; NOT security validation",\n      "prime_gap_first_ten": [\n        1,\n        2,\n        2,\n        4,\n        2,\n        4,\n        2,\n        4,\n        6,\n        2\n      ],\n      "prime_gap_count": 1024,\n      "quantization": {\n        "public_inputs": 4096,\n        "distinct_byte_codes": 256,\n        "clipped_low": 1015,\n        "clipped_high": 1025\n      },\n      "waveform_metrics": {\n        "original_prime_list": {\n          "length": 10,\n          "centered_energy": 12.4103550355268,\n          "fft_energy": 12.410355035526797,\n          "fft_parseval_error": 3.552713678800501e-15,\n          "dominant_non_dc_bin": 4,\n          "dominant_power_fraction": 0.25384853588957074,\n          "haar_detail_energies": [\n            8.596288559721048,\n            0.34399156281654986,\n            0.0026584647871966635,\n            2.39898654426581\n          ],\n          "haar_energy_error": 3.552713678800501e-15,\n          "lag1_centered_product": -0.7243028115175125\n        },\n        "true_prime_gaps": {\n          "length": 1024,\n          "centered_energy": 911.7796776884938,\n          "fft_energy": 911.779677688494,\n          "fft_parseval_error": 1.1368683772161603e-13,\n          "dominant_non_dc_bin": 512,\n          "dominant_power_fraction": 0.011566163865655042,\n          "haar_detail_energies": [\n            662.6246246667569,\n            154.84689063668657,\n            63.69578691835645,\n            18.487826003306314,\n            6.670306641466781,\n            3.6413559625032788,\n            1.467405453995227,\n            0.2990647886804392,\n            0.01398404717409093,\n            0.032432569567663855\n          ],\n          "haar_energy_error": 3.410605131648481e-13,\n          "lag1_centered_product": -0.40146563662426843\n        },\n        "shuffled_prime_gaps": {\n          "length": 1024,\n          "centered_energy": 911.7796776884938,\n          "fft_energy": 911.779677688494,\n          "fft_parseval_error": 1.1368683772161603e-13,\n          "dominant_non_dc_bin": 240,\n          "dominant_power_fraction": 0.0063856652776950445,\n          "haar_detail_energies": [\n            481.6469579387587,\n            206.94308252337896,\n            122.42458835539105,\n            50.62378201123026,\n            28.427789465338712,\n            14.458759619197734,\n            2.3373057487780393,\n            3.349615671626674,\n            1.1705674791244838,\n            0.39722887566890674\n          ],\n          "haar_energy_error": 5.684341886080801e-13,\n          "lag1_centered_product": -0.0032386107847167393\n        },\n        "phase_signal": {\n          "length": 1024,\n          "centered_energy": 296.9599999999999,\n          "fft_energy": 296.96,\n          "fft_parseval_error": 5.684341886080802e-14,\n          "dominant_non_dc_bin": 7,\n          "dominant_power_fraction": 0.42241379310344834,\n          "haar_detail_energies": [\n            0.2720865203384968,\n            1.083680081391909,\n            4.261107625478481,\n            15.930912960916642,\n            49.44801812239114,\n            97.17229777056025,\n            123.22167910531908,\n            0.12604372320926815,\n            0.9733004164420865,\n            4.4708736739523625\n          ],\n          "haar_energy_error": 2.2737367544323206e-13,\n          "lag1_centered_product": 0.2895306650079253\n        },\n        "ordered_bytes": {\n          "length": 16384,\n          "centered_energy": 89477120.0,\n          "fft_energy": 89477120.0,\n          "fft_parseval_error": 0.0,\n          "dominant_non_dc_bin": 64,\n          "dominant_power_fraction": 0.30398344859499654,\n          "haar_detail_energies": [\n            4095.9999999999995,\n            16383.999999999978,\n            65535.99999999994,\n            262144.0000000001,\n            1048575.9999999981,\n            4194303.9999999925,\n            16777215.99999998,\n            67108863.999999955,\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            0.0\n          ],\n          "haar_energy_error": 5.960464477539062e-07,\n          "lag1_centered_product": 5335.0678294573645\n        },\n        "grouped_bytes": {\n          "length": 16384,\n          "centered_energy": 89477120.0,\n          "fft_energy": 89477120.00000003,\n          "fft_parseval_error": 2.9802322387695312e-08,\n          "dominant_non_dc_bin": 1,\n          "dominant_power_fraction": 0.3039681928388399,\n          "haar_detail_energies": [\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            0.0,\n            4095.9999999999864,\n            16383.999999999924,\n            65535.99999999982,\n            262144.0000000002,\n            1048575.9999999985,\n            4194303.999999992,\n            16777215.999999957,\n            67108863.999999896\n          ],\n          "haar_energy_error": 5.960464477539062e-07,\n          "lag1_centered_product": 5460.583302813892\n        },\n        "odd_length_control": {\n          "length": 5,\n          "centered_energy": 29.200000000000006,\n          "fft_energy": 29.199999999999996,\n          "fft_parseval_error": 1.0658141036401503e-14,\n          "dominant_non_dc_bin": 2,\n          "dominant_power_fraction": 0.303604369323625,\n          "haar_detail_energies": [\n            14.499999999999998,\n            6.25,\n            21.12499999999999\n          ],\n          "haar_energy_error": 2.842170943040401e-14,\n          "lag1_centered_product": -3.7400000000000007\n        }\n      },\n      "historical_corrections": [\n        "A.1/A.2 demo class-name typo corrected by functional interface",\n        "Strict padding validation added",\n        "A.3 offset initialized even without hidden layers; explicit byte lengths and strict hexadecimal decoding",\n        "Original raw NumPy dtype-dependent representation retained in A.3"\n      ],\n      "warning": "No historical cipher is wired into production envelope operations. Never use these historical routines for private data."\n    },\n    "audit_resonance.json": {\n      "version": "1.1-resonance-experimental",\n      "python": "3.13.5",\n      "cryptography": "46.0.4",\n      "passed": 152,\n      "skipped": [],\n      "seconds": 8.563,\n      "metrics": {\n        "harmonic_twins": {\n          "entropy": 8.0,\n          "spectral_energy": 1.0,\n          "ordered_transitions": 1.0,\n          "grouped_transitions": 0.015564914850759934\n        },\n        "openssl": "OpenSSL 3.5.5 27 Jan 2026 (Library: OpenSSL 3.5.5 27 Jan 2026)",\n        "large_stream": {\n          "MiB": 96,\n          "seal_seconds": 0.38,\n          "restore_seconds": 0.225\n        },\n        "peak_rss_MiB": 252.05\n      },\n      "checks": [\n        "AES-256-GCM zero key/IV empty-message known answer",\n        "RFC 8439 section 2.8.2 encryption known answer",\n        "RFC 8439 section 2.8.2 decryption known answer",\n        "seal aes256gcmargon2id",\n        "check aes256gcmargon2id",\n        "restore aes256gcmargon2id",\n        "seal aes256gcmscrypt",\n        "check aes256gcmscrypt",\n        "restore aes256gcmscrypt",\n        "seal aes256gcmscrypt-mobile",\n        "check aes256gcmscrypt-mobile",\n        "restore aes256gcmscrypt-mobile",\n        "seal chacha20poly1305argon2id",\n        "check chacha20poly1305argon2id",\n        "restore chacha20poly1305argon2id",\n        "seal chacha20poly1305scrypt",\n        "check chacha20poly1305scrypt",\n        "restore chacha20poly1305scrypt",\n        "seal chacha20poly1305scrypt-mobile",\n        "check chacha20poly1305scrypt-mobile",\n        "restore chacha20poly1305scrypt-mobile",\n        "fresh archive salt/key/nonce context",\n        "wrong password",\n        "wrong kernel fingerprint",\n        "wrong pin publishes nothing",\n        "existing destination",\n        "source unchanged",\n        "truncated header",\n        "truncated header no published output",\n        "truncated final tag",\n        "truncated final tag no published output",\n        "missing final record",\n        "missing final record no published output",\n        "trailing byte",\n        "trailing byte no published output",\n        "middle bit flip",\n        "middle bit flip no published output",\n        "final tag flip",\n        "final tag flip no published output",\n        "reordered records",\n        "reordered records no published output",\n        "invalid size oversize",\n        "invalid size negative",\n        "invalid size boolean",\n        "unknown algorithm",\n        "duplicate header key",\n        "authenticated header alteration",\n        "empty input mandatory final record",\n        "exact chunk size",\n        "rotated vault",\n        "old password not valid on rotated vault",\n        "old vault retained",\n        "rotation of tampered source",\n        "failed rotation no output",\n        "original Husk v1 compatibility",\n        "all 65536 GF(256) products",\n        "Shamir 2/3 subset (1, 2)",\n        "Shamir 2/3 subset (1, 3)",\n        "Shamir 2/3 subset (2, 3)",\n        "Shamir 3/5 subset (1, 2, 3)",\n        "Shamir 3/5 subset (1, 2, 4)",\n        "Shamir 3/5 subset (1, 2, 5)",\n        "Shamir 3/5 subset (1, 3, 4)",\n        "Shamir 3/5 subset (1, 3, 5)",\n        "Shamir 3/5 subset (1, 4, 5)",\n        "Shamir 3/5 subset (2, 3, 4)",\n        "Shamir 3/5 subset (2, 3, 5)",\n        "Shamir 3/5 subset (2, 4, 5)",\n        "Shamir 3/5 subset (3, 4, 5)",\n        "Shamir 4/6 subset (1, 2, 3, 4)",\n        "Shamir 4/6 subset (1, 2, 3, 5)",\n        "Shamir 4/6 subset (1, 2, 3, 6)",\n        "Shamir 4/6 subset (1, 2, 4, 5)",\n        "Shamir 4/6 subset (1, 2, 4, 6)",\n        "Shamir 4/6 subset (1, 2, 5, 6)",\n        "Shamir 4/6 subset (1, 3, 4, 5)",\n        "Shamir 4/6 subset (1, 3, 4, 6)",\n        "Shamir 4/6 subset (1, 3, 5, 6)",\n        "Shamir 4/6 subset (1, 4, 5, 6)",\n        "Shamir 4/6 subset (2, 3, 4, 5)",\n        "Shamir 4/6 subset (2, 3, 4, 6)",\n        "Shamir 4/6 subset (2, 3, 5, 6)",\n        "Shamir 4/6 subset (2, 4, 5, 6)",\n        "Shamir 4/6 subset (3, 4, 5, 6)",\n        "Shamir 5/7 subset (1, 2, 3, 4, 5)",\n        "Shamir 5/7 subset (1, 2, 3, 4, 6)",\n        "Shamir 5/7 subset (1, 2, 3, 4, 7)",\n        "Shamir 5/7 subset (1, 2, 3, 5, 6)",\n        "Shamir 5/7 subset (1, 2, 3, 5, 7)",\n        "Shamir 5/7 subset (1, 2, 3, 6, 7)",\n        "Shamir 5/7 subset (1, 2, 4, 5, 6)",\n        "Shamir 5/7 subset (1, 2, 4, 5, 7)",\n        "Shamir 5/7 subset (1, 2, 4, 6, 7)",\n        "Shamir 5/7 subset (1, 2, 5, 6, 7)",\n        "Shamir 5/7 subset (1, 3, 4, 5, 6)",\n        "Shamir 5/7 subset (1, 3, 4, 5, 7)",\n        "Shamir 5/7 subset (1, 3, 4, 6, 7)",\n        "Shamir 5/7 subset (1, 3, 5, 6, 7)",\n        "Shamir 5/7 subset (1, 4, 5, 6, 7)",\n        "Shamir 5/7 subset (2, 3, 4, 5, 6)",\n        "Shamir 5/7 subset (2, 3, 4, 5, 7)",\n        "Shamir 5/7 subset (2, 3, 4, 6, 7)",\n        "Shamir 5/7 subset (2, 3, 5, 6, 7)",\n        "Shamir 5/7 subset (2, 4, 5, 6, 7)",\n        "Shamir 5/7 subset (3, 4, 5, 6, 7)",\n        "authenticated share recovery (\'secret-share-01.json\', \'secret-share-02.json\', \'secret-share-03.json\')",\n        "authenticated share recovery (\'secret-share-01.json\', \'secret-share-02.json\', \'secret-share-04.json\')",\n        "authenticated share recovery (\'secret-share-01.json\', \'secret-share-02.json\', \'secret-share-05.json\')",\n        "authenticated share recovery (\'secret-share-01.json\', \'secret-share-03.json\', \'secret-share-04.json\')",\n        "authenticated share recovery (\'secret-share-01.json\', \'secret-share-03.json\', \'secret-share-05.json\')",\n        "authenticated share recovery (\'secret-share-01.json\', \'secret-share-04.json\', \'secret-share-05.json\')",\n        "authenticated share recovery (\'secret-share-02.json\', \'secret-share-03.json\', \'secret-share-04.json\')",\n        "authenticated share recovery (\'secret-share-02.json\', \'secret-share-03.json\', \'secret-share-05.json\')",\n        "authenticated share recovery (\'secret-share-02.json\', \'secret-share-04.json\', \'secret-share-05.json\')",\n        "authenticated share recovery (\'secret-share-03.json\', \'secret-share-04.json\', \'secret-share-05.json\')",\n        "mixed independent share sets",\n        "insufficient shares",\n        "duplicate share",\n        "wrong archive shares",\n        "forged share with recomputed checksum",\n        "inconsistent extra share",\n        "missing shard data-0.bin",\n        "corrupt shard data-0.bin",\n        "missing shard data-1.bin",\n        "corrupt shard data-1.bin",\n        "missing shard parity.bin",\n        "corrupt shard parity.bin",\n        "incorrect shard manifest pin",\n        "two shard losses",\n        "uniform histogram entropy",\n        "Parseval identity",\n        "histogram twins with different transitions",\n        "ED25519 encrypted private key",\n        "ED25519 signature",\n        "ED25519 wrong source",\n        "ED25519 wrong pin",\n        "ED25519 forged signature",\n        "ML-DSA-65 encrypted private key",\n        "ML-DSA-65 signature",\n        "ML-DSA-65 wrong source",\n        "ML-DSA-65 wrong pin",\n        "ML-DSA-65 forged signature",\n        "ML-KEM-768 roundtrip",\n        "ML-KEM wrong public pin",\n        "ML-KEM wrong private password",\n        "ML-KEM wrong recipient key",\n        "synthetic RFC3161 timestamp",\n        "timestamp wrong source",\n        "timestamp wrong trust anchor pin",\n        "timestamp unrelated trust anchor",\n        "large streaming roundtrip",\n        "original synthetic input unchanged"\n      ],\n      "scope": "Synthetic local regression, not a security audit",\n      "harmonic_lab": {\n        "version": "1.1-resonance-experimental",\n        "seed": 20261202,\n        "numpy": "2.3.5",\n        "passed": 61,\n        "checks": [\n          "A.1/A.2 historical roundtrip False 0",\n          "A.1/A.2 reference equality False 0",\n          "A.1/A.2 historical roundtrip False 1",\n          "A.1/A.2 reference equality False 1",\n          "A.1/A.2 historical roundtrip False 31",\n          "A.1/A.2 reference equality False 31",\n          "A.1/A.2 historical roundtrip False 32",\n          "A.1/A.2 reference equality False 32",\n          "A.1/A.2 historical roundtrip False 33",\n          "A.1/A.2 reference equality False 33",\n          "A.1/A.2 historical roundtrip False 64",\n          "A.1/A.2 reference equality False 64",\n          "A.1/A.2 historical roundtrip False 257",\n          "A.1/A.2 reference equality False 257",\n          "A.1/A.2 historical roundtrip False 4096",\n          "A.1/A.2 reference equality False 4096",\n          "A.1/A.2 historical roundtrip True 0",\n          "A.1/A.2 reference equality True 0",\n          "A.1/A.2 historical roundtrip True 1",\n          "A.1/A.2 reference equality True 1",\n          "A.1/A.2 historical roundtrip True 31",\n          "A.1/A.2 reference equality True 31",\n          "A.1/A.2 historical roundtrip True 32",\n          "A.1/A.2 reference equality True 32",\n          "A.1/A.2 historical roundtrip True 33",\n          "A.1/A.2 reference equality True 33",\n          "A.1/A.2 historical roundtrip True 64",\n          "A.1/A.2 reference equality True 64",\n          "A.1/A.2 historical roundtrip True 257",\n          "A.1/A.2 reference equality True 257",\n          "A.1/A.2 historical roundtrip True 4096",\n          "A.1/A.2 reference equality True 4096",\n          "invalid empty historical ciphertext rejected",\n          "A.3 layered reconstruction",\n          "A.3 layered reconstruction",\n          "A.3 layered reconstruction",\n          "A.3 layered reconstruction",\n          "A.3 repeated 32 byte pattern (historical limitation)",\n          "A.1 reused public fixture mask (historical limitation)",\n          "first prime gaps",\n          "known sinusoidal frequency",\n          "known sinusoidal energy",\n          "original_prime_list FFT Parseval",\n          "original_prime_list Haar energy identity",\n          "true_prime_gaps FFT Parseval",\n          "true_prime_gaps Haar energy identity",\n          "shuffled_prime_gaps FFT Parseval",\n          "shuffled_prime_gaps Haar energy identity",\n          "phase_signal FFT Parseval",\n          "phase_signal Haar energy identity",\n          "ordered_bytes FFT Parseval",\n          "ordered_bytes Haar energy identity",\n          "grouped_bytes FFT Parseval",\n          "grouped_bytes Haar energy identity",\n          "odd_length_control FFT Parseval",\n          "odd_length_control Haar energy identity",\n          "prime-gap multiset conserved under shuffle",\n          "prime-gap spectral ordering difference",\n          "byte histogram twins",\n          "positional spectrum distinguishes histogram twins",\n          "historical quantization is many-to-one"\n        ],\n        "seconds": 0.045,\n        "scope": "Historical experimental reproduction on synthetic/public inputs only; NOT security validation",\n        "prime_gap_first_ten": [\n          1,\n          2,\n          2,\n          4,\n          2,\n          4,\n          2,\n          4,\n          6,\n          2\n        ],\n        "prime_gap_count": 1024,\n        "quantization": {\n          "public_inputs": 4096,\n          "distinct_byte_codes": 256,\n          "clipped_low": 1015,\n          "clipped_high": 1025\n        },\n        "waveform_metrics": {\n          "original_prime_list": {\n            "length": 10,\n            "centered_energy": 12.4103550355268,\n            "fft_energy": 12.410355035526797,\n            "fft_parseval_error": 3.552713678800501e-15,\n            "dominant_non_dc_bin": 4,\n            "dominant_power_fraction": 0.25384853588957074,\n            "haar_detail_energies": [\n              8.596288559721048,\n              0.34399156281654986,\n              0.0026584647871966635,\n              2.39898654426581\n            ],\n            "haar_energy_error": 3.552713678800501e-15,\n            "lag1_centered_product": -0.7243028115175125\n          },\n          "true_prime_gaps": {\n            "length": 1024,\n            "centered_energy": 911.7796776884938,\n            "fft_energy": 911.779677688494,\n            "fft_parseval_error": 1.1368683772161603e-13,\n            "dominant_non_dc_bin": 512,\n            "dominant_power_fraction": 0.011566163865655042,\n            "haar_detail_energies": [\n              662.6246246667569,\n              154.84689063668657,\n              63.69578691835645,\n              18.487826003306314,\n              6.670306641466781,\n              3.6413559625032788,\n              1.467405453995227,\n              0.2990647886804392,\n              0.01398404717409093,\n              0.032432569567663855\n            ],\n            "haar_energy_error": 3.410605131648481e-13,\n            "lag1_centered_product": -0.40146563662426843\n          },\n          "shuffled_prime_gaps": {\n            "length": 1024,\n            "centered_energy": 911.7796776884938,\n            "fft_energy": 911.779677688494,\n            "fft_parseval_error": 1.1368683772161603e-13,\n            "dominant_non_dc_bin": 178,\n            "dominant_power_fraction": 0.008729019359332136,\n            "haar_detail_energies": [\n              493.93222059074986,\n              228.68333756182176,\n              93.23468712291076,\n              39.747506873512194,\n              23.049553868225225,\n              14.158216422307257,\n              5.719211060738174,\n              11.836219873126286,\n              1.0911350017789623,\n              0.3275893133230466\n            ],\n            "haar_energy_error": 5.684341886080801e-13,\n            "lag1_centered_product": -0.03409682397943389\n          },\n          "phase_signal": {\n            "length": 1024,\n            "centered_energy": 296.9599999999999,\n            "fft_energy": 296.96,\n            "fft_parseval_error": 5.684341886080802e-14,\n            "dominant_non_dc_bin": 7,\n            "dominant_power_fraction": 0.42241379310344834,\n            "haar_detail_energies": [\n              0.2720865203384968,\n              1.083680081391909,\n              4.261107625478481,\n              15.930912960916642,\n              49.44801812239114,\n              97.17229777056025,\n              123.22167910531908,\n              0.12604372320926815,\n              0.9733004164420865,\n              4.4708736739523625\n            ],\n            "haar_energy_error": 2.2737367544323206e-13,\n            "lag1_centered_product": 0.2895306650079253\n          },\n          "ordered_bytes": {\n            "length": 16384,\n            "centered_energy": 89477120.0,\n            "fft_energy": 89477120.0,\n            "fft_parseval_error": 0.0,\n            "dominant_non_dc_bin": 64,\n            "dominant_power_fraction": 0.30398344859499654,\n            "haar_detail_energies": [\n              4095.9999999999995,\n              16383.999999999978,\n              65535.99999999994,\n              262144.0000000001,\n              1048575.9999999981,\n              4194303.9999999925,\n              16777215.99999998,\n              67108863.999999955,\n              0.0,\n              0.0,\n              0.0,\n              0.0,\n              0.0,\n              0.0\n            ],\n            "haar_energy_error": 5.960464477539062e-07,\n            "lag1_centered_product": 5335.0678294573645\n          },\n          "grouped_bytes": {\n            "length": 16384,\n            "centered_energy": 89477120.0,\n            "fft_energy": 89477120.00000003,\n            "fft_parseval_error": 2.9802322387695312e-08,\n            "dominant_non_dc_bin": 1,\n            "dominant_power_fraction": 0.3039681928388399,\n            "haar_detail_energies": [\n              0.0,\n              0.0,\n              0.0,\n              0.0,\n              0.0,\n              0.0,\n              4095.9999999999864,\n              16383.999999999924,\n              65535.99999999982,\n              262144.0000000002,\n              1048575.9999999985,\n              4194303.999999992,\n              16777215.999999957,\n              67108863.999999896\n            ],\n            "haar_energy_error": 5.960464477539062e-07,\n            "lag1_centered_product": 5460.583302813892\n          },\n          "odd_length_control": {\n            "length": 5,\n            "centered_energy": 29.200000000000006,\n            "fft_energy": 29.199999999999996,\n            "fft_parseval_error": 1.0658141036401503e-14,\n            "dominant_non_dc_bin": 2,\n            "dominant_power_fraction": 0.303604369323625,\n            "haar_detail_energies": [\n              14.499999999999998,\n              6.25,\n              21.12499999999999\n            ],\n            "haar_energy_error": 2.842170943040401e-14,\n            "lag1_centered_product": -3.7400000000000007\n          }\n        },\n        "historical_corrections": [\n          "A.1/A.2 demo class-name typo corrected by functional interface",\n          "Strict padding validation added",\n          "A.3 offset initialized even without hidden layers; explicit byte lengths and strict hexadecimal decoding",\n          "Original raw NumPy dtype-dependent representation retained in A.3"\n        ],\n        "warning": "No historical cipher is wired into production envelope operations. Never use these historical routines for private data."\n      }\n    }\n  }\n}'

def main():
    p=argparse.ArgumentParser(description='CornfieldLabs Harmonic Husk X — The Living Vault. Run guide for the complete manual.')
    p.add_argument('--version',action='version',version=VERSION); sub=p.add_subparsers(dest='cmd',required=True)
    def parser(name,*args):
        q=sub.add_parser(name)
        for arg in args: q.add_argument(arg)
        return q
    def options(q):
        q.add_argument('--algorithm',choices=ALG,default=ALG[0]); q.add_argument('--root',choices=ROOTS,default=ROOTS[0])
    q=parser('seal','source','destination'); options(q); q.add_argument('--recipient'); q.add_argument('--public-key-sha256')
    for name,args in [('open',('source','destination')),('check',('source',)),('legacy-open',('source','destination'))]:
        q=parser(name,*args); q.add_argument('--expected')
        if name!='legacy-open': q.add_argument('--private-key')
    q=parser('rotate','source','destination'); options(q); q.add_argument('--private-key')
    q=parser('shares','source','directory'); q.add_argument('--threshold',type=int,default=3); q.add_argument('--count',type=int,default=5); q.add_argument('--private-key')
    q=parser('recover','source','destination'); q.add_argument('share',nargs='+'); q.add_argument('--expected')
    parser('shard','source','directory'); q=parser('repair','directory','destination'); q.add_argument('--manifest-pin',required=True)
    q=parser('keygen'); q.add_argument('kind',choices=KEY_TYPES); q.add_argument('private'); q.add_argument('public')
    parser('sign','source','private','destination'); q=parser('verify-signature','source','public','signature'); q.add_argument('--public-key-sha256',required=True)
    parser('timestamp-request','source','destination'); q=parser('timestamp-verify','source','response','ca'); q.add_argument('--ca-sha256',required=True)
    parser('spectrum-public','source'); parser('guide'); parser('report'); q=parser('audit'); q.add_argument('--large-mib',type=int,default=96)
    q.add_argument('--with-harmonic-lab',action='store_true')
    q=parser('harmonic-lab'); q.add_argument('--seed',type=int,default=20261202)
    parser('resonance-report')
    a=p.parse_args(); c=a.cmd
    try:
        if c=='guide': print(GUIDE); return 0
        if c=='report': print(RECORDED_REPORT); return 0
        if c=='seal':
            require(bool(a.recipient)==bool(a.public_key_sha256),'Recipient and trusted public-key fingerprint must be supplied together')
            result=seal(a.source,a.destination,None if a.recipient else secret('New archive passphrase: ',True),a.algorithm,a.root,a.recipient,a.public_key_sha256)
        elif c in ('open','check'): result=restore(a.source,getattr(a,'destination',None),secret(),a.expected,a.private_key)
        elif c=='legacy-open': result=legacy_open(a.source,a.destination,secret(),a.expected)
        elif c=='rotate': result=rotate(a.source,a.destination,secret('Old passphrase: '),secret('New passphrase: ',True),a.root,a.algorithm,a.private_key)
        elif c=='shares': result=make_shares(a.source,a.directory,a.threshold,a.count,secret(),a.private_key)
        elif c=='recover': result=restore(a.source,a.destination,expected=a.expected,recovery=a.share)
        elif c=='shard': result=shard(a.source,a.directory)
        elif c=='repair': result=repair(a.directory,a.destination,a.manifest_pin)
        elif c=='keygen': result={'public_key_sha256':generate_keys(a.kind,a.private,a.public,secret('Private-key passphrase: ',True)),'kind':a.kind}
        elif c=='sign': result=sign(a.source,a.private,a.destination,secret('Signing-key passphrase: '))
        elif c=='verify-signature': result=verify_signature(a.source,a.public,a.signature,a.public_key_sha256)
        elif c=='timestamp-request': result=timestamp_request(a.source,a.destination)
        elif c=='timestamp-verify': result=timestamp_verify(a.source,a.response,a.ca,a.ca_sha256)
        elif c=='spectrum-public': result=spectrum(a.source)
        elif c=='harmonic-lab': result=harmonic_lab(a.seed)
        elif c=='resonance-report': print(RESONANCE_REPORT); return 0
        elif c=='audit':
            result=audit(a.large_mib)
            if a.with_harmonic_lab: result['harmonic_lab']=harmonic_lab()
        print(json.dumps(result,indent=2,allow_nan=False)); return 0
    except KeyboardInterrupt:
        print('Interrupted; keep original and check staging files.',file=sys.stderr); return 130
    except ImportError:
        print('Required compatible cryptography package, NumPy for the historical laboratory, or optional backend unavailable.',file=sys.stderr); return 1
    except Exception as e:
        if type(e).__module__=='cryptography.exceptions' and type(e).__name__=='InvalidTag': print('Rejected: authentication failed (wrong secret or changed envelope).',file=sys.stderr)
        else: print('Rejected: '+str(e),file=sys.stderr)
        return 1


if __name__=='__main__':
    raise SystemExit(main())
