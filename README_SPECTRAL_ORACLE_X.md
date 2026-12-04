# CornfieldLabs Spectral Oracle X

**The Living Mathematics Engine | Hardy × Ramanujan Protocol | Version 3.0**

*The Scientific Cycle: Propose. Challenge. Repair. Verify. Preserve.*

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/).

> Mathematics does not care how many lines your proof contains. Neither does the determinant.

## Purpose

Spectral Oracle X is a standalone mathematical research laboratory that extends the Jones Matrix Spectral Order Cone v2.0. It turns arithmetic convolution into spectral transport, verifies Hermitian matrix positivity, constructs exact counterexamples, proposes corrected statements, searches finite transformation spaces and preserves reproducible evidence. It includes the earlier cyclotomic, Weyl, Möbius and prime-ramp laboratory under the neutral `automorphic` command. Its scientific humor targets verification standards, not any individual.

The core is a single Python file using exact rational and cyclotomic arithmetic. The ten architectural stages below are implemented as scoped local research tools, not imports or replacements of the original CornfieldLabs engines. This is not an unrestricted theorem prover, a proof of RH, a general implementation of metaplectic theta lifts, a production security sandbox or a physical spectral computer.

## Install and run

Place `CornfieldLabs_Spectral_Oracle_X.py` at the root of the CornfieldLabs repository or run it independently with Python 3.9+. The core requires only the standard library. There is no network access, automatic dependency installation, AI API or arbitrary execution of input conjectures. Optional `python-flint` provides trusted-library real/complex ball arithmetic. Install it separately if desired. Its availability on Android is not established. The supplied run used the standard-library core; the optional backend was unavailable in the test environment.

```bash
python CornfieldLabs_Spectral_Oracle_X.py --help
python CornfieldLabs_Spectral_Oracle_X.py oracle --trials 250 --gauss-limit 199 --ramp-limit 100000 --bench-count 10000 --out my_oracle.json
python CornfieldLabs_Spectral_Oracle_X.py automorphic --gauss-limit 97
python CornfieldLabs_Spectral_Oracle_X.py regression
```

JSON goes to standard output; banners go to standard error. `--out` refuses to overwrite an existing file. The full audit is substantially more expensive than the small demo. Resource use increases with rational bit lengths, dimensions, support sizes and cyclotomic prime limits. Run trusted code only and impose external resource limits for untrusted input. No runtime or complexity bound is claimed for general input. Unknown mathematical statements remain unresolved rather than acquiring a passing certificate.

## Architectural map

| Architecture | Implemented capability | Boundary |
| --- | --- | --- |
| Infinite Matrix Cone | Arbitrary finite-dimensional Gaussian-rational Hermitian PSD; rectangular Kraus transport; geometric infinite series and bounded direct sums | No general unbounded operator or arbitrary Hilbert-space certificate |
| Automorphic Engine | Exact prime-field characters, sextic/cubic Gauss sums, affine Weyl action, formal Hecke coefficients, unary theta coefficients | No global Whittaker coefficient or metaplectic intertwiner |
| Spectral Oracle | Typed conjecture input; polynomial identities synthesized by interpolation and verified by coefficient expansion | No arbitrary natural-language mathematical reasoning |
| Hardy Absolute | Explicit congruence bases, negative quadratic witnesses, breakpoint certificates and rule-specific verification | Producer and checker share exact arithmetic primitives; not a general formal kernel |
| Ramanujan Recursive | Bounded candidate repairs with independently checked verdicts | Repaired claims need not be equivalent to originals |
| Zero Phi research memory | Persistent certificate ledger, spectral-feature similarity, pinned head, verified recall | Digital heuristic, not physical geometry memory or the original Zero Phi engine |
| Traversal Singularity | Shortest paths in a finite modular Weyl graph with search budget | No universal optimal traversal theorem |
| Infinite Horizon | Exact rational log and zeta enclosures, finite Mellin continuation, polynomial integration, optional ball-zeta | No general analytic continuation or uniform arithmetic cancellation engine |
| Spectral Microscope | Exact phase variance, pairwise contributions, rank, strict cancellation and sharpness | Finite phase bank only |
| Universal Evidence Forge | Source-bound envelopes, semantic checks, replay, dependency graphs, tamper-evident records | Not a signature, trusted timestamp or external proof assistant |

