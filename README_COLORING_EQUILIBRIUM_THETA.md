# CornfieldLabs Coloring Equilibrium Θ — Transition Closure

**Preserve the passage, not merely the destination.**

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0.

Theta extends Lambda's movable-boundary response model to exact single-vertex recoloring transitions. It is a standalone experimental solver and certificate checker, not a universal polynomial-time graph-coloring algorithm. All three Python files are sufficient for the audit; no previous CornfieldLabs imports or third-party packages are required.

## Run

```sh
python CornfieldLabs_Equilibrium_Theta_Audit.py
python CornfieldLabs_Equilibrium_Theta_Audit.py --large --out theta_evidence
python CornfieldLabs_Coloring_Equilibrium_Theta.py solve theta_evidence/uphill_shared.graph.json proof.json
python CornfieldLabs_Hardy_Theta.py verify theta_evidence/uphill_shared.graph.json proof.json --model colors.json
```

To reproduce the alternate seed: `python CornfieldLabs_Equilibrium_Theta_Audit.py --seed 20261203 --out holdout`. For solving the 100,000-region graph directly, pass `--max-states 400000`. The default is 50,000 discovered states. The default transition/check budget is 3,000,000. A budget failure is UNKNOWN, not UNSAT. The solver's elapsed time includes its internal certificate verification; the reported separate verification time is an additional call.

Graph JSON fields: `n` (number of vertices), `edges` (list of pairs of zero-based vertices), `initial` (list of colors 0,1,2), `boundary` (list of vertices). The boundary is supplied, and is allowed to change during traversal. After deleting it, connected interiors are identified automatically. Edges are normalized as a simple undirected graph. The supplied separator must have at most 12 vertices, and every interior component at most 6 vertices; at most 20,000 local coloring cells are allocated across templates. These are representation caps, not a theorem that every graph admits such a separator.

## Exact transition quotient theorem

Fix a boundary S of size b. Group interiors by the same ordered local graph and the same links to named boundary vertices. The initial colors need not agree. For template i of width w_i, let q_i = 3^w_i and r_i be its multiplicity. A quotient state consists of boundary colors a and occupancies m_i(z) for every local coloring z, with sum_z m_i(z)=r_i.

The exact conflict energy is

    E(a,m) = E_S(a) + sum_i sum_z m_i(z) E_i(z,a).

A boundary recoloring changes one coordinate of a. An interior recoloring transfers one unit from m_i(z) to m_i(z') where z and z' differ at exactly one vertex and m_i(z)>0. Every labeled move projects to a quotient move. Conversely, every quotient move lifts from **any** labeled representative of its source: for an interior move choose any copy currently in local state z, and for a boundary move recolor the named vertex. Because there are no intercomponent edges, energy is preserved at every step. By induction every finite quotient path lifts from the supplied initial coloring. Thus the quotient preserves reachability at every energy threshold, and preserves the optimal minimax barrier to a proper coloring, including infeasibility.

The number of quotient states is exactly

    Q = 3^b product_i binom(r_i + q_i - 1, q_i - 1).

For fixed b, fixed template count and fixed local widths this is polynomial in the multiplicities. The exponent depends on those fixed parameters. If they grow with the input, this bound can be exponential or worse as an upper estimate in parameters; in fact Q never exceeds the number 3^n of labeled states. No universal polynomial bound is established. Grouping uses ordered local labels, not full graph isomorphism.

Theta uses minimax Dijkstra search with the peak cost as the primary priority. Energy and concentration only break ties; they cannot change the optimal peak. The search can still require the full quotient and may exceed the budget.

## Hardy Theta

`coloring-theta-v1` binds the normalized graph, initial colors and boundary with SHA-256. A SAT certificate contains a compressed path, its claimed peak h, and a closed nonzero-energy basin at threshold h-1 (empty if initial energy already exceeds that threshold). The checker verifies every allowed neighbor of every listed basin state. If the basin contains the start and no zero-energy state, and is closed at that threshold, no better passage exists. A path is separately checked to attain zero energy with peak h. UNSAT is certified by a full reachable basin with no zero-energy state at threshold |E|. This is exact but can be expensive.

Path runs are [kind,index,source_or_color,destination_or_zero,repetitions]. A boundary move has kind 0 and repetitions 1. Interior moves have kind 1 and transfer a specified count between adjacent local coloring cells. Repeating such a move at fixed boundary makes energy affine in the number of transfers, so checking both endpoints suffices. The checker also reconstructs and directly checks a representative final proper coloring (not necessarily the particular labeled representative obtained by a specific lifting of the path). The checker imports no solver and does not rerun Dijkstra. Solver and checker intentionally share the quotient kernel in Hardy Theta; the audit's full labeled-state oracle separately tests it. This is not a security proof or a complete resource-exhaustion defense.

## Recorded experiments

Two audit seeds completed 662 exhaustive-small/random/structured labeled-state oracle comparisons (577 SAT, 85 UNSAT), plus six archived-graph checks (three per seed), 486 labeled configuration quotient identity checks, 204 tampered certificate rejections and eight resource-limit checks. All completed without incorrect results. The same archived fixtures are repeated across seeds; these are not all distinct graphs. The independent oracle uses exhaustive target existence and threshold flood search rather than the quotient algorithm.

The archived Lambda interval [1,2] on a five-vertex graph closes to 1 with one interior move. On the 12-vertex Psi uphill trap with boundary [0,2,3,4,5,6,11], actual Lambda reports [1,2], while Theta closes it to 2 with a two-state lower-bound basin and a five-move path. The latter example demonstrates that retaining only minimum response energy can lose a necessary transition barrier. The Lambda certificate is included for comparison and requires the original Hardy Lambda to verify.

The 100,002-vertex triangle fan has 200,001 edges and 100,000 identical one-vertex regions with mixed initial colors. Its quotient has only five coordinates and 45,001,350,009 possible states, compared with 3^100002 labeled configurations. Theta discovered 300,007 states, expanded 50,002, and certified a 50,001-move optimal escape in two path runs. The 180-byte proof includes a hash and needs the original graph; it is not a standalone encoding of the graph. This is a deliberately structured benchmark, not a claim that Theta improves on Lambda's search time on every instance.

See `theta_results.txt`, `theta_holdout.txt`, `cli_replay.txt`, and the archived graph/certificate pairs. Times vary across machines. All results are local, not a benchmark of a fresh clone of the live GitHub repository.
