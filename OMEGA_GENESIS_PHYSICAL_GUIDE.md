# CornfieldLabs Spectral Computer 1.0
## Geometry, Traversal and Proof — physical reference architecture

Robert W. Jones | CornfieldLabs LLC | December 2026

**Status:** working host-side research software and unbuilt physical reference design. No physical measurements have been obtained. This is a hybrid conventional digital host, mechanical geometric memory front end and electrical spectral accumulator, not a demonstrated alternative general-purpose processor. The arithmetic proof system is exact; the analog subsystem is approximate and never authorizes a theorem.

*CornfieldLabs — Where computational ideas grow.* 🌽

## 1. Architecture

| Layer | Implementation |
|---|---|
| Geometric memory | Four independent four-position mechanical detent sheets; physical selector positions retain eight bits without a powered latch; manual write, electrical read. The local relaxation model is separate from the hardware. |
| Physical spectral accumulator | Four PWM channels and a passive equal-resistor summing network with RC averaging, sampled by a Pico ADC. |
| Traversal completion | Natural-number state/operator pairing, executable total operator language, composition, pairing, bounded iteration, and transformations of operator codes. |
| Autonomous proof search | Fair Herbrand grounding with equality, complete finite Davis–Putnam refutation and portable RUP evidence. No default depth limit. |
| Exact verifier | Explicit ground-instance verification and separate reverse unit propagation checker; optional actual HARDY verification. |
| Existing ecosystem | Actual CornfieldLabs.py advisory finite solver, native Agent GI logic check from Omega XXI, Collatz archive check/replay interface. |

The first physical prototype is deliberately small and uses a microcontroller as an input/output device, not as an independent theorem-proving engine. A laptop or other Python host runs the exact computation. None of the earlier repository files is modified.

## 2. Mathematical lineage and physical interpretation

Jones's Zero Φ memory architecture separates a global compression field from local attractor geometry. His Geometry of Persistence introduces the self-representation condition `S* ≅ S* × End(S*)`; Living Temples develops a resonant interpretation. This prototype interprets these ideas operationally, without assuming their broadest physical or set-theoretic conclusions.

For an isolated sheet with chosen detent center g_i, local displacement q_i, positive stiffness k and damping gamma, the ideal overdamped model is

    U_i(q_i) = k (q_i-g_i)^2 / 2
    gamma dq_i/dt = -k(q_i-g_i)
    q_i(t) = g_i + (q_i(0)-g_i) exp(-kt/gamma).

With the global computation drive removed, `dU/dt = -(k^2/gamma) sum_i (q_i-g_i)^2 <= 0`. Thus the local state converges to its selected center and the local energy decays. Independent sheets avoid competitive probability normalization. This is an exact property of the local model, not a demonstrated noise or retention bound on a real switch. It assumes the perturbation stays in the intended basin. A physical rotary detent has several preformed wells, not a dynamically synthesized energy landscape; writing selects a well mechanically. Thermal barrier crossings, wear, contact bounce and coupling require measurement. Neither zero dissipation nor unlimited retention is implied by zero global computation drive.

For four violation-energy bins v=0,1,2,3, probability vector p and beta>=0, the host computes duty commands approximating p_v exp(-beta v^2). Equal resistors average the PWM voltages, so the calibrated electrical sum estimates

    Z(beta) = sum_(v=0)^3 p_v exp(-beta v^2).

The weights are computed digitally; the physical network performs an analog sum. For independent ideal 16-bit duty quantization and 12-bit ADC quantization, the absolute error is at most `2/65535 + 2/4095` after multiplying the averaged ADC value by four. Real duty resolution, component tolerances, reference variation, switching noise and ADC nonlinearity are excluded from this ideal bound. Measure them on the board. Rare weights below the instrument floor are not detectable. There is no claim of computational complexity speedup or physical solution of SAT.

## 3. Effective traversal singularity

For a nontrivial set S, taking End(S) to mean **all** functions S→S cannot yield the stated fixed point: choosing two distinct outputs injects the power set of S into End(S), and Cantor's theorem forbids the resulting injection into S. For finite |S|>=2, the cardinality also grows. The implementable replacement is a fixed point of *representations*, not of all transformations.

