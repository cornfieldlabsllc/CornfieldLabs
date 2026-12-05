# CornfieldLabs Rhizome OS 1.0
## The Geometry of Discovery

Robert W. Jones | CornfieldLabs LLC | December 2026

**The Living Mathematics**

Mathematics that discovers mathematics.  
Algorithms that invent algorithms.  
Proof techniques that generate proof techniques.  
Research that learns from failure and regenerates itself.

**The harvest becomes the seed. The seed becomes the harvest.**

Rhizome OS is a general-purpose *research operating environment*, not a bootable machine operating system. Its name refers to a growing root system: discoveries become reusable mathematical objects rather than isolated answers. The architecture is inspired by the CornfieldLabs spectral order transform, Zero Φ persistence, invariant-preserving traversal and regenerative research. The implementation is a new standard-library Python program; its digital storage and formal inference mechanisms should not be confused with experimentally validated physical Zero Φ memory or a completed spectral hardware computer.

## Read this first: capabilities and limits

The system is a working research substrate, not a universally intelligent mathematician. It has a native many-sorted first-order proof checker, extensible signatures and explicit theories, exact rational and natural-number arithmetic, a natural-induction rule, persistent research scheduling, finite-model search, automatic polynomial-law synthesis, exact finite spectral order calculations, linear systems and descriptive statistics. It can execute trusted external programs and preserve their results without promoting their claims to mathematical theorems.

A category is a user-defined label, not a domain solver. Any subject can be organized into projects and research jobs; reasoning about a specific subject requires its mathematical semantics, axioms, definitions and appropriate proof procedures or tool adapters. This release does not contain full libraries of set theory, higher-order or dependent type theory, complex analysis, algebraic geometry, arithmetic geometry, measure theory, analytic continuation, or an autonomous mechanism that invents arbitrary mathematical foundations. Those subjects can be represented at the first-order level by appropriate signatures and axioms, but their mathematical theories must actually be supplied. The native proof search is incomplete, even for some statements within the implemented language. The Python kernel has passed the supplied tests but is not itself formally verified. Neither BSD, RH, P versus NP, nor another open problem is solved by this release.

There is no default campaign time limit or maximum generation count. Local proof-search depth and fuel, model size/table resources, discovery expression complexity and subprocess timeouts are finite and adaptive. Their values grow across slices, but the search is not an exhaustive enumeration of all possible mathematical proofs or all possible theories. Memory, storage, Python recursion, process termination, unsupported semantics and implementation errors remain real limitations. A timed-out trusted process can retry with a larger allowance; a process returning an error needs review. Untrusted native jobs are skipped until the user explicitly enables them. No external verifier is automatically elevated to foundational trust. An unresolved goal remains unresolved. No publication or peer-review status controls admission.

Run `doctor` before a new research campaign for an explicit capability inventory.

## 1. Architectural layers

| Layer | Implemented mechanism |
|---|---|
| Rhizome Language | Typed term/formula abstract syntax, functions, predicates, nonempty sorts, quantifiers, equality |
| Foundational Kernel | Classical natural deduction with explicit hypotheses and closed nonlogical axioms, equality substitution, capture-avoiding quantifier rules, standard-Nat induction |
| Spectral Order Laboratory | Exact finite signed measures, ramp transforms, breakpoint positivity and moment/area identity |
| Mathematical Genesis | Generation of arithmetic expression trees, exact polynomial normalization and strict primitive operation-count reductions |
| Theory Genesis | New user-declared sorts, functions, predicates, acyclic definitions and explicit axioms; replay of inherited certificates |
| Countermodel Crucible | Finite interpretations of uninterpreted functions and predicates, checked against every declared axiom and the negation of the objective |
| Zero Φ Research Store | SQLite WAL transactions, immutable content-derived identities, proof receipts, dependency replay, quarantine and an append-only hash-linked event ledger |
| Traversal Scheduler | Fixed objectives, round-robin scheduling by attempt count, increasing local budgets, closed premise jobs and persistent model enumeration cursors |
| Regeneration | Reopen interrupted work; quarantine dependent proofs and extended-theory copies; export and migrate by replay |
| Scientific Workbench | Exact descriptive sample analysis and rational row reduction with solution and inconsistency witnesses |
| Native Cornfield Interface | Source-pinned subprocess execution with explicitly granted trust; legacy Open Genesis, Agent GI and HARDY demonstrated |
| Research Console | CLI submission, theory extension, proof admission, verification, audit, inspection, suspension, resumption and migration |

