# CornfieldLabs Genesis Interrogation
## The Anatomy of Closure | Experiment 9

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

This is an additive research module. It does not modify `CornfieldLabs.py` or its embedded Genesis engine. Place it in the repository root alongside Hardy, Cage Match X and the existing Cage Match, ProofBridge, Classics X and checker dependencies. Python standard library only. The evidence archive includes a local dependency snapshot to reproduce the reported experiment; it is not a claim about the live repository.

### Reproduce

```sh
python CornfieldLabs_Genesis_Interrogation.py profile GENESIS_FRONTIER_70.cnf
python CornfieldLabs_Genesis_Interrogation.py solve GENESIS_FRONTIER_70.cnf --growth 4 --proof-out proof.json
python CornfieldLabs_Hardy.py verify GENESIS_FRONTIER_70.cnf proof.json
python CornfieldLabs_Genesis_Interrogation.py audit
python CornfieldLabs_Genesis_Interrogation.py audit --seed 20261203
python CornfieldLabs_Genesis_Interrogation.py dense-holdout --seed 91821 --trials 120
python CornfieldLabs_Genesis_Interrogation.py benchmark GENESIS_FRONTIER_70.cnf --out evidence
```

Use `--resume` with `benchmark` to skip completed rows in an existing ledger (local trusted data only). The input list is checked against each retained input file. Resume is not a full cryptographic or mathematical audit of the old ledger. Use a fresh output directory for new source versions. Use `--projection-only` on `solve` to disable reference CDCL. Use `--timeout` to set the residual reference subprocess wall timeout, not a whole-pipeline deadline. `--proof-out` exports raw Hardy evidence; `--out` exports the diagnostic result including that evidence.

### What the profiler found

The original Genesis searches for an exclusive nonlinear core before each generic projection. On the archived 70-variable, 298-clause frontier, the 500,000-work allowance expired during the first `find_pin` call. The profiler counted 1,606 calls to `exclusive` and 4,044 calls to `evaluate`. Pin discovery consumed roughly 96% of profiled runtime. Restricting candidates to known gate hints preserved the exclusivity guard and eliminated 27 variables before the same cap; disabling pinning also eliminated 27. The next bottleneck was generic circuit substitution and growth. This is not a claim that pins are always inefficient.

### Exact projection and portable evidence

For clauses `(v OR A_i)` and `(NOT v OR B_j)`, existential elimination of `v` is exactly the conjunction of the resolvents `(A_i OR B_j)`, together with all untouched clauses. Tautological resolvents may be discarded. If no positive or no negative occurrence exists, the bucket may be dropped. A residual model extends by choosing a value of `v` satisfying the removed bucket, processing the history in reverse. Every added resolvent is RUP: negating its literals forces both parents into opposite unit requirements. A reference-CDCL RUP proof of the residual can then be appended to the projection additions. Hardy checks the combined proof against the *original* formula without deleting premises. SAT is checked by its full lifted model.

The projection stage caps parent pairs, resolvent width and clause growth per eliminated variable. With fixed limits it is polynomial in the explicit input dimensions. If no candidate qualifies, a residual remains. The optional reference CDCL stage can take exponential time; its timeout can return UNKNOWN. No claim of universal polynomial-time SAT is made. Native Genesis UNSAT is checked only by same-engine replay here, not translated into portable proof. The new CNF projection is established Davis–Putnam elimination, not a proof of the Jones Omega Law. The hint-only route is an ablation of original Genesis, not the solver used for the hybrid route. There is no memory cap or comprehensive untrusted-input hardening in this research module. The archive is local trusted research evidence, not a security sandbox.

### Results

Two small audits (245 formulas each) and a 120-formula random 3-CNF holdout produced 3,540 decision trials. 83 original Genesis trials returned UNKNOWN. The other 3,457 matched exhaustive enumeration. All 1,710 portable results passed Hardy; 28,974 pointwise projection checks passed. All 240 malformed evidence challenges were rejected. The dense holdout completed 37/120 original, 120/120 hint-only and 120/120 no-pins at 100,000 metered work. The 13-case larger comparison completed 1/13 original and 6/13 each hint-only and no-pins at 500,000 work. The reference and both projection+reference variants verified 13/13 each. These are different computational budgets, not an equal-time championship.

On the final frontier, bounded projection with growth allowance 4 eliminated six variables and added 46 RUP resolvents. It then used reference CDCL to complete a 210-step contradiction proof (5,083 bytes including newline). The original Hardy checker accepted the raw proof separately. The reference CDCL alone also refuted the problem using 189 steps, so no unique advantage or speedup over the reference is established. The frontier was unresolved only under the earlier short resource budgets.

The first malformed-proof test exposed a redundant terminal empty clause: deleting only the last copy could leave a valid proof. The export now trims at the first empty clause; the corrected audit removes all empty clauses when testing incomplete proof rejection. No mathematical false verdict was observed. After an outer execution timeout, the final two benchmark cases were completed using the saved ledger. Timings are local, machine-dependent, and profiled times include profiler overhead. Source fingerprints document the actual local dependencies. See the evidence for full records.
