# CornfieldLabs Orchestra 1.3 — Modular Edition

Robert W. Jones | CornfieldLabs LLC | December 2026

Orchestra is an optional coordination layer for the original CornfieldLabs Complete 1.2 Genesis Edition. It imports the original engines instead of embedding a second copy or modifying the historical source.

## Repository layout

```text
CornfieldLabs/
  CornfieldLabs.py                 # Original Genesis 1.2 core, unchanged
  CornfieldLabs_Orchestra.py       # New coordination layer
  cornfieldlabs_proof_checker.py   # Independent portable proof checker
  README.md                        # Original documentation
  README_ORCHESTRA.md              # This guide
  LICENSE                          # Existing PolyForm Noncommercial 1.0.0
```

Keep the three Python files in the same directory, with filenames and capitalization as shown. Python 3.10+ is required; no third-party packages are required. The add-on expects the original 14-module Genesis 1.2 core and checks the embedded source hashes. The portable checker is independently executable and does not import the core or Orchestra.

## Quick start

Save `problem.cnf`:

```text
p cnf 2 4
1 2 0
1 -2 0
-1 2 0
-1 -2 0
```

```bash
python CornfieldLabs_Orchestra.py orchestra problem.cnf --out result.json
python CornfieldLabs_Orchestra.py replay problem.cnf result.json
python CornfieldLabs_Orchestra.py verify problem.cnf result.json
python cornfieldlabs_proof_checker.py problem.cnf result.json
```

The first command coordinates the engines and produces evidence. Replay checks the deterministic input reduction and decomposition as well as final evidence. The independent checker validates the original SAT witness or RUP refutation, without trusting the coordinator's search.

## Research operations

```bash
python CornfieldLabs_Orchestra.py microscope problem.cnf
python CornfieldLabs_Orchestra.py orchestra problem.cnf --cache fragments.json --out result.json
python CornfieldLabs_Orchestra.py orchestra problem.cnf --proposals proposed_clauses.json
python CornfieldLabs_Orchestra.py orchestra-lab --out benchmark.json
python CornfieldLabs_Orchestra.py orchestra-test --trials 200
python CornfieldLabs_Orchestra.py archive
```

Proposals are JSON lists of candidate implied clauses, not executable code. Failed verification leaves a proposal unproved. The cache reuses only checked evidence. Resource limits can return UNKNOWN.

The original commands remain available unchanged:

```bash
python CornfieldLabs.py list
python CornfieldLabs.py solve problem.cnf --engine omega-genesis
```

## Python API

```python
from CornfieldLabs_Orchestra import orchestrate, verify_orchestra

clauses = [[1, 2], [-1, 2]]
result = orchestrate(clauses, 2)
print(result['verdict'])
assert verify_orchestra(clauses, 2, result)
```

## Verification and scope

The modular release was tested against the byte-identical original core: 200 exhaustive small-formula comparisons passed, together with proof lifting, corrupt proof/ledger rejection, budget exhaustion, proposal verification, cache reuse/corruption, graph coloring and subprocess scheduling tests. CLI proof verification, replay and the standalone checker also passed on the example contradiction above. The original core was unchanged. The earlier combined edition's competitive benchmark was not rerun for this packaging change.

Orchestra uses deterministic structural scheduling, not a trained AI scheduler. Its proof production and solving routes can require exponential resources. Hash-chain consistency does not authenticate execution; timing and worker searches are logged rather than independently replayed. Universal polynomial-time SAT is a research objective, not an established result.

## Licensing

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0. See the repository's LICENSE. Commercial licensing: CornfieldLabsllc@gmail.com.
