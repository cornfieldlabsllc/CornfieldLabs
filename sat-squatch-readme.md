# SAT-SQUATCH 13.0: The Living Intelligence

**Public Research Edition | CornfieldLabs LLC | Robert W. Jones | December 2026**

> Mathematics that discovers mathematics.  
> Algorithms that invent algorithms.  
> Proof techniques that generate proof techniques.  
> Research that learns from failure and regenerates itself.  
> The harvest becomes the seed. The seed becomes the harvest.

SAT-SQUATCH is a certified regenerative mathematical computing architecture for Boolean satisfiability (SAT). It combines native C and C++17 computational engines with Python research orchestration, mathematical representation discovery, executable vocabulary generation, persistent inference programs, and independent certificate verification.

The central research objective is to make mathematical knowledge both an instrument and a product of computation. Instead of relying solely on a fixed repertoire of solving methods, the architecture can generate, check, retain, and reuse mathematical definitions and inference programs. When a particular mathematical representation becomes computationally expensive, the research field can investigate alternative representations.

## Download and explore

- [Complete public research ZIP](./CornfieldLabs_SAT_SQUATCH_13.0_Public_Research.zip): source distribution, mathematical memory, documentation, and integrity records.
- [Complete plain-text source edition](./CornfieldLabs_SAT_SQUATCH_13.0_Public_Research_FULL.txt): all public release files in a single readable text document. Select **Raw** on GitHub if the preview is unavailable.

The plain-text edition is a reference document, not a standalone executable. Extract the ZIP to build and run the system. The public edition does not include third-party benchmark corpora, benchmark caches, historical answer files, private checkpoint databases, or separately licensed executables.

## Release at a glance

| Component | Quantity |
|---|---:|
| Physical source and patch lines | 69,162 |
| Source and patch files | 184 |
| Public distribution files | 286 |
| Original source files preserved byte-for-byte | 183 |
| Native executables built during release validation | 12 |
| Independently checked mathematical definition records | 581 |
| Distinct relation predicates | 407 |
| Independently checked general proof programs | 50 |
| Newly generated proof programs in the adaptive study | 44 |
| Third-party executables distributed | 0 |
| Benchmark caches distributed | 0 |

Source counts include inherited implementations, generated native variants, historical experimental source, comments, blank lines, and a patch. They do not represent a count of unique algorithms or exclusively human-authored code.

## Mathematical architecture

| Subsystem | Function |
|---|---|
| Jones Living Relation Language | Generates executable finite relation definitions and corresponding English descriptions. |
| Hereditary proof programs | Generalizes supported deductions into reusable inference templates and checks their semantics before admission. |
| Zero Phi persistent memory | Preserves research knowledge and supports mathematical inheritance. |
| Jones Spectral Order Geometry | Compares observed computational loss distributions to inform strategy selection. |
| Mathematical archaeology | Recognizes concealed algebraic, graph, cardinality, and arithmetic structure in Boolean formulas. |
| Representation Forge | Constructs supported alternative mathematical representations and tests their usefulness. |
| Native sparse inference | Performs resolution, propagation, elimination, and proof-program application. |
| Symbolic compression | Uses shared decision structures to reduce the cost of selected relational representations. |
| Global contradiction reasoning | Searches for incompatible mathematical bounds and produces certificates in supported cases. |
| Arithmetic reconstruction | Recognizes supported gates, carry relationships, and multiplier encodings. |
| Regenerative research field | Records experiments, generates definitions and inference programs, and applies verified discoveries to subsequent research. |
| Independent verification | Checks satisfying assignments against the original formula and validates supported UNSAT certificates using an external proof checker. |

The distribution preserves original CornfieldLabs modules including Agent GI, Omega Genesis, Hardy, the Ramanujan Protocol, the Tomorrow Engine, and Zero Phi, together with the Version 12 experimental source history. These modules have distinct roles and are not all executed in every solving mode.

## Mathematical foundations

The regenerative research principle can be expressed schematically as

$$
\mathcal M_{n+1}=\mathcal M_n\cup\operatorname{Verify}\bigl(\operatorname{Invent}(F_n,\mathcal M_n)\bigr).
$$

