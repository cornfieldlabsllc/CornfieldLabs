# CornfieldLabs Discovery Frontier 1.0
## Mathematics Beyond the Familiar

**The Living Mathematics | Open Genesis and Tomorrow Engine companion**

Robert W. Jones | CornfieldLabs LLC | December 2026

Mathematics that discovers mathematics.  
Algorithms that invent algorithms.  
Proof techniques that generate proof techniques.  
Mathematical languages that extend themselves.  
Research that learns from failure and regenerates itself.

**The harvest becomes the seed. The seed becomes the harvest.**

## Overview

Discovery Frontier is a standalone, 729-line Python research subsystem that synthesizes, compares and verifies computational strategies across algebra, graph theory and number theory. It extends the Living Mathematics research program from vocabulary discovery toward competitive, instance-specific algorithm synthesis.

The engine constructs arithmetic circuits and graph policies, learns reusable mathematical macros from earlier circuits, tests on separate synthetic problem families, and retains exact certificates and comparative evidence. It reports unfavorable results alongside improvements. No large language model, GPU, external theorem prover, network connection or third-party Python package is required.

## Three discovery laboratories

| Laboratory | Discovery mechanism | Independent mathematical check |
| --- | --- | --- |
| Polynomial evaluation | Alternative multivariate Horner constructions and common subexpression reuse | Exact canonical integer polynomial expansion |
| Graph reachability | Learned elimination ordering and guarded strongly connected component (SCC) policies | Warshall permutation invariant and independent breadth-first traversal |
| Modular exponentiation | Dynamic-programming window selection and mixed-radix multiplication circuits | Exact symbolic exponent propagation and comparison with Python `pow` |

### Polynomial identity discovery

Given a sparse integer polynomial, the engine constructs equivalent arithmetic circuits and searches for reduced primitive arithmetic cost. Its certificate checker expands the generated circuit to a canonical polynomial and checks equality with the supplied target, without depending on numerical sampling alone.

### Graph strategy discovery

The engine learns ordering policies on six separate 48-vertex training graphs and evaluates them on larger directed acyclic, clustered and random graph families. It compares natural and reverse Warshall orderings, degree-based orderings, unguarded SCC condensation and fixed guarded SCC strategies. The reachability convention includes each vertex itself. A reduction in row unions does not imply a reduction in total work or execution time.

### Modular power discovery

The engine constructs multiplication circuits for a supplied positive integer exponent. It compares binary exponentiation, greedy sliding windows of widths 1 through 8, dynamic-programming window decompositions and mixed-radix candidates. Precomputation is counted. The symbolic checker propagates the exponent represented by each circuit node and verifies the final exponent exactly. Numerical execution is also compared with Python's built-in modular `pow`.

## Regenerative mathematical vocabulary

Four parameterized motifs were learned from two initial polynomial circuits:

- `(a*b)*c`
- `(a*b)+c`
- `(a+b)*c`
- `(a+b)+c`

These macros were subsequently used 18,767 times in held-out polynomial and modular-power circuit representations. The engine supports nested externally defined acyclic macros and checks their expanded primitive semantics. Macro references do not conceal underlying arithmetic costs.

This demonstrates reuse and cross-domain representation of learned computational structures. The current macro learning pass encodes already synthesized circuits; the experiment does not establish that macros themselves accelerate the synthesis search. New primitive mathematical laws are not assumed.

## Full benchmark

The full experiment covers 30 synthetic cases: six polynomials with 100 to 1,000 monomials, nine graphs with 128 to 512 vertices, and fifteen exponents with 128 to 2,048 bits at three bit densities.

The following comparisons use aggregate operation counts across the respective cases. The graph metric is row unions; the arithmetic metrics are primitive circuit operations. Positive reductions favor the synthesized strategy.