The application is pure Python 3.10+ and requires no third-party modules, LLM, GPU or network connection. The native adapter can run other Python programs when you explicitly authorize execution. The core is independent of the legacy suite.

## 2. Quick start

Extract the release and run from its root. The single `.py` file is also sufficient for the native workbench.

```sh
python CornfieldLabs_Rhizome_OS.py doctor
python CornfieldLabs_Rhizome_OS.py selftest
python CornfieldLabs_Rhizome_OS.py demo
python CornfieldLabs_Rhizome_OS.py run
python CornfieldLabs_Rhizome_OS.py status
python CornfieldLabs_Rhizome_OS.py audit
python CornfieldLabs_Rhizome_OS.py facts
```

The demonstration queues nine objectives. It finishes when no eligible open work remains. To start a continuing discovery project, use the supplied example theory and discovery job:

```sh
python CornfieldLabs_Rhizome_OS.py theory examples/algebra_theory.json
python CornfieldLabs_Rhizome_OS.py submit examples/algebra_goal.json
python CornfieldLabs_Rhizome_OS.py submit examples/algebra_discovery.json
python CornfieldLabs_Rhizome_OS.py run
```

The discovery project remains OPEN and generates more candidate laws on later slices. Stop with Ctrl-C. Committed research survives interruption; the in-progress transaction is rolled back. The same command resumes work. `run --steps 10` is an optional bounded trial; the default `--steps 0` does not impose a campaign cap. The SQLite database defaults to `rhizome.sqlite`. Use `--db project.sqlite` before the subcommand for a separate research field. This is a local foreground process, not a daemon; it does not continue after the host process exits.

## 3. Universal typed language

The JSON abstract syntax is intentionally explicit. For example:

```json
{"name":"objects","sorts":["Object"],"functions":{"origin":[[],"Object"]},"predicates":{"P":["Object"],"Q":["Object"]},"axioms":{"link":["all",["v","x","Object"],["imp",["p","P",["v","x","Object"]],["p","Q",["v","x","Object"]]]]}}
```

The kernel supports:

| AST | Meaning |
|---|---|
| `["v","x","Rat"]` | Typed variable |
| `["q","3/5"]` | Canonical exact rational (string) |
| `["n",3]` | Natural numeral |
| `["f","name",...]` | Function application (zero arguments for constants) |
| `["p","name",...]` | Predicate application |
| `["eq",t,u]` | Same-sort equality |
| `["false"]` | Falsehood |
| `["and",a,b]`, `["or",a,b]`, `["imp",a,b]` | Logical connectives |
| `["all",v,a]`, `["ex",v,a]` | Universal/existential quantification |

Negation is implication to falsehood. Built-in standard rational operations: `add`, `mul`, `neg`, `lt`. Built-in standard natural operations: `succ`, `nadd`, `nmul`, `nlt`. Non-built-in sorts are nonempty and uninterpreted. Other functions/predicates are declared. All submitted theorem objectives and theory axioms must be closed. The kernel treats declared nonlogical axioms as assumptions, and a receipt reports each used axiom. Contradictory assumptions can entail falsehood in classical logic; the kernel does not guarantee their truth or consistency. A proof from axioms is not an unconditional theorem about the physical world.

Definitions have `name`, `kind` (`function` or `predicate`), a list of typed variable `params`, and `body`. The body must be well typed and use only its declared parameters freely. A definition may refer to earlier definitions but cannot recursively refer to itself. Definitions expand by capture-avoiding simultaneous substitution. The extension mechanism does not permit overwriting existing declarations.

`examples/algebra_theory.json` defines square. `examples/algebra_goal.json` submits the expansion of the square of a sum. `examples/algebra_certificate.json` is a standalone explicit derivation:

```sh
python CornfieldLabs_Rhizome_OS.py verify-proof examples/algebra_certificate.json
```

This independent entry point does not consult the research database. The proof checker is separate from heuristic search, although both share the native syntax and arithmetic implementation. It is not a second independently developed foundational kernel.

### Proof certificate grammar

Each node is an object with `rule`. The expected goal is carried recursively, rather than trusting a certificate's claimed conclusion.

| Rule | Additional fields |
|---|---|
| `hyp`, `refl`, `arith` | none |
| `axiom` | `name` |
| `lemma` | `id` of an admitted closed theorem in this theory |
| `imp_i`, `false_e`, `raa` | `proof` |
| `mp` | `premise`, `fn`, `arg` |
| `and_i` | `left`, `right` proof nodes |
| `and_l`, `and_r` | `other` formula, `proof` |
| `or_l`, `or_r` | `proof` |
| `or_e` | `left`, `right` formulas, `split`, `case_l`, `case_r` proofs |
| `all_i` | `eigen` variable, `proof` |
| `all_e` | `universal` formula, `term`, `proof` |
| `ex_i` | `term`, `proof` |
| `ex_e` | `existential` formula, `eigen`, `witness`, `case` |
| `eq_sub` | `left`, `right` terms, `variable`, `pattern`, `equality`, `instance` |
| `induction` | `base`, `step` proofs for the universally quantified Nat goal |

