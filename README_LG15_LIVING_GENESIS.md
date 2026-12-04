# CornfieldLabs Living Genesis 15 — The Living Mathematics

Mathematics that discovers mathematics.

Algorithms that invent algorithms.

Proof techniques that generate proof techniques.

Research that learns from failure and regenerates itself.

**The harvest becomes the seed. The seed becomes the harvest.**

Robert W. Jones | CornfieldLabs LLC | December 2026

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0. License: https://polyformproject.org/licenses/noncommercial/1.0.0/. Commercial licensing: CornfieldLabsllc@gmail.com.

## Scope and architecture

The fifteenth engine is an additive coordinator for the complete Living Genesis research layer. It retains the exact fourteen preceding Python engines, including Complex Genesis Full Zeta 1.1, plus the exact Omega Genesis 1.8 and Living Harvest companion releases. All sixteen original source files are pinned by SHA-256 and compiled before loading or executing native code. The coordinator is a seventeenth source file. The existing parents need no changes. This is a standard-library Python 3.10+ distribution. The existing hardware interfaces retain their optional physical requirements.

| Layer | Responsibility |
|---|---|
| Omega Genesis 1.8 | Native computational and fixed-target arithmetic research |
| Living Harvest | Fifteen original research engines and native integrated generations |
| LG01–08 | Scoped analytic, convergence, continuation, product, measure, functional, complex and arithmetic calculi |
| LG09–11 | Proof distillation, tactic synthesis and declarative extension composition |
| LG12 | Persistent strategy search and finite portfolio regeneration |
| LG13 | Semantic extension audit, staged execution and regression testing |
| LG14 | Quantified proof assembly, assumptions and analytic theorem contracts |
| LG15 | Unified entry point, immutable campaign manifest, proof archive, research coordination, qualification and promotion gate |

The coordinator uses the actual existing engines, not replacement mock functions. Its research run advances LG12 and the parent fixed-target campaign via Living Harvest. Both ledgers are independently persisted; a separate Harvest command executes and replays native integrated generations. Federation replays the bundled historical eleven-engine receipt assembly and regenerates four LG14 quantified certificates. The native receipts are evidence of their own statements, not evidence for the missing universal estimate. The user can submit further LG14 certificates. Only a closed proof of the exact energy target can authorize target promotion. Any claim of success is relative to the soundness and scope of the pinned mathematical kernel and its declared trusted rules.

## Permanent mathematical objective

Let

    w(u) = max(0, 1 - |1-u|)/2,
    T(x) = sum_{n>=1} mu(n) w(n/x),
    E(sigma) = integral_0^infinity |T(x)|^2 x^(-1-2*sigma) dx.

The fixed theorem is E(sigma)<infinity for every real sigma>1/2. The target identifier is a hash of the exact target text, shared with the parent fixed-target engine and LG14. No finite sample, opaque receipt, partial half-plane, conditional theorem or boolean success flag may discharge this objective. LG14 supplies the growth-to-energy and Mellin bridge contracts. For every sigma>1/2, choose a=(sigma+1/2)/2. A bound |T(x)| <= C_a x^a for x>=1 gives E's tail <= C_a^2/[2(sigma-a)]; the compact portion is finite by local finiteness. A universal such growth premise would yield the energy theorem and then RH. The existing calculus does not prove this premise. Classical PNT estimates give energy integrability for sigma>=1; this is a verified scoped deduction using the declared analytic contract. No independent RH proof is included.

## Quick start

Extract the complete ZIP into one directory. Run only trusted source.

```sh
python CornfieldLabs_LG_15_Living_Genesis.py selftest
python CornfieldLabs_LG_15_Living_Genesis.py manifest
python CornfieldLabs_LG_15_Living_Genesis.py init my-field
python CornfieldLabs_LG_15_Living_Genesis.py federate my-field --seed LG15_SEED_ASSEMBLY.json
python CornfieldLabs_LG_15_Living_Genesis.py run my-field --rounds 3 --steps 12 --max-j 8
python CornfieldLabs_LG_15_Living_Genesis.py audit my-field --full
python CornfieldLabs_LG_15_Living_Genesis.py harvest my-field --rounds 1
```

A subsequent run resumes the child ledgers in the same workspace. `--forever` removes the round count but still stops when the implemented strategy portfolio and the chosen arithmetic budget are exhausted, on interruption, or on error; it does not manufacture new analytic inference rules. Raise `--max-j` to extend the finite arithmetic frontier up to the native implementation limit of 20. The parent can require significant memory at high powers. There is no guarantee of eventual proof. Native Harvest research is a separate operation, not an RH proof search across all of its engines.

The workspace manifest pins the release and the objective. `strategy.sqlite` and `fixed.sqlite` commit independently, so a crash between them is not an atomic cross-database transaction. The proof archive uses content addresses; external backups and separately retained child-ledger heads are needed to defend against deletion or replacement of entire histories. Source pins and hashes are not signatures or a sandbox. Run one writer per workspace; use a new workspace for changed software. Migration is not implemented in this release.

