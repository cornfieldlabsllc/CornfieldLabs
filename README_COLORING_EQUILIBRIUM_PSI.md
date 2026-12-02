# CornfieldLabs Coloring Equilibrium Ψ

**Topological Escape | Discover the passage. Certify the barrier.**

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

## Mathematical objective

For a graph G, let E(x) count monochromatic edges of a three-color assignment x. The state graph connects assignments differing at exactly one vertex. For a fixed initial assignment x0 and a target energy t, define B as the minimum, over paths ending at energy <= t, of the maximum energy encountered along the path (including the initial state).

Psi investigates sublevel connectivity, not just descent. At each integral threshold h starting at E(x0), breadth-first search explores the reachable sublevel component, quotienting by global color permutations. These permutations preserve energy and adjacency; every quotient path lifts to a literal path by transporting the move under the current permutation. The first reachable target gives an upper-bound witness. The preceding unsuccessful threshold gives a closed set of canonical states containing the initial orbit but excluding all target states. Checking every one-vertex neighbor below the certified peak proves the lower bound. If the peak equals initial energy, the lower bound is immediate.

`coloring-psi-barrier-v1` binds the graph AND initial assignment to the certificate, includes a literal path and the lower-bound cut. Hardy Psi verifies these independently without importing solver code. The result is optimal only for the specified single-vertex move system and target. It is not necessarily optimal under block recoloring.

## Factorized barriers

For disconnected blocks, energy adds. For each block i with starting energy e_i, suppose an independently checked local path to zero has peak b_i, and its lower-bound cut contains no state with energy below e_i. Write d_i=b_i-e_i. Before any positive-energy block first escapes its local basin, none can decrease its energy. Therefore the global peak is at least sum(e_i)+min(d_i), taking the minimum over positive-energy blocks; if there are no such blocks, the bound is zero. A block with d_i=0 gives the trivial initial-energy bound. Sequentially executing the local paths supplies an upper bound. When the bounds agree, the optimum is certified. Otherwise the factorized solver returns UNKNOWN. Zero-energy blocks need not change. Repeated blocks with identical labeled local edges and initial assignments share a local proof.

`coloring-psi-product-v1` checks the vertex partition, absence of cross-block edges, exact template equality, local certificates and agreement of the two global bounds. This is a compressed witness for the large disconnected benchmark, not a guarantee of compression on arbitrary connected graphs. The exported SAT model is separately compatible with the existing Hardy Omega checker.

## Installation and use

Keep the three new Python files together. No mandatory third-party dependencies. The audit needs the archived `phi_trap.graph.json` included in the evidence ZIP (or supplied via `--prior`). Use fresh output filenames; UNKNOWN writes no new certificate and leaves any old output file intact.

```sh
python CornfieldLabs_Coloring_Equilibrium_Psi.py solve phi_trap.graph.json phi.proof.json
python CornfieldLabs_Hardy_Psi.py verify phi_trap.graph.json phi.proof.json
python CornfieldLabs_Equilibrium_Psi_Audit.py --out evidence
python CornfieldLabs_Equilibrium_Psi_Audit.py --out holdout --seed 20261204
python CornfieldLabs_Coloring_Equilibrium_Psi.py solve evidence/product_1000.graph.json product.proof.json --factor --model product.model.json
python CornfieldLabs_Hardy_Psi.py verify evidence/product_1000.graph.json product.proof.json
python CornfieldLabs_Hardy_Omega.py verify evidence/product_1000.graph.json product.model.json
```

Graph input JSON: `{"n":3,"edges":[[0,1],[1,2],[0,2]],"initial":[0,0,1]}`. An initial assignment need not be proper. `--target` chooses a nonnegative energy threshold; `--factor` and `--model` require target zero. `--max-states`, `--max-moves` and `--max-peak` bound search. A positive-energy target certificate is not itself a SAT witness. Return codes: 0 verified, 2 unknown for solver, 1 rejected for checker. Neither absence of a path within budget nor a positive-energy barrier is a proof of UNSAT.

## Results

Two seeded audit runs completed 652 comparisons with an independent literal-state minimax Dijkstra oracle: 579 verified optimal barriers, 73 no-target controls returned UNKNOWN. Both seeds include the same 76 graph topologies of order 0 through 4, with random initial states, and fresh randomized graphs. Additional demonstrations in each run verify the archived Phi trap and the newly discovered uphill trap against that oracle; the same trap search seed intentionally reproduces the latter. 86 corrupted certificate cases rejected (43 per run, overlapping attack categories), plus four budget controls. Four saved-certificate CLI replays, including one 12,000-vertex Hardy Omega SAT witness, passed. Zero wrong barriers detected in these finite checks.

The old Phi trap has an optimal peak of 1 and a three-move path [1,1,1,0]. The new 12-vertex/28-edge trap has initial energy 1 and optimal peak 2, with path [1,2,2,1,0]. Its energy-one reachable quotient basin has just two states. Search found it after 254 planted random graph candidates (84 positive-energy local minima). Repeating this trap 1,000 times gives a 12,000-vertex, 28,000-edge disconnected graph with certified peak 1,001. The factorized solver discovers one template using 55 cumulative states over two thresholds and 1,008 proposed moves, then reuses it. The graph partition and certificate processing still scale with input size. See recorded results for measured timings.

## Scope and limitations

The unrestricted sublevel state space can be exponential. Fixed budgets give bounded work, not complete polynomial-time solving. Global permutation quotienting saves at most a factor of six. The factorized theorem requires independent blocks and matching lower and upper bounds, and template matching currently uses exact local vertex order, not graph isomorphism. The implementation uses established minimax reachability, symmetry and additive-energy mathematics. It does not prove P=NP, general graph-coloring completeness or a universal bound on energy barriers. No claim is made about worldwide priority. The checker is research software, not a comprehensive hostile-input security boundary. All tests were run against local files, not the live repository.
