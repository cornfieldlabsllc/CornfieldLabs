# CornfieldLabs — Practitioner Reproducibility Audit

**Genesis, Orchestra and Cultivator | CornfieldLabs LLC | December 2026**

This companion documents the full-project integration audit. `CornfieldLabs_Audit.py` is the original `experiment.py` from the archived audit, renamed for clarity without changing its contents. The original project files are not modified.

## Requirements

Python 3.10+ and these four project files in the same directory as the audit script:

- `CornfieldLabs.py`
- `CornfieldLabs_Orchestra.py`
- `CornfieldLabs_Cultivator.py`
- `cornfieldlabs_proof_checker.py`

Use Python without the `-O` flag: the experimental harness uses assertions to detect errors. No third-party packages are required. The script writes JSON to standard output; the repeated-component experiment uses a temporary directory for its evidence cache.

## Reproduce the audit

From the repository root:

```bash
python CornfieldLabs.py selftest --trials 120 --seed 918243
python CornfieldLabs_Orchestra.py orchestra-test --trials 180
python CornfieldLabs_Cultivator.py selftest --trials 200
python CornfieldLabs_Audit.py . > audit_results.json
```

The first three commands run the historical built-in test suites; the last runs the six additional integration experiments. The script can also accept the path to another directory containing the four source files.

## Experiments and recorded outcomes

| Experiment | Recorded result |
| --- | --- |
| Core engine runs | 1,512 on 126 small formulas across 12 engines |
| Orchestra decisions | 180 correctness comparisons |
| Cultivator decisions | 600 correctness comparisons |
| Total above | 2,175 correct decisions, 117 UNKNOWN, no incorrect decisions detected |
| Compiler projection checks | 3,200 passed |
| Built-in spectral simulation | 200 trials |
| Repeated components | 60 components, 1 worker launch, 59 within-run cache hits |
| Persistent evidence | A previously verified answer was retrieved and rechecked on the second run |
| Portable contradiction proof | 499 bytes of compact JSON evidence; forged empty proof rejected |
| Repetitive circuit | 101 to 1 allocated gate variables; 405 to 4 clauses |
| Scheduling | 12 jobs assigned valid slots |
| Additional noisy simulation | 19/20 planted SAT cases verified; contradiction remained UNKNOWN |
| Hard random 3-SAT (24, 40, 60, 80 variables) | 3/3, 3/3, 1/3, 0/3 completed under the stated budgets |

## Minimal application example

```python
from CornfieldLabs_Cultivator import cultivate
from cornfieldlabs_proof_checker import check

clauses = [[1, 2], [-1, 2], [1, -2]]
result = cultivate(clauses, 2, policy='none', routes=[])
print(result['verdict'])
if result['verdict'] != 'UNKNOWN':
    print('Verified:', check(clauses, 2, result['evidence']))
```

## Original experimental evidence

Unpack `CornfieldLabs_Full_Project_Audit.zip` into a directory named `audit_evidence` to obtain the exact original records, including `experiment.py`, `core.json`, `orchestra.json`, `cultivator.json`, `experiment.json`, `contradiction.cnf` and `contradiction_proof.json`.

Independently check the archived contradiction:

```bash
python cornfieldlabs_proof_checker.py audit_evidence/contradiction.cnf audit_evidence/contradiction_proof.json
```

The expected output is `{"verified": true}`. The audit JSON includes source SHA-256 hashes. These identify the tested local source versions, not an independently retrieved GitHub commit.

## Interpret the results correctly

The correctness suites count repeated decisions across engines, rather than 2,292 unique problems. The first repeated-component timing includes worker startup; the second retrieves an already verified answer. The circuit example deliberately repeats gates. The noisy spectral device is a digital simulation, and the planted examples are satisfiable by construction. The harder random tests disable worker routes and use the exact fallback with 150,000 Orchestra work events, 12,000 discovery work events and a three-second setting per instance. Timings and completed decisions under time limits can vary. Work events are not bit-complexity bounds. These finite results do not establish universal polynomial-time SAT or general solver superiority.

Known integration caveat: Cultivator supplies canonicalized clauses to Orchestra. Replay of the nested Orchestra ledger against raw, differently ordered input may fail. Replay with `checker.clean(clauses, n)` succeeds for the recorded case; the portable mathematical evidence can still be checked against the original clauses.

## License

The accompanying project is licensed under PolyForm Noncommercial 1.0.0; see the repository's LICENSE. Original source notices are preserved. Commercial licensing inquiries: CornfieldLabsllc@gmail.com.

CornfieldLabs — Where computational ideas grow.
