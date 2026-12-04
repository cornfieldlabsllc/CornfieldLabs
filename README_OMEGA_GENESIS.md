# 🌽 CornfieldLabs Omega Genesis 1.0
## The Living Mathematical Field

**Discover. Abstract. Create. Reason. Evolve. Verify. Persist.**

Robert W. Jones | CornfieldLabs LLC | December 2026

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0. License: https://polyformproject.org/licenses/noncommercial/1.0.0/. Commercial licensing: CornfieldLabsllc@gmail.com.

## 1. Purpose and distribution

Omega Genesis combines Spectral Intelligence Omega 1.0, Living Spectral Inference and the new self-extending mathematical field in one Python executable. It can discover polynomial operators, certify identities, learn reusable transformations, compose operators, synthesize straight-line algorithms, and maintain a dependency-aware persistent record of both positive and negative mathematical results. The original native engines are embedded as byte-pinned source snapshots. They are not rewritten or replaced. No external proof system, benchmark library, competition platform or language-model API is required.

The 55-layer architecture is a research map with scoped implementations, not a claim that all proposed broad capabilities are complete. This is a formal mathematical research engine, not a demonstrated general-purpose artificial intelligence, universal decision procedure or physical theorem-proving computer.

## 2. Quick start

Python 3.10 or later. Place `CornfieldLabs_Omega_Genesis.py` and the example JSON files together. The mathematical core uses the standard library; physical serial communication requires the optional `pyserial` package and an assembled Pico prototype. Run trusted source only. By default the CLI extracts the pinned native stack into a private temporary directory, which is removed on exit. `--stack` may point to a trusted local stack instead. The existing repository files are not overwritten. `--core-only` disables native integrations.

```bash
python CornfieldLabs_Omega_Genesis.py --help
python CornfieldLabs_Omega_Genesis.py selftest
python CornfieldLabs_Omega_Genesis.py architecture
python CornfieldLabs_Omega_Genesis.py sources
```

Use the same field directory for learning and later reuse. Global options such as `--field`, `--width`, `--stack`, and `--out` precede the command. `--out` refuses to overwrite an existing output. Record hashes are returned in JSON. In the following commands replace `OPERATOR_ID` or `ALGORITHM_ID` with the appropriate `node.sha256` value from your output.

```bash
python CornfieldLabs_Omega_Genesis.py --field knowledge invent factor OMEGA_GENESIS_EXPRESSION.json
python CornfieldLabs_Omega_Genesis.py --field knowledge algorithm OMEGA_GENESIS_EXPRESSION.json
python CornfieldLabs_Omega_Genesis.py --field knowledge execute ALGORITHM_ID OMEGA_GENESIS_ARGUMENTS.json
python CornfieldLabs_Omega_Genesis.py --field knowledge prove OMEGA_GENESIS_IDENTITY.json
python CornfieldLabs_Omega_Genesis.py --field knowledge research --rounds 2 --jobs OMEGA_GENESIS_EXAMPLES.json
python CornfieldLabs_Omega_Genesis.py --field knowledge graph
python CornfieldLabs_Omega_Genesis.py --field knowledge ancestry OPERATOR_ID
python CornfieldLabs_Omega_Genesis.py --field knowledge audit
python CornfieldLabs_Omega_Genesis.py --field knowledge migrate
```

`research --forever` enables unbounded successive search rounds until interrupted or a resource/error condition stops the run. It does not guarantee discovery of every theorem. `classic` exposes the original Omega CLI (for example `python CornfieldLabs_Omega_Genesis.py classic -- selftest`). `extract` writes the eight embedded modules, refuses conflicting existing files and preserves source bytes. For individual first-order jobs use `prove JOB --depth N`; the research queue can continue increasing native search depth across rounds. `verify NODE.json` rechecks a node using the specified field's available verified dependencies. Use `import-legacy DIRECTORY` to import original Omega memory records through the native checker.

## 3. Mathematical foundations

### Spectral deduction and Jones hinge logic

For a Boolean CNF F with m clauses and assignment x, let V_F(x) count violated clauses, H_F(v) count assignments of energy v, and G_F(z) = sum_v H_F(v) z^v. Walsh polynomial multiplication and elimination recover G_F exactly: each clause contributes 1+(z-1)d_C(x), where d_C is the zero-or-one violation indicator; averaging a variable projects onto the modes not containing that variable. Multiplication by 2^n after all eliminations recovers the complete histogram. The native independent truth-table factor checker verifies this calculation.