Here, $F_n$ is the current formula and $\mathcal M_n$ is the accumulated mathematical repertoire. Admission requires the appropriate semantic checks. A valid new definition or inference program is not necessarily a globally novel theorem, nor does it necessarily improve solving performance.

For spectral strategy selection, the architecture uses a discrete stop-loss reserve inspired by the Jones Spectral Order Cone:

$$
S_{Y-X}(a)=\sum_i\left[(y_i-a)_+-(x_i-a)_+\right],\qquad (t)_+=\max(t,0).
$$

For paired computational losses, nonnegative reserves at every threshold support an empirical increasing-convex order comparison. This guides strategy evaluation; it is not a proof of universal computational contraction or a replacement for logical certificate verification.

The Jones Living Relation Language can form executable relational compositions, for example

$$
W(z_1,z_2)=\exists x\,[P_1(x,z_1)\land P_2(x,z_2)].
$$

Definitions carry precise semantics and English translations. Composition can continue across research generations, subject to resource limits and supported foundational operations.

## Experimental evidence

Historical Version 12 development identified cases in which concealed mathematical structure allowed a substantially more direct solution:

- **ais8:** reconstructed opposing cardinality constraints, $98\leq\sum_{i=1}^{113}x_i\leq97$, with an independently verified UNSAT proof.
- **Carry Bits Fast 12:** recovered an integer multiplication equation and reconstructed a satisfying Boolean assignment.
- **Four ternary systems:** reconstructed finite-field equations over $\mathrm{GF}(3)$ and independently checked their assignments.
- **Extended-budget Harvest 03 case 41:** an inherited native engine solved a previously unresolved formula with 248,213 variables and 803,227 clauses in approximately 68.35 seconds of native solving time. The result was independently checked.

The completed Harvest 03 adaptive study recorded the following historical measurements:

| Metric | Frozen baseline | Adaptive research |
|---|---:|---:|
| Industrial formulas evaluated | 50 | 50 |
| Independently verified SAT | 3 | 3 |
| Independently verified UNSAT | 5 | 5 |
| Complete verified solutions | 8 | 8 |
| New proof programs | 0 | 44 |
| New relation definition records | 0 | 581 |
| Adaptive mathematical experiments | Not applicable | 393 |
| Cross-problem applications of newly generated programs | Not applicable | 38 |
| Vocabulary reuse events | Not applicable | 27 |

The additional extended-budget solution is separate from the frozen/adaptive comparison. Development across Harvests 01 and 02 produced 35 cumulative verified solutions out of 100; those results combined multiple targeted research attempts. Neither result is a standardized head-to-head championship score.

The adaptive study demonstrated mathematical generation, independent semantic validation, and cross-problem transfer, but **did not increase the complete solved count** relative to its frozen baseline. Historical runs also differed in execution schedules, and six recovered experiments lacked complete timing information.

## Build and run

Requirements: Linux or a compatible Colab environment, Bash, Python 3.10+ (3.11+ for the benchmark harness), GCC and G++ with C++17 support, and an independently installed VeriPB 3.0.2 checker for UNSAT verification. No external SAT solver is required for the core. Independent tools must be obtained separately under their own licenses; see `THIRD_PARTY_NOTICES.md` inside the ZIP.

From the extracted public release directory:

```bash
bash build.sh
python3 verify_public_memory.py
export SQ13_VERIPB=/absolute/path/to/veripb
SQ13_SECONDS=120 SQ13_MEMORY_MIB=3000 ./run.sh /absolute/path/input.cnf /absolute/path/output_directory
```

The solver returns exit code `10` for SAT, `20` for UNSAT, and `0` for UNKNOWN. The short allocation above is a suggested local smoke test, not the full championship budget.

### Benchmark evaluation

```bash
python3 -u bench13.py /path/to/inputs --out /path/to/fresh_results --seconds 120 --memory-mib 3000
```

### Persistent mathematical research

