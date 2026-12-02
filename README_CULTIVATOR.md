# CornfieldLabs Cultivator 1.4.0

Robert W. Jones | CornfieldLabs LLC | December 2026

Cultivator is a new, optional research layer above the original Genesis 1.2 core and the separate Orchestra 1.3 add-on. None of the existing files needs to be deleted, edited, or replaced. Python 3.10+; no third-party packages.

## Installation

Keep these files together in the repository root:

```text
CornfieldLabs.py
CornfieldLabs_Orchestra.py
cornfieldlabs_proof_checker.py
CornfieldLabs_Cultivator.py     # NEW
README_CULTIVATOR.md            # NEW
README.md
README_ORCHESTRA.md
LICENSE
```

The new source and guide are the only mandatory additions. Optional examples and experiment records are provided in the practitioner archive. The historical source files must be the original modular releases.

## Research directions and implemented mechanisms

| Direction | Current implementation |
|---|---|
| Automated algorithm discovery | Bounded candidate resolution and failed-literal learning; three-policy recipe tournament; frozen calibration choice |
| Persistent mathematical memory | Content-addressed verified decision and clause archive; cross-instance proposals rechecked before use |
| Complexity microscope | Dependency profile and budgeted greedy elimination fill, with order-specific frontier width |
| Mathematical compiler | Signed Boolean wires, constant folding, complement/identity simplification, shared gates, exact CNF encoding |
| Evidence-first AI | External JSON clause proposals admitted only by independent reverse unit propagation; failed proposals remain unproved |
| Spectral computer | Seeded digital simulation of noisy quantized violation energy; exact witness checking |
| Optimization laboratory | Circuit satisfiability and allowed-slot/conflict scheduling feasibility; original-domain SAT witnesses checked |
| Discovery network | File-based portable proof exchange and revalidation; no network server or executable plugins |
| Nonlinear compression | Reuse of the existing Omega/Prism/Genesis engines through Orchestra, plus circuit sharing |
| Universal SAT research | Fixed-budget frontier experiments and source-bound benchmark records; no general complexity theorem |

## Operations

```bash
python CornfieldLabs_Cultivator.py selftest --trials 150
python CornfieldLabs_Cultivator.py cultivate problem.cnf --archive evidence --out result.json
python CornfieldLabs_Cultivator.py verify problem.cnf result.json
python cornfieldlabs_proof_checker.py problem.cnf result.json
python CornfieldLabs_Cultivator.py microscope problem.cnf
python CornfieldLabs_Cultivator.py simulate problem.cnf --steps 400 --bits 8 --noise 0.01
python CornfieldLabs_Cultivator.py lab --count 18 --out recipes.json
python CornfieldLabs_Cultivator.py cultivate problem.cnf --recipe recipes.json
python CornfieldLabs_Cultivator.py frontier --out frontier.json
python CornfieldLabs_Cultivator.py manifest
```

The `--exact-only` option skips Orchestra's native solver subprocesses and uses its exact certificate-producing fallback. `--work` and `--seconds` bound instrumented Orchestra solving; discovery and archive verification have separate limits and those options are not global wall-clock or hard memory limits. The optional simulation has its own step budget. The default discovery policy is `short` for experimentation; `--policy none` disables internally generated clauses, but accepts externally supplied proposals if they pass checking. `--recipe` can select the policy from a prior calibration report. It does not execute code from the report.

### AI research interface

Supply a JSON list of candidate clauses, for example `[[2],[-3,4]]`:

```bash
python CornfieldLabs_Cultivator.py cultivate problem.cnf --proposals proposals.json
```

An AI or a human can generate candidates. No language model API is called. Each accepted clause must be a RUP consequence of the formula and previously verified clauses. A rejected clause may be true but not established by the checker. A final SAT or UNSAT result has independently checked CNF evidence; unresolved results are not certified.

### Portable research memory

Each saved archive entry contains the normalized input, a verified decision, and a sequence of checked clauses. Its filename is the SHA-256 digest of its contents under canonical JSON serialization. Share that JSON file with a collaborator, who can run:

```bash
python CornfieldLabs_Cultivator.py import-evidence shared_entry.json evidence
```

Files are rechecked before importing and using them. Transferred clauses are only proposals until verified against the new formula. The library examines a bounded number of files and rejects oversized or over-budget entries. Hashes identify content, not authors or authenticated execution. There is no distributed network protocol.

### Boolean compiler

Save `circuit.json`:

```json
{"inputs":2,"gates":[["and",1,2],["and",1,2],["xor",3,4]],"output":-5}
```

Inputs are numbered from 1; gate outputs follow sequentially. Negative wire references mean logical negation. Supported gates are `const` (integer 0 or 1), `not`, `and`, `or`, `xor`; gate inputs refer to earlier wires only. The output is required to be true. The example folds the repeated AND and the XOR of identical wires, preserving the output for every original input assignment.

```bash
python CornfieldLabs_Cultivator.py circuit circuit.json --out circuit_result.json
python CornfieldLabs_Cultivator.py verify-domain circuit_result.json
```

### Scheduling

Save `schedule.json`:

```json
{"slots":3,"allowed":[[0,1],[1,2],[0,2]],"conflicts":[[0,1],[1,2],[0,2]]}
```

Jobs and slots are zero-indexed. Each job gets exactly one allowed slot; conflict pairs cannot share a slot. This is a feasibility adapter, not a general scheduling optimizer.

```bash
python CornfieldLabs_Cultivator.py schedule schedule.json --out schedule_result.json
python CornfieldLabs_Cultivator.py verify-domain schedule_result.json
```

Domain-level verification rebuilds the encoding using the same compiler/adapter. The CNF evidence is independently checked, and SAT assignments are also checked against the original domain. UNSAT depends on the encoding's mathematical correctness; the compiler is not formally verified.

## Experimental record

150 seeded small-formula instances were tested with all three discovery policies: 450 complete decisions matched exhaustive truth references. The compiler passed 2,400 exhaustive fixed-input projection comparisons (optimized and unoptimized encoding). 150 digital simulation trials checked every reported SAT model. Both SAT and UNSAT examples passed in the circuit and scheduling domains. Archive reuse, corrupted evidence rejection, invalid cross-problem fragment rejection, invalid proposal rejection, bounded discovery and budget exhaustion passed. The CLI also exercised a real Orchestra subprocess and independent standalone proof checking.

The recipe lab used 18 calibration and 18 holdout cases, with three policies on each (108 total runs). All decisions matched exhaustive references. On this small workload the no-discovery policy won the calibration by work count and also had the lowest work on holdout. Learning extra clauses is not a free optimization. The benchmark uses only Orchestra's exact fallback so native solver startup is not mixed into recipe comparisons. Traced Python memory is not whole-process RSS; counted operations are not a complete bit-cost model. The frontier probe tested five random formulas from 8 to 32 variables, all with verified SAT witnesses. That does not establish scalability, superiority, or universal polynomial-time SAT.

## Scope and research status

This release supplies experimental implementations of all ten proposed research directions, not their ultimate forms. The learning policies are fixed, independently implemented combinations of established logical rules; arbitrary autonomous algorithm invention, universal nonlinear compression, physical hardware, distributed collaboration infrastructure, and general-purpose optimization remain open development objectives. Exact reasoning can still require exponential time. The existing source hashes are preserved and the manifest reports the precise files used.

## Licensing

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0. See the existing repository LICENSE. Commercial licensing: CornfieldLabsllc@gmail.com.

**Discover. Challenge. Verify. Remember. Cultivate.**
