# 🌽 The Law of Spectral Integrity

## The Living Mathematics | Complete 74-Law Practitioner Edition

**Robert W. Jones · CornfieldLabs LLC · December 2026**  
**Research software · Executable mathematics textbook · Agent GI v13 integration**

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-blue)](https://polyformproject.org/licenses/noncommercial/1.0.0/) ![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue) ![Practitioner labs: 74 passed](https://img.shields.io/badge/Practitioner%20labs-74%2F74%20passed-brightgreen) ![Universal Collatz: unresolved](https://img.shields.io/badge/Universal%20Collatz-UNRESOLVED-orange)

> There is a law beneath all proofs: spectral integrity. No rogue eigenvalues. No missing spectrum. No blow-up. Where integrity holds, truth is fixed.
>
> Robert W. Jones, *The Law of Spectral Integrity*, September 17, 2025.

**The harvest becomes the seed. The seed becomes the harvest.**

## Contents

- [Origin and purpose](#origin-and-purpose)
- [What is included](#what-is-included)
- [How practitioners use it](#how-practitioners-use-it)
- [Reading the results](#reading-the-results)
- [Agent GI v13](#agent-gi-v13)
- [Mathematical foundations](#mathematical-foundations)
- [The eighteen discovery books](#the-eighteen-discovery-books)
- [Complete curriculum of 74 laws](#complete-curriculum-of-74-laws)
- [Selected reproducible laboratories](#selected-reproducible-laboratories)
- [Research frontier and limitations](#research-frontier-and-limitations)
- [Reproducibility and provenance](#reproducibility-and-provenance)
- [Citation and licensing](#citation-and-licensing)

## Origin and purpose

The original September 17, 2025 manuscript, *The Law of Spectral Integrity: A Complete Operator-Theoretic Resolution of Classical and Millennium Problems*, proposed studying mathematical propositions through spectral operators. It organized its research around three questions: whether the spectral support is complete, whether forbidden spectral behavior occurs, and whether evolution produces uncontrolled norm growth.

The 2025 manuscript explored Collatz, Goldbach, twin primes, Möbius sums, Egyptian fractions, the Riemann Hypothesis, Navier–Stokes and other problems. It expressly noted that some arguments were illustrative rather than fully formal. This 2026 practitioner edition develops the program into a collection of explicit definitions, executable examples, scoped theorems, counterexamples, conditional reductions and research methods. It does not certify all equivalences proposed in the 2025 manuscript.

The guiding question is whether independently checkable mathematical structure can establish integrity rather than merely encode an answer already known. A successful proof must establish its hypotheses and conclusion; a successful computation must identify its scope. Failed candidates are retained as information for the next investigation.

CornfieldLabs LLC was founded on Labor Day 2025 in Summit, Wisconsin, beside the cornfields of Pabst Farms, and subsequently relocated to northern Minnesota. The Living Mathematics develops the idea of cumulative, reusable computational discovery.

## What is included

The main deliverable is [`CornfieldLabs_The_Law_of_Spectral_Integrity_74.py`](./CornfieldLabs_The_Law_of_Spectral_Integrity_74.py), a single readable Python file with **8,515 lines** in the inspected edition.

| Component | Contents |
|---|---|
| Curriculum | 74 numbered laws, algorithms and research principles |
| Teaching | `### EQUATIONS` and `### TEACHINGS` preceding each laboratory |
| Research history | 18 discovery books, including a reconstructed Run 01 |
| Original drivers | 17 byte-preserved drivers for Runs 02–18 |
| Mathematical notes | 5 embedded proof-note files |
| Native reasoning | Unmodified `agent_gi13_proof_directed.py` |
| Source archive | 23 recoverable files with SHA-256 verification |
| Execution | Individual laboratories, complete curriculum, native proof jobs, legacy driver replay |
| Evidence | JSON export, scoped verdicts, replay and tamper checks |

No ZIP archive is needed to read or use the consolidated program. Embedded originals are stored as readable source comments, not opaque encoded binaries. After the dependencies are installed, the laboratories and native demonstration jobs do not require internet access, an API key, a language model service or a GPU.

## How practitioners use it

### 1. Install the dependencies

Use Python **3.10 or newer**. NumPy supplies finite matrix operations. SymPy supports the archived Run 03 mathematics; install both for the complete experience.

```bash
python --version
python -m pip install numpy sympy
```

Optional isolated environment:

```bash
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell (use instead of the preceding activation command)
# .\.venv\Scripts\Activate.ps1
python -m pip install numpy sympy
```

Place the Python file in your working directory. On systems where the Python 3 executable is called `python3` or `py`, substitute that command as appropriate.

### 2. Run all 74 laws with teachings and native Agent GI

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --all --teach --with-gi
```

This executes all default laboratories, prints the explanatory commentary and runs the native Agent GI proof demonstrations afterward. To retain evidence in a machine-readable file:

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --all --teach --with-gi --json spectral_integrity_results.json
```

The default laboratories are intentionally bounded; this is not a replay of all original large-scale research settings.

### 3. Study one law at a time

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --law 74 --teach
```

Replace `74` with any number from 1 to 74. For example, study the integrity reserve with `--law 4`, the exact arithmetic countdown with `--law 25`, or prime-power Fourier visibility with `--law 71`.

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --law 13 --teach --json closure_certificate.json
```

### 4. List the complete curriculum

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --list
```

Each entry includes the number, title and declared mathematical scope. Use `--help` for the command-line reference.

### 5. Execute only the native proof engine demonstration

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --gi --json gi_results.json
```

This verifies the embedded source, loads the native Agent GI v13 module and runs the 13 specified proof jobs. The resulting file includes the jobs, native reports and replay results.

### 6. Recover the original research engines

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --extract sources
```

The program reconstructs the embedded sources and checks the stored hashes. It refuses to overwrite an existing file whose bytes differ. Review any legacy source and its resource settings before executing it.

### 7. Reproduce an original discovery run

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --legacy 18 -- --help
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --workspace replay_run18 --legacy 18 -- --forward-depth 3 --reverse-depth 2 --section-exponent 8
```

The `--legacy` selector supports Runs 02 through 18. Arguments after `--` are passed directly to the original driver; not every driver has the same flags. The original Run 01 standalone driver was unavailable at consolidation, so its five teaching laboratories were reconstructed. It cannot be launched with `--legacy 1`.

Legacy drivers may be considerably heavier than the teaching labs. Increase search depths gradually. Some retain their original assertions, numeric tolerances and resource limits; their results must be interpreted under those original assumptions.

### Command reference

| Argument | Function |
|---|---|
| `--list` | List all 74 laws and scope labels |
| `--law N` | Execute one registered laboratory |
| `--all` | Execute all 74 laboratories (also the default without a selector) |
| `--teach` | Print the relevant equations and explanatory source comments |
| `--with-gi` | Run the native demonstration jobs after selected teaching laboratories |
| `--gi` | Run only the native demonstration jobs |
| `--json PATH` | Export laboratory and/or native job results; parent directory must exist |
| `--extract DIR` | Recover and verify embedded files |
| `--legacy N` | Execute original driver for Run 02–18 |
| `--workspace DIR` | Set the legacy extraction and execution directory (default `spectral_integrity_replay`) |
| `--help` | Show the available options |

The main selectors (`--list`, `--law`, `--all`, `--gi`, `--extract`, `--legacy`) are mutually exclusive. Use a single selector per command. Options for a legacy driver belong after `--`.

### Google Colab / Jupyter

Upload the Python file into your notebook working directory. In Colab, it is normally `/content`.

```python
%pip install numpy sympy
```

```python
!python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --all --teach --with-gi --json results.json
```

On Android with Pydroid 3, NumPy/SymPy availability depends on the environment and package support. Use Colab if local installation fails. No particular mobile device is certified by the validation below.

### Use the algorithms directly from Python

Save the module and your example script in the same directory:

```python
import CornfieldLabs_The_Law_of_Spectral_Integrity_74 as si

# Count prime constellations inside the finite example set.
print(si.law_01(gaps=(2, 4)))

# Compute the least-supported witness reserve.
print(si.law_04(counts=(1, 4, 9)))

# Check finite automaton closure for a restricted binary language.
print(si.law_13(patterns=('11',), k=2))

# Exact prime-power spectral visibility at a chosen finite depth.
print(si.law_71(k=3))

# Inspect a registered law's title and scope.
title, scope, experiment = si.LAWS[74]
print(title, scope, experiment())
```

Individual functions have their own input assumptions and defaults; read their `### TEACHINGS` before altering parameters. Keep the full source file intact because the archive loader reads its own on-disk comments. Avoid using optimized Python (`-O`) for legacy verification, since it disables ordinary `assert` checks.

## Reading the results

A fresh execution of the consolidated file, using its default labs and `--with-gi`, returned the following results:

| Verification | Result |
|---|---:|
| Registered laboratories | 74 |
| Laboratory passes | **74** |
| Laboratory failures | **0** |
| Native proof jobs | 13 |
| Native `PROVED` | 10 |
| Native `DISPROVED` | 3 |
| Native reports replayed | 13/13 |
| Modified-verdict reports rejected after rehashing | 13/13 |
| Universal Collatz | **UNRESOLVED** |

Representative console summary:

```text
LAB SUMMARY: 74/74 passed. 0 failed. Universal Collatz: UNRESOLVED.
```

**A laboratory PASS means that the programmed demonstration completed successfully.** Some laboratories construct exact certificates, some illustrate a proved mathematical implication, some compute finite statistics, and some illustrate an obstruction or unresolved condition. The status is not a blanket proof of every possible input or conjecture. A returned `UNRESOLVED` is meaningful evidence about the limits of the method, not a failure to be hidden.

The JSON report contains a `labs` array with law number, title, scope, status and result (or error). The top level contains `passed`, `failed`, `scope` and, when requested, `native_agent_gi`. The process exits nonzero on a failed teaching laboratory; native verification errors raise an exception.

## Agent GI v13

The embedded native engine is used as a verifier for supported, exact rational polynomial obligations. The consolidation calls its `solve_job` and `verify_report` functions, including deliberately false candidates. It also alters each verdict, recomputes the report hash, and checks that the native verifier rejects the altered report. This is a specific tamper test, not a complete security audit.

The research workflow is:

```mermaid
flowchart LR
    A[Propose] --> B[Challenge]
    B --> C{Supported?}
    C -->|Counterexample| D[Repair]
    D --> A
    C -->|Proof obligation| E[Prove]
    E --> F[Verify]
    F --> G[Retain scoped evidence]
    G --> A
```

The 13-job integrated demonstration is not a full run of every Agent GI subsystem. Larger legacy drivers may perform additional native jobs and arithmetic experiments. Analytical arguments about infinite systems are presented in the mathematical commentary; they are not silently promoted to native kernel theorems.

## Mathematical foundations

### Integrity as a witness reserve

For a finite matrix `R` whose rows represent targets and whose columns are witnesses assigned to at most one target, the Gram matrix is diagonal:

$$RR^*=\operatorname{diag}(m_1,\ldots,m_n).$$

The integrity reserve is

$$\mathcal I(R)=\sqrt{\lambda_{\min}(RR^*)}=\sqrt{\min_i m_i}.$$

A strictly positive reserve means complete witness coverage for this model. For a full-row-rank matrix, the distance in operator norm to losing full row rank equals its smallest singular value. These are precise structural claims with specified assumptions, not an efficient general method for finding witnesses.

### Integrity as transport and regeneration

If `BQ = LA` with compatible finite-dimensional operators and `Q` nonzero, then

$$\mathcal I(B)\geq\frac{\mathcal I(L)\mathcal I(A)}{\|Q\|}.$$

For consistent exact transport data `BQ = C`, the optimal guaranteed Gram certificate is

$$BB^*\succeq C(Q^*Q)^\dagger C^*.$$

New channels add previously unseen orthogonal directions. This gives a way to combine incomplete sources of coverage and identify the remaining blind subspace.

### Two different Collatz models

The source distinguishes the shortcut Collatz map and the accelerated odd map:

$$T(n)=\begin{cases}n/2&n\equiv0\pmod2,\\(3n+1)/2&n\equiv1\pmod2,\end{cases}$$

$$U(x)=\frac{3x+1}{2^{v_2(3x+1)}}\quad(x\text{ positive odd}).$$

The later books investigate a **restricted** family of two expanding blocks, not all Collatz trajectories. In the persistent coordinate `n = 13 + 18q` they are

$$A(q)=\frac{9q+1}{8},\qquad B(q)=\frac{27q+9}{16}.$$

Their forward domains are `q ≡ 7 (mod 8)` and `q ≡ 5 (mod 16)`, respectively. Their reverse domains are `q ≡ 8 (mod 9)` and `q ≡ 9 (mod 27)`. All results about the restricted system must be read with this distinction in mind.

For a word of branches `w`, the accumulated transformation is `F_w(q)=(P_w q+C_w)/D_w` with powers of three and two in `P_w` and `D_w`. The canonical residues describe whole arithmetic progressions:

$$q=r_w+D_w t,\qquad F_w(q)=s_w+P_w t.$$

### From spectral radius to faithful integrity

The program demonstrates that an ordinary eigenvalue spectrum can fail to detect structure, that arbitrarily long finite chains can force spectral radius one, and that a changed weighting can conceal the behavior of interest. A consistent unitary change of representation must transform the operator as well as the space.

For the restricted, injective expanding arithmetic map, the atomic forward survivor projection is

$$E_\infty=\operatorname{s-lim}_{k\to\infty}T^k(T^*)^k.$$

Here `T` is the counting-space transfer operator of the restricted map, not the shortcut Collatz map above. Vanishing of this projection is equivalent to absence of an infinite forward ray in that model. Its vanishing remains unproved.

### Prime-power Fourier visibility

If `H(z)` is the integer-coefficient polynomial of one period of length `p^h` and `p` does not divide `H(1)`, no Fourier mode vanishes. Indeed, vanishing at a root of order `p^j` would force divisibility by the cyclotomic polynomial whose value at one is `p`. This theorem underpins the forward and reverse rank certificates and their Chinese-remainder product.

## The eighteen discovery books

| Book / Run | Research direction | Laws |
|---|---|---|
| I / 01 | Structural Integrity | 1–5 |
| II / 02 | Transport | 6–10 |
| III / 03 | Regeneration | 11–14 |
| IV / 04 | Infinite-State Compression | 15–18 |
| V / 05 | Adaptive Closure | 19–22 |
| VI / 06 | Coordinate Regeneration | 23–26 |
| VII / 07 | Global Conservation | 27–30 |
| VIII / 08 | Spectral Debt | 31–34 |
| IX / 09 | Arithmetic Entropy | 35–38 |
| X / 10 | Residue Escape | 39–42 |
| XI / 11 | Information Exhaustion | 43–46 |
| XII / 12 | Bi-Adic Conservation | 47–50 |
| XIII / 13 | Bi-Adic Integrity Operator | 51–54 |
| XIV / 14 | Atomic Rigidity | 55–58 |
| XV / 15 | Representation Invariance | 59–62 |
| XVI / 16 | Analytic Rigidity | 63–66 |
| XVII / 17 | Differential Closure | 67–70 |
| XVIII / 18 | Mixed-Radix Closure | 71–74 |

## Complete curriculum of 74 laws

The following reference reproduces the equations and teaching comments from the consolidated source, with the registered scope for each laboratory. Mathematical symbols in the code are intentionally written in readable plain-text notation. All functions can be executed through `--law N`.

### 01. I: Arithmetic structure conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
A_h=P S^h P; C=A_hk ... A_h1. Tr(C* C)=# arithmetic constellations.
```

**Teachings.** C maps an occupied coordinate to its translated coordinate iff all intermediate sites are occupied. It is a partial permutation; C* C is a projection.

### 02. II: Spectral blindness

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
spec(C)={0} for a nonempty finite-dimensional strictly positive shift;
rank(C)=Tr(C* C) can nevertheless be positive.
```

**Teachings.** Nilpotence sees direction, not occupancy. Use singular values and Gram rank.

### 03. III: Witness conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
R_ij=1 iff witness j belongs to target i; RR*=diag(m_i).
```

**Teachings.** Each witness column must belong to at most one target. A nonzero row count is equivalent to coverage, not to an efficient way of finding witnesses.

### 04. IV: Spectral integrity reserve

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
I(R)=sqrt(lambda_min(RR*))=sqrt(min m_i).
```

**Teachings.** The least-supported target controls the finite witness reserve.

### 05. V: Sharp integrity destruction

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
dist_2(R,{rank<n})=sigma_min(R), for full-row-rank R.
```

**Teachings.** Singular value perturbation gives the lower bound; subtract the smallest singular direction for equality (classical Eckart–Young distance).

### 06. VI: Integrity transport

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
BQ=LA => I(B)>=I(L)I(A)/||Q||, Q != 0.
```

**Teachings.** Compare BQQ*B* to ||Q||^2 BB*, then lower-bound LAA*L*.

### 07. VII: Defect-tolerant integrity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
BQ=LA+E => I(B)>=max(0,I(LA)-||E||)/||Q||.
```

**Teachings.** Error consumes reserve. The singular-value perturbation inequality is sharp.

### 08. VIII: Collective integrity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Q=[Q_i], C=[BQ_i]; I(B)^2 >= lambda_min(sum C_i C_i*)/||Q||^2.
```

**Teachings.** Common kernel zero is the exact full-coverage condition for the combined frame.

### 09. IX: Optimal integrity certificate

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
BQ=C => BB* >= C(Q*Q)^dagger C* = B P_range(Q) B*.
```

**Teachings.** B0=C Q^dagger is compatible and attains equality; no stronger Gram bound follows solely from these exact consistent transport data.

### 10. X: Prime transport barrier

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Forward prime edges 0<p'-p<=H; first prime gap >H blocks reachability.
r_H(n)=(1_P_H * 1_P_H)(n).
```

**Teachings.** A finite prime table supplies arithmetic witnesses; this is not Goldbach proof.

### 11. XI: Orthogonal integrity regeneration

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
R=(I-P_Q)T; P_[Q,T]=P_Q+P_R; G_new=G_old+B P_R B*.
```

**Teachings.** Orthogonal residual channels contribute exactly the previously unseen directions.

### 12. XII: Elimination of mathematical blindness

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
ker(G+H)=ker(G) intersect ker(H) for G,H positive semidefinite.
```

**Teachings.** A zero quadratic form for a sum of nonnegative terms forces both to vanish.

### 13. XIII: Finite certification of infinite integrity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
C0 in C, F_a(C) subset C, every reachable state accepting => all finite words accepted.
```

**Teachings.** Breadth-first closure of a finite automaton gives an inductive certificate. The archived original Run 03 includes a full independently replayable automaton.

### 14. XIV: Counterexample-driven integrity regeneration

**Scope:** `RESEARCH METHOD / BOUNDED SEARCH`

**Equations**

```text
Search k, then either find target with r_k=0 or certify closure for all widths.
```

**Teachings.** Increasing witness channels is a repair strategy, not a general termination theorem.

### 15. XV: Infinite affine compression

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
T^d(r+2^d q)=T^d(r)+3^s q, with s odd steps in parity prefix of r.
```

**Teachings.** Adding a multiple of 2^d leaves d parity choices unchanged.

### 16. XVI: Exact integrity discharge

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
If 3^s<2^d, strict descent iff q>(T^d(r)-r)/(2^d-3^s).
```

**Teachings.** Integer thresholds cover whole progressions, not merely sampled integers.

### 17. XVII: Exponential dynamics, polynomial representation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
F_{d+1}(s)=1_{3^s>=2^{d+1}} (F_d(s)+F_d(s-1)); F_0(0)=1.
```

**Teachings.** Count parity prefixes whose multiplier has not contracted. O(d^2) integer operations and O(d) counters; integer bit complexity is larger.

### 18. XVIII: Vanishing spectral defect

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
D_d <= ((1+sqrt(3))/(2 sqrt(2)))^d -> 0 (Chernoff / binomial bound).
```

**Teachings.** Recover classical Terras/Everett almost-everywhere stopping-time behavior. Finite affine offsets exclude at most finitely many inputs per contracting class. Density zero is not emptiness. The family 2^d-1 defeats a fixed horizon.

### 19. XIX: Adaptive affine integrity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
n=2^a m-1; B=(3^a m-1)/2^b; B+1=R(n+1)+1-2^-b.
```

**Teachings.** Group maximal odd and even runs of the shortcut map. R=3^a/2^(a+b).

### 20. XX: Exact adaptive integrity reserve

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
R_ab(m)=(2^(a+b)-3^a)m-(2^b-1)=2^b(n-B(n)).
```

**Teachings.** The sign classifies actual descent. A contracting multiplier gives weak descent by integrality; it is not necessarily strict at n=1.

### 21. XXI: Automatic integrity repair

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
m=m0+2^(b+1)q; reserve=c0+c1 q. qmin=max(0,ceil((2^b-c0)/c1)).
```

**Teachings.** Repair strict descent for c1>0; n=1 is the simplest exception.

### 22. XXII: Persistent expansion geometry

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
B(n)=(9n+5)/8; B(n)+5=(9/8)(n+5); n_j=2*8^j-5.
```

**Teachings.** Arbitrarily many consecutive expanding complete blocks occur at different starting integers; no single example supplies an infinite expanding orbit.

### 23. XXIII: Spectral coordinate normalization

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
B(n)=(Pn+C)/D; kappa=C/(P-D); B(n)+kappa=(P/D)(n+kappa).
```

**Teachings.** Translation to the affine fixed point diagonalizes each nonempty parity word.

### 24. XXIV: Coordinate integrity conflict

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
(k+1)^2+(k-5)^2=2(k-2)^2+18.
```

**Teachings.** The 10 and 110 parity words cannot share a single translating coordinate.

### 25. XXV: Exact arithmetic countdown

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
W=(D-P)n-C; W(B(n))=(P/D)W(n); K=floor(v2(W)/d), D=2^d.
```

**Teachings.** The formula applies to a shortcut parity word, since each word has a unique residue modulo D. For W=0 use a separate fixed-point case.

### 26. XXVI: Exclusion of perpetual periodic expansion

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Infinite repeated word => W=0 => n=C/(D-P); P>D,C>0 => n<0.
```

**Teachings.** Positive expanding repeated motifs are impossible indefinitely; aperiodic trajectories and nontrivial cycles are separate questions.

### 27. XXVII: Global integrity conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
2^S x_k=3^k x_0+C; reserve=(2^S-3^k)x_0-C.
```

**Teachings.** Compose the accelerated odd map; the reserve is exactly 2^S(x_0-x_k).

### 28. XXVIII: Exact coordinate regeneration

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
U W_B-V W_A=CV-cU=Delta; U=D-P,V=d-p (both odd).
```

**Teachings.** The ultrametric valuation of the sum equals the minimum for unequal valuations. Equal finite valuations cause cancellation, possibly zero.

### 29. XXIX: Unbounded integrity regeneration

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
For each k, a unique congruence cylinder realizes A B^k; A-budget=1.
```

**Teachings.** The disjoint first branches prevent a second A. Also n=16 M q-5 and A(n)=18 M q-5 are congruent mod M, defeating residue-only strict rankings.

### 30. XXX: Global cycle integrity sieve

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
For a cycle of k odd transitions, min m: 3^k < 2^S <= (3+1/m)^k.
```

**Teachings.** Multiply transitions around the cycle. Necessary condition only; do not equate a surviving period with the existence of a cycle.

### 31. XXXI: Global spectral debt identity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
D_k=S_k-k log2(3); C_k=sum log2(1+1/(3x_i)); log2(x_k/x_0)=C_k-D_k.
```

**Teachings.** The exact rational identity is primary. Logarithms are display only.

### 32. XXXII: Distinct-state correction conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
prod(1+1/(3x_i)) <= prod(1+1/(3b_i)), b_i smallest distinct admissible states >=m.
```

**Teachings.** Require distinct x_i with gcd(x_i,6)=1; the initial odd input may be a multiple of three, so omit it or handle separately. Sorting proves sharpness among unrestricted sets, not among actual trajectories.

### 33. XXXIII: Logarithmic correction ceiling

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
(1+1/(3x))^18 <= x/(x-6), x>6. For k=2h distinct coprime states >=m>=7:
product^9 <= (m+6(h-1))/(m-6).
```

**Teachings.** Pair the two admissible states per six consecutive integers and telescope. The inequality (1+t)^18 <= 1/(1-18t) follows from the binomial coefficients <=18^j, for t<1/18. Thus C_k=O(log k), not a debt lower bound.

### 34. XXXIV: Spectral debt barrier

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
n_j=2*8^j-5; D_(2j)=j(3-2 log2 3) -> -infinity.
```

**Teachings.** No uniform finite debt floor over all starting integers. This family changes its starting point as j grows and does not prove infinite expansion.

### 35. XXXV: Arithmetic information conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
n=3^-k(2^S-C) mod 2^(S+1); relative density among odd inputs=2^-S.
```

**Teachings.** Odd final output fixes exact valuations, not only divisibility.

### 36. XXXVI: Spectral entropy compression

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
F_k(s)=1_{s<=L_k} sum_{j<s}F_{k-1}(j); mu=sum F_k(s)2^-s.
Chernoff upper bound mu <= (3/5)^k (4/3)^L_k.
```

**Teachings.** L_k is a supplied necessary expenditure ceiling; the weighted count is exact. A finite-depth density bound does not eliminate the countable integer defect.

### 37. XXXVII: Fractal geometry of spectral defects

**Scope:** `CONDITIONAL COVERING THEOREM / FINITE LAB`

**Equations**

```text
For formal 2-adic itineraries satisfying the necessary debt ceilings:
1/4 <= dim_H(E) <=31/32 (Run 09 covering estimates).
```

**Teachings.** The A/B subsystem gives a branching lower bound. The upper bound uses the expenditure cap and exponentially decaying Hausdorff covering sums. Agent GI can check the integer rate inequality, not the infinite covering theorem.

### 38. XXXVIII: Integer realizability barrier

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Nested disjoint cylinders allow diagonal exclusion of every ordinary integer.
```

**Teachings.** Every finite word is realizable, yet its infinite 2-adic limit need not be an ordinary integer. Choose the next branch avoiding the next integer in a list.

### 39. XXXIX: Exact spectral residue transport

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
r'=r+2Dt; t=((d-py-c)/2)*(pP)^(-1) mod d; y=F(r).
```

**Teachings.** For odd-output cylinders in the original n coordinate, solve the next odd-output congruence for the new binary digit block t. Use integer division only after checking parity. No future trajectory is inferred from one step.

### 40. XL: Spectral information expenditure

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
r'=r+2Dt; t>=0. t>0 implies r'>=2D; infinitely many positive t => r_k -> infinity.
```

**Teachings.** A zero expenditure means an already encoded prefix extends for free. Strict residue growth at every expanding step is false.

### 41. XLI: Exact fractal dimension

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
8^-s+16^-s=1; z=2^-s solves z^3+z^4=1. Density=(3/16)^k.
```

**Teachings.** Inverse branches on Z_2 form disjoint contraction cylinders. The dimension follows from the self-similar open-set argument; numerical root is display.

### 42. XLII: Spectral residue exclusion

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
M_k=min_{|w|=k} r_w; M_(k+1)>=M_k. M_k>N excludes all n<=N.
```

**Teachings.** Enumerate odd n cylinders at small depth. A finite lower boundary is not proof that M_k diverges as k increases.

### 43. XLIII: Minimum integrity search

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Priority queue keyed by r_w; every descendant has residue >=r_w.
```

**Teachings.** The first complete word popped from a min-heap has the exact minimum. If the node budget is exhausted return UNRESOLVED, not a guessed answer.

### 44. XLIV: Exact information exclusion

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
A minimum residue certificate excludes every smaller positive starting value.
```

**Teachings.** Cross-check priority search with exhaustive enumeration at modest depth. M_k>=4^k is a candidate universal bound, not an established law.

### 45. XLV: Dimension of slow information escape

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
E_beta={w:r_k<=2^(beta S_k) infinitely often}; dim_H(E_beta)<=beta.
```

**Teachings.** Group cylinders by exponent S, count representatives <=2^(beta S), then sum their diameters to any power t>beta. Bounded residues have dimension 0.

### 46. XLVI: Almost-sure information exhaustion

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Uniform random A/B choices: Pr(r_k<=2^(alpha k))<=2^(-(1-alpha)k), alpha<1.
```

**Teachings.** Distinct residues and the summable probability bound yield liminf log2(r_k)/k >=1 almost surely by Borel-Cantelli. Almost-sure is not universal.

### 47. XLVII: Reverse spectral integrity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
X={n=13+18q:q>=0}; A_q(8t+7)=9t+8; B_q(16t+5)=27t+9.
In n coordinates images lie in n=76 mod 81 or n=175 mod 243, within X.
```

**Teachings.** Disjoint image classes (q=8 mod9 vs q=9 mod27) ensure a unique predecessor.

### 48. XLVIII: Bi-adic information conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
F(q)=(Pq+C)/D; future class r mod D; past class s mod P.
Conditional densities within X: 1/D and 1/P; ratio=P/D.
```

**Teachings.** Forward binary and backward ternary congruences encode complementary histories.

### 49. XLIX: Arithmetic past-future independence

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
mu_X(R_k intersect S_l)=(4/27)^k(3/16)^l.
```

**Teachings.** CRT splits the finite natural-density counts because moduli 2^b and 3^a are coprime. This is not independence along a single fixed trajectory.

### 50. L: Minimum-origin integrity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
If positive odd n=4 mod9, A^(-1)(n)=(8n-5)/9<n.
Thus global n-minimum M_k cannot be 4 mod9.
```

**Teachings.** This minimum is over all positive odd n cylinders, not the q-restricted minimum. Prepending the valid A step gives a smaller eligible start.

### 51. LI: Universal finite-chain realization

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
F_w=(Pq+C)/D. q=1 mod9, q=-C/P mod16D gives a complete chain;
CRT produces 0<=q<144D.
```

**Teachings.** Root class has no predecessor; endpoint is 0 mod16 so no successor. Every finite word occurs even if every actual chain is finite.

### 52. LII: Bi-adic spectral conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
|P/D|_2=D, |P/D|_3=1/P; Jacobian J=D/P; (P/D)J=1.
```

**Teachings.** On Z_2 x Z_3 use the componentwise affine map on the admissible domain. The weighted pullback sqrt(J) f(F(x)) is a partial isometry: its initial projection is the image, final projection is the domain. Here the finite calculation checks normalization, not the infinite-dimensional theorem.

### 53. LIII: Spectral radius blindness

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Arbitrarily long complete finite chains => ||T^k||=1, rho(T)=1,
spec(T) = closed unit disk. Approximate eigenvector v=(1,lambda,...,lambda^k).
```

**Teachings.** The residual on a backward shift is |lambda|^(2k+2)/sum_j |lambda|^(2j). This does not demonstrate a genuine eigenvector on the infinite integer graph.

### 54. LIV: Atomic spectral integrity

**Scope:** `EQUIVALENCE / UNIVERSAL ESCAPE UNRESOLVED`

**Equations**

```text
On ell^2(N0), (Tf)(q)=f(F(q)) or 0. No infinite ray iff no nonzero point
spectrum; E_k=T^k(T*)^k projects onto forward survivors, E_inf=strong lim E_k.
```

**Teachings.** Terminal states force nonzero-eigenvalue functions to vanish backwards. On an infinite ray f(q_j)=lambda^j, 0<|lambda|<1, gives a genuine eigenvector. For this graph zero is indeed an eigenvalue (there are roots). The finite demonstration is truncated and does not decide the infinite graph.

### 55. LV: Canonical past-future conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
(9/11)(P-D)<=C<=P-D; Pr+C=Ds; F(r+Dt)=s+Pt.
```

**Teachings.** The coefficient ratio C/(P-D) is a weighted average of the branch ratios 1 and 9/11 under composition. It places the image representative in [0,P).

### 56. LVI: Exact two-sided spectral defect

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
E=P-D-C; (r+1)/D-(s+1)/P=E/(PD).
E_new=pE+(p-d-c)D; branch defects 0 (A) and 2 (B).
```

**Teachings.** The defect distinguishes ordered words even at identical P and D.

### 57. LVII: Universal repetition rigidity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Prefix u has multiplier R_u=U/H; repeated motif w=(P,C,D), L repetitions.
D^L divides (P-D)x+C, hence q+1 >= D^L/((P-D)R_u).
```

**Teachings.** Positive integer W provides a divisibility budget. The prefix upper bound x+1<=R_u(q+1) turns local arithmetic into a global starting-size constraint.

### 58. LVIII: Weighted spectral rigidity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Uncompensated T on ell^2((q+1)^alpha): ||T^k||=(8/9)^(alpha*k/2).
On ell^2(e^q): rho(T)=0, even if a ray exists.
```

**Teachings.** A(q)+1=(9/8)(q+1) attains the polynomial-weight bound along A^k. Exponential weights force rapidly decreasing norms and compactness. Changing the metric without transporting the operator can hide a defect.

### 59. LIX: Gauge-invariant spectral integrity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
J_w f=sqrt(w) f; U_w=J_w^-1 T J_w; coefficient sqrt(w(F(q))/w(q)).
```

**Teachings.** J_w is unitary from weighted space to unweighted space, even if w is unbounded. It is not necessarily a bounded similarity on a single space.

### 60. LX: Directional spectral integrity

**Scope:** `EQUIVALENCE / UNIVERSAL ESCAPE UNRESOLVED`

**Equations**

```text
T^k ->0 strongly always; (T*)^k ->0 strongly iff no infinite forward ray.
```

**Teachings.** T shifts a basis vector toward its unique predecessor, which must terminate because it strictly decreases. T* shifts along successors. Do not interchange T^k(T*)^k and (T*)^k T^k.

### 61. LXI: Atomic trace integrity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
G_k(z)=Tr(W_z E_k)=sum_{|w|=k} z^r/(1-z^D); W_z e_q=z^q e_q.
z^M<=G_k(z)<=z^M/(1-z), 0<z<1.
```

**Teachings.** Summability of the weight z^q permits dominated convergence for the decreasing survivor sets. G_inf(z)=0 at one interior positive z iff no infinite survivor.

### 62. LXII: Arithmetic regularity obstruction

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
mu(S_k)=(3/16)^k; any progression of density 1/m exceeds this for large k.
```

**Teachings.** Each progression contains a terminating state; continuous eigenfunctions with nonzero eigenvalue vanish on a dense subset and thus vanish identically. Rational binary-coefficient generating functions are eventually periodic; density zero then forces finite support, incompatible with an infinite ray.

### 63. LXIII: Adaptive arithmetic compression

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Stop each word when D>=N; every surviving q<N is one of the leaf residues.
```

**Teachings.** Each leaf contains at most one candidate below N. This is a finite filter, not a complete proof of termination for candidates that remain.

### 64. LXIV: Universal fractal sparsity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
sum_leaf D^-s=1; N<=D<16N; #S_inf below N <=(16N)^s <=(16N)^(7/24).
```

**Teachings.** Weights split exactly since 8^-s+16^-s=1. Rational exponent inequality certified by the integer comparisons below. The infinite population is sparse.

### 65. LXV: Natural-boundary obstruction

**Scope:** `CONDITIONAL ANALYTIC THEOREM / OPEN REGULARITY`

**Equations**

```text
G!=0 => radius=1 and natural boundary |z|=1 (Pólya–Carlson theorem).
G D-finite iff G=0, for the actual infinite survivor sequence.
```

**Teachings.** Integer coefficients, infinite support, and nonrationality are required. D-finite functions have only finitely many possible finite-plane singularities. The code demonstrates finite approximants; it does not prove D-finiteness.

### 66. LXVI: Root-ray spectral conservation

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
H(u)=sum_roots(q+1)^-u; Z(u)=sum_survivors(q+1)^-u.
H/(1-(16/27)^u)<=Z<=H/(1-(8/9)^u), u>0.
```

**Teachings.** On an infinite ray, 9/8 <= (q_next+1)/(q+1) <=27/16. For a finite length L use truncated geometric sums instead. Sparsity additionally implies Z(u)<infinity for u>s.

### 67. LXVII: Explosive differential complexity

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
G_k has a pole at every primitive 16^k-th root; deg p_m>=16^k/2.
```

**Teachings.** Only the all-B word has full denominator; all other terms are analytic there. A leading polynomial must vanish at each pole. Law LXXI strengthens the lower bound to the entire period.

### 68. LXVIII: Odd-radix information dispersion

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
x_j=value_b(u v^j w), b odd, B=b^len(v), x_(j+1)-x_j=K B^j.
v2(x_(2i+e)-x_(2j+e))=v2(K(B+1))+v2(i-j).
```

**Teachings.** Lifting the exponent gives exact equidistribution of even/odd subsequences over their binary residue classes. Their intersection with S_k has relative density at most min(1,2^h(3/16)^k). This excludes an all-survivor pumped family.

### 69. LXIX: Regular-language integrity obstruction

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Infinite canonical odd-base regular subset of S_inf => pumped uv^jw,
contradicting Law LXVIII. For an m-state infinite regular subset of S_k:
b^(2m+1) 3^k > 16^k (a conservative lower bound).
```

**Teachings.** Pump inside a prefix of bounded length while preserving canonical leading digit. The pumped family has a bounded binary height: v2(K) is unaffected by its odd-base suffix multiplier. This is conditional on an infinite recognized subset, not an assertion about the existence of S_inf.

### 70. LXX: Finite spectral section closure

**Scope:** `EQUIVALENCE / FINITENESS UNRESOLVED`

**Equations**

```text
K_b(a)={a_(b^e n+r)}; finite dimension d implies <=2^d distinct binary sections.
For odd b>=3, finite section span of actual survivor indicator iff a=0.
```

**Teachings.** A d-dimensional space of sequences has d evaluation coordinates separating its elements. Binary entries imply at most 2^d possibilities. A finite kernel gives a finite automaton. This is a closure criterion, not a closure proof.

### 71. LXXI: Full prime-power spectral visibility

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
M=p^h, H(z)=sum a_r z^r. p does not divide H(1) => H(zeta)!=0
for all M-th roots of unity. Rank circulant=M; H/(1-z^M) has M poles.
```

**Teachings.** If H vanished at a root of order p^j, Phi_(p^j) divides H over Z[z]; evaluation at 1 gives p|H(1), contradiction. In the restricted forward system H(1)=3^k, M=16^k. Exact ODE leading degree=M, since differentiating (1-z^M)G=H sufficiently often gives a homogeneous equation of that degree. The certificate below checks cyclotomic residue groups with exact integers.

### 72. LXXII: Reverse spectral visibility

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
Past period N=27^k, coefficient sum=4^k not divisible by 3; Fourier rank=N.
```

**Teachings.** Unique reverse edges imply disjoint ternary classes. The same prime-power certificate works for any integer-valued periodic sequence under its premise.

### 73. LXXIII: Two-sided spectral multiplication

**Scope:** `THEOREM / FINITE LAB`

**Equations**

```text
CRT: Fourier(c)(chi2,chi3)=Fourier(a)(chi2)*Fourier(b)(chi3).
Joint rank=16^l 27^k; mixed 2/3 section span >=16^l+27^k for k,l>=1.
```

**Teachings.** Pure-power sections freeze one coordinate and span shifts on the other. The spaces intersect in constants; c itself adds a mixed-frequency vector. Symbolic rank uses factor certificates, not a giant materialized matrix.

### 74. LXXIV: Matched mixed-radix integrity transport

**Scope:** `CONDITIONAL DIMENSION THEOREM / CLOSURE UNRESOLVED`

**Equations**

```text
a_(D_w t+r_w)=a_(P_w t+s_w); V=span matched ternary sections.
dim V<=dim K2<=15 dim V, when dim V finite; K2 is complete binary section span.
```

**Teachings.** At binary scale H=2^e, stop words at D>=H. D/H=m in {1,2,4,8}. For offset r, interleave matched sections in slots j=(r_w-r)/H. There are 1+2+4+8=15 distinct interleaving maps. For finite-depth indicators the target depth must be decreased by the word length. The full ternary kernel may contain unmatched sections. No claim of finite-dimensional V, complete ternary generation, or restricted universal escape is justified.

## Selected reproducible laboratories

These are results of the default teaching labs, not the larger historical run budgets.

| Law | Result from the inspected execution |
|---|---|
| 01 | Four finite prime constellations counted by a partial shift |
| 02 | All five eigenvalues zero, but matrix rank and Gram trace both four |
| 13 | Four-state closure certificate for two summands with forbidden binary pattern `11` |
| 14 | Counterexamples for one and two summands, followed by a 35-state closure certificate for three summands under the chosen pattern restrictions |
| 25 | Exact repeated-block budget of eight in the default example |
| 42 | Minimum starting residue at depth ten: 63,613,607 in the specified original-integer model |
| 63 | Population 1,048,576; 70 stopping leaves, 31 remaining finite-depth candidates in the restricted `q` model |
| 71 | Forward period 4,096; coefficient sum 27; exact Fourier rank 4,096 |
| 72 | Reverse period 19,683; coefficient sum 64; exact Fourier rank 19,683 |
| 73 | Joint exact rank 2,985,984, without materializing the full circulant matrix |
| 74 | 1,536 finite transport checks; dimension factor 15; matched and full ternary closure unresolved |

### Suggested learning path

Start with Laws I–V and the distinction between eigenvalues, singular values and witness coverage. Then move to Laws VI–XIV to study how certificates are transported and regenerated. Laws XV–XXXVIII develop exact arithmetic, contraction barriers and information conservation. Laws XXXIX–LXII return to the spectral problem through canonical residues, two-adic and three-adic information, atomic projections and gauge transformations. Finish with Laws LXIII–LXXIV to study generating functions, automata, cyclotomic visibility and mixed-radix closure.

Practitioners interested in applications outside Collatz may start with the witness Gram construction, the optimal transport certificate, finite automaton closure or prime-power Fourier visibility. The definitions and hypotheses matter more than the name of a particular law.

## Research frontier and limitations

The present open target is **Spectral Algebraic Independence**. For the restricted A/B family, let `a_q` indicate indefinite forward survival. Its matched arithmetic sections satisfy

$$a_{D_wt+r_w}=a_{P_wt+s_w}.$$

The matched ternary section space `V` and complete binary section space `K_2` obey the conditional dimension comparison

$$\dim V\leq\dim K_2\leq15\dim V.$$

What remains open is proving that `V` is finite-dimensional, or otherwise deriving complete ternary section closure or sufficient regularity of the actual infinite survivor function. The current program does not establish those premises. The target implication is a research objective, not a completed proof.

The distinction between the following claims is essential:

| Claim | Status |
|---|---|
| Specified finite laboratory execution | Passed in the inspected run |
| Supported native polynomial obligations | Scoped proof/disproof and replay |
| Finite-state inductive certificates for selected binary-language families | Established when the closure certificate is valid |
| Infinite-dimensional operator equivalences and analytical implications | Under the stated mathematical hypotheses |
| Universal escape for the restricted A/B family | Unresolved |
| Universal Collatz conjecture | Unresolved |
| Universal Law of Spectral Integrity for all propositions | Research program, not established |
| Historical priority of every identity or method | Not established |

Zero natural density is not emptiness. Arbitrarily long finite survival does not establish an infinite positive integer trajectory. Finite spectral approximants need not share the analytic complexity of their limit. Excluding regular survivor representations is not the same as proving that the true survivor representation is regular. These limitations are central discoveries in the program, not merely caveats attached to it.

The work synthesizes established operator theory, singular-value perturbation, arithmetic dynamics, finite automata, probability and complex analysis with CornfieldLabs' own research organization and AI-assisted implementations. No claim of novelty is made for classical ingredients or for every individual identity. The 74-law numbering is a curriculum and research ledger, not a count of 74 independently novel theorems.

## Reproducibility and provenance

The consolidated file includes exact source text for the original available drivers and native Agent GI. Its archive verification checks SHA-256 against the hashes recorded in the main file. These checks detect inconsistent recovered bytes; they do not independently authenticate an external author's identity or prove that the original algorithms are correct.

To inspect the archive:

```bash
python CornfieldLabs_The_Law_of_Spectral_Integrity_74.py --extract sources
```

For formal reproducibility, retain the exact source, command, Python and dependency versions, JSON results and execution log. Compare like-for-like experiment budgets. A mathematical theorem requires a valid proof beyond its finite test cases. Floating-point matrix examples in the first books use numerical tolerances; many later arithmetic and native certificates use exact integers or rational arithmetic.

### Embedded archive inventory

| File | SHA-256 |
|---|---|
| `spectral_integrity_adaptive_gi.py` | `f5b4e7e889f51fa241657a81b7712a3d2c6381c83384167426c4721aac3b5fe9` |
| `spectral_integrity_analytic_gi.py` | `c5ff527037af6b76452ed53194cfd2f9d3428521639783b819f73ba3fb093aa3` |
| `spectral_integrity_biadic_gi.py` | `dd106bda2ab2caf3dd2e7e4f3ba98c7174eea65702dd5ced71fdf7f079ea18e2` |
| `spectral_integrity_coordinate_gi.py` | `bd4b0278570af70e3a87ee00fd70b614275a6fc2f18d7f564a8139b8c44dade8` |
| `spectral_integrity_debt_gi.py` | `26a88de2263bae3e0b02c497d4c88a8edfe6e50e6ed311121b500834f8b13d8d` |
| `spectral_integrity_differential_gi.py` | `d1c377fe9825b79b32b160b023e03deeafc486fb17ae314ddc57872db3563414` |
| `spectral_integrity_exhaustion_gi.py` | `05282e7373df4d1255302e0d1e1ee9cf6598a878e0e811381e9501cd3db88995` |
| `spectral_integrity_frontier.py` | `4e1f19a4c4240cadf05ff59eb20df9190833ef371b9c6a994cee70bebb5eae5f` |
| `spectral_integrity_global_gi.py` | `e5021d2ae8bea6bed0fba2a19370940afb4c86e0e22ef4301d29e41d88d10ef4` |
| `spectral_integrity_infinite_state.py` | `529fcd2d1b868474dea5b03463c5f866f0f07b673fb9f4cab661a5ab71a66f61` |
| `spectral_integrity_invariant_gi.py` | `cd9b8c809e8ec34289c4031e47e180597f2c5c3aaf17e6113880cd1b065806cf` |
| `spectral_integrity_mixed_gi.py` | `2a98f34961629e35c793bdd6502ff3517bd1a6208cfdd799b67310eb6dd868cb` |
| `spectral_integrity_operator_gi.py` | `c6cfaf780128b44b7612f4f472a254a3360fbe428e577dd067de87c3ede41c89` |
| `spectral_integrity_propagation.py` | `22d362ca771cf74098639d6b63f838f2080d28afd5d6109a2086f6dcb31cebba` |
| `spectral_integrity_recovery_gi.py` | `35be4ece954544966650d3a090a4e130df31a855a5b76dae8319f3d29a80980f` |
| `spectral_integrity_residue_gi.py` | `f1a67c569d61a5d9661ce64d6baed1556e566495e09471c1462069565294ba2f` |
| `spectral_integrity_rigidity_gi.py` | `b6d467452e83bc1068930c28ebeea29a245212d904226da45b2575bd43e7bab2` |
| `spectral_integrity_analytic_notes.txt` | `cb4244da60a31118465dd5d30457dad6ecaca7e7ecbeac73c5f8785d7c7f9903` |
| `spectral_integrity_differential_notes.txt` | `0cd180ffb9e1e25eb9bf2337ec9119964923d2232d7db558b9b51808cd3b7ad6` |
| `spectral_integrity_invariant_notes.txt` | `55c34d2d744fb939f5c73ffbe80186b40db5c3b5e745ce1b4145db65c3981a6f` |
| `spectral_integrity_mixed_notes.txt` | `361517d9de67f062aa44f79bbe6b04c35747151e837c4efa9b789e7288b7ecb6` |
| `spectral_integrity_rigidity_notes.txt` | `eb8775c2f15faa22ef8d1ecf018fd8399eb43e61c5296391d6681d57bd005229` |
| `agent_gi13_proof_directed.py` | `5037754d2b508b610bc61891fb02eee3bcc48afab8d06409da813d5b65d77c27` |

**SHA-256 of the consolidated Python file inspected for this README:**

```text
c3a03a97915b2dd4fff931101e8fb3b2aefb8c7c42ca5cb0617506b8be642369
```

### Mathematical background

Established tools used or discussed in the curriculum include the Eckart–Young singular-value approximation theorem, the Collatz stopping-time work of Riho Terras and C. J. Everett, the Chinese remainder theorem, lifting the exponent, the Borel–Cantelli lemma, the Pólya–Carlson theorem, the pumping lemma for regular languages, finite automaton kernels and cyclotomic polynomial divisibility. These are background mathematical results rather than claims of original discovery by CornfieldLabs.

## Citation and licensing

### Original 2025 manuscript

Robert W. Jones. *The Law of Spectral Integrity: A Complete Operator-Theoretic Resolution of Classical and Millennium Problems*. September 17, 2025.

- Related OSF DOI recorded in the archived Jones research bibliography: [10.17605/OSF.IO/KP8BM](https://doi.org/10.17605/OSF.IO/KP8BM)
- Archived file identifier: [osf.io/prb8m](https://osf.io/prb8m)
- Bibliographic provenance: `Jones_Research_Lineage.bib` and `Jones_Before_the_Machine_Historical_Whitepaper.tex`.
- Related earlier Riemann Hypothesis operator manuscript cited in the original paper: [10.17605/OSF.IO/E8VFB](https://doi.org/10.17605/OSF.IO/E8VFB).

Live DOI resolution could not be independently confirmed at preparation of this README; the related DOI and file identifier above are reproduced from the archived records. The DOI is not represented as a DOI for the 2026 software.

### Cite the 2026 software

```bibtex
@software{jones2026spectralintegrity74,
  author = {Jones, Robert W.},
  title = {The Law of Spectral Integrity: Complete 74-Law Practitioner Edition},
  year = {2026},
  month = {dec},
  organization = {CornfieldLabs LLC},
  note = {AI-assisted research software; Discovery Runs 01--18;
          includes the original Agent GI v13 engine},
  url = {https://github.com/cornfieldlabsllc/CornfieldLabs}
}
```

Repository reference: [CornfieldLabs on GitHub](https://github.com/cornfieldlabsllc/CornfieldLabs). The local source link at the beginning of this README assumes the README and Python file are placed together in the repository. No new release tag or software DOI is asserted.

### License

**Copyright 2026 Robert W. Jones and CornfieldLabs LLC.**

**SPDX-License-Identifier:** `PolyForm-Noncommercial-1.0.0`

The 2026 software is designated [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/). Refer to the full license text for permissions, conditions and limitations. Commercial uses not permitted by that license require separate authorization. Preserve applicable copyright and license notices, including those in embedded original sources. This is a source-available noncommercial license, not an unrestricted open-source license. The original 2025 manuscript retains its separate [Creative Commons Attribution–NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/) license. The 2026 software license does not replace the earlier manuscript license.

**Commercial licensing and research inquiries:** [cornfieldlabsllc@gmail.com](mailto:cornfieldlabsllc@gmail.com)

### Contributing research evidence

Useful contributions include independently reproducible counterexamples, stronger proof certificates, corrected hypotheses, resource-controlled benchmarks, new reusable integrity operators and precise reductions of the unresolved frontier. Identify the relevant law, input, mathematical scope and expected result. A failed conjecture with a verified counterexample is a valuable research outcome. Preserve provenance and distinguish original work, standard mathematics and AI-assisted contributions.

---

## The Living Mathematics

Mathematics that discovers mathematics.  
Algorithms that invent algorithms.  
Proof techniques that generate proof techniques.  
Research that learns from failure and regenerates itself.

**The harvest becomes the seed. The seed becomes the harvest.**

🌽 **CornfieldLabs: Where computational ideas grow.**
