#!/usr/bin/env python3
"""Local synthetic-data regression tests. No real archive or credentials used."""
import contextlib
import hashlib
import io
from pathlib import Path
import tempfile
import time
from unittest.mock import patch
import cryptography
import CornfieldLabs_Harmonic_Husk as h


def run():
    count = 0
    start = time.perf_counter()
    secret = b'Synthetic audit passphrase only 2026'
    def check(label, condition):
        nonlocal count
        if not condition:
            raise AssertionError(label)
        count += 1
        print('PASS:', label)
    def quiet(fn, *args):
        with contextlib.redirect_stdout(io.StringIO()):
            return fn(*args)
    def reject(label, fn, *args, output=None):
        try:
            quiet(fn, *args)
        except (ValueError, OSError):
            check(label, output is None or not output.exists())
        else:
            raise AssertionError('Unexpected acceptance: ' + label)
    print('Husk:', h.VERSION, '| cryptography:', cryptography.__version__)
    with tempfile.TemporaryDirectory(prefix='husk-synthetic-audit-') as directory:
        root = Path(directory)
        source = root / 'synthetic.bin'
        data = hashlib.shake_256(b'public synthetic test fixture').digest(65536)
        source.write_bytes(data)
        pin = h.digest(data)
        with patch.object(h, 'password', return_value=secret):
            for alg in h.ALGORITHMS:
                a, b, restored = (root / (alg + suffix) for suffix in ('.husk', '.second', '.restored'))
                t = time.perf_counter()
                quiet(h.seal, source, a, alg)
                enc_time = time.perf_counter()-t
                t = time.perf_counter()
                quiet(h.open_husk, a, restored, pin)
                print(f'{alg}: seal {enc_time:.3f}s; open {time.perf_counter()-t:.3f}s; {len(data)} synthetic bytes')
                check(alg+' exact round trip and original retained', restored.read_bytes()==data and source.read_bytes()==data)
                quiet(h.seal, source, b, alg)
                blob = a.read_bytes()
                check(alg+' fresh salt/nonce and different envelope', blob!=b.read_bytes() and blob[len(h.MAGIC)+1:h.HEADER_LEN]!=b.read_bytes()[len(h.MAGIC)+1:h.HEADER_LEN])
                check(alg+' envelope overhead', len(blob)==len(data)+h.HEADER_LEN+h.TAG_LEN)
                bad = root / 'altered.husk'; out = root / 'rejected.bin'
                for label, offset in [('ciphertext',h.HEADER_LEN),('tag',len(blob)-1),('nonce',h.HEADER_LEN-1),('salt',len(h.MAGIC)+1)]:
                    altered=bytearray(blob); altered[offset]^=1; bad.write_bytes(altered)
                    reject(alg+' modified '+label, h.open_husk,bad,out,output=out)
                bad.write_bytes(blob[:-1]); reject(alg+' truncated envelope',h.open_husk,bad,out,output=out)
                reject(alg+' incorrect archive fingerprint',h.open_husk,a,out,'0'*64,output=out)
                with patch.object(h,'password',return_value=b'wrong synthetic password'):
                    reject(alg+' wrong password',h.open_husk,a,out,output=out)
                reject(alg+' refuses existing output',h.open_husk,a,restored)
                check(alg+' existing output unchanged',restored.read_bytes()==data)
            private,public,sig=root/'test.pem',root/'test.pub',root/'test.sig'
            quiet(h.keygen,private,public)
            pkpin=h.digest(public.read_bytes())
            quiet(h.sign,source,private,sig)
            quiet(h.verify,source,public,sig,pkpin)
            check('Ed25519 signed synthetic data verifies',len(sig.read_bytes())==64)
            altered=root/'altered.bin'; altered.write_bytes(data+b'changed')
            reject('Ed25519 modified data',h.verify,altered,public,sig,pkpin)
            reject('Ed25519 wrong public-key fingerprint',h.verify,source,public,sig,'0'*64)
            badsig=root/'bad.sig'; raw=bytearray(sig.read_bytes());raw[0]^=1;badsig.write_bytes(raw)
            reject('Ed25519 altered signature',h.verify,source,public,badsig,pkpin)
            with patch.object(h,'password',return_value=b'wrong synthetic password'):
                reject('encrypted signing key wrong password',h.sign,source,private,root/'wrong.sig',output=root/'wrong.sig')
            check('private key encrypted in PEM',b'ENCRYPTED PRIVATE KEY' in private.read_bytes())
            uniform=root/'uniform.bin';uniform.write_bytes(bytes(range(256))*4)
            capture=io.StringIO()
            with contextlib.redirect_stdout(capture): h.spectrum(uniform)
            modes=[float(line.split('=')[1]) for line in capture.getvalue().splitlines() if line.startswith('mode ')]
            check('uniform histogram eight harmonic modes zero at printed precision',len(modes)==8 and all(v==0 for v in modes))
            check('original synthetic fixture unchanged',source.read_bytes()==data)
    print(f'{count}/{count} checks passed in {time.perf_counter()-start:.3f}s. Temporary files removed.')
    print('Synthetic data only. No network, real archive, or real credentials. Not a security audit.')

if __name__=='__main__':
    run()