Let S=N and O=N be codes for a specific total operator language. Cantor pairing

    pair(a,b) = (a+b)(a+b+1)/2 + b

is a bijection N×N→N. Its inverse uses integer square root. Therefore S≅S×O at the abstract representation level. Codes 0..5 denote identity, successor, truncated predecessor, zero, left and right projections. For all larger codes `6+3*pair(f,g)+tag`:

- tag 0: f(g(x))
- tag 1: pair(f(x),g(x))
- tag 2: iterate f exactly x times starting at g(x).

Both subcodes are smaller than the parent. Structural induction and finite iteration establish totality of each operator. The code universe contains its own composition and pairing constructions; operators can act on paired state/operator codes, including changing stored operator descriptions. For example, the meta-operator pairing left projection with successor composed with right projection transforms `(x,c)` into `(x,c+1)`. The traversal interpreter executes the selected operator and returns `(f(x),f_code)`.

The interpreter is external to this total DSL. It is not a universal evaluator expressible inside the same language: diagonalization would contradict totality and universality. Finite hardware has finite capacity. The four physical digits encode state 0..15 and operator code 0..15; the software representation can grow subject to available resources. This is an explicit, operational restricted traversal singularity, not an assertion that the unrestricted original set equation is true.

## 4. Physical build: low-voltage Pico bench

Parts: Raspberry Pi Pico (RP2040), MicroPython firmware, USB data cable, breadboard, four mechanically detented single-pole four-position rotary switches (break-before-make preferred), four matched 10 kΩ resistors (1% or better), one 1 µF capacitor, jumper wires, and a multimeter. Optional: external 10 kΩ pull-ups to 3.3 V for noisy/long switch wiring. Use only the Pico's USB-powered 3.3 V logic and ground. Do not use mains voltage, 5 V logic or external high voltage. Disconnect USB before wiring. No solenoids, motors or high-current loads are part of this revision.

| Sheet | Four GPIO inputs | Wiring |
|---|---|---|
| 0 | GP0–GP3 | Four throw contacts; common to GND |
| 1 | GP4–GP7 | Same |
| 2 | GP8–GP11 | Same |
| 3 | GP12–GP15 | Same |

Check each switch's contact mapping with a continuity meter before connection. The firmware uses pull-ups; exactly one contact must be low. It rejects missing, multiple and unstable contacts rather than guessing. Set position manually. The switch's mechanical detent maintains its position when USB is unplugged. The read circuitry requires power; retention is a mechanical property, not a measurement supplied by software. Readout position is base-four data; the detent structure supplies its physical stability.

Electrical accumulator:

```
 GP16 PWM ---- 10k ----+
 GP17 PWM ---- 10k ----+
 GP18 PWM ---- 10k ----+---- node ---- GP26 ADC0
 GP19 PWM ---- 10k ----+      |
                              1uF
                               |
                              GND
```

All resistors are separate. Never directly connect PWM outputs to one another. The capacitor and ADC node share ground; keep leads short. Use a nonpolar ceramic capacitor or correctly oriented capacitor rated above 3.3 V. At ideal matched resistances the Thevenin resistance is 2.5 kΩ and the RC time constant is 2.5 ms. The firmware waits 100 ms, takes 64 samples and returns raw ADC statistics; outputs are then set low. The memory switch wiring is independent of this analog node. This is passive isolation, not a measured zero-coupling guarantee.

Install the official Pico MicroPython UF2 using BOOTSEL; transfer `spectral_pico_firmware.py` to the board as `main.py` (e.g. using Thonny). Reset it and close the IDE's serial monitor before connecting the host. Find the USB serial device name (e.g. `/dev/ttyACM0` on Linux, `COM5` on Windows; examples only). Install `pyserial` on the host for physical commands; all mathematical and simulation commands use the standard library.

```
python CornfieldLabs_Spectral_Computer.py read-memory /dev/ttyACM0
python CornfieldLabs_Spectral_Computer.py live-traverse /dev/ttyACM0
python CornfieldLabs_Spectral_Computer.py calibrate /dev/ttyACM0 --out calibration.json
python CornfieldLabs_Spectral_Computer.py measure /dev/ttyACM0 0.25 0.25 0.25 0.25 --beta 1
```

