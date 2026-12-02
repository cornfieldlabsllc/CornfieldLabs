# CornfieldLabs Computational Architecture

**Complete 1.2.0 — Genesis Edition**  
Robert W. Jones | CornfieldLabs LLC | December 2026

*Recognize. Discover. Refract. Refactor. Compress. Substitute. Project. Reconstruct. Verify. Persist.*

CornfieldLabs is a standalone experimental mathematical computing architecture for Boolean satisfiability (SAT), spectral compression, nonlinear functional closure and mathematical verification. It brings together 14 preserved research modules, including 12 selectable SAT engines, in one readable Python file.

The guiding objective is to discover the mathematical structure of a problem before searching its possibilities: preserve logical information, eliminate unnecessary dimensions, retain factorization, and verify the resulting decisions.

## Quick start

Requires **Python 3.10 or newer**. No third-party Python packages are required.

Download `CornfieldLabs.py` and run the following commands from its directory:

```bash
python CornfieldLabs.py list
python CornfieldLabs.py --help
```

To try a small example, save the following as `problem.cnf` (DIMACS CNF format):

```text
p cnf 3 3
1 -2 3 0
-1 2 0
-3 2 0
```

Solve it with the default engine, Omega V3, and save the result:

```bash
python CornfieldLabs.py solve problem.cnf --out result.json
python CornfieldLabs.py verify problem.cnf result.json
```

## Included research modules

| Engine or module ID | Capability |
| --- | --- |
| `spectral-v1` | Original spectral relaxation |
| `spectral-research` | Energy-signature diagnostics |
| `sat-v2` | Incremental violation energy and pure XOR recognition |
| `sat-v3` | Mixed affine compression and 2-SAT |
| `sat-v31` | Uncapped affine traversal |
| `architecture-v1` | Unified exact fallback and evidence ledger |
| `architecture-v2` | Adaptive proof graphs and persistent memory |
| `omega-v1` | Affine obstruction projection and fusion |
| `omega-v2` | Factorized decision diagrams |
| `omega-v3` | Automatic coordinate layout and adaptive projection (default) |
| `agent-gi11` | Mathematical discovery and verification kernel |
| `omega-prism` | Nonlinear spectral quotients |
| `omega-prism-pinned` | Affine pinning without interaction-bucket expansion |
| `omega-genesis` | Guarded nonlinear functional closure (experimental draft) |

The spectral research toolkit and Agent GI are supporting modules rather than selectable SAT engines. All 14 modules are embedded as readable source, with SHA-256 integrity checks. These hashes detect source changes; they are not digital signatures.

## The evolution of Omega

**Omega Closure** represents forbidden solution regions geometrically and eliminates coordinates through exact projection.

**Factorized Geometry** retains shared representations instead of expanding every interaction.

**Adaptive Coordinate Geometry** discovers coordinate layouts and selects elimination directions using residual structure.

**Omega Prism** extends coordinate elimination to arbitrary binary vector directions. For a Boolean function $F$ and a direction $d$ over the binary field,

$$
Q_dF(x)=F(x)\lor F(x+d).
$$

**Omega Genesis** investigates nonlinear functional dependencies through guarded substitution. If $H(y,0)\land H(y,1)=0$, define $D(y)=H(y,0)\lor H(y,1)$ and $h(y)=H(y,1)$. Then

$$
\exists_t\left(H(y,t)\land F(y,t)\right)=D(y)\land F(y,h(y)).
$$

The research objective is to discover such dependencies, preserve factorized circuits during substitution, and determine whether a universal polynomial bound on representation size and computational work can be established.

## Choose an engine

```bash
python CornfieldLabs.py solve problem.cnf --engine architecture-v2
python CornfieldLabs.py solve problem.cnf --engine omega-prism
python CornfieldLabs.py solve problem.cnf --engine omega-prism-pinned
python CornfieldLabs.py solve problem.cnf --engine omega-genesis
```

Run Genesis without its default resource caps (may consume substantial time and memory):

```bash
python CornfieldLabs.py solve problem.cnf --engine omega-genesis --options '{"uncapped":true}'
```

Compare selected engines:

```bash
python CornfieldLabs.py compare problem.cnf --engines sat-v31 architecture-v2 omega-v3 omega-prism
```

Use an explicit engine-specific resource budget:

```bash
python CornfieldLabs.py solve problem.cnf --engine omega-v3 --options '{"max_nodes":50000,"max_work":1000000}'
```

Options vary by engine and are not global time or memory limits. Comparing all engines can be expensive.

## Verification and reproducibility

```bash
# Run the bundled integration test suite
python CornfieldLabs.py selftest --out selftest.json

# Invoke the embedded Agent GI kernel
python CornfieldLabs.py gi-check problem.cnf

# Run the original native research experiments
python CornfieldLabs.py native omega-prism probe
python CornfieldLabs.py native omega-genesis selftest
python CornfieldLabs.py native omega-genesis probe

# Recover the individual original source files
python CornfieldLabs.py export sources
```

The unified solver returns JSON-compatible records with the engine name, source hash, input hash, verdict, model (when satisfiable), native evidence and elapsed time.

- `SAT`: a satisfying assignment is returned and checked against the input.
- `UNSAT`: the selected engine reports an exact contradiction; use `verify` to replay the applicable evidence.
- `UNKNOWN`: the engine did not reach a decision within its applicable search or representation limits. This is not an unsatisfiability result.

Some contradiction checks repeat the original computation or share its underlying implementation. They are not all independently formalized proof checkers.

## Python API

```python
from CornfieldLabs import solve, verify, engine

clauses = [[1, 2], [-1, 2]]
n = 2

result = solve(clauses, n, version="omega-v3")
print(result["verdict"])
print(result["model"])
assert verify(clauses, n, result)

# Access an individual historical implementation
native = engine("architecture-v2")
print(native.solve([[1]], 1))
```

## Research lineage

- Foundations of the Spectral Computer — [DOI: 10.17605/OSF.IO/4VPUF](https://doi.org/10.17605/OSF.IO/4VPUF)
- Zero Phi and the Geometry of Persistence
- Jones Omega Law and Traversal Singularity
- Jones Spectral Order Geometry
- Spectral SAT and Agent GI
- Omega Closure, Omega Prism and Omega Genesis

## Research status

The architecture is an experimental platform for investigating universal polynomial-time SAT. The universal compression bound remains a research objective, not an established theorem. Exact engines may require exponential resources, and budgeted or heuristic engines may return `UNKNOWN`. The Genesis module is preserved as a draft; its solver and benchmark suite were not executed during this integration. The default engine remains Omega V3. Historical source and notices are preserved; established mathematical methods are used alongside the project's experimental extensions.

## Repository files

```text
CornfieldLabs/
├── CornfieldLabs.py   # Complete architecture and embedded source modules
├── LICENSE            # Software licensing terms and required notice
└── README.md          # Documentation
```

## License and commercial inquiries

Copyright © 2026 Robert W. Jones and CornfieldLabs LLC.

SPDX-License-Identifier: `PolyForm-Noncommercial-1.0.0`

The software is licensed under the [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0). See [LICENSE](LICENSE) for the required notice and applicable terms. Noncommercial research, use, modification and redistribution are permitted subject to the license. Uses outside its permissions require separate authorization.

**Commercial licensing and research collaboration:** CornfieldLabsllc@gmail.com

---

**CornfieldLabs LLC — Eliminate dimensions, preserve information, verify conclusions.**
