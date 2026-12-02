# CornfieldLabs Coloring Equilibrium Λ — Living Boundaries

**A boundary is not a wall. It is a variable.**

This standalone add-on extends fixed-interface collective traversal (Sigma) to movable shared interfaces. It makes exact graph-colorability decisions when its separator-response enumeration fits the configured budgets, and constructs a compressed single-vertex recoloring schedule with independently verified energy bounds. It is not a universal polynomial-time graph-coloring algorithm.

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

## Files and operation

Place `CornfieldLabs_Coloring_Equilibrium_Lambda.py`, `CornfieldLabs_Hardy_Lambda.py`, and `CornfieldLabs_Equilibrium_Lambda_Audit.py` in the same directory. Python standard library only. The existing Sigma, Psi, Omega, and other modules are not modified or required. Use `--omega-model` to export a SAT witness compatible with the existing Hardy Omega.

```sh
python CornfieldLabs_Equilibrium_Lambda_Audit.py
python CornfieldLabs_Equilibrium_Lambda_Audit.py --large --out lambda_evidence
python CornfieldLabs_Equilibrium_Lambda_Audit.py --seed 20261203 --out holdout
python CornfieldLabs_Coloring_Equilibrium_Lambda.py solve lambda_evidence/fan-10000.graph.json proof.json
python CornfieldLabs_Hardy_Lambda.py verify lambda_evidence/fan-10000.graph.json proof.json --omega-model model.json
```

Graph input is JSON with `n`, `edges` (zero-indexed undirected pairs), `initial` (length-n list of integers 0,1,2), and `boundary` (distinct vertex indices). Example:

```json
{"n":4,"edges":[[0,2],[0,3],[1,2],[1,3],[2,3]],"initial":[0,1,2,2],"boundary":[0,1]}
```

A degree-based separator heuristic is also available. It is optional, not a guarantee of a good separator. The selected graph, including the boundary, must be used to verify the proof:

```sh
python CornfieldLabs_Coloring_Equilibrium_Lambda.py solve graph.json proof.json --auto-boundary 2 --resolved-graph selected.json
python CornfieldLabs_Hardy_Lambda.py verify selected.json proof.json
```

Both solver and checker accept `--max-rows` and `--max-checks`. Solver exit 2 means UNKNOWN. Checker exit 1 means rejection, which may be due to a budget rather than mathematical invalidity. Neither is a proof of UNSAT. For SAT, `lower` and `upper` bound the minimum peak conflict energy over all single-vertex recoloring paths (including movable boundary vertices) from the supplied initial assignment to any proper coloring. `optimal` is true only when the bounds agree. UNSAT means no proper coloring exists, not merely no known traversal.

## Mathematical development

Let S be the selected boundary and C_i the connected components of G-S. For a boundary assignment a and an interior assignment z_i, E_i(z_i,a) counts all internal edges of C_i and all edges between C_i and S that are monochromatic. Let E_S(a) count monochromatic edges lying entirely in S. All original edges are counted exactly once:

    Phi(a,z_1,...,z_r) = E_S(a) + sum_i E_i(z_i,a).

Define R_i(a) = min_z E_i(z,a). A witness attaining each minimum is retained by the solver. Independence of interiors conditional on a implies the exact response identity

    L(a) = min_z Phi(a,z) = E_S(a) + sum_i R_i(a).

The global minimum equals min_a L(a). The inequality in one direction holds for every assignment by definition. For the other direction, concatenate local minimizers, which cannot conflict across components because there are no edges between them. Thus G is 3-colorable exactly when some L(a)=0. All-positive L is a valid UNSAT proof, independent of the starting coloring.

Templates are grouped by sorted interior edges, boundary-vertex incidences, and initial interior color sequence. Unlike Sigma's fixed-color pin counts, Lambda retains the identities of the boundary vertices, so the very same template can respond to changes in the boundary. Exact template equality is sufficient; graph-isomorphism recognition is not claimed.

### Dynamic traversal lower bound

Use the graph of the 3^|S| boundary assignments, with edges for single-vertex recolorings. Any literal global path projects to a walk in this graph after removing consecutive repetitions. At every visited boundary state a, actual energy is at least L(a). The global path also contains the exact initial coloring with energy E0. Consequently

    B_lower = min_boundary_walk max(E0, max_a_in_walk L(a)) <= B_global,

where walks start at the initial boundary and end at any state with L(a)=0. The solver uses minimax Dijkstra, and the verifier independently uses threshold connectivity. The bound is a relaxation: minimizing local energy at each boundary assignment does not guarantee the local minimizers are mutually reachable below that energy.

### Constructive upper bound

At each boundary transition, construct direct local recoloring paths to the chosen next local minimizers, evaluating both all-local-moves-before and all-local-moves-after the one boundary change. The implementation selects the lower-peak plan and orders the local work using energy-release scheduling. This is a heuristic for producing an upper bound, not a complete minimum-barrier algorithm. It need not realize the relaxed projected lower bound.

