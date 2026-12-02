#!/usr/bin/env python3
"""CornfieldLabs Harmonic Husk 0.1 — optional archive privacy layer.

Draft, not runtime-tested or security-audited. Inspired by HarmonicCrypt
(Robert W. Jones, February 27, 2025). The harmonic diagnostic is NOT a cipher,
key derivation function, authentication method, or security measurement.

Local, explicitly named files only. Never encrypts directories, deletes source
files, overwrites outputs, contacts a network, or runs archived programs.
Requires the third-party cryptography package for cryptographic operations.
Keep original archives, passwords, and signing keys backed up separately.
"""
import argparse
import getpass
import hashlib
import hmac
import math
import os
from pathlib import Path
import sys
import warnings

VERSION = '0.1-draft'
MAGIC = b'CFHUSK\x01'
MAX_DATA = 64 * 1024 * 1024
SALT_LEN, NONCE_LEN, TAG_LEN = 16, 12, 16
HEADER_LEN = len(MAGIC) + 1 + SALT_LEN + NONCE_LEN
ALGORITHMS = {'aes256gcm': 1, 'chacha20poly1305': 2}
SIGN_DOMAIN = b'CornfieldLabs-Husk-detached-signature-v1\x00'


def read_limited(path, limit=MAX_DATA):
    with Path(path).open('rb') as f:
        data = f.read(limit + 1)
    if len(data) > limit:
        raise ValueError('File exceeds the configured size limit.')
    return data


def new_file(path, data):
    # Exclusive creation: even an existing symlink cannot be overwritten.
    p = Path(path)
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
    except BaseException:
        p.unlink(missing_ok=True)
        raise


def password(prompt, confirm=False):
    # Do not silently fall back to visible password input.
    with warnings.catch_warnings():
        warnings.simplefilter('error', getpass.GetPassWarning)
        first = getpass.getpass(prompt)
        if confirm:
            if len(first) < 16:
                raise ValueError('Use a strong, unique passphrase (at least 16 characters).')
            if first != getpass.getpass('Repeat passphrase: '):
                raise ValueError('Passphrases differ.')
    if not first:
        raise ValueError('Empty passphrase.')
    return first.encode('utf-8')


def key_from_password(secret, salt):
    from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return Scrypt(salt=salt, length=32, n=2**17, r=8, p=1).derive(secret)


def cipher_for(algorithm, key):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if algorithm == 1:
        return AESGCM(key)
    if algorithm == 2:
        return ChaCha20Poly1305(key)
    raise ValueError('Unknown algorithm identifier.')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def seal(source, destination, algorithm):
    data = read_limited(source)
    salt, nonce = os.urandom(SALT_LEN), os.urandom(NONCE_LEN)
    algorithm_id = ALGORITHMS[algorithm]
    header = MAGIC + bytes([algorithm_id]) + salt + nonce
    key = key_from_password(password('Archive passphrase: ', True), salt)
    encrypted = cipher_for(algorithm_id, key).encrypt(nonce, data, header)
    new_file(destination, header + encrypted)
    print('Husk created. Original file retained.')
    print('Husk SHA-256:', digest(header + encrypted))


def open_husk(source, destination, expected=None):
    from cryptography.exceptions import InvalidTag
    blob = read_limited(source, MAX_DATA + HEADER_LEN + TAG_LEN)
    if len(blob) < HEADER_LEN + TAG_LEN or not blob.startswith(MAGIC):
        raise ValueError('Invalid Husk envelope.')
    offset = len(MAGIC)
    algorithm_id = blob[offset]
    if algorithm_id not in ALGORITHMS.values():
        raise ValueError('Unsupported algorithm.')
    salt = blob[offset+1:offset+1+SALT_LEN]
    nonce = blob[offset+1+SALT_LEN:HEADER_LEN]
    key = key_from_password(password('Archive passphrase: '), salt)
    try:
        data = cipher_for(algorithm_id, key).decrypt(nonce, blob[HEADER_LEN:], blob[:HEADER_LEN])
    except InvalidTag as e:
        raise ValueError('Authentication failed: wrong password or altered envelope. No output written.') from e
    if expected is not None:
        if len(expected) != 64 or any(c not in '0123456789abcdefABCDEF' for c in expected):
            raise ValueError('Expected SHA-256 must be 64 hexadecimal digits.')
        if not hmac.compare_digest(digest(data), expected.lower()):
            raise ValueError('Original archive SHA-256 does not match. No output written.')
    new_file(destination, data)
    print('Authenticated kernel restored. Husk retained.')
    if expected is not None:
        print('Original archive SHA-256 matches the supplied pin.')