`live-traverse` interprets the two high digits as state and the two low digits as operator code. Results are host-computed and printed; the operator does not physically reconfigure the switches. The physical front end is read-only from software, with manual writing. The calibration uses zero, a common non-saturated reference, four individual channel measurements and a mixed test vector; `measure` reports uncalibrated data. Apply the saved calibration offset and gain to raw ADC counts offline. Do not treat the output as exact evidence.

### Acceptance experiments (not yet run on real hardware)

1. Enumerate all 256 switch combinations; compare displayed positions with independent observations. Record invalid-transition rejections.
2. Write a pattern, record it, unplug USB for 10 minutes, reconnect and compare. Repeat for a day and multiple patterns. Record actual elapsed time, environment, and error rates.
3. Turn other sheets while keeping one fixed; measure any unintended read changes. Distinguish contact bounce from physical state changes. Do not infer perfect isolation from a finite test.
4. Calibrate the summing circuit; repeat channel and mixed-vector measurements at several duty levels, report absolute errors, drift and repeatability. Check the raw node with a multimeter before ADC connection. Verify voltage remains within 0–3.3 V.
5. Alternate computation and hold, logging physical reads before and after. Test stability of fixed detents while PWM is active; report measured coupling rather than assume it is zero.

## 5. Autonomous theorem search

Input is a finite set of first-order clauses with implicitly universal variables, including the clausal negation of the desired goal. Equality has its normal meaning: the implementation adds reflexivity, symmetry, transitivity, function congruence and predicate substitutivity for the finite input signature. No untrusted input axiom is silently designated a proven theorem. Constants are strings, variables begin with `?`, function terms are arrays such as `["f","?x"]`, and literals are `[true,"p",term,...]` or `[false,"p",term,...]`. Empty clause is `[]`; zero-arity predicates are permitted. Example proving that f(f(a)) has property p from p(a) and p(x)→p(f(x)):

```json
[
  [[true,"p","a"]],
  [[false,"p","?x"],[true,"p",["f","?x"]]],
  [[false,"p",["f",["f","a"]]]]
]
```

The search enumerates ground terms in increasing depth, substitutes them into all clauses, and maps ground atoms to Boolean variables. Davis–Putnam elimination generates finite resolvents until it derives the empty clause or exhausts the stage. Every generated resolvent used in the proof is a reverse-unit-propagation step. The independent checker reconstructs the exact ground CNF from explicit source indices and substitutions, rejects undeclared terms and bad substitutions, and independently checks propagation through the final empty clause. HARDY can additionally verify the same finite propositional evidence. The original clausification is supplied by the practitioner, not checked against an external informal statement. The checker shares the input language and equality axiom generator with the producer; it is not a separately formalized kernel.

**Completeness in the mathematical resource model:** Herbrand's theorem implies that an unsatisfiable first-order clause set without equality has a finite unsatisfiable set of ground instances. Adding the equality axioms reduces equality reasoning to the corresponding ordinary first-order problem over the finite signature. Every finite set of ground instances appears at some finite depth, and the finite elimination procedure is complete for propositional unsatisfiability. Hence fair increasing-depth search eventually finds a refutation of any inconsistent input in this supported language, given sufficient resources. It is not a decision procedure for first-order validity. True arithmetic sentences unprovable from the chosen axioms will not magically become provable. Satisfiable jobs can run forever; practical memory, time, recursion, and integer representation limits apply. Finite stage exhaustion means UNRESOLVED, never a universal disproof.

```
python CornfieldLabs_Spectral_Computer.py selftest
python CornfieldLabs_Spectral_Computer.py selftest --stack .
python CornfieldLabs_Spectral_Computer.py example function_chain --out job.json
python CornfieldLabs_Spectral_Computer.py prove job.json --stack . --out cert.json
python CornfieldLabs_Spectral_Computer.py verify job.json cert.json --hardy .
python CornfieldLabs_Spectral_Computer.py autonomous examples fresh_proofs --stack . --rounds 3
```