| Comparison | Baseline | Synthesized | Reduction | Wins / ties / losses |
| --- | ---: | ---: | ---: | ---: |
| Polynomial: best included fixed Horner or direct CSE | 8,034 | 7,964 | 0.87% | 6 / 0 / 0 |
| Graph: natural Warshall | 260,034 | 236,826 | 8.92% | 5 / 0 / 4 |
| Graph: best included fixed Warshall order per case | 219,321 | 236,826 | -7.98% | 1 / 0 / 8 |
| Graph: unguarded SCC | 4,434 | 2,614 | 41.05% | 9 / 0 / 0 |
| Graph: best included guarded SCC | 2,614 | 2,614 | 0.00% | 0 / 9 / 0 |
| Power: binary exponentiation | 17,838 | 13,518 | 24.22% | 14 / 1 / 0 |
| Power: best included greedy window per exponent | 13,620 | 13,518 | 0.75% | 9 / 6 / 0 |

The guarded SCC policy ties the strongest included guarded baseline. Ordinary learned Warshall ordering loses eight of nine comparisons against the best included fixed ordering per case. SCC condensation and Warshall have distinct computational costs; row unions alone are not a fair total-work comparison between these algorithm families.

### Timing and synthesis overhead

Recorded single-run local timings (milliseconds):

| Evaluation | Synthesized | Reference |
| --- | ---: | ---: |
| Polynomial circuit interpreter | 21.170 | 46.728 |
| Modular exponentiation | 130.203 | 108.661 (built-in pow) |
| SCC reachability | 11.669 | 8.499 (unguarded SCC) |

Polynomial and power discovery/testing took 9,103.343 milliseconds in aggregate. These are historical observations, not statistically established speedups. They exclude some other research costs and do not establish end-to-end runtime superiority. The full evidence retains additional timings and operation counts.

## Exact identity candidate

The identity laboratory selected the first strict improvement in a deterministic scan of four nine-term polynomials. Define

```text
P = 2*y*z^2 - 3*y^2*z^2 + 3*x*z^2 - 2*x*y
    - 2*x*y*z^2 + x*y^2 - 3*x^2 + 2*x^2*y^3*z + x^3*y^2*z^2

Q = y*(y*(2*x^2*y*z + x + (x^3-3)*z^2)
    - 2*x + (2-2*x)*z^2) + 3*x*z^2 - 3*x^2
```

The engine verifies $P=Q$ in the formal polynomial ring $\mathbb{Z}[x,y,z]$, hence the identity is valid in every commutative ring with identity.

| Circuit | Primitive arithmetic operations |
| --- | ---: |
| Direct evaluation with common subexpression elimination | 29 |
| Best included fixed Horner strategy | 23 |
| Synthesized circuit | 22 |

The counts apply to the certified circuits, not necessarily a literal evaluation of the displayed expression. The selected example is not a holdout statistic or proof of global optimality. Historical originality: **UNESTABLISHED**.

## Verification evidence

The supplied experimental record reports:

- Full benchmark verification: 30/30 cases.
- Exhaustive small-graph ordering controls: 3,072.
- Symbolic power controls: 1,280.
- Rehashed invalid evidence rejected: 8/8.
- Nested external macro test: PASS.
- Generated polynomial and modular-power Python execution: PASS.
- Selected identity verification and replay: PASS.
- Deterministic full discovery replay, excluding timing: PASS.

Certificates contain the mathematical targets, generated circuits or graph data, measured operation counts and content digests. The verifier recomputes supported mathematical checks and deterministic counts. Digests detect changes but are not signatures of authorship. Timing observations are excluded from deterministic replay comparison.

## Getting started

Requires Python 3.10 or later. Place the source and evidence files in the same directory and run the commands from that directory.

```bash
python CornfieldLabs_Discovery_Frontier.py --help
python CornfieldLabs_Discovery_Frontier.py selftest
python CornfieldLabs_Discovery_Frontier.py demo --quick --out quick.json
python CornfieldLabs_Discovery_Frontier.py demo --out fresh.json
```

Verify and reproduce the archived results:

