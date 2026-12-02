# CornfieldLabs Coloring Equilibrium Δ
## Computational Singularity

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

**Keep only the information the decision requires.**

Delta is a decision-only experiment: it preserves three-colorability and
constructs a coloring or derives a contradiction. It does **not** preserve the
minimum recoloring barrier or the transition geometry studied by Xi and Theta.
It complements those engines rather than replacing them.

### Files and operation

Copy the three Python files into the same directory. Python 3.9+; standard
library only. Existing CornfieldLabs files are not modified.

```sh
python CornfieldLabs_Equilibrium_Delta_Audit.py
python CornfieldLabs_Equilibrium_Delta_Audit.py --large --out delta_evidence
python CornfieldLabs_Coloring_Equilibrium_Delta.py solve graph.json proof.json
python CornfieldLabs_Hardy_Delta.py verify graph.json proof.json
```

Graph input is a JSON object such as `{"n":3,"edges":[[0,1],[1,2],[0,2]]}`.
Vertices are zero-based. Simple undirected graphs only; duplicate edges are
normalized. Initial colors and hierarchy metadata, if present, are ignored:
Delta binds the certificate to the canonical graph, not a starting coloring.
The default live boundary limit is six, adjustable up to eight. The default
canonical-row budget is 2,000,000. An exceeded limit produces UNKNOWN, not an
UNSAT declaration. For a full elimination proof instead of the sliced proof:

```sh
python CornfieldLabs_Coloring_Equilibrium_Delta.py solve graph.json full.json --full-trace
```

Disable factor splitting with `--no-split` and retained-boundary contextual
simplification with `--no-context` for ablation. No solver imports are needed
by Hardy Delta. The solver uses canonical color patterns; the checker checks
local steps by independent labeled enumeration, sharing graph parsing and
hash conventions. A SAT certificate is an explicit coloring verified directly.

### Exact decision preservation

Write the constraint system at a vertex u as

    F = H(B,Y) ∧ ∧_j f_j(u,B).

Let P(B) = ∃c in {0,1,2}: ∧_j f_j(c,B). Then ∃u F = H ∧ P. Let C be the
conjunction of all retained factors whose scopes lie within B. If replacement
factors R_i satisfy

    C(B) => [P(B) <=> ∧_i R_i(B)],

then substituting them for the bucket preserves the decision and permits
witness recovery in reverse elimination order. If P holds on every assignment
satisfying C, no replacement is necessary. If C ∧ P is impossible, the empty
relation is a contradiction. Otherwise the implementation tries projections
on smaller scopes, accepting their conjunction only when it is exactly
equivalent on C; if insufficient it retains the full projected relation.
This is a local, exact test, not a claim of minimum possible representation.

Color permutations preserve all these relations. For a nonempty w-vertex
boundary, the number of equality patterns with at most three classes is
(3^w+3)/6. The empty boundary has one pattern. One representative per pattern
suffices for projection. Reconstruction assigns an available actual color,
checking the original bucket rather than choosing a representative blindly.

### Proof slicing

The default UNSAT certificate traces the provenance of derived factors back
from the empty relation. Only original edge premises and derivation steps
needed by that dependency DAG are retained. Each step lists earlier premise
indices and new factors on a bounded boundary. Hardy checks that every
assignment satisfying the listed premises satisfies the derived factors,
including every color of the eliminated vertex. Therefore each factor is a
logical consequence of the input graph. An empty factor proves UNSAT.
Slicing need not be a minimum unsatisfiable core. The full trace alternative
checks exact local existential equivalence relative to retained context.
Both formats use `coloring-delta-v1`, with distinct exact key sets; the
SHA-256 digest binds the canonical graph to the proof.

### Complexity statement and counterexample

For a fixed live boundary cap w, the algorithm performs at most n vertex
eliminations. Each replacement uses at most 2^w factors, each with a bounded
number of equality patterns. It maintains at most O(m+n*2^w) distinct factor
allocations, and local enumeration, indexing, heap maintenance and provenance
processing take polynomial work in the explicit graph size. Thus it is a sound
polynomial-time partial decision procedure. It is complete on graphs for which
its chosen elimination order always stays within the cap and row budget is
adequate. No theorem says that all graphs admit such an order.

