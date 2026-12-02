# CornfieldLabs Coloring Equilibrium X

Adaptive Boundary Geometry | Hardy Boundary

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

## Installation

Place `CornfieldLabs_Coloring_Equilibrium_X.py`, `CornfieldLabs_Hardy_Boundary.py` and optionally `CornfieldLabs_Equilibrium_X_Audit.py` in the repository root. No existing files are replaced. Python standard library only. This version works on graph JSON, not arbitrary CNF. The new evidence format is `coloring-equilibrium-x-v1`; use Hardy Boundary to verify it. Original Hardy and Hardy Guard are unchanged.

```sh
python CornfieldLabs_Equilibrium_X_Audit.py
python CornfieldLabs_Coloring_Equilibrium_X.py solve equilibrium_x_evidence/crown-100-2450.graph.json answer.json --no-twins
python CornfieldLabs_Hardy_Boundary.py verify equilibrium_x_evidence/crown-100-2450.graph.json answer.json
```

Run the audit without Python's `-O` flag. Inputs have the form `{"n":3,"edges":[[0,1],[1,2],[0,2]]}`. Vertices are numbered from zero; self-loops are rejected rather than supported as input. Duplicate edges are normalized. No valid certificate is written on UNKNOWN (use a fresh output name; an existing file is not removed).

## Exact geometry

The original Equilibrium materializes allowed tuples of a boundary. X instead represents relations by reduced ordered ternary decision diagrams (MDDs). For each vertex u, it conjoins only factors involving u and projects their conjunction R by computing `R[u=0] OR R[u=1] OR R[u=2]`. Nonincident factors remain untouched. This preserves feasibility, and the retained bucket conjunctions recover a full coloring in reverse order. Variables no longer present in any factor can be assigned an arbitrary color before reverse recovery. Identical diagram nodes are shared exactly. No color repair or recursive branching over complete assignments is used in this route. The default adaptive elimination order chooses the smallest union of actual incident factor supports, rather than a conservative fill graph. Diagram coordinate order is fixed by quotient labels; `--ordering natural` is another elimination strategy.

False-twin compression precedes elimination by default: nonadjacent vertices with identical open neighborhoods can be merged. The quotient is a retract: the projection maps all original edges to quotient edges, and one representative per class gives a subgraph realizing every quotient edge. Consequently three-colorability is equivalent in both directions. Use `--no-twins` to disable this route and test symbolic projection itself.

## Independent evidence

SAT evidence contains the full original coloring. UNSAT evidence contains the representative mapping, reduced ordered diagram nodes, and a trace of AND, restriction and OR results for each elimination. Hardy Boundary imports no solver. It verifies the retraction, node ordering and uniqueness, reconstructs original edge-factor references, and checks local operation identities by recursively comparing the supplied diagram cofactors. It accepts only a trace ending in the constant false relation. In particular a changed hash is not the only line of defense: altering a premise and recomputing the hash does not make a false trace valid.

This is a separate Python checker, not a mechanically verified implementation. It does not emit RUP, and the original Hardy cannot read this format. Large or adversarial certificate files can require substantial memory; hardened untrusted-input resource isolation is not implemented.

## Complexity and scope

With maximum allocated diagram nodes D, each cached binary operation explores at most O(D^2) operand pairs; restriction has at most O(D) states for a fixed coordinate and color. The independent checker memoizes triples of supplied diagram references, so local binary checks have at most O(D^3) distinct states per operation kind. Graph preprocessing, support scans, trace management and reverse recovery also have polynomial bounds in n, m, D and the specified work cap. A polynomial upper bound on all needed intermediate diagrams and a polynomial-time construction would imply a polynomial-time decision procedure. No such universal bound is established; reduced diagrams can be exponential, and ordering matters. Defaults cap allocated nodes at 100,000 and counted work at 2,000,000. A budget or Python recursion-limit failure yields UNKNOWN. The work counter is an abstract count, not wall-clock time or a RAM limit.

## Reproduction

The audit checks every labeled simple graph of 0 through 5 vertices (1,100 graphs, each with and without twin reduction), 400 random small graphs against a separate exact search oracle, and structured high-width examples. Larger random frontier cases are not pre-labeled; completed decisions are checked by Hardy Boundary. There are 2,612 verified decisions, 5 UNKNOWN (including two deliberately tiny budget controls), and 112 rejected evidence corruptions. No incorrect decision was detected. The prior 44-vertex archived input was also rerun directly against Equilibrium 1.0 and X; see `comparison_results.txt`. These two comparison cases are additional to the main audit totals.

See `evidence/equilibrium_x_results.txt` for measured local times, counts, and diagram statistics. The 1,100-vertex Mycielski blowup has 200,000 edges but a quotient of just 11 vertices. The crown graph with 100 vertices has 2,450 edges, no twin reduction, and a peak actual boundary of 49; the 80-vertex planted graph reaches width 55. Both return directly checked complete colorings. These are selected structured demonstrations, not representative performance estimates. Three random frontier graphs hit the default node cap and are retained for further investigation. No universal polynomial-time coloring theorem or worldwide novelty claim is made. The components combine established decision-diagram, variable-elimination and graph-retraction mathematics in a new CornfieldLabs extension.
