# SAT-SQUATCH OMEGA ∞ 3.0: The Living Arithmetic

CornfieldLabs LLC | Robert W. Jones | December 2026  
AI-assisted research implementation. Proposed project license: PolyForm Noncommercial 1.0.0, preserving the earlier release's designation. Third-party dependencies retain their own licenses. Nothing has been published or uploaded to GitHub.

## Release purpose

Consolidate the 2.0 solver and all recoverable historical research machinery from Jones Omega Runs I–VIII, adding mathematical reconstruction, new tests, more native kernels, independent proof checking and an extensible discovery schedule. Both 0 and 1 are removed at each digit-product iteration; empty product = 1. The seven supported arithmetic constraint modes and prior public commands are retained. This is a standalone subsystem, not a modification of the larger SAT-SQUATCH host.

## What is included

- `SAT_SQUATCH_OMEGA_INFINITY_3_0.py`: unified Python file, embedded C++17 kernel, original Run IV–VIII source archive (extractable without executing it), and new integrated research functions. Prior 2.0 APIs are retained. Legacy version identifiers in certificates stay unchanged so previous evidence remains replayable.
- `OMEGA_Historical_Research_Register.md`: research index for all numbered historical developments 1–103, proof sketches, mathematical scopes, corrections and unresolved questions.
- `OMEGA_INFINITY_3_0_Historical_Validation.json`: actual new validation results, including theorem certificates and native checker results. `OMEGA_INFINITY_3_0_Regression.txt`: fresh regression suites for Core/Infinity/2.0.
- `OMEGA_3_Population_60.json`, `OMEGA_3_Population_120.json`, `OMEGA_3_Powers_1000.json`: fresh exact-count and high-precision power experiments.
- `OMEGA_3_Native_Kernel.cpp`: extract of the actual compiled native source. `OMEGA_3_Proof_Interoperability.json`: seven-mode native proof replay and external checker status.
- `history/`: recovered original executable scripts, results and complete persistence-20 witness. `previous/`: original 1.0 and 2.0 releases and their documentation/evidence. `original/`: February 2025 Omega paper. `SHA256_MANIFEST.json`: archive member hashes and line counts.

## Run in Colab or Python 3.10+

The main Python inference and research modules use the standard library. `historical-powers` requires mpmath; the untouched historical V–VII scripts use NumPy for selected experiments. Native compilation requires a C++17 compiler, Boost headers and OpenSSL development headers. On Debian/Ubuntu/Colab: `apt-get install -y g++ libboost-dev libssl-dev` if not installed. Native checks may take time and memory; use the resource limits provided.

```bash
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py selftest
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py advanced-selftest
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py extension-selftest
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-selftest --spec OMEGA_2_Mixed_Problem.json --certificate OMEGA_2_Mixed_Proof.json --output validation.json
```

The example files are in `previous/2.0/` in the ZIP; use those paths when running from its root. The historical self-test requires a native toolchain and will fail visibly if compilation or assertions fail. It does not require DRAT-trim; absence of that checker is recorded explicitly.

## Historical research commands

```bash
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-export --directory recovered_runs
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-population --length 120 --seconds 120
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-persistence --length 120 --seconds 120
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-transport --length 20 --stages 6 --moduli 5 25 125 625 3125
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-neighborhood --length 20 --window 8 --depth 1 --modulus 25
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-joint --length 10 --modulus 7
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-base --base 16 --length 10
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-powers --end 1000
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py historical-witnesses
```

Counts are exact arbitrary-precision integers; logarithmic entropy, Gaussian approximations, and numerical matrix norms are labeled as numerical diagnostics. The full historical 120-digit basin search was rerun, not inferred from a sample. Canonical compression is valid for terminal states, not unrestricted raw persistence. The high-persistence count command restricts to depth >=3. The archived original scripts preserve the experimental implementation used at the time, including caveats noted in the register. They are not automatically run or imported into the proof kernel.

## Expanded theorem-discovery system