For the reflected measure B_F = sum_v H_F(v) delta_(m+1-v), the Jones potential S_B(a) = integral (q-a)_+ dB(q) satisfies S_BF(m)=H_F(0)=#SAT(F). For the counterexample formula K = F AND NOT D, F entails D exactly when S_BK(m_K)=0. This is an exact inference coordinate, not an approximate probability or analog threshold. Spectral dominance alone does not imply logical containment of model sets.

The native affine and nonlinear functional compilers preserve model count by reconstructing uniquely determined variables from remaining assignments. A partial defining relation must still retain its constraints in the residual formula; a variable cannot be dropped merely because some assignments have unique extensions. Each native reduction is checked by the original verifier. These methods exploit structure and do not establish universal polynomial complexity.

### Self-extending language

Expressions are inert typed JSON, not executable user-supplied Python. The supported polynomial expression syntax is:

```json
["q", "1/2"]
["v", "x"]
["+", ["v", "x"], ["v", "y"]]
["pow", ["v", "x"], 3]
["call", "VERIFIED_DEFINITION_SHA256", ["v", "x"]]
```

The binary operations `+`, `-`, `*`, and nonnegative integer powers are supported. Constants and evaluations use exact rational arithmetic. Calls refer to previously verified definition records. The producer proposes factoring, simplification, Horner forms and reusable rewrites. The checker expands valid references and independently normalizes both polynomials into monomial/coefficient maps. Equality of the maps proves polynomial identity over the rationals and, by the same coefficient identity, over the reals and complexes. Failure of identity can be demonstrated by an exact rational witness. This does not provide a general transcendental identity prover.

For instance, xy+xz and x(y+z) have identical polynomial normal forms, but the latter can use two arithmetic operations instead of three. Anti-unification extracts recurring expression patterns; only certified identities enter the usable definition library. `compose` builds a new named operator from verified definition references; `transport` substitutes expressions into verified identities and checks the resulting theorem. `algorithm` compiles a candidate into a straight-line register program, and the verifier reconstructs the program expression and checks equivalence to the original. Cost metrics are operation counts, registers and observed rational bit sizes, not universal time-complexity guarantees. Stored learned operators can be reused on new expressions.

### Beyond finite Boolean logic

The typed kernel checks polynomial derivatives and candidate polynomial solutions of first-order differential equations, exact univariate definite integrals, finite differences, geometric series and finite rational quantification. A recurrence certificate proves preservation of a polynomial invariant under its polynomial transition, together with the initial invariant value. Native Omega also supplies summation identities certified by a base case and polynomial difference identity.

For a polynomial conditional result, the certificate proves target = sum_i multiplier_i * assumption_i. Therefore target vanishes whenever all assumption polynomials vanish. The engine does not adopt proposed assumptions as unconditional truths. The continuous cone-density certificate checks a nonnegative-coordinate polynomial expansion on a finite nonnegative interval: nonnegative density implies all stop-loss hinge integrals are nonnegative. This is sufficient, not a complete characterization of the signed continuum cone. The finite topology route verifies graph isomorphism and graph invariants; the finite category route verifies a composition equation of explicitly supplied finite functions. These are initial fragments, not full topology or category theory. The native first-order route is a refutation semidecision for correctly clausified problems and may never terminate on satisfiable theories.

### Living dependency geometry

Every new field record includes a typed job, verdict, evidence, ruleset and explicit dependency identifiers. Its address is SHA-256 of its canonical serialized content. The checker derives dependencies from the job, checks their availability, independently replays the mathematical result, and rejects unsupported schemas. Native proof ancestry exposes supported nested proof objects while primitive native proof steps remain inside the checked certificate. The graph is comprehensive for recorded references and supported native parent types, not for every conceptual influence or every primitive proof step.

Field scanning topologically verifies parent records before children. Missing, malformed, cyclic or invalid parents quarantine all reachable dependent nodes; unaffected independent records remain usable. Records are not silently overwritten. Supported older rulesets are replayed with the current checker and receive immutable migration receipts. Receipts pin the verifier source hash; they are not authority in place of replay. This is a limited schema migration mechanism, not a guarantee of compatibility with arbitrary future verifier designs. The field uses a single-writer filesystem with hard-link support. Back up the directory separately; hashes do not authenticate authorship or prevent deletion.