## Mathematical foundations

### Scalar cone and signed transport

For a finite signed atomic measure $B$, define $S_B(a)=\int(q-a)_+\,dB(q)$ for $a\ge0$. Its spectral order cone is $\mathcal O_J=\{B:S_B(a)\ge0\ \forall a\ge0\}$. Dilation of $q$ to $q/d$ gives $S_{(D_{1/d})_*B}(a)=S_B(da)/d$. Therefore $\mathcal T_c B=\sum_d c(d)(D_{1/d})_*B$ preserves the scalar cone universally exactly when every finite real kernel coefficient is nonnegative. Sufficiency follows by summation. Necessity uses a positive tent ramp from $\delta_{q-h}-2\delta_q+\delta_{q+h}$ isolating a negative coefficient at a threshold. For arithmetic states $B_b=\sum_n b(n)\delta_{1/n}$, the transported state is $B_{c*b}$, the Dirichlet convolution.

The Möbius example $B=\delta_{1/2}-3\delta_{1/3}+2\delta_{1/4}$ gives zero input ramp at $X=6$ and transformed arithmetic ramp $-1/2$. The two-channel Hermitian lift retains the sign off-diagonal, while its diagonals hold the unsigned transport. Positivity yields domination, not necessarily strict cancellation.

### Matrix order and continuum certificates

For a finite atomic Hermitian matrix-valued measure with rational complex entries, define

$$\mathbf S_B(a)=\sum_q(q-a)_+ B(q).$$

Membership in $\mathcal O_J^{(r)}$ is equivalent to positive semidefiniteness at zero and every support coordinate. Between adjacent knots the ramp is affine and the PSD cone is convex; beyond the largest knot it is zero. This checks the whole half-line, not a sampled grid.

For any finite family of compatible rectangular matrices $K_{d,j}$,

$$\mathfrak T B=\sum_{d,j}K_{d,j}(D_{1/d})_*B K_{d,j}^*.$$

Its ramp is $\sum_{d,j}K_{d,j}\mathbf S_B(da)K_{d,j}^*/d$, so cone membership is preserved. The proof allows arbitrary finite complex dimensions; the executable certificates use Gaussian rationals. The verifier checks a proposed invertible basis $V$ and a nonnegative diagonal $D$ by the exact equality $V^* A V=D$, or checks a negative witness $v^*Av<0$. Zero pivots with nonzero coupling are not silently discarded. A separate small-matrix regression compares with all principal minors.

### Infinite horizon and block compressions

For $0\le r<1$ and integer $d\ge2$, the geometric dilation series is $\sum_{j\ge0}r^j (D_{d^{-j}})_*B$. Let $M=\sum_q q\sum_{u,v}(|\Re B(q)_{uv}|+|\Im B(q)_{uv}|)$. Then the uniform operator-norm error of its ramp after retaining $j=0,\dots,N-1$ is bounded by

$$M\frac{(r/d)^N}{1-r/d}.$$

Each finite partial ramp is PSD for a cone-compatible input, and the uniform norm limit is PSD. The countable atomic measure converges in total variation because $r<1$. A separate bounded infinite-dimensional direct sum on $\ell^2(\mathbb N;\mathbb C^m)$ has blocks $r^j d^{-j}\mathbf S_B(d^j a)$ and finite block truncation error at most $M(r/d)^N$. This is a certified explicit family, not a claim about arbitrary infinite-dimensional operators.

### Exact phase reserve

For weights $t_i\ge0$, unit phases $z_i$, $A=\sum_i t_i$ and $C=\sum_i t_i z_i$,

$$A^2-|C|^2=\sum_{i<j}t_it_j|z_i-z_j|^2.$$

