# CornfieldLabs Ramanujan Protocol

**The Scientific Cycle — Conjecture. Challenge. Repair. Verify. Preserve.**

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

## Purpose

The tenth research milestone coordinates existing CornfieldLabs tools into a reproducible scientific workflow. It is not a new universal SAT solver, a general theorem prover, or a security sandbox. The protocol freezes five candidate transformation claims, generates seeded training and holdout problems, solves their transformed versions, checks portable evidence with Hardy Guard, challenges bad evidence, and preserves the entire run with a pinned manifest and chained ledger.

Agent GI independently replays its supported small SAT jobs; ProofBridge and Classics X attempt structural solutions; Genesis Interrogation supplies bounded existential projection and reference CDCL completion. Spectral Twins provides an exact historical counterexample. Evidence Freezer seals and replays each completed experiment, with all 16 actual source files in its snapshot. Harmonic Husk X Resonance is optional and separately protects a copy of a capsule; it is never invoked automatically.

## Install and run

Place `CornfieldLabs_Ramanujan_Protocol.py` next to the existing correctly named CornfieldLabs modules in the root of the repository. The core workflow uses the Python standard library and these existing modules. From a local research tree containing the original module folders, pass `--root` pointing to that tree. No network is needed. Only run trusted source code. The optional Husk tool requires its own cryptographic dependencies.

```bash
python CornfieldLabs_Ramanujan_Protocol.py run --out ramanujan_run
python CornfieldLabs_Ramanujan_Protocol.py run --out ramanujan_holdout --seed 93871
```

The run directory must not already exist. Each run has 30 training and 30 holdout base formulas by default, five transformed versions per base, six structured controls, and (if available) one archived frontier case. If `GENESIS_FRONTIER_70.cnf` or `spectral_twins_certificate.txt` are missing, the corresponding historical exercises are skipped. They are looked up either in their original project folders or in the repository root. The evidence package contains the completed results, including the original frontier formula and the Spectral Twins record.

`PIN.txt` is the run manifest digest. Preserve it separately. Verify a trusted run without rerunning the solving portfolio:

```bash
python CornfieldLabs_Ramanujan_Protocol.py verify ramanujan_run --pin YOUR_RUN_PIN
python CornfieldLabs_Ramanujan_Protocol.py freeze ramanujan_run ramanujan_run.zip --pin YOUR_RUN_PIN
```

The latter command emits a *different* pin, the Evidence Freezer manifest digest. Verify the capsule's integrity using that digest:

```bash
python CornfieldLabs_Ramanujan_Protocol.py verify-freezer ramanujan_run.zip --pin YOUR_FREEZER_PIN
```

The supplied capsules also support historical semantic replay via the existing Evidence Freezer. Explicit `--trust-code` is required. Inspect the archived source first; replay executes code, and a hash does not make untrusted code safe.

```bash
python CornfieldLabs_Evidence_Freezer.py replay Ramanujan_Primary.zip --pin 24a91b869a02a2040d2f9724d2f133ed56700b174ea972f4acbb71005001cfef --trust-code
```

The archive integrity pin is not a signature or a trusted timestamp. The original 2026 Evidence Freezer archive is not modified. New capsules are separate preservation objects.

Optional private copy (requires the existing Husk Resonance implementation):

```bash
python CornfieldLabs_Harmonic_Husk_X_Resonance.py seal Ramanujan_Primary.zip private.husk
python CornfieldLabs_Harmonic_Husk_X_Resonance.py open private.husk restored.zip
```

The protocol does not store passwords or encrypt originals. Save independent backups.

## Exact mathematical repair: spectral moments

The candidate claims test variable permutation, globally consistent literal complement (gauge transformation), clause duplication, adding a tautology, and independent literal sign changes. The first four preserve satisfiability by elementary equivalences or bijections on assignments. The fifth does not. An accepted counterexample requires verified opposite verdicts and a validated transformation of the same unsigned incidence.

For a formula F with m clauses and n variables, define V(x) as the number of clauses violated by assignment x. Let B_j = sum_x binom(V(x),j). The binomial theorem gives

    #SAT(F) = sum_{j=0}^m (-1)^j B_j.

Indeed, each assignment with V(x)=0 contributes 1 and each assignment with V(x)>0 contributes (1-1)^V(x)=0. This is the inclusion-exclusion identity in violation-energy coordinates. It is an exact mathematical repair of the incomplete low-moment classifier, **not** a polynomial-time counting algorithm. Computing all B_j may be exponentially expensive; the experiment uses exhaustive enumeration only for small formulas.

The previously archived Spectral Twins agree in B_0 through B_4, but B_5 is 360 versus 365. Full inversion gives exactly one satisfying assignment for the first formula and none for the second. Fifth-order moments distinguish this pair, not necessarily all pairs.

## Recorded experiments and scope

Two final seeded runs produced 734 accepted decisions (590 SAT, 144 UNSAT), including 720 small-formula exhaustive comparisons, 720 exact binomial moment identity checks, 32 Agent GI report replays, and 1,474 rejected adversarial checks. Four valid transformations agreed in all 480 paired checks. The sign-noise claim was refuted in 34 of 120 pairs. Both capsules replayed all 367 decisions in isolated historical source snapshots. These replay counts are repeat checks, not new independent problems. The small oracle and same-engine GI report checks have different trust properties.

The initial smoke run exposed a local subprocess import-path defect. The protocol now explicitly supplies the required module paths to reference workers; the two final runs were performed after this correction. The initial smoke run is excluded from the headline counts. The optional Husk interoperability test initially supplied a string rather than the required bytes password; the corrected test passed both authenticated encryption modes on a newly generated public experimental capsule using temporary secrets. No cryptographic security proof is claimed.

Five candidate claims are selected by the author of the protocol, not invented autonomously by Agent GI. Solver routes are sequential, not a universal polynomial-time search, and global resource-exhaustion guarantees are absent. The protocol preserves UNKNOWN rather than declaring false success. The two final runs contained no UNKNOWN. The cases are finite and mostly small. A future full-project regression harness must include the graph-level certificate formats and all earlier modules; this final protocol currently orchestrates the SAT and spectral workflows, not every historical engine.

See `RAMANUJAN_PROTOCOL_RESULTS.txt` for the final counts, separate pins and source digest. The optional evidence ZIP contains both new Freezer capsules, the freeze and replay reports, and the optional Husk interoperability results. It is not a replacement for the original Evidence Freezer 2026.
