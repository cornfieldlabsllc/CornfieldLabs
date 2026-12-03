# 🌽 CornfieldLabs Collatz Confluence 1.0
## Arithmetic → Logic → Evidence

**Robert W. Jones | CornfieldLabs LLC | December 2026**

**Discover through arithmetic. Reason through geometry. Certify through computation. Verify through HARDY.**

Collatz Confluence connects the complete CornfieldLabs Collatz Omega XXI research archive to the main CornfieldLabs Orchestra solving architecture and the independent HARDY certificate checker.

Its purpose is to turn exact arithmetic reductions into proof-carrying Boolean problems. Instead of accepting a solver's verdict on authority, Confluence validates the arithmetic, reconstructs the Boolean formula and checks the resulting mathematical evidence independently.

## The architecture

```text
Collatz Omega XXI
        | historical research and replay
        v
Exact arithmetic reduction certificates
        |
        v
Compressed residue-cylinder cover
        |
        v
Boolean formula (flat or trie encoding)
        |
        v
CornfieldLabs.py / Orchestra
        |
        v
Portable SAT or UNSAT evidence
        |
        v
HARDY + arithmetic verification
        |
        v
Verified finite mathematical conclusion
```

The historical archive remains unchanged. Confluence is a separate integration module, not a replacement for Omega XXI, Orchestra or HARDY.

## Mathematical foundation

For the shortcut Collatz map $T$, a parity word of length $t$ determines the affine transport

$$
2^tT^t(n)=An+B,\qquad A=3^{\sum_{i=0}^{t-1}e_i},
$$

where $e_i$ is the parity at step $i$ and $B$ is the exact affine intercept.

A low-bit residue cylinder fixes the first $t$ parities when its depth is at least $t$. Because the reduction inequality is affine, checking its least and greatest members can establish strict reduction for every member of that cylinder. Singleton cylinders can be replayed beyond their depth.

Confluence implements two arithmetic modes:

- **Forward:** establish a strict descent to a smaller positive integer.
- **Bridge:** also allow a smaller positive odd predecessor $z=(2T^t(n)-1)/3$ when the divisibility condition holds throughout the cylinder. Since $T(z)=T^t(n)$, the two trajectories share their eventual convergence status.

Each certified cylinder blocks the corresponding assignment in a Boolean formula representing uncovered starting integers. The flat encoding uses blocking clauses; the trie encoding compresses the low-bit coverage structure.

If the reconstructed formula is UNSAT, and all arithmetic certificates are valid, no uncovered integer remains in the specified range. When that range starts at two, strong induction establishes convergence through its upper endpoint. A range starting above two establishes only a local reduction cover.

## Repository layout

Place the files together in the main CornfieldLabs repository:

```text
CornfieldLabs/
├── CornfieldLabs.py
├── CornfieldLabs_Hardy.py
├── CornfieldLabs_Collatz_Omega_XXI.py
├── CornfieldLabs_Collatz_Confluence.py
├── README_COLLATZ_OMEGA_XXI.md
├── README_COLLATZ_CONFLUENCE.md
└── REFERENCES_AND_SOURCES.md
```

Confluence requires Python 3.10 or newer and the standard library. The integration was tested with Orchestra 1.3 and HARDY 1.0.0. No external solver installation, network access or modification of the original engines is required for these workflows.

## Getting started

Run the integrated self-test:

```bash
python CornfieldLabs_Collatz_Confluence.py selftest
```

Generate a finite convergence certificate:

```bash
python CornfieldLabs_Collatz_Confluence.py prove --upper 4095 --out harvest.json
```

Independently verify the evidence:

```bash
python CornfieldLabs_Collatz_Confluence.py verify harvest.json
```

Reproduce the million-integer bidirectional reduction experiment:

```bash
python CornfieldLabs_Collatz_Confluence.py prove --upper 1048575 --horizon 256 --mode bridge --out million.json
python CornfieldLabs_Collatz_Confluence.py verify million.json
```

Explore the finite frontier with a deliberately short traversal horizon:

```bash
python CornfieldLabs_Collatz_Confluence.py prove --upper 255 --horizon 4 --encoding flat --out frontier.json
python CornfieldLabs_Collatz_Confluence.py verify frontier.json
```