The equality substitution rule requires a proof of left=right and a proof of the formula pattern instantiated at left; its goal is that pattern instantiated at right. Quantifier rules enforce the usual eigenvariable restrictions. Induction is valid in the standard natural-number semantics and requires both the zero case and universally quantified successor step. Arithmetic normalizes commutative polynomials exactly, treating opaque well-typed subterms as independent indeterminates. It proves equality when the normal forms coincide, and evaluates closed inequalities. It does not perform general nonlinear inequality solving.

Proof search performs backward introduction, finite forward decomposition and universal instantiation, recursive premise investigation, and selected classical/equality steps. It does not automatically implement every checked inference rule in search. It is safe to submit a manually constructed proof using additional supported rules. Proof checking is syntax-directed and rejects unsupported rules.

### Extension and knowledge inheritance

After registering a theory, obtain its hash from the `theory` command. Then:

```sh
python CornfieldLabs_Rhizome_OS.py extend THEORY_HASH examples/extension.json
```

The extension is a new immutable theory. Existing active facts are rechecked in dependency order, with lemma identifiers remapped. Old proofs retain their original identity. New axioms are explicitly reported. The built-in law synthesizer admits new exact polynomial identities as reusable lemmas in the same theory, not as new axioms. Its generation grammar is finite in each slice; historical originality or global optimality is not asserted. It uses exact polynomial normal forms to discover candidate equivalences, then checks certificates through the native kernel. The system does not yet automatically invent arbitrary new primitive semantics or whole theories.

## 4. Spectral geometry, engineering and experimental data

Submit the ready-made jobs:

```sh
python CornfieldLabs_Rhizome_OS.py submit examples/spectral_job.json
python CornfieldLabs_Rhizome_OS.py submit examples/engineering_job.json
python CornfieldLabs_Rhizome_OS.py submit examples/science_job.json
python CornfieldLabs_Rhizome_OS.py run
```

For a finite signed measure with atoms $(q_i,w_i)$, $q_i\ge 0$, define

$$S(a)=\sum_i w_i(q_i-a)_+.$$

The Jones-inspired finite spectral cone check evaluates this piecewise-linear transform at zero and every support breakpoint. Nonnegativity at all breakpoints is equivalent to nonnegativity on the entire nonnegative half-line because the transform is affine between breakpoints and zero past the support. The code checks the exact identities

$$S(0)=\sum_i w_iq_i,\qquad 2\int_0^\infty S(a)\,da=\sum_i w_iq_i^2.$$

The measure example has weights $(1,-2,1)$ at $(0,1,2)$, cone membership true, first moment zero, second moment two and area one. This is a finite signed-measure theorem/check, not a general continuous spectral proof engine.

Linear jobs compute exact rational RREF, a row transformation, a particular solution and nullspace basis, or a left-null inconsistency witness. Sample data jobs compute exact rational least-squares slope/intercept and sum of squared errors. Neither an observed association nor a fitted model is admitted as a universal theorem. Use rational strings in data jobs to avoid binary floating-point interpretations.

## 5. Research memory and failure handling

The job identity is the SHA-256 digest of its immutable JSON content, including the theory and the goal. Changing a goal creates another job rather than mutating the original. A proof enters active memory only after native checking; a finite countermodel must satisfy all the declared axioms and falsify the actual closed goal. A failed search is not a counterexample, and no countermodel found is not proof. Finite-model search is supported only for the uninterpreted-sort fragment without standard Nat/Rat terms or quantification; it enumerates finite function tables and relations under increasing budgets. It is not an arithmetic or continuous counterexample solver.

A failed conditional proof records its open premises. Closed premises can be queued automatically as separate research objectives. Open formulas remain recorded; the engine does not infer their universal closure or automatically solve arbitrary contexts. Search, discovery and model budgets grow with attempts. A candidate law can be used as a lemma in later goals, but there is no guarantee that any future discovery reduces a particular proof search.

