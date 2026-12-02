# CornfieldLabs ProofBridge 1.0.0

**Robert W. Jones | CornfieldLabs LLC | December 2026**

*Recognize. Certify. Verify. Harvest.*

ProofBridge is an additive structural-evidence layer for the Genesis and Orchestra architecture. It does not modify or replace any existing source file. It addresses the gap between native UNSAT proof graphs and portable resolution-style evidence for two important structured constraint families.

## Files

Keep these exact filenames in the repository root:

- `CornfieldLabs_ProofBridge.py` (new structural solver and portfolio wrapper)
- `cornfieldlabs_structural_checker.py` (new independent structural verifier)
- `cornfieldlabs_proof_checker.py` (existing portable SAT/RUP checker)
- `CornfieldLabs_Orchestra.py` (existing fallback)
- `CornfieldLabs.py` (existing Genesis 1.2 core)

Python 3.10+, standard library only. The two structural routes and their checker do not import a solving engine; the general fallback imports Orchestra when needed. Do not add numerical suffixes such as `-1` to the filenames. Cultivator remains unchanged.

## Quick start

```bash
python CornfieldLabs_ProofBridge.py selftest
python CornfieldLabs_ProofBridge.py benchmark --out proofbridge_benchmark.json
python CornfieldLabs_ProofBridge.py solve problem.cnf --out result.json
python cornfieldlabs_structural_checker.py problem.cnf result.json
```

Structural-only mode avoids general search and returns UNKNOWN when neither structural certificate nor a verified model is found:

```bash
python CornfieldLabs_ProofBridge.py solve problem.cnf --structural-only --out result.json
```

An earlier core record can be bridged by checking its SAT model or producing fresh evidence from the original input for a historical UNSAT verdict:

```bash
python CornfieldLabs.py solve problem.cnf --engine architecture-v2 --out native.json
python CornfieldLabs_ProofBridge.py certify problem.cnf native.json --out portable.json
python cornfieldlabs_structural_checker.py problem.cnf portable.json
```

This is not a general translation of a native proof into RUP. If new independent evidence cannot be produced within the fallback budgets, the result remains UNKNOWN. A historical record is not trusted as a substitute for checking evidence against the supplied formula.

General formulas can still use the existing bounded Orchestra fallback, with configurable resource limits:

```bash
python CornfieldLabs_ProofBridge.py solve problem.cnf --seconds 30 --route-seconds 5 --work 4000000 --max-nodes 40000 --memory-mb 512 --out result.json
```

`--memory-mb` is the optional existing POSIX worker address-space limit. It is not a portable whole-program hard memory bound and may be unsupported on some systems. The time/work/node settings apply to Orchestra, not the polynomial structural recognition passes. Avoid unbounded dense random experiments on low-memory devices.

## Mathematical evidence

### Hall counting (`hall-v1`)

The recognizer extracts disjoint positive choice clauses and discovers resources from negative pair constraints. For a certificate, the independent checker verifies every premise against the original CNF:

1. Each nonempty choice block is an actual positive clause; the blocks are disjoint.
2. Resource groups partition exactly the variables belonging to the listed blocks.
3. Two variables belonging to different choice blocks but the same resource have an explicit mutual-exclusion clause in the input.
4. There are fewer resource groups than required choice blocks.

Every satisfying assignment would select a true variable from each block. These choices must use distinct resources, which is impossible under condition 4. This counting proof is sound even if additional clauses are present. The producer uses augmenting-path bipartite matching and extracts a deficient subset via alternating reachability. It does not require variable labels to encode pigeons or holes. The conservative recognizer may reject more complicated overlapping choices or conflict graphs. A full matching is not accepted as SAT until the complete original formula is checked.

For `PHP(p,h)` with one positive clause per pigeon, pairwise exclusion between pigeons in the same hole, and optional within-pigeon at-most-one clauses, the certificate lists at most `2*p*h` variable labels. Checking uses explicit clause membership and pairwise exclusion tests. Both recognition and matching are polynomial in the explicit variable and clause representation, as is certificate checking. This is a tractable recognized family, not a general SAT complexity theorem.

### Parity (`xor-contradiction-v1`)

