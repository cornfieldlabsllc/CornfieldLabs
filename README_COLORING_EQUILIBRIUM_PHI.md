# CornfieldLabs Coloring Equilibrium Φ

**Global Consistency | Repair the geometry. Verify the equilibrium.**

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

## Purpose

Phi combines a bounded exact Omega prepass with constructive conflict repair.
It uses the original graph and does not receive planted labels. The existing
Hardy Omega checker accepts the resulting coloring-omega-v1 evidence. No new
trusted proof format is necessary. Local search never declares UNSAT; only
independently accepted Omega evidence can do so.

## Mathematical mechanism

Let E(c) count monochromatic edges. E(c)=0 if and only if c is a proper
three-coloring. If a vertex u moves from color a to b, the exact change in E
is N_b(u)-N_a(u), using the counts of adjacent vertices of each color.
Phi maintains these counts incrementally.

For any two colors a,b, freeze the third color. Each connected component of
the graph induced by a,b is isolated from all other a,b components. If that
component is bipartite, replacing its coloring by either proper bipartition
eliminates every internal conflict; no external edge can become monochromatic
because every external neighbor has the third color. The energy reduction is
exactly the number of former internal conflicts. This is a sound block repair,
not a completeness theorem. A non-bipartite component is skipped.

Tabu-guided single-vertex moves may temporarily increase E. Restarts alternate
randomized saturation-greedy and random initialization. By default the local
restart budget is divided between plain tabu and block-enhanced tabu; the
second arm is attempted only if the first fails. The choice to try plain tabu
first was informed by the ablation, not a universal ranking.

## Installation

Keep the new Python files beside the existing
`CornfieldLabs_Coloring_Equilibrium_Omega.py` and `CornfieldLabs_Hardy_Omega.py`.
No mandatory third-party dependencies. The evidence ZIP includes copies of
these unchanged dependencies for standalone reproduction.

Graph JSON: `{"n":3,"edges":[[0,1],[1,2],[0,2]]}`. Simple undirected graphs,
zero-based labels. Duplicates are normalized. Use fresh output filenames;
UNKNOWN does not write a certificate or delete any previous file.

```sh
python CornfieldLabs_Coloring_Equilibrium_Phi.py solve archived_frontier.graph.json phi.proof.json
python CornfieldLabs_Hardy_Omega.py verify archived_frontier.graph.json phi.proof.json
python CornfieldLabs_Coloring_Equilibrium_Phi.py solve archived_frontier.graph.json local.proof.json --exact-work 0 --blocks-only
python CornfieldLabs_Equilibrium_Phi_Audit.py --prior archived_frontier.graph.json --out phi_evidence
```

`--no-blocks` selects plain tabu only; `--blocks-only` selects the enhanced
arm only; omit both for the portfolio. `--restarts` and `--moves` bound local
search. `--exact-work 0` disables the exact prepass. Exit 0 means verified
result; exit 2 means UNKNOWN. A verifier rejection is an error, not a verdict.

## Recorded experiments

- The archived 400-vertex/1060-edge graph exhausted Omega's original 5M-work
  budget; Phi reconstructed a valid coloring. Three seeds each passed both
  local variants. The final default portfolio also passed the standalone
  command-line verifier.
- 1,100 exhaustive labeled graphs of order 0 through 5 and 300 random small
  graphs were compared to an independent exact oracle.
- 1,001 block-energy identity checks, including a 1,000-vertex path repaired
  from all one color to zero conflicts by one bipartite block.
- On 12 paired planted trials (three seeds on the archived graph and nine
  fresh graphs), plain tabu solved 12/12; block-enhanced tabu solved 11/12.
  The portfolio subsequently solved nine of nine separate planted holdout
  graphs. These are not controlled industrial solver comparisons.
- 1,433 verified decisions in the main audit, 44 deliberately corrupted SAT
  certificates rejected, three UNKNOWN controls/outcomes, no incorrect
  verdict detected. The final separate CLI run is additional to the audit.
- A satisfiable nine-vertex/14-edge graph has a coloring with E=1 for which
  every single-vertex energy delta is nonnegative and all two-color bipartite
  block repairs give zero gain. The fixed instance is retained in the archive.
  Tabu escape from that state reached E=0 in 11 moves in the tested run.

## Complexity

For fixed or polynomially bounded restart and move counts, the local stage
has polynomial work: greedy initialization O(n^2+m), a block sweep O(n+m),
and a single move at most O(n log n+m+n) with sorted conflicted vertices and
incremental updates. Memory is polynomial. This does not imply a polynomial
bound on the moves needed to find a coloring for every satisfiable graph.
The exact prepass is budgeted and can return UNKNOWN; unrestricted Omega
branching can be exponential. The positive-energy trap shows why strict
descent alone cannot provide universal closure. No claim of P=NP is made.