Omit `--rounds` or `--max-depth` to allow search without a fixed stage cap. Interrupt manually if needed. The autonomous queue dovetails all submitted files at each successive stage. Restart validates existing saved certificates before processing unfinished jobs; unfinished jobs restart at depth zero, not an exact saved search frontier. With `--stack .`, the actual existing CornfieldLabs.py receives each finite CNF as an advisory problem; its verdict is never sufficient to promote a result. An exact refutation is produced separately, and actual `CornfieldLabs_Hardy.py` must accept it. For compatibility, put both existing files in the directory passed to `--stack` or `--hardy`. A failed or absent required HARDY check prevents promotion. The native core is optional and has a 10-second advisory timeout per stage. The unbounded finite-elimination fallback is not disabled by advisory timeouts. Large jobs can use extreme resources; test small examples first.

## 6. Integration with the Collatz research ecosystem

From the main CornfieldLabs repository directory:

```
python CornfieldLabs_Spectral_Computer.py gi-check --root .
python CornfieldLabs_Spectral_Computer.py archive check --root .
python CornfieldLabs_Spectral_Computer.py archive replay 21 --root .
```

The first command extracts the original Agent GI source from Omega XXI and runs its native `solve_job` and `verify_report`. The archive interface delegates to the original Collatz executable. Confluence and Crucible remain separate sibling modules; no conversion of all their arithmetic theorems to first-order clauses is implemented. Their existing verified finite results remain valid only within their original scope. Collatz, RH and P versus NP remain open; the new prover is not a claim to have solved them.

## 7. Actual testing and provenance

`SPECTRAL_COMPUTER_SELFTEST.json` contains the executed host-side tests: 1,000 local geometric relaxation trials, 1,000 ideal analog quantization trials (maximum absolute error about 0.000497), 10,000 pairing inverse checks, 500 operator checks, 300 propositional truth-table cross-checks, three first-order refutations, and nine resealed or rebound bad certificates rejected. The finite-stage traces record actual CornfieldLabs Orchestra 1.3 SAT/UNSAT results. Every positive refutation was accepted by the recovered HARDY 1.0 source. The `proofs/` directory contains the actual portable ground-instance certificates for the three supplied examples. `AUTONOMOUS_TEST.txt` records a full queue run and a restart with successful certificate rechecks. `SPECTRAL_GI_TEST.json` records native Agent GI verification. The original Omega XXI archive passed all 88 embedded hashes and compilation of all 23 Python sources. Parsed deterministic self-test output replayed identically. `FIRMWARE_MOCK_RESULTS.txt` records protocol testing on a simulated machine interface, not an actual board. No physical measurements were made, nor has the full prior research stack been independently re-audited by this work.

## 8. Sources and attribution

Research lineage (consulted user manuscripts): Robert W. Jones, *A Physical Theory of Computation Through Energy Geometry and Relaxation*, conclusion on Zero Phi Memory; *Zero Φ Driftless Architectures and the Geometry of Persistence*, sections 11.7–12.1, traversal fixed point; *Living Temples and Persistent Resonant Intelligence*, section 1, resonant attractors; CornfieldLabs.py Orchestra 1.3, CornfieldLabs_Hardy.py 1.0 and Omega XXI source archive. The hardware and restricted code-language interpretation in this revision are new design choices, not claims made by those manuscripts.

External background and hardware references:

- Raspberry Pi, *Raspberry Pi Pico Datasheet*: https://datasheets.raspberrypi.org/pico/pico_datasheet.pdf
- MicroPython, *Quick reference for the RP2*: https://docs.micropython.org/en/v1.26.0/rp2/quickref.html
- Jeremy Avigad et al., *Logic and Mechanized Reasoning*, Chapter 16, proof systems for first-order logic: https://avigad.github.io/lamr/proof_systems_for_first_order_logic.html
- *Automated Reasoning*, Stanford Encyclopedia of Philosophy, resolution and factoring: https://plato.stanford.edu/archives/sum2004/entries/reasoning-automated/
- PolyForm Noncommercial 1.0.0: https://polyformproject.org/licenses/noncommercial/1.0.0

The design uses standard mechanical detents, PWM summing, pairing, Herbrand grounding, elimination and proof checking. No priority claim is made for these classical ingredients. The contribution here is their integrated reference architecture and explicit interfaces.

Copyright 2026 Robert W. Jones and CornfieldLabs LLC. Code: PolyForm Noncommercial 1.0.0. Commercial licensing: CornfieldLabsllc@gmail.com.
