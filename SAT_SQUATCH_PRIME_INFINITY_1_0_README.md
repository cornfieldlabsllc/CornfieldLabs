# SAT-SQUATCH PRIME ∞ 1.0: The Living Mathematics
## Complete Practitioner Edition | CornfieldLabs LLC

Copyright 2026 Robert W. Jones / CornfieldLabs LLC. SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0. AI-assisted development; inherited notices and third-party licenses remain applicable. Commercial licensing / collaboration: CornfieldLabsllc@gmail.com. Research lineage: *Foundations of the Spectral Computer*, DOI 10.17605/OSF.IO/4VPUF.

PRIME ∞ 1.0 is the first public-version designation of the consolidated OMEGA development lineage. The final Sparse Industrial extension is the executable base, already including OMEGA 1.0 and OMEGA 2.0. No earlier payload is appended a second time. The numerical results below are historical development measurements, not fresh PRIME performance claims. Its original 1,434 restoration files remain unchanged. The standalone entry point adds a native sparse producer to the shared proof DAG, a direct sparse structural lane, stronger representation transport, a bounded proof converter and an evaluation harness. The original 2.0 controller is available as `frozen-2.0`; the original 1.0 controller is available through `legacy`. No neural models or third-party SAT solvers are required to build the sparse native lane.


### Quick start

Use Python 3.10+ on Linux or Google Colab, with a C++17 compiler for the native lanes.

```bash
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py --version
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py --help
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py verify-sources
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py sparse-self-test
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py inventory
```

`inventory` displays the inherited OMEGA inventory; `kernel-inventory` and `sparse-inventory` describe the additions. `extract` restores the readable source tree to `SAT_SQUATCH_PRIME_INFINITY_workspace` by default; `--workspace PATH` selects another location. The `legacy` and `frozen-2.0` commands preserve the earlier controller entry points, not standalone sealed copies for formal comparisons. Use the original archived standalone files for those comparisons. Historical filenames, report schemas, proof tags and copyright notices are intentionally retained. `--profile research` is the default, while `--profile industrial` applies the external proof-verification gate for UNSAT.

The harvest becomes the seed. The seed becomes the harvest.

### 1. Native sparse arithmetic

The C++17 kernel operates on sorted nonzero coefficient vectors over GF(2), GF(3), GF(5) and GF(7). A row addition merges sparse supports and cancels zero coefficients, then normalizes the first nonzero coefficient to one. It uses sparse pivot lookup and reverse substitution, with finite step and retained-term budgets. It emits row-combination traces rather than granting itself proof authority. Python recreates each combination and submits it to the existing checked fact DAG. The native producer can be wrong or incomplete without granting an unchecked SAT or UNSAT verdict. The default sparse lane also retains a fully verified Boolean model requirement. Sparse elimination can still suffer fill-in; no general polynomial bound or universal fast SAT claim is made.

### 2. Representation transport

The common fact database still supports CNF clauses, integer inequalities, modular equations and bounded Boolean relations. New checked transports are:

- Explicit full parity encodings to GF(2), with recognition of supports up to 16 variables by default. The proof checker verifies the full explicit encoding rather than trusting a label. This is not a general compact parity-recognition algorithm.
- Signed exactly-one constraints (a demand clause with all pairwise exclusions) to any of the four supported fields. In the full agenda, opposing integer inequalities can also be transported into the new fields.
- Modular equations to Boolean units or contradiction by exact reachable-residue dynamic programming. The verifier tracks possible residue sets in O(p * support) arithmetic operations rather than enumerating all Boolean assignments. The producer probes a limited number of positions per row.
- Existing integer and modular proof rules, Boolean relations and verified proof programs remain available. The historical relation width remains eight; this extension does not claim to unify every historical subsystem or support arbitrary fields.

### 3. Proof conversion

A verified UNSAT DAG can be translated into ordinary addition-only reverse-unit-propagation clauses (DRUP, a subset of DRAT). The converter emits CNF encodings of intermediate supported facts and derives them from their parent encodings using local RUP or binary case splitting. The resulting proof is independently replayed by a separate CNF-only implementation using hints to prior clauses. Each hint is a valid subset of the full formula, so the produced sequence is a genuine RUP derivation. The actual emitted text is checked against the replayed hint sequence. The same RUP steps are exported in VeriPB 3.0 syntax following the inherited native `pb_lift` representation.

Files: `certificate.json` (shared DAG), `proof.hints.json` (hinted RUP replay), `proof.drup` (standard addition-only proof), `proof.pbp` (VeriPB RUP encoding). Conversion may grow exponentially with local support; width, proof step and time limits cause abstention. External format/tool compatibility still requires running the upstream checker. In the industrial profile, UNSAT is not published from the new lane without successful external checker exit and the expected success marker. An internal check is not a substitute. No external DRAT-trim or VeriPB binary was available during this validation; no formal competition eligibility is claimed.

### 4. Run

Use Python 3.10+ on Linux / Colab, with `g++` supporting C++17. The original native industrial build still needs its existing dependencies. The following examples assume the single-file release is in the current directory; `prime_infinity.py` is the equivalent readable dispatcher in the extracted source archive.

```bash
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py sparse-self-test
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py sparse-inventory
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py sparse-build
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py verify-sources
```

