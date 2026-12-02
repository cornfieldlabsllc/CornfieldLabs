# CornfieldLabs Coloring Equilibrium Ξ — Recursive Geometry

**Compress the state. Preserve the transition. Recursively compress the geometry.**

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0.

Xi extends Theta's flat, interchangeable-component quotient to recursively nested types. It also separates exact *feasibility* from optimal *traversal*. Exact minimum conflict energy can be obtained without enumerating the transition quotient. The full transition search remains bounded and may be intractable.

## Files and commands

Three Python files are sufficient, with no third-party packages or earlier CornfieldLabs imports. The optional supplement compares against Theta if its source is available.

```sh
python CornfieldLabs_Equilibrium_Xi_Audit.py
python CornfieldLabs_Equilibrium_Xi_Audit.py --large --out evidence
python CornfieldLabs_Equilibrium_Xi_Audit.py --seed 20261203 --out holdout
python CornfieldLabs_Coloring_Equilibrium_Xi.py solve evidence/nested-1000-100.graph.json proof.json
python CornfieldLabs_Hardy_Xi.py verify evidence/nested-1000-100.graph.json proof.json --model colors.json
python CornfieldLabs_Coloring_Equilibrium_Xi.py solve evidence/archived-uphill.graph.json proof.json --exact
python xi_supplement.py
```

For the optional historical comparison append `--theta-evidence /path/to/theta/evidence` to the audit; use `--theta-source /path/to/coloring_theta` for the supplement. Archived Xi graph/proof pairs are provided in the bundle. The `--exact` flag requires an exact minimax search certificate for SAT, rather than permitting a constructive schedule interval on exhaustion. Defaults: maximum rooted forest depth 12 (number of vertices on a root-to-leaf chain), 200,000 recursive DP cache misses, 50,000 discovered search states, 3,000,000 transition operations. Separate verification has its own transition budget. These are implementation caps, not universal mathematical bounds. Schedule verification and parsing do not have comprehensive resource-exhaustion defenses.

Graph JSON contains `n`, `edges`, `initial` and optionally `parent` (one parent label per vertex; -1 denotes a root). The forest need not be a spanning subgraph, but every graph edge must join an ancestor to a descendant. If no forest is supplied, deterministic depth-first search constructs one. All edges and the forest are checked. Simple undirected edges are normalized (duplicates removed). The normalized graph, initial coloring and parent forest are bound by SHA-256. A legacy `boundary` field is not used by Xi.

## Recursive transition quotient

For a rooted vertex type t, retain its ancestor-link positions and the multiset of recursively canonical child types. Children of equal type can be exchanged while their ancestor interface is fixed. The colored state of a type is its root color c and sparse multisets of the colored states of each child type. A virtual, uncolored forest root collects disconnected roots. This grouping defines an explicit symmetry subgroup, not a general graph-isomorphism procedure.

For a fixed ancestor assignment a, the exact energy is

    E_t(c,m;a) = sum_{j in links(t)} [c=a_j]
                 + sum_i sum_z m_i(z) E_i(z;a,c).

Each edge is counted at its descendant. Equal-type subtrees have the same energy under the same ancestor context. Recoloring a vertex changes either the root color of its subtree or, recursively, one child state. The latter is a one-unit transfer between two states differing by a valid nested transition. Inductively every labeled move projects to a quotient move, and every quotient move lifts from any representative of its source: choose a child occupying the specified state, lift the nested transition inside that child, and leave all other copies unchanged. Energies agree throughout. It follows that the quotient preserves the minimax barrier to the zero-energy set exactly.

If a type has r_i children of type i and q_i possible recursive states, the exact count of quotient states at that type is

    q_t = 3 product_i binom(r_i+q_i-1, r_i).

The virtual forest root has the same formula with factor 1 instead of 3. The proof is by induction and stars-and-bars. State counts are reported exactly only when within a conservative arithmetic cap; the solver never requires enumeration of that count.

## Exact feasibility without searching the quotient

Define M_t(a) as the minimum contribution of the subtree under its ancestor colors. Children are independent once the current root color is chosen. Thus

    M_t(a) = min_{c in {0,1,2}} (
        sum_{j in links(t)} [c=a_j] + sum_i r_i M_i(a,c)).

For the virtual root, add the minima for the actual roots. Induction proves equality with the global minimum conflict energy. In particular, M_root=0 exactly when the graph is 3-colorable. Reconstruct a minimizing coloring by choosing a minimizing c at each node (ties use the smallest color). Cache the DP by type and ancestor assignment. For a supplied decomposition of depth d, at most O(n*3^d) node/context pairs exist; evaluating each recurrence has polynomial overhead, and template sharing may make the number much smaller. This is an established style of bounded-treedepth dynamic programming. No universal small-depth decomposition or P=NP theorem is claimed.