```bash
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py autonomous-research --start 1 --rounds 4 --memory omega_discoveries
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py autonomous-research --start 5 --rounds 4 --memory omega_discoveries
```

Three built-in grammar families generate power sums, bivariate binomial identities from exact interpolation, and invariants for generated nonlinear polynomial maps. The program increases the round/degree, checks candidates and records verified evidence or explicit unknowns. Existing arbitrary polynomial identity and invariant interfaces remain available. A native rational nullspace producer now cooperates directly with invariant synthesis. `register_discovery_grammar` is an explicit plug-in boundary for additional producer/verifier pairs. Plug-in verdicts are not trusted for solver inference. This is an open-ended schedule inside specified grammars, not an unrestricted theorem prover, and known identities are not claimed as historically novel.

## Proof conversion and independent verification

For any finite supported digit-domain problem, the existing exact frontier encoding produces a Boolean CNF. UNSAT proof additions use RUP (a subset of DRAT). The arithmetic encoding is independently replayed before a certificate is accepted. The 3.0 native RUP checker performs full unit scans independent of the indexed Python verifier. The mixed 24-variable example has 556 encoded variables, 1065 clauses and 1376 proof additions. Both the Python encoding/proof verification and the new native checker verified the same proof. The native checker is not a full general RAT/deletion checker or DRAT-trim itself.

```bash
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py arithmetic-drat previous/2.0/OMEGA_2_Mixed_Problem.json --output mixed.json
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py verify-arithmetic-drat previous/2.0/OMEGA_2_Mixed_Problem.json --certificate mixed.json
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py native-rup-check --cnf mixed.cnf --proof mixed.drat
python SAT_SQUATCH_OMEGA_INFINITY_3_0.py external-drat-check --cnf mixed.cnf --proof mixed.drat --exe /path/to/drat-trim
```

The external checker integration records executable and input SHA256 hashes and requires the actual `s VERIFIED` status and successful exit. DRAT-trim was not present and network retrieval failed. No external result is fabricated. For optional external installation consult the upstream repository `https://github.com/marijnheule/drat-trim` (its own MIT license). Build using its Makefile, then supply the checker path. For a host's unrelated original CNF, a proof of a generated arithmetic encoding is not automatically a proof of that original CNF; the host must certify the translation.

## Native kernel scope

`native-full` builds C++17 with Boost arbitrary precision. In addition to prior frontier solving, raw and canonical arithmetic, all seven modes, convolution, and nonlinear transport, 3.0 adds weighted population transport, arbitrary-width GF(2) elimination, signed sparse convolution, rational nullspace elimination and native RUP checking. Python independently replays produced arithmetic results. `native_invariant_forge` directly uses the native rational producer. The native code does not replace every Python orchestrator, recursion scheduler, statistical routine or certificate checker; no universal speedup is asserted. The independent Python replay is deliberately retained.

## Integration and publication boundaries

Host import: `kernel_dispatch`, `advanced_solve`, `native_full_solve`, `arithmetic_to_drat`, `verify_arithmetic_drat`, `historical_*` and `autonomous_research` are available. An arithmetic relaxation is not the entire host problem; verify the implication before transferring UNSAT and validate SAT witnesses against all host constraints. Research conjectures, empirical spectral trends and numerical entropy cannot authorize a logical inference. Resource exhaustion returns UNKNOWN in the solver and in new CLI paths that raise a budget exception.

The three remaining goals are advanced, not misrepresented as universally fulfilled: (1) open-ended registered-grammar discovery is operational; unrestricted discovery across all mathematics is impossible to guarantee; (2) all seven arithmetic modes have checked Boolean encoding and dual Python/native RUP verification, but independent upstream DRAT-trim verification remains outstanding; (3) the native kernel covers more major hot paths but not every subsystem or arbitrary mathematical representation. Official competition-scale evaluation, full unified host integration, unbounded persistence, limiting Even Lords density and historical originality remain open. Runs I–III temporary source files were not recoverable; the historical register and implemented reconstruction explicitly identify this distinction.

The harvest becomes the seed. The seed becomes the harvest.