The autonomous research cycle enumerates increasingly complex polynomial questions and explicit native jobs, checks candidate conclusions, learns operators and preserves refutations. It resumes from durable records and research-stage journals. Its curiosity mechanism is a deterministic increasing-degree schedule, not general learned research judgment. The executive schedules supported tasks, not arbitrary autonomous actions.

## 4. Physical Zero Φ and Traversal Singularity

The embedded Spectral Computer contains a reference design for manually selected mechanically stable detents, independent memory sheets, Pico firmware and a four-channel analog accumulator. The host calculates the weights and exact proof search; the circuit accumulates weighted signals. `physical` without a port reports simulation only. `physical --port /dev/ttyACM0` communicates with the assembled prototype. Extract the firmware and consult `OMEGA_GENESIS_PHYSICAL_GUIDE.md` before wiring. Use only the specified low-voltage USB-powered circuit. Real retention, calibration and noise tests remain unperformed. No analog measurement grants mathematical proof authority.

The operational Traversal Singularity uses computable operator codes, composition and representation pairing, not the set of all endomorphisms of a nontrivial set. The literal unrestricted fixed-point condition would contradict Cantor's theorem. The engine uses finite physical storage and extensible digital records, not literal infinite memory.

## 5. Evidence and reproducibility

`OMEGA_GENESIS_SELFTEST.json` is the saved full internal self-test from the combined engine development. It matches the saved second run byte-for-byte. `OMEGA_GENESIS_PRACTITIONER_SMOKETEST.json` records a new end-to-end test of the accompanying examples: operator invention, algorithm synthesis, research queue, audit and migration. The original engine source was not changed to produce these companion files.

| Test | Recorded result |
|---|---|
| Original affine and functional exact count controls | 180 + 90 |
| Original affine experiment | 128 variables → 8 free dimensions, 256 models |
| Original nonlinear experiment | 70 variables → 6 free dimensions; 64 definitions reused; counts 64 and 32 |
| Original summation identity discovery | 9 identities, 144 finite controls |
| Operator synthesis | arithmetic operation count 3 → 2 for tested expression |
| Exact synthesized expression executions | 100 |
| Polynomial/Walsh/truth-table comparisons | 30 |
| New typed-domain jobs | 12 |
| New graph replay and migration | 38 records, 11 edges, 38 receipts |
| Cascading quarantine | 6 quarantined, 32 independent records survived |
| Original adversarial mutations rejected | 25 |
| New resealed or dependency attacks rejected | 116 |
| Native Agent GI, Oracle, first-order, numbered operator, Ramanujan ledger | PASS in original Omega portion |
| Practitioner examples | 16 verified field records; no pending jobs |
| Physical laboratory validation | NOT_PERFORMED |

These are internal controls, not performance comparisons with other systems or proofs of general scalability. Finite memory, rational coefficient growth, polynomial expansion, Boolean elimination width and undecidability impose real limits. Run untrusted or resource-intensive problems in an externally restricted process. The program is not a security sandbox. Do not interpret a resource failure, an unresolved statement, or a simulation as a proof.

## 6. The 55-layer architecture

The following scope descriptions are generated from the actual executable's `architecture` command.