Use `jobs` and `facts` to inspect state. `quarantine FACT_ID --reason "..."` marks a certificate and its dependent theorems and extended-theory copies as quarantined, reopening affected proof jobs. `suspend JOB_ID` and `resume JOB_ID` explicitly control open jobs. `audit` replays active proofs, computed evidence, and finite countermodels and checks the event chain. A hash detects accidental modification, but is not a cryptographic signature, proof of authorship, or defense against a malicious party that rewrites the whole database and ledger. Back up your database. The same database is pinned to the exact controller source and kernel version. For an update, export using the old executable, then import into a fresh database with the new executable:

```sh
python CornfieldLabs_Rhizome_OS.py export research_export.json
python CornfieldLabs_Rhizome_OS.py --db new_field.sqlite migrate research_export.json
```

Migration revalidates active proofs, rather than copying verified status. Old quarantined records and full scheduling history remain in the old database/export; job bodies are requeued, not their old statuses. Migration is not a universal cross-version proof translator and fails if the new checker no longer accepts an old certificate. Do not overwrite the old database.

## 6. Existing CornfieldLabs engines

The `legacy` folder preserves the prior 257-member Last Harvest BSD archive and the existing Perpetual Genesis controller and test results. No existing source files have been edited. Unzip the legacy archive into a separate directory, for example `legacy/last_harvest/`. Then you may submit selected native jobs:

```sh
python CornfieldLabs_Rhizome_OS.py native legacy/last_harvest CornfieldLabs_Open_Genesis.py selftest
python CornfieldLabs_Rhizome_OS.py native legacy/last_harvest native/CornfieldLabs_Hardy.py selftest --trials 40
python CornfieldLabs_Rhizome_OS.py native legacy/last_harvest collatz_native/agent_gi_conjecture_generator.py --abstraction-test
python CornfieldLabs_Rhizome_OS.py run --trust-native
```

The native adapter pins Python source files under the selected root and invokes the designated script in a temporary working directory. It is not a security sandbox and does not automatically pin every input file, environment dependency or executable outside that root. Only run trusted local code. Results are labeled `OBSERVED` or `NEEDS_REVIEW`; timeouts stay open for retry. The kernel does not trust a returned string `PROVED`. To turn a native result into an admitted theorem requires a derivation in the supported proof language or an explicitly developed and qualified extension to the kernel. The current release does not provide a general translation from Agent GI, HARDY or the BSD analytic proof language into Rhizome certificates.

The included Perpetual Genesis controller remains a separate BSD-oriented legacy research program; its earlier restrictions remain documented. Rhizome is not a claim that the entire legacy stack has been rewritten or that all prior engines now share a universal semantics.

## 7. Actual tests in this release

`RHIZOME_SELFTEST.txt` records the native self-test. It covers five proved goals, a graph-theory countermodel and three exact computational jobs, natural induction, existential elimination, capture avoidance, function-table countermodel checking, inconsistent linear systems, four invalid-proof rejections, database reopen, transitive quarantine, theory extension and migration. The generation-two synthesis experiment examined 256 expressions, found 62 distinct polynomial normal forms and 36 strict law candidates (not necessarily distinct laws).

`RHIZOME_INTEGRATION_RESULTS.txt` records an additional bounded campaign through the actual scheduler. Seven theories were registered. Five objectives were proved, one refuted by a model, three exact computational jobs completed, and three legacy controls returned zero exit status. The native controls were Open Genesis selftest, HARDY selftest (40 trials) and Agent GI 13 abstraction test. Their output is preserved as observations, not a proof of the whole legacy system. Four discovery slices admitted 12 distinct laws; a fifth slice after closing/reopening the database admitted three more. There were 20 replayed facts after resumption (five original theorem objectives plus fifteen synthesized laws). The audit passed before and after resumption. These are finite regression tests, not a claim of indefinite stability, historical novelty, universal performance or resolution of BSD.

## 8. Distribution and license

- `CornfieldLabs_Rhizome_OS.py`: standalone native research OS.
- `RHIZOME_CAPABILITIES.txt`: explicit preflight inventory.
- `RHIZOME_SELFTEST.txt`, `RHIZOME_INTEGRATION_RESULTS.txt`: actual regression results.
- `examples/`: reusable theory, goal, proof, extension and research-job examples.
- `legacy/`: prior archive and controller, unchanged.
- `LICENSE`, `NOTICE`: licensing information.

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0. Commercial licensing: CornfieldLabsllc@gmail.com. Historical prior-release contents retain their bundled licensing notices.

**Discover. Define. Challenge. Prove. Regenerate. Persist.**

The harvest becomes the seed. The seed becomes the harvest.

CornfieldLabs: Where computational ideas grow. 🌽
