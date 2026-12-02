# CornfieldLabs Coloring | The Geometry of Impossibility

Roadmap experiment 6. Standard-library Python 3. Keep all existing modules.
Place `CornfieldLabs_Coloring.py`, `CornfieldLabs_Hardy_Coloring.py` and
`CornfieldLabs_Coloring_Audit.py` in the same directory. The independent
checker imports no solver. Original Hardy and Hardy Guard are unchanged;
use Hardy Coloring to verify this new format.

```sh
python CornfieldLabs_Coloring.py demo --full --out coloring_evidence
python CornfieldLabs_Hardy_Coloring.py verify coloring_evidence/mycielski-9.cnf coloring_evidence/mycielski-9.json
python CornfieldLabs_Coloring_Audit.py
python CornfieldLabs_Coloring.py solve problem.cnf --out proof.json
```

## Proof semantics

Every disjoint positive choice group supplies at least one selected color.
An edge is admitted only if each same-color pair of literals is forbidden
by a binary input clause. Thus every satisfying assignment induces a proper
coloring of the certified subgraph, even if several colors are selected at
one vertex. Extra clauses need not be used to establish a contradiction.
The input binding is a SHA-256 digest of normalized CNF and variable count.
The checker verifies all cited premises anew, and accepts SAT only with a
complete satisfying assignment.

The `coloring-v1` tree has four rules:

* Clique: a complete graph on r distinct vertices requires r colors.
* Odd cycle: an odd cycle requires at least three colors.
* Join: pairwise complete cross adjacency between disjoint proof supports
  forces disjoint palettes, so their lower bounds add.
* Mycielski: given a certified base requiring at least q >= 2 colors,
  one distinct shadow per base vertex has edges to every base neighbor,
  and a distinct apex is adjacent to all shadows. In any putative q-coloring,
  replace the colors of all base vertices with the apex color by their
  shadow colors. No adjacent vertices both had the apex color, and each
  replacement differs from every unchanged neighbor. The resulting base
  coloring uses at most q-1 colors, contradiction. Thus the bound rises by one.

Each rule is sound under extra edges. Induction on the proof tree proves
soundness of the lower bound. The checker rejects a contradiction unless
that bound exceeds the number of available colors. Checking these explicit
premises is polynomial in the input and certificate lengths; discovery is
not a complete graph-coloring algorithm. The underlying graph theorems
are classical mathematics. The certificate format and recognizer integrate
these rules within CornfieldLabs.

## Experimental scope

The automatic recognizer chooses a common width of disjoint positive choice
clauses and aligns color coordinates across binary exclusions. It can miss
other encodings, signed groups, overlapping groups, arbitrary subgraphs or
Mycielski obstructions concealed by extra edges. The solver may return
UNKNOWN, including when bounded DSATUR cannot find a full SAT assignment.
The parser materializes CNF, and the independent checker imposes a 16 MiB
certificate-file limit and proof depth limit. No universal polynomial-time
SAT or coloring claim is made. Timings vary by hardware. The finite tests
are not a formal verification of the Python implementation.

`coloring_results.txt` contains the local demonstration, exhaustive audit,
and independent CLI replay output. The full demo generates its own evidence.
The audit checks every labeled simple graph of 1 through 5 vertices at every
palette size from 1 through its vertex count against exhaustive coloring,
plus arbitrary CNF and deliberately forged certificates.

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0.