```bash
SQ13_SEQUENTIAL=1 ./research.sh /path/to/inputs --out /path/to/fresh_field --checker /path/to/veripb --timeout 15 --research-seconds 60 --memory-gib 3 --rounds 1
```

Set `--rounds 0` for open-ended foreground research. To enable optional concurrent wind research, install DRAT-trim separately, omit `SQ13_SEQUENTIAL=1`, and pass `--drat /path/to/drat-trim`.

Research mode imports the full 50-program and 581-definition memory. The isolated championship-oriented profile instead uses the six original release seeds, disables historical replay and new cross-instance writable learning, and uses the V13 isolated supervisor with later experimental operators. The preserved research field is based on V11 with the V13 memory importer. The two modes are intentionally distinct.

## Championship research profile

Version 13 includes a competition-oriented `build.sh` and `run.sh` interface, native C/C++ kernels, an isolated execution supervisor, a default internal time budget of 4,995 seconds, and a default memory allocation of 30,000 MiB. Strict aggregate memory enforcement requires external operating-system controls.

The design targets the resource conditions used by the 2026 SAT Competition. Full 2027 eligibility, the official container and formal proof-checking qualification, and a controlled full-budget comparison against championship solvers remain outstanding. The research release is not an official competition entry or a claim of championship superiority.

## Verification and reproducibility

The public packaging validation recorded:

- 12 native executables successfully built and subsequently removed from the distribution.
- 50/50 general proof programs independently checked.
- 581/581 relation definition records independently checked.
- Synthetic SAT model verification and unit and nonunit UNSAT proof checks passed.
- Research memory import, benchmark launcher, and source integrity checks passed.

See the following files inside the extracted ZIP:

| File | Purpose |
|---|---|
| `README.md` | Release-specific operating instructions |
| `LICENSE.txt` and `NOTICE` | Copyright and applicable licensing terms |
| `THIRD_PARTY_NOTICES.md` | Independent tool licenses and dependency boundaries |
| `AI_DISCLOSURE_V13.md` | Draft human and AI contribution disclosure for author review |
| `provenance/PUBLIC_SOURCE_PROVENANCE.json` | Original source fingerprints and public packaging lineage |
| `provenance/PUBLIC_RELEASE_VALIDATION.json` | Release validation results and measured source counts |
| `provenance/SAT_SQUATCH_12_Adaptive_Final_dictionary.md` | Machine-generated mathematical dictionary |
| `provenance/SAT_SQUATCH_12_Adaptive_Final_summary.json` | Historical adaptive study statistics |
| `SHA256SUMS.txt` | Full public distribution integrity inventory |
| `V13_SOURCE_SHA256.txt` | Benchmark source integrity seal |

The public release was validated through local synthetic packaging tests; its historical industrial results were not rerun as part of the packaging validation. Archived experimental scripts are preserved as source snapshots, without their original private inputs or checkpoints.

## Licensing and attribution

**Robert W. Jones | CornfieldLabs LLC | Copyright 2026.**

CornfieldLabs-authored files are offered under the [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/), subject to its terms and required notices. This is a source-available noncommercial research release, not an unrestricted open-source license.

Established mathematics and independently licensed external tools are not claimed as exclusive CornfieldLabs intellectual property. AI assistance contributed to implementation, integration, experimentation, and documentation; the draft disclosure inside the archive describes the known contribution boundaries. A complete quantitative authorship ledger is not available. The technical licensing review does not constitute legal clearance or a worldwide novelty determination.

For commercial licensing, research collaboration, or technical inquiries: **CornfieldLabsllc@gmail.com**.

Suggested citation: Robert W. Jones and CornfieldLabs LLC, *SAT-SQUATCH 13.0: The Living Intelligence, Public Research Edition*, December 2026.

Repository: [CornfieldLabs](https://github.com/cornfieldlabsllc/CornfieldLabs)

---

## The Living Mathematics

Mathematics that discovers mathematics.  
Algorithms that invent algorithms.  
Proof techniques that generate proof techniques.  
Research that learns from failure and regenerates itself.

**The harvest becomes the seed. The seed becomes the harvest.**

🌽 **CornfieldLabs: Where computational ideas grow.**
