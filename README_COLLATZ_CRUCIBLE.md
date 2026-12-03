# CornfieldLabs Collatz Crucible 1.0
## Challenge. Refute. Repair. Replay.

**Robert W. Jones | CornfieldLabs LLC | December 2026**

*The strongest claim is the one we deliberately try to destroy.*

Crucible is an additive adversarial research module for Collatz Omega XXI and Confluence. Its target is Critical Mass Extinction (architecture XXI), chosen because it supplies a concrete summable upper bound and connects to a known inverse-population lower bound. It audits that bound, attacks invalid extrapolations, and derives a stronger obstruction to finite-horizon approaches, including Confluence's single inverse odd bridge. No earlier file is modified.

**Universal Collatz status: OPEN.** “Pre-verified” here means scoped analytic arguments with independent finite controls and replayable computational evidence, not a complete proof assistant formalization of the infinite conjecture. Neither historical priority nor a fresh independent audit of all 21 architectures is asserted.

## Quick start

Python 3.10+, standard library only. The arithmetic audit works without the rest of the repository.

```bash
python CornfieldLabs_Collatz_Crucible.py explain
python CornfieldLabs_Collatz_Crucible.py selftest
python CornfieldLabs_Collatz_Crucible.py audit --max-shell 18 --max-symbolic 512 --out fresh.json
python CornfieldLabs_Collatz_Crucible.py verify fresh.json
python CornfieldLabs_Collatz_Crucible.py verify COLLATZ_CRUCIBLE_EVIDENCE.json
```

The last command redoes the arithmetic, not merely the hash. A smaller audit (`--max-shell 16 --max-symbolic 256`) is the default. Shell limits constrain computation, not theorem statements. Fresh output filenames are required. `verify` accepts `--pin` for a separately trusted payload digest.

For the full stack integration, put the following files in the same repository directory as Crucible:

- `CornfieldLabs.py`
- `CornfieldLabs_Hardy.py`
- `CornfieldLabs_Collatz_Omega_XXI.py`
- `CornfieldLabs_Collatz_Confluence.py`

```bash
python CornfieldLabs_Collatz_Crucible.py stack --out fresh_stack.json
python CornfieldLabs_Collatz_Crucible.py verify-stack fresh_stack.json
python CornfieldLabs_Collatz_Crucible.py verify-stack COLLATZ_CRUCIBLE_STACK_EVIDENCE.json
```

An alternative companion directory can be provided with `--root DIR` before the subcommand. The stack command runs native Agent GI and Confluence, which invokes the original CornfieldLabs solver and HARDY. Verification checks stored mathematical evidence and independently enumerates the fixed queries, without running the solver again. It checks companion file fingerprints; changed versions require a fresh stack audit. These are controlled finite tests, not a full security or correctness guarantee for any engine.

## 1. The surviving critical-mass fragment (CM1)

Let $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$, $I_j=[2^j,2^{j+1})\cap\mathbb N$, $s=21/25$, and $b_j=\lceil j/5\rceil$. Define

$$A_j=\{n\in I_j:\max_{0\le t\le j} T^t(n)\ge 3\,2^{j+b_j}\}.$$

**Theorem.** $|A_j|\le 2^{j-b_j}$, and

$$\boxed{\sum_{j\ge1}\sum_{n\in A_j} n^{-s}\le 50.}$$

**Proof.** For the parity word $e_0,\ldots,e_{t-1}$ let $o_t=\sum_{i<t}e_i$, $P_t=3^{o_t}/2^t$. Direct affine composition gives

$$P_t n\le T^t(n)=P_t\left(n+\sum_{i<t:e_i=1}\frac{2^i}{3^{o_{i+1}}}\right)\le P_t\left(n+\frac{2^t-1}{3}\right).$$

For $n\in I_j$ and $t\le j$, the parenthesized expression is less than $3\,2^j$. Hence a high excursion implies $P_t\ge 2^{b_j}$. Every length-$j$ parity word is realized by exactly one member of $I_j$: lifting a length-$t$ cylinder modulo $2^t$ to two classes modulo $2^{t+1}$ changes its time-$t$ image by the odd integer $3^{o_t}$. The two next parities therefore differ. Induction from the empty word proves the bijection.

