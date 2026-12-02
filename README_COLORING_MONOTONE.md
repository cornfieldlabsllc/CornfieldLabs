# CornfieldLabs Coloring Monotone and Pair Closure

Research prototype for certified polynomial-time preprocessing of 3-colorability. Not a complete polynomial-time solver. Keep the original source files.

Dependencies (existing repository modules): `CornfieldLabs_Coloring.py`, `CornfieldLabs_Hardy_Coloring.py`, `CornfieldLabs_Coloring_Closure.py`, `cornfieldlabs_proof_checker.py`. No third-party packages. All graph inputs use JSON `{"n": integer, "edges": [[u,v], ...]}` with vertices numbered 0 to n-1.

## Run in repository root

```
python CornfieldLabs_Coloring_Monotone.py selftest
python CornfieldLabs_Coloring_PairClosure.py selftest --out monotone_evidence
python CornfieldLabs_Coloring_PairClosure.py solve monotone_evidence/next_unresolved_graph.json monotone_evidence/pair_recovered_proof.json
python CornfieldLabs_Coloring_PairClosure.py export-rup monotone_evidence/next_unresolved_graph.json monotone_evidence/pair_recovered_proof.json
python CornfieldLabs_Hardy.py verify monotone_evidence/pair_recovered_proof.rup.cnf monotone_evidence/pair_recovered_proof.rup.json
python Coloring_Monotone_Holdout.py
```

Monotone reconstruction: for a candidate Mycielski apex, use minimum-cost shadow matching on adjacency differences. Retain base edges only when both required shadow edges exist. A proof on the retained subgraph is valid on the original supergraph. The verifier checks all supplied edges and replays Hardy Coloring's proof rules; it does not trust the matching. One-edge repair is bounded, not arbitrary subgraph enumeration. The original 11-vertex, 21-edge counterexample has a verified 20-edge obstruction.

Pair Closure: fix the root color to zero by color permutation symmetry. Under this assumption learn unary and binary exclusions only when unit propagation refutes the opposite assumptions. Four passes by default; there are O(n^2) possible exclusions and O(n^2) propagation work per test. For fixed passes the discovery work is O(n^4) in a standard adjacency representation (not including parsing and verification). The proof checker verifies the conditional RUP derivation. Export lifts it to ordinary unconditional RUP: rotate colors three ways and append the negated root literal to each learned clause; the final three root exclusions yield the empty clause. Hardy independently accepted the 100-step exported proof of the second counterexample.

## Limitations

Monotone recognition does not find every non-3-colorable subgraph. Pair Closure is an UNSAT-only procedure; it intentionally returns UNKNOWN on SAT instances. The combined holdout still has three unresolved SAT instances, one preserved with an exact satisfying assignment. Neither finite testing nor polynomial runtime on the implemented rules establishes completeness. All timings are local. Exact enumeration is used only as an experimental oracle, not in either discovery route. The export uses the canonical one-hot graph CNF, not arbitrary existing variable numbering. No old files were modified.