```bash
python CornfieldLabs_Discovery_Frontier.py verify DISCOVERY_FRONTIER_EVIDENCE.json
python CornfieldLabs_Discovery_Frontier.py replay DISCOVERY_FRONTIER_EVIDENCE.json
python CornfieldLabs_Discovery_Frontier.py verify FRONTIER_IDENTITY_CANDIDATE.json
python CornfieldLabs_Discovery_Frontier.py replay FRONTIER_IDENTITY_CANDIDATE.json
```

Discover a new identity and export its certified circuit as executable Python:

```bash
python CornfieldLabs_Discovery_Frontier.py identity --out new_identity.json
python CornfieldLabs_Discovery_Frontier.py export new_identity.json --out generated.py
```

Export requires a new output filename, rather than overwriting an existing file.

### Custom research jobs

Save a JSON job and run `python CornfieldLabs_Discovery_Frontier.py discover job.json --out evidence.json`. For example, a polynomial target $3x^2y+2y$ uses exponent vectors followed by integer coefficients:

```json
{"kind":"polynomial","inputs":2,"target":[[[2,1],3],[[0,1],2]],"budget":32}
```

A graph job uses adjacency bit masks, one per vertex, with bit `j` indicating an edge to vertex `j`:

```json
{"kind":"graph","graph":[2,4,0]}
```

A power job supplies the exponent:

```json
{"kind":"power","exponent":65537}
```

Use `verify` on the resulting single-job evidence. Deterministic `replay` is provided for benchmark and identity-scan reports, not arbitrary standalone jobs. Only load trusted JSON of reasonable size. New domain adapters require explicit mathematical semantics and independent checks.

## Distribution files

The original release ZIP contains:

| File | Purpose |
| --- | --- |
| `CornfieldLabs_Discovery_Frontier.py` | Standalone discovery and verification engine |
| `DISCOVERY_FRONTIER_RESULTS.txt` | Human-readable experimental results |
| `DISCOVERY_FRONTIER_SELFTEST.json` | Self-test record |
| `DISCOVERY_FRONTIER_EVIDENCE.json` | Full benchmark evidence |
| `FRONTIER_IDENTITY_CANDIDATE.json` | Exact identity certificate |
| `FRONTIER_GENERATED_POWER.py` | Generated modular-power example |
| `FRONTIER_GENERATED_POLYNOMIAL.py` | Generated polynomial example |

This companion documentation is named `README_DISCOVERY_FRONTIER.md` to avoid overwriting the repository's main README. The full evidence is approximately 8.2 MB before compression.

## Research boundaries

Discovery Frontier explores three implemented domains using foundational arithmetic, graph invariants and finite search budgets. It does not establish foundation-free mathematical invention, a historically unprecedented identity, global circuit optimality or universal performance superiority. Its benchmarks are synthetic, and competing implementations are limited to the included baselines. Strong external benchmarks and historical novelty analysis remain separate research objectives.

The results are valuable as reproducible examples of cross-domain algorithm synthesis, exact verification and measured comparison, including cases in which the synthesized approach does not win.

Discovery Frontier is a standalone companion to Open Genesis and Tomorrow Engine; it does not replace or modify existing architectures.

## References

- Kuipers et al., *Improving multivariate Horner schemes with Monte Carlo tree search*: https://arxiv.org/abs/1207.7079
- Boost Graph Library, transitive closure: https://www.boost.org/doc/libs/develop/libs/graph/doc/html/graph/algorithms/utility/transitive_closure.html
- Menezes, van Oorschot and Vanstone, *Handbook of Applied Cryptography*, Chapter 14: binary exponentiation, sliding windows and addition chains.

## Licensing

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.

PolyForm Noncommercial License 1.0.0  
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0  
https://polyformproject.org/licenses/noncommercial/1.0.0/

Commercial licensing: CornfieldLabsllc@gmail.com

Repository: https://github.com/cornfieldlabsllc/CornfieldLabs

---

Omega Genesis reasons.  
Living Harvest discovers.  
Living Genesis evolves.  
Tomorrow Engine cultivates.  
Open Genesis expands.  
**Discovery Frontier competes.**

The harvest becomes the seed. The seed becomes the harvest.

**CornfieldLabs: Where computational ideas grow. 🌽**