Give a depth-$t$ node weight $W_t=3^{o_t}/4^t$. The even child has weight $W_t/4$, the odd child $3W_t/4$. First crossings of $P_t\ge2^{b_j}$ form a prefix-free collection whose weight sum is at most one, since all weights are conserved on refinement to depth $j$. At a crossing $W_t\ge2^{b_j-t}$. Each crossing cylinder has $2^{j-t}$ leaves, so their number is at most $2^{j-b_j}$. The actual high excursions are a subset of these leaves. Consequently $2^{-sj}|A_j|\le2^{-j/25}$. Grouping the geometric series in 25-term blocks bounds it by $25\sum_{k\ge0}2^{-k}=50$. QED.

This proof needs no assumptions of independent parities along a single trajectory. The independent audit counts crossings via a forward absorbing tree, a backward suffix recurrence and actual integer trajectories. It uses integer arithmetic throughout. More generally any integer threshold $b\ge1$ gives at most $2^{j-b}$ crossing words (zero if $b>j$). This is an upper bound, not a claim of sharpness or a global survivor bound.

## 2. The new obstruction: bridge-resistant low excursions (CM3)

Write $J(n)=\lfloor\log_2 n\rfloor$. A start $n>1$ is **bridge-resistant at the bit horizon** if for every $0\le t\le J(n)$, neither $T^t(n)<n$ nor a legal inverse odd bridge

$$z=\frac{2T^t(n)-1}{3}\in\mathbb N,\quad z<n$$

exists. The inverse bridge is legal exactly when $T^t(n)\equiv2\pmod3$, in which case $z$ is a positive odd integer and $T(z)=T^t(n)$. This is exactly the forward/single-bridge reduction tested here, not an exclusion of all longer inverse joins.

Define $B_j$ as the set of these bridge-resistant starts in $I_j$ that are also outside $A_j$.

**Theorem (new derivation in Crucible).**

$$\boxed{\sum_{j\ge1}\sum_{n\in B_j}n^{-21/25}=\infty.}$$

In fact, the weighted contribution from a subsequence of disjoint pairs of shells grows without bound. These are finite-horizon survivors, not genuine counterexamples.

**Proof.** Fix $m\ge1$, put $L=3m$, $j=L+3$, and consider all $\binom{3m}{2m}$ words of length $L$ with exactly $2m$ odd bits. Their total coefficient is $3^{2m}/2^{3m}=(9/8)^m>1$. Rotate each word immediately after a prefix attaining a minimum of its cumulative coefficient (include the empty prefix). Every prefix of the rotated word has coefficient at least one: before wrapping, divide a later prefix by the minimum; after wrapping, multiply by the full coefficient and divide by the minimum. At most $L$ original words can yield any single rotated word.

Prepend three odd bits to each distinct rotated word. This yields at least $\lceil\binom{3m}{2m}/(3m)\rceil$ distinct length-$j$ words. Every nonempty prefix has multiplier at least $3/2$: the first three have coefficients $3/2,9/4,27/8$, and subsequent prefixes are multiplied by at least one. Even one further bit beyond the word keeps the coefficient at least $27/16>3/2$.

For each length-$j$ word use the parity bijection to determine its unique residue $r\in[0,2^j)$, and choose the unique multiple of three among

$$r+2^j,\quad r+2\cdot2^j,\quad r+3\cdot2^j.$$

All these lifts have the same length-$j$ parity word. They lie in $I_j\cup I_{j+1}$, and distinct words give distinct starts. At time zero the inverse odd bridge is forbidden by divisibility by three. At every subsequent $t\le J(n)$, the lower affine inequality gives $x=T^t(n)\ge(3/2)n$. In particular $x\ge n$; if the inverse odd bridge is legal then $(2x-1)/3\ge n-1/3$, and being an integer it is at least $n$. Thus each lifted start resists both reductions for its entire actual bit horizon (including the extra step in the larger shell).

The first theorem bounds the total number removed by $A_j\cup A_{j+1}$. Therefore

$$|B_j|+|B_{j+1}|\ge\max\left(0,\left\lceil\frac{\binom{3m}{2m}}{3m}\right\rceil-2^{j-b_j}-2^{j+1-b_{j+1}}\right).$$