Export the independently reconstructed Boolean formula in DIMACS format:

```bash
python CornfieldLabs_Collatz_Confluence.py verify harvest.json --export-cnf harvest.cnf
```

Check source fingerprints, replay the historical archive and display the mathematical contract:

```bash
python CornfieldLabs_Collatz_Confluence.py verify harvest.json --check-sources
python CornfieldLabs_Collatz_Confluence.py archive --replay all
python CornfieldLabs_Collatz_Confluence.py explain
```

Use fresh output filenames. The verifier normally requires only Confluence, HARDY and the evidence record; checking companion-source fingerprints additionally requires the original companion files. Resource budgets and query limits are exposed by `prove --help`.

## Experimental results

Recorded local benchmark: all integers from 2 through 1,048,575, with a traversal horizon of 256 and trie encoding.

| Measurement | Forward | Bridge |
|---|---:|---:|
| Integers covered | 1,048,574 | 1,048,574 |
| Arithmetic cylinders | 31,732 | 25,781 |
| Boolean variables | 63,483 | 51,581 |
| Boolean clauses | 126,926 | 103,122 |
| Coverage per cylinder | 33.04× | 40.67× |
| Solver verdict | UNSAT | UNSAT |
| HARDY verification | PASS | PASS |
| Recorded execution | 4.868 s | 3.768 s |

The bridge mode uses approximately 18.75% fewer cylinders on this benchmark. Coverage per cylinder measures the arithmetic representation, not a general SAT performance speedup. Timings are machine-dependent. Both large benchmark reports show no recorded native portfolio-route attempts; their results should not be attributed to a particular native route. The main Orchestra interface was invoked and HARDY accepted the resulting evidence.

### Adversarial verification

| Self-test | Recorded result |
|---|---:|
| Integrated SAT/UNSAT cases | 6/6 PASS |
| Brute-force arithmetic controls | 8,837 |
| Resealed forged records rejected | 56/56 |
| Native portfolio attempts in self-test | 4 |
| Legacy Omega finite-range comparison | PASS through 4,095 |

The adversarial tests recompute record hashes after tampering. Rejection therefore checks more than whether the original digest was changed. This is a finite adversarial audit, not a security guarantee against all possible forgeries.

## Evidence and verification semantics

| Result | Meaning |
|---|---|
| `CONVERGES_THROUGH_UPPER` | Verified strict reduction cover starting at two; convergence follows by induction. |
| `FINITE_REDUCTION_COVER` | Verified local reduction cover, starting above two. |
| `FINITE_HORIZON_SURVIVOR` | A checked arithmetic witness not reduced by the selected finite search. It is not a Collatz counterexample. |
| `UNRESOLVED` | The solver has not produced accepted SAT or UNSAT evidence. No certified conclusion. |

Verification checks the record digest, arithmetic cylinder validity, coverage statistics, reconstructed CNF fingerprint, mathematical claim scope and HARDY's SAT model or UNSAT proof. It does not trust a supplied CNF or solver verdict without checking. The million-integer bridge evidence used the `rup-v1` certificate format, checked against an exact input hash.

## Research status

**Universal Collatz convergence: OPEN.**

Confluence provides finite proof compilation and solver-independent evidence verification. It does not establish a universal Collatz theorem, polynomial-time general SAT, or the independent summable upper bound on the entire infinite survivor population. The original 21 mathematical architectures and their evidence remain accessible through [Omega XXI](README_COLLATZ_OMEGA_XXI.md).

## References and sources

See [REFERENCES_AND_SOURCES.md](REFERENCES_AND_SOURCES.md) for the full historical bibliography. The integration builds on the arithmetic reductions in the original Omega and Persistent Descent modules, exact Boolean coverage, and reverse unit propagation (RUP) proof checking. No publication priority is asserted.

## License

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.

**SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0**

[PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0)

Commercial uses not permitted by this license require separate authorization. Commercial licensing: CornfieldLabsllc@gmail.com.

---

*The mathematical conclusion must survive the evidence, not merely the enthusiasm of its discovery.*

🌽 **CornfieldLabs | Where computational ideas grow.**