A parity row of arity at most three is recognized only if every CNF clause forbidding an assignment of the opposite parity is present. Binary elimination retains provenance. A contradiction lists rows whose XOR is `0 = 1`. The independent checker reconstructs each row from its forbidden-assignment clauses and checks the sum. It does not execute elimination or trust the solver. A consistent row system produces a SAT verdict only if the reconstructed witness satisfies the whole original CNF.

### Existing evidence

`SAT` witnesses and `rup-v1` proofs are delegated to the original portable checker. `hall-v1` and `xor-contradiction-v1` are new proof formats, not RUP, DRAT, or LRAT. Use **cornfieldlabs_structural_checker.py** to verify the new formats. The existing Orchestra and Cultivator APIs do not automatically accept them; use the ProofBridge entry point. The new checker imports no solver code, but relies on the existing portable checker for CNF normalization and SAT/RUP checks.

## Experiments

`benchmark` generates 17 structured cases, including SAT controls. Variables and clauses are shuffled with fixed seeds. Run time includes internal independent checks; a separate checker invocation is also timed. See `proofbridge_benchmark.json` in the practitioner bundle.

| Family | Variables | Clauses | Verdict | Local solve time | Compact evidence bytes |
|---|---:|---:|---|---:|---:|
| PHP(9,8) | 72 | 549 | UNSAT | 0.0046 s | 511 |
| PHP(10,9) | 90 | 775 | UNSAT | 0.0069 s | 623 |
| PHP(12,11) | 132 | 1,398 | UNSAT | 0.0130 s | 949 |
| PHP(14,13) | 182 | 2,289 | UNSAT | 0.0160 s | 1,357 |
| PHP(16,15) | 240 | 3,496 | UNSAT | 0.0320 s | 1,829 |
| PHP(24,23) | 552 | 12,444 | UNSAT | 0.1215 s | 4,357 |
| PHP(32,31) | 992 | 30,288 | UNSAT | 0.3881 s | 7,909 |
| Parity cycle (200 edges) | 400 | 1,000 | UNSAT | 0.0243 s | 12,644 |
| Parity cycle (400 edges) | 800 | 2,000 | UNSAT | 0.0570 s | 25,444 |

Parity cycles have one auxiliary variable per edge, each constrained to zero. The contradictory cycle has exactly one flipped edge parity; it does not contain a planted pair of opposite encodings on the same three variables. This generator is a new explicit test, not a reconstruction of an unknown external benchmark.

Selftest: 750 random small-formula comparisons (642 resolved, 108 UNKNOWN); 100 sparse matching checks; 53 structured decisions; six corrupted-evidence rejections; successful SAT and UNSAT Orchestra fallback and RUP interoperability. No incorrect decisions were found. Random formulas are intentionally small enough for an exhaustive reference. The test does not establish correctness for all conceivable programs or proof formats; the counting and XOR rules have the soundness arguments above.

The optional native probe runs the original architecture-v2 on canonical pigeonhole instances. It records the native `omega_dag_v2` proof graph, exact-one routes and cache hits. On PHP(12,11) there were 64 residual states and 380 cache hits. PHP(16,15) did not finish both solving and native verification within the local 15-second subprocess timeout. This does not contradict different-machine timings, but prevents claiming flat scaling. Source checks and native replay are different from independent RUP proof checking. See `native_probe_results.json` for the measured record.

## Example

The bundle includes `example_php_16_15.cnf` and `example_php_16_15_proof.json`. Verify without any solving engine:

```bash
python cornfieldlabs_structural_checker.py example_php_16_15.cnf example_php_16_15_proof.json
```

Expected: `{"verified": true}`.

## Research boundary

Hall matching, binary Gaussian elimination, unit propagation and RUP are established mathematics. The additive integration and implementation were written for this project, without importing third-party solver source. The new evidence formats address structured contradictions without forcing them into potentially costly resolution proofs. This does not establish a universal compact proof system, unrestricted polynomial-time SAT, a general-purpose core proof converter, or superiority over other solvers. No independent comparison against modern CDCL solvers was performed. All recorded measurements are local, not promises for other hardware. The general dense-random memory problem remains unresolved.

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0. Commercial licensing: CornfieldLabsllc@gmail.com.