For completeness an elementary binomial bound avoids relying on numerical entropy approximations or Stirling's formula. The binomial probabilities with $3m$ trials and success probability $2/3$ sum to one; the term at $2m$ is maximal (successive-term ratios verify this), so it is at least $1/(3m+1)$. Thus

$$\binom{3m}{2m}\ge\frac{(27/4)^m}{3m+1}.$$

The high-set subtraction is $O(2^{12m/5})$, which is exponentially smaller than $(27/4)^m/(3m(3m+1))$: $27^5>2^{22}$. For all sufficiently large $m$, the right-hand side of the shell-count bound is at least half the binomial lower bound divided by $3m$. Every start in the pair is below $2^{j+2}$, so its weight is at least $2^{-s(j+2)}$. The total weighted mass on the pair is bounded below by a positive constant times

$$\frac{\left((27/4)/2^{63/25}\right)^m}{m^2}.$$

The exponential base exceeds one, because $27^{25}>2^{113}$. The pairs $j=3m+3,j+1$ are disjoint, so the full sum diverges. QED.

**What this kills:** an attempt to obtain a summable upper bound on all finite hitting-time survivors simply by removing high early excursions and allowing a bit-length forward/single-bridge search. Indeed each member of $B_j$ has not reached one by time $j$. Even a perfect count of these finite survivors cannot yield the desired summability. This does not exclude larger or adaptive horizons, longer inverse joins, or a different route to Collatz. The result is not a lower bound on the actual infinite-survivor set. The analytic bound first becomes positive at $m=40$ (shells 123 and 124); these huge shells are not enumerated. The program checks the exact integer formula rather than claiming to have searched them.

## 3. Two actual witnesses (CM4, CM5)

The first two parity bits on the shell $I_2=\{4,5,6,7\}$ are bijective, but the next two are not uniform:

| Start | First block | Next block |
|---:|:---:|:---:|
| 4 | 00 | 10 |
| 5 | 10 | 00 |
| 6 | 01 | 10 |
| 7 | 11 | 10 |

Bits are chronological, even = 0 and odd = 1. Hence restarting the parity-tree counting argument as though later blocks were independent uniform words on the original shell is invalid without a new distributional theorem.

Also $7\to11\to17$ has neither a forward descent nor a smaller odd inverse predecessor during its bit horizon of two. The peak is below the high-excursion threshold of 24. Yet it reaches one after 11 shortcut steps. Confluence independently produces a SAT witness on the singleton domain $[7,7]$, and HARDY accepts the evidence. It is a counterexample to the inference from finite resistance to nonconvergence, not to Collatz.

## 4. Conditional closure, with a weaker target (CM2, CM7)

Let $\tau(n)$ be the first hit of one, with $\tau(n)=\infty$ if there is no hit; $E=\{n:\tau(n)=\infty\}$. If $E\ne\varnothing$, the forward orbit of some element contains a positive $a$ prime to three (halve until odd, then take an odd step if necessary). All ancestors of $a$ are in $E$. The fixed-target lower bound of Krasikov and Lagarias, Theorem 6.1 (see references), gives $E(X)\ge X^s$ for every sufficiently large $X$, where $E(X)=|E\cap[1,X]|$. The starting cutoff may depend on $a$.

Partial summation gives

$$\sum_{n\in E,n\le X}n^{-s}=E(X)X^{-s}+s\int_1^X E(t)t^{-s-1}\,dt\ge s\log X-O(1).$$

Hence finite total critical mass implies $E=\varnothing$. The finite mass theorem in section 1 forces the complementary mass of $E$ to diverge if any counterexample exists.

There is a weaker sufficient target than summability. For an arbitrary sequence of finite nonnegative integer budgets $k_j$, put

$$M_J=\sum_{j=1}^J2^{-sj}|\{n\in I_j\setminus A_j:\tau(n)>k_j\}|.$$

Every member of $E$ in these shells lies in the relevant hitting-time survivor set. The discarded high set has mass at most 50, and $n^{-s}\le2^{-sj}$ on $I_j$. Thus if $E$ is nonempty, choosing $X=2^{J+1}-1$ in the partial summation formula yields $M_J\ge s\log(2)J-O(1)$. Consequently

$$\boxed{\liminf_{J\to\infty}M_J/J < (21/25)\log 2\quad\Longrightarrow\quad E=\varnothing.}$$

