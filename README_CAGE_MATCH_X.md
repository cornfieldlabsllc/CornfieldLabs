# CornfieldLabs Cage Match X | Grand Tournament

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

Add `CornfieldLabs_CageMatch_X.py` beside the original modules. Keep `CornfieldLabs_CageMatch.py`, `CornfieldLabs.py`, `CornfieldLabs_ProofBridge.py`, `cornfieldlabs_structural_checker.py`, `cornfieldlabs_proof_checker.py`, `CornfieldLabs_Classics_X.py`, `CornfieldLabs_Hardy_Parity.py`, and `CornfieldLabs_Hardy.py` at their existing filenames. No third-party dependency is required for the reference tournament.

```sh
python CornfieldLabs_CageMatch_X.py --selftest
python CornfieldLabs_CageMatch_X.py
python CornfieldLabs_CageMatch_X.py --full --train-cases 16 --budgets .05 .1 .2 .4 --out grand_tournament_new
python CornfieldLabs_CageMatch_X.py --full --out long_tournament
```

The last command uses 1, 5, 15 and 60 second budgets. This configuration can be expensive. If interrupted, repeat the exact command with `--resume` and unchanged files/settings. A different output directory preserves a previous tournament. Compare matched trials with `--compare OLD NEW`.

The two portfolios are trained on a separate seed and use clause widths, density and binary/unit proportions, not case names. The championship route permits reference solvers; cornfield-only does not. Timeout, unknown, errors and unverified answers do not count as successes. Native verification is reported separately from portable certificates/models. RSS is available only for workers that produce a result; the POSIX memory cap is an address-space cap, not RSS. Optional `--pysat` adds Glucose4 when python-sat is installed; only proofs accepted by Hardy count. Industrial solver benchmarking has not yet been performed.

The supplied evidence is a short-budget, balanced local tournament, not a complexity theorem. See `cage_match_x_results.txt` for the exact observations and correction history. The reference CDCL is a first-UIP implementation with activity-based branching and backjumping, not an optimized modern solver. Its 1,000 small exhaustive tests passed.