For a group of r identical local paths with initial local energy e, final local energy f, and local peak p, execute the path one copy at a time. If total global energy at the start of the group is E, its exact group peak is

    E + (p-e) + max(0,(r-1)(f-e)).

The energy then becomes E+r(f-e). This follows by taking the maximum over the r successive offsets j(f-e). At a boundary move, recompute energy under the new boundary assignment for every template and multiply by its multiplicity. The compressed schedule therefore lifts to a literal single-vertex recoloring sequence, without materializing every global coloring. It ends at zero energy. Its peak B_upper bounds the unrestricted minimum from above. Equal lower and upper bounds certify optimality.

### Two deliberately structured experiments

* Shared diamonds: r copies of K4 minus its shared boundary edge. Each diamond forces the two nonadjacent boundary vertices to have the same color in every proper three-coloring. Start with different boundary colors and both interior vertices of every diamond colored with the third color. The minimum conflict energy with boundary fixed is r. Lambda reaches zero at peak r: recolor one interior vertex per diamond, then recolor one shared boundary vertex. Add just the missing shared boundary edge, and every diamond becomes a K4 obstruction. The response profile is then strictly positive for every boundary assignment. The exact global minimum is one, for r>=1.
* Triangle fan: a shared edge has both endpoints initially color zero, and r independent common neighbors alternate colors one and two. Fixed boundary cannot reach zero. Recolor the leaves of one color to the other before moving one endpoint. Initial energy, optimal peak, and fixed-boundary minimum are all one; final energy is zero. The boundary move is valid only because the incident regions have coordinated their responses.

Both are connected graphs with two shared vertices. These examples are designed to expose the difference between a fixed and a movable boundary, not to model arbitrary hard random graph instances.

## Evidence and verification

`coloring-lambda-v1` binds the normalized graph, exact initial coloring and chosen boundary using SHA-256. Each certificate includes the exact response profile in lexicographic boundary-color order. For SAT, it also includes local recoloring stages, group order, the boundary switch and its placement, and the claimed barrier bounds. Groups are reconstructed deterministically from the input, not listed repeatedly in the certificate. Hardy Lambda imports no solver; it independently recomputes local minima, projected threshold connectivity, literal local paths, multiplicities, energy updates, and the full final coloring. For UNSAT it recomputes every profile entry and requires all entries to be positive.

Two audit seeds were run: 20261202 (`--large`) and 20261203. Combined, 752 comparisons to a separate full-state minimax oracle gave 650 SAT and 102 UNSAT. Among the SAT cases, 649 bounds were equal, one was a nontrivial interval. Fifty-six satisfiable inputs had no solution with their original boundary colors frozen. The finite audit also exercised 22 structured scaling cases, two extra shared-edge obstructions, two K4 controls, 200 deliberately corrupted certificates (ten attack types varied across inputs), and eight resource-limit controls. No incorrect verdict or barrier interval was detected. The interval example is archived instead of discarded. All tested optimal SAT barriers matched the initial energy; this does not establish optimality of the bound in general. The full logs and examples are included.

The largest shared-diamond run used 200,002 vertices and 500,000 edges, with a 286-byte certificate (including terminating newline), 74 local assignment evaluations during solver response discovery and nine boundary rows. Adding one edge produced a verified UNSAT certificate of 186 bytes. The largest triangle fan used 100,002 vertices and 200,001 edges, with a 251-byte certificate and a constant optimal peak of one. These sizes exclude the graph input itself. The graph and its verification must still be processed, and timings include graph normalization and solver-side verification but not file reading/writing. The separate checker timing is measured independently. Local response row counts are not overall runtime or global path length.

## Scope and remaining frontier

With boundary width b and distinct template sizes s_j, response enumeration has a candidate-row count on the order of 3^b sum_j 3^s_j, plus boundary enumeration, energy evaluation, graph scanning, and traversal bookkeeping. With fixed or logarithmically bounded b and s_j (with suitable constant factors), this gives polynomially bounded decision work. Arbitrary graphs do not have a guaranteed such separator or a bounded number of small templates. The implementation uses exhaustive local response enumeration, default caps of 1,000,000 response rows and 30,000,000 approximate work/check units, and hard width caps. Budget counts do not bound all parsing, allocation, or graph-scanning costs; this is not hardened against arbitrary hostile resource exhaustion. The solver's greedy constructive upper path may be suboptimal, and the verifier's projected lower bound can miss interior connectivity barriers. It is possible to have exact feasibility without an optimal traversal proof. No claim of general polynomial-time 3-colorability, P=NP, or novel world-first mathematics is made. The decomposition and dynamic-programming principles are established mathematical ideas; this implementation organizes them into the existing CornfieldLabs research architecture.

The next mathematical target is transition-aware response closure: retain connected components of local sublevel sets and two-sided gate witnesses, rather than just their minimum energies, so the architecture can distinguish compatible responses from incompatible minima.