Expansion proves equality; the right-hand side is nonnegative. Strictness requires two distinct positive-weight phases. The microscope reports pair contributions and the exact ratio squared. An isolated active dilation has ratio one, refuting any universal fixed strict-contraction factor for a nonzero finite signed kernel. The local Gauss bank uses actually computed cyclotomic phases.

### Local arithmetic, Hecke and theta coefficients

For prime $p\equiv1\pmod6$, the Gauss bank implements the sextic character $\chi(g)=\zeta_6$, exact $G_k=\sum_{x\ne0}\chi(x)^k\zeta_p^x$, and checks the norm, Gauss–Jacobi and Hasse–Davenport relations, including the phase $\overline{\chi(4)}$. The Weyl laboratory checks the modular affine action of Brubaker, Bump, Friedberg and Hoffstein and searches paths with specified Gauss indices. An orbit result concerns this coordinate model only, not global vanishing or the validity of an external proof.

The Hecke extension evaluates $a_{pn}+p^{k-1}a_{n/p}$ (second term zero if $p\nmid n$) with trivial character, restricting output to the known input prefix. The constant index follows the same formula. It tests formal divisor-sum eigenvalues and commutation, not modularity. Unary theta coefficients are integer square counts, not global metaplectic lifts.

### Analytic certificates

For integer $s>1$, the integral test encloses zeta by the partial sum through $N$ plus the two rational bounds $1/[(s-1)(N+1)^{s-1}]$ and $1/[(s-1)N^{s-1}]$. Logarithms use $t=(x-1)/(x+1)$ and the series $2\sum_{j=0}^{m-1}t^{2j+1}/(2j+1)$ with absolute tail bounded by $2|t|^{2m+1}/[(2m+1)(1-t^2)]$. The finite ramp Mellin integral equals $\sum_n b_n n^{-s}/[s(s-1)]$ for $\Re s>1$. With finite support this expression has meromorphic continuation, with possible simple poles at zero and one. Exact integer-exponent evaluations and residues are provided. The prime-ramp diagnostics in the legacy laboratory remain approximate, explicitly labeled. The optional ball backend is a trusted-library enclosure, not a separately certified zero or a general proof.

## Supply your own conjecture

JSON accepts integers and rational strings for exact scalars. Complex numbers use `[real, imaginary]`, for example `["3/5","4/5"]`. Matrices must be Hermitian when asserted PSD. Polynomials use coefficients in ascending degree order and expression trees with `add` and `mul`. Example inputs are in `examples/`.

```bash
python CornfieldLabs_Spectral_Oracle_X.py discover examples/negative_kernel.json --out my_discovery.json --memory my_memory.json
python CornfieldLabs_Spectral_Oracle_X.py check my_discovery.json
python CornfieldLabs_Spectral_Oracle_X.py graph my_discovery.json
python CornfieldLabs_Spectral_Oracle_X.py recall my_memory.json examples/negative_kernel.json
python CornfieldLabs_Spectral_Oracle_X.py discover examples/indefinite_matrix.json
python CornfieldLabs_Spectral_Oracle_X.py discover examples/unsupported.json
```

| Statement kind | Scope |
| --- | --- |
| `scalar_kernel` | Universal preservation for the specified finite kernel |
| `matrix_psd` | Exact PSD or explicit negative direction |
| `matrix_cone` | Whole half-line for the given finite atomic measure |
| `polynomial_identity` | Equality of univariate rational polynomials |
| `phase_bound` | Fixed finite weighted phase bank and specified ratio |
| `geometric_sum` | Infinite geometric series with specified ratio and proposed sum |
| `hecke_eigenvalue` | Equality on the computable prefix only |
| `strict_contraction` | Universal fixed strict factor for a nonzero finite signed kernel (constructive refutation) |

An original refutation stays a refutation. Repair candidates are stored separately with their own proof evidence. Examples include absolute-kernel substitution, Gershgorin diagonal loading, maximal-support PSD reserve, corrected polynomial coefficients, a minimal feasible dyadic phase bound and a corrected convergent geometric sum. A dependency edge `candidate_repair_of_not_logical_implication` is not an implication. Unsupported conjectures cannot enter verified memory. Memory is single-writer; preserve its head pin externally to detect truncation or replacement. The similarity signature is not injective and does not establish mathematical equivalence.