`--workspace PATH` must precede the command. Use a new output directory for each run. The first build is cached by native source hash. `solve` tries the new sparse structural lane and falls back to the retained OMEGA 2.0 portfolio. `native-kernel-solve` activates native arithmetic and broader transport inside the original full shared inference agenda, while `sparse-solve` isolates the structural lane. `--primes 2` can focus an explicitly affine Boolean benchmark; `--primes 3` can focus a known ternary counting family. Do not tune on an evaluation holdout when making a fair general-purpose solver comparison. The direct scaling experiments deliberately selected fields matching the fixture families and are not blind competitions.

```bash
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py solve input.cnf --out run1 --seconds 60
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py native-kernel-solve input.cnf --out run2 --seconds 60
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py sparse-solve input.cnf --out run3 --seconds 90 --profile industrial --veripb /path/to/veripb
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py verify input.cnf run1/sparse/certificate.json
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py convert-proof input.cnf run1/sparse/certificate.json --out converted --width 10 --seconds 60
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py verify-rup input.cnf converted/proof.hints.json
```

An independently supplied `--drat-trim /path/to/drat-trim` may be used in the industrial profile in place of VeriPB. Trust only a checker executable you have independently obtained and validated. Standalone native compilation and source restoration have overhead; CLI budgets include subprocess work after restoration, whereas direct scaling times below exclude CLI startup and restoration. Linux per-process address-space limits are not aggregate process-tree memory limits. Memory, time and width guards intentionally permit UNKNOWN.

### 5. Evaluation results

Fresh self-test: 220 arbitrary small CNFs checked against exhaustive enumeration. The structural lane returned 178 verified verdicts, 42 UNKNOWN, no incorrect verdicts; 160 UNSAT DAGs converted and replayed. All four fields produced independently replayed contradictions and RUP conversions on dedicated fixtures. A nine-variable parity encoding was recognized and converted. A rehashed invalid modular proof, altered RUP hints and changed formula were rejected. A deliberately inadequate conversion-width budget abstained. The full shared agenda exercised native arithmetic and returned a checked contradiction. A fresh standalone restoration verified all 1,434 original files. The industrial profile returned UNKNOWN on a checked contradiction when no external verifier was supplied, and accepted a checked SAT model.

Direct synthetic scaling campaign (field selected by fixture; timings are single-run, not general-purpose comparisons):

| Case | Variables | Clauses | Verified verdict | Solver + DAG replay | RUP proof steps | Total with export/replay |
|---|---:|---:|---|---:|---:|---:|
| XOR ring, GF(2) | 10,000 | 20,000 | UNSAT | 2.290 s | 19,999 | 3.636 s |
| Exactly-one ring, GF(3) | 10,000 | 40,000 | UNSAT | 2.727 s | 159,963 | 8.342 s |
| XOR recurrence, GF(2) | 50,000 | 199,995 | SAT | 9.036 s | n/a | 9.276 s |
| XOR ring, GF(2) | 50,000 | 100,000 | UNSAT | 9.434 s | not attempted | 9.502 s |

The 100,000-variable planned test did not finish before the execution environment interrupted the campaign; it has no recorded verdict. The 50,000-variable contradiction was DAG-replayed in memory but its full certificate was not retained by the original scale script. The 10,000-variable proofs and 50,000-variable SAT certificate are included in the source evidence. The direct scale script is provided to reproduce these and larger trials.

A separate preliminary CLI pilot of the default-field sparse lane versus the retained 2.0 route used eight-second internal budgets and included startup/verification overhead. Only three complete paired results were recorded before interruption: 1,000-variable XOR ring (3.594 vs 3.947 s, both UNSAT), XOR recurrence (3.189 s SAT vs 9.086 s UNKNOWN), exactly-one ring (4.295 vs 4.412 s, both UNSAT). A subsequent 10,000-variable sparse CLI attempt was UNKNOWN under its short budget. These pilot rows were collected before the final compact certificate writer and timeout-handling change; they do not establish a general speed advantage. The baseline route was the retained OMEGA 2.0 producer in the extended program, not a separately launched sealed original file. For a formal comparison use `--baseline-file` to point to the original 2.0 standalone.

### 6. Industrial benchmark harness

```bash
python CornfieldLabs_SAT_SQUATCH_PRIME_INFINITY_1_0.py sparse-benchmark --out benchmark1 --sizes 1000 10000 50000 --seconds 60 --baseline-file CornfieldLabs_SAT_SQUATCH_OMEGA_2_0.py
```

Add `--inputs /path/instance1.cnf /path/instance2.cnf` for independently obtained DIMACS files and `--kissat /path/to/kissat --cadical /path/to/cadical --drat-trim /path/to/drat-trim` for public comparators. The optional public solver adapters assume executable versions accepting `solver input.cnf proof.drat`; check your selected versions' command lines. A model or externally accepted proof is required for credit from a comparator. `results.json` records input hashes, size, status and wall time for completed pairs. Use identical hardware, time limits, input corpus, independent proof verification, fixed configuration and preferably multiple repetitions. The current report is structured synthetic scaling, not official industrial benchmark results. The environment had no installed Kissat, CaDiCaL, DRAT-trim or VeriPB and direct network DNS resolution failed, so no external tool performance or industrial competition score is claimed.

The harvest becomes the seed. The seed becomes the harvest.
