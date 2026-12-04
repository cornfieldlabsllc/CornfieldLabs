# CornfieldLabs Living Harvest 1.0
## The autonomous research subsystem for Omega Genesis

**Discover. Abstract. Create. Reason. Evolve. Verify. Persist.**

> The harvest becomes the seed. The seed becomes the harvest.

Robert W. Jones | CornfieldLabs LLC | December 2026

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0. [License](https://polyformproject.org/licenses/noncommercial/1.0.0/). Commercial licensing: CornfieldLabsllc@gmail.com.

## 1. One subsystem, fifteen engines

Living Harvest consolidates the complete fifteen-engine CornfieldLabs research sequence into one Python distribution. It is an additive subsystem for Omega Genesis, not a replacement of that core. The original fifteen source files are embedded byte-for-byte, with their names, independent interfaces, copyright notices, and verification mechanisms preserved. Engine 15 remains the integrated research coordinator; the new launcher provides a single entry point for all fifteen engines.

The combined subsystem contains **6,481 source lines**, including **6,191 lines of original engine source**. The original sources are stored as readable Python byte literals, one literal per original line, and reconstructed exactly in a private temporary directory. No source is downloaded from the Internet. This preserves each native module's `__file__` identity, source fingerprints, import behavior, and worker subprocess entry points. The temporary stack is cleaned up on normal exit; persistent research data is stored separately in the working directory or an explicitly selected field.

The subsystem contains no external proof system, benchmark platform, language-model API, or competition platform. The launcher and core formal routines use the Python standard library. Optional physical communication retains the original hardware and serial-library requirements. No existing CornfieldLabs source file is modified.

## 2. Architecture

| Engine | Architecture | Implemented research scope |
|---|---|---|
| 01 | Mathematical Genesis | Discover polynomial operations, certify identities and generalize parameterized families. |
| 02 | Algorithm Genesis | Synthesize and compose addition-chain algorithms over associative operations. |
| 03 | Hidden Structure | Recover Walsh translation symmetry, quotient dimensions and independent spectral blocks. |
| 04 | Mathematical Civilization | Federate native verified records, track dependencies and preserve generations. |
| 05 | Eternal Research | Schedule persistent research tickets, advance search depth and resume interrupted work. |
| 06 | Negative Knowledge | Preserve exact counterexamples, transfer witnesses and certify finite-observation obstructions. |
| 07 | Cross-Domain Resonance | Connect binary codes, graph constraints, Fourier duality and Jones hinge inference. |
| 08 | Mathematical Regeneration | Detect missing expected records, quarantine dependent conclusions and recover verified archives. |
| 09 | Spectral Cognition | Identify Boolean polynomial laws by active symbolic experiments and revise inconsistent hypotheses. |
| 10 | Spectral Circuit Genesis | Factor and compress structured Boolean circuits with exact equivalence checks. |
| 11 | Mathematical Language Genesis | Discover reusable hierarchical mathematical definitions through structural abstraction. |
| 12 | Mathematical Incarnation | Generate proof-carrying rational polynomial software and derivative programs. |
| 13 | Mathematical Immortality | Preserve content identities, migrate supported archives and stabilize retrieval. |
| 14 | Cognitive Matter | Error-correcting geometric selection, simulated analog accumulation and optional physical interface. |
| 15 | Intelligence Compounding | Coordinate the other fourteen engines and compare learned versus fresh computation across generations. |

These are scoped, executable mathematical research mechanisms. Their names express the broader research vision, not established unrestricted intelligence, consciousness, general mathematical novelty, or infinite physical resources.

## 3. Mathematical principles

### Spectral inference and structural compression

For a Boolean constraint system F with violation energy V(x), its histogram H(v) determines the exact spectral generating polynomial G(z) = sum_v H(v) z^v. The original spectral inference architecture represents these distributions through exact arithmetic and Walsh transformations. Its decisive Jones hinge coordinate satisfies S_B(m) = H(0), where B places mass H(v) at m+1-v. A logical conclusion follows when the counterexample formula has zero satisfying assignments. Engine 03 additionally finds the span of the nonzero Walsh frequencies: translation along its orthogonal complement preserves energy, making the appropriate quotient exact. Engine 07 derives a dual code representation for binary affine constraint systems, recovering the complete energy distribution by summing the Fourier transform over the orthogonal code. These are structure-dependent reductions, not universal polynomial-time algorithms.

### Discovery and algorithm composition

Engine 01 generates and verifies supported polynomial laws, including associative operations of the form x star_t y = x + y + txy. Engine 02 uses verified associativity to construct reusable addition-chain algorithms. Composition A_b(A_a(x)) = A_ab(x) holds for repeated associative operations on the same element. The resulting algorithms can be independently checked without treating their producer as a trusted authority.

### Persistent mathematical integrity

The knowledge field grows by admitting checked records and retaining their dependencies. Historical content identifiers bind serialized records to their bytes; native replay establishes mathematical validity in the supported certificate language. Hashes alone do not establish truth, authorship or authenticity. Keep trusted external head hashes and backups. When evidence is missing or invalid, dependencies are quarantined until they can be verified again. Engine 13 preserves mathematical identities across supported archive-schema migrations. Engine 08 provides redundant digital recovery carriers inspired by Field Bound Documents and predictive absence detection inspired by THE AXIS. Similarity, confidence and analog readings never independently authorize a proof.

### Intelligence compounding

Engine 15 compares accumulated knowledge with a fresh instance solving the same structured tasks. Its operation savings are reported separately from experimental query counts, representation size, and other computational measures. The formal correctness requirement is unchanged by whether knowledge is reused. No general speedup follows from the reported experiments.

## 4. Install and operate

Use Python 3.10 or later. Place these two files in the same directory:

```text
CornfieldLabs_Omega_Genesis.py
CornfieldLabs_Living_Harvest.py
```

The existing Omega Genesis release is the only separate Python source required for the integrated digital research workflow. The launcher pins that exact release by SHA-256 and refuses a different core. If Omega Genesis resides elsewhere, use `--omega /path/to/CornfieldLabs_Omega_Genesis.py` before the command. The pin is recorded in `LIVING_HARVEST_MANIFEST.json`. Upgrading the core requires an intentional compatibility review and requalification, not bypassing the pin.

Inspect the embedded engines and source integrity:

```bash
python CornfieldLabs_Living_Harvest.py list
python CornfieldLabs_Living_Harvest.py check
python CornfieldLabs_Living_Harvest.py selftest
```

`check` requires no Omega Genesis file; it validates the embedded hashes and compiles all fifteen sources. `selftest` additionally checks the pinned core, verifies extraction, runs all fifteen native help interfaces, and executes Engine 15's full native integrated self-test, including deterministic replay. It is not a rerun of every individual historical engine self-test.

Run three generations and independently replay the results:

```bash
python CornfieldLabs_Living_Harvest.py --field my_harvest run --rounds 3
python CornfieldLabs_Living_Harvest.py --field my_harvest audit
python CornfieldLabs_Living_Harvest.py --field my_harvest audit --replay
```

Run successive generations until interrupted or an error or resource condition stops the process:

```bash
python CornfieldLabs_Living_Harvest.py --field my_harvest run --forever
```

Keep the same `--field` directory to resume from previously committed state. The `run` and `audit` commands accept `--anchor HASH` to check a separately retained head hash, and `--out new_report.json` to write JSON without overwriting an existing report. Continuous mode explores the native integrated research program and its task families; it is not a guarantee of indefinitely improving performance, unique discoveries or resolution of arbitrary open problems.

### Individual engine access

The original command-line arguments pass through unchanged after `engine NUMBER --`. Inspect any engine before submitting its native jobs:

```bash
python CornfieldLabs_Living_Harvest.py engine 1 -- --help
python CornfieldLabs_Living_Harvest.py engine 1 -- discover --radius 1
python CornfieldLabs_Living_Harvest.py engine 2 -- learn 15 255 3825
python CornfieldLabs_Living_Harvest.py engine 3 -- example
python CornfieldLabs_Living_Harvest.py engine 5 -- --root observatory init --demo
python CornfieldLabs_Living_Harvest.py engine 5 -- --root observatory run --rounds 1
python CornfieldLabs_Living_Harvest.py engine 14 -- encode 7
python CornfieldLabs_Living_Harvest.py engine 15 -- architecture
```

Native arguments such as `--field`, `--world`, `--root`, and `--out` have their original meanings and placements. The wrapper's own `--field` controls the top-level Engine 15 `run`/`audit` commands only. Use each native engine's help for input schemas and options. Some individual commands operate on their own research directories rather than the integrated Engine 15 field. Explicit native `--stack` or `--source` overrides are not attested by the wrapper's embedded-source pins; only use trusted compatible code.

### Recover original modules

```bash
python CornfieldLabs_Living_Harvest.py extract original_engines
python CornfieldLabs_Living_Harvest.py extract complete_stack --with-omega
```

Extraction recreates the original files without overwriting conflicting targets. Identical existing files are accepted. `--with-omega` copies the verified companion core as well. This is useful for source inspection and individual development. There is no need to extract the sources manually to use the integrated subsystem.

### Use as a Python module

```python
import CornfieldLabs_Living_Harvest as harvest

print(harvest.check_sources())
result = harvest.run_engine(15, ["architecture"], capture_output=True)
result.check_returncode()
print(result.stdout)

with harvest.materialized_stack() as stack:
    # Original native source files exist at stack for this context only.
    print(stack / harvest.MANIFEST[1]["filename"])
```

Importing the launcher does not launch research or create a persistent field. Native subprocess execution is intentional, so standalone entry points and source fingerprints remain intact. The interface is a subsystem API, not a rewrite that merges all fifteen global namespaces into a single process.

## 5. Verified release evidence

The combined release was tested directly using the embedded sources and the pinned Omega Genesis companion.

| Release check | Observed result |
|---|---:|
| Original engine source pins verified | 15/15 |
| Original engine sources compiled | 15/15 |
| Byte-identical extraction | 15/15 |
| Native CLI help checks | 15/15 |
| Refusal of conflicting extraction | PASS |
| Omega Genesis core pin | PASS |
| Native Engine 15 self-test | PASS |
| Native engines exercised within Engine 15 | 14/14 |
| Native research generations | 3 |
| Native integrity attacks rejected | 4/4 |
| Native full deterministic replay | PASS |
| Comparison with original Engine 15 report | Exact JSON equality |
| Clean-directory run with only the two Python files | PASS |
| Separate invocation resumes committed generation | PASS |
| Independent cross-process replay of two generations | PASS |
| Physical laboratory validation | NOT_PERFORMED |

The fresh combined-package test report is `LIVING_HARVEST_SELFTEST.json`. The clean-directory experiment is `LIVING_HARVEST_SMOKETEST.json`. The original fifteen evidence reports are retained separately in the release ZIP under `evidence/original/`; they are historical reports, not fifteen newly repeated individual runs.

### Measured compounding in the integrated experiment

| Repeated associative-operation target | Fresh algorithm cost | Learned algorithm cost |
|---|---:|---:|
| 15 | 5 | 5 |
| 255 | 14 | 10 |
| 3825 | 18 | 15 |
| Total | 37 | 30 |

The operation-count reduction is 7/37, about 18.92%, on these three tasks. The federated verified records grew from 17 to 22 to 26. Held-out expression encoding reduced 290 raw nodes to 90 nodes before additional learning in later rounds. Dictionary costs are recorded separately; compiled arithmetic costs matched the fresh compiler in these comparisons. Reuse of a previously learned symbolic oracle removed new oracle queries under the experiment's unchanged-oracle assumption. These are reproducible internal controls and not broad speed, energy, or AI superiority claims.

## 6. Boundaries, integrity and maintenance

The release preserves the supported mathematical fragments of the fifteen original engines. It does not solve all mathematical statements, establish P = NP, resolve the Collatz conjecture or the Riemann hypothesis, or guarantee unbounded improvements. Physical geometry and analog behavior remain reference-design and simulated results until measured on assembled hardware. The optional hardware interface requires the original low-voltage Pico setup and appropriate firmware; see the Omega Genesis physical guide.

Only execute trusted code and jobs. Temporary extraction and worker subprocesses are architectural isolation, not a security sandbox. Finite CPU, memory, disk, integer precision costs, and proof-search complexity remain relevant. Back up persistent research fields and preserve external anchors. Requalification is necessary after a verifier or source change. Existing native records and pins are preserved intentionally; do not rewrite hashes merely to force an incompatible update to pass.

## 7. Release contents

- `CornfieldLabs_Living_Harvest.py`: the single fifteen-engine subsystem.
- `README_LIVING_HARVEST.md`: this practitioner guide.
- `LIVING_HARVEST_MANIFEST.json`: subsystem source hash, pinned core hash, original source hashes, and companion evidence hashes.
- `LIVING_HARVEST_SELFTEST.json`: fresh native integrated self-test.
- `LIVING_HARVEST_SMOKETEST.json`: independent two-file deployment and restart/replay test.
- `evidence/original/`: original fifteen engine evidence reports (ZIP only).

For GitHub, publish the subsystem alongside the existing Omega Genesis core. The core is intentionally not duplicated in the subsystem ZIP. The earlier individual engines remain recoverable from the embedded sources and do not need to be uploaded separately.

## 8. Research lineage

The architecture builds upon the CornfieldLabs Spectral Computer, Jones Spectral Order Cone, Zero Φ, The Geometry of Persistence, Field Bound Documents, THE AXIS, Agent GI, HARDY, Spectral Oracle X, Living Spectral Inference, Spectral Intelligence Omega and Omega Genesis. It incorporates standard mathematical tools such as rational polynomial identities, addition chains, Walsh analysis, binary linear algebra, error-correcting codes and content-addressed archives. The integration is the research contribution presented here; historical priority over those standard mathematical ingredients is not asserted.

The harvest becomes the seed. The seed becomes the harvest.

CornfieldLabs — Where computational ideas grow. 🌽