## Additional commands

```bash
python CornfieldLabs_Spectral_Oracle_X.py matrix-lab --trials 50
python CornfieldLabs_Spectral_Oracle_X.py transport examples/transport.json
python CornfieldLabs_Spectral_Oracle_X.py horizon examples/signed_matrix_cone.json --ratio 1/2 --cutoff 12
python CornfieldLabs_Spectral_Oracle_X.py blocks examples/signed_matrix_cone.json --cutoff 12
python CornfieldLabs_Spectral_Oracle_X.py microscope examples/phase_bound.json
python CornfieldLabs_Spectral_Oracle_X.py synthesize --count 20
python CornfieldLabs_Spectral_Oracle_X.py traverse 0,0,0,0 3,0,1,0
python CornfieldLabs_Spectral_Oracle_X.py characters --prime 31
python CornfieldLabs_Spectral_Oracle_X.py hecke --terms 180 --weight 4
python CornfieldLabs_Spectral_Oracle_X.py gauss --limit 97
python CornfieldLabs_Spectral_Oracle_X.py weyl
python CornfieldLabs_Spectral_Oracle_X.py ramp --limit 10000
python CornfieldLabs_Spectral_Oracle_X.py zeta --s 2 --terms 40
python CornfieldLabs_Spectral_Oracle_X.py log 2 --terms 24
python CornfieldLabs_Spectral_Oracle_X.py mellin examples/dirichlet.json --s 2
python CornfieldLabs_Spectral_Oracle_X.py integrate examples/polynomial.json
python CornfieldLabs_Spectral_Oracle_X.py ball-zeta --real 1/2 --imag 14 --bits 128
python CornfieldLabs_Spectral_Oracle_X.py benchmark --count 10000 --seed 20261204
python CornfieldLabs_Spectral_Oracle_X.py frontier
```

## Included experimental run

| Research stage | Observed result |
| --- | --- |
| Original finite cone engine | 2,250/2,250 category-level checks |
| Arbitrary finite matrix laboratory | 350/350 category-level checks over 50 trials (dimensions 2–5) |
| Independent principal-minor cross-check | 100/100 random Hermitian matrices (dimensions 1–4) |
| Local cyclotomic laboratory | 21 primes through 199, 105 Gauss norm checks |
| Weyl group | 12,960 relations, 120 origin orbit states |
| Character laboratory | 27,000 multiplicativity checks and 29 nontrivial character orthogonality checks |
| Synthetic benchmark | 8,750 supported controls correctly classified and verified; 1,250 unsupported controls correctly left unresolved |
| Adversarial verdict reversal | 8,750/8,750 rejected |
| Candidate synthesis | 20 verified polynomial identities |
| Repair regression | 5 corrected candidates verified |
| Finite sampling trap and tampered memory | Both rejected |
| Prime ramp | 9,700 prime powers, 2,500 exact logarithm-coefficient checks, 448 finite Mellin checks |

The benchmark is deterministic, synthetic and explicitly in-domain. It is not 10,000 distinct novel theorems, a blind evaluation or a comparison against external AI systems. The finite sampling trap is a nonzero polynomial that vanishes at all twelve chosen sample points. The source contains the seeded generation rules and first example from each family is included in the report. Results do not establish a new universal mathematical theorem-proving capability.

## Evidence preservation

`oracle_evidence.json` contains the actual full run, including source SHA-256, report body and pin. Preserve the digest in `PIN.txt` independently. On systems with a shell:

```bash
python CornfieldLabs_Spectral_Oracle_X.py verify oracle_evidence.json --pin "$(cat PIN.txt)"
python CornfieldLabs_Spectral_Oracle_X.py verify oracle_evidence.json --pin "$(cat PIN.txt)" --replay
```