This is a conditional improvement of the target: even a nonsummable bound can suffice if it is below the critical average. It does not provide such an upper estimate. Crucially, one must count **all finite hitting-time survivors**, not merely starts that have not descended or joined a smaller start. A general hypothetical counterexample can join a smaller counterexample. This is why a proof about the least counterexample or a reduction cover cannot simply be substituted for the population estimate. No universal conclusion is certified.

## 5. Reproducibility and adversarial results

Recorded full arithmetic audit (`--max-shell 18 --max-symbolic 512`):

| Measurement | Result |
|---|---:|
| Starts in shells 1–18 | 524,286 |
| Exact prefix operations | 8,912,898 |
| Two-way symbolic recurrence cases | 70 |
| Explicit rotated-and-lifted bridge-resistant starts | 101 |
| Constructed starts also outside high sets | 57 |
| All low-excursion bridge-resistant starts in exhaustive shells | 6,819 |
| Standalone resealed forgery rejections | 10/10 |
| Wrong external pin rejection | PASS |
| Deterministic arithmetic replay | PASS |

At shell 18: 262,144 starts, 8,327 coefficient-crossing words, 2,602 actual high excursions, 4,243 bridge-resistant starts, of which 3,110 are outside the high set. The proven high-set upper bound there is 16,384. Symbolic recurrence checks extend to depth 512, not exhaustive integer enumeration to $2^{512}$.

The integration tested the recovered CornfieldLabs.py, HARDY and Omega XXI sources, and original Confluence:

| Query | Solver | Uncovered starts | HARDY |
|---|---|---:|---|
| [7,7], horizon 2 | SAT | 1 | PASS |
| [2,255], horizon 4 | SAT | 32 | PASS |
| [2,255], horizon 256 | UNSAT | 0 | PASS |

Native Agent GI verified four propositional reports: the high-mass-only inference and finite-survivor promotion were disproved at the abstract logical level, while the full conditional closure and forced low mass under a counterexample were proved at that level. These do not formalize the analytic theorems. Nine resealed corruptions of real Confluence records were rejected. The original archive's 88 digests and 23 Python sources passed their integrity/compilation checks. No all-module historical re-audit is asserted.

Evidence files are canonical JSON payloads with SHA-256 digests and exact audit-source hashes. The standalone verifier reconstructs all counts, witnesses and scope statements. The stack verifier reconstructs the arithmetic checks, verifies the original native GI reports and Confluence/HARDY evidence, and binds companion hashes. Hashes alone are neither signatures nor mathematical proofs. `selftest` checks a small regenerated reference record against deliberately altered and resealed payloads. The stack adversarial checks rerun the stack verification for each forgery. The standalone report is deterministic; a fresh stack solver run can differ in witness or timing while still passing independent checks. Only the checked report's scope is established. Infinite proofs are supplied as analytic arguments, not inferred from the finite verifier.

## 6. References and lineage

- Jones, R. W. *CornfieldLabs Collatz Omega XXI — Critical Mass Extinction* and *The Final Harvest* (December 2026). Original notes and exact source preserved in `CornfieldLabs_Collatz_Omega_XXI.py`.
- Jones, R. W. *CornfieldLabs Collatz Confluence* (December 2026). See `README_COLLATZ_CONFLUENCE.md`.
- Krasikov, I. and Lagarias, J. C. *Bounds for the 3x+1 Problem using Difference Inequalities*. Acta Arithmetica **109** (2003), 237–258. Theorem 6.1. DOI: 10.4064/aa109-3-4. https://arxiv.org/abs/math/0205002. Fixed-target lower bound used as an external theorem; its original computer-assisted inequalities were not re-proved here.
- `REFERENCES_AND_SOURCES.md` provides the historical Collatz research bibliography and CornfieldLabs lineage.

## License and release scope

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0. https://polyformproject.org/licenses/noncommercial/1.0.0. Commercial uses not permitted by the license require separate authorization. Commercial licensing: CornfieldLabsllc@gmail.com.

**Release verdict:** surviving scoped theorem; stronger finite-horizon obstruction; conditional closure; unresolved universal survivor estimate. No historical-first claim.

*CornfieldLabs — Where computational ideas grow.*