| # | Architecture | Implemented scope |
|---:|---|---|
| 1 | Spectral Universal Language | typed JSON / rational polynomial AST; native jobs |
| 2 | Living Axiom Geometry | native inclusion-minimal premises / conditional ideals |
| 3 | Spectral Deduction | native Walsh and hinge extinction / certified rewrites |
| 4 | Zero Phi Infinite Memory | append-only digital Field; finite storage |
| 5 | Recursive Abstraction | antiunify, invent, functional quotient |
| 6 | Traversal Singularity | compose named computable operators; native numbered operators |
| 7 | Spectral Induction | native polynomial sums / recurrence preservation |
| 8 | Universal Countermodel Engine | Boolean / exact polynomial grid / finite structures; native GI fragments |
| 9 | Cross-Domain Resonance | Boolean polynomial quotient / Walsh hinge / transport substitution |
| 10 | Spectral Compression Compiler | native affine and nonlinear count preservation / DAG compiler |
| 11 | Mathematical Evolution | evolve candidate factoring / Horner / learned rewrites |
| 12 | Autonomous Research Orchestra | research dovetail / native jobs |
| 13 | HARDY Absolute | native HARDY / independent polynomial normal form |
| 14 | Crucible Infinity | audit resealed forgeries / dependency corruption |
| 15 | Physical Spectral Interface | native device and simulation; not lab validated |
| 16 | Recursive Abstraction Omega | syntactic anti-unification + certified definition |
| 17 | Spectral Operator Genesis | invent / exact identities |
| 18 | Mathematical Evolution Omega | evolve / measured arithmetic and register costs |
| 19 | Cross-Domain Resonance Omega | exact arithmetic-to-Walsh counting bridge / transport / native signed embeddings |
| 20 | Living Mathematical Language | typed call nodes, parameters and checked named definitions |
| 21 | Recursive Operator Composition | compose / nested call references |
| 22 | Axiom Genesis | conditional job verifies proposed sufficient assumptions, no automatic axiom acceptance |
| 23 | Concept Crystallization | antiunify and store verified abstraction |
| 24 | Infinite Dependency Geometry | Field graph for stored records, finite DAG |
| 25 | Cascading Quarantine | Field.scan topological replay |
| 26 | Verifier Migration | append-only replay receipts, supported schema versions |
| 27 | Zero Phi Knowledge Crystals | content-addressed records, immutable publication |
| 28 | Negative Knowledge Memory | REFUTED nodes and exact countermodels |
| 29 | Geometric Knowledge Retrieval | retrieve degree-distribution distance; advisory |
| 30 | Mathematical Ancestry | ancestry graph |
| 31 | Persistent Research Context | persisted records, skip prior generated jobs; no consciousness |
| 32 | Conjecture Genesis | conjectures generator |
| 33 | Theorem Harvest | research and native mine |
| 34 | Proof Reversal | conditional ideal obligations / native axiom deletion; not general backward prover |
| 35 | Missing Lemma Discovery | generated sub-identities / conditional obligations; limited |
| 36 | Autonomous Problem Decomposition | native factor elimination / DAG compile |
| 37 | Counterexample Evolution | grid witness / false conjecture generation |
| 38 | Mathematical Curiosity | novel hash / increasing degree schedule; not learned curiosity |
| 39 | Infinite Research Traversal | unbounded rounds optional; finite stage resources |
| 40 | Spectral Quantification | finite rational domain equality quantifiers / native first-order |
| 41 | Spectral Induction Omega | polynomial invariant preservation / native sums |
| 42 | Spectral Differential Logic | polynomial derivative and ODE candidate checking |
| 43 | Spectral Integral Logic | polynomial definite integrals / convergent geometric series |
| 44 | Spectral Topological Reasoning | finite simple graph isomorphism invariants |
| 45 | Spectral Category Geometry | finite function composition equation |
| 46 | Infinite Cone Reasoning | continuous polynomial density with nonnegative shifted coefficients |
| 47 | Multiscale Mathematical Vision | normal form, evaluation, finite difference and native spectral histogram |
| 48 | Algorithm Genesis | verified straight-line register program |
| 49 | Computational Cost Intelligence | arithmetic operations, registers, observed rational bit sizes |
| 50 | Self-Optimizing Inference | cost-selected certified polynomial algorithms |
| 51 | HARDY Absolute Omega | check_node exact semantics, native HARDY where applicable |
| 52 | Crucible Infinity Omega | Field.audit, adversarial selftest |
| 53 | Traversal Singularity Omega | nested macros, composition; not all endomorphisms |
| 54 | Physical Zero Phi Interface | native Pico protocol; manual physical writing; simulation |
| 55 | Spectral Executive Intelligence | research scheduler; no general intelligence guarantee |

## 7. Research lineage and companion files

The design draws on Jones's Foundations of the Spectral Computer (DOI 10.17605/OSF.IO/4VPUF), The Jones Spectral Order Cone (10.17605/OSF.IO/YZ6HT), Beyond the Jones Spectral Order Cone (10.17605/OSF.IO/CWBZF), Zero Φ Driftless Architectures and the Geometry of Persistence, Zero Φ geometric memory, and the actual embedded CornfieldLabs source lineage. Walsh analysis, polynomial normalization, Herbrand grounding, resolution, graph invariants and standard algebraic identities are established mathematical techniques; this implementation does not assert exclusive priority over them.

The release manifest gives SHA-256 hashes and byte sizes of the distributable files. The embedded-source manifest separately identifies the original eight snapshots. For routine GitHub publication the combined `.py`, this README, example files and evidence are sufficient; the full ZIP is provided for convenience. Original engines are still recoverable by `extract`.

CornfieldLabs — Where computational ideas grow. 🌽