On Windows or Android, substitute the literal digest from `PIN.txt`. Full replay reruns the deterministic audit. Approximate prime diagnostics can differ between platforms; integrity-only checking is distinct from semantic replay. `check` validates a typed discovery certificate without trusting the original producer. A report digest is not proof of authorship, a signature, or a trusted timestamp. The sample discovery, memory record, and dependency graph are included; use different filenames for new runs.

## Research lineage

| CornfieldLabs publication | DOI |
| --- | --- |
| Robert W. Jones, *Foundations of the Spectral Computer* (October 2025) | [10.17605/OSF.IO/4VPUF](https://doi.org/10.17605/OSF.IO/4VPUF) |
| *Jones Spectral Order Cone* (August 2026) | [10.17605/OSF.IO/YZ6HT](https://doi.org/10.17605/OSF.IO/YZ6HT) |
| *Beyond the Jones Spectral Order Cone* (August 2026) | [10.17605/OSF.IO/CWBZF](https://doi.org/10.17605/OSF.IO/CWBZF) |
| *The Last Front* (August 2026) | [10.17605/OSF.IO/DY3F2](https://doi.org/10.17605/OSF.IO/DY3F2) |
| *Jones OS* | [10.17605/OSF.IO/GBUZJ](https://doi.org/10.17605/OSF.IO/GBUZJ) |
| *Jones Kernel* | [10.17605/OSF.IO/3WCYU](https://doi.org/10.17605/OSF.IO/3WCYU) |

Hardy Guard, Ramanujan Protocol, Agent GI, Zero Phi, Traversal Singularity, Spectral Twins and Evidence Freezer motivate the local stages. This release does not bundle, import or claim full compatibility with those original engines. No actual Harmonic Husk cryptographic functionality is included; the evidence forge uses hashes, not encryption.

## External mathematical sources

- Brubaker, Bump, Friedberg and Hoffstein, *Coefficients of the n-fold Theta Function and Weyl Group Multiple Dirichlet Series* (2012), equation (5) and local Gauss factors. [Publication record](https://experts.umn.edu/en/publications/coefficients-of-the-n-fold-theta-function-and-weyl-group-multiple/).
- Classical Gaussian elimination, Hermitian congruence, principal-minor and Gershgorin criteria; Kraus congruence maps; Gauss–Jacobi and Hasse–Davenport relations; integral-test and geometric-series error bounds. These established mechanisms are not claimed as proprietary discoveries.
- [SageMath Hecke operators on q-expansions](https://www.sagemath.org/doc/reference/modfrm/sage/modular/modform/hecke_operator_on_qexp.html) for mathematical context; no Sage code is bundled.
- [Python-FLINT documentation](https://python-flint.readthedocs.io/en/stable/) and [FLINT rigorous numerics](https://flintlib.org/doc/examples_arb.html) for optional ball arithmetic. Third-party backends retain their own licenses.

## Remaining research obligations

Global Whittaker normalization, actual metaplectic theta-lift intertwining, quantitative orthogonality and uniform square-root cancellation remain open in this software. A finite model of Hecke coefficients or a positive matrix ramp does not imply RH. Physical memory, general theorem search, arbitrary infinite-dimensional operators, independent external benchmarking and production deployment are outside the implemented scope. Commercial value and publication novelty have not been measured. This software is an independently developed research tool, not an endorsement by or affiliation with any external mathematician or organization.

## Copyright and licensing

Copyright 2026 Robert W. Jones and CornfieldLabs LLC.

SPDX-License-Identifier: `PolyForm-Noncommercial-1.0.0`.

The supplied license notice incorporates the [official PolyForm Noncommercial 1.0.0 terms](https://polyformproject.org/licenses/noncommercial/1.0.0/) by reference. Commercial uses outside those permissions require separate authorization to the extent of applicable rights. Third-party mathematics, software and existing publications retain their respective rights and terms. The copyright notice does not claim exclusive rights to mathematical principles or rights not held by the licensor.

Commercial licensing inquiries: **CornfieldLabsllc@gmail.com**.

---

**Robert W. Jones | CornfieldLabs LLC**

*Arithmetic becomes geometry. Geometry becomes a certificate.*

🌽 *Where computational ideas grow.*