In particular, all 2-degenerate graphs are constructively three-colorable:
remove any vertex of degree at most two, then restore it in reverse order
using a color different from its at most two surviving neighbors. Delta erases
each such bucket without creating any new constraint. Subdivide every edge of
K_p and attach a private triangle at every original vertex. The resulting
non-bipartite graph is 2-degenerate, but has a K_p minor, so its treewidth is at
least p-1. Delta uses width at most two on this family. This illustrates that
semantic elimination width can be much smaller than graph treewidth. It is
an application of established graph degeneracy and variable elimination,
not a claim of a new universal graph theorem.

A degree-three star illustrates a necessary higher-arity relation: eliminating
its center excludes exactly the boundary pattern in which all three neighbors
have distinct colors. Every binary projection is universal. Consequently
binary factorization alone cannot represent this particular projected relation.

### Executed experiments

Primary seed 20261202 and second seed 20261203. Each audit compares every
labeled graph on zero through five vertices (1,100 graphs), plus 1,000 random
graphs on six through thirteen vertices, against independent backtracking.
The 4,200 comparisons include repeated small exhaustive graphs across seeds.

- 3,179 verified SAT, 1,006 verified UNSAT, 15 UNKNOWN at width six.
- All 1,006 UNSAT decisions also independently replayed with full traces.
- 1,200 arbitrary local factor systems checked against labeled enumeration:
  61,623 admissible context rows, including 110 multi-factor replacements.
- Two irreducible ternary controls; 804 deliberately corrupted proofs rejected.
- Four separate CLI certificate replays completed.
- Separate width-seven/eight probe verified 13 of the 15 unresolved random
  graphs; two remain unresolved at width eight. See frontier/report.json.
- Both wide SAT and wide UNSAT negative controls return UNKNOWN at width eight.
- Ten supplied Xi archive graphs replayed for graph feasibility, not barriers.

Selected primary results (compact JSON certificate bytes, no trailing newline):

| Graph | n | m | Live width | Verdict | Solve seconds | Verify seconds | Proof bytes |
|---|---:|---:|---:|---|---:|---:|---:|
| Path | 10,000 | 9,999 | 1 | SAT | 0.152 | 0.0089 | 20,133 |
| Subdivided K_300 with triangles | 45,750 | 90,600 | 2 | SAT | 1.979 | 0.116 | 91,633 |
| Nested triangle fans | 101,001 | 201,000 | 2 | SAT | 3.593 | 0.254 | 202,135 |
| Same, one extra edge | 101,001 | 201,001 | 3 | UNSAT | 3.403 | 0.248 | 216 |
| Same, full trace | 101,001 | 201,001 | 3 | UNSAT | 3.430 | 4.346 | 1,101,022 |

The sliced contradiction uses six edge premises and one derivation step,
compared with 100,998 full-trace steps. It is a proof of a hidden K4, not an
industrial solver performance comparison. Input graph reading and checking
are still necessary. The large solve times include graph normalization and
provenance construction, but exclude separate verification and serialization.
The archived Xi 13-vertex path returned UNKNOWN under its default depth limit;
Delta verified a coloring with live width one. Those programs have different
objectives: Xi also seeks an energy-optimal traversal, Delta only feasibility.
The 21-vertex ablation graph completes with splitting at width three and returns
UNKNOWN with splitting disabled at the identical width limit.

### Reproduce the remaining frontier

The exact saved unresolved graphs and any recovered certificates are in
`frontier/`. The probe regenerates each random graph from the seed and order
in the audit. Run `solve` with `--max-width 7` or `--max-width 8` on each.
The report records the independent small-graph oracle verdicts.

### Scope

This is experimental research using established finite constraint elimination,
color symmetry, and proof dependency analysis. The exact local theorem is
proved above; the implementation has finite correctness tests, not a formal
verification of all Python code. No arbitrary-graph polynomial-time theorem,
P=NP result, optimal barrier guarantee, new worldwide mathematical priority,
or industrial solver speed advantage is asserted. The input is materialized in
memory; no comprehensive adversarial resource-exhaustion guarantee is made.
The solver does not integrate all earlier CornfieldLabs engines automatically.
All reported experiments were run locally, not on the live GitHub repository.