def keygen(private_path, public_path):
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization as s
    if Path(private_path).resolve() == Path(public_path).resolve():
        raise ValueError('Use distinct key paths.')
    if os.path.lexists(private_path) or os.path.lexists(public_path):
        raise FileExistsError('Key output already exists.')
    key = Ed25519PrivateKey.generate()
    private = key.private_bytes(s.Encoding.PEM, s.PrivateFormat.PKCS8,
                                s.BestAvailableEncryption(password('Signing-key passphrase: ', True)))
    public = key.public_key().public_bytes(s.Encoding.Raw, s.PublicFormat.Raw)
    new_file(private_path, private)
    new_file(public_path, public)
    print('Signing key created; keep private key offline and never upload it.')
    print('Public key SHA-256:', digest(public))


def signature_message(path):
    # Application-specific domain-separated signature of a SHA-256 digest;
    # this is not the standardized Ed25519ph variant.
    return SIGN_DOMAIN + hashlib.sha256(read_limited(path, MAX_DATA+HEADER_LEN+TAG_LEN)).digest()


def sign(source, private_path, destination):
    from cryptography.hazmat.primitives import serialization as s
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    key = s.load_pem_private_key(read_limited(private_path, 16384),
                                 password=password('Signing-key passphrase: '))
    if not isinstance(key, Ed25519PrivateKey):
        raise ValueError('An Ed25519 signing key is required.')
    new_file(destination, key.sign(signature_message(source)))
    print('Detached signature created.')


def verify(source, public_path, signature_path, pin):
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    public = read_limited(public_path, 32)
    if not hmac.compare_digest(digest(public), pin.lower()):
        raise ValueError('Public key does not match independently trusted fingerprint.')
    sig = read_limited(signature_path, 64)
    try:
        Ed25519PublicKey.from_public_bytes(public).verify(sig, signature_message(source))
    except InvalidSignature as e:
        raise ValueError('Signature rejected.') from e
    print('Signature accepted for the pinned public key. Not a mathematical proof or trusted timestamp.')


def spectrum(path):
    # Public-data-only research diagnostic: Fourier coefficients of byte counts.
    # The phase-based harmonic idea is inspired by the 2025 paper, not its cipher.
    data = read_limited(path)
    if not data:
        raise ValueError('Empty input.')
    counts = [0]*256
    for byte in data:
        counts[byte] += 1
    print('Public byte-histogram harmonic diagnostic; NOT a measure of security.')
    for k in range(1, 9):
        real = sum(c*math.cos(math.tau*k*j/256) for j,c in enumerate(counts))/len(data)
        imag = sum(c*math.sin(math.tau*k*j/256) for j,c in enumerate(counts))/len(data)
        print(f'mode {k}: magnitude={math.hypot(real,imag):.9f}')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version', action='version', version=VERSION)
    sub = p.add_subparsers(dest='command', required=True)
    s = sub.add_parser('seal'); s.add_argument('source'); s.add_argument('destination')
    s.add_argument('--algorithm', choices=ALGORITHMS, default='aes256gcm')
    s = sub.add_parser('open'); s.add_argument('source'); s.add_argument('destination')
    s.add_argument('--expected-sha256')
    s = sub.add_parser('keygen'); s.add_argument('private'); s.add_argument('public')
    s = sub.add_parser('sign'); s.add_argument('source'); s.add_argument('private'); s.add_argument('destination')
    s = sub.add_parser('verify'); s.add_argument('source'); s.add_argument('public'); s.add_argument('signature')
    s.add_argument('--public-key-sha256', required=True)
    s = sub.add_parser('spectrum-public'); s.add_argument('source')
    a = p.parse_args()
    try:
        if a.command == 'seal': seal(a.source, a.destination, a.algorithm)
        elif a.command == 'open': open_husk(a.source, a.destination, a.expected_sha256)
        elif a.command == 'keygen': keygen(a.private, a.public)
        elif a.command == 'sign': sign(a.source, a.private, a.destination)
        elif a.command == 'verify': verify(a.source, a.public, a.signature, a.public_key_sha256)
        elif a.command == 'spectrum-public': spectrum(a.source)
        return 0
    except ImportError:
        print('Install the cryptography package in your local Python environment.', file=sys.stderr)
    except (ValueError, OSError, getpass.GetPassWarning, EOFError) as e:
        print(f'Rejected: {e}', file=sys.stderr)
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
