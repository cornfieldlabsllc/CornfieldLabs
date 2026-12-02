# CornfieldLabs Discovery | The Hypothesis Laboratory

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

Place `CornfieldLabs_Discovery.py` and `CornfieldLabs_SpectralTwins.py` beside Cage Match X, Cage Match, and their existing dependencies. Python standard library only. No existing module needs modification. The scripts are research tools, not a universal SAT algorithm.

```sh
python CornfieldLabs_Discovery.py --selftest
python CornfieldLabs_Discovery.py --out discovery_evidence
python CornfieldLabs_Discovery.py --replay discovery_evidence
python CornfieldLabs_SpectralTwins.py --out spectral_twins.json
python CornfieldLabs_SpectralTwins.py --verify spectral_twins.json
```

To repeat the statistical study on new data use a different `--seed` and a fresh output folder. `--repeats` controls sample counts per size and density in each split; `--budget` is seconds per worker; `--permutations` controls the Monte Carlo test. Optional `--prior PATH` checks hashes of a previous Cage Match X directory for historical context, but excludes its outcomes from training and holdout. The default experiment uses 72 training and 72 held-out random 3-CNF cases, 3 engines, and 0.15 seconds per trial. Timings are machine-dependent; the 512 MiB address-space cap applies on POSIX. The one-sided permutation test compares checked completions within fixed n,m strata. The primary candidate and direction are frozen before generating the holdout; only one selected hypothesis is tested. A non-significant result is retained rather than promoted to a theorem. Selector evaluation uses matched historical trials, not end-to-end measured portfolio speed. The reference CDCL baseline is not an industrial solver.

## Exact spectral identity

For a clause with three distinct variables, its violation indicator on uniform spins s is the product of (1-sign(l)*s[abs(l)]) over its literals, divided by 8. Sum over clauses, including duplicates, to get V. Let a_S be the integer coefficient of the spin monomial indexed by S in 8V. Orthogonality of distinct spin monomials yields 64 Var(V)=sum_{S nonempty} a_S^2. The three degree-wise masses are obtained without enumerating assignments. This is a direct application of Boolean Fourier analysis, not a claim of priority for Parseval's identity.

## Exact spectral twins

The bounded search holds the ordered unsigned clause incidence fixed, samples literal signs, and looks for equality of all three degree-wise Walsh masses plus the first four raw violation-energy moments, with opposite SAT verdicts. A found pair is a counterexample to any exact SAT classifier depending *only* on that signature. It does not exclude richer spectral data, and the full violation-energy distribution would determine SAT. Search and histogram replay enumerate all 128 assignments for n=7; they are deliberately finite. Hardy verifies the model and RUP refutation, and the original bundled Agent GI independently replays its own finite SAT certificates. The default seed found a pair after 8,035 samples. No worldwide novelty claim is made.

The evidence archive contains inputs, proof records, training and holdout logs, frozen hypothesis, exact twin witnesses, summary, and checksums. Extract it before replaying. The separate `spectral_twins_certificate.txt` is JSON-formatted text and works with the same `--verify` option. Native replay is distinguished from portable proofs and direct SAT models. Neither finite tests nor null results establish universal solver correctness or complexity. All supplied experiments were local, not live GitHub runs.
