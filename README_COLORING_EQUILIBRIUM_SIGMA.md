# CornfieldLabs Coloring Equilibrium Σ

**Collective Traversal | Version 1.0**

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

Psi factored disconnected escape landscapes. Sigma extends this idea to connected graphs whose interior blocks communicate through a fixed shared boundary. It produces a proper coloring and independently certified lower and upper bounds on the maximum conflict energy of single-vertex recoloring paths that keep the supplied boundary fixed. Equal bounds establish an optimal constrained barrier.

## Run

Keep these three Python files together. Python 3, standard library only; no previous CornfieldLabs module is required for the Sigma solver, verifier or audit. No original files need modification.

```sh
python CornfieldLabs_Equilibrium_Sigma_Audit.py --out sigma_evidence
python CornfieldLabs_Coloring_Equilibrium_Sigma.py solve sigma_evidence/connected-1000-0.graph.json proof.json
python CornfieldLabs_Hardy_Sigma.py verify sigma_evidence/connected-1000-0.graph.json proof.json --omega-model model.json
```

The optional exported model can also be verified by the existing Hardy Omega:

```sh
python CornfieldLabs_Hardy_Omega.py verify sigma_evidence/connected-1000-0.graph.json model.json
```

The input JSON has fields `n` (vertex count), `edges` (pairs of zero-based vertices), `initial` (one integer color 0, 1, or 2 per vertex), and `boundary` (list of vertices whose initial colors remain fixed). Duplicate edges are normalized. Self-loops and malformed data are rejected. The boundary is supplied by the practitioner, not automatically optimized. A boundary conflict, exhausted budget, or failure to find a zero-energy target produces UNKNOWN, never a graph UNSAT claim. `--max-states`, `--max-moves` and `--max-checks` control the solver. The verifier has a separate `--max-checks` option. These are work counters, not comprehensive memory or input-size limits.

## Mathematics: shared-interface decomposition

Fix a boundary S with proper internal coloring. Let C_i be the connected components of G-S. There are no intercomponent edges. The energy E_i of an interior coloring counts its internal conflicts plus all its conflicts with S. An edge to a boundary vertex of color a contributes one unit exactly when its interior endpoint has color a. Hence the original energy is the sum of the local energies. A local recoloring changes only one summand. Local templates can be shared if their ordered interior edges, initial colors and per-vertex boundary color counts match exactly; boundary vertex identities need not match. No graph-isomorphism completeness is claimed.

Let e_i be initial local energy, f_i a certified lower bound on the peak needed for any path to energy strictly less than e_i, and b_i the peak of an explicit path to zero. For e_i=0, use the trivial zero path. Define overheads d_i=f_i-e_i and q_i=b_i-e_i. Each is nonnegative. A closed sublevel basin below f_i, containing the initial state and no state of energy below e_i, certifies f_i. If f_i=e_i, the initial energy alone is the lower witness.

For an order pi of the positive-energy blocks define

    H(pi, z) = max(E0, max_j [sum_{l>=j} e_{pi(l)} + z_{pi(j)}]),
    E0 = sum_i e_i.

In any successful global path, order blocks by the first time each drops strictly below its initial energy. Before block pi(j) first descends, its local peak is at least f_i, every later block has energy at least its initial energy, and earlier blocks have nonnegative energy. Therefore the global peak is at least min_pi H(pi,d). A path that completely repairs one block at a time realizes H(pi,q) exactly. Thus

    min_pi H(pi,d) <= B_fixed <= min_pi H(pi,q).

The minimum for either choice of z is attained by sorting in nondecreasing overhead. To see this, consider adjacent jobs a,b with z_a<=z_b and remaining initial energy R. Their contribution in order a,b is max(R+z_a,R-e_a+z_b)<=R+z_b; the reversed order has contribution at least R+z_b. Swapping an inversion never increases the objective. Other positions are unchanged. This proves the sorting rule for arbitrary nonnegative releases, not just identical traps. Repeated identical templates can be evaluated as a group since the first member has the greatest remaining-energy term.

When the two computed bounds match, the constrained barrier is optimal even among interleaved single-vertex moves. Otherwise the verifier reports an interval; no optimality claim is made. The recovered zero-energy coloring is a valid ordinary graph coloring regardless of optimality or the boundary choice.

## Certificate: coloring-sigma-v1

A normalized graph/initial/boundary SHA-256 digest binds the evidence. Each group lists its vertex blocks, a literal local path, a first-descent threshold, and a closed basin when needed. Hardy Sigma reconstructs every local interaction from the original graph, checks coverage and absence of unaccounted inter-block edges, replays paths, checks closure under every admissible local move, recomputes the sorted lower and upper bounds, and verifies the final coloring. It imports no solving engine. The certificate gives a compact implicit global schedule (sort groups by path overhead, repair each listed block in sequence), not a materialized list of all global colorings.

## Reproducibility

The audit includes the archived 12-vertex Psi uphill trap, attaches copies to a single fixed vertex, and compares against a separate full-state minimax Dijkstra oracle on small graphs. It tests a heterogeneous collection of uphill traps and easy leaves, brute-force scheduling permutations, malformed evidence, resource limits and intentionally weakened lower bounds. Seeds 20261202 and 20261203 were run locally. Full results, input graphs, certificates and exported SAT witnesses are included in the optional evidence archive.

## Scope

This is a fixed-interface theorem, not an unrestricted recoloring theorem. Allowing boundary colors to change can alter both feasibility and the minimum barrier. The repeated-block benchmark is deliberately structured, not a generic random-graph performance claim. The implementation is exact and budgeted, but local sublevel searches can require exponentially many states in the largest interior block. If block sizes are bounded by a constant (or logarithmic in input size), exhaustive local searches have a polynomial bound in graph size, subject to adequate budgets; arbitrary graphs do not come with such a separator guarantee. Verification is polynomial in explicit graph and certificate lengths, not necessarily in graph length alone. No universal polynomial-time 3-coloring or P=NP claim is made. The next research question is how to let the interface move while preserving certified local compatibility.
