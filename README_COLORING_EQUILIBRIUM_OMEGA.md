# CornfieldLabs Coloring Equilibrium Ω

**Representation Closure: change the mathematical representation, not the truth.**

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

## Purpose

Equilibrium Ω is a standalone graph-level three-colorability engine. It complements Equilibrium X, which uses ternary decision diagrams. Ω switches between palette constraints, independent graph factors, and Boolean implication graphs. It uses bounded exhaustive palette branching only when the polynomial reductions cannot finish. It does not import X or the original SAT engines and does not replace them.

The two runtime modules are `CornfieldLabs_Coloring_Equilibrium_Omega.py` and `CornfieldLabs_Hardy_Omega.py`. Put both in the same directory. No third-party packages are required. The audit is optional.

## Mathematical rules

1. Color symmetry: for any edge uv, a proper three-coloring can be permuted so u has color 0 and v has color 1. The chosen edge is recorded.
2. Propagation: a singleton palette {c} excludes c from every active neighbor. An empty palette is impossible.
3. Witness-preserving peeling: if a vertex has strictly fewer remaining neighbors than available colors, every feasible coloring of the residual graph extends to that vertex. Remove it and reconstruct in reverse order. Singleton neighbors were already accounted for by propagation.
4. Factorization: disconnected residual graph components are independent. A contradiction in any induced residual subset is sufficient for UNSAT.
5. Boolean representation: a two-color palette has exactly two choices, represented by complementary literals. For adjacent vertices sharing color c, the simultaneous choice of c is forbidden. Each such exclusion yields two directed implications. If a literal reaches its complement and the complement reaches it, there can be no satisfying assignment. A satisfiable all-two-palette residual is reconstructed from strongly connected component ordering. A contradictory two-palette subgraph also refutes a mixed-palette residual; a satisfiable proper subgraph is not a global SAT proof.
6. Exhaustive split: when reductions stall, choose a vertex dynamically and consider every remaining color. All branches must refute to certify UNSAT. A single valid model is enough for SAT. Reuse cached refutations for identical labeled residual palette states.

Together these rules preserve feasibility. The standalone verifier independently checks a model against all original edges, or replays the symmetry, propagation, deterministic peeling, factor restriction, implication paths and complete branch coverage in an UNSAT certificate. It imports no solver. It binds evidence to a canonical graph digest. The format is `coloring-omega-v1`. It is separate from Hardy Boundary and does not yet produce RUP evidence or accept arbitrary CNF formulas.

## Usage

Graph JSON uses zero-based vertices, e.g. `{"n":4,"edges":[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]}`. Graphs are simple and undirected. Repeated edges are normalized.

```
python CornfieldLabs_Coloring_Equilibrium_Omega.py solve graph.json proof.json
python CornfieldLabs_Hardy_Omega.py verify graph.json proof.json
python CornfieldLabs_Coloring_Equilibrium_Omega.py solve graph.json proof.json --states 10000 --work 5000000
python CornfieldLabs_Equilibrium_Omega_Audit.py --out omega_evidence --prior prior_frontiers
```

The last command reproduces the archived-input experiments if the four graphs in `prior_frontiers` (included in the evidence ZIP) are present. Omit `--prior` for the generated-only audit. Exit codes: solve 0 verified decision, 2 UNKNOWN; verify 0 accepted, 1 rejected. Invalid input may raise an error in the solver CLI.

## Actual local experiment

- 1,100 exhaustive labeled graphs of order 0 through 5, and 500 random graphs of order 6 through 13, compared with independent exact oracles.
- 1,627 independently verified decisions in the complete audit, including 15/15 fresh random frontier graphs and all four archived X frontier graphs.
- Three previously unresolved X graphs now have verified UNSAT certificates (382, 169 and 239 compact JSON bytes).
- A 1,011-vertex graph with a 1,001-vertex odd cycle was refuted with one state, one Boolean switch and no exhaustive palette branching.
- Mixed-palette obstruction and independent-component factor tests passed.
- 83 deliberately corrupted certificates rejected.
- Three UNKNOWN outcomes: two deliberate budget tests and one planted 400-vertex graph (known SAT from construction). No incorrect verdict detected.

See `evidence/omega_results.txt`, `baseline_results.txt`, and `replay_results.txt` for the actual recorded outcomes. Timing is machine-dependent. The baseline was rerun with the original X default limits; its allocation budget and Ω's work budget are not equivalent units, so this is not a controlled speedup ratio.

## Complexity and remaining obligations

Without exhaustive splitting, the implemented propagation, peeling, factorization and implication routines run in polynomial time; the SCC computation itself is linear in implication-graph size. If the number of explored states is polynomial, total work is polynomial (each state has polynomial processing cost). However, the number of distinct residual palette states can grow exponentially. A bounded search is not a complete decision procedure when it may return UNKNOWN. Removing the bounds makes the underlying finite search mathematically complete, not necessarily polynomial-time, and the implementation has practical recursion/resource limits. The 400-vertex control illustrates this distinction. The work counter is an operation proxy, not a precise CPU or memory bound. Proofs are nested trees, not a fully shared serialized proof DAG. No universal representation-size theorem, adaptive MDD reordering, general affine/nonlinear substitution, or full security audit is claimed. Existing source files are unchanged.