## Constructive schedule and proof formats

All vertices at the same depth form an independent set. At a fixed state of the other depths, their recoloring energy changes are independent and commute. Sort the moves of one layer by increasing energy change, then vertex label. This produces a legal single-vertex path to the reconstructed DP coloring. The solver tries ascending and descending depth order. It checks the exact peak, rather than assuming that the path is optimal. The initial energy is a universal lower bound on the peak. A schedule attaining it is therefore optimal. Otherwise the solver can search the exact recursive quotient by minimax Dijkstra; if its budget expires, the verified schedule is still a SAT certificate with an interval, unless `--exact` was requested.

All modes use `coloring-xi-v1`:

- `minimum`: UNSAT with positive exact global minimum. The checker recomputes the recursive minimum, not a search over labeled states.
- `schedule`: SAT with the order of depth layers and claimed peak. The checker reconstructs the deterministic target, checks the individual energy changes and validates the model. The graph and the deterministic reconstruction rule are required; the small certificate is not a standalone representation of the graph.
- `quotient`: SAT with a path of recursive quotient states, claimed peak h, and a lower-bound basin. The checker validates each path edge and the zero-energy endpoint. If initial energy < h, the basin must contain the initial state, contain no zero-energy state, and be closed under every transition whose destination has energy < h. Otherwise the basin must be empty. This proves the matching lower bound. A final labeled representative is reconstructed and directly checked. It need not be the exact labeled endpoint of a particular lifting.

The checker imports no solver and does not rerun minimax Dijkstra. It shares the recursive mathematical kernel with the solver, and recomputes the feasibility recurrence in minimum/schedule modes. The independent audit instead enumerates labeled states, computes their energies and performs threshold flood search. Finite tests do not prove general implementation correctness or security.

## Recorded experiments

Two seeds: 2,400 labeled oracle comparisons (2,249 SAT with exact barriers and 151 UNSAT with exact minima); 5,022 energy identities; 294 transition-neighbor identities; six complete quotient counts; 448 deliberately invalid evidence rejections; six limit/input controls; four interval controls. These include repeated small graphs across seeds with varying initial colors, and repeated archived fixtures; they are not 2,400 distinct graphs. The supplement adds three explicit nested minimax comparisons and a baseline test of Theta on a 111-vertex nested triangle fan with root boundary: its interior components exceed its six-vertex cap. Xi also solved that graph with automatic DFS. A 13-vertex path without a supplied balanced decomposition returned UNKNOWN due to the naive DFS depth cap. A balanced forest could avoid this particular limitation; the existing graph-coloring portfolio can also trivially solve the path.

The largest structured graph has 1,000 branches, each with 100 leaves. Every branch is a triangle fan joined to the common root. The initial root and hubs have color zero; leaves alternate colors one and two. The initial energy is 1,000. Recolor leaves first, then hubs; a total of 51,000 moves reaches zero without exceeding 1,000. The solver used 14 recursive DP contexts, three nonvirtual types and no quotient search. The certificate is 165 bytes excluding the newline. Local elapsed time was 1.297 s for solving and 0.971 s for separate verification. Adding a single edge between two sibling leaves makes a K4; adjusting their forest relation preserves the ancestor property. The new exact minimum is one, independently checked from the original graph in 53 recursive contexts, using a 150-byte certificate. This deliberately structured comparison is not a general SAT or coloring performance claim.

Four archived Theta graph/proof pairs were cross-checked in each seed. Xi preserves the uphill trap's optimal barrier two and closes the small Lambda example at one. The uphill and uphill_shared files describe the same graph with different original boundaries. Four saved certificates were also verified through the standalone command-line interface.

## The new barrier: recursion does not guarantee polynomial transition geometry

For the nested triangle fan with r branches and s leaves per branch, the exact recursive quotient count is

    Q(r,s) = 3 binom(r + 3 binom(s+2,2) - 1, r).

If r=s grows, Q is superpolynomial in n=1+r(1+s). Indeed q=3 binom(r+2,2) is at least r^2 and binom(q+r-1,r) >= (q/r)^r >= r^r. Yet the minimum-energy DP on this same family uses only 14 contexts. This is a concrete distinction between compressing the *representation of an individual state*, compressing the *number of possible states*, and computing a *target or passage* without enumerating those states.

Xi therefore proves no universal bound on transition search. Its scalable demonstrations use a short depth-layer schedule, not an exhaustive traversal of the astronomical quotient. The next research question is whether recursive interfaces can summarize *reachability* without enumerating all internal transitions, and under what conditions a compact separator hierarchy can be discovered. All recorded experiments were conducted on local source files, not against a fresh clone of the public repository.
