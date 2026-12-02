# CornfieldLabs Evidence Freezer 1.0

**The mathematical time capsule.**

Preserve evidence, not just conclusions. The capsule retains the byte-level versions of the local project sources, benchmark records, saved inputs, proofs, unresolved cases and counterexamples from the research sequence through Essential Geometry (Pi). It also contains this freezer, the audit and the explicit replay plan. Nested ZIP packages, Python bytecode/caches and Git metadata are excluded; the underlying selected files are archived directly. The duplicate Monotone evidence symlink is omitted and logged; its target directory is preserved. This is a snapshot of the selected local research directories, not a GitHub clone or a verified record of publication dates. Missing requested scopes are recorded in the manifest.

## Verify without executing archived code

```
python CornfieldLabs_Evidence_Freezer.py verify CornfieldLabs_Evidence_Freezer_2026.zip --pin MANIFEST_SHA256
```

Replace `MANIFEST_SHA256` with the 64-character value saved separately when the capsule was sealed. A manifest hash pins the exact canonical manifest, which contains a SHA-256 digest and byte size for every payload file. The verifier checks the complete set of ZIP members, rejects ambiguity, path traversal, symlinks and size-limit violations, and validates every member. Without a separately trusted pin, verification only establishes internal consistency. Neither a hash nor the ZIP metadata proves the date, origin, authorship or mathematical correctness of a file.

## Replay trusted historical evidence

Only run code from a capsule whose provenance and source you trust. Replay executes Python in a temporary working directory, **not** a security sandbox. It requires explicit permission and a separately retained manifest pin. Use an isolated offline environment for unfamiliar code.

```
python CornfieldLabs_Evidence_Freezer.py replay CornfieldLabs_Evidence_Freezer_2026.zip --pin MANIFEST_SHA256 --trust-code --out replay_2026.json
```

The explicit replay plan calls the archived checker for each input/certificate pair. JSON tournament input records are converted into DIMACS in temporary files with clause and literal order preserved. A pass requires exit code zero and either `verified: true` in the JSON result or the exact `VERIFIED` token. JSON verdicts are compared to expected verdicts where both are present. Some historical checkers report only acceptance, and some verification routines live in solver modules; those are not equivalent to independently implemented proof systems. Native solver proofs not supported by these replay adapters and benchmark timings are archived but not automatically revalidated. Each ledger records the checker digest, Python version, outcome and runtime. Timeout, missing checker and rejection remain distinct outcomes.

## Replay against a future release

Place the new release and its dependencies in a flat directory, retaining the original module filenames, then run:

```
python CornfieldLabs_Evidence_Freezer.py replay CornfieldLabs_Evidence_Freezer_2026.zip --pin MANIFEST_SHA256 --trust-code --current /path/to/new_release --out replay_future.json
```

There is no silent fallback to an archived checker in current mode. Keep every ledger and the original capsule. Comparison should account for intentional schema changes, interpreter differences and resource budgets. Replay acceptance is evidence about the specific inputs, not a universal correctness theorem.

## Freeze another local research snapshot

```
python CornfieldLabs_Evidence_Freezer.py freeze /path/to/research CornfieldLabs_Evidence_Freezer_next.zip --plan replay_plan.json
```

The supplied plan is tailored to the December 2026 directory layout. Update paths and recipes for new evidence. The freezer refuses to overwrite existing capsules, uses fixed ZIP timestamps and canonical manifests, and builds archives deterministically for unchanged input bytes and the same compression environment. Store the printed manifest hash outside the ZIP (for example, a Git commit or signed release note), and preserve a second independent copy. The seal is not a digital signature or trusted timestamp.

## Regression audit

```
python CornfieldLabs_Freezer_Audit.py --hardy CornfieldLabs_Hardy.py
```

The audit exercises the real RUP verifier, deterministic packaging, pin enforcement, tampering, unsafe member names and the distinction between internally consistent bytes and valid mathematical evidence.

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. PolyForm Noncommercial 1.0.0. Existing notices preserved.

## Short runs and longitudinal comparison

Use `--quick` for the pinned representative replay subset. Use `--start 0 --stop 100` for a bounded slice of the full plan, and `--ledger progress.jsonl` to persist each result immediately, including when a run is interrupted. The ledger is create-only. Use `compare replay_2026.json replay_future.json` to compare acceptance changes on the same pinned capsule; missing or newly added case IDs are reported separately. A new layout can override default snapshot scopes by repeating `--scope` with explicit relative paths and a compatible plan.
