# 🌽 CornfieldLabs Collatz Omega XXI
## The Complete Arithmetic Engine

**Robert W. Jones | CornfieldLabs LLC | December 2026**

**21 research architectures. One executable. One reproducible mathematical research program.**

Collatz Omega XXI consolidates the complete CornfieldLabs Collatz research series into a single Python distribution. It brings together exact arithmetic, spectral memory, modular transport, cycle exclusion, inverse basins, population counting and critical-mass analysis in an inspectable research environment.

Rather than preserving only successful experiments, Omega XXI preserves the development itself: mathematical arguments, original implementations, experimental evidence, counterexamples to proposed methods, negative results and unresolved proof obligations.

The objective is to investigate the Collatz conjecture through reproducible mathematical discovery, where every claimed computational result can be examined and challenged.

## The mathematical problem

The research uses the shortcut Collatz map

$$
T(n)=\begin{cases}
n/2,&n\equiv0\pmod2,\\
(3n+1)/2,&n\equiv1\pmod2.
\end{cases}
$$

The universal conjecture asks whether every positive integer eventually reaches one. Many modules also use the accelerated odd map, which removes all factors of two after an odd operation.

## The complete architecture

| No. | Research module |
|---:|---|
| 01 | Omega |
| 02 | Persistent Descent |
| 03 | Collective Convergence |
| 04 | Recursive Closure |
| 05 | Arithmetic Extinction |
| 06 | Arithmetic Rigidity |
| 07 | Spectral Equilibrium |
| 08 | Spectral Carry Closure |
| 09 | Binary Extinction |
| 10 | Complexity Contraction |
| 11 | Spectral Discrepancy |
| 12 | Arithmetic Transport |
| 13 | Singularity Exclusion |
| 14 | Dual Arithmetic Closure |
| 15 | Adaptive Equilibrium |
| 16 | Spectral Memory Collapse |
| 17 | Arithmetic Burst Extinction |
| 18 | Inverse Basin Completion |
| 19 | Population Collapse |
| 20 | Final Harvest |
| 21 | Critical Mass Extinction |

Two supporting engines are included: Agent GI (including version 13 extensions) and the Ramanujan Protocol. Agent GI supplies native algebraic and logical certificate checks in selected experiments. Ramanujan supplies evidence integrity and replay machinery. Neither is presented as an oracle for universal arithmetic truth.

## What is contained in the executable?

- All 21 original Collatz Python modules and two supporting engines.
- Historical mathematical READMEs, experimental results and evidence files.
- Embedded bibliography, references and source fingerprints.
- SHA-256 integrity verification and Python source compilation checks.
- Individual module execution, deterministic experimental replay and complete archive extraction.

Original modules are restored byte-for-byte into isolated temporary directories when executed. Importing the master file does not execute the experiments. No mandatory third-party Python packages are required for the Collatz workflows. The full standalone Ramanujan SAT workflow may require other project files.

## Getting started

Download [CornfieldLabs_Collatz_Omega_XXI.py](CornfieldLabs_Collatz_Omega_XXI.py). Python 3.10 or newer is recommended.

List the architectures:

```bash
python CornfieldLabs_Collatz_Omega_XXI.py list
```

Check all embedded hashes and Python sources:

```bash
python CornfieldLabs_Collatz_Omega_XXI.py check
```

Read the mathematics or inspect the original source of module 21:

```bash
python CornfieldLabs_Collatz_Omega_XXI.py readme 21
python CornfieldLabs_Collatz_Omega_XXI.py source 21
```

Replay the final experiment or the entire series:

```bash
python CornfieldLabs_Collatz_Omega_XXI.py replay 21
python CornfieldLabs_Collatz_Omega_XXI.py replay all
```

Run an individual architecture with its native arguments:

```bash
python CornfieldLabs_Collatz_Omega_XXI.py run 21 -- --help
```

Reconstruct the full archive in a new directory:

```bash
python CornfieldLabs_Collatz_Omega_XXI.py extract Collatz_Research
```

Display the references, license and universal proof status:

```bash
python CornfieldLabs_Collatz_Omega_XXI.py references
python CornfieldLabs_Collatz_Omega_XXI.py license
python CornfieldLabs_Collatz_Omega_XXI.py status
```

Replay uses finite historical experiments; computational time and memory requirements vary by module and machine.

## Experimental milestones

| Verification or experiment | Recorded result |
|---|---:|
| Embedded file integrity | 88/88 PASS |
| Python source compilation | 23/23 PASS |
| Historical experimental replays at consolidation | 21/21 PASS |
| Final Harvest finite starting range | 1–8,388,607 |
| Critical Mass Extinction finite starting range | 1–1,048,575 |

These are local research results and reproducibility checks, not a numerical world record or an independently formalized proof of every mathematical argument in the archive.

## The critical-mass frontier

Let $E$ be the set of positive integers that never reach one. The research uses the Krasikov–Lagarias inverse-population theorem to obtain the conditional obstruction

$$
E\ne\varnothing\ \Longrightarrow\ \sum_{n\in E}n^{-21/25}=\infty.
$$

Critical Mass Extinction establishes an independent summable upper bound for the specified large-early-excursion population. The corresponding upper bound for the complete infinite survivor population is still unresolved.

**Universal proof status: OPEN.** The archive distinguishes exact scoped theorems, finite experimental evidence, conditional implications and unproved universal claims. Publication priority for the derived results is not asserted.

## Connection to CornfieldLabs Collatz Confluence

Omega XXI preserves the complete research lineage. [Collatz Confluence](README_COLLATZ_CONFLUENCE.md) is the companion integration layer connecting arithmetic certificates to the main CornfieldLabs Boolean solving architecture and HARDY's independent certificate checker.

The original 21 modules are not rewritten to depend on the main solver. Confluence provides the additive connection while retaining the original archive and evidence.

## References and sources

See [REFERENCES_AND_SOURCES.md](REFERENCES_AND_SOURCES.md) for the consolidated bibliography, historical source manifest and mathematical context. External mathematical results retain their original attribution.

## License

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.

**SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0**

[PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0)

Commercial uses not permitted by this license require separate authorization. Commercial licensing: CornfieldLabsllc@gmail.com.

---

*Preserve the discovery. Challenge the conjecture. Replay the evidence.*

🌽 **CornfieldLabs | Where computational ideas grow.**
