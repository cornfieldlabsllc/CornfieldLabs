# CornfieldLabs Coloring Equilibrium Pi (Π)
## Essential Geometry

Find the obstruction before constructing the entire elimination trace.

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

### Installation

Keep the three Python files together, with their original names. Python 3.9+; standard library only. No existing CornfieldLabs module needs to be changed.

```sh
python CornfieldLabs_Equilibrium_Pi_Audit.py
python CornfieldLabs_Equilibrium_Pi_Audit.py --large --out pi_evidence
python CornfieldLabs_Coloring_Equilibrium_Pi.py solve graph.json proof.json
python CornfieldLabs_Hardy_Pi.py verify graph.json proof.json
```

Graph format: `{"n":4,"edges":[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]}`. Vertex labels are integers from 0 to n-1. Undirected simple graphs only. Repeated edges are normalized. The SHA-256 digest binds the normalized graph (including n) rather than the original byte serialization.

### Exact reductions

1. Delete vertices of current degree at most two, recording their remaining neighbors. Every proper three-coloring of the reduced graph extends in reverse deletion order, because at most two colors are forbidden at each removed vertex. The resulting 3-core is therefore 3-colorable if and only if the input is.
2. Decompose the 3-core into biconnected edge blocks (including bridges). The graph is 3-colorable if and only if each block is 3-colorable: the block-cut incidence forest permits consistent color permutations at the single shared articulation vertex of each successive block. This proof also covers disconnected inputs. An uncolorable block is itself an obstruction in the original graph.
3. Search the induced neighborhood of each hub for an odd cycle. In a proper three-coloring of the wheel, its rim can use only the two colors different from the hub. This is impossible for an odd cycle. A triangular rim is the special case K4. Extra edges cannot invalidate this obstruction.
4. Try bipartite and greedy constructive coloring of each block. For remaining blocks of bounded size, use a saturation-guided complete case split with a node budget. An exhausted budget returns UNKNOWN, not UNSAT.
5. On a small refuted block, greedily try deleting edges while retaining a checked-by-construction refutation tree. If all single-edge deletions of the final obstruction are colorable, attach their explicit colorings. Hardy independently checks each of those colorings. This proves inclusion-minimality by edge deletion, NOT minimum cardinality among all possible obstructions.

The structural reductions use established graph theory. Fixed scan, block-size and search-node budgets yield polynomially bounded work, but not universal completeness. The unrestricted case-split search can be exponential. No claim of P=NP or of a complete polynomial-time solver is made.

### Portable evidence: coloring-pi-v1

* SAT: full coloring checked directly against every normalized input edge.
* UNSAT, odd-wheel: a hub and an ordered odd rim. Hardy checks every spoke and rim edge.
* UNSAT, tree: explicit input-edge subset and a recursive case split. At each node Hardy derives the allowable colors from the already assigned neighbors and checks exactly one child per allowable color, in ascending color order. A leaf must have no allowable colors. A full assignment cannot be a valid refutation leaf.
* Optional deletion_models: one full model of the obstruction with each edge removed, aligned with the ascending core-vertex list and sorted core-edge list. These witnesses certify edge-minimality.

Hardy Pi has no solver imports. It does not run the discovery heuristic or search for a proof. The solver shares its graph normalization and invokes it before saving CLI evidence. Strict JSON loading rejects duplicate keys and nonfinite constants. No comprehensive resource-exhaustion or security guarantee is claimed.

### Actual local results (two audit runs)

* 2,200 exhaustive labeled graph comparisons (orders zero through five; same exhaustive set in each run).
* 1,200 additional random small graph comparisons against an independent fixed-order oracle.
* 3,675 verified decisions across the complete audits: 2,787 SAT and 888 UNSAT, including repeated controls, archived inputs and structured experiments.
* 143 verified edge-minimality witnesses, including repeated and relabeled graphs.
* 660 corrupted evidence tests rejected. Two deliberately restricted runs returned UNKNOWN.
* All 15 archived Delta frontier graphs certified by six-edge K4 obstructions. Two had been marked unresolved at width eight in Delta's archived report. In a fresh Delta replay one remained UNKNOWN; the other returned UNSAT. Pi refuted both without branching.
* Delta's 101,001-vertex, 201,001-edge contradiction: 100,997 vertices peeled, 7 charged neighborhood scan operations, no search nodes, 162-byte certificate (excluding trailing newline).
* A connected 50,011-vertex, 90,020-edge graph with 10,000 bipartite blocks and one hidden Mycielski obstruction: no vertices peeled, 20-edge minimal obstruction isolated, 2,255-byte certificate, 682 search nodes including minimization and witness production, 0.401 s solver time; 0.132 s separate verifier time.
* An added edge in the 11-vertex Mycielski graph is removed by minimization, leaving a verified 20-edge obstruction.

See pi_results.txt and pi_holdout.txt for individual run data. Times are machine-dependent. File sizes in the reports exclude the final newline. The optional `--delta-dir` flag runs against an unpacked Delta directory containing `frontier` and `evidence`; copies of those inputs and the resulting Pi certificates are included in this archive. The embedded block families are deliberately constructed, not random general-graph scaling tests.

### Limits and next project

The solver materializes the graph, uses a bounded core search, and does not implement spectral prioritization. `polynomial-only-control.graph.json` (the Mycielski graph) returns UNKNOWN when scan and core-search limits are zero. No universal core-size or discovery-time theorem has been established. Proof verification is polynomial in the supplied proof and input sizes, not a proof that every graph has a short certificate. Move to the Evidence Freezer to preserve the entire research sequence, including these unresolved controls and the Delta replay discrepancy.
