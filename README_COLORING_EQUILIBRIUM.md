# CornfieldLabs Coloring Equilibrium 1.0

Construct what remains. A standard-library-only 3-coloring research extension.

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0.

## Installation

Place `CornfieldLabs_Coloring_Equilibrium.py` and `CornfieldLabs_Equilibrium_Audit.py` in the repository root. No existing files are replaced. Standalone graph solving and graph-certificate replay need only the first file. Audit and RUP export require the existing `CornfieldLabs_Hardy.py`. Portfolio mode also uses Coloring Monotone, Coloring PairClosure and their existing dependencies (Coloring Closure, Coloring, Hardy Coloring, and `cornfieldlabs_proof_checker.py`).

## Quick start

Input graph JSON has `n` vertices numbered from 0 through n-1 and an `edges` array of pairs. It may contain additional metadata, which is not used in discovery. Example: `{"n":3,"edges":[[0,1],[1,2],[0,2]]}`.

```sh
python CornfieldLabs_Coloring_Equilibrium.py solve archived_sat_graph.json answer.json --width 8 --exact-only
python CornfieldLabs_Coloring_Equilibrium.py verify archived_sat_graph.json answer.json
python CornfieldLabs_Coloring_Equilibrium.py solve archived_sat_graph.json answer.json --width 8 --portfolio
python CornfieldLabs_Coloring_Equilibrium.py verify archived_sat_graph.json answer.json --portfolio
python CornfieldLabs_Equilibrium_Audit.py --portfolio
```

The optional archived input has a prior model, which the solver does not consult. Audit reads it solely as a control. Without this file the audit skips that case. For standalone use omit `--portfolio`. Width ranges from 0 to 8 (default 6 in CLI). `--exact-only` disables bounded randomized color repair. UNKNOWN exits with status 2 and does not write a certificate. Use a fresh output filename to avoid confusing old evidence with a new run.

## Mathematical architecture

Each original graph edge is a ternary inequality relation. For an eliminated vertex u, let B be its remaining neighborhood in the conservative fill graph and let R_i be all factors involving u. Define a new relation

    R_B(b) = exists c in {0,1,2}: all R_i(b,c).

Only the factors involving u are replaced. All other factors remain. Existential elimination preserves the existence of a coloring in both directions. For each allowed boundary tuple, store a witness color. Reverse elimination chooses the saved witness; it never branches over global colorings. An empty projected relation proves UNSAT. Universal factors can be discarded without changing feasibility.

At a fixed width w, at most 3^w boundary tuples and 3^(w+1) candidate extensions are inspected per elimination. At most n eliminations occur, and at most m+n factors are created. Conservative fill ordering, bucket scans, and bounded color repair all require polynomial work in the explicit graph parameters n and m when w is fixed. Witness storage is O(n*3^w) plus graph and factor storage. This does not bound the width needed on general graphs. The min-fill ordering can stall even when a different order would succeed. Bounded repair is heuristic and cannot establish UNSAT.

The graph certificate `coloring-equilibrium-v1` binds the normalized graph by SHA-256. SAT evidence is a full proper coloring. UNSAT evidence is a partial elimination order ending at an empty projection. The checker independently replays local tuple relations, not the solver's integer-indexed tables or heuristic. It enforces width <=8 for its actual relation scopes. This is a separate checking implementation in the same source file, not a formal proof of the Python implementation.

## Existing Hardy compatibility

```sh
python CornfieldLabs_Coloring_Equilibrium.py export-rup evidence/mycielski_graph.json evidence/mycielski_certificate.json mycielski_portable
python CornfieldLabs_Hardy.py verify mycielski_portable.cnf mycielski_portable.json
```

Export accepts Equilibrium graph certificates, not prior portfolio certificate formats. It produces the canonical one-hot graph CNF, not an arbitrary input CNF. For each forbidden projected tuple it emits a negative clause: assuming that tuple rules out all three possible colors of the eliminated vertex by unit propagation. For an empty relation it closes the remaining coordinates in reverse order to derive the empty clause. SAT becomes a full Boolean assignment. Hardy independently checks the exported evidence. Export may be more expensive than graph-level replay; no modification of Hardy or Guard is needed.

## Reproduced results

See `equilibrium_summary.txt` and the detailed audit in the evidence bundle. Previous 40-case triangle-free holdout: the existing Monotone + Pair Closure sequence decided 37/40; the expanded portfolio decided 40/40. Fresh 60-case triangle-free holdout: previous routes decided 51/60; expanded portfolio decided 60/60. The exact archived 18-vertex, 45-edge SAT gap was reconstructed without repair or branching at width 8. A width-2, 1000-vertex triangle chain also completed exact recovery. Hardy independently accepted 1036 SAT models and 70 RUP proofs in the audit. All seven tested corruptions were rejected.

A 44-vertex blowup of the 11-vertex Mycielski graph remains UNKNOWN in standalone Equilibrium (minimum degree 12, cap 8). This is a limitation of this route, not a counterexample to every other CornfieldLabs route. Tests are finite, not a proof of universal polynomial-time 3-colorability. All timings are local. No claim of novelty of classical variable elimination, min-fill ordering, or local search is made.
