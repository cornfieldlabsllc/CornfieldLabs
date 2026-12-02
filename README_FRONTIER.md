# CornfieldLabs Frontier
## The Computational Weather Map

A reproducible random-SAT frontier laboratory for CornfieldLabs. It maps checked completion, not mathematical truth inferred from timeouts. Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

### Install

Keep `CornfieldLabs_Frontier.py` beside the previously released `CornfieldLabs_CageMatch_X.py`, `CornfieldLabs_CageMatch.py`, `CornfieldLabs_Discovery.py`, `CornfieldLabs.py`, `CornfieldLabs_Hardy.py`, `CornfieldLabs_ProofBridge.py`, `CornfieldLabs_Classics_X.py`, `CornfieldLabs_Hardy_Parity.py`, `cornfieldlabs_structural_checker.py`, and `cornfieldlabs_proof_checker.py`. The new file does not require a third-party Python package. The optional evidence ZIP contains the exact local dependency sources and the experimental ledgers. Use only trusted code. Existing source files and the original Freezer seal are not changed.

### Run

```sh
python CornfieldLabs_Frontier.py --selftest
python CornfieldLabs_Frontier.py --full --budget .05 --out frontier_evidence
python CornfieldLabs_Frontier.py --replay frontier_evidence
python CornfieldLabs_Frontier.py --refine frontier_evidence --out frontier_refinement --escalation-budget .25
python CornfieldLabs_Frontier.py --refinement-replay frontier_refinement
```

For a longer test, change `--budget` to `1` or another positive number and use a new output directory. Default (without `--full`) uses two independent walks per size/density cell per split. Full mode uses five. Each walk has two states (root plus 10% clause replacements). Customize non-full mode with `--walks` and `--steps`. `--memory-mb` sets the POSIX worker virtual address-space limit, not a total-machine memory guarantee; Windows does not enforce that POSIX limit. `--max-new 25` checkpoints after at most 25 newly completed rows per phase; continue with exactly the same settings plus `--resume`. Resume checks the input hashes and dependency fingerprints. Keep the original ledgers. No resume for the separate refinement command. Use new directories to avoid overwriting results.

### Mathematical weather

For independent uniform signs s_i in {-1,1}, the violation count of a 3-CNF is

    V(s) = sum_C product_{l in C}(1 - sign(l)*s_abs(l))/8.

The integer Walsh coefficients of 8V give an exact degree-wise energy identity:

    64 Var(V) = sum_{S nonempty} W_S^2.

Repeated pair counts, variable degree and sign balance, approximate elimination width from min-fill, and 24 sampled energy values are diagnostics. Sampled energy does not certify UNSAT. Min-fill width is the width of a particular heuristic ordering, not a proven treewidth minimum. A separate Omega V3 probe is capped at 2,000 diagram nodes and 10,000 work units; it measures projection behavior rather than testing a theorem of the Jones Omega Law.

Each root is uniform random 3-CNF with clause sampling with replacement. Replacing a uniform subset of clauses with fresh independent clauses preserves each marginal distribution, but successive walk states are correlated. Five independent walks per cell per split give ten formulas per cell. Sizes: 40,50,60,70; target clause densities: 3.8,4.26,4.7 (rounded clause counts). No planted assignments or labels are provided to solvers. Engines get identical formulas and resource limits; worker execution order is shuffled. Time includes computation, evidence checking, subprocess startup and result exchange. Native UNSAT replay is distinguished from portable proof verification. All reported accepted decisions in the published experiment had portable RUP evidence or a directly checked model.

Training chooses one endpoint with the largest number of mixed completion pairs in size/density strata, then one signed feature with highest stratified AUC. A one-feature threshold selector is also fitted on training only. Both are frozen before holdout. Permutation testing shuffles whole outcome walks within strata, preserving within-walk dependence. This evaluates a predictor of resource-bounded solver completion, NOT a predictor of mathematical satisfiability. Agent GI independently replays SAT jobs on 20 small formulas and checks them against exhaustive truth; statistical hypothesis generation is performed by Frontier, not by GI.

### Published experiment

* 120 training and 120 primary holdout formulas; eight engines, 1,920 paired trials; 120 actual selector reruns at 0.05 s per route. 512 MiB POSIX worker address-space cap.
* Primary holdout checked completions: CDCL reference 84/120, DPLL 63/120, Architecture V2 60/120, all other routes 0/120. Any-route oracle 94/120. Oracle is retrospective and not a deployable policy.
* Training spectral variance hypothesis for Architecture V2: stratified AUC 0.7934; holdout AUC 0.6441, whole-walk permutation p=0.112 (999 permutations), not confirmed.
* Frozen selector matched-table estimate 88/120 versus fixed training winner 84/120. Actual full-radar selector only 44/120; median radar calculation 31.07 ms. Its overhead is a material cost, not a mathematical obstruction.
* Post-hoc engineering correction computes only the selected repeated-pair feature, with exact agreement on all 240 previous formulas. Median feature cost 0.277 ms on 48 fresh cases; actual selector 30/48 versus fixed CDCL reference 31/48. No demonstrated selector advantage on this third split.
* Targeted 0.25 s escalation on the 26 original holdout failures: 25/26 resolved. The one remaining unresolved case is `holdout-70-298-01-01`. A DIMACS copy is included for future Omega Genesis work. Its truth is not inferred.
* Total: 2,214 solver trials (1,920 + 120 + 96 + 78), 569 accepted decisions replayed (401 models, 168 portable proofs). 288 distinct generated formulas plus 26 escalation reruns. 360 geometry checks and 20 GI controls in a self-test. No detected incorrect decisions or cross-engine disagreements. These are finite tests, not guarantees.

### Evidence and limitations

`evidence/` preserves the initial manifest, training/holdout input JSON, proofs, raw JSONL ledgers, frozen hypothesis and policy, map and original results. `refinement/` preserves a separate manifest, inputs, proofs, raw ledger and summary. `frontier_results.txt` summarizes both. `sources/` contains the final source and dependencies. The initial run was interrupted after 113 training rows; checkpoint support and training-only endpoint selection were added before the holdout because Omega V3 had no mixed completion strata. The solver worker and generator were unchanged. The primary run was completed in three resumed slices. The separate refinement added fast feature evaluation and escalation; final replay handling also supports nested SAT and wide-parity envelopes. The source-change record is preserved. No run against the live GitHub repo or on Android was performed. The experiment uses the project's pure-Python reference CDCL and DPLL, not an industrial solver. Short time budgets, local CPU performance, process overhead, small cell sample sizes, and correlated walks limit generalization. The selector does not establish universal polynomial-time SAT. The Omega projection probe returned UNKNOWN on all 240 primary inputs within its fixed work cap. No universal Omega Law conclusion follows.

The source and evidence can be incorporated into a NEW Freezer archive. Do not change the original historical seal.

**Map the storm. Measure the boundary. Preserve the unknown.**
