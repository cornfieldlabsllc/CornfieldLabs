# CornfieldLabs Harmonic Husk X — Resonance Edition

**The Living Vault | Version 1.1 experimental**

*Protect the kernel. Preserve the harvest. Verify the truth.*

This additive, single-file edition restores the historical HarmonicCrypt mathematics inside the Living Vault as an explicitly experimental laboratory. The existing vault encryption and recovery functions are retained. Historical ciphers do not protect vault contents.

## Source lineage

Robert W. Jones, *HarmonicCrypt: A Waveform-Based Encryption Paradigm*, February 27, 2025, pp. 1–13. The supplied PDF bears SHA-256 `a6367d88acfb6d87fccc53876bce622a8a9ee49b0118e8ba48d1a981dad11ee3`.

| Source | Reproduced mechanism |
|---|---|
| Appendix A.1, pp. 6–7 | Sine-plus-cosine key material, byte clipping, SHA-512, SHAKE-256, sinusoidal XOR and 32-byte padding |
| Appendix A.2, pp. 8–10 | SHA-256 version of the same historical transform |
| Appendix A.3, pp. 10–13 | Repeated SHA-256 waveform material and hexadecimal layered-message representation |
| New Resonance research | Genuine consecutive-prime differences, positional Fourier energy, multiscale Haar energy and public counterexamples |

The original A.1/A.2 example refers to an undefined optimized class; the new implementation uses functions instead. It adds strict padding validation. A.3 now initializes offsets even when no hidden layers are present, validates lengths, and returns decoded binary layers rather than lossy text. The original raw NumPy dtype-dependent encoding is retained. The example vectors called prime gaps in the paper are lists of primes, so the laboratory preserves them as historical fixtures and separately computes actual consecutive-prime differences. It reproduces the appendix algorithms, not every proposed equation or security claim in the prose. The original AES-CBC benchmark is not rerun.

The 2025 algorithms are deterministic XOR constructions; A.3 repeats a 32-byte digest and none of these legacy algorithms authenticate messages. Clipping and quantization can discard information. The laboratory deliberately preserves these characteristics to make them testable. **Do not use the historical algorithms for confidentiality or private key protection.** The CLI laboratory accepts only a seed and generates public fixtures internally.

## The mathematical laboratory

For prime gaps $g_j=p_{j+1}-p_j$, the historical waveform is $h_j=\sin(g_j)+\cos(g_j)$. The original clipped byte encoding is studied separately from the unquantized waveform.

For a finite real sequence $x_j$ with mean $\bar x$, the positional Fourier power is $P_k=|\sum_j(x_j-\bar x)e^{-2\pi i k j/N}|^2/N$. Parseval gives $\sum_kP_k=\sum_j(x_j-\bar x)^2$. Orthonormal Haar pair transformations additionally preserve total squared energy across scales (an unmatched sample is carried forward unchanged).

The positional spectrum differs from the histogram spectrum: the former depends on ordering. Neither is an injective fingerprint, a randomness certificate, or a proof of cryptographic security.

## Install and run

Python 3.9+ with a compatible `cryptography>=46` for vault operations; NumPy is optional and required only for the laboratory. Optional OpenSSL 3.5+ CLI provides the post-quantum and timestamp functions. Install compatible dependencies separately; this program installs nothing and makes no network requests. Android compatibility is not established.

```bash
python CornfieldLabs_Harmonic_Husk_X_Resonance.py guide
python CornfieldLabs_Harmonic_Husk_X_Resonance.py harmonic-lab
python CornfieldLabs_Harmonic_Husk_X_Resonance.py harmonic-lab --seed 20261203
python CornfieldLabs_Harmonic_Husk_X_Resonance.py resonance-report
python CornfieldLabs_Harmonic_Husk_X_Resonance.py audit --large-mib 96 --with-harmonic-lab
```

`report` displays the original Husk X historical 1 GiB run. `resonance-report` displays the new recorded test results, including individual check names and the source PDF fingerprint. Neither command reruns tests. `audit` and `harmonic-lab` actually execute tests.

For private archives use only the authenticated vault interface, with a strong secret and a trusted local filesystem. Keep original backups and trusted fingerprints. Replace example paths with your own only when you intend to encrypt or restore a file.

```bash
python CornfieldLabs_Harmonic_Husk_X_Resonance.py seal research.zip research.huskx
python CornfieldLabs_Harmonic_Husk_X_Resonance.py check research.huskx --expected ORIGINAL_SHA256
python CornfieldLabs_Harmonic_Husk_X_Resonance.py open research.huskx restored.zip --expected ORIGINAL_SHA256
```

The existing 2026 Evidence Freezer archive, its seals and the earlier Husk X source are unchanged. Hardy mathematical verification and Freezer manifest verification remain separate operations. All prior vault commands are retained; the original envelope format is unchanged. Keep secret shares, keys and private data out of public repositories.

## Fresh local evidence

| Test | Result |
|---|---:|
| Existing vault audit, 96 MiB synthetic streaming test | 152/152, zero skipped |
| Historical laboratory, primary seed | 61/61 |
| Historical laboratory, alternate seed | 61/61 |
| Historical laboratory rerun within combined audit | 61/61 |
| Cross-version encrypted-envelope round trips | 2/2 |

The vault audit ran in 8.563 seconds on the local test host with NumPy 2.3.5, cryptography 46.0.4 and OpenSSL 3.5.5. Streaming the 96 MiB synthetic file took 0.380 seconds to seal and 0.225 seconds to restore. The earlier 1 GiB result is historical, not a new gigabyte test. All tests used generated public or synthetic data and temporary credentials. The original archive was not processed.

In the integer grid 0 through 4095, the historical waveform quantization occupied all 256 byte values, with 1,015 values clipped below zero and 1,025 above 255 (2,040 clipped total). This proves loss of distinction on that finite test grid, not a claim about entropy of arbitrary key sequences. The first 1,024 actual prime gaps were compared with shuffled controls. Their positional spectra differed even though their multisets were identical. A synthetic signal with Fourier bins 7 and 19 correctly identified bin 7 as dominant. Ordered and grouped byte sequences with the same histogram also had different positional spectra. FFT and Haar energy identities passed numerical checks with scale-relative tolerances.

## Research boundaries

This edition is not an independent security audit, a new cryptographic security proof, or evidence that prime gaps generate secure randomness. The vault still uses established cryptographic library algorithms inside an experimental custom envelope, and its custom recovery formats retain the earlier limitations in `guide`. The historical waveform results are platform- and dtype-sensitive. The full complex Fourier phases are not retained by the power-spectrum diagnostics. The PDF is a historical reference, not a dependency.

Copyright 2026 Robert W. Jones | CornfieldLabs LLC. New software under PolyForm Noncommercial 1.0.0 as in the original Husk X source. The cited 2025 paper retains its original CC BY-NC 4.0 notice.

🌽 *The seed remembers its origin. The husk protects the harvest.*