## Mathematical extensions and qualification

Generate an extension from explicit propositions:

```sh
python CornfieldLabs_LG_15_Living_Genesis.py synthesize my-field LG15_EXTENSION_REQUEST.json
python CornfieldLabs_LG_15_Living_Genesis.py qualify my-field LG15_CANDIDATE.json fresh-qualification --activate
python CornfieldLabs_LG_15_Living_Genesis.py audit my-field --full
```

The bundled candidate is a synthesized conjunction projection with the contract A and B -> A. Qualification first stages the extension in a disposable copy of the active registry and verifies its contract by the native proof checker and an exhaustive propositional semantic audit. It then executes a fresh pinned regression snapshot. Only a successful run authorizes activation, with the expected registry head checked again in a transaction. Failed or interrupted runs cannot authorize an install. The active registry is used for later `synthesize` calls; LG12's internal campaign library is a separate verified research space, not a globally qualified active registry. Arbitrary Python source mutation and arbitrary analytic theorem invention are deliberately outside the supported extension language.

To qualify a new extension generated by `synthesize`, save the `entry.module` object from its output as a JSON file, not the whole synthesis report. The original scripts retain their standalone interfaces.

## Proof assembly and regression

```sh
python CornfieldLabs_LG_15_Living_Genesis.py frontier
python CornfieldLabs_LG_15_Living_Genesis.py submit my-field certificate.json
python CornfieldLabs_LG_15_Living_Genesis.py regression fresh-regression --workers 4
python CornfieldLabs_LG_15_Living_Genesis.py audit-regression fresh-regression
```

The `submit` command semantically replays an LG14 certificate before storing it. The exact target must be closed and have no outstanding assumptions. Receipts and local analytic deductions retain their original scope. The standard regression profile consists of 15 Living Genesis self-tests, both integrated legacy suites, and all 15 individual Living Harvest self-tests (32 invocations). The optional `--optimized` profile adds 15 optimized Living Genesis self-tests (47 total). Regression output hashes protect consistency; the separate audit of stored logs is not proof of their execution. Extension activation uses a new execution, not a previously supplied report. Neither regression testing nor mathematical certificate checks guarantee flawless software. Physical laboratory validation and every nested historical experiment are not part of this profile.

## Implementation limits

Living Genesis is a collection of scoped research calculi, not an unrestricted formal mathematics engine or a guarantee of autonomous discovery. Its proof assembly relies on declared analytic theorem contracts, not a foundational verification of every classical theorem. Native certificate federation is not equivalent to combining all prior discoveries into one RH proof. Resource limits, syntax restrictions and portfolio exhaustion are genuine implementation boundaries. The design preserves previously verified source and enables additive extensions; future improvement is possible and expected.

CornfieldLabs — Where computational ideas grow.

## Executed release evidence

The delivered coordinator contains 433 source lines; the fifteen Living Genesis engines together contain 7,815 source lines. The earlier fourteen engine files and both parent companions are preserved byte-for-byte.

- Coordinator self-tests: 15/15 in normal and optimized execution.
- Fresh standard regression during qualification: 32/32 PASS (31 legacy invocations plus the coordinator). All 29 comparable historical semantic report hashes matched LG14's stored regression report.
- Eleven prior native certificates semantically replayed; four additional quantified certificates regenerated and archived. No certificate established the fixed target.
- Two successive coordinator campaign invocations: 44 LG12 attempts total, four scoped logical proofs, four analytic certificates, one exact refutation, four learned tactics and four local executable extensions. The parent's fixed-target campaign committed 21 tasks. Both child ledgers were audited, including deterministic reexecution of all 44 LG12 events.
- Native Living Harvest: one integrated generation committed and independently reproduced; the generation exercised the fourteen underlying engines through Engine 15.
- End-to-end extension qualification: disposable staging, exhaustive semantic contract audit, all 32 fresh regression cases, transactional activation, matching staged and committed registry heads, then independent registry audit. One activated extension was subsequently reused by dependency composition to synthesize a new three-instruction extension. This second extension was verified but not activated.
- An initial qualification invocation was interrupted by the execution environment before activation. It was repeated successfully in a fresh output directory. Only the successful qualification's complete report and logs are included.
- Remaining RH status: RESEARCH_ACTIVE; current portfolio exhausted in the demonstration. The conditional universal growth premise is not discharged. The engine can resume with a larger supported arithmetic budget or accept additional verified deductions, but no unrestricted analytic invention is claimed.

The ZIP includes the actual 17 Python files, historical seed assembly, candidate and example requests, fresh execution reports and the complete successful qualification regression logs. It also includes a portable demonstration snapshot of the two research ledgers, active registry and proof archive. The separate native Harvest generation is included as a replay report rather than a copied native field. The optimized 47-invocation profile is available but was not executed in full for this release; LG15 itself was tested under optimized execution.
