#!/usr/bin/env python3
"""CornfieldLabs Computational Architecture | Complete SAT / Omega Edition.
Robert W. Jones | CornfieldLabs LLC | December 2026
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
License: https://polyformproject.org/licenses/noncommercial/1.0.0
Commercial licensing: CornfieldLabsllc@gmail.com
Foundations of the Spectral Computer: DOI 10.17605/OSF.IO/4VPUF

One source file, Python 3.10+, standard library only.
Fourteen preserved source modules, including Omega Prism, affine pinning,
and Omega Genesis (draft).
Embedded modules are literal readable source, not downloaded code or bytecode.
SHA-256 checks detect accidental changes; hashes are not digital signatures.
No external files required to load any engine, including Agent GI 11.

Quick start:
  python CornfieldLabs.py list
  python CornfieldLabs.py selftest
  python CornfieldLabs.py solve problem.cnf --engine omega-prism
  python CornfieldLabs.py native omega-prism probe
  python CornfieldLabs.py solve problem.cnf --engine omega-genesis
  python CornfieldLabs.py solve problem.cnf --engine omega-prism-pinned
  python CornfieldLabs.py native omega-genesis selftest
  python CornfieldLabs.py native omega-genesis probe
  python CornfieldLabs.py solve problem.cnf --out result.json
  python CornfieldLabs.py solve problem.cnf --engine architecture-v2
  python CornfieldLabs.py verify problem.cnf result.json
  python CornfieldLabs.py compare problem.cnf --options '{"omega-v3":{"max_nodes":50000}}'
  python CornfieldLabs.py gi-check problem.cnf
  python CornfieldLabs.py native omega-v3 demo --k 16
  python CornfieldLabs.py native agent-gi11 --library
  python CornfieldLabs.py export sources

Python API:
  from CornfieldLabs import solve, verify, engine
  result = solve([[1,2],[-1,2]], 2, version='omega-v3')
  assert verify([[1,2],[-1,2]], 2, result)
  native = engine('architecture-v2')
  print(native.solve([[1]], 1))

This edition adds Omega Genesis and the Prism affine-pinning extension.
Genesis is preserved as a draft; no solver tests were run for this integration.
The default remains omega-v3; select omega-genesis explicitly.
The unified API uses dense models; the native Genesis API preserves sparse witnesses.
These are research engines, not a universal complexity theorem.
Earlier engines may return UNKNOWN; exact engines may consume exponential time
and memory. Limits are engine-specific, not overall wall-clock or memory limits.
Replay is not necessarily independent of the original implementation.
Historical benchmarks are not silently reinterpreted as new results.
Established mathematical techniques are retained with their original notices.
"""

import argparse
import hashlib
import json
import random
import sys
import time
import types
from pathlib import Path

VERSION = 'complete-1.2.0-genesis'
DEFAULT_ENGINE = 'omega-v3'

# Original sources, preserved as UTF-8 text in version-isolated namespaces.
SOURCES = {}
MANIFEST = {}

# ===========================================================================
# spectral-v1: Original spectral relaxation, heuristic
# ===========================================================================
MANIFEST['spectral-v1'] = {'filename': 'spectral_sat.py', 'description': 'Original spectral relaxation, heuristic', 'dependencies': (), 'sha256': '59886b6d37895c784c2a7d40f288d765cefd7c3933d741584e5d031d9c7214e6', 'bytes': 36421}
SOURCES['spectral-v1'] = r'''#!/usr/bin/env python3
# =============================================================================
# Spectral Device 1.0 | Extension I: Spectral SAT
# Real-Formula Violation-Energy Relaxation Toolkit
# Robert W. Jones | CornfieldLabs LLC | November 2026
# Original: Foundations of the Spectral Computer (October 2025)
# DOI: 10.17605/OSF.IO/4VPUF
# Repository: ZeroPhi | Companion to spectral_device.py
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
#
# RESEARCH LINEAGE
#   Foundations of the Spectral Computer (October 2025)
#   Spectral Device 1.0 (November 2026)
#   Spectral Device 1.0 | Extension I: Spectral SAT (November 2026)
#   This extension develops the computational branch of the original
#   architecture, moving from violation histograms to direct CNF relaxation.
#
# PURPOSE
#   Supplements, rather than replaces, the original spectral device.
#   Operates directly on CNF clauses using violation-energy relaxation,
#   without constructing the full violation histogram over 2^n assignments.
#   The parent implementation remains unchanged.
#
# ARCHITECTURE
#   1. DIMACS CNF parser and model verification
#   2. Annealing-inspired violation-energy relaxation and optional
#      adaptive clause weighting across restarts
#   3. Independent, complete DPLL reference solver
#   4. Random 3-SAT generator near the phase transition
#   5. Benchmark harness and reproducible self-tests
#   6. Structured instances: graph coloring, parity, pigeonhole
#   7. Optional PySAT/CaDiCaL ground truth, DPLL fallback
#   8. Residual-energy calibration
#   9. Command-line interface
#
# SCOPE
#   E(a) = number of violated clauses. E(a)=0 certifies SAT when the
#   assignment is checked against the original formula. Exhausting the
#   relaxation budget returns UNKNOWN, never a certificate of UNSAT.
#   Fixed-budget relaxation is polynomial in input size; no universal
#   polynomial bound on convergence or exact SAT decision is established.
#   DPLL is complete, with worst-case exponential time.
#   This companion is a software heuristic, not a hardware fidelity test.
#
# USAGE
#   python3 spectral_sat.py selftest
#   python3 spectral_sat.py solve instance.cnf
#   python3 spectral_sat.py solve instance.cnf --verify
#   python3 spectral_sat.py solve instance.cnf --restarts 80 --steps 8000
#   python3 spectral_sat.py bench --sizes 10 15 20 25 30 --trials 5
#   python3 spectral_sat.py bench --quick
#   python3 spectral_sat.py solve instance.cnf --weighting
#   python3 spectral_sat.py bench --quick --weighting
#   python3 spectral_sat.py structured --weighting
#   python3 spectral_sat.py calibrate --n 30 --trials 20
# DEPENDENCIES: Python 3 standard library; optional python-sat.
# =============================================================================

import argparse
import itertools
import math
import random
import time
from pathlib import Path


# =============================================================================
# 1. CNF parsing and verification
# =============================================================================

def normalize_cnf(clauses, n_vars):
    """Copy CNF into sets of signed, one-based integer literals."""
    if type(n_vars) is not int or n_vars < 0:
        raise ValueError("n_vars must be a nonnegative integer")
    result = []
    for clause in clauses:
        raw = list(clause)
        if any(type(lit) is not int or not 1 <= abs(lit) <= n_vars for lit in raw):
            raise ValueError("literal must be a nonzero integer within variable range")
        result.append(set(raw))
    return result


def parse_dimacs(text):
    """Parse DIMACS, including multiline, multiple-per-line and empty clauses.

    A header is optional for simple literal streams. When present, its variable
    and clause counts are enforced. A zero terminates each clause.
    """
    declared = None
    clauses, pending = [], []
    largest = 0
    started = False
    for line_no, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("c"):
            continue
        if line.startswith("%"):
            break
        if line.startswith("p"):
            fields = line.split()
            if declared is not None or started or len(fields) != 4 or fields[:2] != ["p", "cnf"]:
                raise ValueError(f"line {line_no}: invalid or misplaced DIMACS header")
            n, m = map(int, fields[2:])
            if n < 0 or m < 0:
                raise ValueError(f"line {line_no}: negative header count")
            declared = (n, m)
            continue
        started = True
        for token in line.split():
            try:
                lit = int(token)
            except ValueError as exc:
                raise ValueError(f"line {line_no}: invalid literal {token!r}") from exc
            if lit == 0:
                clauses.append(set(pending))
                pending.clear()
            else:
                largest = max(largest, abs(lit))
                if declared is not None and abs(lit) > declared[0]:
                    raise ValueError(f"line {line_no}: literal exceeds declared variable count")
                pending.append(lit)
    if pending:
        raise ValueError("unterminated DIMACS clause (missing 0)")
    if declared is not None:
        n, m = declared
        if len(clauses) != m:
            raise ValueError(f"expected {m} clauses, found {len(clauses)}")
        return n, clauses
    return largest, clauses


def clause_satisfied(clause, assignment):
    return any(abs(lit) in assignment and assignment[abs(lit)] == (lit > 0)
               for lit in clause)


def violation_energy(clauses, assignment):
    return sum(not clause_satisfied(c, assignment) for c in clauses)


def verify_model(clauses, n_vars, assignment):
    return (isinstance(assignment, dict)
            and all(type(assignment.get(v)) is bool for v in range(1, n_vars + 1))
            and violation_energy(clauses, assignment) == 0)


def model_to_dimacs(assignment):
    """Preserve the original mapping API: variable -> signed literal."""
    return {v: v if val else -v for v, val in sorted(assignment.items())}


# =============================================================================
# 2. Violation-energy relaxation (spectral framework, no full enumeration)
# =============================================================================

class SpectralRelaxationSolver:
    """Clause-directed, annealing-inspired local search.

    Returns (verdict, best_assignment, best_energy, stats). Verdict is SAT
    only for a verified zero-energy model, otherwise UNKNOWN. The proposal
    distribution is asymmetric (select a violated clause), so the exponential
    uphill acceptance rule is not a claim of exact Gibbs sampling.

    With L total literal occurrences, R restarts and S steps per restart,
    a conservative worst-case time bound is O(R*(n + L + S*(L+1)) + n*m)
    after preprocessing, where m is the clause count. The n*m term covers
    snapshots of strictly improving assignments; for fixed-width nonempty
    clauses, L=O(m). Storage is
    O(n+L+m+R), including per-restart diagnostics. No 2^n table is built.
    """

    def __init__(self, seed=0, max_restarts=40, steps_per_restart=4000, weighting=False):
        if type(max_restarts) is not int or max_restarts < 1:
            raise ValueError("max_restarts must be a positive integer")
        if type(steps_per_restart) is not int or steps_per_restart < 0:
            raise ValueError("steps_per_restart must be a nonnegative integer")
        if type(weighting) is not bool:
            raise ValueError("weighting must be a boolean")
        self.weighting = weighting
        self.rng = random.Random(seed)
        self.max_restarts = max_restarts
        self.steps_per_restart = steps_per_restart

    @staticmethod
    def _build_delta(n_vars, clauses):
        occurrences = [set() for _ in range(n_vars + 1)]
        for idx, clause in enumerate(clauses):
            for lit in clause:
                occurrences[abs(lit)].add(idx)
        return [tuple(sorted(indices)) for indices in occurrences]

    def solve(self, clauses, n_vars):
        clauses = normalize_cnf(clauses, n_vars)
        if not clauses:
            return "SAT", {v: True for v in range(1, n_vars + 1)}, 0, {
                "restarts": 0, "steps": 0, "residual_energies": [], "min_residual": 0}
        if any(not c for c in clauses):
            model = {v: True for v in range(1, n_vars + 1)}
            energy = violation_energy(clauses, model)
            return "UNKNOWN", model, energy, {
                "restarts": 0, "steps": 0, "residual_energies": [],
                "min_residual": energy, "reason": "explicit empty clause"}

        occurrences = self._build_delta(n_vars, clauses)
        # Ordered literals make fixed-seed runs reproducible across hash seeds.
        choices = [tuple(sorted(c)) for c in clauses]
        weights = [1.0] * len(clauses) if self.weighting else None
        best_e, best_a = math.inf, None
        hist, total_steps = [], 0
        beta0, beta1 = 0.3, 4.0

        def sat_result(assignment, restart):
            if not verify_model(clauses, n_vars, assignment):
                raise RuntimeError("internal error: zero-energy model failed verification")
            return "SAT", dict(assignment), 0, {
                "restarts": restart, "steps": total_steps,
                "residual_energies": hist + [0], "min_residual": 0}

        for restart in range(1, self.max_restarts + 1):
            assignment = {v: self.rng.random() < 0.5 for v in range(1, n_vars + 1)}
            # Indexed set: O(1) random choice, insertion and deletion.
            violated = [i for i, c in enumerate(clauses) if not clause_satisfied(c, assignment)]
            position = {idx: pos for pos, idx in enumerate(violated)}

            def add_violation(idx):
                if idx not in position:
                    position[idx] = len(violated)
                    violated.append(idx)

            def remove_violation(idx):
                pos = position.pop(idx)
                last = violated.pop()
                if pos < len(violated):
                    violated[pos] = last
                    position[last] = pos

            if len(violated) < best_e:
                best_e, best_a = len(violated), dict(assignment)
            if not violated:
                return sat_result(assignment, restart)

            for step in range(self.steps_per_restart):
                total_steps += 1
                t = step / max(1, self.steps_per_restart - 1)
                beta = beta0 * (beta1 / beta0) ** t
                c_idx = (self.rng.choice(violated) if weights is None else
                         self.rng.choices(violated, weights=[weights[i] for i in violated], k=1)[0])
                v = abs(self.rng.choice(choices[c_idx]))
                newly_violated, newly_satisfied = [], []
                assignment[v] = not assignment[v]
                for idx in occurrences[v]:
                    before = idx not in position
                    after = clause_satisfied(clauses[idx], assignment)
                    if before and not after:
                        newly_violated.append(idx)
                    elif not before and after:
                        newly_satisfied.append(idx)
                delta = len(newly_violated) - len(newly_satisfied)
                if delta <= 0 or self.rng.random() < math.exp(-beta * delta):
                    for idx in newly_violated:
                        add_violation(idx)
                    for idx in newly_satisfied:
                        remove_violation(idx)
                    if len(violated) < best_e:
                        best_e, best_a = len(violated), dict(assignment)
                    # Check immediately, including the final permitted flip.
                    if not violated:
                        return sat_result(assignment, restart)
                else:
                    assignment[v] = not assignment[v]
            hist.append(len(violated))
            if weights is not None:
                for idx in violated:
                    weights[idx] += 1.0

        if violation_energy(clauses, best_a) != best_e:
            raise RuntimeError("internal error: residual energy mismatch")
        return "UNKNOWN", best_a, best_e, {
            "restarts": self.max_restarts, "steps": total_steps,
            "residual_energies": hist, "min_residual": best_e,
            "reason": "relaxation budget exhausted"}


# =============================================================================
# 3. Independent DPLL ground truth (complete, worst-case exponential)
# =============================================================================

def dpll_solve(clauses, n_vars):
    """Return a verified complete model, or None if the formula is UNSAT.

    Iterative DFS avoids Python's recursion limit. Unit propagation is used
    before branching. This is deliberately independent of the relaxation engine.
    """
    original = normalize_cnf(clauses, n_vars)
    # Tautological clauses are always satisfied.
    initial = [c for c in original if not any(-lit in c for lit in c)]

    def simplify(cl, lit):
        return [c - {-lit} for c in cl if lit not in c]

    stack = [(initial, {})]
    while stack:
        cl, assn = stack.pop()
        while cl and not any(not c for c in cl):
            unit = next((next(iter(c)) for c in cl if len(c) == 1), None)
            if unit is None:
                break
            v, val = abs(unit), unit > 0
            if v in assn and assn[v] != val:
                cl = [set()]
                break
            assn[v] = val
            cl = simplify(cl, unit)
        if any(not c for c in cl):
            continue
        if not cl:
            model = {v: assn.get(v, True) for v in range(1, n_vars + 1)}
            if not verify_model(original, n_vars, model):
                raise RuntimeError("internal error: DPLL returned an invalid model")
            return model
        lit = min(min(cl, key=len), key=lambda x: (abs(x), x))
        for choice in (-lit, lit):
            child = dict(assn)
            child[abs(choice)] = choice > 0
            stack.append((simplify(cl, choice), child))
    return None


# =============================================================================
# 4. Random 3-SAT near the phase transition
# =============================================================================

def random_3sat(n, m, seed=None):
    if type(n) is not int or n < 3 or type(m) is not int or m < 0:
        raise ValueError("random 3-SAT requires n >= 3 and m >= 0")
    rng = random.Random(seed)
    clauses = []
    for _ in range(m):
        vs = rng.sample(range(1, n + 1), 3)
        clauses.append({v if rng.random() < 0.5 else -v for v in vs})
    return n, clauses


# =============================================================================
# 5. Benchmark harness and self-tests
# =============================================================================

def benchmark(n_list=(10, 15, 20, 25, 30), ratio=4.26, trials=5, seed=1234,
              restarts=40, steps=4000, weighting=False):
    """Compare fixed-budget relaxation with DPLL on the same instances.

    'accuracy' is the original binary heuristic score (UNKNOWN treated as
    an UNSAT guess only for scoring). Certified SAT coverage and false-negative
    counts are also reported so UNKNOWN is never confused with a proof.
    """
    if trials < 1 or not math.isfinite(ratio) or ratio < 0:
        raise ValueError("trials must be positive and ratio finite and nonnegative")
    rng = random.Random(seed)
    results = []
    for n in n_list:
        m = int(ratio * n)
        tp = tn = fn = fp = 0
        t_spec = t_dpll = 0.0
        unknown_residuals = []
        for _ in range(trials):
            inst_seed = rng.randrange(10**9)
            _, clauses = random_3sat(n, m, inst_seed)
            t0 = time.perf_counter()
            verdict, model, energy, _ = SpectralRelaxationSolver(
                inst_seed, restarts, steps, weighting).solve(clauses, n)
            t_spec += time.perf_counter() - t0
            t0 = time.perf_counter()
            truth, _, backend = ground_truth(clauses, n)
            t_dpll += time.perf_counter() - t0
            if verdict == "SAT":
                if not verify_model(clauses, n, model):
                    raise RuntimeError("invalid relaxation model")
                if truth:
                    tp += 1
                else:
                    fp += 1
            else:
                unknown_residuals.append(energy)
                if truth:
                    fn += 1
                else:
                    tn += 1
        results.append({
            "n": n, "m": m, "trials": trials, "weighting": weighting, "backend": backend,
            "accuracy": (tp + tn) / trials,
            "spectral_s": t_spec / trials, "dpll_s": t_dpll / trials,
            "sat_frac": (tp + fn) / trials,
            "verified_sat": tp, "unknown_sat": fn, "unknown_unsat": tn,
            "false_sat": fp, "unknown": fn + tn,
            "sat_recall": tp / (tp + fn) if tp + fn else None,
            "mean_unknown_energy": (sum(unknown_residuals) / len(unknown_residuals)
                                    if unknown_residuals else None),
        })
    return results


def _require(condition, message):
    if not condition:
        raise AssertionError(message)


def _brute_force(clauses, n):
    """Independent small-instance test oracle, not used by the solver."""
    for bits in itertools.product((False, True), repeat=n):
        a = dict(enumerate(bits, 1))
        if all(any(bits[abs(lit)-1] == (lit > 0) for lit in c) for c in clauses):
            return a
    return None


def selftest():
    _require(parse_dimacs("c test\np cnf 3 3\n1 -2\n3 0 2 0\n0\n")
             == (3, [{1, -2, 3}, {2}, set()]), "multiline/empty clause parser")
    _require(parse_dimacs("p cnf 0 0\n") == (0, []), "empty formula parser")
    _require(parse_dimacs("1 0\n-2 0\n%\n0\n") == (2, [{1}, {-2}]), "headerless parser")
    for bad in ("p cnf 1 1\n2 0", "p cnf 1 2\n1 0", "p cnf 1 1\n1",
                "p cnf -1 0", "p cnf 1 1\nx 0", "p cnf 1 0\np cnf 1 0"):
        try:
            parse_dimacs(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid DIMACS accepted: {bad!r}")
    print("PASS T1: DIMACS parser and malformed-input rejection")

    hand = [(0, [], True), (0, [set()], False), (3, [], True),
            (1, [{1}, {-1}], False), (1, [{1, -1}], True),
            (3, [{1}, {-1, 2}, {-2, 3}], True),
            (2, [{1, 2}, {-1, 2}, {1, -2}, {-1, -2}], False)]
    for n, cl, expected in hand:
        model = dpll_solve(cl, n)
        _require((model is not None) == expected, "DPLL hand-case verdict")
        v, a, e, stats = SpectralRelaxationSolver(1, 3, 100).solve(cl, n)
        _require(e == violation_energy(cl, a), "relaxation energy mismatch")
        _require(stats["min_residual"] == e, "residual statistic mismatch")
        _require(v == ("SAT" if expected else "UNKNOWN"), "relaxation hand-case verdict")
        if v == "SAT":
            _require(verify_model(cl, n, a), "invalid SAT model")
    print("PASS T2: seven hand cases, including empty CNF and contradictory units")

    # Seed 0 starts x1=False. The sole permitted flip must be recognized as SAT.
    v, a, e, stats = SpectralRelaxationSolver(0, 1, 1).solve([{1}], 1)
    _require(v == "SAT" and a == {1: True} and e == 0 and stats["steps"] == 1,
             "final-step SAT not recognized")
    v, a, e, _ = SpectralRelaxationSolver(0, 1, 0).solve([{1}], 1)
    _require(v == "UNKNOWN" and e == 1, "zero budget must remain UNKNOWN")
    print("PASS T3: final-step SAT and zero-budget UNKNOWN")

    # All subsets of the nine possible non-tautological clauses on 2 vars,
    # including the empty clause: 512 distinct formulas.
    universe = [{l for l, sign in zip((1, 2), signs) if sign == 1} |
                {-l for l, sign in zip((1, 2), signs) if sign == -1}
                for signs in itertools.product((-1, 0, 1), repeat=2)]
    for mask in range(1 << len(universe)):
        cl = [c for i, c in enumerate(universe) if mask & (1 << i)]
        truth = _brute_force(cl, 2)
        exact = dpll_solve(cl, 2)
        _require((truth is None) == (exact is None), f"DPLL exhaustive case {mask}")
        v, a, e, _ = SpectralRelaxationSolver(mask, 2, 12).solve(cl, 2)
        _require(e == violation_energy(cl, a), f"energy case {mask}")
        if v == "SAT":
            _require(truth is not None and verify_model(cl, 2, a), f"false SAT case {mask}")
        else:
            _require(v == "UNKNOWN" and e > 0, f"invalid UNKNOWN case {mask}")
    print("PASS T4: 512 exhaustive two-variable CNF comparisons against brute force")

    rng = random.Random(20261128)
    for i in range(300):
        n = rng.randint(1, 8)
        literals = list(range(1, n+1)) + list(range(-n, 0))
        cl = [set(rng.sample(literals, rng.randint(1, min(5, 2*n))))
              for _ in range(rng.randint(0, 24))]
        truth = _brute_force(cl, n)
        exact = dpll_solve(cl, n)
        _require((truth is None) == (exact is None), f"random DPLL case {i}")
        v, a, e, s = SpectralRelaxationSolver(i, 3, 100).solve(cl, n)
        _require(e == violation_energy(cl, a) == s["min_residual"], f"random energy case {i}")
        _require(v != "SAT" or (truth is not None and verify_model(cl, n, a)),
                 f"random false SAT case {i}")
    print("PASS T5: 300 randomized CNF comparisons against brute force")

    _, cl = random_3sat(10, 42, 42)
    a = SpectralRelaxationSolver(42, 3, 100).solve(cl, 10)
    b = SpectralRelaxationSolver(42, 3, 100).solve(cl, 10)
    _require(a == b, "fixed-seed results differ")
    print("PASS T6: deterministic fixed-seed relaxation")
    edges = [(i, (i+1)%5) for i in range(5)]
    nc, c5 = graph_coloring_cnf(range(5), iter(edges), 3)
    _require(len(c5) == 35, "generator edges lost")
    nk, k4 = graph_coloring_cnf(range(4), itertools.combinations(range(4), 2), 3)
    _require(not ground_truth(k4, nk)[0], "K4 must be UNSAT")
    _require(ground_truth(c5, nc)[0], "C5 must be SAT")
    _require(SpectralRelaxationSolver(7, 10, 3000).solve(c5, nc)[0] == "SAT", "C5 relaxation")
    np_, php44 = pigeonhole_cnf(4, 4)
    nq, php54 = pigeonhole_cnf(5, 4)
    _require(ground_truth(php44, np_)[0], "PHP(4,4) must be SAT")
    _require(not ground_truth(php54, nq)[0], "PHP(5,4) must be UNSAT")
    npar, par = parity_cnf(6, 5, seed=3)
    _require(ground_truth(par, npar)[0] == (_brute_force(par, npar) is not None), "parity truth")
    for rhs in (False, True):
        for bits in itertools.product((False, True), repeat=3):
            model = dict(enumerate(bits, 1))
            _require((violation_energy(_xor3(1,2,3,rhs),model)==0) == ((sum(bits)%2)==rhs), "XOR encoding")
    print("PASS T7: structured instances and exhaustive ternary XOR encoding")
    aw = SpectralRelaxationSolver(42, 5, 200, weighting=True).solve(cl, 10)
    bw = SpectralRelaxationSolver(42, 5, 200, weighting=True).solve(cl, 10)
    _require(aw == bw, "weighted reproducibility")
    for n, formula in [(nc,c5),(nq,php54)]:
        v,a,e,_ = SpectralRelaxationSolver(7, 10, 1000, weighting=True).solve(formula,n)
        _require(e == violation_energy(formula,a), "weighted energy")
        _require(v != "SAT" or verify_model(formula,n,a), "weighted model")
        if n == nq:
            _require(v == "UNKNOWN" and e > 0, "weighted UNSAT must remain UNKNOWN")
    print("PASS T8: clause weighting determinism and semantics")
    _require(_signature([1,1],[1])["accuracy"] == 2/3, "threshold must include all-SAT choice")
    _require(_signature([1],[1])["auc"] == .5, "AUC tie")
    print("PASS T9: calibration thresholds and AUC ties")
    print("--- self-test: 9/9 PASS ---")
    return True


# =============================================================================
# 6. Structured instance generators
# =============================================================================

def graph_coloring_cnf(vertices, edges, colors):
    """Encode exactly one color per vertex and different colors on edges."""
    if type(colors) is not int or colors < 1:
        raise ValueError("colors must be a positive integer")
    vertices, edges = list(vertices), list(edges)
    if len(set(vertices)) != len(vertices):
        raise ValueError("vertices must be distinct")
    index = {v:i for i,v in enumerate(vertices)}
    if any(u not in index or w not in index for u,w in edges):
        raise ValueError("edge references unknown vertex")
    def x(v,c): return index[v]*colors+c+1
    clauses = []
    for v in vertices:
        clauses.append({x(v,c) for c in range(colors)})
        clauses.extend({-x(v,c1),-x(v,c2)} for c1,c2 in itertools.combinations(range(colors),2))
    clauses.extend({-x(u,c),-x(w,c)} for u,w in edges for c in range(colors))
    return len(vertices)*colors, clauses


def _xor3(a,b,c,want):
    patterns = {True: ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)),
                False: ((-1,1,1),(1,-1,1),(1,1,-1),(-1,-1,-1))}
    return [{s*v for s,v in zip(neg,(a,b,c))} for neg in patterns[want]]


def parity_cnf(n, constraints, seed=None):
    if type(n) is not int or n < 3 or type(constraints) is not int or constraints < 0:
        raise ValueError("parity requires n >= 3 and constraints >= 0")
    rng = random.Random(seed)
    clauses = []
    for _ in range(constraints):
        a,b,c = rng.sample(range(1,n+1),3)
        clauses.extend(_xor3(a,b,c,rng.random()<.5))
    return n, clauses


def pigeonhole_cnf(pigeons, holes):
    if type(pigeons) is not int or type(holes) is not int or min(pigeons,holes)<1:
        raise ValueError("pigeons and holes must be positive integers")
    def p(i,j): return (i-1)*holes+j
    clauses = [{p(i,j) for j in range(1,holes+1)} for i in range(1,pigeons+1)]
    clauses.extend({-p(i,j),-p(k,j)} for j in range(1,holes+1)
                   for i,k in itertools.combinations(range(1,pigeons+1),2))
    return pigeons*holes, clauses


# =============================================================================
# 7. Optional complete ground-truth backend
# =============================================================================

def ground_truth(clauses,n_vars):
    normalized = normalize_cnf(clauses,n_vars)
    try:
        from pysat.solvers import Cadical153
    except ImportError:
        model = dpll_solve(normalized,n_vars)
        return model is not None, model, "dpll"
    with Cadical153(bootstrap_with=[sorted(c) for c in normalized]) as solver:
        if not solver.solve(): return False,None,"pysat-cadical153"
        model = {abs(l):l>0 for l in (solver.get_model() or []) if 1<=abs(l)<=n_vars}
        for v in range(1,n_vars+1): model.setdefault(v,True)
        if not verify_model(normalized,n_vars,model):
            raise RuntimeError("invalid PySAT model")
        return True,model,"pysat-cadical153"


# =============================================================================
# 8. Residual-energy calibration (descriptive, in-sample)
# =============================================================================

def _signature(sat_vals, unsat_vals):
    if not sat_vals or not unsat_vals: return None
    values = sorted(set(sat_vals+unsat_vals))
    # Include both constant classifiers, including all-SAT above the maximum.
    candidates = values+[math.nextafter(values[-1],math.inf)]
    def score(cut):
        return (sum(v<cut for v in sat_vals)+sum(v>=cut for v in unsat_vals))/(len(sat_vals)+len(unsat_vals))
    cut = max(candidates,key=score)
    auc = sum((u>s)+.5*(u==s) for u in unsat_vals for s in sat_vals)/(len(sat_vals)*len(unsat_vals))
    return {"threshold":cut,"accuracy":score(cut),"auc":auc}


def calibrate(n, ratio=4.26, trials=20, seed=1234, restarts=10, steps=1000, weighting=False):
    if trials<1 or not math.isfinite(ratio) or ratio<0:
        raise ValueError("trials must be positive and ratio finite and nonnegative")
    rng = random.Random(seed)
    m = int(ratio*n)
    solved, missed_sat, unsat = [],[],[]
    for _ in range(trials):
        inst_seed=rng.randrange(10**9)
        _,clauses=random_3sat(n,m,inst_seed)
        truth,_,_=ground_truth(clauses,n)
        verdict,model,energy,stats=SpectralRelaxationSolver(inst_seed,restarts,steps,weighting).solve(clauses,n)
        hist=stats["residual_energies"]
        entry={"min_residual":energy,"mean_residual":sum(hist)/len(hist) if hist else None,"residuals":hist}
        (solved if verdict=="SAT" else missed_sat if truth else unsat).append(entry)
    def class_stats(entries):
        if not entries: return {"count":0}
        mins=[e["min_residual"] for e in entries]
        means=[e["mean_residual"] for e in entries]
        return {"count":len(entries),"min_residual_mean":sum(mins)/len(mins),
                "min_residual_min":min(mins),"min_residual_max":max(mins),
                "mean_residual_mean":sum(means)/len(means),
                "frac_restart_at_best":sum(e["residuals"].count(e["min_residual"]) for e in entries)/sum(len(e["residuals"]) for e in entries)}
    signatures={}
    for key in ("min_residual","mean_residual"):
        sig=_signature([e[key] for e in missed_sat],[e[key] for e in unsat])
        if sig is not None: signatures[key]=sig
    return {"n":n,"m":m,"trials":trials,"restarts":restarts,"steps":steps,"weighting":weighting,
            "solved_sat":len(solved),"missed_sat":len(missed_sat),"unsat":len(unsat),
            "sat_class":class_stats(missed_sat),"unsat_class":class_stats(unsat),"signatures":signatures,
            "threshold":signatures.get("min_residual",{}).get("threshold"),
            "threshold_accuracy":signatures.get("min_residual",{}).get("accuracy"),
            "auc":signatures.get("min_residual",{}).get("auc")}


def _run_structured(args):
    cases=[("C5 3-coloring",*graph_coloring_cnf(range(5),[(i,(i+1)%5) for i in range(5)],3)),
           ("K4 3-coloring",*graph_coloring_cnf(range(4),itertools.combinations(range(4),2),3)),
           ("parity 24/16",*parity_cnf(24,16,9)),
           ("PHP(4,4)",*pigeonhole_cnf(4,4)),("PHP(5,4)",*pigeonhole_cnf(5,4))]
    for name,n,clauses in cases:
        t=time.perf_counter()
        v,a,e,stats=SpectralRelaxationSolver(args.seed,args.restarts,args.steps,args.weighting).solve(clauses,n)
        elapsed=time.perf_counter()-t
        truth,_,backend=ground_truth(clauses,n)
        print(f"{name}: relaxation={v} E={e}; truth={'SAT' if truth else 'UNSAT'} ({backend}); {elapsed:.4f}s")


def _run_calibrate(args):
    report=calibrate(args.n,args.ratio,args.trials,args.seed,args.restarts,args.steps,args.weighting)
    print(f"n={report['n']} m={report['m']} trials={report['trials']} budget={report['restarts']}x{report['steps']}")
    print(f"solved_SAT={report['solved_sat']} missed_SAT={report['missed_sat']} UNSAT={report['unsat']}")
    for key in ("sat_class","unsat_class"):
        print(key,report[key])
    for key,sig in report['signatures'].items():
        print(f"{key}: threshold={sig['threshold']:.6g} in-sample_accuracy={sig['accuracy']:.1%} AUC={sig['auc']:.3f}")
    if not report['signatures']: print("Signature not measurable: one or both UNKNOWN classes empty.")
    print("Descriptive calibration only; no held-out validation or UNSAT certificate.")


# =============================================================================
# 9. CLI: real DIMACS formulas and benchmark
# =============================================================================


def _print_benchmark(rows):
    print("UNKNOWN is not UNSAT; guess accuracy treats UNKNOWN as UNSAT only for scoring.")
    for r in rows:
        recall = "n/a" if r["sat_recall"] is None else f"{r['sat_recall']:.1%}"
        print(f"n={r['n']:3d} m={r['m']:4d} trials={r['trials']:2d} "
              f"guess_acc={r['accuracy']:.1%} SAT_recall={recall} "
              f"verified_SAT={r['verified_sat']} UNKNOWN={r['unknown']} "
              f"missed_SAT={r['unknown_sat']} false_SAT={r['false_sat']} "
              f"spectral={r['spectral_s']:.4f}s reference={r['dpll_s']:.4f}s ({r['backend']})")


def _print_model(model):
    print("MODEL: " + " ".join(map(str, model_to_dimacs(model).values())) + (" " if model else "") + "0")


def _cli(argv=None):
    p = argparse.ArgumentParser(description="Spectral Device 1.0 Extension I: Spectral SAT")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("selftest", help="run reproducible correctness tests")
    solve = sub.add_parser("solve", help="relax a DIMACS CNF formula")
    solve.add_argument("path", type=Path)
    solve.add_argument("--seed", type=int, default=0)
    solve.add_argument("--restarts", type=int, default=40)
    solve.add_argument("--steps", type=int, default=4000)
    solve.add_argument("--verify", action="store_true", help="also run complete DPLL (can be expensive)")
    bench = sub.add_parser("bench", help="compare relaxation against DPLL")
    bench.add_argument("--sizes", type=int, nargs="+", default=[10, 15, 20, 25, 30])
    bench.add_argument("--ratio", type=float, default=4.26)
    bench.add_argument("--trials", type=int, default=5)
    bench.add_argument("--seed", type=int, default=1234)
    bench.add_argument("--restarts", type=int, default=40)
    bench.add_argument("--steps", type=int, default=4000)
    bench.add_argument("--quick", action="store_true", help="use sizes 8, 12, 16; 3 trials; 5 restarts; 500 steps")
    structured = sub.add_parser("structured")
    structured.add_argument("--seed",type=int,default=7)
    structured.add_argument("--restarts",type=int,default=40)
    structured.add_argument("--steps",type=int,default=4000)
    cal = sub.add_parser("calibrate")
    cal.add_argument("--n",type=int,default=30)
    cal.add_argument("--ratio",type=float,default=4.26)
    cal.add_argument("--trials",type=int,default=20)
    cal.add_argument("--seed",type=int,default=1234)
    cal.add_argument("--restarts",type=int,default=10)
    cal.add_argument("--steps",type=int,default=1000)
    for command in (solve,bench,structured,cal):
        command.add_argument("--weighting",action="store_true")
    args = p.parse_args(argv)
    try:
        if args.cmd in (None, "selftest"):
            selftest()
        elif args.cmd == "bench":
            sizes, trials, restarts, steps = args.sizes, args.trials, args.restarts, args.steps
            if args.quick:
                sizes, trials, restarts, steps = [8, 12, 16], 3, 5, 500
            _print_benchmark(benchmark(sizes, args.ratio, trials, args.seed, restarts, steps, args.weighting))
        elif args.cmd == "structured":
            _run_structured(args)
        elif args.cmd == "calibrate":
            _run_calibrate(args)
        elif args.cmd == "solve":
            n, clauses = parse_dimacs(args.path.read_text(encoding="utf-8"))
            print(f"Loaded {len(clauses)} clauses over {n} vars from {args.path}")
            verdict, model, e, stats = SpectralRelaxationSolver(
                args.seed, args.restarts, args.steps, args.weighting).solve(clauses, n)
            print(f"RELAXATION: {verdict} (best energy={e}, steps={stats['steps']})")
            if verdict == "SAT":
                _print_model(model)
            else:
                print("NOTE: relaxation gives no UNSAT certificate.")
            if args.verify:
                exact = dpll_solve(clauses, n)
                truth = "SAT" if exact is not None else "UNSAT"
                print(f"DPLL: {truth}")
                if verdict == "SAT" and truth != "SAT":
                    raise RuntimeError("relaxation/DPLL disagreement")
                if verdict != "SAT" and exact is not None:
                    _print_model(exact)
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
'''

# ===========================================================================
# spectral-research: Energy-signature research toolkit
# ===========================================================================
MANIFEST['spectral-research'] = {'filename': 'spectral_signature_research.py', 'description': 'Energy-signature research toolkit', 'dependencies': ('spectral-v1',), 'sha256': '143cc0bd2638887f4b1aa1c6731934735eff4b4bb9bb1d9b76e7e4723a6b40e9', 'bytes': 21747}
SOURCES['spectral-research'] = r'''#!/usr/bin/env python3
# =============================================================================
# Spectral Device 1.0 | Extension I: Spectral SAT
# Companion Research Module: Energy-Signature Scaling Experiment
# Robert W. Jones | CornfieldLabs LLC | November 2026
#
# Original: Foundations of the Spectral Computer (October 2025)
# DOI: 10.17605/OSF.IO/4VPUF
# Repository: ZeroPhi
# Parent implementation: spectral_device.py
# SAT extension: spectral_sat.py
# Companion experiment: spectral_signature_research.py
#
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing inquiries: cornfieldlabsllc@gmail.com
#
# Research question
# ----------------
# Does the violation-energy relaxation of spectral_sat.py leave a
# statistically separable signature on UNSAT vs satisfiable (but unsolved)
# random 3-SAT instances near the hardness phase transition (m/n ~ 4.26),
# and does that separation sharpen or wash out as n grows?
#
# This is the experimental core of the "non-natural complexity measure"
# program: if some relaxation-derived feature separates SAT from UNSAT with
# AUC approaching 1.0 as n grows, the feature is a candidate complexity
# measure. If it plateaus near chance, the simple features are heuristics.
#
# Design
# ------
# 1. Generate random 3-SAT instances at the phase transition.
# 2. Label each instance SAT / UNSAT with a counter-based DPLL routine
#    (ground truth; time-capped).
# 3. Run the SpectralRelaxationSolver with a FIXED budget so that many
#    satisfiable instances are NOT solved ("missed SAT" class), leaving a
#    measurable residual energy on both classes.
# 4. Extract scalar and trajectory features from the residual-energy
#    history.
# 5. Compute rank-based separation (AUC, threshold accuracy) between the
#    missed-SAT and UNSAT feature distributions, per size n.
#
# Safety invariants enforced by assertion:
#   - The relaxation NEVER claims SAT on a labeled UNSAT instance
#     (any such event aborts the experiment).
#   - Every SAT verdict's model is verified by the solver itself.
#
# Requirements
# ------------
# Place this file next to spectral_sat.py (repo ZeroPhi, CornfieldLabs LLC).
# Standard library only; no numpy needed. Timeout uses POSIX SIGALRM.
#
# Usage
# -----
#   python3 spectral_signature_research.py sweep --sizes 40 55 70 --trials 100
#   python3 spectral_signature_research.py sweep --sizes 40 70 \
#          --steps 400 --restarts 4
#   python3 spectral_signature_research.py sweep --sizes 40 55 70 --weighting
#   python3 spectral_signature_research.py one --n 70 --trials 120 --features
#   python3 spectral_signature_research.py spectral --n 70 --trials 120
#
# Previously reported findings (not independently reproduced here):
#   FIXED budget 2x250:   AUC peaks ~0.70 at n=70, then plateaus ~0.63.
#   SCALED budget 4x5n:   AUC 0.559 (n=40) rising monotonically to
#                         0.759 (n=100), weighting on, zero false SATs.
#   To run the size-scaled 4x5n budget:
#   python3 spectral_signature_research.py sweep --sizes 40 55 70 85 100 \
#          --trials 100 --weighting --restarts 4 --steps-per-var 5
#   --steps 500 instead gives a fixed 4x500 budget.
#
# Reference solver: counter-based DPLL v2 with initial unit propagation
# and chronological backtracking after immediate decision conflicts.
# AUC is descriptive, not an exact SAT decision or a complexity-theoretic proof.
# Residual histories record restart endpoints, not individual flip steps.
# Threshold accuracies are in-sample; timeouts may bias the labeled sample.
# =============================================================================

import argparse
import math
import random
import signal
import statistics as st
import sys
import time

from spectral_sat import (
    SpectralRelaxationSolver,
    dpll_solve,
    _signature,
)

RATIO = 4.26  # 3-SAT phase-transition clause/variable ratio


# -----------------------------------------------------------------------------
# 1. Ground-truth labeling with a wall-clock timeout
# -----------------------------------------------------------------------------

class _DpllTimeout(Exception):
    pass


def _alarm(signum, frame):
    raise _DpllTimeout()


def enable_dpll_timeout():
    signal.signal(signal.SIGALRM, _alarm)


# --- Fast ground-truth labeler (counter-based DPLL, v2) ---------------------
# Original author reports 4875/4875 sparse/wide and 1000/1000 dense
# comparisons, 20/20 agreement at n=100, and ~22x speedup at n=100.
# These reported results and the original scaling sweeps were not
# independently reproduced in full.
# v2 seeds unit clauses and backtracks after immediate decision conflicts.


def fdpll(clauses, n):
    """Return a satisfying assignment dict, or False if UNSAT."""
    from collections import deque
    cl = [list(c) for c in clauses]
    m = len(cl)
    val = [0] * (n + 1)
    nsat = [0] * m
    nunass = [len(c) for c in cl]
    occ = {}
    for i, c in enumerate(cl):
        for l in c:
            occ.setdefault(l, []).append(i)
    trail = []
    state = {"sat_count": 0}
    forced = deque()
    for i, c in enumerate(cl):
        if len(c) == 1:
            forced.append(i)

    def assign(v, b, is_dec):
        # ATOMIC: always update every occurrence, report conflict after.
        val[v] = b
        trail.append((v, b, is_dec))
        conflict = False
        for l, satisfied in ((v, b == 1), (-v, b == -1)):
            for i in occ.get(l, ()):
                if satisfied:
                    if nsat[i] == 0:
                        state["sat_count"] += 1
                    nsat[i] += 1
                else:
                    nunass[i] -= 1
                    if nsat[i] == 0:
                        if nunass[i] == 0:
                            conflict = True
                        elif nunass[i] == 1:
                            forced.append(i)
        return not conflict

    def undo_to(mark):
        while len(trail) > mark:
            v, b, _ = trail.pop()
            val[v] = 0
            for l, was_sat in ((v, b == 1), (-v, b == -1)):
                for i in occ.get(l, ()):
                    if was_sat:
                        nsat[i] -= 1
                        if nsat[i] == 0:
                            state["sat_count"] -= 1
                    else:
                        nunass[i] += 1
                        if nsat[i] == 0 and nunass[i] == 1:
                            forced.append(i)

    def propagate():
        while forced:
            i = forced.popleft()
            if nsat[i] != 0 or nunass[i] != 1:
                continue
            for l in cl[i]:
                v = abs(l)
                if val[v] == 0:
                    if not assign(v, 1 if l > 0 else -1, False):
                        forced.clear()
                        return False
                    if state["sat_count"] == m:
                        return {v2: (val[v2] == 1 if val[v2] != 0 else False)
                                for v2 in range(1, n + 1)}
                    break
        return True

    def backtrack():
        # Chronological: undo to the most recent True decision, flip it.
        # Returns False only when the whole tree is exhausted (UNSAT).
        while trail:
            mark = len(trail) - 1
            v, b, is_dec = trail[mark]
            undo_to(mark)
            if is_dec and b == 1:
                if assign(v, -1, True):
                    return True
                # Flip conflicts too: keep backtracking.
        return False

    while True:
        ok = propagate()
        if ok and state["sat_count"] == m:
            return {v: (val[v] == 1 if val[v] != 0 else False)
                    for v in range(1, n + 1)}
        if not ok:
            if not backtrack():
                return False
            continue
        score = {}
        any_unsat = False
        for i in range(m):
            if nsat[i] == 0:
                any_unsat = True
                for l in cl[i]:
                    v = abs(l)
                    if val[v] == 0:
                        s = score.get(v, (0, 0))
                        score[v] = (s[0] + (l > 0), s[1] + (l < 0))
        if not any_unsat:
            return {v: (val[v] == 1 if val[v] != 0 else False)
                    for v in range(1, n + 1)}
        if not score:
            if not backtrack():
                return False
            continue
        v = max(score, key=lambda x: score[x][0] * score[x][1]
                + score[x][0] + score[x][1])
        if not assign(v, 1, True):
            if not backtrack():
                return False
            continue


def label(clauses, n, cap_seconds):
    """Ground truth via fast fdpll; verifies every SAT model it returns."""
    if not math.isfinite(cap_seconds) or cap_seconds <= 0:
        raise ValueError("DPLL timeout must be finite and positive")
    signal.setitimer(signal.ITIMER_REAL, cap_seconds)
    try:
        model = fdpll(clauses, n)
    except _DpllTimeout:
        return None
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    if model is False:
        return False
    if not all(any((l > 0) == model[abs(l)] for l in c) for c in clauses):
        raise AssertionError("fdpll returned an invalid model")
    return True


# -----------------------------------------------------------------------------
# 2. Instance generation
# -----------------------------------------------------------------------------

def random_3sat(n, m, seed):
    """Uniform random 3-SAT, exactly three distinct variables per clause."""
    rng = random.Random(seed)
    clauses = []
    for _ in range(m):
        vs = rng.sample(range(1, n + 1), 3)
        clauses.append(set(v if rng.random() < 0.5 else -v for v in vs))
    return clauses


# -----------------------------------------------------------------------------
# 3. Relaxation run and feature extraction
# -----------------------------------------------------------------------------

def features_from_stats(stats, m):
    """Scalar + trajectory features of one relaxation run.

    min    : minimum violation energy reached (raw)
    norm   : min / m            (clauses-normalized, comparable across n)
    mean   : mean of restart-end residual energies
    final  : residual at the end of the last restart
    std    : restart-end residual dispersion
    drift  : (final - first) / length across restarts
    """
    h = stats["residual_energies"]
    return {
        "min": stats["min_residual"],
        "norm": stats["min_residual"] / m,
        "mean": sum(h) / len(h) if h else 0.0,
        "final": h[-1] if h else 0.0,
        "std": st.pstdev(h) if len(h) > 1 else 0.0,
        "drift": (h[-1] - h[0]) / len(h) if h else 0.0,
    }


def run_size(n, trials, restarts, steps, weighting, seed_base,
            dpll_cap=25.0):
    """One size point of the experiment.

    Returns dict with feature lists for missed-SAT and UNSAT classes,
    plus counts for solved SAT and DPLL-unlabeled instances.
    """
    m = int(n * RATIO)
    sat_feats, unsat_feats = [], []
    solved_sat, unlabeled = 0, 0

    for t in range(trials):
        seed = seed_base + t
        clauses = random_3sat(n, m, seed)

        truth = label(clauses, n, dpll_cap)
        if truth is None:
            unlabeled += 1
            continue

        verdict, _model, _energy, stats = SpectralRelaxationSolver(
            seed=seed,
            max_restarts=restarts,
            steps_per_restart=steps,
            weighting=weighting,
        ).solve(clauses, n)

        # Strongest invariant: no false SAT, ever.
        if verdict == "SAT" and not truth:
            raise AssertionError(
                f"FALSE SAT at n={n} seed={seed}: relaxation claimed a "
                f"satisfying model on a DPLL-verified UNSAT instance."
            )

        if truth and verdict == "SAT":
            solved_sat += 1  # residual trivially 0: excluded from classes
            continue

        f = features_from_stats(stats, m)
        (sat_feats if truth else unsat_feats).append(f)

    return {
        "n": n, "m": m,
        "sat": sat_feats, "unsat": unsat_feats,
        "solved_sat": solved_sat, "unlabeled": unlabeled,
    }


# -----------------------------------------------------------------------------
# 4. Separation analysis (AUC per feature)
# -----------------------------------------------------------------------------

FEATURE_KEYS = ["min", "norm", "mean", "final", "std", "drift"]


def analyze(result, verbose=False):
    """AUC + threshold accuracy per feature, plus class-size report."""
    sat, unsat = result["sat"], result["unsat"]
    out = {}
    for k in FEATURE_KEYS:
        s = [f[k] for f in sat]
        u = [f[k] for f in unsat]
        out[k] = _signature(s, u) if s and u else None
    if verbose and sat and unsat:
        for k in FEATURE_KEYS:
            if out[k]:
                s = [f[k] for f in sat]
                u = [f[k] for f in unsat]
                print(f"    {k:>6}: missedSAT mean {sum(s)/len(s):8.4f}  "
                      f"UNSAT mean {sum(u)/len(u):8.4f}  "
                      f"AUC {out[k]['auc']:.3f}  acc {out[k]['accuracy']:.3f}")
    return out


# -----------------------------------------------------------------------------
# 4b. Spectral (Fourier) trajectory features
#
# Previously reported at n=70 (120 instances): AUC ~0.50-0.53 for all of these.
# The SAT/UNSAT information was reported to be concentrated in the energy
# minimum, NOT in the shape or frequency content of the relaxation trajectory.
# Included for reproducibility of the reported negative result.
# WARNING: the default history has two restart endpoints, so Fourier
# bins alias. This does not establish absence of frequency information.
# -----------------------------------------------------------------------------

def dft_band_powers(h, kmax=8):
    """Legacy DFT feature: bins 1..kmax, including aliases if kmax >= N.

    Preserved for historical comparison, not a normalized power spectrum.
    Short histories (especially the default two restarts) cannot support
    eight distinct nonzero frequency bins.
    """
    N = len(h)
    mu = sum(h) / N
    x = [v - mu for v in h]
    out = []
    for k in range(1, kmax + 1):
        re = sum(x[t] * math.cos(2 * math.pi * k * t / N) for t in range(N))
        im = sum(x[t] * math.sin(2 * math.pi * k * t / N) for t in range(N))
        out.append((re * re + im * im) / N)
    tot = sum(v * v for v in x) + 1e-12
    return out, tot


def spectral_features(stats, m):
    h = stats["residual_energies"]
    N = len(h)
    P, tot = dft_band_powers(h)
    p = [v / tot for v in P]
    specent = -sum(q * math.log(q + 1e-12) for q in p)
    mu = sum(h) / N
    num = sum((h[t] - mu) * (h[t + 1] - mu) for t in range(N - 1))
    den = sum((v - mu) ** 2 for v in h) + 1e-12
    return {
        "norm": stats["min_residual"] / m,
        "lowfreq": P[0] + P[1],
        "specent": specent,
        "ac1": num / den,
        "levels": len(set(h)),
        "ttb": (h.index(min(h)) + 1) / N,
    }


SPECTRAL_KEYS = ["norm", "lowfreq", "specent", "ac1", "levels", "ttb"]


# -----------------------------------------------------------------------------
# 5. CLI modes
# -----------------------------------------------------------------------------

def mode_sweep(args):
    enable_dpll_timeout()
    budget = (str(args.steps) if args.steps_per_var is None
              else f"{args.steps_per_var}*n")
    print(f"ratio={RATIO}  budget={args.restarts}x({budget})  "
          f"weighting={args.weighting}  trials/size={args.trials}  "
          f"seed_base={args.seed}")
    hdr = (f"{'n':>4} {'m':>5} {'UNSAT':>6} {'missSAT':>8} {'slvSAT':>7} "
           f"{'unlab':>6} {'AUC_min':>8} {'AUC_norm':>9}")
    print(hdr)
    rows = []
    for n in args.sizes:
        t0 = time.time()
        steps = args.steps if args.steps_per_var is None else args.steps_per_var * n
        r = run_size(n, args.trials, args.restarts, steps,
                     args.weighting, args.seed, dpll_cap=args.dpll_cap)
        a = analyze(r)
        auc_min = a["min"]["auc"] if a["min"] else float("nan")
        auc_norm = a["norm"]["auc"] if a["norm"] else float("nan")
        rows.append((n, auc_norm))
        print(f"{n:>4} {r['m']:>5} {len(r['unsat']):>6} {len(r['sat']):>8} "
              f"{r['solved_sat']:>7} {r['unlabeled']:>6} "
              f"{auc_min:>8.3f} {auc_norm:>9.3f}  [{time.time()-t0:.0f}s]")
    rows = [(n, auc) for n, auc in rows if math.isfinite(auc)]
    if len({n for n, _ in rows}) >= 2:
        xs = [p[0] for p in rows]
        ys = [p[1] for p in rows]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        slope = (sum((x - mx) * (y - my) for x, y in rows)
                 / sum((x - mx) ** 2 for x in xs))
        print(f"\nAUC(norm) vs n slope: {slope:+.5f} "
              f"({'sharpening' if slope > 0 else 'washing out'}); "
              f"AUC is descriptive, not a complexity-theoretic result.")


def mode_spectral(args):
    """Frequency/dynamics features of the relaxation trajectory.

    Investigates the reported negative result: these features carry essentially no
    SAT/UNSAT signal (AUC ~0.50-0.53); the information sits in the
    energy minimum (see --features on mode `one`).
    """
    enable_dpll_timeout()
    m = int(args.n * RATIO)
    sat_f, unsat_f = [], []
    for t in range(args.trials):
        seed = args.seed + t
        clauses = random_3sat(args.n, m, seed)
        truth = label(clauses, args.n, args.dpll_cap)
        if truth is None:
            continue
        verdict, _model, _e, stats = SpectralRelaxationSolver(
            seed=seed, max_restarts=args.restarts,
            steps_per_restart=args.steps, weighting=args.weighting
        ).solve(clauses, args.n)
        if verdict == "SAT" and not truth:
            raise AssertionError(f"FALSE SAT seed={seed}")
        if truth and verdict == "SAT":
            continue
        f = spectral_features(stats, m)
        (sat_f if truth else unsat_f).append(f)
    print(f"n={args.n} UNSAT={len(unsat_f)} missedSAT={len(sat_f)}")
    if args.restarts < 17:
        print("NOTE: short restart history; legacy DFT bins are not independent.")
    for k in SPECTRAL_KEYS:
        if sat_f and unsat_f:
            s = [f[k] for f in sat_f]
            u = [f[k] for f in unsat_f]
            r = _signature(s, u)
            print(f"  {k:>8}: SATmean {sum(s)/len(s):8.4f} "
                  f"UNSATmean {sum(u)/len(u):8.4f} "
                  f"AUC {r['auc']:.3f} acc {r['accuracy']:.3f}")


def mode_one(args):
    enable_dpll_timeout()
    t0 = time.time()
    r = run_size(args.n, args.trials, args.restarts, args.steps,
                 args.weighting, args.seed, dpll_cap=args.dpll_cap)
    a = analyze(r, verbose=args.features)
    print(f"n={r['n']} m={r['m']} UNSAT={len(r['unsat'])} "
          f"missedSAT={len(r['sat'])} solvedSAT={r['solved_sat']} "
          f"unlabeled={r['unlabeled']} [{time.time()-t0:.0f}s]")
    for k in FEATURE_KEYS:
        if a[k]:
            print(f"  {k:>6}: AUC {a[k]['auc']:.3f}  "
                  f"threshold {a[k]['threshold']:.5g}  "
                  f"acc {a[k]['accuracy']:.3f}")
        else:
            print(f"  {k:>6}: (a class is empty)")


def main():
    p = argparse.ArgumentParser(
        description="Energy-signature scaling experiment for spectral SAT")
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp):
        sp.add_argument("--trials", type=int, default=100)
        sp.add_argument("--restarts", type=int, default=2)
        sp.add_argument("--steps", type=int, default=250)
        sp.add_argument("--weighting", action="store_true",
                        help="enable adaptive clause weighting")
        sp.add_argument("--seed", type=int, default=200001)
        sp.add_argument("--dpll-cap", type=float, default=25.0,
                        help="seconds allowed for ground-truth DPLL "
                             "per instance")

    sp = sub.add_parser("sweep", help="run several sizes, print AUC trend")
    sp.add_argument("--sizes", type=int, nargs="+", required=True)
    common(sp)
    sp.add_argument("--steps-per-var", type=int, default=None,
                    help="override fixed steps with this multiplier times n")
    sp.set_defaults(func=mode_sweep)

    sp = sub.add_parser("one", help="single size, detailed feature report")
    sp.add_argument("--n", type=int, required=True)
    sp.add_argument("--features", action="store_true",
                    help="print per-feature class means")
    common(sp)
    sp.set_defaults(func=mode_one)

    sp = sub.add_parser("spectral",
                        help="trajectory frequency features (negative result)")
    sp.add_argument("--n", type=int, required=True)
    common(sp)
    sp.set_defaults(func=mode_spectral)

    args = p.parse_args()
    if args.cmd == "sweep" and args.steps_per_var is not None and args.steps_per_var < 0:
        p.error("steps-per-var must be nonnegative")
    if args.trials < 1 or args.restarts < 1 or args.steps < 0:
        p.error("trials and restarts must be positive; steps must be nonnegative")
    if not math.isfinite(args.dpll_cap) or args.dpll_cap <= 0:
        p.error("DPLL timeout must be finite and positive")
    if any(n < 3 for n in (args.sizes if args.cmd == "sweep" else [args.n])):
        p.error("random 3-SAT requires n >= 3")
    args.func(args)


if __name__ == "__main__":
    main()
'''

# ===========================================================================
# sat-v2: Incremental energy and pure XOR
# ===========================================================================
MANIFEST['sat-v2'] = {'filename': 'jones_sat_v2.py', 'description': 'Incremental energy and pure XOR', 'dependencies': (), 'sha256': 'ea8715ecd490ba93eb68734833772fa3fbc4653201ac730c74c36a656b166cea', 'bytes': 5270}
SOURCES['sat-v2'] = r'''#!/usr/bin/env python3
"""Experimental SAT upgrade: incremental clause energy + exact pure XOR fragment.
Uses standard WalkSAT-style scoring and GF(2) elimination; no novelty claim.
Unsolved general CNF is UNKNOWN, never UNSAT. Original source is unchanged.
"""
import random


def verify(clauses, n, model):
    return all(type(model.get(v)) is bool for v in range(1,n+1)) and all(
        any(model[abs(l)] == (l>0) for l in c) for c in clauses)


def normalize(clauses,n):
    if type(n) is not int or n<0: raise ValueError('invalid n')
    out=[]
    for c in clauses:
        c=set(c)
        if any(type(l) is not int or not 1<=abs(l)<=n for l in c): raise ValueError('invalid literal')
        if not any(-l in c for l in c): out.append(tuple(sorted(c)))
    return out


def xor_rows(clauses):
    """Recognize only entire parity blocks; otherwise return None."""
    groups={}
    for c in clauses:
        if len(c)!=3: return None
        key=tuple(sorted(map(abs,c)))
        signs=sum(1<<i for i,v in enumerate(key) if -v in c)
        groups.setdefault(key,set()).add(signs)
    rows=[]
    for key,masks in sorted(groups.items()):
        even={i for i in range(8) if i.bit_count()%2==0}
        odd=set(range(8))-even
        mask=sum(1<<(v-1) for v in key)
        if masks==even: rows.append((mask,1))
        elif masks==odd: rows.append((mask,0))
        elif masks==set(range(8)): rows.extend(((mask,1),(mask,0)))
        else: return None
    return rows


def check_xor_certificate(clauses,n,indices):
    rows=xor_rows(normalize(clauses,n))
    if rows is None or not indices or len(set(indices))!=len(indices):return False
    a=b=0
    for i in indices:
        if type(i) is not int or not 0<=i<len(rows):return False
        x,y=rows[i];a^=x;b^=y
    return a==0 and b==1


def exact_xor(clauses,n):
    rows=xor_rows(clauses)
    if rows is None:return None
    piv={};ops=0
    for i,(a,b) in enumerate(rows):
        cert=1<<i
        while a:
            k=a.bit_length()-1
            if k not in piv:
                piv[k]=(a,b,cert);break
            x,y,z=piv[k];a^=x;b^=y;cert^=z;ops+=1
        if not a and b:
            ids=[j for j in range(len(rows)) if cert>>j&1]
            assert check_xor_certificate(clauses,n,ids)
            return 'UNSAT',None,None,dict(route='xor',steps=0,scored=0,row_xors=ops,certificate=ids)
    x=0
    for k,(a,b,_) in sorted(piv.items()):
        if ((a&x).bit_count()%2)^b:x|=1<<k
    model={v:bool(x>>(v-1)&1) for v in range(1,n+1)}
    assert verify(clauses,n,model)
    return 'SAT',model,0,dict(route='xor',steps=0,scored=0,row_xors=ops)


def solve(clauses,n,seed=0,restarts=4,steps=1000,noise=.35,mode='break',structural=True):
    """Each step flips one variable. Candidate inspections counted separately."""
    original=[tuple(c) for c in clauses]; cs=normalize(original,n)
    if any(not c for c in cs):return 'UNSAT',None,None,dict(route='empty',steps=0,scored=0,certificate='empty clause')
    if structural:
        result=exact_xor(cs,n)
        if result is not None:
            if result[0]=='SAT':assert verify(original,n,result[1])
            return result
    rng=random.Random(seed);m=len(cs);occ=[[] for _ in range(n+1)]
    for i,c in enumerate(cs):
        for l in c:occ[abs(l)].append((i,l>0))
    best=m+1;best_a=None;flips=scored=visits=0;hist=[]
    for r in range(restarts):
        a=[False]+[rng.random()<.5 for _ in range(n)]
        cnt=[sum(a[abs(l)]==(l>0) for l in c) for c in cs]
        bad=[i for i,c in enumerate(cnt) if c==0];pos={i:j for j,i in enumerate(bad)}
        weights=[1]*m;stale=0
        for t in range(steps+1):
            if len(bad)<best:best=len(bad);best_a=a[:];stale=0
            if not bad or t==steps:break
            stale+=1
            if mode=='weighted' and stale%100==0:
                for i in bad:weights[i]+=1
            c=cs[rng.choice(bad)];scores=[]
            for l in c:
                v=abs(l);br=make=0
                for i,sgn in occ[v]:
                    visits+=1
                    if a[v]==sgn and cnt[i]==1:br+=weights[i]
                    elif a[v]!=sgn and cnt[i]==0:make+=weights[i]
                scores.append((v,br,make));scored+=1
            zero=[v for v,br,ma in scores if not br]
            if zero:v=rng.choice(zero)
            elif rng.random()<noise:v=abs(rng.choice(c))
            else:
                vals=[(br if mode=='break' else br-ma) for _,br,ma in scores]
                mv=min(vals);v=rng.choice([row[0] for row,val in zip(scores,vals) if val==mv])
            for i,sgn in occ[v]:
                visits+=1;before=cnt[i];cnt[i]+= -1 if a[v]==sgn else 1
                if before==0:
                    j=pos.pop(i);last=bad.pop()
                    if j<len(bad):bad[j]=last;pos[last]=j
                elif cnt[i]==0:pos[i]=len(bad);bad.append(i)
            a[v]=not a[v];flips+=1
        hist.append(len(bad))
        if best==0:break
    model={v:best_a[v] for v in range(1,n+1)}
    assert sum(not any(model[abs(l)]==(l>0) for l in c) for c in original)==best
    if best==0:assert verify(original,n,model)
    return ('SAT' if best==0 else 'UNKNOWN'),model,best,dict(route='local',steps=flips,scored=scored,occurrence_visits=visits,residual_energies=hist)
'''

# ===========================================================================
# sat-v3: Mixed affine compression and 2-SAT
# ===========================================================================
MANIFEST['sat-v3'] = {'filename': 'jones_sat_v3.py', 'description': 'Mixed affine compression and 2-SAT', 'dependencies': ('sat-v2',), 'sha256': '42b0d6b38c4945688a9c05d4e3c1f1775fc0c11e1c2b60cd0385a9003eac8b09', 'bytes': 4880}
SOURCES['sat-v3'] = r'''#!/usr/bin/env python3
"""Jones Spectral SAT V3: exact affine residuals and 2-SAT + V2 fallback.
Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
Draft research implementation; classical GF(2) and SCC techniques.
"""
from collections import defaultdict
import jones_sat_v2 as v2


def two_sat(cs,n):
    """Kosaraju SCC, iterative. Returns exact model or contradictory SCC."""
    def node(l): return 2*(abs(l)-1)+(l<0)
    g=[[] for _ in range(2*n)]; rev=[[] for _ in g]
    for c in cs:
        a=node(c[0]); b=node(c[-1])
        for x,y in ((a^1,b),(b^1,a)):
            g[x].append(y);rev[y].append(x)
    seen=set(); order=[]
    for u in range(2*n):
        if u in seen: continue
        seen.add(u);stack=[(u,0)]
        while stack:
            x,i=stack[-1]
            if i==len(g[x]):order.append(x);stack.pop();continue
            y=g[x][i];stack[-1]=(x,i+1)
            if y not in seen:seen.add(y);stack.append((y,0))
    comp=[-1]*(2*n);k=0
    for u in reversed(order):
        if comp[u]>=0:continue
        stack=[u];comp[u]=k
        while stack:
            for y in rev[stack.pop()]:
                if comp[y]<0:comp[y]=k;stack.append(y)
        k+=1
    for i in range(n):
        a=2*i;b=a^1
        if comp[a]==comp[b]:
            def path(s,t):
                parent={s:None};stack=[s]
                while stack:
                    x=stack.pop()
                    if x==t:break
                    for y in g[x]:
                        if y not in parent:parent[y]=x;stack.append(y)
                out=[]
                while t is not None:out.append(t);t=parent[t]
                return out[::-1]
            return 'UNSAT',None,None,dict(route='2sat',steps=0,certificate=[path(a,b),path(b,a)])
    model={i+1:comp[2*i]>comp[2*i+1] for i in range(n)}
    return 'SAT',model,0,dict(route='2sat',steps=0)


def extract(cs):
    """Recognize complete parity blocks in mixed CNF, not just pure XOR."""
    groups=defaultdict(set); consumed=set();rows=[]
    for c in cs:
        if len(c)==1:
            rows.append((1<<(abs(c[0])-1),int(c[0]>0)));consumed.add(c)
        elif len(c) in (2,3):
            key=tuple(sorted(map(abs,c)))
            mask=sum(1<<i for i,v in enumerate(key) if -v in c)
            groups[key].add(mask)
    for key,masks in sorted(groups.items()):
        for parity in (0,1):
            forbidden={m for m in range(1<<len(key)) if m.bit_count()%2==parity}
            if forbidden<=masks:
                rows.append((sum(1<<(v-1) for v in key),1-parity))
                consumed.update(tuple(sorted(-v if m>>i&1 else v for i,v in enumerate(key))) for m in forbidden)
    return rows,[c for c in cs if c not in consumed]


def affine(cs,n,cap=12):
    rows,residual=extract(cs)
    if not rows:return None
    piv={};ops=0
    for i,(a,b) in enumerate(rows):
        cert=1<<i
        while a:
            k=a.bit_length()-1
            if k not in piv:piv[k]=(a,b,cert);break
            x,y,z=piv[k];a^=x;b^=y;cert^=z;ops+=1
        if not a and b:
            ids=[j for j in range(len(rows)) if cert>>j&1]
            return 'UNSAT',None,None,dict(route='affine_conflict',steps=0,row_xors=ops,certificate=ids)
    # Express every variable as a constant XOR a linear form in free variables.
    forms=[];const=[]
    for k in range(n):
        if k not in piv:forms.append(1<<k);const.append(0);continue
        a,b,_=piv[k];a^=1<<k;f=0
        while a:
            t=(a&-a).bit_length()-1;a^=1<<t;f^=forms[t];b^=const[t]
        forms.append(f);const.append(b)
    # Only free coordinates occurring in residual clauses can affect the decision.
    dep=0
    for c in residual:
        for l in c:dep|=forms[abs(l)-1]
    d=dep.bit_count()
    if d>cap:return None
    bits=[1<<k for k in range(n) if dep>>k&1]
    for i in range(1<<d):
        free=sum(b for j,b in enumerate(bits) if i>>j&1)
        if all(any(((forms[abs(l)-1]&free).bit_count()%2^const[abs(l)-1])==int(l>0) for l in c) for c in residual):
            model={k+1:bool((forms[k]&free).bit_count()%2^const[k]) for k in range(n)}
            return 'SAT',model,0,dict(route='affine_residual',steps=0,active_free=d,assignments=i+1,row_xors=ops)
    return 'UNSAT',None,None,dict(route='affine_residual',steps=0,active_free=d,assignments=1<<d,row_xors=ops)


def solve(clauses,n,seed=0,cap=12,**kwargs):
    if not 0<=cap<=16:raise ValueError('cap must be between 0 and 16')
    original=[tuple(c) for c in clauses];cs=v2.normalize(original,n)
    if any(not c for c in cs):return 'UNSAT',None,None,dict(route='empty',steps=0)
    if all(len(c)<=2 for c in cs):out=two_sat(cs,n)
    else:out=affine(cs,n,cap)
    if out is None:return v2.solve(original,n,seed,**kwargs)
    if out[0]=='SAT' and not v2.verify(original,n,out[1]):raise AssertionError('invalid model')
    return out
'''

# ===========================================================================
# sat-v31: Uncapped affine traversal
# ===========================================================================
MANIFEST['sat-v31'] = {'filename': 'jones_sat_v31_standalone.py', 'description': 'Uncapped affine traversal', 'dependencies': (), 'sha256': 'cd20884da3176bb35c6391657890c028842c8f39a616bf789d3350f848ac8166', 'bytes': 13635}
SOURCES['sat-v31'] = r'''#!/usr/bin/env python3
# Jones Spectral SAT V3.1 - Uncapped Traversal (standalone)
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Research lineage: Foundations of the Spectral Computer
# DOI: 10.17605/OSF.IO/4VPUF
# Zero Phi, Jones Omega, Geometry of Persistence, Agent GI.
# Uses classical GF(2), SCC, and WalkSAT-style methods.
# Python 3.10+, standard library only.
# Uncapped affine search can take exponential time; general fallback
# can return UNKNOWN. No universal polynomial-time claim.
import random


def verify(clauses, n, model):
    return all(type(model.get(v)) is bool for v in range(1,n+1)) and all(
        any(model[abs(l)] == (l>0) for l in c) for c in clauses)


def normalize(clauses,n):
    if type(n) is not int or n<0: raise ValueError('invalid n')
    out=[]
    for c in clauses:
        c=set(c)
        if any(type(l) is not int or not 1<=abs(l)<=n for l in c): raise ValueError('invalid literal')
        if not any(-l in c for l in c): out.append(tuple(sorted(c)))
    return out


def xor_rows(clauses):
    """Recognize only entire parity blocks; otherwise return None."""
    groups={}
    for c in clauses:
        if len(c)!=3: return None
        key=tuple(sorted(map(abs,c)))
        signs=sum(1<<i for i,v in enumerate(key) if -v in c)
        groups.setdefault(key,set()).add(signs)
    rows=[]
    for key,masks in sorted(groups.items()):
        even={i for i in range(8) if i.bit_count()%2==0}
        odd=set(range(8))-even
        mask=sum(1<<(v-1) for v in key)
        if masks==even: rows.append((mask,1))
        elif masks==odd: rows.append((mask,0))
        elif masks==set(range(8)): rows.extend(((mask,1),(mask,0)))
        else: return None
    return rows


def check_xor_certificate(clauses,n,indices):
    rows=xor_rows(normalize(clauses,n))
    if rows is None or not indices or len(set(indices))!=len(indices):return False
    a=b=0
    for i in indices:
        if type(i) is not int or not 0<=i<len(rows):return False
        x,y=rows[i];a^=x;b^=y
    return a==0 and b==1


def exact_xor(clauses,n):
    rows=xor_rows(clauses)
    if rows is None:return None
    piv={};ops=0
    for i,(a,b) in enumerate(rows):
        cert=1<<i
        while a:
            k=a.bit_length()-1
            if k not in piv:
                piv[k]=(a,b,cert);break
            x,y,z=piv[k];a^=x;b^=y;cert^=z;ops+=1
        if not a and b:
            ids=[j for j in range(len(rows)) if cert>>j&1]
            assert check_xor_certificate(clauses,n,ids)
            return 'UNSAT',None,None,dict(route='xor',steps=0,scored=0,row_xors=ops,certificate=ids)
    x=0
    for k,(a,b,_) in sorted(piv.items()):
        if ((a&x).bit_count()%2)^b:x|=1<<k
    model={v:bool(x>>(v-1)&1) for v in range(1,n+1)}
    assert verify(clauses,n,model)
    return 'SAT',model,0,dict(route='xor',steps=0,scored=0,row_xors=ops)


def solve_v2(clauses,n,seed=0,restarts=4,steps=1000,noise=.35,mode='break',structural=True):
    """Each step flips one variable. Candidate inspections counted separately."""
    original=[tuple(c) for c in clauses]; cs=normalize(original,n)
    if any(not c for c in cs):return 'UNSAT',None,None,dict(route='empty',steps=0,scored=0,certificate='empty clause')
    if structural:
        result=exact_xor(cs,n)
        if result is not None:
            if result[0]=='SAT':assert verify(original,n,result[1])
            return result
    rng=random.Random(seed);m=len(cs);occ=[[] for _ in range(n+1)]
    for i,c in enumerate(cs):
        for l in c:occ[abs(l)].append((i,l>0))
    best=m+1;best_a=None;flips=scored=visits=0;hist=[]
    for r in range(restarts):
        a=[False]+[rng.random()<.5 for _ in range(n)]
        cnt=[sum(a[abs(l)]==(l>0) for l in c) for c in cs]
        bad=[i for i,c in enumerate(cnt) if c==0];pos={i:j for j,i in enumerate(bad)}
        weights=[1]*m;stale=0
        for t in range(steps+1):
            if len(bad)<best:best=len(bad);best_a=a[:];stale=0
            if not bad or t==steps:break
            stale+=1
            if mode=='weighted' and stale%100==0:
                for i in bad:weights[i]+=1
            c=cs[rng.choice(bad)];scores=[]
            for l in c:
                v=abs(l);br=make=0
                for i,sgn in occ[v]:
                    visits+=1
                    if a[v]==sgn and cnt[i]==1:br+=weights[i]
                    elif a[v]!=sgn and cnt[i]==0:make+=weights[i]
                scores.append((v,br,make));scored+=1
            zero=[v for v,br,ma in scores if not br]
            if zero:v=rng.choice(zero)
            elif rng.random()<noise:v=abs(rng.choice(c))
            else:
                vals=[(br if mode=='break' else br-ma) for _,br,ma in scores]
                mv=min(vals);v=rng.choice([row[0] for row,val in zip(scores,vals) if val==mv])
            for i,sgn in occ[v]:
                visits+=1;before=cnt[i];cnt[i]+= -1 if a[v]==sgn else 1
                if before==0:
                    j=pos.pop(i);last=bad.pop()
                    if j<len(bad):bad[j]=last;pos[last]=j
                elif cnt[i]==0:pos[i]=len(bad);bad.append(i)
            a[v]=not a[v];flips+=1
        hist.append(len(bad))
        if best==0:break
    model={v:best_a[v] for v in range(1,n+1)}
    assert sum(not any(model[abs(l)]==(l>0) for l in c) for c in original)==best
    if best==0:assert verify(original,n,model)
    return ('SAT' if best==0 else 'UNKNOWN'),model,best,dict(route='local',steps=flips,scored=scored,occurrence_visits=visits,residual_energies=hist)

from collections import defaultdict


def two_sat(cs,n):
    """Kosaraju SCC, iterative. Returns exact model or contradictory SCC."""
    def node(l): return 2*(abs(l)-1)+(l<0)
    g=[[] for _ in range(2*n)]; rev=[[] for _ in g]
    for c in cs:
        a=node(c[0]); b=node(c[-1])
        for x,y in ((a^1,b),(b^1,a)):
            g[x].append(y);rev[y].append(x)
    seen=set(); order=[]
    for u in range(2*n):
        if u in seen: continue
        seen.add(u);stack=[(u,0)]
        while stack:
            x,i=stack[-1]
            if i==len(g[x]):order.append(x);stack.pop();continue
            y=g[x][i];stack[-1]=(x,i+1)
            if y not in seen:seen.add(y);stack.append((y,0))
    comp=[-1]*(2*n);k=0
    for u in reversed(order):
        if comp[u]>=0:continue
        stack=[u];comp[u]=k
        while stack:
            for y in rev[stack.pop()]:
                if comp[y]<0:comp[y]=k;stack.append(y)
        k+=1
    for i in range(n):
        a=2*i;b=a^1
        if comp[a]==comp[b]:
            def path(s,t):
                parent={s:None};stack=[s]
                while stack:
                    x=stack.pop()
                    if x==t:break
                    for y in g[x]:
                        if y not in parent:parent[y]=x;stack.append(y)
                out=[]
                while t is not None:out.append(t);t=parent[t]
                return out[::-1]
            return 'UNSAT',None,None,dict(route='2sat',steps=0,certificate=[path(a,b),path(b,a)])
    model={i+1:comp[2*i]>comp[2*i+1] for i in range(n)}
    return 'SAT',model,0,dict(route='2sat',steps=0)


def extract(cs):
    """Recognize complete parity blocks in mixed CNF, not just pure XOR."""
    groups=defaultdict(set); consumed=set();rows=[]
    for c in cs:
        if len(c)==1:
            rows.append((1<<(abs(c[0])-1),int(c[0]>0)));consumed.add(c)
        elif len(c) in (2,3):
            key=tuple(sorted(map(abs,c)))
            mask=sum(1<<i for i,v in enumerate(key) if -v in c)
            groups[key].add(mask)
    for key,masks in sorted(groups.items()):
        for parity in (0,1):
            forbidden={m for m in range(1<<len(key)) if m.bit_count()%2==parity}
            if forbidden<=masks:
                rows.append((sum(1<<(v-1) for v in key),1-parity))
                consumed.update(tuple(sorted(-v if m>>i&1 else v for i,v in enumerate(key))) for m in forbidden)
    return rows,[c for c in cs if c not in consumed]


def affine(cs,n,cap=None,max_nodes=None):
    rows,residual=extract(cs)
    if not rows:return None
    piv={};ops=0
    for i,(a,b) in enumerate(rows):
        cert=1<<i
        while a:
            k=a.bit_length()-1
            if k not in piv:piv[k]=(a,b,cert);break
            x,y,z=piv[k];a^=x;b^=y;cert^=z;ops+=1
        if not a and b:
            ids=[j for j in range(len(rows)) if cert>>j&1]
            return 'UNSAT',None,None,dict(route='affine_conflict',steps=0,row_xors=ops,certificate=ids)
    # Express every variable as a constant XOR a linear form in free variables.
    forms=[];const=[]
    for k in range(n):
        if k not in piv:forms.append(1<<k);const.append(0);continue
        a,b,_=piv[k];a^=1<<k;f=0
        while a:
            t=(a&-a).bit_length()-1;a^=1<<t;f^=forms[t];b^=const[t]
        forms.append(f);const.append(b)
    # Each residual literal is a parity predicate (mask, target).
    # Canonicalize constants and complementary predicates before splitting.
    transformed=[]
    for c in residual:
        lits=set(); satisfied=False
        for l in c:
            k=abs(l)-1; mask=forms[k]; target=int(l>0)^const[k]
            if not mask:
                if target==0:satisfied=True;break
                continue
            if (mask,target^1) in lits:satisfied=True;break
            lits.add((mask,target))
        if satisfied:continue
        if not lits:
            return 'UNSAT',None,None,dict(route='affine_residual',steps=0,active_free=0,nodes=0,row_xors=ops,reason='constant false clause')
        transformed.append(tuple(sorted(lits)))
    # Connected components of the free-coordinate hypergraph.
    parent={}
    def find(x):
        parent.setdefault(x,x)
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    def bits(mask):
        while mask:
            b=mask&-mask;mask^=b;yield b
    grouped=[]
    for c in transformed:
        mask=0
        for a,_ in c:mask|=a
        bs=list(bits(mask));root=find(bs[0])
        for b in bs[1:]:parent[find(b)]=root
        grouped.append((bs[0],c))
    components=defaultdict(list)
    for b,c in grouped:components[find(b)].append(c)
    d=len(parent)
    if cap is not None and d>cap:return None
    # Exact search: substitute one Boolean coordinate at a time. A clause
    # with no remaining literals contradicts the partial assignment.
    # No recursion limit, no fixed dimension cap, optional explicit node budget.
    nodes=0;free=0;dimensions=[]
    def search(clauses):
        nonlocal nodes
        stack=[(clauses,0)]
        while stack:
            if max_nodes is not None and nodes>=max_nodes:return 'UNKNOWN',0
            cur,x=stack.pop();nodes+=1
            if not cur:return 'SAT',x
            counts=defaultdict(int)
            forced=None
            for c in cur:
                if len(c)==1 and c[0][0].bit_count()==1:forced=c[0];break
                for mask,_ in c:
                    for b in bits(mask):counts[b]+=1
            if forced is not None:b,t=forced;choices=(t,)
            else:b=max(counts,key=lambda z:(counts[z],-z));choices=(1,0)
            for t in choices:
                nxt=[]; conflict=False
                for c in cur:
                    out=set();sat=False
                    for mask,w in c:
                        if mask&b:mask^=b;w^=t
                        if not mask:
                            if not w:sat=True;break
                            continue
                        if (mask,w^1) in out:sat=True;break
                        out.add((mask,w))
                    if sat:continue
                    if not out:conflict=True;break
                    nxt.append(tuple(sorted(out)))
                if not conflict:stack.append((nxt,x|(b if t else 0)))
        return 'UNSAT',0
    for component in components.values():
        mask=0
        for c in component:
            for a,_ in c:mask|=a
        dimensions.append(mask.bit_count())
    stats=dict(route='affine_components',steps=0,active_free=d,component_dimensions=dimensions,row_xors=ops)
    for component in components.values():
        verdict,x=search(component)
        if verdict!='SAT':
            return verdict,None,None,dict(stats,nodes=nodes)
        free|=x
    model={k+1:bool((forms[k]&free).bit_count()%2^const[k]) for k in range(n)}
    return 'SAT',model,0,dict(stats,nodes=nodes)


def solve(clauses,n,seed=0,cap=None,max_nodes=None,**kwargs):
    """Uncapped exact affine route by default; V2 fallback for unrecognized CNF.
    Optional cap retains legacy fallback behavior. Optional node budget yields
    UNKNOWN, never an UNSAT verdict on budget exhaustion.
    """
    if cap is not None and (type(cap) is not int or cap<0):raise ValueError('cap must be None or nonnegative integer')
    if max_nodes is not None and (type(max_nodes) is not int or max_nodes<0):raise ValueError('max_nodes must be None or nonnegative integer')
    original=[tuple(c) for c in clauses];cs=normalize(original,n)
    if any(not c for c in cs):return 'UNSAT',None,None,dict(route='empty',steps=0)
    if all(len(c)<=2 for c in cs):out=two_sat(cs,n)
    else:out=affine(cs,n,cap,max_nodes)
    if out is None:return solve_v2(original,n,seed,**kwargs)
    if out[0]=='SAT' and not verify(original,n,out[1]):raise AssertionError('invalid model')
    return out
'''

# ===========================================================================
# architecture-v1: Unified exact fallback and evidence ledger
# ===========================================================================
MANIFEST['architecture-v1'] = {'filename': 'cornfieldlabs_architecture.py', 'description': 'Unified exact fallback and evidence ledger', 'dependencies': (), 'sha256': 'bb9f1ff36da6297bf276f2768b8042e67be3d997d3d8961f1e89e9d80ccae3f7', 'bytes': 38490}
SOURCES['architecture-v1'] = r'''#!/usr/bin/env python3
# CornfieldLabs Computational Architecture 1.0
# Jones Spectral SAT V3.1 core + complete CNF fallback and verified evidence
# Run: python cornfieldlabs_architecture.py selftest
# Run: python cornfieldlabs_architecture.py solve problem.cnf --out result.json
# Run: python cornfieldlabs_architecture.py verify problem.cnf result.json
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Research lineage: Foundations of the Spectral Computer
# DOI: 10.17605/OSF.IO/4VPUF
# Zero Phi, Jones Omega Law, Geometry of Persistence, Traversal Singularity,
# Jones Spectral Order Cone, Spectral Device 1.0, Agent GI 11.0.
#
# ARCHITECTURE: Recognize -> Transform -> Compress -> Decompose ->
# Traverse -> Solve -> Verify -> Persist.
# Zero Phi: equivalence-preserving normalization and substitutions.
# Omega: exact elimination of dependent coordinates.
# Traversal: separate components and explore residual constraints.
# Spectral Computer: incremental violation-energy search.
# Order Cone: empirical hinge diagnostics (not a decision certificate).
# Persistence: replay-checked local JSON evidence ledger.
# Agent GI: scoped proof-checking discipline, not the full native kernel.
#
# Additional commands:
#   python cornfieldlabs_architecture.py benchmark --out benchmark.json
#   python cornfieldlabs_architecture.py solve problem.cnf --ledger history.json
# Python API: solve(clauses, n, max_nodes=None) -> verdict, model, energy, stats.
# Default exact completion is potentially exponential; use --max-nodes
# to limit exact node exploration. It does not bound all time or memory.
# Uses classical GF(2), SCC, and WalkSAT-style methods.
# Python 3.10+, standard library only.
# Exact affine and CNF search can take exponential time. Bounded search
# may return UNKNOWN. No universal polynomial-time claim.
# This file implements the current Boolean constraint architecture; it is
# not a replacement for every historical CornfieldLabs research program.
import random


def verify(clauses, n, model):
    return all(type(model.get(v)) is bool for v in range(1,n+1)) and all(
        any(model[abs(l)] == (l>0) for l in c) for c in clauses)


def normalize(clauses,n):
    if type(n) is not int or n<0: raise ValueError('invalid n')
    out=[]
    for c in clauses:
        c=set(c)
        if any(type(l) is not int or not 1<=abs(l)<=n for l in c): raise ValueError('invalid literal')
        if not any(-l in c for l in c): out.append(tuple(sorted(c)))
    return out


def xor_rows(clauses):
    """Recognize only entire parity blocks; otherwise return None."""
    groups={}
    for c in clauses:
        if len(c)!=3: return None
        key=tuple(sorted(map(abs,c)))
        signs=sum(1<<i for i,v in enumerate(key) if -v in c)
        groups.setdefault(key,set()).add(signs)
    rows=[]
    for key,masks in sorted(groups.items()):
        even={i for i in range(8) if i.bit_count()%2==0}
        odd=set(range(8))-even
        mask=sum(1<<(v-1) for v in key)
        if masks==even: rows.append((mask,1))
        elif masks==odd: rows.append((mask,0))
        elif masks==set(range(8)): rows.extend(((mask,1),(mask,0)))
        else: return None
    return rows


def check_xor_certificate(clauses,n,indices):
    rows=xor_rows(normalize(clauses,n))
    if rows is None or not indices or len(set(indices))!=len(indices):return False
    a=b=0
    for i in indices:
        if type(i) is not int or not 0<=i<len(rows):return False
        x,y=rows[i];a^=x;b^=y
    return a==0 and b==1


def exact_xor(clauses,n):
    rows=xor_rows(clauses)
    if rows is None:return None
    piv={};ops=0
    for i,(a,b) in enumerate(rows):
        cert=1<<i
        while a:
            k=a.bit_length()-1
            if k not in piv:
                piv[k]=(a,b,cert);break
            x,y,z=piv[k];a^=x;b^=y;cert^=z;ops+=1
        if not a and b:
            ids=[j for j in range(len(rows)) if cert>>j&1]
            assert check_xor_certificate(clauses,n,ids)
            return 'UNSAT',None,None,dict(route='xor',steps=0,scored=0,row_xors=ops,certificate=ids)
    x=0
    for k,(a,b,_) in sorted(piv.items()):
        if ((a&x).bit_count()%2)^b:x|=1<<k
    model={v:bool(x>>(v-1)&1) for v in range(1,n+1)}
    assert verify(clauses,n,model)
    return 'SAT',model,0,dict(route='xor',steps=0,scored=0,row_xors=ops)


def solve_v2(clauses,n,seed=0,restarts=4,steps=1000,noise=.35,mode='break',structural=True):
    """Each step flips one variable. Candidate inspections counted separately."""
    original=[tuple(c) for c in clauses]; cs=normalize(original,n)
    if any(not c for c in cs):return 'UNSAT',None,None,dict(route='empty',steps=0,scored=0,certificate='empty clause')
    if structural:
        result=exact_xor(cs,n)
        if result is not None:
            if result[0]=='SAT':assert verify(original,n,result[1])
            return result
    rng=random.Random(seed);m=len(cs);occ=[[] for _ in range(n+1)]
    for i,c in enumerate(cs):
        for l in c:occ[abs(l)].append((i,l>0))
    best=m+1;best_a=None;flips=scored=visits=0;hist=[]
    for r in range(restarts):
        a=[False]+[rng.random()<.5 for _ in range(n)]
        cnt=[sum(a[abs(l)]==(l>0) for l in c) for c in cs]
        bad=[i for i,c in enumerate(cnt) if c==0];pos={i:j for j,i in enumerate(bad)}
        weights=[1]*m;stale=0
        for t in range(steps+1):
            if len(bad)<best:best=len(bad);best_a=a[:];stale=0
            if not bad or t==steps:break
            stale+=1
            if mode=='weighted' and stale%100==0:
                for i in bad:weights[i]+=1
            c=cs[rng.choice(bad)];scores=[]
            for l in c:
                v=abs(l);br=make=0
                for i,sgn in occ[v]:
                    visits+=1
                    if a[v]==sgn and cnt[i]==1:br+=weights[i]
                    elif a[v]!=sgn and cnt[i]==0:make+=weights[i]
                scores.append((v,br,make));scored+=1
            zero=[v for v,br,ma in scores if not br]
            if zero:v=rng.choice(zero)
            elif rng.random()<noise:v=abs(rng.choice(c))
            else:
                vals=[(br if mode=='break' else br-ma) for _,br,ma in scores]
                mv=min(vals);v=rng.choice([row[0] for row,val in zip(scores,vals) if val==mv])
            for i,sgn in occ[v]:
                visits+=1;before=cnt[i];cnt[i]+= -1 if a[v]==sgn else 1
                if before==0:
                    j=pos.pop(i);last=bad.pop()
                    if j<len(bad):bad[j]=last;pos[last]=j
                elif cnt[i]==0:pos[i]=len(bad);bad.append(i)
            a[v]=not a[v];flips+=1
        hist.append(len(bad))
        if best==0:break
    model={v:best_a[v] for v in range(1,n+1)}
    assert sum(not any(model[abs(l)]==(l>0) for l in c) for c in original)==best
    if best==0:assert verify(original,n,model)
    return ('SAT' if best==0 else 'UNKNOWN'),model,best,dict(route='local',steps=flips,scored=scored,occurrence_visits=visits,residual_energies=hist)

from collections import defaultdict


def two_sat(cs,n):
    """Kosaraju SCC, iterative. Returns exact model or contradictory SCC."""
    def node(l): return 2*(abs(l)-1)+(l<0)
    g=[[] for _ in range(2*n)]; rev=[[] for _ in g]
    for c in cs:
        a=node(c[0]); b=node(c[-1])
        for x,y in ((a^1,b),(b^1,a)):
            g[x].append(y);rev[y].append(x)
    seen=set(); order=[]
    for u in range(2*n):
        if u in seen: continue
        seen.add(u);stack=[(u,0)]
        while stack:
            x,i=stack[-1]
            if i==len(g[x]):order.append(x);stack.pop();continue
            y=g[x][i];stack[-1]=(x,i+1)
            if y not in seen:seen.add(y);stack.append((y,0))
    comp=[-1]*(2*n);k=0
    for u in reversed(order):
        if comp[u]>=0:continue
        stack=[u];comp[u]=k
        while stack:
            for y in rev[stack.pop()]:
                if comp[y]<0:comp[y]=k;stack.append(y)
        k+=1
    for i in range(n):
        a=2*i;b=a^1
        if comp[a]==comp[b]:
            def path(s,t):
                parent={s:None};stack=[s]
                while stack:
                    x=stack.pop()
                    if x==t:break
                    for y in g[x]:
                        if y not in parent:parent[y]=x;stack.append(y)
                out=[]
                while t is not None:out.append(t);t=parent[t]
                return out[::-1]
            return 'UNSAT',None,None,dict(route='2sat',steps=0,certificate=[path(a,b),path(b,a)])
    model={i+1:comp[2*i]>comp[2*i+1] for i in range(n)}
    return 'SAT',model,0,dict(route='2sat',steps=0)


def extract(cs):
    """Recognize complete parity blocks in mixed CNF, not just pure XOR."""
    groups=defaultdict(set); consumed=set();rows=[]
    for c in cs:
        if len(c)==1:
            rows.append((1<<(abs(c[0])-1),int(c[0]>0)));consumed.add(c)
        elif len(c) in (2,3):
            key=tuple(sorted(map(abs,c)))
            mask=sum(1<<i for i,v in enumerate(key) if -v in c)
            groups[key].add(mask)
    for key,masks in sorted(groups.items()):
        for parity in (0,1):
            forbidden={m for m in range(1<<len(key)) if m.bit_count()%2==parity}
            if forbidden<=masks:
                rows.append((sum(1<<(v-1) for v in key),1-parity))
                consumed.update(tuple(sorted(-v if m>>i&1 else v for i,v in enumerate(key))) for m in forbidden)
    return rows,[c for c in cs if c not in consumed]


def affine(cs,n,cap=None,max_nodes=None):
    rows,residual=extract(cs)
    if not rows:return None
    piv={};ops=0
    for i,(a,b) in enumerate(rows):
        cert=1<<i
        while a:
            k=a.bit_length()-1
            if k not in piv:piv[k]=(a,b,cert);break
            x,y,z=piv[k];a^=x;b^=y;cert^=z;ops+=1
        if not a and b:
            ids=[j for j in range(len(rows)) if cert>>j&1]
            return 'UNSAT',None,None,dict(route='affine_conflict',steps=0,row_xors=ops,certificate=ids)
    # Express every variable as a constant XOR a linear form in free variables.
    forms=[];const=[]
    for k in range(n):
        if k not in piv:forms.append(1<<k);const.append(0);continue
        a,b,_=piv[k];a^=1<<k;f=0
        while a:
            t=(a&-a).bit_length()-1;a^=1<<t;f^=forms[t];b^=const[t]
        forms.append(f);const.append(b)
    # Each residual literal is a parity predicate (mask, target).
    # Canonicalize constants and complementary predicates before splitting.
    transformed=[]
    for c in residual:
        lits=set(); satisfied=False
        for l in c:
            k=abs(l)-1; mask=forms[k]; target=int(l>0)^const[k]
            if not mask:
                if target==0:satisfied=True;break
                continue
            if (mask,target^1) in lits:satisfied=True;break
            lits.add((mask,target))
        if satisfied:continue
        if not lits:
            return 'UNSAT',None,None,dict(route='affine_residual',steps=0,active_free=0,nodes=0,row_xors=ops,reason='constant false clause')
        transformed.append(tuple(sorted(lits)))
    # Connected components of the free-coordinate hypergraph.
    parent={}
    def find(x):
        parent.setdefault(x,x)
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    def bits(mask):
        while mask:
            b=mask&-mask;mask^=b;yield b
    grouped=[]
    for c in transformed:
        mask=0
        for a,_ in c:mask|=a
        bs=list(bits(mask));root=find(bs[0])
        for b in bs[1:]:parent[find(b)]=root
        grouped.append((bs[0],c))
    components=defaultdict(list)
    for b,c in grouped:components[find(b)].append(c)
    d=len(parent)
    if cap is not None and d>cap:return None
    # Exact search: substitute one Boolean coordinate at a time. A clause
    # with no remaining literals contradicts the partial assignment.
    # No recursion limit, no fixed dimension cap, optional explicit node budget.
    nodes=0;free=0;dimensions=[]
    def search(clauses):
        nonlocal nodes
        stack=[(clauses,0)]
        while stack:
            if max_nodes is not None and nodes>=max_nodes:return 'UNKNOWN',0
            cur,x=stack.pop();nodes+=1
            if not cur:return 'SAT',x
            counts=defaultdict(int)
            forced=None
            for c in cur:
                if len(c)==1 and c[0][0].bit_count()==1:forced=c[0];break
                for mask,_ in c:
                    for b in bits(mask):counts[b]+=1
            if forced is not None:b,t=forced;choices=(t,)
            else:b=max(counts,key=lambda z:(counts[z],-z));choices=(1,0)
            for t in choices:
                nxt=[]; conflict=False
                for c in cur:
                    out=set();sat=False
                    for mask,w in c:
                        if mask&b:mask^=b;w^=t
                        if not mask:
                            if not w:sat=True;break
                            continue
                        if (mask,w^1) in out:sat=True;break
                        out.add((mask,w))
                    if sat:continue
                    if not out:conflict=True;break
                    nxt.append(tuple(sorted(out)))
                if not conflict:stack.append((nxt,x|(b if t else 0)))
        return 'UNSAT',0
    for component in components.values():
        mask=0
        for c in component:
            for a,_ in c:mask|=a
        dimensions.append(mask.bit_count())
    stats=dict(route='affine_components',steps=0,active_free=d,component_dimensions=dimensions,row_xors=ops)
    for component in components.values():
        verdict,x=search(component)
        if verdict!='SAT':
            return verdict,None,None,dict(stats,nodes=nodes)
        free|=x
    model={k+1:bool((forms[k]&free).bit_count()%2^const[k]) for k in range(n)}
    return 'SAT',model,0,dict(stats,nodes=nodes)


def solve(clauses,n,seed=0,cap=None,max_nodes=None,**kwargs):
    """Uncapped exact affine route by default; V2 fallback for unrecognized CNF.
    Optional cap retains legacy fallback behavior. Optional node budget yields
    UNKNOWN, never an UNSAT verdict on budget exhaustion.
    """
    if cap is not None and (type(cap) is not int or cap<0):raise ValueError('cap must be None or nonnegative integer')
    if max_nodes is not None and (type(max_nodes) is not int or max_nodes<0):raise ValueError('max_nodes must be None or nonnegative integer')
    original=[tuple(c) for c in clauses];cs=normalize(original,n)
    if any(not c for c in cs):return 'UNSAT',None,None,dict(route='empty',steps=0)
    if all(len(c)<=2 for c in cs):out=two_sat(cs,n)
    else:out=affine(cs,n,cap,max_nodes)
    if out is None:return solve_v2(original,n,seed,**kwargs)
    if out[0]=='SAT' and not verify(original,n,out[1]):raise AssertionError('invalid model')
    return out


# =============================================================================
# CORNFIELDLABS COMPUTATIONAL ARCHITECTURE 1.0
# Unified Boolean constraint engine and evidence layer.
# The preceding V3.1 code is retained as the structural/spectral engine.
# The new general CNF search is exact but can be exponential.
# Agent GI-inspired verification discipline; not the full Agent GI 11 kernel.
# =============================================================================
import argparse
import hashlib
import itertools
import json
import os
import tempfile
import time
from collections import Counter
from pathlib import Path

VERSION = '1.0.0'
solve_v31 = solve


def normalize(clauses, n):
    """Validate before deduplication (including bool/int ambiguity)."""
    if type(n) is not int or n < 0:
        raise ValueError('n must be a nonnegative integer')
    out = []
    for clause in clauses:
        c = tuple(clause)
        if any(type(l) is not int or not 1 <= abs(l) <= n for l in c):
            raise ValueError('invalid literal')
        s = set(c)
        if not any(-l in s for l in s):
            out.append(tuple(sorted(s)))
    return out


def canonical(cs):
    return tuple(sorted(set(map(tuple, cs)), key=lambda c: (len(c), c)))


def spectral_profile(energies):
    """Exact empirical counting measure and hinge coordinates.
    Observations are NOT a histogram over the full assignment space.
    S(a) = sum_e count(e) max(e-a,0); no UNSAT inference is made.
    """
    values = list(energies)
    if any(type(e) is not int or e < 0 for e in values):
        raise ValueError('energies must be nonnegative integers')
    h = Counter(values)
    knots = sorted(set(h) | {0})
    return dict(samples=len(values), histogram=[[e, h[e]] for e in sorted(h)],
                hinge=[[a, sum(w * max(e-a, 0) for e, w in h.items())]
                       for a in knots])


def apply_literal(cs, lit):
    return canonical(tuple(x for x in c if x != -lit) for c in cs if lit not in c)


def propagate(cs, assigned=()):
    """Deterministic unit closure. Return residual, implied literals, conflict."""
    model = list(assigned)
    while cs:
        if not cs[0]:
            return cs, tuple(model), True
        if len(cs[0]) != 1:
            break
        lit = cs[0][0]
        model.append(lit)
        cs = apply_literal(cs, lit)
    return cs, tuple(model), False


def components(cs):
    """Independent clause components, with deterministic ordering."""
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for c in cs:
        if c:
            r = find(abs(c[0]))
            for lit in c[1:]:
                parent[find(abs(lit))] = r
    groups = defaultdict(list)
    for c in cs:
        if not c:
            return [canonical([()])]
        groups[find(abs(c[0]))].append(c)
    return [canonical(g) for _, g in sorted(groups.items())]


def exact_cnf(cs, n, max_nodes=None, hint=None):
    """Complete iterative DPLL on independent components.
    Certificate is a flat binary tree: ['conflict'] or ['split',v,left,right].
    Each edge assigns v=false (left) or v=true (right). Unit closure is replayed.
    Node limit is shared across components; it is NOT a wall-clock/memory bound.
    """
    nodes = 0
    model = {v: False for v in range(1, n+1)}
    groups = components(canonical(cs))
    for group in groups:
        tree = [None]
        stack = [(group, (), 0)]
        found = False
        while stack:
            if max_nodes is not None and nodes >= max_nodes:
                return 'UNKNOWN', None, None, dict(route='exact_cnf', nodes=nodes, components=len(groups))
            residual, path, idx = stack.pop()
            nodes += 1
            residual, path, conflict = propagate(residual, path)
            if conflict:
                tree[idx] = ['conflict']
                continue
            if not residual:
                model.update((abs(l), l > 0) for l in path)
                found = True
                break
            # Prefer a highly occurring variable in the shortest clauses.
            width = len(residual[0])
            freq = Counter(abs(l) for c in residual if len(c) == width for l in c)
            v = max(freq, key=lambda x: (freq[x], -x))
            left = len(tree)
            right = left + 1
            tree.extend([None, None])
            tree[idx] = ['split', v, left, right]
            branches = [(apply_literal(residual, -v), path+(-v,), left),
                        (apply_literal(residual, v), path+(v,), right)]
            # A heuristic assignment only changes traversal order.
            if hint is not None and not hint.get(v, False):
                branches.reverse()
            stack.extend(branches)
        if not found:
            cert = dict(kind='dpll_tree', clauses=[list(c) for c in group], tree=tree)
            return 'UNSAT', None, None, dict(route='exact_cnf', nodes=nodes,
                                            components=len(groups), proof=cert)
    if not verify(cs, n, model):
        raise AssertionError('exact search returned invalid model')
    return 'SAT', model, 0, dict(route='exact_cnf', nodes=nodes, components=len(groups))


def check_dpll_tree(cs, n, proof):
    """Replay the certificate without calling the search routine."""
    try:
        if proof.get('kind') != 'dpll_tree':
            return False
        subset = canonical(normalize(proof['clauses'], n))
        if not set(subset) <= set(canonical(cs)):
            return False
        tree = proof['tree']
        if not isinstance(tree, list) or not tree:
            return False
        todo = [(0, subset)]
        seen = set()
        while todo:
            i, residual = todo.pop()
            if type(i) is not int or i < 0 or i >= len(tree) or i in seen:
                return False
            seen.add(i)
            residual, _, conflict = propagate(residual)
            row = tree[i]
            if row == ['conflict']:
                if not conflict:
                    return False
                continue
            if conflict or not residual or not isinstance(row, list) or len(row) != 4 or row[0] != 'split':
                return False
            _, v, left, right = row
            if type(v) is not int or not 1 <= v <= n or not any(v in c or -v in c for c in residual):
                return False
            todo.extend([(left, apply_literal(residual, -v)),
                         (right, apply_literal(residual, v))])
        return len(seen) == len(tree)
    except (KeyError, TypeError, ValueError, IndexError, AttributeError):
        return False


def verify_unsat(clauses, n, proof):
    """Independent certificate replay for supported proof formats.
    Trusted primitives: CNF normalization, parity extraction and unit closure.
    """
    try:
        cs = normalize(clauses, n)
        kind = proof.get('kind')
        if kind == 'empty':
            return any(not c for c in cs)
        if kind == 'dpll_tree':
            return check_dpll_tree(cs, n, proof)
        if kind == 'affine_conflict':
            rows, _ = extract(cs)
            ids = proof['indices']
            if not ids or len(set(ids)) != len(ids):
                return False
            a = b = 0
            for i in ids:
                if type(i) is not int or not 0 <= i < len(rows):
                    return False
                x, y = rows[i]
                a ^= x
                b ^= y
            return (a, b) == (0, 1)
        if kind == '2sat':
            if any(not c or len(c) > 2 for c in cs):
                return False
            def node(l):
                return 2*(abs(l)-1) + (l < 0)
            edges = set()
            for c in cs:
                a, b = node(c[0]), node(c[-1])
                edges.update(((a^1, b), (b^1, a)))
            p, q = proof['paths']
            if not p or not q:
                return False
            if any(type(x) is not int or not 0 <= x < 2*n for x in p+q):
                return False
            return (p[0]^1 == p[-1] and q[0] == p[-1] and q[-1] == p[0]
                    and all(e in edges for path in (p,q) for e in zip(path,path[1:])))
        return False
    except (KeyError, TypeError, ValueError, IndexError, AttributeError):
        return False


def solve(clauses, n, seed=0, cap=None, max_nodes=None, restarts=4,
          steps=1000, noise=.35, mode='break', complete=True):
    """Recognize -> compress -> traverse -> verify.
    Return (verdict, model, energy, stats), compatible with V3.1.
    complete=True enables exact general CNF fallback (potentially exponential).
    UNSAT is emitted only after certificate replay. A heuristic miss is UNKNOWN.
    max_nodes limits visited exact search nodes, not all preprocessing/checking.
    """
    if type(restarts) is not int or restarts <= 0 or type(steps) is not int or steps < 0:
        raise ValueError('invalid local search budget')
    if not 0 <= noise <= 1 or mode not in ('break','net','weighted'):
        raise ValueError('invalid local search configuration')
    if max_nodes is not None and (type(max_nodes) is not int or max_nodes < 0):
        raise ValueError('max_nodes must be None or nonnegative integer')
    if cap is not None and (type(cap) is not int or cap < 0):
        raise ValueError('cap must be None or nonnegative integer')
    original = [tuple(c) for c in clauses]
    cs = normalize(original, n)
    start = time.perf_counter()
    verdict, model, energy, stats = solve_v31(original, n, seed, cap, max_nodes,
                                               restarts=restarts, steps=steps, noise=noise, mode=mode)
    stats = dict(stats)
    first = dict(stats)
    proof = None
    if verdict == 'UNSAT':
        route = stats.get('route')
        if route == 'empty':
            proof = dict(kind='empty')
        elif route == '2sat':
            proof = dict(kind='2sat', paths=stats['certificate'])
        elif route == 'affine_conflict':
            proof = dict(kind='affine_conflict', indices=stats['certificate'])
        # Other affine UNSAT results need a separate replayable proof.
        if proof is None:
            verdict = 'UNKNOWN'
        elif not verify_unsat(original, n, proof):
            raise AssertionError('structural certificate failed')
    if verdict == 'UNKNOWN' and complete:
        spent = stats.get('nodes', 0)
        remaining = None if max_nodes is None else max(0, max_nodes-spent)
        previous_model, previous_energy = model, energy
        verdict, model, energy, stats = exact_cnf(cs, n, remaining, previous_model)
        stats['prior_stage'] = first
        stats['exact_nodes_total'] = spent + stats['nodes']
        proof = stats.get('proof')
        if verdict == 'UNKNOWN':
            model, energy = previous_model, previous_energy
    if verdict == 'SAT':
        if not verify(original, n, model):
            raise AssertionError('SAT witness failed original-formula check')
        stats['verified'] = True
    elif verdict == 'UNSAT':
        if not verify_unsat(original, n, proof):
            raise AssertionError('UNSAT proof failed independent replay')
        stats.update(verified=True, proof=proof)
    else:
        stats['verified'] = False
    history = first.get('residual_energies', [])
    stats['spectral_profile'] = spectral_profile(history)
    stats['elapsed_s'] = time.perf_counter()-start
    return verdict, model, energy, stats


def result_record(result):
    verdict, model, energy, stats = result
    return dict(version=VERSION, verdict=verdict, model=model, energy=energy, stats=stats)


def verify_record(clauses, n, record):
    """Replay portable JSON evidence, including integer-key restoration."""
    try:
        if record['verdict'] == 'SAT':
            m = record['model']
            if not isinstance(m, dict):
                return False
            model = {int(k): v for k,v in m.items()}
            return len(model) == len(m) == n and verify(clauses, n, model)
        if record['verdict'] == 'UNSAT':
            return verify_unsat(clauses, n, record['stats']['proof'])
        return False
    except (KeyError, TypeError, ValueError, AttributeError):
        return False


def json_bytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(',',':'), allow_nan=False).encode('utf-8')


def digest(obj):
    return hashlib.sha256(json_bytes(obj)).hexdigest()


def problem_id(clauses, n):
    return digest(dict(n=n, clauses=canonical(normalize(clauses,n))))


class EvidenceLedger:
    """Atomic local JSON persistence. Hash chain detects accidental changes.
    Not a signature, trusted timestamp, concurrent database, or proof by itself.
    Only a reverified result may be reused. UNKNOWN is not cached as a decision.
    """
    def __init__(self, path):
        self.path = Path(path)
        self.entries = json.loads(self.path.read_text()) if self.path.exists() else []
        prev = '0'*64
        for entry in self.entries:
            body = dict(previous=entry['previous'], problem=entry['problem'], record=entry['record'])
            if entry['previous'] != prev or digest(body) != entry['hash']:
                raise ValueError('ledger integrity check failed')
            prev = entry['hash']

    def find(self, clauses, n):
        cs = [tuple(c) for c in clauses]
        pid = problem_id(cs,n)
        for entry in reversed(self.entries):
            if entry['problem'] == pid and verify_record(cs,n,entry['record']):
                return entry['record']
        return None

    def append(self, clauses, n, result):
        record = json.loads(json_bytes(result_record(result)))
        pid = problem_id(clauses,n)
        if record['verdict'] != 'UNKNOWN' and not verify_record(clauses,n,record):
            raise ValueError('refusing unverified decision')
        body = dict(previous=self.entries[-1]['hash'] if self.entries else '0'*64,
                    problem=pid, record=record)
        entry = dict(body, hash=digest(body))
        new = self.entries + [entry]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix='.jones-', dir=self.path.parent)
        try:
            with os.fdopen(fd,'wb') as f:
                f.write(json_bytes(new)); f.flush(); os.fsync(f.fileno())
            os.replace(tmp,self.path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
        self.entries = new
        return entry['hash']


def read_dimacs(path):
    """Read standard DIMACS CNF including clauses spanning multiple lines."""
    n = m = None
    clauses, current = [], []
    for line in Path(path).read_text().splitlines():
        s = line.strip()
        if not s or s.startswith('c'):
            continue
        if s.startswith('p'):
            parts = s.split()
            if n is not None or len(parts) != 4 or parts[:2] != ['p','cnf']:
                raise ValueError('invalid DIMACS header')
            n,m = map(int,parts[2:])
            if n < 0 or m < 0:
                raise ValueError('negative DIMACS size')
            continue
        if n is None:
            raise ValueError('missing DIMACS header')
        for token in s.split():
            l = int(token)
            if l == 0:
                clauses.append(tuple(current)); current = []
            else:
                current.append(l)
    if n is None or current or len(clauses) != m:
        raise ValueError('incomplete or inconsistent DIMACS')
    normalize(clauses,n)
    return n,clauses


def selftest():
    """Deterministic synthetic small CNF tests with exhaustive ground truth."""
    rng = random.Random(20261201)
    counts = Counter()
    start = time.perf_counter()
    for n in range(0,9):
        for j in range(120):
            cs = []
            for _ in range(rng.randrange(22)):
                vs = rng.sample(range(1,n+1),rng.randrange(min(n,4)+1) if j%7==0 else rng.randrange(1,min(n,4)+1) if n else 0)
                cs.append(tuple(v if rng.randrange(2) else -v for v in vs))
            truth = any(verify(cs,n,dict(enumerate(a,1))) for a in itertools.product((False,True),repeat=n))
            out = solve(cs,n,seed=j,restarts=1,steps=5)
            if out[0] != ('SAT' if truth else 'UNSAT') or not verify_record(cs,n,result_record(out)):
                raise AssertionError((n,cs,out))
            counts[out[0]] += 1
            counts[out[3]['route']] += 1
    # An unsatisfiable 3-CNF without unit or complete parity blocks at root.
    # The first four clauses force x1, the last four force not-x1.
    # No pure XOR or 2-SAT route applies to this input.
    hard = [(1,2,3),(1,2,-3),(1,-2,3),(1,-2,-3),
            (-1,4,5),(-1,4,-5),(-1,-4,5),(-1,-4,-5)]
    out = solve(hard,5,restarts=1,steps=0)
    if out[0] != 'UNSAT' or not verify_record(hard,5,result_record(out)):
        raise AssertionError('general proof test failed')
    import copy
    damaged = copy.deepcopy(result_record(out))
    damaged['stats']['proof']['tree'][0] = ['conflict']
    if verify_record(hard,5,damaged):
        raise AssertionError('bad proof accepted')
    if solve(hard,5,restarts=1,steps=0,max_nodes=0)[0] != 'UNKNOWN':
        raise AssertionError('budget failure promoted to decision')
    with tempfile.TemporaryDirectory() as d:
        path = Path(d)/'ledger.json'
        ledger = EvidenceLedger(path)
        ledger.append(hard,5,out)
        if EvidenceLedger(path).find(hard,5)['verdict'] != 'UNSAT':
            raise AssertionError('ledger replay failed')
        bad = json.loads(path.read_text());bad[0]['hash'] = '0'*64;path.write_text(json.dumps(bad))
        try:
            EvidenceLedger(path)
        except ValueError:
            pass
        else:
            raise AssertionError('corrupt ledger accepted')
        dimacs = Path(d)/'test.cnf';dimacs.write_text('c test\np cnf 2 2\n1\n-2 0\n2 0\n')
        if read_dimacs(dimacs) != (2,[(1,-2),(2,)]):
            raise AssertionError('DIMACS parse failed')
    return dict(version=VERSION, exhaustive_cases=1080, counts=dict(counts),
                proof_mutation='PASS', budget='PASS', ledger='PASS', dimacs='PASS',
                seconds=time.perf_counter()-start)



def benchmark():
    """Fresh, deterministic synthetic workload. Compare to embedded V3.1.
    Labels for structured cases follow by construction. Random cases have
    no separately precomputed labels; every new decision is replay-verified.
    Timings include verification, are local, and are not industrial benchmarks.
    """
    rng = random.Random(20261202)
    rows = []
    def run(family, n, cs, expected=None):
        rng.shuffle(cs)
        seed = rng.randrange(1 << 31)
        start = time.perf_counter()
        old = solve_v31(cs,n,seed,max_nodes=3000,restarts=2,steps=250)
        old_s = time.perf_counter()-start
        start = time.perf_counter()
        new = solve(cs,n,seed,max_nodes=3000,restarts=2,steps=250)
        new_s = time.perf_counter()-start
        for out in (old,new):
            if out[0] == 'SAT' and not verify(cs,n,out[1]):
                raise AssertionError('bad SAT witness')
            if expected and out[0] not in (expected,'UNKNOWN'):
                raise AssertionError('wrong constructed label')
        if new[0] != 'UNKNOWN' and not verify_record(cs,n,result_record(new)):
            raise AssertionError('new verdict not verified')
        if old[0] != 'UNKNOWN' and new[0] != 'UNKNOWN' and old[0] != new[0]:
            raise AssertionError('solvers disagree')
        rows.append(dict(family=family,n=n,clauses=len(cs),seed=seed,expected=expected,
                         v31=old[0],architecture=new[0],v31_s=old_s,architecture_s=new_s,
                         verified=new[3]['verified'],route=new[3]['route'],
                         exact_nodes=new[3].get('exact_nodes_total',new[3].get('nodes',0))))
    # Independent structured components: 24 instances, half contradictory.
    for groups in (8,16,32,64):
        for trial in range(6):
            n=3*groups+1;cs=[(n,)]
            for i in range(groups):
                a,b,c=3*i+1,3*i+2,3*i+3
                cs.extend([(a,b,c),(-a,-b,c),(a,-b,-c)])
            if trial>=3:
                a,b,c=3*groups-2,3*groups-1,3*groups
                cs.extend([(a,b),(a,-b),(-a,c),(-a,-c)])
            run('independent',n,cs,'UNSAT' if trial>=3 else 'SAT')
    # General random 3-SAT near the transition: no planted structure.
    for n in (25,40,60):
        for _ in range(12):
            cs=[tuple(v if rng.randrange(2) else -v for v in rng.sample(range(1,n+1),3))
                for _ in range(round(4.26*n))]
            run('random3_'+str(n),n,cs)
    summaries={}
    for family in sorted(set(r['family'] for r in rows)):
        g=[r for r in rows if r['family']==family]
        summaries[family]=dict(cases=len(g),v31_decisions=sum(r['v31']!='UNKNOWN' for r in g),
            architecture_decisions=sum(r['verified'] for r in g),
            v31_s=sum(r['v31_s'] for r in g),architecture_s=sum(r['architecture_s'] for r in g))
    return dict(version=VERSION,seed=20261202,exact_node_budget=3000,
                local_flip_budget=500,summary=summaries,rows=rows)


def main():
    p = argparse.ArgumentParser(description='CornfieldLabs Computational Architecture '+VERSION)
    sub = p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('selftest',help='run exhaustive small-instance checks')
    b = sub.add_parser('benchmark',help='compare V3.1 and the unified architecture')
    b.add_argument('--out')
    s = sub.add_parser('solve',help='solve a DIMACS CNF file')
    s.add_argument('cnf');s.add_argument('--seed',type=int,default=0)
    s.add_argument('--restarts',type=int,default=4);s.add_argument('--steps',type=int,default=1000)
    s.add_argument('--max-nodes',type=int);s.add_argument('--heuristic-only',action='store_true',
        help='disable the general exact fallback; structural exact routes remain enabled')
    s.add_argument('--ledger');s.add_argument('--out')
    v = sub.add_parser('verify',help='replay a previously saved decision')
    v.add_argument('cnf');v.add_argument('result')
    args = p.parse_args()
    if args.cmd == 'selftest':
        print(json.dumps(selftest(),indent=2));return
    if args.cmd == 'benchmark':
        data=benchmark();output=json.dumps(data,indent=2)
        if args.out: Path(args.out).write_text(output+'\n')
        print(output);return
    n,cs = read_dimacs(args.cnf)
    if args.cmd == 'verify':
        ok = verify_record(cs,n,json.loads(Path(args.result).read_text()))
        print(json.dumps(dict(verified=ok)));raise SystemExit(0 if ok else 1)
    ledger = EvidenceLedger(args.ledger) if args.ledger else None
    record = ledger.find(cs,n) if ledger else None
    if record is None:
        result = solve(cs,n,seed=args.seed,restarts=args.restarts,steps=args.steps,
                       max_nodes=args.max_nodes,complete=not args.heuristic_only)
        record = result_record(result)
        if ledger:
            ledger.append(cs,n,result)
    output = json.dumps(record,indent=2)
    if args.out:
        Path(args.out).write_text(output+'\n')
    print(output)


if __name__ == '__main__':
    main()
'''

# ===========================================================================
# architecture-v2: Adaptive proof DAG and persistent memory
# ===========================================================================
MANIFEST['architecture-v2'] = {'filename': 'cornfieldlabs_architecture_v2.py', 'description': 'Adaptive proof DAG and persistent memory', 'dependencies': (), 'sha256': '8d1a828d652f6c88ed7c51e85ad9f2aa274fceacb80ddde061ae0167b1af0355', 'bytes': 63069}
SOURCES['architecture-v2'] = r'''#!/usr/bin/env python3
# CornfieldLabs Computational Architecture 2.0 (includes original V1 core)
# Retains the owner's original V1 and V3.1 core; new V2 code follows it.
# V2: dynamic residual proof DAG, recursive Omega reduction, unit probes,
# exact-one blocks, Horn routing, incremental closure, hinge branch pressure,
# canonical residual reuse, graph coloring, optional native GI cross-check.
# No third-party solver source is included or required. Algorithms such as
# Gaussian elimination, Horn closure, SCC, DPLL, unit propagation, failed
# literals, and subsumption are established mathematics. No claim of global
# priority, complete CDCL, LRAT export, or universal polynomial time.
# Default V2 affine prestage selects a small residual route; the final DAG
# is uncapped unless max_nodes is supplied. Resource accounting is scoped.
# Core standalone; gi-check requires the owner's separate native GI file.
# Run: python cornfieldlabs_architecture_v2.py selftest
# Run: python cornfieldlabs_architecture_v2.py solve problem.cnf --out result.json
# Run: python cornfieldlabs_architecture_v2.py verify problem.cnf result.json
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Research lineage: Foundations of the Spectral Computer
# DOI: 10.17605/OSF.IO/4VPUF
# Zero Phi, Jones Omega Law, Geometry of Persistence, Traversal Singularity,
# Jones Spectral Order Cone, Spectral Device 1.0, Agent GI 11.0.
#
# ARCHITECTURE: Recognize -> Transform -> Compress -> Decompose ->
# Traverse -> Solve -> Verify -> Persist.
# Zero Phi: equivalence-preserving normalization and substitutions.
# Omega: exact elimination of dependent coordinates.
# Traversal: separate components and explore residual constraints.
# Spectral Computer: incremental violation-energy search.
# Order Cone: empirical hinge diagnostics (not a decision certificate).
# Persistence: replay-checked local JSON evidence ledger.
# Agent GI: scoped proof-checking discipline, not the full native kernel.
#
# Additional commands:
#   python cornfieldlabs_architecture_v2.py benchmark --out benchmark.json
#   python cornfieldlabs_architecture_v2.py solve problem.cnf --ledger history.json
# Python API: solve(clauses, n, max_nodes=None) -> verdict, model, energy, stats.
# Default exact completion is potentially exponential; use --max-nodes
# to limit exact node exploration. It does not bound all time or memory.
# Uses classical GF(2), SCC, and WalkSAT-style methods.
# Python 3.10+, standard library only.
# Exact affine and CNF search can take exponential time. Bounded search
# may return UNKNOWN. No universal polynomial-time claim.
# This file implements the current Boolean constraint architecture; it is
# not a replacement for every historical CornfieldLabs research program.
import random


def verify(clauses, n, model):
    return all(type(model.get(v)) is bool for v in range(1,n+1)) and all(
        any(model[abs(l)] == (l>0) for l in c) for c in clauses)


def normalize(clauses,n):
    if type(n) is not int or n<0: raise ValueError('invalid n')
    out=[]
    for c in clauses:
        c=set(c)
        if any(type(l) is not int or not 1<=abs(l)<=n for l in c): raise ValueError('invalid literal')
        if not any(-l in c for l in c): out.append(tuple(sorted(c)))
    return out


def xor_rows(clauses):
    """Recognize only entire parity blocks; otherwise return None."""
    groups={}
    for c in clauses:
        if len(c)!=3: return None
        key=tuple(sorted(map(abs,c)))
        signs=sum(1<<i for i,v in enumerate(key) if -v in c)
        groups.setdefault(key,set()).add(signs)
    rows=[]
    for key,masks in sorted(groups.items()):
        even={i for i in range(8) if i.bit_count()%2==0}
        odd=set(range(8))-even
        mask=sum(1<<(v-1) for v in key)
        if masks==even: rows.append((mask,1))
        elif masks==odd: rows.append((mask,0))
        elif masks==set(range(8)): rows.extend(((mask,1),(mask,0)))
        else: return None
    return rows


def check_xor_certificate(clauses,n,indices):
    rows=xor_rows(normalize(clauses,n))
    if rows is None or not indices or len(set(indices))!=len(indices):return False
    a=b=0
    for i in indices:
        if type(i) is not int or not 0<=i<len(rows):return False
        x,y=rows[i];a^=x;b^=y
    return a==0 and b==1


def exact_xor(clauses,n):
    rows=xor_rows(clauses)
    if rows is None:return None
    piv={};ops=0
    for i,(a,b) in enumerate(rows):
        cert=1<<i
        while a:
            k=a.bit_length()-1
            if k not in piv:
                piv[k]=(a,b,cert);break
            x,y,z=piv[k];a^=x;b^=y;cert^=z;ops+=1
        if not a and b:
            ids=[j for j in range(len(rows)) if cert>>j&1]
            assert check_xor_certificate(clauses,n,ids)
            return 'UNSAT',None,None,dict(route='xor',steps=0,scored=0,row_xors=ops,certificate=ids)
    x=0
    for k,(a,b,_) in sorted(piv.items()):
        if ((a&x).bit_count()%2)^b:x|=1<<k
    model={v:bool(x>>(v-1)&1) for v in range(1,n+1)}
    assert verify(clauses,n,model)
    return 'SAT',model,0,dict(route='xor',steps=0,scored=0,row_xors=ops)


def solve_v2(clauses,n,seed=0,restarts=4,steps=1000,noise=.35,mode='break',structural=True):
    """Each step flips one variable. Candidate inspections counted separately."""
    original=[tuple(c) for c in clauses]; cs=normalize(original,n)
    if any(not c for c in cs):return 'UNSAT',None,None,dict(route='empty',steps=0,scored=0,certificate='empty clause')
    if structural:
        result=exact_xor(cs,n)
        if result is not None:
            if result[0]=='SAT':assert verify(original,n,result[1])
            return result
    rng=random.Random(seed);m=len(cs);occ=[[] for _ in range(n+1)]
    for i,c in enumerate(cs):
        for l in c:occ[abs(l)].append((i,l>0))
    best=m+1;best_a=None;flips=scored=visits=0;hist=[]
    for r in range(restarts):
        a=[False]+[rng.random()<.5 for _ in range(n)]
        cnt=[sum(a[abs(l)]==(l>0) for l in c) for c in cs]
        bad=[i for i,c in enumerate(cnt) if c==0];pos={i:j for j,i in enumerate(bad)}
        weights=[1]*m;stale=0
        for t in range(steps+1):
            if len(bad)<best:best=len(bad);best_a=a[:];stale=0
            if not bad or t==steps:break
            stale+=1
            if mode=='weighted' and stale%100==0:
                for i in bad:weights[i]+=1
            c=cs[rng.choice(bad)];scores=[]
            for l in c:
                v=abs(l);br=make=0
                for i,sgn in occ[v]:
                    visits+=1
                    if a[v]==sgn and cnt[i]==1:br+=weights[i]
                    elif a[v]!=sgn and cnt[i]==0:make+=weights[i]
                scores.append((v,br,make));scored+=1
            zero=[v for v,br,ma in scores if not br]
            if zero:v=rng.choice(zero)
            elif rng.random()<noise:v=abs(rng.choice(c))
            else:
                vals=[(br if mode=='break' else br-ma) for _,br,ma in scores]
                mv=min(vals);v=rng.choice([row[0] for row,val in zip(scores,vals) if val==mv])
            for i,sgn in occ[v]:
                visits+=1;before=cnt[i];cnt[i]+= -1 if a[v]==sgn else 1
                if before==0:
                    j=pos.pop(i);last=bad.pop()
                    if j<len(bad):bad[j]=last;pos[last]=j
                elif cnt[i]==0:pos[i]=len(bad);bad.append(i)
            a[v]=not a[v];flips+=1
        hist.append(len(bad))
        if best==0:break
    model={v:best_a[v] for v in range(1,n+1)}
    assert sum(not any(model[abs(l)]==(l>0) for l in c) for c in original)==best
    if best==0:assert verify(original,n,model)
    return ('SAT' if best==0 else 'UNKNOWN'),model,best,dict(route='local',steps=flips,scored=scored,occurrence_visits=visits,residual_energies=hist)

from collections import defaultdict


def two_sat(cs,n):
    """Kosaraju SCC, iterative. Returns exact model or contradictory SCC."""
    def node(l): return 2*(abs(l)-1)+(l<0)
    g=[[] for _ in range(2*n)]; rev=[[] for _ in g]
    for c in cs:
        a=node(c[0]); b=node(c[-1])
        for x,y in ((a^1,b),(b^1,a)):
            g[x].append(y);rev[y].append(x)
    seen=set(); order=[]
    for u in range(2*n):
        if u in seen: continue
        seen.add(u);stack=[(u,0)]
        while stack:
            x,i=stack[-1]
            if i==len(g[x]):order.append(x);stack.pop();continue
            y=g[x][i];stack[-1]=(x,i+1)
            if y not in seen:seen.add(y);stack.append((y,0))
    comp=[-1]*(2*n);k=0
    for u in reversed(order):
        if comp[u]>=0:continue
        stack=[u];comp[u]=k
        while stack:
            for y in rev[stack.pop()]:
                if comp[y]<0:comp[y]=k;stack.append(y)
        k+=1
    for i in range(n):
        a=2*i;b=a^1
        if comp[a]==comp[b]:
            def path(s,t):
                parent={s:None};stack=[s]
                while stack:
                    x=stack.pop()
                    if x==t:break
                    for y in g[x]:
                        if y not in parent:parent[y]=x;stack.append(y)
                out=[]
                while t is not None:out.append(t);t=parent[t]
                return out[::-1]
            return 'UNSAT',None,None,dict(route='2sat',steps=0,certificate=[path(a,b),path(b,a)])
    model={i+1:comp[2*i]>comp[2*i+1] for i in range(n)}
    return 'SAT',model,0,dict(route='2sat',steps=0)


def extract(cs):
    """Recognize complete parity blocks in mixed CNF, not just pure XOR."""
    groups=defaultdict(set); consumed=set();rows=[]
    for c in cs:
        if len(c)==1:
            rows.append((1<<(abs(c[0])-1),int(c[0]>0)));consumed.add(c)
        elif len(c) in (2,3):
            key=tuple(sorted(map(abs,c)))
            mask=sum(1<<i for i,v in enumerate(key) if -v in c)
            groups[key].add(mask)
    for key,masks in sorted(groups.items()):
        for parity in (0,1):
            forbidden={m for m in range(1<<len(key)) if m.bit_count()%2==parity}
            if forbidden<=masks:
                rows.append((sum(1<<(v-1) for v in key),1-parity))
                consumed.update(tuple(sorted(-v if m>>i&1 else v for i,v in enumerate(key))) for m in forbidden)
    return rows,[c for c in cs if c not in consumed]


def affine(cs,n,cap=None,max_nodes=None):
    rows,residual=extract(cs)
    if not rows:return None
    piv={};ops=0
    for i,(a,b) in enumerate(rows):
        cert=1<<i
        while a:
            k=a.bit_length()-1
            if k not in piv:piv[k]=(a,b,cert);break
            x,y,z=piv[k];a^=x;b^=y;cert^=z;ops+=1
        if not a and b:
            ids=[j for j in range(len(rows)) if cert>>j&1]
            return 'UNSAT',None,None,dict(route='affine_conflict',steps=0,row_xors=ops,certificate=ids)
    # Express every variable as a constant XOR a linear form in free variables.
    forms=[];const=[]
    for k in range(n):
        if k not in piv:forms.append(1<<k);const.append(0);continue
        a,b,_=piv[k];a^=1<<k;f=0
        while a:
            t=(a&-a).bit_length()-1;a^=1<<t;f^=forms[t];b^=const[t]
        forms.append(f);const.append(b)
    # Each residual literal is a parity predicate (mask, target).
    # Canonicalize constants and complementary predicates before splitting.
    transformed=[]
    for c in residual:
        lits=set(); satisfied=False
        for l in c:
            k=abs(l)-1; mask=forms[k]; target=int(l>0)^const[k]
            if not mask:
                if target==0:satisfied=True;break
                continue
            if (mask,target^1) in lits:satisfied=True;break
            lits.add((mask,target))
        if satisfied:continue
        if not lits:
            return 'UNSAT',None,None,dict(route='affine_residual',steps=0,active_free=0,nodes=0,row_xors=ops,reason='constant false clause')
        transformed.append(tuple(sorted(lits)))
    # Connected components of the free-coordinate hypergraph.
    parent={}
    def find(x):
        parent.setdefault(x,x)
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    def bits(mask):
        while mask:
            b=mask&-mask;mask^=b;yield b
    grouped=[]
    for c in transformed:
        mask=0
        for a,_ in c:mask|=a
        bs=list(bits(mask));root=find(bs[0])
        for b in bs[1:]:parent[find(b)]=root
        grouped.append((bs[0],c))
    components=defaultdict(list)
    for b,c in grouped:components[find(b)].append(c)
    d=len(parent)
    if cap is not None and d>cap:return None
    # Exact search: substitute one Boolean coordinate at a time. A clause
    # with no remaining literals contradicts the partial assignment.
    # No recursion limit, no fixed dimension cap, optional explicit node budget.
    nodes=0;free=0;dimensions=[]
    def search(clauses):
        nonlocal nodes
        stack=[(clauses,0)]
        while stack:
            if max_nodes is not None and nodes>=max_nodes:return 'UNKNOWN',0
            cur,x=stack.pop();nodes+=1
            if not cur:return 'SAT',x
            counts=defaultdict(int)
            forced=None
            for c in cur:
                if len(c)==1 and c[0][0].bit_count()==1:forced=c[0];break
                for mask,_ in c:
                    for b in bits(mask):counts[b]+=1
            if forced is not None:b,t=forced;choices=(t,)
            else:b=max(counts,key=lambda z:(counts[z],-z));choices=(1,0)
            for t in choices:
                nxt=[]; conflict=False
                for c in cur:
                    out=set();sat=False
                    for mask,w in c:
                        if mask&b:mask^=b;w^=t
                        if not mask:
                            if not w:sat=True;break
                            continue
                        if (mask,w^1) in out:sat=True;break
                        out.add((mask,w))
                    if sat:continue
                    if not out:conflict=True;break
                    nxt.append(tuple(sorted(out)))
                if not conflict:stack.append((nxt,x|(b if t else 0)))
        return 'UNSAT',0
    for component in components.values():
        mask=0
        for c in component:
            for a,_ in c:mask|=a
        dimensions.append(mask.bit_count())
    stats=dict(route='affine_components',steps=0,active_free=d,component_dimensions=dimensions,row_xors=ops)
    for component in components.values():
        verdict,x=search(component)
        if verdict!='SAT':
            return verdict,None,None,dict(stats,nodes=nodes)
        free|=x
    model={k+1:bool((forms[k]&free).bit_count()%2^const[k]) for k in range(n)}
    return 'SAT',model,0,dict(stats,nodes=nodes)


def solve(clauses,n,seed=0,cap=None,max_nodes=None,**kwargs):
    """Uncapped exact affine route by default; V2 fallback for unrecognized CNF.
    Optional cap retains legacy fallback behavior. Optional node budget yields
    UNKNOWN, never an UNSAT verdict on budget exhaustion.
    """
    if cap is not None and (type(cap) is not int or cap<0):raise ValueError('cap must be None or nonnegative integer')
    if max_nodes is not None and (type(max_nodes) is not int or max_nodes<0):raise ValueError('max_nodes must be None or nonnegative integer')
    original=[tuple(c) for c in clauses];cs=normalize(original,n)
    if any(not c for c in cs):return 'UNSAT',None,None,dict(route='empty',steps=0)
    if all(len(c)<=2 for c in cs):out=two_sat(cs,n)
    else:out=affine(cs,n,cap,max_nodes)
    if out is None:return solve_v2(original,n,seed,**kwargs)
    if out[0]=='SAT' and not verify(original,n,out[1]):raise AssertionError('invalid model')
    return out


# =============================================================================
# CORNFIELDLABS COMPUTATIONAL ARCHITECTURE 1.0
# Unified Boolean constraint engine and evidence layer.
# The preceding V3.1 code is retained as the structural/spectral engine.
# The new general CNF search is exact but can be exponential.
# Agent GI-inspired verification discipline; not the full Agent GI 11 kernel.
# =============================================================================
import argparse
import hashlib
import itertools
import json
import os
import tempfile
import time
from collections import Counter
from pathlib import Path

VERSION = '1.0.0'
solve_v31 = solve


def normalize(clauses, n):
    """Validate before deduplication (including bool/int ambiguity)."""
    if type(n) is not int or n < 0:
        raise ValueError('n must be a nonnegative integer')
    out = []
    for clause in clauses:
        c = tuple(clause)
        if any(type(l) is not int or not 1 <= abs(l) <= n for l in c):
            raise ValueError('invalid literal')
        s = set(c)
        if not any(-l in s for l in s):
            out.append(tuple(sorted(s)))
    return out


def canonical(cs):
    return tuple(sorted(set(map(tuple, cs)), key=lambda c: (len(c), c)))


def spectral_profile(energies):
    """Exact empirical counting measure and hinge coordinates.
    Observations are NOT a histogram over the full assignment space.
    S(a) = sum_e count(e) max(e-a,0); no UNSAT inference is made.
    """
    values = list(energies)
    if any(type(e) is not int or e < 0 for e in values):
        raise ValueError('energies must be nonnegative integers')
    h = Counter(values)
    knots = sorted(set(h) | {0})
    return dict(samples=len(values), histogram=[[e, h[e]] for e in sorted(h)],
                hinge=[[a, sum(w * max(e-a, 0) for e, w in h.items())]
                       for a in knots])


def apply_literal(cs, lit):
    return canonical(tuple(x for x in c if x != -lit) for c in cs if lit not in c)


def propagate(cs, assigned=()):
    """Deterministic unit closure. Return residual, implied literals, conflict."""
    model = list(assigned)
    while cs:
        if not cs[0]:
            return cs, tuple(model), True
        if len(cs[0]) != 1:
            break
        lit = cs[0][0]
        model.append(lit)
        cs = apply_literal(cs, lit)
    return cs, tuple(model), False


def components(cs):
    """Independent clause components, with deterministic ordering."""
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for c in cs:
        if c:
            r = find(abs(c[0]))
            for lit in c[1:]:
                parent[find(abs(lit))] = r
    groups = defaultdict(list)
    for c in cs:
        if not c:
            return [canonical([()])]
        groups[find(abs(c[0]))].append(c)
    return [canonical(g) for _, g in sorted(groups.items())]


def exact_cnf(cs, n, max_nodes=None, hint=None):
    """Complete iterative DPLL on independent components.
    Certificate is a flat binary tree: ['conflict'] or ['split',v,left,right].
    Each edge assigns v=false (left) or v=true (right). Unit closure is replayed.
    Node limit is shared across components; it is NOT a wall-clock/memory bound.
    """
    nodes = 0
    model = {v: False for v in range(1, n+1)}
    groups = components(canonical(cs))
    for group in groups:
        tree = [None]
        stack = [(group, (), 0)]
        found = False
        while stack:
            if max_nodes is not None and nodes >= max_nodes:
                return 'UNKNOWN', None, None, dict(route='exact_cnf', nodes=nodes, components=len(groups))
            residual, path, idx = stack.pop()
            nodes += 1
            residual, path, conflict = propagate(residual, path)
            if conflict:
                tree[idx] = ['conflict']
                continue
            if not residual:
                model.update((abs(l), l > 0) for l in path)
                found = True
                break
            # Prefer a highly occurring variable in the shortest clauses.
            width = len(residual[0])
            freq = Counter(abs(l) for c in residual if len(c) == width for l in c)
            v = max(freq, key=lambda x: (freq[x], -x))
            left = len(tree)
            right = left + 1
            tree.extend([None, None])
            tree[idx] = ['split', v, left, right]
            branches = [(apply_literal(residual, -v), path+(-v,), left),
                        (apply_literal(residual, v), path+(v,), right)]
            # A heuristic assignment only changes traversal order.
            if hint is not None and not hint.get(v, False):
                branches.reverse()
            stack.extend(branches)
        if not found:
            cert = dict(kind='dpll_tree', clauses=[list(c) for c in group], tree=tree)
            return 'UNSAT', None, None, dict(route='exact_cnf', nodes=nodes,
                                            components=len(groups), proof=cert)
    if not verify(cs, n, model):
        raise AssertionError('exact search returned invalid model')
    return 'SAT', model, 0, dict(route='exact_cnf', nodes=nodes, components=len(groups))


def check_dpll_tree(cs, n, proof):
    """Replay the certificate without calling the search routine."""
    try:
        if proof.get('kind') != 'dpll_tree':
            return False
        subset = canonical(normalize(proof['clauses'], n))
        if not set(subset) <= set(canonical(cs)):
            return False
        tree = proof['tree']
        if not isinstance(tree, list) or not tree:
            return False
        todo = [(0, subset)]
        seen = set()
        while todo:
            i, residual = todo.pop()
            if type(i) is not int or i < 0 or i >= len(tree) or i in seen:
                return False
            seen.add(i)
            residual, _, conflict = propagate(residual)
            row = tree[i]
            if row == ['conflict']:
                if not conflict:
                    return False
                continue
            if conflict or not residual or not isinstance(row, list) or len(row) != 4 or row[0] != 'split':
                return False
            _, v, left, right = row
            if type(v) is not int or not 1 <= v <= n or not any(v in c or -v in c for c in residual):
                return False
            todo.extend([(left, apply_literal(residual, -v)),
                         (right, apply_literal(residual, v))])
        return len(seen) == len(tree)
    except (KeyError, TypeError, ValueError, IndexError, AttributeError):
        return False


def verify_unsat(clauses, n, proof):
    """Independent certificate replay for supported proof formats.
    Trusted primitives: CNF normalization, parity extraction and unit closure.
    """
    try:
        cs = normalize(clauses, n)
        kind = proof.get('kind')
        if kind == 'empty':
            return any(not c for c in cs)
        if kind == 'dpll_tree':
            return check_dpll_tree(cs, n, proof)
        if kind == 'affine_conflict':
            rows, _ = extract(cs)
            ids = proof['indices']
            if not ids or len(set(ids)) != len(ids):
                return False
            a = b = 0
            for i in ids:
                if type(i) is not int or not 0 <= i < len(rows):
                    return False
                x, y = rows[i]
                a ^= x
                b ^= y
            return (a, b) == (0, 1)
        if kind == '2sat':
            if any(not c or len(c) > 2 for c in cs):
                return False
            def node(l):
                return 2*(abs(l)-1) + (l < 0)
            edges = set()
            for c in cs:
                a, b = node(c[0]), node(c[-1])
                edges.update(((a^1, b), (b^1, a)))
            p, q = proof['paths']
            if not p or not q:
                return False
            if any(type(x) is not int or not 0 <= x < 2*n for x in p+q):
                return False
            return (p[0]^1 == p[-1] and q[0] == p[-1] and q[-1] == p[0]
                    and all(e in edges for path in (p,q) for e in zip(path,path[1:])))
        return False
    except (KeyError, TypeError, ValueError, IndexError, AttributeError):
        return False


def solve(clauses, n, seed=0, cap=None, max_nodes=None, restarts=4,
          steps=1000, noise=.35, mode='break', complete=True):
    """Recognize -> compress -> traverse -> verify.
    Return (verdict, model, energy, stats), compatible with V3.1.
    complete=True enables exact general CNF fallback (potentially exponential).
    UNSAT is emitted only after certificate replay. A heuristic miss is UNKNOWN.
    max_nodes limits visited exact search nodes, not all preprocessing/checking.
    """
    if type(restarts) is not int or restarts <= 0 or type(steps) is not int or steps < 0:
        raise ValueError('invalid local search budget')
    if not 0 <= noise <= 1 or mode not in ('break','net','weighted'):
        raise ValueError('invalid local search configuration')
    if max_nodes is not None and (type(max_nodes) is not int or max_nodes < 0):
        raise ValueError('max_nodes must be None or nonnegative integer')
    if cap is not None and (type(cap) is not int or cap < 0):
        raise ValueError('cap must be None or nonnegative integer')
    original = [tuple(c) for c in clauses]
    cs = normalize(original, n)
    start = time.perf_counter()
    verdict, model, energy, stats = solve_v31(original, n, seed, cap, max_nodes,
                                               restarts=restarts, steps=steps, noise=noise, mode=mode)
    stats = dict(stats)
    first = dict(stats)
    proof = None
    if verdict == 'UNSAT':
        route = stats.get('route')
        if route == 'empty':
            proof = dict(kind='empty')
        elif route == '2sat':
            proof = dict(kind='2sat', paths=stats['certificate'])
        elif route == 'affine_conflict':
            proof = dict(kind='affine_conflict', indices=stats['certificate'])
        # Other affine UNSAT results need a separate replayable proof.
        if proof is None:
            verdict = 'UNKNOWN'
        elif not verify_unsat(original, n, proof):
            raise AssertionError('structural certificate failed')
    if verdict == 'UNKNOWN' and complete:
        spent = stats.get('nodes', 0)
        remaining = None if max_nodes is None else max(0, max_nodes-spent)
        previous_model, previous_energy = model, energy
        verdict, model, energy, stats = exact_cnf(cs, n, remaining, previous_model)
        stats['prior_stage'] = first
        stats['exact_nodes_total'] = spent + stats['nodes']
        proof = stats.get('proof')
        if verdict == 'UNKNOWN':
            model, energy = previous_model, previous_energy
    if verdict == 'SAT':
        if not verify(original, n, model):
            raise AssertionError('SAT witness failed original-formula check')
        stats['verified'] = True
    elif verdict == 'UNSAT':
        if not verify_unsat(original, n, proof):
            raise AssertionError('UNSAT proof failed independent replay')
        stats.update(verified=True, proof=proof)
    else:
        stats['verified'] = False
    history = first.get('residual_energies', [])
    stats['spectral_profile'] = spectral_profile(history)
    stats['elapsed_s'] = time.perf_counter()-start
    return verdict, model, energy, stats


def result_record(result):
    verdict, model, energy, stats = result
    return dict(version=VERSION, verdict=verdict, model=model, energy=energy, stats=stats)


def verify_record(clauses, n, record):
    """Replay portable JSON evidence, including integer-key restoration."""
    try:
        if record['verdict'] == 'SAT':
            m = record['model']
            if not isinstance(m, dict):
                return False
            model = {int(k): v for k,v in m.items()}
            return len(model) == len(m) == n and verify(clauses, n, model)
        if record['verdict'] == 'UNSAT':
            return verify_unsat(clauses, n, record['stats']['proof'])
        return False
    except (KeyError, TypeError, ValueError, AttributeError):
        return False


def json_bytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(',',':'), allow_nan=False).encode('utf-8')


def digest(obj):
    return hashlib.sha256(json_bytes(obj)).hexdigest()


def problem_id(clauses, n):
    return digest(dict(n=n, clauses=canonical(normalize(clauses,n))))


class EvidenceLedger:
    """Atomic local JSON persistence. Hash chain detects accidental changes.
    Not a signature, trusted timestamp, concurrent database, or proof by itself.
    Only a reverified result may be reused. UNKNOWN is not cached as a decision.
    """
    def __init__(self, path):
        self.path = Path(path)
        self.entries = json.loads(self.path.read_text()) if self.path.exists() else []
        prev = '0'*64
        for entry in self.entries:
            body = dict(previous=entry['previous'], problem=entry['problem'], record=entry['record'])
            if entry['previous'] != prev or digest(body) != entry['hash']:
                raise ValueError('ledger integrity check failed')
            prev = entry['hash']

    def find(self, clauses, n):
        cs = [tuple(c) for c in clauses]
        pid = problem_id(cs,n)
        for entry in reversed(self.entries):
            if entry['problem'] == pid and verify_record(cs,n,entry['record']):
                return entry['record']
        return None

    def append(self, clauses, n, result):
        record = json.loads(json_bytes(result_record(result)))
        pid = problem_id(clauses,n)
        if record['verdict'] != 'UNKNOWN' and not verify_record(clauses,n,record):
            raise ValueError('refusing unverified decision')
        body = dict(previous=self.entries[-1]['hash'] if self.entries else '0'*64,
                    problem=pid, record=record)
        entry = dict(body, hash=digest(body))
        new = self.entries + [entry]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix='.jones-', dir=self.path.parent)
        try:
            with os.fdopen(fd,'wb') as f:
                f.write(json_bytes(new)); f.flush(); os.fsync(f.fileno())
            os.replace(tmp,self.path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
        self.entries = new
        return entry['hash']


def read_dimacs(path):
    """Read standard DIMACS CNF including clauses spanning multiple lines."""
    n = m = None
    clauses, current = [], []
    for line in Path(path).read_text().splitlines():
        s = line.strip()
        if not s or s.startswith('c'):
            continue
        if s.startswith('p'):
            parts = s.split()
            if n is not None or len(parts) != 4 or parts[:2] != ['p','cnf']:
                raise ValueError('invalid DIMACS header')
            n,m = map(int,parts[2:])
            if n < 0 or m < 0:
                raise ValueError('negative DIMACS size')
            continue
        if n is None:
            raise ValueError('missing DIMACS header')
        for token in s.split():
            l = int(token)
            if l == 0:
                clauses.append(tuple(current)); current = []
            else:
                current.append(l)
    if n is None or current or len(clauses) != m:
        raise ValueError('incomplete or inconsistent DIMACS')
    normalize(clauses,n)
    return n,clauses


def selftest():
    """Deterministic synthetic small CNF tests with exhaustive ground truth."""
    rng = random.Random(20261201)
    counts = Counter()
    start = time.perf_counter()
    for n in range(0,9):
        for j in range(120):
            cs = []
            for _ in range(rng.randrange(22)):
                vs = rng.sample(range(1,n+1),rng.randrange(min(n,4)+1) if j%7==0 else rng.randrange(1,min(n,4)+1) if n else 0)
                cs.append(tuple(v if rng.randrange(2) else -v for v in vs))
            truth = any(verify(cs,n,dict(enumerate(a,1))) for a in itertools.product((False,True),repeat=n))
            out = solve(cs,n,seed=j,restarts=1,steps=5)
            if out[0] != ('SAT' if truth else 'UNSAT') or not verify_record(cs,n,result_record(out)):
                raise AssertionError((n,cs,out))
            counts[out[0]] += 1
            counts[out[3]['route']] += 1
    # An unsatisfiable 3-CNF without unit or complete parity blocks at root.
    # The first four clauses force x1, the last four force not-x1.
    # No pure XOR or 2-SAT route applies to this input.
    hard = [(1,2,3),(1,2,-3),(1,-2,3),(1,-2,-3),
            (-1,4,5),(-1,4,-5),(-1,-4,5),(-1,-4,-5)]
    out = solve(hard,5,restarts=1,steps=0)
    if out[0] != 'UNSAT' or not verify_record(hard,5,result_record(out)):
        raise AssertionError('general proof test failed')
    import copy
    damaged = copy.deepcopy(result_record(out))
    damaged['stats']['proof']['tree'][0] = ['conflict']
    if verify_record(hard,5,damaged):
        raise AssertionError('bad proof accepted')
    if solve(hard,5,restarts=1,steps=0,max_nodes=0)[0] != 'UNKNOWN':
        raise AssertionError('budget failure promoted to decision')
    with tempfile.TemporaryDirectory() as d:
        path = Path(d)/'ledger.json'
        ledger = EvidenceLedger(path)
        ledger.append(hard,5,out)
        if EvidenceLedger(path).find(hard,5)['verdict'] != 'UNSAT':
            raise AssertionError('ledger replay failed')
        bad = json.loads(path.read_text());bad[0]['hash'] = '0'*64;path.write_text(json.dumps(bad))
        try:
            EvidenceLedger(path)
        except ValueError:
            pass
        else:
            raise AssertionError('corrupt ledger accepted')
        dimacs = Path(d)/'test.cnf';dimacs.write_text('c test\np cnf 2 2\n1\n-2 0\n2 0\n')
        if read_dimacs(dimacs) != (2,[(1,-2),(2,)]):
            raise AssertionError('DIMACS parse failed')
    return dict(version=VERSION, exhaustive_cases=1080, counts=dict(counts),
                proof_mutation='PASS', budget='PASS', ledger='PASS', dimacs='PASS',
                seconds=time.perf_counter()-start)



def benchmark():
    """Fresh, deterministic synthetic workload. Compare to embedded V3.1.
    Labels for structured cases follow by construction. Random cases have
    no separately precomputed labels; every new decision is replay-verified.
    Timings include verification, are local, and are not industrial benchmarks.
    """
    rng = random.Random(20261202)
    rows = []
    def run(family, n, cs, expected=None):
        rng.shuffle(cs)
        seed = rng.randrange(1 << 31)
        start = time.perf_counter()
        old = solve_v31(cs,n,seed,max_nodes=3000,restarts=2,steps=250)
        old_s = time.perf_counter()-start
        start = time.perf_counter()
        new = solve(cs,n,seed,max_nodes=3000,restarts=2,steps=250)
        new_s = time.perf_counter()-start
        for out in (old,new):
            if out[0] == 'SAT' and not verify(cs,n,out[1]):
                raise AssertionError('bad SAT witness')
            if expected and out[0] not in (expected,'UNKNOWN'):
                raise AssertionError('wrong constructed label')
        if new[0] != 'UNKNOWN' and not verify_record(cs,n,result_record(new)):
            raise AssertionError('new verdict not verified')
        if old[0] != 'UNKNOWN' and new[0] != 'UNKNOWN' and old[0] != new[0]:
            raise AssertionError('solvers disagree')
        rows.append(dict(family=family,n=n,clauses=len(cs),seed=seed,expected=expected,
                         v31=old[0],architecture=new[0],v31_s=old_s,architecture_s=new_s,
                         verified=new[3]['verified'],route=new[3]['route'],
                         exact_nodes=new[3].get('exact_nodes_total',new[3].get('nodes',0))))
    # Independent structured components: 24 instances, half contradictory.
    for groups in (8,16,32,64):
        for trial in range(6):
            n=3*groups+1;cs=[(n,)]
            for i in range(groups):
                a,b,c=3*i+1,3*i+2,3*i+3
                cs.extend([(a,b,c),(-a,-b,c),(a,-b,-c)])
            if trial>=3:
                a,b,c=3*groups-2,3*groups-1,3*groups
                cs.extend([(a,b),(a,-b),(-a,c),(-a,-c)])
            run('independent',n,cs,'UNSAT' if trial>=3 else 'SAT')
    # General random 3-SAT near the transition: no planted structure.
    for n in (25,40,60):
        for _ in range(12):
            cs=[tuple(v if rng.randrange(2) else -v for v in rng.sample(range(1,n+1),3))
                for _ in range(round(4.26*n))]
            run('random3_'+str(n),n,cs)
    summaries={}
    for family in sorted(set(r['family'] for r in rows)):
        g=[r for r in rows if r['family']==family]
        summaries[family]=dict(cases=len(g),v31_decisions=sum(r['v31']!='UNKNOWN' for r in g),
            architecture_decisions=sum(r['verified'] for r in g),
            v31_s=sum(r['v31_s'] for r in g),architecture_s=sum(r['architecture_s'] for r in g))
    return dict(version=VERSION,seed=20261202,exact_node_budget=3000,
                local_flip_budget=500,summary=summaries,rows=rows)


def main():
    p = argparse.ArgumentParser(description='CornfieldLabs Computational Architecture '+VERSION)
    sub = p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('selftest',help='run exhaustive small-instance checks')
    b = sub.add_parser('benchmark',help='compare V3.1 and the unified architecture')
    b.add_argument('--out')
    s = sub.add_parser('solve',help='solve a DIMACS CNF file')
    s.add_argument('cnf');s.add_argument('--seed',type=int,default=0)
    s.add_argument('--restarts',type=int,default=4);s.add_argument('--steps',type=int,default=1000)
    s.add_argument('--max-nodes',type=int);s.add_argument('--heuristic-only',action='store_true',
        help='disable the general exact fallback; structural exact routes remain enabled')
    s.add_argument('--ledger');s.add_argument('--out')
    v = sub.add_parser('verify',help='replay a previously saved decision')
    v.add_argument('cnf');v.add_argument('result')
    args = p.parse_args()
    if args.cmd == 'selftest':
        print(json.dumps(selftest(),indent=2));return
    if args.cmd == 'benchmark':
        data=benchmark();output=json.dumps(data,indent=2)
        if args.out: Path(args.out).write_text(output+'\n')
        print(output);return
    n,cs = read_dimacs(args.cnf)
    if args.cmd == 'verify':
        ok = verify_record(cs,n,json.loads(Path(args.result).read_text()))
        print(json.dumps(dict(verified=ok)));raise SystemExit(0 if ok else 1)
    ledger = EvidenceLedger(args.ledger) if args.ledger else None
    record = ledger.find(cs,n) if ledger else None
    if record is None:
        result = solve(cs,n,seed=args.seed,restarts=args.restarts,steps=args.steps,
                       max_nodes=args.max_nodes,complete=not args.heuristic_only)
        record = result_record(result)
        if ledger:
            ledger.append(cs,n,result)
    output = json.dumps(record,indent=2)
    if args.out:
        Path(args.out).write_text(output+'\n')
    print(output)



# =============================================================================
# CORNFIELDLABS COMPUTATIONAL ARCHITECTURE 2.0
# New implementation written for this research edition, on the owner's V1.
# No external solver code used. Standard logical techniques are acknowledged.
# =============================================================================
VERSION = '2.0.0'
solve_v1 = solve
verify_unsat_v1 = verify_unsat


def compact(cs):
    """Order-preserving variable relabeling; NOT general graph isomorphism."""
    labels = sorted({abs(x) for c in cs for x in c})
    f = {x:i+1 for i,x in enumerate(labels)}
    return canonical(tuple(f[abs(x)] if x>0 else -f[abs(x)] for x in c) for c in cs), labels


def omega_unit(cs):
    """Incremental unit closure with a fresh occurrence index per residual.
    No full-formula rebuild between forced literals. Empty-clause detection
    and every assignment are exact, not inferred from a spectral score.
    """
    from collections import deque
    if not cs:return cs,(),False
    if not cs[0]:return ((),),(),True
    if len(cs[0])!=1:return cs,(),False
    work=[set(c) for c in cs]
    occurs=defaultdict(list)
    todo=deque()
    for i,c in enumerate(cs):
        if len(c)==1:todo.append(c[0])
        for x in c:occurs[x].append(i)
    if not todo:return cs,(),False
    alive=set(range(len(work)));fixed={};lits=[]
    while todo:
        x=todo.popleft();v=abs(x)
        if v in fixed:
            if fixed[v]!=(x>0):return ((),),tuple(lits),True
            continue
        fixed[v]=x>0;lits.append(x)
        for i in occurs[x]:alive.discard(i)
        for i in occurs[-x]:
            if i not in alive:continue
            work[i].discard(-x)
            if not work[i]:return ((),),tuple(lits),True
            if len(work[i])==1:todo.append(next(iter(work[i])))
    return canonical(tuple(sorted(work[i])) for i in alive),tuple(lits),False


def reduce_omega(cs):
    """Iterated unit, pure-literal and short-clause subsumption reductions.
    Return residual, reconstruction assignment, conflict. Equisatisfiable,
    not a claim that all original models survive pure-literal selection.
    """
    values = {}
    while True:
        cs, lits, conflict = omega_unit(cs)
        values.update((abs(l), l>0) for l in lits)
        if conflict or not cs:
            return cs, values, conflict
        signs = defaultdict(int)
        for c in cs:
            for x in c:
                signs[abs(x)] |= 1 if x>0 else 2
        pure = {v:s==1 for v,s in signs.items() if s!=3}
        if pure:
            values.update(pure)
            cs = canonical(c for c in cs if not any(abs(x) in pure for x in c))
            continue
        short = {c for c in cs if len(c)<=3}
        new = []
        for c in cs:
            # Bounded work per clause; subsumption is optional, never guessed.
            sizes = range(2,min(3,len(c)-1)+1) if len(c)<=12 else ()
            if not any(s in short for k in sizes for s in itertools.combinations(c,k)):
                new.append(c)
        if len(new)==len(cs):
            return cs,values,False
        cs=tuple(new)


def horn_model(cs, dual=False):
    """Least-model closure for Horn (or sign-reversed dual Horn) CNF."""
    cs = [tuple(-x for x in c) if dual else c for c in cs]
    if any(sum(x>0 for x in c)>1 for c in cs):
        return None,None
    true=set()
    while True:
        changed=False
        for c in cs:
            if all(-x in true for x in c if x<0):
                head=next((x for x in c if x>0),0)
                if not head:return 'UNSAT',None
                if head not in true:true.add(head);changed=True
        if not changed:break
    return 'SAT',{v: ((v in true)^dual) for v in {abs(x) for c in cs for x in c}}


def exactly_one_blocks(cs):
    """Recognize positive cover clauses backed by every negative pair.
    No semantic guess: the block entails exactly one true coordinate.
    """
    pairs={c for c in cs if len(c)==2 and all(x<0 for x in c)}
    return [c for c in cs if 3<=len(c)<=16 and all(x>0 for x in c)
            and all(tuple(sorted((-a,-b))) in pairs for a,b in itertools.combinations(c,2))]


def structural_signature(cs):
    """Finite, syntactic recognition, not a semantic classification oracle."""
    widths=Counter(map(len,cs))
    rows,rest=extract(cs)
    return dict(widths=dict(widths), affine_rows=len(rows), residual=len(rest),
        horn=all(sum(x>0 for x in c)<=1 for c in cs),
        dual_horn=all(sum(x<0 for x in c)<=1 for c in cs),
        binary=all(len(c)<=2 for c in cs), exactly_one_blocks=len(exactly_one_blocks(cs)),
        positive_pairs=sum(len(c)==2 and all(x>0 for x in c) for c in cs),
        negative_pairs=sum(len(c)==2 and all(x<0 for x in c) for c in cs))


def pressure(cs):
    """Jones-style empirical hinge of residual CLAUSE pressure, not energy.
    Each clause contributes q=max(0,4-width). The vector also counts clauses.
    Short clauses contribute more pressure. Only a branching heuristic.
    """
    h=Counter(max(0,4-len(c)) for c in cs)
    return tuple(sum(w*max(q-a,0) for q,w in h.items()) for a in (0,1,2))+(len(cs),)


class OmegaEngine:
    """Proof-producing residual DAG with dynamic decomposition and reuse.
    Explicit generator stack avoids recursion-depth search limits.
    Learned facts: failed-literal units and exact residual UNSAT certificates.
    Cache uses exact tuple equality, never a hash-only equivalence.
    """
    def __init__(self, max_nodes=None, spectral=True, reuse=True, probes=4):
        self.limit=max_nodes;self.spectral=spectral;self.reuse=reuse;self.probes=probes
        self.cache={};self.proof=[];self.stats=Counter()

    def request(self, cs):
        key, labels=compact(cs)
        out=yield key
        verdict, model, ref=out
        if verdict=='SAT':
            model={v:model.get(i+1,False) for i,v in enumerate(labels)}
        return verdict,model,ref

    def node(self,key):
        st=self.stats
        if self.reuse and key in self.cache:
            st['cache_hits']+=1
            return self.cache[key]
        if self.limit is not None and st['nodes']>=self.limit:
            return 'UNKNOWN',None,None
        st['nodes']+=1
        cs, fixed, conflict=reduce_omega(key)
        st['removed_clauses']+=max(0,len(key)-len(cs))
        def sat(model):
            model=dict(model);model.update(fixed)
            if self.reuse:self.cache[key]=('SAT',model,None)
            return 'SAT',model,None
        def unsat(rule,**kw):
            ref=len(self.proof)
            self.proof.append(dict(formula=[list(c) for c in key],rule=rule,**kw))
            out=('UNSAT',None,ref)
            if self.reuse:self.cache[key]=out
            return out
        if conflict:return unsat('closure')
        if not cs:return sat({})
        groups=components(cs)
        if len(groups)>1:
            st['decompositions']+=1;st['components']+=len(groups)
            model={}
            for g in groups:
                v,m,r=yield from self.request(g)
                if v=='UNSAT':return unsat('component',child=r)
                if v=='UNKNOWN':return v,None,None
                model.update(m)
            return sat(model)
        if all(len(c)<=2 for c in cs):
            st['binary_routes']+=1
            v,m,_,s=two_sat(cs,max(abs(x) for c in cs for x in c))
            if v=='SAT':return sat(m)
            return unsat('binary',paths=s['certificate'])
        for dual in (False,True):
            v,m=horn_model(cs,dual)
            if v is not None:
                st['horn_routes']+=1
                if v=='SAT':return sat(m)
                return unsat('horn',dual=dual)
        # Recognized exact-one block: traverse its mutually exclusive choices.
        blocks=exactly_one_blocks(cs)
        if blocks:
            block=min(blocks,key=lambda c:(len(c),c));st['cardinality_routes']+=1
            refs=[]
            for lit in block:
                ans,model,ref=yield from self.request(apply_literal(cs,lit))
                if ans=='SAT':model[lit]=True;return sat(model)
                if ans=='UNKNOWN':return ans,None,None
                refs.append(ref)
            return unsat('exactly_one',block=list(block),children=refs)
        # Shortlist high-incidence variables, weighted by short clauses.
        freq=Counter()
        for c in cs:
            for x in c:freq[abs(x)]+=max(1,5-len(c))
        candidates=sorted(freq,key=lambda v:(-freq[v],v))[:max(1,self.probes)]
        chosen=None
        if self.spectral:
            # Compare BOTH sides. Unit closure contradictions learn the opposite
            # literal, with proof replay. Otherwise compare empirical profiles.
            scores=[]
            for v in candidates:
                pair=[]
                for lit in (-v,v):
                    r,_,bad=omega_unit(apply_literal(cs,lit))
                    st['probe_calls']+=1
                    if bad:
                        st['learned_units']+=1
                        ans,model,ref=yield from self.request(apply_literal(cs,-lit))
                        if ans=='SAT':model[abs(lit)]=(-lit>0);return sat(model)
                        if ans=='UNSAT':return unsat('failed_literal',lit=lit,child=ref)
                        return ans,None,None
                    pair.append(pressure(r))
                scores.append((max(pair),min(pair),-freq[v],v,pair))
            _,_,_,v,pair=min(scores)
            chosen=(v, (-v,v) if pair[0]<=pair[1] else (v,-v))
        if chosen is None:
            v=candidates[0];chosen=(v,(-v,v))
        v,order=chosen
        children={}
        st['splits']+=1
        for lit in order:
            ans,model,ref=yield from self.request(apply_literal(cs,lit))
            if ans=='SAT':model[v]=(lit>0);return sat(model)
            if ans=='UNKNOWN':return ans,None,None
            children[lit]=ref
        return unsat('split',var=v,negative=children[-v],positive=children[v])

    def run(self,cs):
        root,labels=compact(cs)
        stack=[self.node(root)]; value=None
        while stack:
            try:
                key=stack[-1].send(value);value=None;stack.append(self.node(key))
            except StopIteration as end:
                stack.pop();value=end.value
        verdict,model,ref=value
        if verdict=='SAT':model={v:model.get(i+1,False) for i,v in enumerate(labels)}
        cert=dict(kind='omega_dag_v2',root=ref,nodes=self.proof) if verdict=='UNSAT' else None
        return verdict,model,cert


def check_omega_dag(clauses,n,proof):
    """Replay every inference in topological order; no search or heuristic."""
    try:
        root,_=compact(normalize(clauses,n)); proved=[]
        def child(i,cs):
            return type(i) is int and 0<=i<len(proved) and proved[i]==compact(cs)[0]
        for row in proof['nodes']:
            raw=row['formula'];nn=max((abs(x) for c in raw for x in c),default=0)
            key=canonical(normalize(raw,nn))
            if key!=compact(key)[0] or [list(c) for c in key]!=raw:return False
            cs,_,bad=reduce_omega(key);rule=row['rule']
            if rule=='closure':ok=bad
            elif bad or not cs:return False
            elif rule=='component':ok=any(child(row['child'],g) for g in components(cs))
            elif rule=='horn':
                ok=type(row['dual']) is bool and horn_model(cs,row['dual'])[0]=='UNSAT'
            elif rule=='binary':
                ok=verify_unsat_v1(cs,nn,dict(kind='2sat',paths=row['paths']))
            elif rule=='failed_literal':
                lit=row['lit'];ok=type(lit) is int and lit!=0 and any(abs(lit) in map(abs,c) for c in cs) and omega_unit(apply_literal(cs,lit))[2] and child(row['child'],apply_literal(cs,-lit))
            elif rule=='exactly_one':
                block=tuple(row['block']);refs=row['children']
                ok=block in exactly_one_blocks(cs) and len(refs)==len(block) and all(child(r,apply_literal(cs,l)) for r,l in zip(refs,block))
            elif rule=='split':
                v=row['var'];ok=type(v) is int and v>0 and any(v in map(abs,c) for c in cs) and child(row['negative'],apply_literal(cs,-v)) and child(row['positive'],apply_literal(cs,v))
            else:return False
            if not ok:return False
            proved.append(key)
        i=proof['root']
        return type(i) is int and 0<=i<len(proved) and proved[i]==root
    except (ValueError,TypeError,KeyError,IndexError,AttributeError):return False


def verify_unsat(clauses,n,proof):
    if isinstance(proof,dict) and proof.get('kind')=='omega_dag_v2':
        return check_omega_dag(clauses,n,proof)
    return verify_unsat_v1(clauses,n,proof)


def solve(clauses,n,seed=0,cap=None,max_nodes=None,restarts=4,steps=1000,
          noise=.35,mode='break',complete=True,spectral=True,reuse=True,prestage=True,probes=4):
    original=[tuple(c) for c in clauses]; cs=canonical(normalize(original,n))
    if max_nodes is not None and (type(max_nodes) is not int or max_nodes<0):raise ValueError('invalid budget')
    if type(probes) is not int or probes<1:raise ValueError('probes must be positive')
    start=time.perf_counter(); prior={};spent=0;hint=None;energy=None
    sig=structural_signature(cs)
    # Scheduler: direct V1 recognized fast paths; local search only if enabled.
    # The affine staging cap selects a route, NOT a cap on the final solver.
    if prestage:
        stage_cap=cap if cap is not None else 12
        out=solve_v1(original,n,seed,stage_cap,max_nodes,restarts,steps,noise,mode,False)
        if out[0]!='UNKNOWN' or not complete:
            out[3]['scheduler']='V1 structural/local';out[3]['signature']=sig
            return out
        hint,energy=out[1:3];prior=out[3];spent=prior.get('nodes',0)
    if not complete:return 'UNKNOWN',hint,energy,dict(route='disabled',verified=False,signature=sig)
    engine=OmegaEngine(None if max_nodes is None else max(0,max_nodes-spent),spectral,reuse,probes)
    verdict,model,proof=engine.run(cs)
    stats=dict(engine.stats);stats.update(route='omega_dag_v2',signature=sig,prior_stage=prior,
        exact_nodes_total=spent+engine.stats['nodes'],spectral=spectral,reuse=reuse,
        proof_nodes=len(engine.proof),cache_entries=len(engine.cache))
    if verdict=='SAT':
        model={v:model.get(v,False) for v in range(1,n+1)};energy=0
        if not verify(original,n,model):raise AssertionError('invalid V2 model')
    elif verdict=='UNSAT':
        model=None;energy=None;stats['proof']=proof
        if not verify_unsat(original,n,proof):raise AssertionError('invalid V2 proof')
    else:model=hint
    stats['verified']=verdict!='UNKNOWN';stats['elapsed_s']=time.perf_counter()-start
    return verdict,model,energy,stats


def graph_coloring(n,edges,k,**opts):
    """Graph coloring as CNF, with independently checked decoded witness."""
    if type(n) is not int or n<0 or type(k) is not int or k<1:raise ValueError('invalid graph size')
    edges=list(edges);cs=[]
    for v in range(n):
        xs=[v*k+i+1 for i in range(k)];cs.append(xs)
        cs.extend([-a,-b] for a,b in itertools.combinations(xs,2))
    for u,v in edges:
        if not (0<=u<n and 0<=v<n):raise ValueError('invalid edge')
        cs.extend([-(u*k+i+1),-(v*k+i+1)] for i in range(k))
    out=solve(cs,n*k,**opts);color=None
    if out[0]=='SAT':
        color=[next(i for i in range(k) if out[1][v*k+i+1]) for v in range(n)]
        if not all(color[u]!=color[v] for u,v in edges):raise AssertionError('invalid coloring')
    return dict(coloring=color,n=n*k,clauses=cs,result=result_record(out))


def native_gi_check(path,clauses,n,budget=100000):
    """Optional cross-check using the owner's original Agent GI 11 file.
    Native verdict is independent evidence, not an asymptotic proof.
    Only load a trusted local Python file (import executes its code).
    """
    import importlib.util
    spec=importlib.util.spec_from_file_location('cornfield_native_gi',path)
    if spec is None or spec.loader is None:raise ValueError('invalid kernel path')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    job=dict(kind='sat',n=n,clauses=[list(c) for c in clauses],budget=budget)
    report=mod.solve_job(job)
    if not mod.verify_report(report,job):raise AssertionError('native GI report rejected')
    return report


def selftest_v2():
    rng=random.Random(20261204);count=Counter();started=time.perf_counter()
    for n in range(9):
        for j in range(160):
            cs=[]
            for _ in range(rng.randrange(24)):
                xs=rng.sample(range(1,n+1),rng.randrange(min(n,4)+1) if j%5==0 or not n else rng.randrange(1,min(n,4)+1))
                cs.append(tuple(x if rng.randrange(2) else -x for x in xs))
            truth=any(verify(cs,n,dict(enumerate(a,1))) for a in itertools.product((False,True),repeat=n))
            for spectral in (True,False):
                out=solve(cs,n,prestage=False,spectral=spectral)
                assert out[0]==('SAT' if truth else 'UNSAT') and verify_record(cs,n,result_record(out)),(n,cs,out)
                count[out[0]]+=1
    hard=[(1,2,3),(1,2,-3),(1,-2,3),(1,-2,-3),(-1,4,5),(-1,4,-5),(-1,-4,5),(-1,-4,-5)]
    out=solve(hard,5,prestage=False,spectral=False);assert out[0]=='UNSAT'
    import copy
    rec=copy.deepcopy(result_record(out));rec['stats']['proof']['nodes'][-1]['rule']='closure'
    assert not verify_record(hard,5,rec)
    assert solve(hard,5,prestage=False,max_nodes=0)[0]=='UNKNOWN'
    graph=graph_coloring(4,list(itertools.combinations(range(4),2)),3,prestage=False)
    assert graph['result']['verdict']=='UNSAT' and verify_record(graph['clauses'],graph['n'],graph['result'])
    graph=graph_coloring(4,list(itertools.combinations(range(4),2)),4,prestage=False)
    assert graph['result']['verdict']=='SAT' and verify_record(graph['clauses'],graph['n'],graph['result'])
    # Identical independent residuals must reuse an exact canonical witness.
    cs=[tuple(x+3*i if x>0 else x-3*i for x in c) for i in range(20) for c in [(1,2,3),(-1,-2,-3)]]
    out=solve(cs,60,prestage=False);assert out[0]=='SAT' and out[3].get('cache_hits',0)>=19
    with tempfile.TemporaryDirectory() as d:
        ledger=EvidenceLedger(Path(d)/'ledger.json');ledger.append(hard,5,solve(hard,5,prestage=False));assert ledger.find(hard,5)['verdict']=='UNSAT'
    return dict(version=VERSION,formulas=1440,exhaustive_comparisons=sum(count.values()),counts=dict(count),mutation='PASS',budget='PASS',graph='PASS',reuse='PASS',ledger='PASS',seconds=time.perf_counter()-started)


def benchmark_v2(seed=20261205):
    rng=random.Random(seed);rows=[]
    master_seed=seed
    def run(family,n,cs,truth=None):
        seed=rng.randrange(2**31);rng.shuffle(cs);row=dict(family=family,n=n,m=len(cs),seed=seed,expected=truth)
        # V1 and V2 full pipeline, plus isolated V2 ablations.
        for name,fn in [('v1',lambda:solve_v1(cs,n,seed,max_nodes=2500,restarts=1,steps=150)),
            ('v2',lambda:solve(cs,n,seed,max_nodes=2500,restarts=1,steps=150)),
            ('spectral',lambda:solve(cs,n,prestage=False,max_nodes=2500)),
            ('frequency',lambda:solve(cs,n,prestage=False,max_nodes=2500,spectral=False)),
            ('no_cache',lambda:solve(cs,n,prestage=False,max_nodes=2500,reuse=False))]:
            t=time.perf_counter();out=fn();elapsed=time.perf_counter()-t
            if out[0]!='UNKNOWN':
                assert verify_record(cs,n,result_record(out))
                if truth:assert out[0]==truth
            row[name]=dict(verdict=out[0],seconds=elapsed,nodes=out[3].get('exact_nodes_total',out[3].get('nodes',0)),
               cache_hits=out[3].get('cache_hits',0),probes=out[3].get('probe_calls',0),learned=out[3].get('learned_units',0))
        assert len({v['verdict'] for v in row.values() if isinstance(v,dict)}-{'UNKNOWN'})<=1
        rows.append(row)
    for n in (24,36,48):
        for _ in range(8):
            cs=[tuple(v if rng.randrange(2) else -v for v in rng.sample(range(1,n+1),3)) for j in range(round(4.26*n))]
            run('random3',n,cs)
    # Repeated residual shapes, independently satisfiable by construction.
    for k in (8,16,32):
        for trial in range(4):
            cs=[tuple(x+3*i if x>0 else x-3*i for x in c) for i in range(k) for c in [(1,2,3),(-1,-2,-3),(1,-2,3),(-1,2,-3)]]
            run('repeated_components',3*k,cs,'SAT')
    # Connected Horn chains with long clauses; SAT/UNSAT alternating.
    for n in (30,60,120):
        for j in range(4):
            cs=[(1,),(2,)]+[(-i,-(i+1),i+2) for i in range(1,n-1)]
            if j%2:cs.append((-n,))
            run('horn_chain',n,cs,'UNSAT' if j%2 else 'SAT')
    # Pigeonhole: no hidden structure labels supplied to engine.
    for holes in (3,4,5):
        for pigeons in (holes,holes+1):
            cs=[tuple(i*holes+j+1 for j in range(holes)) for i in range(pigeons)]
            cs += [(-(i*holes+j+1),-(a*holes+j+1)) for j in range(holes) for i,a in itertools.combinations(range(pigeons),2)]
            run('pigeonhole',pigeons*holes,cs,'SAT' if pigeons<=holes else 'UNSAT')
    summary={}
    for family in sorted({r['family'] for r in rows}|{'all'}):
        group=[r for r in rows if family=='all' or r['family']==family]
        summary[family]={name:dict(decisions=sum(r[name]['verdict']!='UNKNOWN' for r in group),seconds=sum(r[name]['seconds'] for r in group),nodes=sum(r[name]['nodes'] for r in group),cache_hits=sum(r[name]['cache_hits'] for r in group),probes=sum(r[name]['probes'] for r in group),learned=sum(r[name]['learned'] for r in group)) for name in ('v1','v2','spectral','frequency','no_cache')}
    return dict(version=VERSION,seed=master_seed,cases=len(rows),node_budget=2500,local_flip_budget=150,summary=summary,rows=rows)


def main_v2():
    p=argparse.ArgumentParser(description='CornfieldLabs Computational Architecture '+VERSION)
    sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('selftest');b=sub.add_parser('benchmark');b.add_argument('--out');b.add_argument('--seed',type=int,default=20261205)
    s=sub.add_parser('solve');s.add_argument('cnf');s.add_argument('--out');s.add_argument('--ledger');s.add_argument('--max-nodes',type=int);s.add_argument('--seed',type=int,default=0);s.add_argument('--steps',type=int,default=1000);s.add_argument('--restarts',type=int,default=4);s.add_argument('--no-spectral',action='store_true');s.add_argument('--no-cache',action='store_true');s.add_argument('--no-prestage',action='store_true')
    v=sub.add_parser('verify');v.add_argument('cnf');v.add_argument('result')
    g=sub.add_parser('gi-check');g.add_argument('cnf');g.add_argument('--kernel',required=True);g.add_argument('--budget',type=int,default=100000);g.add_argument('--out')
    args=p.parse_args()
    if args.cmd=='selftest':data=selftest_v2()
    elif args.cmd=='benchmark':data=benchmark_v2(args.seed)
    else:
        n,cs=read_dimacs(args.cnf)
        if args.cmd=='verify':
            ok=verify_record(cs,n,json.loads(Path(args.result).read_text()));print(json.dumps({'verified':ok}));raise SystemExit(0 if ok else 1)
        if args.cmd=='gi-check':data=native_gi_check(args.kernel,cs,n,args.budget)
        else:
            ledger=EvidenceLedger(args.ledger) if args.ledger else None
            data=ledger.find(cs,n) if ledger else None
            if data is None:
                result=solve(cs,n,seed=args.seed,max_nodes=args.max_nodes,restarts=args.restarts,steps=args.steps,spectral=not args.no_spectral,reuse=not args.no_cache,prestage=not args.no_prestage)
                data=result_record(result)
                if ledger:ledger.append(cs,n,result)
    output=json.dumps(data,indent=2)
    if getattr(args,'out',None):Path(args.out).write_text(output+'\n')
    print(output)

if __name__=='__main__':main_v2()
'''

# ===========================================================================
# omega-v1: Affine obstruction projection and fusion
# ===========================================================================
MANIFEST['omega-v1'] = {'filename': 'jones_nonlinear_omega_closure.py', 'description': 'Affine obstruction projection and fusion', 'dependencies': (), 'sha256': '497fa2b5b1dcd5e51045eff0d9d7148ec0ff231d397da38d7deb63bf0cb61448', 'bytes': 16577}
SOURCES['omega-v1'] = r'''#!/usr/bin/env python3
# Jones Nonlinear Omega Closure V1, compact executable transcription
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Exact affine obstruction projection; no universal polynomial bound claimed.
import argparse, itertools, json, random, time
from collections import defaultdict, Counter
from fractions import Fraction

class BudgetExceeded(Exception): pass
class Accounting:
    def __init__(self,max_width=None,max_pairs=None):
        self.max_width=max_width; self.max_pairs=max_pairs
        for v in (max_width,max_pairs):
            if v is not None and (type(v) is not int or v<0): raise ValueError('invalid budget')
        for k in ('pair_interactions','affine_reductions','row_xors','containment_tests','fusions','absorptions','duplicates','inconsistent_flats','coordinate_previews','max_raw_width','max_committed_width'): setattr(self,k,0)
        self.started=time.perf_counter()
    def pair(self):
        if self.max_pairs is not None and self.pair_interactions>=self.max_pairs: raise BudgetExceeded('pair budget')
        self.pair_interactions+=1
    def width(self,w):
        self.max_raw_width=max(self.max_raw_width,w)
        if self.max_width is not None and w>self.max_width: raise BudgetExceeded('width budget')
    def commit(self,w):
        self.max_committed_width=max(self.max_committed_width,w); self.width(w)
    def report(self):
        return dict({k:v for k,v in vars(self).items() if k!='started'},elapsed_seconds=time.perf_counter()-self.started)

def parity(v): return v.bit_count()&1

def bits(mask):
    while mask:
        b=mask&-mask; yield b; mask^=b

def validate_cnf(clauses,n):
    if type(n) is not int or n<0: raise ValueError('invalid n')
    out=[]
    for c in clauses:
        c=tuple(c)
        if any(type(l) is not int or not 1<=abs(l)<=n for l in c): raise ValueError('invalid literal')
        out.append(tuple(sorted(set(c))))
    return tuple(out)

def bits_to_model(x,n): return [(x>>i)&1 for i in range(n)]
def verify_model(cs,n,model):
    return isinstance(model,(list,tuple)) and len(model)==n and all(type(v) is int and v in (0,1) for v in model) and all(any(model[abs(l)-1]==int(l>0) for l in c) for c in cs)

def canonical_flat(rows,a=None):
    if a: a.affine_reductions+=1
    piv={}
    for mask,rhs in rows:
        if type(mask) is not int or mask<0 or rhs not in (0,1): raise ValueError('invalid row')
        for p in sorted(piv,reverse=True):
            if mask&(1<<p):
                m,r=piv[p]; mask^=m; rhs^=r
                if a: a.row_xors+=1
        if not mask:
            if rhs:
                if a: a.inconsistent_flats+=1
                return None
            continue
        p=mask.bit_length()-1
        for q,(m,r) in list(piv.items()):
            if m&(1<<p):
                piv[q]=(m^mask,r^rhs)
                if a: a.row_xors+=1
        piv[p]=(mask,rhs)
    return tuple(piv[p] for p in sorted(piv,reverse=True))

def affine_support(f):
    s=0
    for m,_ in f:s|=m
    return s

def affine_contains_point(f,x): return all(parity(m&x)==r for m,r in f)
def affine_subset(inner,outer,a=None):
    if a:a.containment_tests+=1
    if len(inner)<len(outer):return False
    for m,r in outer:
        for q,s in inner:
            if m&(1<<(q.bit_length()-1)):
                m^=q;r^=s
                if a:a.row_xors+=1
        if m or r:return False
    return True

def geometry_contains_point(g,x):return any(affine_contains_point(f,x) for f in g)
def geometry_support(g):
    s=0
    for f in g:s|=affine_support(f)
    return s

def cnf_to_geometry(cs,n,a=None):
    g=set()
    for c in validate_cnf(cs,n):
        if any(-l in c for l in c):continue
        f=canonical_flat(((1<<(abs(l)-1),int(l<0)) for l in c),a)
        if f in g and a:a.duplicates+=1
        g.add(f)
        if a:a.width(len(g))
    return tuple(sorted(g))

def affine_signature(f):return tuple(m for m,_ in f)
def parallel_fusion(l,r,a=None):
    if l==r:return l
    if affine_signature(l)!=affine_signature(r):return None
    i=next(i for i,(x,y) in enumerate(zip(l,r)) if x[1]!=y[1]); m,b=l[i]
    rows=[]
    for j,((q,c),(_,d)) in enumerate(zip(l,r)):
        if i==j:continue
        if c!=d:
            rows.append((q^m,c^b))
            if a:a.row_xors+=1
        else:rows.append((q,c))
    f=canonical_flat(rows,a)
    assert f is not None and len(f)==len(l)-1
    if a:a.fusions+=1
    return f

def compress_geometry(g,a=None):
    material=[f for f in g if f is not None]; cur=set(material)
    if a:a.duplicates+=len(material)-len(cur);a.width(len(cur))
    if () in cur:return ((),)
    while True:
        retained=[]
        for f in sorted(cur,key=lambda f:(len(f),f)):
            if any(len(e)<len(f) and affine_subset(f,e,a) for e in retained):
                if a:a.absorptions+=1
            else:retained.append(f)
        cur=set(retained); groups=defaultdict(list)
        for f in sorted(cur):groups[affine_signature(f)].append(f)
        pair=next((groups[s][:2] for s in sorted(groups) if len(groups[s])>=2),None)
        if pair is None:return tuple(sorted(cur))
        l,r=pair;f=parallel_fusion(l,r,a);cur.remove(l);cur.remove(r);cur.add(f)
        if f==():return ((),)
        if a:a.width(len(cur))

def guarded_decomposition(f,t,a=None):
    b=1<<t; selected=next(((m,r) for m,r in f if m&b),None)
    if selected is None:return False,f,0,0
    m,r=selected; rows=[]
    for q,s in f:
        if (q,s)==selected:continue
        if q&b:
            q^=m;s^=r
            if a:a.row_xors+=1
        rows.append((q,s))
    g=canonical_flat(rows,a);assert g is not None
    return True,g,m^b,r

def omega_eliminate(g,t,a=None):
    independent=set();dep=[]
    for f in g:
        d=guarded_decomposition(f,t,a)
        if d[0]:dep.append(d)
        else:independent.add(d[1])
    out=set(independent); interactions=0
    if a:a.width(len(out))
    for l,r in itertools.combinations(dep,2):
        interactions+=1
        if a:a.pair()
        m=l[2]^r[2];b=1^l[3]^r[3]
        if m==0 and b==1:continue
        f=canonical_flat(l[1]+r[1]+((m,b),),a)
        if f is None:continue
        if f in out and a:a.duplicates+=1
        out.add(f)
        if a:a.width(len(out))
        if f==():break
    raw=len(out); projected=compress_geometry(out,a)
    assert not geometry_support(projected)&(1<<t)
    return projected,dict(coordinate=t+1,input_width=len(g),dependent_width=len(dep),independent_width=len(independent),raw_width=raw,output_width=len(projected),interactions=interactions,universal=() in projected)

def dependency_components(g):
    parent={}
    def find(x):
        parent.setdefault(x,x)
        while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
        return x
    for f in g:
        bs=[b.bit_length()-1 for b in bits(affine_support(f))]
        if bs:
            root=find(bs[0])
            for b in bs[1:]:parent[find(b)]=root
    groups=defaultdict(list)
    for b in sorted(parent):groups[find(b)].append(b)
    return sorted(map(tuple,groups.values()),key=lambda c:(len(c),c))

def integrated_hinge(g):return sum((Fraction(1,1<<(2*len(f)+1)) for f in g),Fraction(0))
def spectral_diagnostics(g):
    q=[Fraction(1,1<<len(f)) for f in g]
    return dict(rank_distribution=dict(Counter(map(len,g))),volume_distribution={str(k):v for k,v in Counter(q).items()},hinge_profile={str(a):str(sum((max(x-a,0) for x in q),Fraction(0))) for a in map(Fraction,[0,Fraction(1,64),Fraction(1,32),Fraction(1,16),Fraction(1,8),Fraction(1,4),Fraction(1,2),1])},integrated_hinge=str(integrated_hinge(g)))
def select_coordinate(g,a,policy):
    comps=dependency_components(g);best=None
    for t in comps[0]:
        a.coordinate_previews+=1;p,s=omega_eliminate(g,t,a)
        if policy=='spectral':score=Fraction(len(p))+Fraction(s['interactions'],4)+Fraction(sum(map(len,p)),16)+integrated_hinge(p)-Fraction(s['raw_width']-s['output_width'],8)
        elif policy=='width':score=Fraction(len(p))
        elif policy=='interactions':score=Fraction(s['interactions'])
        elif policy=='first':score=Fraction(t)
        else:raise ValueError('unknown policy')
        key=(score,len(p),t)
        if best is None or key<best[0] or () in p:best=(key,t,p,s)
        if () in p or policy=='first':break
    key,t,p,s=best;s['selection_score']=str(key[0]);s['component_dimensions']=list(map(len,comps));return t,p,s

def verify_unsat_certificate(cs,n,cert):
    if not isinstance(cert,dict) or cert.get('type')!='omega_elimination':return False
    order=cert.get('order')
    if not isinstance(order,list) or any(type(t) is not int or not 1<=t<=n for t in order) or len(order)!=len(set(order)):return False
    g=compress_geometry(cnf_to_geometry(cs,n))
    for t in order:
        if () in g:return True
        if not g or not geometry_support(g)&(1<<(t-1)):return False
        g,_=omega_eliminate(g,t-1)
    return () in g

def verify_result(cs,n,result):
    return verify_model(cs,n,result.get('model')) if result.get('verdict')=='SAT' else result.get('verdict')=='UNSAT' and verify_unsat_certificate(cs,n,result.get('certificate'))

def solve(clauses,n,policy='spectral',max_width=None,max_pairs=None,diagnostics=True):
    cs=validate_cnf(clauses,n); a=Accounting(max_width,max_pairs);hist=[];ledger=[];order=[];widths=[]
    def result(verdict,**kw):return dict(verdict=verdict,elimination_order=order,width_history=widths,ledger=ledger,statistics=a.report(),**kw)
    try:
        g=compress_geometry(cnf_to_geometry(cs,n,a),a);a.commit(len(g));widths.append(len(g))
        while True:
            if not g:
                x=0
                for t,old in reversed(hist):
                    b=1<<t;x&=~b
                    if geometry_contains_point(old,x):x|=b
                    assert not geometry_contains_point(old,x)
                model=bits_to_model(x,n);assert verify_model(cs,n,model)
                return result('SAT',model=model,verified=True)
            if () in g:
                cert=dict(type='omega_elimination',order=order[:]);assert verify_unsat_certificate(cs,n,cert)
                return result('UNSAT',model=None,verified=True,certificate=cert)
            t,p,s=select_coordinate(g,a,policy);hist.append((t,g));order.append(t+1);g=p;a.commit(len(g));widths.append(len(g));s['step']=len(order)
            if diagnostics:s['spectral']=spectral_diagnostics(g)
            ledger.append(s);assert len(order)<=n
    except BudgetExceeded as e:return result('UNKNOWN',model=None,verified=False,reason=str(e))

def exhaustive_reference(cs,n):
    for x in range(1<<n):
        if all(any(((x>>(abs(l)-1))&1)==int(l>0) for l in c) for c in cs):return 'SAT'
    return 'UNSAT'

def random_cnf(n,m,width=3,seed=0):
    r=random.Random(seed);return [[v if r.getrandbits(1) else -v for v in r.sample(range(1,n+1),width)] for _ in range(m)]
def parity_constraint(vs,target):return [[v if x==0 else -v for v,x in zip(vs,xs)] for xs in itertools.product((0,1),repeat=len(vs)) if sum(xs)%2!=target]
def parity_system(n,equations,seed=0,contradiction=False):
    r=random.Random(seed);hidden=[r.getrandbits(1) for _ in range(n)];cs=[];rows=[]
    for _ in range(equations):
        vs=sorted(r.sample(range(1,n+1),3));b=sum(hidden[v-1] for v in vs)%2;rows.append((vs,b));cs+=parity_constraint(vs,b)
    if contradiction:
        vs,b=rows[0];cs+=parity_constraint(vs,b^1)
    return cs

def pigeonhole(p,h):
    cs=[[i*h+j+1 for j in range(h)] for i in range(p)]
    for i in range(p):cs.extend([-i*h-j-1,-i*h-k-1] for j,k in itertools.combinations(range(h),2))
    for j in range(h):cs.extend([-i*h-j-1,-k*h-j-1] for i,k in itertools.combinations(range(p),2))
    return cs,p*h

def independent_components(k,d,seed):
    cs=[]
    for i in range(k):cs.extend([((abs(l)+i*d) if l>0 else -(abs(l)+i*d)) for l in c] for c in random_cnf(d,2*d,min(3,d),seed+i))
    return cs,k*d

def graph_coloring(v,edges,k):
    cs=[[i*k+j+1 for j in range(k)] for i in range(v)]
    for i in range(v):cs.extend([-i*k-j-1,-i*k-l-1] for j,l in itertools.combinations(range(k),2))
    for i,j in edges:cs.extend([-i*k-l-1,-j*k-l-1] for l in range(k))
    return cs,v*k

POLICIES=('spectral','width','interactions','first')
def selftest(trials=400,seed=20261201):
    r=random.Random(seed);checks=Counter();start=time.perf_counter()
    for _ in range(200):
        n=r.randint(1,7);rows=[(r.randrange(1<<n),r.getrandbits(1)) for _ in range(r.randint(0,10))];f=canonical_flat(rows)
        for x in range(1<<n):
            assert (f is not None and affine_contains_point(f,x))==all(parity(m&x)==b for m,b in rows);checks['canonical_point_checks']+=1
        r.shuffle(rows);assert canonical_flat(rows)==f
    for _ in range(200):
        n=r.randint(1,7);f=None
        while not f:f=canonical_flat([(r.randrange(1,1<<n),r.getrandbits(1)) for _ in range(r.randint(1,n))])
        diff=r.randrange(1,1<<len(f));g=tuple((m,b^((diff>>i)&1)) for i,(m,b) in enumerate(f));h=parallel_fusion(f,g)
        for x in range(1<<n):assert affine_contains_point(h,x)==(affine_contains_point(f,x) or affine_contains_point(g,x));checks['fusion_point_checks']+=1
    for _ in range(300):
        n=r.randint(1,7);g=[canonical_flat([(r.randrange(1<<n),r.getrandbits(1)) for _ in range(r.randint(0,n+1))]) for _ in range(r.randint(0,12))];g=[f for f in g if f is not None];h=compress_geometry(g);t=r.randrange(n);p,_=omega_eliminate(h,t)
        for x in range(1<<n):
            assert geometry_contains_point(g,x)==geometry_contains_point(h,x);checks['compression_point_checks']+=1
            if not x&(1<<t):assert geometry_contains_point(p,x)==(geometry_contains_point(g,x) and geometry_contains_point(g,x|(1<<t)));checks['projection_point_checks']+=1
    cases=[([],0),([[]],0),([],3),([[1,-1]],1),([[1],[-1]],1),([[1],[2]],2),([[1,1]],1),([[1,-2],[-1,2]],2),([[1,2],[1,-2],[-1,2],[-1,-2]],2)]
    # Include many nonempty-clause cases so easy empty clauses cannot dominate tests.
    for i in range(trials):
        n=r.randint(1,8);cs=[]
        for _ in range(r.randint(0,5*n)):
            vs=r.sample(range(1,n+1),r.randint(0 if i%4==0 else 1,min(4,n)));cs.append([v if r.getrandbits(1) else -v for v in vs])
        cases.append((cs,n))
    for cs,n in cases:
        expected=exhaustive_reference(cs,n)
        for policy in POLICIES:
            res=solve(cs,n,policy,diagnostics=False);assert res['verdict']==expected and verify_result(cs,n,res);checks['formula_checks']+=1;checks[expected]+=1
    for n in range(3,9):
        for bad in (False,True):
            cs=parity_system(n,2*n,n,bad);res=solve(cs,n,diagnostics=False);assert res['verdict']==('UNSAT' if bad else 'SAT') and verify_result(cs,n,res);checks['formula_checks']+=1
    assert solve([[1,2],[-1,2]],2,max_width=0)['verdict']=='UNKNOWN'
    assert not verify_unsat_certificate([[1,2]],2,dict(type='omega_elimination',order=[1,2]))
    assert not verify_result([[1]],1,dict(verdict='SAT',model=[0]))
    return dict(status='PASS',**checks,elapsed_seconds=time.perf_counter()-start)

def read_dimacs(filename):
    n=None;cs=[];c=[];m=None
    for line in open(filename,encoding='utf8'):
        line=line.strip()
        if not line or line.startswith('c'):continue
        if line.startswith('%'):break
        if line.startswith('p'):
            p,fmt,n,m=line.split();assert fmt=='cnf';n=int(n);m=int(m);continue
        for tok in line.split():
            l=int(tok)
            if l:c.append(l)
            else:cs.append(c);c=[]
    if n is None or c or len(cs)!=m:raise ValueError('invalid DIMACS')
    return validate_cnf(cs,n),n

def main():
    p=argparse.ArgumentParser();p.add_argument('command',choices=['selftest','solve','verify']);p.add_argument('filename',nargs='?');p.add_argument('result',nargs='?');p.add_argument('--policy',choices=POLICIES,default='spectral');p.add_argument('--max-width',type=int);p.add_argument('--max-pairs',type=int);p.add_argument('--trials',type=int,default=400);p.add_argument('--out');a=p.parse_args()
    if a.command=='selftest':r=selftest(a.trials)
    else:
        cs,n=read_dimacs(a.filename)
        if a.command=='solve':r=solve(cs,n,a.policy,a.max_width,a.max_pairs)
        else:r=dict(verified=verify_result(cs,n,json.load(open(a.result))))
    s=json.dumps(r,indent=2);print(s)
    if a.out:open(a.out,'w').write(s+'\n')
if __name__=='__main__':main()
'''

# ===========================================================================
# omega-v2: Factorized decision diagrams
# ===========================================================================
MANIFEST['omega-v2'] = {'filename': 'jones_factorized_geometry.py', 'description': 'Factorized decision diagrams', 'dependencies': (), 'sha256': '9b0d8ab075e1c809fa596db274cc723e7c4131bc136ad8c6fc7fb72e8af27dd5', 'bytes': 12601}
SOURCES['omega-v2'] = r'''#!/usr/bin/env python3
# Jones Nonlinear Omega Closure V2: Factorized Geometry
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Standalone implementation of standard ordered binary decision diagrams
# and existential bucket elimination; no third-party solver code imported.
# Complement of the forbidden union is represented as a product of factors.
# Exact projection: exists_t (A(y) AND G(t,y)) = A(y) AND exists_t G(t,y).
# No universal polynomial bound is claimed. Ordering and intermediate DAG
# size can be exponential. Optional limits return UNKNOWN, never UNSAT.
import argparse
import json
import random
import time

class Budget(Exception):
    pass


def normalize(clauses, n):
    if type(n) is not int or n < 0:
        raise ValueError('invalid variable count')
    result = []
    for clause in clauses:
        c = tuple(clause)
        if any(type(l) is not int or not 1 <= abs(l) <= n for l in c):
            raise ValueError('invalid literal')
        result.append(tuple(sorted(set(c))))
    return tuple(result)


def verify_model(cs, n, model):
    return (isinstance(model, list) and len(model) == n
            and all(type(b) is int and b in (0, 1) for b in model)
            and all(any(model[abs(l)-1] == int(l > 0) for l in c) for c in cs))


class Diagram:
    def __init__(self, n, order=None, max_nodes=None, max_work=None):
        self.order = tuple(range(1, n+1) if order is None else order)
        if len(self.order) != n or set(self.order) != set(range(1, n+1)):
            raise ValueError('order must be a permutation')
        for limit in (max_nodes, max_work):
            if limit is not None and (type(limit) is not int or limit < 0):
                raise ValueError('invalid budget')
        self.level = {v:i for i,v in enumerate(self.order)}
        self.nodes = [None, None]  # terminal 0 and 1
        self.supports = [0, 0]
        self.unique = {}
        self.memo = {}
        self.project_memo = {}
        self.max_nodes, self.max_work = max_nodes, max_work
        self.work = 0
        self.cache_hits = 0

    def tick(self):
        if self.max_work is not None and self.work >= self.max_work:
            raise Budget('operation budget')
        self.work += 1

    def mk(self, v, lo, hi):
        self.tick()
        if lo == hi:
            return lo
        key = (v, lo, hi)
        if key in self.unique:
            self.cache_hits += 1
            return self.unique[key]
        if self.max_nodes is not None and len(self.nodes)-2 >= self.max_nodes:
            raise Budget('allocated DAG node budget')
        u = len(self.nodes)
        self.unique[key] = u
        self.nodes.append(key)
        self.supports.append((1 << (v-1)) | self.supports[lo] | self.supports[hi])
        return u

    def apply(self, op, a, b):
        self.tick()
        if a > b:
            a, b = b, a
        if a == b:
            return a
        if op == 'and':
            if a == 0: return 0
            if a == 1: return b
        elif op == 'or':
            if a == 0: return b
            if a == 1: return 1
        else:
            raise ValueError('unknown operation')
        key = (op, a, b)
        if key in self.memo:
            self.cache_hits += 1
            return self.memo[key]
        va, al, ah = self.nodes[a]
        vb, bl, bh = self.nodes[b]
        v = min((va, vb), key=self.level.__getitem__)
        if va != v: al = ah = a
        if vb != v: bl = bh = b
        result = self.mk(v, self.apply(op, al, bl), self.apply(op, ah, bh))
        self.memo[key] = result
        return result

    def exists(self, u, v):
        self.tick()
        if not self.supports[u] & (1 << (v-1)):
            return u
        key = (u, v)
        if key in self.project_memo:
            self.cache_hits += 1
            return self.project_memo[key]
        w, lo, hi = self.nodes[u]
        if w == v:
            out = self.apply('or', lo, hi)
        else:
            out = self.mk(w, self.exists(lo, v), self.exists(hi, v))
        self.project_memo[key] = out
        return out

    def clause(self, c):
        u = 0
        for l in sorted(c, key=lambda l: self.level[abs(l)], reverse=True):
            # Tautologies handled before calling this method.
            u = self.mk(abs(l), u if l > 0 else 1, 1 if l > 0 else u)
        return u

    def evaluate(self, u, assignment):
        while u > 1:
            self.tick()
            v, lo, hi = self.nodes[u]
            u = hi if assignment & (1 << (v-1)) else lo
        return u

    def reachable(self, roots):
        seen = set()
        stack = list(roots)
        while stack:
            self.tick()
            u = stack.pop()
            if u < 2 or u in seen:
                continue
            seen.add(u)
            _, lo, hi = self.nodes[u]
            stack.extend((lo, hi))
        return len(seen)

    def combine(self, roots):
        roots = sorted(set(roots), key=lambda u: (self.supports[u].bit_count(), u))
        u = 1
        for r in roots:
            u = self.apply('and', u, r)
            if not u: break
        return u


def solve(clauses, n, order=None, eliminate=None, max_nodes=None, max_work=None, partial=False):
    """Factorized exact existential elimination. partial=True keeps the projected DAG.
    With a full solve, SAT yields a checked model, UNSAT yields replay settings.
    The optional partial result is not a decision about arbitrary assignments.
    """
    cs = normalize(clauses, n)
    d = Diagram(n, order, max_nodes, max_work)
    if eliminate is not None:
        eliminate = tuple(eliminate)
        if len(set(eliminate)) != len(eliminate) or not set(eliminate) <= set(d.order):
            raise ValueError('invalid elimination sequence')
        if not partial and len(eliminate) != n:
            raise ValueError('full solve requires all variables in sequence')
    start = time.perf_counter()
    factors = set()
    history = []
    ledger = []
    peak_live = 0
    def result(verdict, **kwargs):
        return dict(verdict=verdict, order=list(d.order), elimination=[v for v,_ in history],
                    peak_live_nodes=peak_live, allocated_nodes=len(d.nodes)-2,
                    apply_cache_entries=len(d.memo), projection_cache_entries=len(d.project_memo),
                    cache_hits=d.cache_hits, work=d.work, elapsed_seconds=time.perf_counter()-start,
                    ledger=ledger, **kwargs)
    try:
        for c in cs:
            if any(-l in c for l in c): continue
            u = d.clause(c)
            if u != 1: factors.add(u)
        peak_live = d.reachable(factors)
        remaining = set(d.order)
        while remaining and 0 not in factors and factors:
            if eliminate is not None:
                if len(history) == len(eliminate): break
                v = eliminate[len(history)]
            else:
                # Min support-union width; count every factor inspection.
                def cost(v):
                    mask = 1 << (v-1)
                    union = 0
                    count = 0
                    for u in factors:
                        d.tick()
                        if d.supports[u] & mask:
                            union |= d.supports[u]
                            count += 1
                    return union.bit_count(), count, d.level[v]
                v = min(remaining, key=cost)
            remaining.remove(v)
            bit = 1 << (v-1)
            bucket = set()
            for u in factors:
                d.tick()
                if d.supports[u] & bit: bucket.add(u)
            g = d.combine(bucket)
            p = d.exists(g, v)
            assert not d.supports[p] & bit
            factors -= bucket
            if p != 1: factors.add(p)
            history.append((v, g))
            live = d.reachable(factors)
            peak_live = max(peak_live, live)
            ledger.append(dict(variable=v, factors=len(factors), bucket_size=len(bucket),
                               live_nodes=live, allocated_nodes=len(d.nodes)-2))
        if partial:
            root = d.combine(factors)
            live = d.reachable([root])
            peak_live = max(peak_live, live)
            return result('PROJECTED', projected_nodes=live, terminal=root if root < 2 else None), d, root
        if 0 in factors:
            # Recompute by replay using the recorded prefix, completed arbitrarily.
            prefix = [v for v,_ in history]
            return result('UNSAT', model=None, certificate=dict(order=list(d.order),
                eliminate=prefix+[v for v in d.order if v not in prefix]))
        assert not factors
        x = 0
        for v, g in reversed(history):
            if not d.evaluate(g, x): x |= 1 << (v-1)
            assert d.evaluate(g, x)
        model = [(x >> i)&1 for i in range(n)]
        if not verify_model(cs, n, model): raise AssertionError('model mismatch')
        return result('SAT', model=model)
    except Budget as e:
        out = result('UNKNOWN', reason=str(e), model=None)
        return (out, d, None) if partial else out


def verify_result(cs, n, result):
    if result['verdict'] == 'SAT': return verify_model(cs, n, result['model'])
    if result['verdict'] != 'UNSAT': return False
    cert = result['certificate']
    return solve(cs, n, order=cert['order'], eliminate=cert['eliminate'])['verdict'] == 'UNSAT'


def selector(k):
    cs = [list(range(2*k+1, 3*k+1))]
    for i in range(k): cs += [[-(2*k+i+1), 2*i+1], [-(2*k+i+1), 2*i+2]]
    return cs, 3*k


def layout(k, good=True):
    if good:
        return [v for i in range(k) for v in (2*k+i+1, 2*i+1, 2*i+2)]
    return list(range(2*k+1,3*k+1))+list(range(1,2*k+1,2))+list(range(2,2*k+1,2))


def selftest(trials=500, seed=20261202):
    r = random.Random(seed)
    checks = projections = 0
    for i in range(trials):
        n = r.randrange(0, 8)
        cs = [[r.choice((-1,1))*v for v in r.sample(range(1,n+1),r.randint(0 if i%5==0 else min(n,1),min(n,4)))] for _ in range(r.randint(0,4*n+1))]
        order = list(range(1,n+1)); r.shuffle(order)
        truth = any(verify_model(cs,n,[(x>>j)&1 for j in range(n)]) for x in range(1<<n))
        for seq in (None, order):
            res = solve(cs,n,order=order,eliminate=seq)
            assert res['verdict'] == ('SAT' if truth else 'UNSAT') and verify_result(cs,n,res)
            checks += 1
        cut = r.randint(0,n); eliminated = order[:cut]
        out,d,root = solve(cs,n,order=order,eliminate=eliminated,partial=True)
        mask = sum(1<<(v-1) for v in eliminated)
        for x in range(1<<n):
            if x&mask: continue
            expected = any(verify_model(cs,n,[(y>>j)&1 for j in range(n)]) for y in range(1<<n) if y&~mask == x)
            assert d.evaluate(root,x) == expected
            projections += 1
    assert solve([[1]],1,max_nodes=0)['verdict']=='UNKNOWN'
    return dict(status='PASS',formula_checks=checks,projection_point_checks=projections)


def read_dimacs(path):
    n=m=None; cs=[]; c=[]
    with open(path) as f:
        for line in f:
            line=line.strip()
            if not line or line.startswith('c'): continue
            if line.startswith('%'): break
            if line.startswith('p'):
                p,fmt,ns,ms=line.split()
                if fmt!='cnf' or n is not None: raise ValueError('invalid header')
                n,m=int(ns),int(ms);continue
            for tok in line.split():
                l=int(tok)
                if l: c.append(l)
                else: cs.append(c);c=[]
    if n is None or c or len(cs)!=m: raise ValueError('invalid DIMACS')
    return normalize(cs,n),n

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['selftest','solve','verify'])
    p.add_argument('file', nargs='?');p.add_argument('result', nargs='?')
    p.add_argument('--max-nodes',type=int);p.add_argument('--max-work',type=int)
    p.add_argument('--out');a=p.parse_args()
    if a.command=='selftest': out=selftest()
    else:
        cs,n=read_dimacs(a.file)
        if a.command=='solve': out=solve(cs,n,max_nodes=a.max_nodes,max_work=a.max_work)
        else:
            with open(a.result) as f: out=dict(verified=verify_result(cs,n,json.load(f)))
    s=json.dumps(out,indent=2); print(s)
    if a.out:
        with open(a.out,'w') as f: f.write(s+'\n')
'''

# ===========================================================================
# omega-v3: Automatic coordinate layout and adaptive projection
# ===========================================================================
MANIFEST['omega-v3'] = {'filename': 'jones_adaptive_coordinate_geometry_v3.py', 'description': 'Automatic coordinate layout and adaptive projection', 'dependencies': (), 'sha256': 'de3c3bae3611f7ec16a5cda88e2d2fb8c467fe8b966b153fa6f0d1de5fb0b292', 'bytes': 16939}
SOURCES['omega-v3'] = r'''#!/usr/bin/env python3
# Jones Nonlinear Omega Closure V3: Adaptive Coordinate Geometry
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Lineage: Zero Phi, Omega, Traversal Singularity, Geometry of Persistence,
# Jones Spectral Order Cone, Foundations of the Spectral Computer
# DOI: 10.17605/OSF.IO/4VPUF
# Independently implemented extension of V2; standard BDD/bucket mathematics.
# No universal polynomial-time bound. Optional limits return UNKNOWN.
import argparse
import itertools
import json
import random
import time
from collections import defaultdict


class Budget(Exception):
    pass


def normalize(clauses, n):
    if type(n) is not int or n < 0:
        raise ValueError('invalid variable count')
    out = set()
    for c in clauses:
        c = tuple(c)
        if any(type(l) is not int or not 1 <= abs(l) <= n for l in c):
            raise ValueError('invalid literal')
        s = set(c)
        if not any(-l in s for l in s):
            out.add(tuple(sorted(s)))
    return tuple(sorted(out))


def verify_model(cs, n, model):
    return (isinstance(model, list) and len(model) == n
            and all(type(b) is int and b in (0, 1) for b in model)
            and all(any(model[abs(l)-1] == int(l > 0) for l in c) for c in cs))


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()
        mask ^= b


class Meter:
    def __init__(self, max_work):
        self.limit = max_work
        self.work = 0

    def tick(self):
        if self.limit is not None and self.work >= self.limit:
            raise Budget('work budget')
        self.work += 1


def discover_order(cs, n, meter):
    """Weighted locality layout. No solution information is supplied."""
    graph = [defaultdict(int) for _ in range(n+1)]
    for c in cs:
        vs = sorted(map(abs, c))
        w = max(1, 1048576 // max(1, len(vs)-1)**2)
        for a, b in itertools.combinations(vs, 2):
            meter.tick()
            graph[a][b] += w
            graph[b][a] += w
    degree = [sum(g.values()) for g in graph]
    remaining = set(range(1, n+1))
    affinity = [0]*(n+1)
    walk = []
    while remaining:
        def priority(v):
            meter.tick()
            return affinity[v], degree[v], -v
        v = max(remaining, key=priority)
        remaining.remove(v)
        walk.append(v)
        for u, w in graph[v].items():
            meter.tick()
            if u in remaining:
                affinity[u] += w
    natural = list(range(1, n+1))

    def cut_score(order):
        placed = set()
        cut = peak = area = 0
        for v in order:
            for u, w in graph[v].items():
                meter.tick()
                cut += -w if u in placed else w
            placed.add(v)
            peak = max(peak, cut)
            area += cut
        return peak, area

    layouts = [walk, walk[::-1], natural, natural[::-1]]
    scored = [(cut_score(o), i, o) for i, o in enumerate(layouts)]
    score, index, order = min(scored)
    return order, dict(candidate=index, peak_cut=score[0], cut_area=score[1])


class Diagram:
    def __init__(self, order, meter, max_nodes):
        self.order = tuple(order)
        self.level = {v:i for i,v in enumerate(order)}
        self.meter, self.max_nodes = meter, max_nodes
        self.nodes = [None, None]
        self.support = [0, 0]
        self.unique, self.cache = {}, {}
        self.hits = 0

    def mk(self, v, lo, hi):
        self.meter.tick()
        if lo == hi:
            return lo
        key = (v, lo, hi)
        if key in self.unique:
            self.hits += 1
            return self.unique[key]
        if self.max_nodes is not None and len(self.nodes)-2 >= self.max_nodes:
            raise Budget('allocated node budget')
        u = len(self.nodes)
        self.unique[key] = u
        self.nodes.append(key)
        self.support.append((1 << (v-1)) | self.support[lo] | self.support[hi])
        return u

    def apply(self, op, a, b):
        """Iterative exact conjunction/disjunction with shared subgraphs."""
        if op not in ('and', 'or'):
            raise ValueError('invalid operation')
        def key(x, y):
            return op, min(x, y), max(x, y)
        root = key(a, b)
        stack = [(root, None)]
        while stack:
            self.meter.tick()
            k, pending = stack.pop()
            if k in self.cache:
                self.hits += 1
                continue
            _, x, y = k
            if x == y:
                self.cache[k] = x
            elif x == 0:
                self.cache[k] = 0 if op == 'and' else y
            elif x == 1:
                self.cache[k] = y if op == 'and' else 1
            elif pending is not None:
                v, low, high = pending
                self.cache[k] = self.mk(v, self.cache[low], self.cache[high])
            else:
                vx, xl, xh = self.nodes[x]
                vy, yl, yh = self.nodes[y]
                v = min((vx, vy), key=self.level.__getitem__)
                if vx != v: xl = xh = x
                if vy != v: yl = yh = y
                low, high = key(xl, yl), key(xh, yh)
                stack.extend([(k, (v, low, high)), (high, None), (low, None)])
        return self.cache[root]

    def exists(self, root, v):
        """Iterative existential projection of a single coordinate."""
        bit = 1 << (v-1)
        done = {}
        stack = [(root, False)]
        while stack:
            self.meter.tick()
            u, ready = stack.pop()
            if u in done:
                continue
            if not self.support[u] & bit:
                done[u] = u
                continue
            w, lo, hi = self.nodes[u]
            if w == v:
                done[u] = self.apply('or', lo, hi)
            elif ready:
                done[u] = self.mk(w, done[lo], done[hi])
            else:
                stack.extend([(u, True), (hi, False), (lo, False)])
        return done[root]

    def clause(self, c):
        u = 0
        for l in sorted(c, key=lambda l: self.level[abs(l)], reverse=True):
            u = self.mk(abs(l), u if l > 0 else 1, 1 if l > 0 else u)
        return u

    def combine(self, roots):
        u = 1
        for r in sorted(set(roots), key=lambda r: (self.support[r].bit_count(), r)):
            u = self.apply('and', u, r)
            if u == 0: break
        return u

    def split(self, u):
        """Extract forced-coordinate factors without expanding the remainder."""
        out = set()
        while u > 1:
            self.meter.tick()
            v, lo, hi = self.nodes[u]
            if lo == 0:
                out.add(self.mk(v, 0, 1)); u = hi
            elif hi == 0:
                out.add(self.mk(v, 1, 0)); u = lo
            else:
                break
        if u != 1: out.add(u)
        return out

    def evaluate(self, root, assignment):
        while root > 1:
            self.meter.tick()
            v, lo, hi = self.nodes[root]
            root = hi if assignment & (1 << (v-1)) else lo
        return root

    def reachable(self, roots):
        seen = set()
        stack = list(roots)
        while stack:
            self.meter.tick()
            u = stack.pop()
            if u < 2 or u in seen: continue
            seen.add(u)
            stack.extend(self.nodes[u][1:])
        return len(seen)


def choose_coordinate(d, factors):
    """Dynamic support components and minimum prospective bucket width."""
    buckets = defaultdict(set)
    for u in sorted(factors):
        for v in bits(d.support[u]):
            d.meter.tick()
            buckets[v].add(u)
    unseen = set(buckets)
    components = []
    while unseen:
        stack = [min(unseen)]
        group = set()
        visited_roots = set()
        while stack:
            d.meter.tick()
            v = stack.pop()
            if v not in unseen: continue
            unseen.remove(v)
            group.add(v)
            for u in buckets[v]:
                d.meter.tick()
                if u in visited_roots: continue
                visited_roots.add(u)
                stack.extend(bits(d.support[u]))
        components.append(group)
    group = min(components, key=lambda g: (len(g), min(g)))

    def cost(v):
        mask = 0
        for u in buckets[v]:
            d.meter.tick()
            mask |= d.support[u]
        return mask.bit_count(), len(buckets[v]), d.level[v]

    v = min(group, key=cost)
    return v, buckets[v], sorted(map(len, components))


def solve(clauses, n, order=None, eliminate=None, partial=False,
          max_nodes=None, max_work=None):
    """Exact factorized projection. Uncapped by default."""
    cs = normalize(clauses, n)
    for lim in (max_nodes, max_work):
        if lim is not None and (type(lim) is not int or lim < 0):
            raise ValueError('invalid budget')
    if eliminate is not None:
        eliminate = list(eliminate)
        if (any(type(v) is not int or not 1 <= v <= n for v in eliminate)
                or len(set(eliminate)) != len(eliminate)
                or (not partial and len(eliminate) != n)):
            raise ValueError('invalid elimination sequence')
    if partial and eliminate is None:
        raise ValueError('partial projection requires an elimination sequence')
    meter = Meter(max_work)
    start = time.perf_counter()
    d = None
    history, ledger = [], []
    layout = None
    peak = 0

    def report(verdict, **extra):
        return dict(verdict=verdict, order=list(d.order) if d else None,
                    layout=layout, elimination=[v for v, _ in history],
                    peak_live_nodes=peak, allocated_nodes=len(d.nodes)-2 if d else 0,
                    cache_entries=len(d.cache) if d else 0,
                    cache_hits=d.hits if d else 0, work=meter.work,
                    elapsed_seconds=time.perf_counter()-start, ledger=ledger, **extra)
    try:
        if order is None:
            order, layout = discover_order(cs, n, meter)
        else:
            order = list(order)
        if (len(order) != n or any(type(v) is not int for v in order)
                or set(order) != set(range(1, n+1))):
            raise ValueError('invalid layout')
        d = Diagram(order, meter, max_nodes)
        factors = {d.clause(c) for c in cs} - {1}
        live = peak = d.reachable(factors)
        while factors and 0 not in factors:
            if eliminate is not None:
                if len(history) == len(eliminate): break
                v = eliminate[len(history)]
                bit = 1 << (v-1)
                bucket = set()
                for u in factors:
                    meter.tick()
                    if d.support[u] & bit: bucket.add(u)
                dimensions = None
            else:
                v, bucket, dimensions = choose_coordinate(d, factors)
                bit = 1 << (v-1)
            g = d.combine(bucket)
            p = d.exists(g, v)
            if d.support[p] & bit:
                raise AssertionError('projection invariant failed')
            factors.difference_update(bucket)
            factors.update(d.split(p))
            history.append((v, g))
            live = d.reachable(factors)
            peak = max(peak, live)
            ledger.append(dict(variable=v, bucket=len(bucket), factors=len(factors),
                               components=dimensions, live_nodes=live))
        if partial:
            # Keep the product compact until the caller explicitly joins it.
            roots = tuple(sorted(factors))
            return report('PROJECTED', factor_roots=roots,
                          projected_live_nodes=live), d, roots
        if 0 in factors:
            prefix = [v for v, _ in history]
            seq = prefix + [v for v in order if v not in set(prefix)]
            return report('UNSAT', model=None,
                          certificate=dict(order=order, eliminate=seq))
        if factors:
            raise AssertionError('unfinished full solve')
        x = 0
        for v, g in reversed(history):
            if not d.evaluate(g, x): x |= 1 << (v-1)
            if not d.evaluate(g, x):
                raise AssertionError('reconstruction failed')
        model = [(x >> i) & 1 for i in range(n)]
        if not verify_model(cs, n, model):
            raise AssertionError('invalid satisfying assignment')
        return report('SAT', model=model)
    except Budget as error:
        out = report('UNKNOWN', reason=str(error), model=None)
        return (out, d, None) if partial else out


def verify_result(cs, n, result):
    cs = normalize(cs, n)
    if result.get('verdict') == 'SAT':
        return verify_model(cs, n, result.get('model'))
    if result.get('verdict') != 'UNSAT': return False
    try:
        cert = result['certificate']
        return solve(cs, n, order=cert['order'],
                     eliminate=cert['eliminate'])['verdict'] == 'UNSAT'
    except (KeyError, ValueError, TypeError):
        return False


def selector(k):
    cs = [list(range(2*k+1, 3*k+1))]
    for i in range(k):
        cs += [[-(2*k+i+1), 2*i+1], [-(2*k+i+1), 2*i+2]]
    return cs, 3*k


def selftest(trials=200, seed=20261201):
    rng = random.Random(seed)
    projections = 0
    for _ in range(trials):
        n = rng.randrange(8)
        cs = [[rng.choice((-1,1))*v for v in rng.sample(range(1,n+1),
              rng.randint(0,min(4,n)))] for _ in range(rng.randrange(4*n+2))]
        truth = [x for x in range(1<<n) if verify_model(cs,n,
                 [(x>>i)&1 for i in range(n)])]
        out = solve(cs,n)
        assert out['verdict'] == ('SAT' if truth else 'UNSAT')
        assert verify_result(cs,n,out)
        seq = rng.sample(range(1,n+1),rng.randint(0,n))
        _, d, roots = solve(cs,n,eliminate=seq,partial=True)
        mask = sum(1<<(v-1) for v in seq)
        expected = {x & ~mask for x in truth}
        for x in range(1<<n):
            if x & mask: continue
            assert all(d.evaluate(u,x) for u in roots) == (x in expected)
            projections += 1
    assert solve([[1]],1,max_nodes=0)['verdict']=='UNKNOWN'
    assert solve([[1]],1,max_work=0)['verdict']=='UNKNOWN'
    assert not verify_result([[1]],1,dict(verdict='UNSAT',certificate=
                             dict(order=[1],eliminate=[1])))
    return dict(status='PASS', formula_checks=trials, projection_checks=projections)


def read_dimacs(path):
    n = m = None
    cs, c = [], []
    with open(path, encoding='utf-8') as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith('c'): continue
            if s.startswith('%'): break
            if s.startswith('p'):
                _, fmt, ns, ms = s.split()
                if fmt != 'cnf' or n is not None: raise ValueError('invalid header')
                n, m = int(ns), int(ms)
                if n < 0 or m < 0: raise ValueError('invalid dimensions')
                continue
            if n is None: raise ValueError('missing header')
            for token in s.split():
                l = int(token)
                if l: c.append(l)
                else: cs.append(c); c = []
    if n is None or c or len(cs) != m: raise ValueError('invalid DIMACS')
    return normalize(cs,n), n


def main():
    p = argparse.ArgumentParser(description='Jones Adaptive Coordinate Geometry V3')
    p.add_argument('command', choices=['solve','verify','selftest','demo'])
    p.add_argument('file', nargs='?')
    p.add_argument('result', nargs='?')
    p.add_argument('--max-nodes', type=int)
    p.add_argument('--max-work', type=int)
    p.add_argument('--trials', type=int, default=200)
    p.add_argument('--k', type=int, default=16)
    p.add_argument('--out')
    a = p.parse_args()
    if a.command == 'selftest':
        out = selftest(a.trials)
    elif a.command == 'demo':
        if a.k < 1: p.error('--k must be positive')
        cs,n = selector(a.k)
        out,d,roots = solve(cs,n,eliminate=range(2*a.k+1,3*a.k+1),partial=True,
                            max_nodes=a.max_nodes,max_work=a.max_work)
    else:
        if not a.file: p.error('DIMACS file required')
        cs,n = read_dimacs(a.file)
        if a.command == 'solve':
            out = solve(cs,n,max_nodes=a.max_nodes,max_work=a.max_work)
        else:
            if not a.result: p.error('result JSON required')
            with open(a.result, encoding='utf-8') as f:
                out = dict(verified=verify_result(cs,n,json.load(f)))
    s = json.dumps(out,indent=2)
    print(s)
    if a.out:
        with open(a.out,'w',encoding='utf-8') as f: f.write(s+'\n')
    return 1 if a.command == 'verify' and not out['verified'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
'''

# ===========================================================================
# agent-gi11: Native mathematical discovery and verification kernel
# ===========================================================================
MANIFEST['agent-gi11'] = {'filename': 'agent_gi11.py', 'description': 'Native mathematical discovery and verification kernel', 'dependencies': (), 'sha256': 'bc29c82341719e41ae04c70d9252ca266f3601c75a77367113546ba847f3843b', 'bytes': 106620}
SOURCES['agent-gi11'] = r'''#!/usr/bin/env python3
# Agent GI 11.0 | The Native Jones Mathematical Kernel
# Robert W. Jones | CornfieldLabs LLC | November 25, 2026 (Central Time)
# Original Agent GI Across Number Realms, June 2025, Symbolic Intelligence Lab.
# Research lineage: The Jones Spectral Order Cone; Beyond the Jones Spectral
# Order Cone; The Last Front (August 2026).
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Required Notice: Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# License: https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial uses not permitted by the license require separate authorization.
# Commercial licensing: cornfieldlabsllc@gmail.com
#
# HOW TO USE: copy this entire file, save as agent_gi11.py, run Python 3.
# python agent_gi11.py --demo
# python agent_gi11.py --selftest
# python agent_gi11.py --job examples/real_repeated_irrational_roots.json --out proof.json
# python agent_gi11.py --verify proof.json --expected examples/real_repeated_irrational_roots.json
# python agent_gi11.py --prize all --rh-limit 1000
# python agent_gi11.py --help
# To use with a Python-capable AI, supply this file and say: execute it;
# propose candidate inequalities, challenge them, repair them, certify them,
# and replay the certificates. State the exact mathematical domain of each
# result. Never promote finite experiments to unbounded theorems.
# Standard library only. No external proof assistant or runtime required.
# This is a research kernel, not a complete formalization of mathematics.
# Propose. Challenge. Repair. Prove. Certify. Verify.

"""Trusted syntax and elementary tableau rules for classical first-order logic.
No third-party dependencies. Terms and formulae are immutable tuples/strings.
Variables start with ?. User symbols cannot begin with @ (reserved witnesses).
"""
import re
from itertools import product
OPS={'not','and','or','implies','iff','forall','exists','='}

def parse(s):
    if not isinstance(s,str): raise ValueError('formula must be text')
    tokens=re.findall(r'\(|\)|[^\s()]+',s); i=0
    def read():
        nonlocal i
        if i>=len(tokens): raise ValueError('unexpected end')
        t=tokens[i]; i+=1
        if t=='(':
            a=[]
            while i<len(tokens) and tokens[i]!=')': a.append(read())
            if i==len(tokens) or not a: raise ValueError('invalid list')
            i+=1; return tuple(a)
        if t==')': raise ValueError('unexpected )')
        return t
    f=read()
    if i!=len(tokens): raise ValueError('trailing tokens')
    return f

def show(x): return x if isinstance(x,str) else '('+' '.join(map(show,x))+')'
def ident(x): return isinstance(x,str) and bool(re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*|[0-9]+',x)) and x not in OPS
def var(x): return isinstance(x,str) and bool(re.fullmatch(r'\?[A-Za-z_][A-Za-z_0-9]*',x))

def problem(axioms,goal):
    if type(axioms) is not list: raise ValueError('axioms must be a list')
    fs,ps={},{}
    def add(d,n,k):
        if not ident(n) or (n in d and d[n]!=k): raise ValueError('bad symbol or arity: '+str(n))
        d[n]=k
    def term(t,b):
        if isinstance(t,str):
            if var(t):
                if t not in b: raise ValueError('free variable: '+t)
            else: add(fs,t,0)
        else:
            if len(t)<2: raise ValueError('use bare constants')
            add(fs,t[0],len(t)-1)
            for z in t[1:]: term(z,b)
    def formula(f,b):
        if isinstance(f,str): add(ps,f,0); return
        op=f[0]; n=len(f)-1
        if op in {'forall','exists'}:
            if n!=2 or not var(f[1]): raise ValueError('invalid quantifier')
            formula(f[2],b|{f[1]})
        elif op=='not':
            if n!=1: raise ValueError('invalid not')
            formula(f[1],b)
        elif op in {'and','or','implies','iff'}:
            if n!=2: raise ValueError('binary connective')
            formula(f[1],b); formula(f[2],b)
        elif op=='=':
            if n!=2: raise ValueError('equality requires two terms')
            term(f[1],b); term(f[2],b)
        else:
            if n==0: raise ValueError('use bare zero-arity predicates')
            add(ps,op,n)
            for z in f[1:]: term(z,b)
    a=[parse(s) for s in axioms]; g=parse(goal)
    for f in a+[g]: formula(f,set())
    if set(fs)&set(ps): raise ValueError('function/predicate name collision')
    return a,g,fs,ps

def subst(f,x,t):
    # t is always ground; stopping at shadowing binders prevents capture.
    if isinstance(f,str): return t if f==x else f
    if f[0] in ('forall','exists'):
        return f if f[1]==x else (f[0],f[1],subst(f[2],x,t))
    return tuple(subst(z,x,t) for z in f)

def kind(sf):
    s,f=sf
    if isinstance(f,str): return 'atom'
    op=f[0]
    if op in ('forall','exists'): return 'gamma' if (op=='forall')==s else 'delta'
    if op=='not': return 'alpha'
    if op=='iff': return 'beta'
    if op=='and': return 'alpha' if s else 'beta'
    if op=='or': return 'beta' if s else 'alpha'
    if op=='implies': return 'beta' if s else 'alpha'
    return 'atom'

def expand(sf,t=None):
    s,f=sf; op=f[0]; k=kind(sf)
    if k in ('gamma','delta'): return [[(s,subst(f[2],f[1],t))]]
    if op=='not': return [[(not s,f[1])]]
    a,b=f[1:]
    if op=='iff': return [[(True,a),(s,b)],[(False,a),(not s,b)]]
    if op=='implies':
        return [[(False,a)],[(True,b)]] if s else [[(True,a),(False,b)]]
    return [[(s,a),(s,b)]] if k=='alpha' else [[(s,a)],[(s,b)]]

def ground(t,fs,constants):
    if isinstance(t,str): return t in constants or fs.get(t)==0
    return isinstance(t,tuple) and len(t)>1 and isinstance(t[0],str) and fs.get(t[0])==len(t)-1 and all(ground(z,fs,constants) for z in t[1:])

def append(branch,items):
    return branch+tuple(z for z in dict.fromkeys(items) if z not in branch)

def atom_parts(f): return (f,()) if isinstance(f,str) else (f[0],f[1:])

def closed(branch):
    # Ground equality congruence closure: all subterms from branch atoms.
    ss=set(branch)
    if any((not s,f) in ss for s,f in branch): return True
    atoms=[(s,*atom_parts(f)) for s,f in branch if kind((s,f))=='atom']
    terms=set()
    def visit(t):
        if t in terms: return
        terms.add(t)
        if isinstance(t,tuple):
            for a in t[1:]: visit(a)
    for s,p,args in atoms:
        for t in args: visit(t)
    parent={t:t for t in terms}
    def root(t):
        while parent[t]!=t:
            parent[t]=parent[parent[t]]; t=parent[t]
        return t
    def merge(a,b):
        a,b=root(a),root(b)
        if a==b: return False
        parent[a]=b; return True
    for s,p,args in atoms:
        if s and p=='=': merge(*args)
    change=True
    while change:
        change=False; seen={}
        for t in terms:
            if isinstance(t,tuple):
                key=(t[0],tuple(root(a) for a in t[1:]))
                if key in seen: change=merge(t,seen[key]) or change
                else: seen[key]=t
    seen=set()
    for s,p,args in atoms:
        a=tuple(root(t) for t in args)
        if p=='=':
            if not s and a[0]==a[1]: return True
        else:
            if (not s,p,a) in seen: return True
            seen.add((s,p,a))
    return False

def initial(a,g): return append((),[(True,f) for f in a]+[(False,g)])

def eval_formula(f,model,env=None):
    env={} if env is None else env; n=model['size']
    def tv(t):
        if isinstance(t,str): return env[t] if var(t) else model['functions'][t][0]
        ix=0
        for arg in t[1:]: ix=ix*n+tv(arg)
        return model['functions'][t[0]][ix]
    if isinstance(f,str): return bool(model['predicates'][f][0])
    op=f[0]
    if op in ('forall','exists'):
        values=(eval_formula(f[2],model,{**env,f[1]:i}) for i in range(n))
        return all(values) if op=='forall' else any(values)
    if op=='not': return not eval_formula(f[1],model,env)
    if op in ('and','or','implies','iff'):
        a=eval_formula(f[1],model,env); b=eval_formula(f[2],model,env)
        return {'and':a and b,'or':a or b,'implies':(not a) or b,'iff':a==b}[op]
    if op=='=': return tv(f[1])==tv(f[2])
    ix=0
    for t in f[1:]: ix=ix*n+tv(t)
    return bool(model['predicates'][op][ix])

def valid_model(m,fs,ps):
    if type(m) is not dict or set(m)!={'size','functions','predicates'}: return False
    n=m['size']
    if type(n) is not int or n<1: return False
    for table,sig,limit in ((m['functions'],fs,n),(m['predicates'],ps,2)):
        if type(table) is not dict or set(table)!=set(sig): return False
        for k,a in sig.items():
            v=table[k]
            if type(v) is not list or len(v)!=n**a or any(type(x) is not int or not 0<=x<limit for x in v): return False
    return True

"""Certificate kernel: no import of prover, no heuristic search.
Trusted dependencies: the shared syntax, local rules and ground equality closure.
A tableau is accepted only if every child required by each rule closes.
"""
import argparse,json
from pathlib import Path

def check(cert,expected_axioms=None,expected_goal=None):
    try:
        if type(cert) is not dict or set(cert)!={'axioms','goal','kind','evidence'}: return False
        if expected_axioms is not None and cert['axioms']!=expected_axioms: return False
        if expected_goal is not None and cert['goal']!=expected_goal: return False
        a,g,fs,ps=problem(cert['axioms'],cert['goal'])
        if cert['kind']=='countermodel':
            m=cert['evidence']; return valid_model(m,fs,ps) and all(eval_formula(f,m) for f in a) and not eval_formula(g,m)
        if cert['kind']!='tableau': return False
        nodes=cert['evidence']
        if type(nodes) is not list or not nodes: return False
        stack=[(initial(a,g),frozenset({'@0'}),0)]; seen=set()
        while stack:
            b,cs,idx=stack.pop()
            if type(idx) is not int or not 0<=idx<len(nodes) or idx in seen: return False
            seen.add(idx); node=nodes[idx]
            if type(node) is not dict: return False
            if set(node)=={'close'}:
                if node['close'] is not True or not closed(b): return False
                continue
            if set(node)!={'index','term','children'}: return False
            i=node['index']; children=node['children']
            if type(i) is not int or not 0<=i<len(b) or type(children) is not list: return False
            k=kind(b[i]); raw=node['term']; t=None
            if k=='atom': return False
            if k=='gamma':
                t=parse(raw)
                if not ground(t,fs,cs): return False
            elif k=='delta':
                t=parse(raw)
                if not isinstance(t,str) or not re.fullmatch(r'@[1-9][0-9]*',t) or t in cs: return False
                cs=cs|{t}
            elif raw is not None: return False
            branches=expand(b[i],t)
            if len(children)!=len(branches) or any(type(j) is not int or not idx<j<len(nodes) for j in children): return False
            stack.extend((append(b,additions),cs,child) for additions,child in zip(branches,children))
        return len(seen)==len(nodes)
    except (ValueError,TypeError,KeyError,IndexError,RecursionError,OverflowError,AttributeError): return False


"""Agent GI universal: bounded, fair-stage first-order tableau search.
Proof certificates are checked by check() before verdicts are issued.
"""
import argparse, itertools, json, sys, time
from pathlib import Path
from functools import lru_cache

class Budget(Exception): pass

def term_pool(fs,constants,weight,limit):
    # Positive symbol costs; newer witness constants cost more. For fixed
    # weight only finitely many terms exist even on an infinite tableau.
    levels=[[] for _ in range(weight+1)]
    for c in sorted(set(constants)|{f for f,a in fs.items() if a==0}):
        w=int(c[1:])+1 if c.startswith('@') else 1
        if w<=weight: levels[w].append(c)
    count=sum(map(len,levels))
    @lru_cache(None)
    def splits(total,k):
        if k==0: return ((),) if total==0 else ()
        return tuple((i,)+r for i in range(1,total-k+2) for r in splits(total-i,k-1))
    for w in range(2,weight+1):
        for f,a in sorted(fs.items()):
            if not a: continue
            for parts in splits(w-1,a):
                for args in itertools.product(*(levels[i] for i in parts)):
                    levels[w].append((f,*args)); count+=1
                    if limit is not None and count>limit: raise Budget('ground term pool')
    return [(w,t) for w in range(1,weight+1) for t in levels[w]]

def tableau(a,g,fs,weight,steps,term_limit,focused=False):
    count=0; nodes=[]
    stack=[(initial(a,g),frozenset(),frozenset(),frozenset({'@0'}),None,None)]
    try:
        while stack:
            b,done,used,cs,parent,slot=stack.pop()
            count+=1
            if count>steps: raise Budget('tableau steps')
            idx=len(nodes)
            if parent is not None: nodes[parent]['children'][slot]=idx
            if closed(b): nodes.append({'close':True}); continue
            pick=next((i for i,sf in enumerate(b) if i not in done and kind(sf) in ('alpha','beta','delta')),None)
            t=None
            if pick is not None:
                k=kind(b[pick]); done=done|{pick}
                if k=='delta':
                    t='@'+str(len(cs)); cs=cs|{t}
            else:
                pool=term_pool(fs,cs,weight,term_limit)
                # A finite bounded heuristic stage can prefer goal witnesses.
                # The unbounded fair schedule never uses this prioritization.
                if focused:
                    atoms=[sf[1] for sf in b if kind(sf)=='atom']
                    pool.sort(key=lambda wt:(-sum(show(wt[1]) in show(f) for f in atoms),wt[0],show(wt[1])))
                    opts=((j*3+i//max(1,len(b)),i,show(t),t) for i,sf in enumerate(b) if kind(sf)=='gamma' for j,(w,t) in enumerate(pool) if (i,t) not in used)
                else:
                    opts=((i+w,i,show(t),t) for i,sf in enumerate(b) if kind(sf)=='gamma' for w,t in pool if (i,t) not in used)
                best=min(opts,default=None)
                if best is None: return None,count
                _,pick,_,t=best; used=used|{(pick,t)}
            branches=expand(b[pick],t)
            nodes.append({'index':pick,'term':None if t is None else show(t),'children':[None]*len(branches)})
            for j in reversed(range(len(branches))):
                stack.append((append(b,branches[j]),done,used,cs,idx,j))
        return nodes,count
    except (Budget,RecursionError): return None,count

def models(a,g,fs,ps,max_size,max_models):
    tested=0
    for n in range(1,max_size+1):
        specs=[('functions',k,n**ar,n) for k,ar in sorted(fs.items())]+[('predicates',k,n**ar,2) for k,ar in sorted(ps.items())]
        # A flat mixed-radix counter avoids constructing the full model space.
        if sum(slots for _,_,slots,_ in specs)>100000: break
        ranges=[range(radix) for _,_,slots,radix in specs for _ in range(slots)]
        for flat in itertools.product(*ranges):
            if tested>=max_models: return None,tested
            tested+=1; m={'size':n,'functions':{},'predicates':{}}; pos=0
            for group,k,slots,_ in specs:
                m[group][k]=list(flat[pos:pos+slots]); pos+=slots
            if all(eval_formula(x,m) for x in a) and not eval_formula(g,m): return m,tested
    return None,tested

def solve(axioms,goal,max_weight=4,steps=2500,max_size=2,max_models=20000,term_limit=5000,allow_focus=True):
    a,g,fs,ps=problem(axioms,goal); tested=0; work=0
    # Small adversarial search first, proof search second, remaining model budget last.
    m,tested=models(a,g,fs,ps,max_size,min(256,max_models))
    def finish(kind,value):
        cert={'axioms':axioms,'goal':goal,'kind':kind,'evidence':value}
        if not check(cert,axioms,goal): raise RuntimeError('independent certificate rejected')
        return {'verdict':'PROVED' if kind=='tableau' else 'DISPROVED','certificate':cert,'tableau_nodes_visited':work,'models_tested':tested}
    if m is not None: return finish('countermodel',m)
    for w,focused in ([(max_weight,True)] if allow_focus and not any(fs.values()) else [])+[(w,False) for w in range(1,max_weight+1)]:
        p,n=tableau(a,g,fs,w,steps,term_limit,focused); work+=n
        if p is not None: return finish('tableau',p)
    if max_models>256:
        m,n=models(a,g,fs,ps,max_size,max_models); tested+=n
        if m is not None: return finish('countermodel',m)
    return {'verdict':'UNRESOLVED','tableau_nodes_visited':work,'models_tested':tested,'certificate':None}

def solve_unbounded(axioms,goal):
    """Dovetail increasing finite proof and finite-model budgets.
    May run forever. No guarantee of a finite countermodel for non-theorems.
    Resource limits of the host Python runtime still apply.
    """
    for stage in itertools.count(1):
        budget=2**(stage+7)
        result=solve(axioms,goal,max_weight=stage,steps=budget,max_size=stage,max_models=budget,term_limit=None,allow_focus=False)
        if result['verdict']!='UNRESOLVED': return result

def propose(axioms,goal):
    """A deliberately simple signature-driven proposal grammar; no proof claim."""
    _,_,fs,ps=problem(axioms,goal)
    out=[]
    for p,a in sorted(ps.items()):
        if a==1:
            out += [f'(forall ?x ({p} ?x))',f'(exists ?x ({p} ?x))']
        if a==2:
            out += [f'(forall ?x ({p} ?x ?x))',f'(forall ?x (not ({p} ?x ?x)))',f'(forall ?x (forall ?y (implies ({p} ?x ?y) ({p} ?y ?x))))',f'(forall ?x (forall ?y (forall ?z (implies (and ({p} ?x ?y) ({p} ?y ?z)) ({p} ?x ?z)))))']
    for f,a in sorted(fs.items()):
        if a==1:
            out += [f'(forall ?x (= ({f} ({f} ?x)) ?x))',f'(forall ?x (forall ?y (implies (= ({f} ?x) ({f} ?y)) (= ?x ?y))))',f'(forall ?y (exists ?x (= ({f} ?x) ?y)))']
        if a==2:
            out += [f'(forall ?x (= ({f} ?x ?x) ?x))',f'(forall ?x (forall ?y (= ({f} ?x ?y) ({f} ?y ?x))))',f'(forall ?x (forall ?y (forall ?z (= ({f} ({f} ?x ?y) ?z) ({f} ?x ({f} ?y ?z))))))']
    return list(dict.fromkeys(out))



# --- Agent GI 9: repair search and certificate audit ---
FALSE = '(exists ?x (not (= ?x ?x)))'

def repair_candidates(axioms, goal):
    """Generate a small repair vocabulary from the actual parsed signature."""
    _, _, fs, ps = problem(axioms, goal)
    out = propose(axioms, goal)
    for p, ar in sorted(ps.items()):
        if ar == 2:
            out += [f'(forall ?x (forall ?y (implies ({p} ?x ?y) (not ({p} ?y ?x)))))',
                    f'(forall ?x (forall ?y (forall ?z (not (and (and ({p} ?x ?y) ({p} ?y ?z)) ({p} ?z ?x))))))']
    return list(dict.fromkeys(out))


def repair(axioms, goal, candidates=None, max_additions=2, **budget):
    """Search subsets of an explicit candidate language, smallest first.
    Accept only proof + model of repaired axioms + countermodel for each
    immediate deletion. This proves inclusion minimality, not weakest
    logical assumption or global minimum outside the supplied language.
    """
    problem(axioms, goal)
    candidates = list(dict.fromkeys(repair_candidates(axioms, goal) if candidates is None else candidates))
    candidates = [x for x in candidates if x not in axioms and parse(x)!=parse(goal)]
    if max_additions < 0: raise ValueError('negative repair budget')
    for c in candidates: problem(axioms+[c], goal)
    cache = {}
    def test(sub):
        sub=tuple(sub)
        if sub not in cache:
            cache[sub]=solve(axioms+list(sub),goal,**budget)
        return cache[sub]
    base=test(())
    found=[]; ledger=[]
    if base['verdict']=='PROVED':
        return {'base':base,'repairs':[], 'search':[], 'status':'ALREADY_PROVED'}
    for k in range(1,min(max_additions,len(candidates))+1):
        for sub in itertools.combinations(candidates,k):
            if any(set(r['additions']) <= set(sub) for r in found): continue
            trial=test(sub)
            entry={'additions':list(sub),'verdict':trial['verdict']}
            ledger.append(entry)
            if trial['verdict']!='PROVED': continue
            # Nonvacuity: exhibit a finite model of the repaired theory.
            consistency=solve(axioms+list(sub),FALSE,**budget)
            entry['consistency']=consistency['verdict']
            if consistency['verdict']!='DISPROVED': continue
            deletions=[test(sub[:i]+sub[i+1:]) for i in range(len(sub))]
            entry['deletions']=[d['verdict'] for d in deletions]
            if not all(d['verdict']=='DISPROVED' for d in deletions): continue
            r={'additions':list(sub),'proof':trial['certificate'],
               'model':consistency['certificate'],
               'deletions':[d['certificate'] for d in deletions]}
            if not verify_repair(axioms,goal,r): raise RuntimeError('repair audit failed')
            found.append(r)
    return {'base':base,'repairs':found,'search':ledger,
            'status':'CERTIFIED_REPAIR' if found else 'NO_CERTIFIED_REPAIR_WITHIN_BUDGET'}

def verify_repair(axioms,goal,r):
    """Recheck evidence without invoking search; shared trusted logic."""
    try:
        sub=r['additions']; proof=r['proof']; model=r['model']; ds=r['deletions']
        if not sub or len(set(sub))!=len(sub) or len(ds)!=len(sub): return False
        if proof['kind']!='tableau' or not check(proof,axioms+sub,goal): return False
        if model['kind']!='countermodel' or not check(model,axioms+sub,FALSE): return False
        return all(d['kind']=='countermodel' and check(d,axioms+sub[:i]+sub[i+1:],goal)
                   for i,d in enumerate(ds))
    except (ValueError,TypeError,KeyError,IndexError): return False

def demo():
    # Distinct triangle prohibition is weaker than transitivity without asymmetry.
    base=['(forall ?x (not (R ?x ?x)))',
          '(forall ?x (forall ?y (implies (not (= ?x ?y)) (or (R ?x ?y) (R ?y ?x)))))']
    goal='(forall ?x (forall ?y (forall ?z (implies (and (R ?x ?y) (R ?y ?z)) (R ?x ?z)))))'
    asym='(forall ?x (forall ?y (implies (R ?x ?y) (not (R ?y ?x)))))'
    triangle='(forall ?x (forall ?y (forall ?z (not (and (and (R ?x ?y) (R ?y ?z)) (R ?z ?x))))))'
    r=repair(base,goal,[asym,triangle],max_additions=2,max_size=3,max_weight=4,steps=300000,max_models=3000)
    print('Original:',r['base']['verdict'])
    for e in r['search']: print(e)
    print('Certified repairs:',len(r['repairs']))
    for x in r['repairs']:
        print('Verified:',verify_repair(base,goal,x))
        print('Deletion countermodel sizes:',[d['evidence']['size'] for d in x['deletions']])
    return {'axioms':base,'goal':goal,'result':r}

# ============================================================
# AGENT GI 10: EXACT, SCOPED MILLENNIUM PROBLEM ADAPTERS
# ============================================================
from fractions import Fraction as F
from math import isqrt
import random

# Exact rational lower/upper enclosures. No floating-point comparison
# is used to decide a Lagarias inequality.
def exp_bounds(x, terms=24):
    if not 0 <= x < terms+2:
        raise ValueError('exponential series tail not bounded')
    t = s = F(1)
    for k in range(1,terms+1):
        t *= x/k; s += t
    first=t*x/(terms+1)
    return s, s+first/(1-x/(terms+2))

def log_bounds(x, terms=24):
    if x<1: raise ValueError('log input below one')
    z=(x-1)/(x+1); z2=z*z; t=z; s=F(0)
    for k in range(terms):
        s += 2*t/(2*k+1); t *= z2
    return s, s+2*t/((2*terms+1)*(1-z2))

def sigma_sieve(N):
    s=[0]*(N+1)
    for d in range(1,N+1):
        for n in range(d,N+1,d): s[n]+=d
    return s

def sigma_trial(n):
    return sum(d+(n//d if d*d!=n else 0) for d in range(1,isqrt(n)+1) if n%d==0)

def margin_bounds(hlo,hhi,sigma,terms):
    el,_=exp_bounds(hlo,terms); _,eu=exp_bounds(hhi,terms)
    ll,_=log_bounds(hlo,terms); _,lu=log_bounds(hhi,terms)
    return hlo+el*ll-sigma, hhi+eu*lu-sigma

def rh_scan(N=1000):
    if type(N)!=int or not 1<=N<=100000: raise ValueError('choose 1..100000')
    scale=1<<48; lower=upper=0; rows=[]; sig=sigma_sieve(N)
    for n in range(1,N+1):
        lower+=scale//n; upper+=(scale+n-1)//n
        a,b=F(lower,scale),F(upper,scale)
        if n==1: lo=hi=F(0); terms=24
        else:
            for terms in (24,48,96,192):
                lo,hi=margin_bounds(a,b,sig[n],terms)
                if lo>=0 or hi<0: break
        verdict='HOLDS' if lo>=0 else 'VIOLATED' if hi<0 else 'UNRESOLVED'
        # Compact rational bounds, rounded outwards to 1e-6.
        low=(lo*1000000).__floor__(); high=(hi*1000000).__ceil__()
        # Preserve the proof sign at finer scale in rare near-zero cases.
        rows.append([n,sig[n],lower,upper,terms,low,high,verdict])
    return {'kind':'rh_lagarias_range','limit':N,'scale':scale,'rows':rows}

def verify_rh(c):
    N=c['limit']; scale=c['scale']; rows=c['rows']
    if type(N)!=int or not 1<=N<=100000 or scale!=1<<48 or len(rows)!=N: return False
    lower=upper=0
    for n,row in enumerate(rows,1):
        if len(row)!=8 or row[0]!=n: return False
        _,sigma,l,u,terms,low,high,verdict=row
        lower+=scale//n; upper+=(scale+n-1)//n
        if (l,u)!=(lower,upper) or sigma!=sigma_trial(n) or terms not in (24,48,96,192): return False
        a,b=F(l,scale),F(u,scale)
        if n==1: lo=hi=F(0)
        else: lo,hi=margin_bounds(a,b,sigma,terms)
        want='HOLDS' if lo>=0 else 'VIOLATED' if hi<0 else 'UNRESOLVED'
        if verdict!=want or low!=(lo*1000000).__floor__() or high!=(hi*1000000).__ceil__(): return False
    return True

# SAT: a full binary branching proof with falsified-clause leaves.
# This checks a finite instance, not a complexity-class separation.
def pigeonhole(h):
    v=lambda i,j: i*h+j+1
    c=[[v(i,j) for j in range(h)] for i in range(h+1)]
    c += [[-v(i,j),-v(k,j)] for j in range(h) for i in range(h+1) for k in range(i+1,h+1)]
    return h*(h+1),c

def sat_search(n,clauses,budget=100000):
    nodes=0
    def visit(a):
        nonlocal nodes
        nodes+=1
        if nodes>budget: raise Budget('SAT node budget')
        active=[]
        for i,c in enumerate(clauses):
            if any(a.get(abs(l))==(l>0) for l in c): continue
            rest=[l for l in c if abs(l) not in a]
            if not rest: return 'UNSAT',{'conflict':i}
            active.append(rest)
        if not active: return 'SAT',{'assignment':[int(a.get(v,False)) for v in range(1,n+1)]}
        v=abs(min(active,key=len)[0]); kids=[]
        for b in (False,True):
            verdict,p=visit({**a,v:b})
            if verdict=='SAT': return verdict,p
            kids.append(p)
        return 'UNSAT',{'var':v,'children':kids}
    try: verdict,proof=visit({})
    except Budget: verdict,proof='UNRESOLVED',None
    return {'kind':'sat','n':n,'clauses':clauses,'verdict':verdict,'proof':proof,'nodes':nodes}

def verify_sat(c):
    n,clauses=c['n'],c['clauses']
    if type(n)!=int or n<1 or any(type(l)!=int or not 1<=abs(l)<=n for cl in clauses for l in cl): return False
    p=c['proof']
    if c['verdict']=='SAT':
        a=p['assignment']; return len(a)==n and all(type(v)==int and v in (0,1) for v in a) and all(any(a[abs(l)-1]==int(l>0) for l in cl) for cl in clauses)
    if c['verdict']!='UNSAT': return False
    stack=[(p,{})]; count=0
    while stack:
        x,a=stack.pop(); count+=1
        if set(x)=={'conflict'}:
            i=x['conflict']
            if type(i)!=int or not 0<=i<len(clauses) or not all(abs(l) in a and a[abs(l)]!=(l>0) for l in clauses[i]): return False
        elif set(x)=={'var','children'}:
            v=x['var']; ch=x['children']
            if type(v)!=int or not 1<=v<=n or v in a or len(ch)!=2: return False
            stack.extend((k,{**a,v:b}) for k,b in zip(ch,(False,True)))
        else: return False
    return count==c['nodes']

# Exact complex integers for Fourier-Galerkin energy transfer.
def ga(a,b): return (a[0]+b[0],a[1]+b[1])
def gm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gc(a): return (a[0],-a[1])
def gs(a,k): return (a[0]*k,a[1]*k)
def gsum(it):
    out=(0,0)
    for a in it: out=ga(out,a)
    return out

def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def ns_measure(rows):
    u={tuple(k):tuple(tuple(z) for z in v) for k,v in rows}; zero=(0,0)
    if len(u)!=len(rows): raise ValueError('duplicate Fourier mode')
    for k,v in u.items():
        if len(k)!=3 or len(v)!=3 or any(type(x)!=int for x in k) or any(len(z)!=2 or any(type(x)!=int for x in z) for z in v): raise ValueError('bad Fourier data')
        if gsum(gs(z,a) for z,a in zip(v,k))!=zero or u.get(tuple(-x for x in k))!=tuple(gc(z) for z in v): raise ValueError('not real divergence-free')
    N={k:[zero]*3 for k in u}
    for p,v in u.items():
        for q,w in u.items():
            k=tuple(a+b for a,b in zip(p,q))
            if k not in N: continue
            dot=gsum(gs(z,a) for z,a in zip(v,q))
            for j in range(3): N[k][j]=ga(N[k][j],gm((0,1),gm(dot,w[j])))
    work=sum(gm(gc(v[j]),N[k][j])[0] for k,v in u.items() for j in range(3))
    diss=sum(sum(x*x for x in k)*sum(gm(gc(z),z)[0] for z in v) for k,v in u.items())
    return {'nonlinear_energy_transfer':work,'viscous_dissipation_at_nu_1':diss,'nonzero_nonlinear_modes':sum(any(z!=zero for z in v) for v in N.values())}

def ns_sample(seed):
    rng=random.Random(seed); rows=[]
    for k in [(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1),(1,1,1)]:
        a=cross(k,[rng.randint(-3,3) for _ in range(3)]); b=cross(k,[rng.randint(-3,3) for _ in range(3)])
        rows.append([list(k),[[x,y] for x,y in zip(a,b)]]); rows.append([[-x for x in k],[[x,-y] for x,y in zip(a,b)]])
    return {'kind':'ns_fourier','rows':rows,'measurement':ns_measure(rows)}

# Elliptic curve local point counts, two independent counting methods.
def isprime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def bsd_sample(a,b,P=97):
    if 4*a**3+27*b*b==0: raise ValueError('singular curve')
    rows=[]
    for p in range(5,P+1):
        if not isprime(p) or (4*a**3+27*b*b)%p==0: continue
        trace=0
        for x in range(p):
            t=(x**3+a*x+b)%p; z=pow(t,(p-1)//2,p)
            trace-=(-1 if z==p-1 else z)
        rows.append([p,p+1-trace,trace])
    return {'kind':'bsd_local','a':a,'b':b,'prime_limit':P,'rows':rows}

def verify_bsd(c):
    a,b,P=c['a'],c['b'],c['prime_limit']; rows=[]
    if 4*a**3+27*b*b==0 or not 5<=P<=500: return False
    for p in range(5,P+1):
        if not isprime(p) or (4*a**3+27*b*b)%p==0: continue
        count=1+sum((y*y-x*x*x-a*x-b)%p==0 for x in range(p) for y in range(p)); trace=p+1-count
        if trace*trace>4*p: return False
        rows.append([p,count,trace])
    return rows==c['rows']

# Hodge: exact degree-two calculation for E_i x E_i, E_i=C/(Z+iZ).
PAIRS=list(itertools.combinations(range(4),2))
def wedge(a,b): return [a[i]*b[j]-a[j]*b[i] for i,j in PAIRS]
def rank_q(rows):
    a=[list(map(F,r)) for r in rows]; k=0
    if not a: return 0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None: continue
        a[k],a[i]=a[i],a[k]; t=a[k][j]; a[k]=[x/t for x in a[k]]
        for i in range(k+1,len(a)):
            t=a[i][j]; a[i]=[x-t*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a): break
    return k

def hodge_sample():
    e=[[int(i==j) for j in range(4)] for i in range(4)]
    # J* dx= -dy, J*dy=dx; similarly on second factor.
    je=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
    cols=[wedge(je[i],je[j]) for i,j in PAIRS]
    constraint=[[cols[j][i]-int(i==j) for j in range(6)] for i in range(6)]
    div=[wedge(e[0],e[1]),wedge(e[2],e[3]),wedge([-1,0,1,0],[0,-1,0,1]),wedge([0,1,1,0],[-1,0,0,1])]
    return {'kind':'hodge_Ei_square','constraint':constraint,'divisors':div,'invariant_dimension':6-rank_q(constraint),'divisor_rank':rank_q(div)}

# Yang-Mills: finite nonabelian Q8 gauge-invariance toy model.
# Not a continuum construction and not a mass-gap proof.
def qm(a,b):
    s=(1 if a*b>0 else -1); x,y=abs(a),abs(b)
    table=((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
    return s*table[x-1][y-1]
def qi(a): return a if abs(a)==1 else -a
def qprod(*xs):
    r=1
    for x in xs:r=qm(r,x)
    return r

def lattice_measure(links,gauge):
    sites=list(itertools.product(range(2),repeat=4)); idx={x:i for i,x in enumerate(sites)}
    def step(i,d):
        a=list(sites[i]); a[d]^=1; return idx[tuple(a)]
    if len(links)!=16 or any(len(v)!=4 for v in links) or len(gauge)!=16 or any(type(x)!=int or not 1<=abs(x)<=4 for x in gauge+[z for row in links for z in row]): raise ValueError('bad Q8 data')
    v=[[qprod(gauge[i],links[i][d],qi(gauge[step(i,d)])) for d in range(4)] for i in range(16)]
    before=after=0; mismatches=0
    for i in range(16):
        for a,b in itertools.combinations(range(4),2):
            def pl(U): return qprod(U[i][a],U[step(i,a)][b],qi(U[step(i,b)][a]),qi(U[i][b]))
            x,y=pl(links),pl(v); mismatches+=y!=qprod(gauge[i],x,qi(gauge[i]))
            before+=1-(x if abs(x)==1 else 0); after+=1-(y if abs(y)==1 else 0)
    return {'plaquettes':96,'action_before':before,'action_after':after,'conjugacy_mismatches':mismatches}

def ym_sample(seed):
    rng=random.Random(seed); g=[-4,-3,-2,-1,1,2,3,4]; U=[[rng.choice(g) for _ in range(4)] for _ in range(16)]; G=[rng.choice(g) for _ in range(16)]
    return {'kind':'ym_Q8_lattice','links':U,'gauge':G,'measurement':lattice_measure(U,G)}

# The research ledger deliberately cannot promote a finite pass to a
# universal theorem. The only prize-level implication encoded here is
# a rigorously negative Lagarias margin => RH false, using Lagarias 2002.
TRACKS={
 'rh':('All positive integers satisfy Lagarias inequality','Prove the bound uniformly or certify a negative margin.'),
 'pnp':('P=NP or P!=NP in the standard bit model','Universal polynomial-time SAT algorithm or unconditional lower bound; finite SAT certificates do not suffice.'),
 'ns':('Global smoothness or admissible blow-up for 3D Navier-Stokes','Control high-frequency tails and prove continuation or construct valid singularity; finite energy cancellation is not enough.'),
 'bsd':('Algebraic rank equals order of vanishing of L(E,s) at 1','Prove analytic and algebraic rank equality for every elliptic curve over Q; local counts do not determine rank alone.'),
 'hodge':('Rational Hodge classes are algebraic on smooth complex projective varieties','Extend beyond the explicit product of elliptic curves and prove the general cycle-class statement.'),
 'ym':('Construct nontrivial 4D quantum Yang-Mills with positive mass gap','Construct a continuum theory satisfying the required axioms and prove a uniform positive physical gap; finite Q8 gauge invariance is not enough.')}

def verify_prize_certificate(c):
    try:
        k=c['kind']
        if k=='rh_lagarias_range': return verify_rh(c)
        if k=='sat': return verify_sat(c)
        if k=='ns_fourier':
            m=ns_measure(c['rows']); return m==c['measurement'] and m['nonlinear_energy_transfer']==0
        if k=='bsd_local': return verify_bsd(c)
        if k=='hodge_Ei_square':
            if c!=hodge_sample(): return False
            return c['invariant_dimension']==c['divisor_rank']==4 and all(sum(a*b for a,b in zip(row,v))==0 for row in c['constraint'] for v in c['divisors'])
        if k=='ym_Q8_lattice':
            m=lattice_measure(c['links'],c['gauge']); return m==c['measurement'] and m['action_before']==m['action_after'] and m['conjugacy_mismatches']==0
        return False
    except (ValueError,KeyError,TypeError,IndexError,ArithmeticError,RecursionError,AttributeError): return False

KINDS={'rh':'rh_lagarias_range','pnp':'sat','ns':'ns_fourier','bsd':'bsd_local','hodge':'hodge_Ei_square','ym':'ym_Q8_lattice'}
def track_report(track,certs):
    if track not in TRACKS or not certs or any(c['kind']!=KINDS[track] or not verify_prize_certificate(c) for c in certs): raise ValueError('unverified or out-of-scope evidence')
    status='UNRESOLVED'
    if track=='rh' and any(row[-1]=='VIOLATED' for c in certs for row in c['rows']): status='RH_REFUTED_VIA_LAGARIAS'
    return {'target':TRACKS[track][0],'remaining_obligation':TRACKS[track][1],'prize_verdict':status,'certificates':certs}

def run_prizes(selected='all',N=1000):
    todo=list(TRACKS) if selected=='all' else [selected]; out={}
    for t in todo:
        if t=='rh': cs=[rh_scan(N)]
        elif t=='pnp': cs=[sat_search(*pigeonhole(h)) for h in range(1,5)]+[sat_search(3,[[1,2],[-1,3],[-2,-3]])]
        elif t=='ns': cs=[ns_sample(s) for s in range(12)]
        elif t=='bsd': cs=[bsd_sample(a,b) for a,b in [(-1,0),(-1,1),(-2,0),(0,1),(2,3)]]
        elif t=='hodge': cs=[hodge_sample()]
        elif t=='ym': cs=[ym_sample(s) for s in range(12)]
        out[t]=track_report(t,cs)
    return {'version':'10.0','tracks':out}

def verify_ledger(d):
    try:
        return set(d)=={'version','tracks'} and d['version']=='10.0' and bool(d['tracks']) and all(r==track_report(t,r['certificates']) for t,r in d['tracks'].items())
    except (ValueError,KeyError,TypeError,IndexError,AttributeError): return False

def summarize_prizes(d):
    for t,r in d['tracks'].items():
        cs=r['certificates']; print(t, r['prize_verdict'],len(cs),'verified certificates')
        if t=='rh':
            rows=cs[0]['rows']; print('  range',len(rows),'holds',sum(x[-1]=='HOLDS' for x in rows),'violations',sum(x[-1]=='VIOLATED' for x in rows),'unresolved',sum(x[-1]=='UNRESOLVED' for x in rows)); print('  closest positive-range lower margin:',min(rows[1:],key=lambda x:x[5]) if len(rows)>1 else rows[0])
        if t=='pnp': print('  SAT instances:',[(c['n'],c['verdict'],c['nodes']) for c in cs])
        if t=='ns': print('  nontrivial nonlinear examples:',sum(c['measurement']['nonzero_nonlinear_modes']>0 for c in cs))
        if t=='bsd': print('  local prime point counts:',sum(len(c['rows']) for c in cs))
        if t=='hodge': print('  invariant dimension / divisor rank:',cs[0]['invariant_dimension'],cs[0]['divisor_rank'])
        if t=='ym': print('  verified plaquette conjugacies:',sum(c['measurement']['plaquettes'] for c in cs))

# ============================================================
# DOMAIN-INDEPENDENT EXACT POLYNOMIAL LEMMA ENGINE
# ============================================================
# Input expressions are prefix S-expressions with +, -, *, ^,
# rational literals and declared real variables. Certificates establish
# polynomial identities or global nonnegativity as sums of squares.
def poly_expr(text,variables):
    if type(variables)!=list or len(set(variables))!=len(variables) or not all(ident(x) and not x.isdigit() for x in variables): raise ValueError('invalid variables')
    z=(0,)*len(variables)
    def add(a,b):
        r=dict(a)
        for k,v in b.items(): r[k]=r.get(k,F(0))+v
        return {k:v for k,v in r.items() if v}
    def mul(a,b):
        r={}
        for k,x in a.items():
            for l,y in b.items():
                t=tuple(i+j for i,j in zip(k,l)); r[t]=r.get(t,F(0))+x*y
        return {k:v for k,v in r.items() if v}
    def go(f):
        if isinstance(f,str):
            if f in variables: return {tuple(int(i==variables.index(f)) for i in range(len(z))):F(1)}
            v=F(f); return {z:v} if v else {}
        op,*a=f
        if op=='+' and a:
            r={}
            for x in a:r=add(r,go(x))
            return r
        if op=='-' and len(a) in (1,2): return add(go(a[0]) if len(a)==2 else {},{k:-v for k,v in go(a[-1]).items()})
        if op=='*' and a:
            r={z:F(1)}
            for x in a:r=mul(r,go(x))
            return r
        if op=='^' and len(a)==2 and isinstance(a[1],str) and a[1].isdigit() and int(a[1])<=32:
            r={z:F(1)}; b=go(a[0])
            for _ in range(int(a[1])):r=mul(r,b)
            return r
        raise ValueError('unsupported polynomial expression')
    return go(parse(text))

def poly_value(p,point):
    from math import prod
    return sum((c*prod(x**k for x,k in zip(point,m)) for m,c in p.items()),F(0))

def verify_algebra(c):
    try:
        v=c['variables']; relation=c['relation']; p=poly_expr(c['expression'],v); mode=c['mode']
        if mode=='identity': return relation=='=' and not p
        if mode=='counterexample':
            a=list(map(F,c['point'])); y=poly_value(p,a)
            return len(a)==len(v) and ((relation=='=' and y!=0) or (relation=='>=' and y<0))
        if mode=='sos' and relation=='>=':
            rhs={}
            for weight,square in c['squares']:
                w=F(weight)
                if w<0:return False
                t=poly_expr('(* '+str(w)+' (^ '+square+' 2))',v)
                for k,a in t.items(): rhs[k]=rhs.get(k,F(0))+a
            return p=={k:a for k,a in rhs.items() if a}
        return False
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError):return False

def algebra_solve(p):
    v=p['variables']; rel=p['relation']; expr=p['expression']; t=poly_expr(expr,v)
    if rel not in ('=','>='):raise ValueError('relation must be = or >= (expression compared to 0)')
    base={'variables':v,'relation':rel,'expression':expr}
    def result(c):
        if not verify_algebra(c):raise ValueError('algebra certificate rejected')
        return {'verdict':'DISPROVED' if c['mode']=='counterexample' else 'PROVED','certificate':c}
    if rel=='=' and not t:return result({**base,'mode':'identity'})
    # Challenge the conjecture by exact rational points.
    points=[0,1,-1,2,-2,F(1,2),F(-1,2)]
    for a in itertools.islice(itertools.product(points,repeat=len(v)),20000):
        y=poly_value(t,a)
        if (rel=='=' and y!=0) or (rel=='>=' and y<0):return result({**base,'mode':'counterexample','point':[str(x) for x in a]})
    if rel=='>=':
        squares=p.get('squares')
        if squares is None and all(c>=0 and all(k%2==0 for k in m) for m,c in t.items()):
            squares=[]
            for m,c in t.items():
                factors=[f'(^ {x} {k//2})' for x,k in zip(v,m) if k]
                squares.append([str(c),'(* '+ ' '.join(factors)+')' if factors else '1'])
        if squares is not None:
            c={**base,'mode':'sos','squares':squares}
            if verify_algebra(c):return result(c)
    return {'verdict':'UNRESOLVED','certificate':None}

def algebra_demo():
    p=[
      {'name':'Lagrange identity','variables':['x','y','z','w'],'relation':'=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (+ (^ (+ (* x z) (* y w)) 2) (^ (- (* x w) (* y z)) 2)))'},
      {'name':'Cauchy-Schwarz 2D','variables':['x','y','z','w'],'relation':'>=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (^ (+ (* x z) (* y w)) 2))','squares':[['1','(- (* x w) (* y z))']]},
      {'name':'Lagarias route logarithm derivative numerator','variables':['x'],'relation':'>=','expression':'(- (^ (+ x 1) 2) (* 4 x))','squares':[['1','(- x 1)']]},
      {'name':'false universal inequality','variables':['x','y'],'relation':'>=','expression':'(- (^ x 2) (^ y 2))'},
      {'name':'automatic monomial SOS','variables':['x','y'],'relation':'>=','expression':'(+ (^ x 4) (* 2 (^ x 2) (^ y 2)) (^ y 4))'}]
    return [{'name':x['name'],**algebra_solve(x)} for x in p]


# Inherited exact spectral and centered-arithmetic kernels.
import json
from fractions import Fraction as F
from functools import lru_cache


def Q(x):
    if type(x) not in (int, str, F):
        raise ValueError('Use integers or exact rational strings')
    return F(x)


def state(atoms, densities):
    A = [tuple(map(Q, z)) for z in atoms]
    D = [tuple(map(Q, z)) for z in densities]
    if any(x < 0 for x, w in A) or any(l < 0 or l >= r for l,r,d in D):
        raise ValueError('Invalid support')
    return A,D


def hinge(x):
    return max(F(0), x)


def potential(A,D,a):
    return (sum(w*hinge(x-a) for x,w in A) +
            sum(d*(hinge(r-a)**2-hinge(l-a)**2)/2 for l,r,d in D))


def knots(A,D):
    return sorted({F(0)} | {x for x,w in A} | {x for l,r,d in D for x in (l,r)})


def cone_certificate(atoms,densities):
    A,D = state(atoms,densities)
    K = knots(A,D)
    points = set(K)
    for l,r in zip(K,K[1:]):
        m=(l+r)/2
        # derivative at m and constant second derivative on (l,r)
        slope=-sum(w for x,w in A if x>m)
        slope-=sum(d*(hinge(v-m)-hinge(u-m)) for u,v,d in D)
        curv=sum(d for u,v,d in D if u<m<v)
        if curv>0:
            t=m-slope/curv
            if l<t<r: points.add(t)
    value,a=min((potential(A,D,t),t) for t in points)
    return dict(atoms=[[str(x),str(w)] for x,w in A],
                densities=[[str(x) for x in z] for z in D],
                minimum=str(value), witness=str(a),
                verdict='PROVED' if value>=0 else 'DISPROVED')


def verify_cone(c):
    # Alternative reconstruction via three samples per quadratic interval.
    try:
        A,D=state(c['atoms'],c['densities']); K=knots(A,D)
        values=[potential(A,D,x) for x in K]
        for l,r in zip(K,K[1:]):
            u,v,w=[potential(A,D,x) for x in (l,(l+r)/2,r)]
            b2=2*(u+w-2*v); b1=w-u-b2
            if b2>0 and 0 < -b1/(2*b2) < 1:
                values.append(u-b1*b1/(4*b2))
        mn=min(values); x=Q(c['witness'])
        return (x>=0 and potential(A,D,x)==mn==Q(c['minimum']) and
                c['verdict']==('PROVED' if mn>=0 else 'DISPROVED'))
    except (ValueError,TypeError,KeyError,ZeroDivisionError):
        return False


def propose_repairs(atoms,densities):
    A,D=state(atoms,densities); R=knots(A,D)[-1]+1
    return [cone_certificate(A+[(R,c)],D) for c in map(F,['0','1/16','1/8','1/4','1/2','1'])]


GRID=10**24


def outward(lo,hi):
    return F((lo*GRID).__floor__(),GRID), F((hi*GRID).__ceil__(),GRID)


def log_unit(x):
    z=(x-1)/(x+1); n=28
    s=2*sum(z**(2*k+1)/F(2*k+1) for k in range(n))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))


@lru_cache(None)
def log_integer(n):
    if type(n)!=int or n<1: raise ValueError('positive integer required')
    k=n.bit_length()-1
    l,u=log_unit(F(n,2**k)); a,b=log_unit(F(2))
    return outward(l+k*a,u+k*b)


@lru_cache(None)
def gamma_bounds():
    n=1024; h=sum(F(1,k) for k in range(1,n+1)); l,u=log_integer(n)
    return outward(h-u-F(1,n),h-l)


def prime_powers(N):
    is_prime=[True]*(N+1); out=[0]*(N+1)
    for p in range(2,N+1):
        if is_prime[p]:
            for k in range(p*p,N+1,p): is_prime[k]=False
            k=p
            while k<=N: out[k]=p; k*=p
    return out


def centered_bounds(N):
    # G(x)=sum Lambda(n)*(x/n-1)_+ - x log x + (1+gamma)*x.
    pp=prime_powers(N); gl,gu=gamma_bounds()
    rl=ru=sl=su=F(0); bounds=[]
    for n in range(1,N+1):
        rl,ru=outward(rl+sl,ru+su)
        l,u=log_integer(n)
        bounds.append(outward(rl-n*u+n*(1+gl),ru-n*l+n*(1+gu)))
        if pp[n]:
            l,u=log_integer(pp[n]); sl,su=outward(sl+l/n,su+u/n)
    return bounds


def arithmetic_certificate(N,c):
    c=Q(c)
    if type(N)!=int or N<2 or c<0: raise ValueError('N>=2, c>=0 required')
    B=centered_bounds(N); certified=0; unknown=[]; refuted=[]
    for n,(l,u) in enumerate(B,1):
        if (l>0 and l*l>c*c*n) or (u<0 and u*u>c*c*n): refuted.append(n)
    for n in range(1,N):
        # G is concave between integers: G''=-1/x.
        # Its upper deviation from the chord is at most 1/(8n).
        # Concavity of sqrt extends endpoint bounds to the whole interval.
        ok=True
        for k in (n,n+1):
            l,u=B[k-1]; v=max(F(0),-l,u+F(1,8*n))
            ok=ok and v*v<=c*c*k
        if ok: certified+=1
        else: unknown.append(n)
    verdict=('DISPROVED' if refuted else 'PROVED_ON_INTERVAL' if not unknown else 'UNRESOLVED')
    return dict(N=N,c=str(c),domain=[1,N],verdict=verdict,
                intervals_certified=certified,unresolved=unknown,counterexamples=refuted,
                global_RH='UNRESOLVED')


def spectral_demo(N=256):
    cones=propose_repairs([(2,-1)],[(0,2,2)])
    cones.append(cone_certificate([(1,1),(2,-2),(3,1)],[]))
    arithmetic=[arithmetic_certificate(N,c) for c in ['1/2','1','2','3']]
    return dict(cones=cones,arithmetic=arithmetic)


def spectral_verify(d):
    try:
        return (bool(d['cones']) and bool(d['arithmetic']) and
                all(verify_cone(c) for c in d['cones']) and
                all(c==arithmetic_certificate(c['N'],c['c']) for c in d['arithmetic']))
    except (TypeError,ValueError,KeyError,ZeroDivisionError): return False



# ============================================================
# NATIVE REAL ANALYSIS: exact polynomial arithmetic and Sturm witnesses.
# Coefficients are ascending. The empty tuple is the zero polynomial.
# The trusted rule: a nonzero real polynomial is nonnegative on a
# connected open interval iff its sign is positive somewhere and it has
# no interior real roots of odd multiplicity. Continuity handles endpoints.
# ============================================================
from math import comb, factorial
import hashlib
from collections import Counter


def pt(a):
    a=list(map(Q,a))
    while a and not a[-1]: a.pop()
    return tuple(a)


def pa(a,b):
    return pt((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
              for i in range(max(len(a),len(b))))


def ps(a,c): return pt(x*c for x in a)


def pm(a,b):
    if not a or not b: return ()
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return pt(out)


def pw(a,n):
    r=(F(1),)
    for _ in range(n): r=pm(r,a)
    return r


def pd(a): return pt(i*a[i] for i in range(1,len(a)))


def pe(a,x):
    r=F(0)
    for c in reversed(a): r=r*x+c
    return r


def pdiv(a,b):
    if not b: raise ZeroDivisionError('zero polynomial')
    q=[F(0)]*max(0,len(a)-len(b)+1)
    while a and len(a)>=len(b):
        k=len(a)-len(b); t=a[-1]/b[-1]; q[k]=t
        a=pa(a,(F(0),)*k+ps(b,-t))
    return pt(q),a


def pexact(a,b):
    q,r=pdiv(a,b)
    if r: raise ValueError('nonexact polynomial quotient')
    return q


def pgcd(a,b):
    while b: a,b=b,pdiv(a,b)[1]
    return ps(a,1/a[-1]) if a else ()


def pcompose(a,b):
    r=()
    for c in reversed(a): r=pa(pm(r,b),(c,))
    return r


def parity_factor(p):
    # Yun square-free decomposition: p = c * s^2 * o, with o square-free.
    c=p[-1]; f=ps(p,1/c); g=pgcd(f,pd(f)); w=pexact(f,g)
    s=o=(F(1),); i=1
    while len(w)>1:
        y=pgcd(w,g); z=pexact(w,y)
        s=pm(s,pw(z,i//2))
        if i%2: o=pm(o,z)
        w=y; g=pexact(g,y); i+=1
    return c,s,o


def sturm(p):
    if len(p)<2: return [p] if p else []
    seq=[p,pd(p)]
    while True:
        r=ps(pdiv(seq[-2],seq[-1])[1],-1)
        if not r: return seq
        # Positive rescaling preserves the sign sequence.
        seq.append(ps(r,1/abs(r[-1])))


def sign(x): return (x>0)-(x<0)


def variations(seq,at):
    if at in ('+inf','-inf'):
        signs=[sign(p[-1])*(-1 if at=='-inf' and (len(p)-1)%2 else 1)
               for p in seq]
    else: signs=[sign(pe(p,at)) for p in seq]
    signs=[s for s in signs if s]
    return sum(a!=b for a,b in zip(signs,signs[1:]))


def plist(p): return [str(x) for x in p]


def domain_transform(p,domain):
    if domain=={'kind':'real'}: return p,'real',lambda x:x
    if type(domain)!=dict: raise ValueError('invalid domain')
    if set(domain)=={'kind','lower'} and domain['kind']=='ray':
        a=Q(domain['lower']); return pcompose(p,(a,F(1))),'ray',lambda x:a+x
    if set(domain)=={'kind','lower','upper'} and domain['kind']=='interval':
        a,b=Q(domain['lower']),Q(domain['upper'])
        if a>=b: raise ValueError('interval must have positive length')
        d=max(0,len(p)-1); r=()
        for i,c in enumerate(p):
            r=pa(r,ps(pm(pw((a,b),i),pw((F(1),F(1)),d-i)),c))
        return r,'ray',lambda t:(a+b*t)/(1+t)
    raise ValueError('domain must be real, ray or interval')


def in_domain(x,d):
    return (d['kind']=='real' or d['kind']=='ray' and x>=Q(d['lower'])
            or d['kind']=='interval' and Q(d['lower'])<=x<=Q(d['upper']))


def root_signature(o,kind):
    # Strip zero roots at the finite boundary; they do not change signs
    # inside the positive ray. Sturm counts roots strictly inside it.
    if kind=='ray':
        while len(o)>1 and o[0]==0: o=o[1:]
    seq=sturm(o)
    return [variations(seq,'-inf' if kind=='real' else F(0)),
            variations(seq,'+inf')]


def root_bound(p):
    return F(2)+max((abs(x/p[-1]) for x in p[:-1]),default=F(0))


def negative_witness(p,o,kind,budget=512):
    # Rational counterexample construction. No floating-point search.
    B=root_bound(p); lo=-B if kind=='real' else F(0); hi=B
    if kind=='ray':
        if pe(p,lo)<0: return lo
        q=p
        while len(q)>1 and not q[0]: q=q[1:]
        lo=1/root_bound(tuple(reversed(q)))
    if pe(p,lo)<0: return lo
    if pe(p,hi)<0: return hi
    seq=sturm(o)
    if variations(seq,lo)==variations(seq,hi): return None
    for _ in range(budget):
        # A nonroot in the middle third. A degree-d polynomial cannot
        # vanish at d+1 distinct points; endpoints stay off the roots.
        d=len(p)
        t=next(lo+(hi-lo)*F(d+i,3*d) for i in range(d)
               if pe(p,lo+(hi-lo)*F(d+i,3*d))!=0)
        if pe(p,t)<0: return t
        if variations(seq,t)>variations(seq,hi): lo=t
        else: hi=t
    return None


def real_certificate(coefficients,domain):
    p=pt(coefficients); f,kind,back=domain_transform(p,domain)
    base={'coefficients':plist(p),'domain':domain}
    if not f: return {**base,'mode':'zero'}
    c,s,o=parity_factor(f); v=root_signature(o,kind)
    if c>0 and v[0]==v[1]:
        return {**base,'mode':'nonnegative','scale':str(c),'square':plist(s),
                'odd':plist(o),'variations':v}
    t=negative_witness(f,o,kind)
    if t is not None:
        x=back(t)
        if pe(p,x)<0: return {**base,'mode':'negative','point':str(x)}
    return None


def verify_real(c):
    try:
        p=pt(c['coefficients']); d=c['domain']; f,k,_=domain_transform(p,d)
        if c['mode']=='negative':
            x=Q(c['point']); return in_domain(x,d) and pe(p,x)<0
        if c['mode']=='zero': return not f
        if c['mode']!='nonnegative': return False
        a=Q(c['scale']); s,o=pt(c['square']),pt(c['odd'])
        if a<=0 or not s or not o or s[-1]!=1 or o[-1]!=1: return False
        if ps(pm(pm(s,s),o),a)!=f or pgcd(o,pd(o))!=(F(1),): return False
        v=root_signature(o,k)
        return c['variations']==v and v[0]==v[1]
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# ============================================================
# NATIVE FUNCTIONAL ANALYSIS: rational quadratic-form certificates.
# Completing squares supplies a Gram decomposition or exact negative
# direction. A positive semidefinite form is nonnegative for every real
# vector, not merely for vectors used in the search.
# ============================================================

def matrix_q(rows):
    if type(rows)!=list or not rows: raise ValueError('nonempty matrix required')
    A=[list(map(Q,r)) for r in rows]; n=len(A)
    if any(len(r)!=n for r in A) or any(A[i][j]!=A[j][i] for i in range(n) for j in range(n)):
        raise ValueError('symmetric square matrix required')
    return A


def form(A,x):
    return sum((a*x[i]*x[j] for i,r in enumerate(A) for j,a in enumerate(r)),F(0))


def psd_certificate(rows):
    A=matrix_q(rows); R=[r[:] for r in A]; n=len(A); active=set(range(n)); terms=[]
    base={'matrix':[plist(r) for r in A]}
    while active:
        neg=next((i for i in sorted(active) if R[i][i]<0),None)
        pivot=next((i for i in sorted(active) if R[i][i]>0),None)
        if neg is not None or pivot is None:
            x=[F(0)]*n
            if neg is not None: x[neg]=1
            else:
                ij=next(((i,j) for i in sorted(active) for j in sorted(active) if i<j and R[i][j]),None)
                if ij is None: break
                i,j=ij; x[i]=1; x[j]=-sign(R[i][j])
            for p,w,v in reversed(terms):
                x[p]=-sum(v[j]*x[j] for j in range(n) if j!=p)
            return {**base,'mode':'negative','point':plist(x)}
        p=pivot; w=R[p][p]; v=[R[p][j]/w for j in range(n)]
        R=[[R[i][j]-w*v[i]*v[j] for j in range(n)] for i in range(n)]
        terms.append((p,w,v)); active.remove(p)
    return {**base,'mode':'psd','terms':[[str(w),plist(v)] for p,w,v in terms]}


def verify_psd(c):
    try:
        A=matrix_q(c['matrix']); n=len(A)
        if c['mode']=='negative':
            x=list(map(Q,c['point'])); return len(x)==n and form(A,x)<0
        if c['mode']!='psd': return False
        terms=[(Q(w),list(map(Q,v))) for w,v in c['terms']]
        return (all(w>0 and len(v)==n for w,v in terms) and
                all(A[i][j]==sum(w*v[i]*v[j] for w,v in terms)
                    for i in range(n) for j in range(n)))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def quadratic_matrix(variables,expression):
    p=poly_expr(expression,variables); n=len(variables)+1
    A=[[F(0)]*n for _ in range(n)]
    for m,c in p.items():
        ix=[i+1 for i,k in enumerate(m) for _ in range(k)]
        if len(ix)>2: raise ValueError('quadratic degree exceeded')
        i,j=([0]*(2-len(ix))+ix)
        if i==j: A[i][j]+=c
        else: A[i][j]+=c/2; A[j][i]+=c/2
    return A


def quadratic_certificate(v,e):
    A=quadratic_matrix(v,e); c=psd_certificate([plist(r) for r in A])
    if c['mode']=='negative':
        x=list(map(Q,c['point']))
        if not x[0]:
            # By continuity the negative homogeneous direction can be
            # perturbed to a vector whose first coordinate is nonzero.
            for k in range(1,1025):
                x[0]=F(1,2**k)
                if form(A,x)<0: break
            else: return None
        return {'variables':v,'expression':e,'mode':'negative','point':plist([z/x[0] for z in x[1:]])}
    return {'variables':v,'expression':e,'mode':'nonnegative','gram':c}


def verify_quadratic(c):
    try:
        v,e=c['variables'],c['expression']; A=quadratic_matrix(v,e)
        if c['mode']=='negative':
            x=list(map(Q,c['point'])); return len(x)==len(v) and poly_value(poly_expr(e,v),x)<0
        g=c['gram']
        return c['mode']=='nonnegative' and g['mode']=='psd' and matrix_q(g['matrix'])==A and verify_psd(g)
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# ============================================================
# JONES SPECTRAL ORDER: infinite-support exponential density family.
# B(q)=sum c_k exp(-k q), k positive integers.
# S(a)=sum c_k exp(-k a)/k^2. Set y=exp(-a) in (0,1].
# The exact polynomial theorem replaces infinitely many thresholds.
# ============================================================

def exp_poly(rows):
    d={}
    for k,c in rows:
        if type(k)!=int or not 1<=k<=128: raise ValueError('integer decay 1..128 required')
        d[k]=d.get(k,F(0))+Q(c)/k**2
    return pt(d.get(i,F(0)) for i in range(max(d,default=0)+1))


def exp_certificate(rows):
    p=exp_poly(rows); c=real_certificate(plist(p),{'kind':'interval','lower':'0','upper':'1'})
    if c is None: return None
    return {'density':[[k,str(Q(w))] for k,w in rows],'polynomial':c}


def verify_exp(c):
    try:
        p=exp_poly(c['density']); r=c['polynomial']
        return (pt(r['coefficients'])==p and r['domain']=={'kind':'interval','lower':'0','upper':'1'}
                and verify_real(r) and (r['mode']!='negative' or Q(r['point'])>0))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def optimal_atom_repair(atoms,location):
    # For atomic states, the ratio -S(a)/(R-a) is fractional linear
    # between knots, hence its maximum occurs at a knot. At R beyond
    # the support, one atom of precisely this mass is a global repair.
    A,D=state(atoms,[]); R=Q(location); K=knots(A,D)
    if R<=K[-1]: raise ValueError('repair atom must be beyond support')
    w,a=max([(F(0),F(0))]+[(-potential(A,D,x)/(R-x),x) for x in K])
    cert=cone_certificate(A+[(R,w)],[])
    return {'atoms':[[str(x),str(y)] for x,y in A],'location':str(R),
            'mass':str(w),'witness':str(a),'repaired':cert}


def verify_atom_repair(c):
    try:
        A,D=state(c['atoms'],[]); R,w,a=map(Q,[c['location'],c['mass'],c['witness']]); r=c['repaired']
        return (R>knots(A,D)[-1] and w>=0 and 0<=a<R and
                (w==0 or potential(A,D,a)+w*(R-a)==0) and
                state(r['atoms'],r['densities'])==(A+[(R,w)],[]) and
                r['verdict']=='PROVED' and verify_cone(r))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def mixed_repair(atoms,densities,location,steps=16):
    # Safe upper/lower bracket on the optimal mass for mixed density.
    A,D=state(atoms,densities); R=Q(location); K=knots(A,D)
    if R<=K[-1] or type(steps)!=int or not 0<=steps<=100: raise ValueError('bad repair parameters')
    raw=cone_certificate(A,D); m=Q(raw['minimum'])
    hi=max(F(0),-m/(R-K[-1])); lo=F(0); bad=None
    good=cone_certificate(A+[(R,hi)],D)
    for _ in range(steps):
        mid=(lo+hi)/2; test=cone_certificate(A+[(R,mid)],D)
        if test['verdict']=='PROVED': hi=mid; good=test
        else: lo=mid; bad=test
    return {'atoms':[[str(x),str(w)] for x,w in A],
            'densities':[plist(z) for z in D],'location':str(R),
            'lower':str(lo),'upper':str(hi),'lower_refutation':bad,'upper_proof':good}


def verify_mixed_repair(c):
    try:
        A,D=state(c['atoms'],c['densities']); R,lo,hi=map(Q,[c['location'],c['lower'],c['upper']])
        def bound(r,w,v):
            return (state(r['atoms'],r['densities'])==(A+[(R,w)],D) and r['verdict']==v and verify_cone(r))
        return (R>knots(A,D)[-1] and 0<=lo<=hi and bound(c['upper_proof'],hi,'PROVED')
                and (lo==0 and c['lower_refutation'] is None or bound(c['lower_refutation'],lo,'DISPROVED')))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

def exp_repair_polynomial(rows,k):
    p=exp_poly(rows)
    if type(k)!=int or not 1<=k<=128 or any(p[:k]):
        raise ValueError('repair decay must not exceed the slowest nonzero decay')
    return p[k:] if len(p)>k else ()


def exponential_repair(rows,k,steps=20):
    # Adding w*exp(-kq) changes the stop-loss polynomial by w*y^k/k^2.
    # Divide by y^k (positive for every finite threshold). The optimal
    # w is k^2 max(0,-min_{0<=y<=1} P(y)/y^k). The endpoint y=0
    # denotes a limit; a strict negative there persists for nearby y>0.
    q=exp_repair_polynomial(rows,k)
    if type(steps)!=int or not 0<=steps<=100: raise ValueError('bad repair budget')
    lo,y=max([(F(0),F(0))]+[(-k*k*pe(q,t),t) for t in (F(0),F(1))])
    hi=k*k*sum((-x for x in q if x<0),F(0)); hi=max(hi,lo)
    domain={'kind':'interval','lower':'0','upper':'1'}
    def prove(w): return real_certificate(plist(pa(q,(w/(k*k),))),domain)
    trial=prove(lo)
    if trial is None: return None
    if trial['mode']!='negative': hi=lo; upper=trial
    else:
        upper=prove(hi)
        if upper is None or upper['mode']=='negative': raise RuntimeError('safe repair rejected')
        for _ in range(steps):
            if lo==hi: break
            mid=(lo+hi)/2; c=prove(mid)
            if c is None: break
            if c['mode']!='negative': hi=mid; upper=c
            else:
                t=Q(c['point']); w=-k*k*pe(q,t)
                if w>lo: lo=w; y=t
    return {'density':[[a,str(Q(b))] for a,b in rows],'decay':k,
            'lower':str(lo),'upper':str(hi),'witness_y':str(y),'upper_proof':upper}


def verify_exponential_repair(c):
    try:
        k=c['decay']; q=exp_repair_polynomial(c['density'],k)
        lo,hi,y=map(Q,[c['lower'],c['upper'],c['witness_y']]); p=c['upper_proof']
        return (0<=lo<=hi and 0<=y<=1 and (lo==0 or lo==-k*k*pe(q,y))
                and p['domain']=={'kind':'interval','lower':'0','upper':'1'}
                and pt(p['coefficients'])==pa(q,(hi/(k*k),))
                and p['mode']!='negative' and verify_real(p))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


# ============================================================
# CONVEX DUALITY AND COERCIVITY: pairing with normalized observables.
# phi(0)=phi'(0)=0; phi''>=k>=0; S>=0 implies
# integral phi dB >= k integral S = (k/2) integral q^2 dB.
# For the supported state families the moments are exact rational numbers.
# ============================================================

def moment(spec,n):
    if spec['kind']=='compact':
        A,D=state(spec['atoms'],spec['densities'])
        return sum((w*x**n for x,w in A),F(0))+sum((d*(r**(n+1)-l**(n+1))/(n+1) for l,r,d in D),F(0))
    if spec['kind']=='exponential':
        exp_poly(spec['density'])
        return sum((Q(w)*F(factorial(n),k**(n+1)) for k,w in spec['density']),F(0))
    raise ValueError('unknown spectral state')


def dual_certificate(spec,phi,k):
    p=pt(phi); k=Q(k)
    if k<0 or pe(p,F(0)) or pe(pd(p),F(0)): raise ValueError('normalized convex observable required')
    d=real_certificate(plist(pa(pd(pd(p)),(-k,))),{'kind':'ray','lower':'0'})
    s=cone_certificate(spec['atoms'],spec['densities']) if spec['kind']=='compact' else exp_certificate(spec['density'])
    if d is None or d['mode']=='negative' or s is None: return None
    if spec['kind']=='compact' and s['verdict']!='PROVED' or spec['kind']=='exponential' and s['polynomial']['mode']=='negative': return None
    val=sum((w*moment(spec,i) for i,w in enumerate(p)),F(0)); bound=k*moment(spec,2)/2
    return {'state':spec,'phi':plist(p),'curvature_floor':str(k),'curvature':d,
            'cone':s,'pairing':str(val),'lower_bound':str(bound)}


def verify_dual(c):
    try:
        p=pt(c['phi']); k=Q(c['curvature_floor']); d=c['curvature']; s=c['cone']; spec=c['state']
        if k<0 or pe(p,F(0)) or pe(pd(p),F(0)): return False
        if (d['mode']=='negative' or d['domain']!={'kind':'ray','lower':'0'} or
            pt(d['coefficients'])!=pa(pd(pd(p)),(-k,)) or not verify_real(d)): return False
        if spec['kind']=='compact':
            if s['verdict']!='PROVED' or state(s['atoms'],s['densities'])!=state(spec['atoms'],spec['densities']) or not verify_cone(s): return False
        elif spec['kind']=='exponential':
            if s['polynomial']['mode']=='negative' or exp_poly(s['density'])!=exp_poly(spec['density']) or not verify_exp(s): return False
        else: return False
        val=sum((w*moment(spec,i) for i,w in enumerate(p)),F(0)); bound=k*moment(spec,2)/2
        return Q(c['pairing'])==val and Q(c['lower_bound'])==bound and val>=bound>=0
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# ============================================================
# NATIVE INDUCTION: polynomial sequence identities over all natural n.
# Certifies F(0)=0 and F(n+1)-F(n)=0 exactly as polynomials.
# The induction rule applies to the specific arithmetic statement.
# ============================================================

def induction_certificate(coefficients):
    p=pt(coefficients); delta=pa(pcompose(p,(F(1),F(1))),ps(p,-1))
    if pe(p,F(0))==0 and not delta:
        return {'coefficients':plist(p),'mode':'induction','base':'0','difference':[]}
    for n in range(len(p)+1):
        if pe(p,F(n))!=0: return {'coefficients':plist(p),'mode':'counterexample','n':n}
    return None


def verify_induction(c):
    try:
        p=pt(c['coefficients'])
        if c['mode']=='counterexample': return type(c['n'])==int and c['n']>=0 and pe(p,F(c['n']))!=0
        return (c['mode']=='induction' and Q(c['base'])==pe(p,F(0))==0 and
                pt(c['difference'])==pa(pcompose(p,(F(1),F(1))),ps(p,-1))==())
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# More useful induction: certify closed form for an accumulated sequence
# sum_{k=0}^{n-1} g(k) = F(n) with F(0)=0 and F(n+1)-F(n)=g(n).
def sum_certificate(term,closed_form):
    g,p=pt(term),pt(closed_form); diff=pa(pcompose(p,(F(1),F(1))),ps(p,-1)); base={'term':plist(g),'closed_form':plist(p)}
    if pe(p,F(0))==0 and diff==g: return {**base,'mode':'induction','difference':plist(diff)}
    acc=F(0)
    for n in range(max(len(p),len(g)+1)+2):
        if acc!=pe(p,F(n)): return {**base,'mode':'counterexample','n':n}
        acc+=pe(g,F(n))
    return None


def verify_sum(c):
    try:
        g,p=pt(c['term']),pt(c['closed_form'])
        if c['mode']=='counterexample':
            n=c['n']; return type(n)==int and 0<=n<=100000 and sum(pe(g,F(k)) for k in range(n))!=pe(p,F(n))
        return c['mode']=='induction' and pe(p,F(0))==0 and pt(c['difference'])==pa(pcompose(p,(F(1),F(1))),ps(p,-1))==g
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def discover_sum(term):
    # Exact triangular elimination of the finite-difference operator.
    g=pt(term); r=g; p=()
    while r:
        d=len(r); z=(F(0),)*d+(r[-1]/d,)
        p=pa(p,z); r=pa(r,ps(pa(pcompose(z,(F(1),F(1))),ps(z,-1)),-1))
    return sum_certificate(plist(g),plist(p))

# ============================================================
# CENTERED ARITHMETIC: rigorous finite continuous interval search.
# Sharpen the Euler constant enclosure with a convergent telescoping
# bound: 1/(2(n+1)) <= H_n-log n-gamma <= 1/(2n).
# Indeed d_k=log(1+1/k)-1/(k+1)=integral_0^1 (1-t)/((k+t)(k+1)) dt,
# bounded between 1/(2(k+1)^2) and 1/(2k(k+1)); sum and integral compare.
# ============================================================
@lru_cache(None)
def gamma_bounds():
    n=1024; h=sum(F(1,k) for k in range(1,n+1)); l,u=log_integer(n)
    return outward(h-u-F(1,2*n),h-l-F(1,2*(n+1)))


@lru_cache(maxsize=4)
def centered_bounds_cached(N): return centered_bounds(N)


def arithmetic_certificate(N,c):
    c=Q(c)
    if type(N)!=int or not 2<=N<=100000 or c<0: raise ValueError('2<=N<=100000 and c>=0 required')
    B=centered_bounds_cached(N); certified=0; unknown=[]; refuted=[]
    for n,(l,u) in enumerate(B,1):
        if (l>0 and l*l>c*c*n) or (u<0 and u*u>c*c*n): refuted.append(n)
    for n in range(1,N):
        if n==1:
            # On [1,2], the ramp term is identically zero and
            # G(x)/sqrt(x)=sqrt(x)*(1+gamma-log x) is positive and
            # decreasing: its derivative is (gamma-1-log x)/(2 sqrt x).
            # The certified gamma and log(2) bounds establish these signs.
            gl,gu=gamma_bounds(); _,log2hi=log_integer(2)
            if gl>=0 and gu<1 and log2hi<1+gl and 1+gu<=c:
                certified+=1; continue
        ok=True
        for k in (n,n+1):
            l,u=B[k-1]; v=max(F(0),-l,u+F(1,8*n)); ok=ok and v*v<=c*c*k
        if ok: certified+=1
        else: unknown.append(n)
    return {'N':N,'c':str(c),'domain':[1,N],'verdict':'DISPROVED' if refuted else 'PROVED_ON_INTERVAL' if not unknown else 'UNRESOLVED',
            'intervals_certified':certified,'unresolved':unknown,'counterexamples':refuted,'global_RH':'UNRESOLVED'}


def centered_discovery(N,steps=12):
    # Two separate searches: a lower bound requires a verified counterexample;
    # an upper bound requires a continuous-interval proof. UNKNOWN is not a
    # refutation. Brackets need not converge to zero width due to enclosures.
    if type(steps)!=int or not 0<=steps<=64: raise ValueError('bad step count')
    lo=F(0); hi=F(1); low=arithmetic_certificate(N,lo); high=arithmetic_certificate(N,hi)
    while high['verdict']!='PROVED_ON_INTERVAL':
        hi*=2; high=arithmetic_certificate(N,hi)
    a,b=lo,hi
    for _ in range(steps):
        mid=(a+b)/2; c=arithmetic_certificate(N,mid)
        if c['verdict']=='DISPROVED': lo=mid; low=c; a=mid
        else: b=mid
    a,b=lo,hi
    for _ in range(steps):
        mid=(a+b)/2; c=arithmetic_certificate(N,mid)
        if c['verdict']=='PROVED_ON_INTERVAL': hi=mid; high=c; b=mid
        else: a=mid
    return {'N':N,'lower':str(lo),'upper':str(hi),'refutation':low,'proof':high,'global_RH':'UNRESOLVED'}


def verify_centered(c):
    try:
        N=c['N']; lo,hi=Q(c['lower']),Q(c['upper']); a,b=c['refutation'],c['proof']
        return (0<=lo<hi and c['global_RH']=='UNRESOLVED' and a==arithmetic_certificate(N,lo)
                and b==arithmetic_certificate(N,hi) and a['verdict']=='DISPROVED' and b['verdict']=='PROVED_ON_INTERVAL')
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

def centered_extremum(N):
    # On [1,2], |G(x)|/sqrt(x) decreases from 1+gamma. On [2,N]
    # a verified 3/2 bound is strictly below 1+gamma. This gives an
    # exact symbolic supremum, not merely a grid maximum or decimal.
    a=arithmetic_certificate(N,'3/2'); gl,gu=gamma_bounds(); _,lu=log_integer(2)
    if gl>F(1,2) and gu<1 and lu<1+gl and set(a['unresolved'])<={1}:
        return {'N':N,'maximum':'1+EulerGamma','attained_at':'1',
                'gamma_interval':[str(gl),str(gu)],'remaining_bound':a,
                'global_RH':'UNRESOLVED'}
    return None


def verify_centered_extremum(c):
    try:
        gl,gu=gamma_bounds(); _,lu=log_integer(2); a=c['remaining_bound']
        return (c['maximum']=='1+EulerGamma' and c['attained_at']=='1' and
                c['gamma_interval']==[str(gl),str(gu)] and c['global_RH']=='UNRESOLVED' and
                gl>F(1,2) and gu<1 and lu<1+gl and
                a==arithmetic_certificate(c['N'],'3/2') and set(a['unresolved'])<={1})
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


# ============================================================
# REAL CALCULUS, OPERATOR INEQUALITIES, AND ALGEBRAIC GEOMETRY.
# These are native theorem rules with explicit, limited domains.
# ============================================================
def calculus_poly(job):
    p=pt(job['coefficients']); mode=job['property']; d=job['domain']
    if mode=='monotone': return [pd(p)]
    if mode=='convex': return [pd(pd(p))]
    if mode=='strong_convex':
        k=Q(job['constant'])
        if k<0: raise ValueError('negative curvature floor')
        return [pa(pd(pd(p)),(-k,))]
    if mode=='lipschitz':
        k=Q(job['constant'])
        if k<0: raise ValueError('negative Lipschitz constant')
        return [pa((k,),pd(p)),pa((k,),ps(pd(p),-1))]
    raise ValueError('unsupported calculus property')


def calculus_certificate(job):
    polys=calculus_poly(job); cs=[]
    for p in polys:
        c=real_certificate(plist(p),job['domain'])
        if c is None: return None
        cs.append(c)
    return {'checks':cs}


def verify_calculus(job,c):
    try:
        polys=calculus_poly(job); cs=c['checks']
        return len(cs)==len(polys) and all(pt(r['coefficients'])==p and r['domain']==job['domain'] and verify_real(r) for p,r in zip(polys,cs))
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False


def rect(rows):
    if type(rows)!=list or not rows or not rows[0]: raise ValueError('nonempty rectangular matrix required')
    A=[list(map(Q,r)) for r in rows]
    if any(len(r)!=len(A[0]) for r in A): raise ValueError('ragged matrix')
    return A


def operator_matrix(job):
    A=rect(job['matrix']); k=Q(job['constant']); n=len(A[0]); mode=job['property']
    if k<0 or mode not in ('upper_norm','lower_norm'): raise ValueError('invalid operator bound')
    s=1 if mode=='upper_norm' else -1
    return [[s*(k*k*int(i==j)-sum(r[i]*r[j] for r in A)) for j in range(n)] for i in range(n)]


def hermitian_matrix(job):
    # Entries are [real, imaginary] rational pairs. Realification maps
    # z*Hz to [Re z, Im z]^T [[Re H,-Im H],[Im H,Re H]] [Re z, Im z].
    H=job['matrix']; n=len(H)
    if not n or any(len(r)!=n for r in H): raise ValueError('square matrix required')
    R=[[Q(z[0]) for z in r] for r in H]; I=[[Q(z[1]) for z in r] for r in H]
    if any(len(z)!=2 for r in H for z in r) or any(R[i][j]!=R[j][i] or I[i][j]!=-I[j][i] for i in range(n) for j in range(n)):
        raise ValueError('Hermitian matrix required')
    return [R[i]+[-x for x in I[i]] for i in range(n)]+[I[i]+R[i] for i in range(n)]


def poly_add_dict(a,b):
    c=dict(a)
    for m,x in b.items(): c[m]=c.get(m,F(0))+x
    return {m:x for m,x in c.items() if x}


def poly_mul_dict(a,b):
    c={}
    for m,x in a.items():
        for n,y in b.items():
            k=tuple(i+j for i,j in zip(m,n)); c[k]=c.get(k,F(0))+x*y
    return {m:x for m,x in c.items() if x}


def rational_linear_solve(A,b,n):
    # Solve a rectangular rational system by Gauss-Jordan elimination.
    M=[list(r)+[x] for r,x in zip(A,b)]; p=[]; k=0
    for j in range(n):
        i=next((i for i in range(k,len(M)) if M[i][j]),None)
        if i is None: continue
        M[k],M[i]=M[i],M[k]; t=M[k][j]; M[k]=[x/t for x in M[k]]
        for i in range(len(M)):
            if i==k or not M[i][j]: continue
            t=M[i][j]; M[i]=[x-t*y for x,y in zip(M[i],M[k])]
        p.append(j); k+=1
        if k==len(M): break
    if any(not any(r[:-1]) and r[-1] for r in M): return None
    x=[F(0)]*n
    for i,j in enumerate(p): x[j]=M[i][-1]
    return x


def monomials(n,d):
    if n==0:
        yield (); return
    for i in range(d+1):
        for tail in monomials(n-1,d-i): yield (i,)+tail


def monomial_text(m,v):
    terms=[f'(^ {x} {k})' for x,k in zip(v,m) if k]
    return '(* '+' '.join(terms)+')' if terms else '1'


def ideal_certificate(job):
    # A polynomial identity target=sum multiplier_i * generator_i proves
    # target vanishes on the common zero locus over any Q-algebra.
    v=job['variables']; target=poly_expr(job['target'],v); gs=[poly_expr(t,v) for t in job['generators']]
    d=job.get('degree',2)
    if type(d)!=int or not 0<=d<=8 or len(v)>8 or len(gs)>32: raise ValueError('ideal search budget exceeded')
    if not gs: raise ValueError('nonempty generator list required')
    if comb(len(v)+d,d)*len(gs)>600: return None
    ms=list(monomials(len(v),d)); cols=[poly_mul_dict(g,{m:F(1)}) for g in gs for m in ms]
    keys=sorted(set(target).union(*(set(c) for c in cols)))
    if len(keys)*len(cols)>200000: return None
    x=rational_linear_solve([[c.get(k,F(0)) for c in cols] for k in keys],[target.get(k,F(0)) for k in keys],len(cols))
    if x is None: return None
    multipliers=[]
    for i in range(len(gs)):
        terms=[f'(* {w} {monomial_text(m,v)})' for m,w in zip(ms,x[i*len(ms):(i+1)*len(ms)]) if w]
        multipliers.append('(+ '+' '.join(terms)+')' if terms else '0')
    return {'multipliers':multipliers}


def verify_ideal(job,c):
    try:
        v=job['variables']; gs=job['generators']; ms=c['multipliers']; out={}
        if not gs or len(gs)!=len(ms): return False
        for g,m in zip(gs,ms): out=poly_add_dict(out,poly_mul_dict(poly_expr(g,v),poly_expr(m,v)))
        return out==poly_expr(job['target'],v)
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError): return False

# ============================================================
# PROOF LEDGER: exact claim binding, separate evidence replay,
# deterministic SHA-256 identifiers, and explicit scope.
# A hash is an integrity identifier, not a proof or signature.
# ============================================================
SCOPES={
 'real':'Univariate rational polynomial on the specified real domain.',
 'psd':'Quadratic form on every real vector of the specified dimension.',
 'quadratic':'Quadratic polynomial on all real assignments.',
 'cone':'Every real threshold a>=0 for the supplied compact signed state.',
 'exponential':'Every real threshold a>=0 for the supplied exponentially decaying signed density.',
 'exponential_repair':'Certified optimal mass or bracket for a slow exponential repair of the supplied state.',
 'atomic_repair':'Optimal nonnegative mass at the fixed location for the supplied atomic state.',
 'mixed_repair':'Certified bracket for optimal mass at the fixed location for the supplied mixed state.',
 'dual':'Normalized polynomial observable and curvature floor for the supplied spectral state.',
 'centered_extremum':'Exact symbolic supremum of |G(x)|/sqrt(x) on the continuous interval [1,N].',
 'centered':'Continuous arithmetic interval [1,N]; no unbounded conclusion.',
 'sum':'All nonnegative integer n for the specified polynomial sum.',
 'discover_sum':'All nonnegative integer n for the specified polynomial summand.',
 'calculus':'Specified polynomial property on the specified real domain.',
 'operator':'Norm inequality for every vector of the specified finite-dimensional real space.',
 'hermitian':'Nonnegativity for every complex vector of the specified finite dimension.',
 'ideal':'Target vanishes on the common zero locus of the supplied polynomial equations.',
 'logic':'Classical first-order consequence of exactly the supplied axioms.',
 'repair':'Inclusion-minimal repair within the specified candidate language, with finite consistency witness.',
 'algebra':'Specified polynomial identity or inequality over real assignments.',
 'sat':'Satisfiability of the specified finite Boolean instance.',
 'millennium':'Scoped research certificates; no promotion to a global prize solution.'}


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()


def evidence_verdict(j,c):
    k=j['kind']
    if k=='real':
        if pt(c['coefficients'])==pt(j['coefficients']) and c['domain']==j['domain'] and verify_real(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
    elif k=='psd':
        if matrix_q(c['matrix'])==matrix_q(j['matrix']) and verify_psd(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
    elif k=='quadratic':
        if c['variables']==j['variables'] and c['expression']==j['expression'] and verify_quadratic(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
    elif k=='cone':
        if state(c['atoms'],c['densities'])==state(j['atoms'],j['densities']) and verify_cone(c): return c['verdict']
    elif k=='exponential':
        if exp_poly(c['density'])==exp_poly(j['density']) and verify_exp(c): return 'DISPROVED' if c['polynomial']['mode']=='negative' else 'PROVED'
    elif k=='exponential_repair':
        if exp_poly(c['density'])==exp_poly(j['density']) and c['decay']==j['decay'] and verify_exponential_repair(c): return 'CERTIFIED_OPTIMAL_REPAIR' if Q(c['lower'])==Q(c['upper']) else 'CERTIFIED_REPAIR_BRACKET'
    elif k=='atomic_repair':
        if state(c['atoms'],[])==state(j['atoms'],[]) and Q(c['location'])==Q(j['location']) and verify_atom_repair(c): return 'CERTIFIED_OPTIMAL_REPAIR'
    elif k=='mixed_repair':
        if state(c['atoms'],c['densities'])==state(j['atoms'],j['densities']) and Q(c['location'])==Q(j['location']) and verify_mixed_repair(c): return 'CERTIFIED_REPAIR_BRACKET'
    elif k=='dual':
        if c['state']==j['state'] and pt(c['phi'])==pt(j['phi']) and Q(c['curvature_floor'])==Q(j['curvature_floor']) and verify_dual(c): return 'PROVED'
    elif k=='centered_extremum':
        if c['N']==j['N'] and verify_centered_extremum(c): return 'PROVED_ON_INTERVAL'
    elif k=='centered':
        if c['N']==j['N'] and verify_centered(c): return 'CERTIFIED_INTERVAL_BRACKET'
    elif k in ('sum','discover_sum'):
        if pt(c['term'])==pt(j['term']) and (k=='discover_sum' or pt(c['closed_form'])==pt(j['closed_form'])) and verify_sum(c):
            if k=='discover_sum' and c['mode']!='induction': return None
            return 'PROVED' if c['mode']=='induction' else 'DISPROVED'
    elif k=='calculus':
        if verify_calculus(j,c):
            # Negative derivative witnesses at an endpoint imply a negative
            # derivative nearby in the interval, hence a property failure.
            return 'DISPROVED' if any(r['mode']=='negative' for r in c['checks']) else 'PROVED'
    elif k in ('operator','hermitian'):
        A=operator_matrix(j) if k=='operator' else hermitian_matrix(j)
        if matrix_q(c['matrix'])==A and verify_psd(c): return 'DISPROVED' if c['mode']=='negative' else 'PROVED'
    elif k=='ideal':
        if verify_ideal(j,c): return 'PROVED'
    elif k=='logic':
        if check(c,j['axioms'],j['goal']): return 'PROVED' if c['kind']=='tableau' else 'DISPROVED'
    elif k=='repair':
        candidates=j.get('candidates',repair_candidates(j['axioms'],j['goal']))
        candidates=[x for x in candidates if x not in j['axioms'] and parse(x)!=parse(j['goal'])]
        if c and all(set(r['additions'])<=set(candidates) and len(r['additions'])<=j.get('max_additions',2) and verify_repair(j['axioms'],j['goal'],r) for r in c): return 'CERTIFIED_REPAIR'
    elif k=='algebra':
        if all(c[x]==j[x] for x in ('variables','expression','relation')) and verify_algebra(c): return 'DISPROVED' if c['mode']=='counterexample' else 'PROVED'
    elif k=='sat':
        if c['n']==j['n'] and c['clauses']==j['clauses'] and verify_sat(c): return c['verdict']
    elif k=='millennium':
        if verify_ledger(c) and set(c['tracks'])==(set(TRACKS) if j['track']=='all' else {j['track']}) and ('rh' not in c['tracks'] or all(x['limit']==j.get('N',1000) for x in c['tracks']['rh']['certificates'])):
            return 'SCOPED_RESEARCH'
    return None


def solve_job(j):
    k=j['kind']; c=None
    if k not in SCOPES: raise ValueError('unknown job kind')
    if k=='real': c=real_certificate(j['coefficients'],j['domain'])
    elif k=='psd': c=psd_certificate(j['matrix'])
    elif k=='quadratic': c=quadratic_certificate(j['variables'],j['expression'])
    elif k=='cone': c=cone_certificate(j['atoms'],j['densities'])
    elif k=='exponential': c=exp_certificate(j['density'])
    elif k=='exponential_repair': c=exponential_repair(j['density'],j['decay'],j.get('steps',20))
    elif k=='atomic_repair': c=optimal_atom_repair(j['atoms'],j['location'])
    elif k=='mixed_repair': c=mixed_repair(j['atoms'],j['densities'],j['location'],j.get('steps',16))
    elif k=='dual': c=dual_certificate(j['state'],j['phi'],j['curvature_floor'])
    elif k=='centered_extremum': c=centered_extremum(j['N'])
    elif k=='centered': c=centered_discovery(j['N'],j.get('steps',12))
    elif k=='sum': c=sum_certificate(j['term'],j['closed_form'])
    elif k=='discover_sum': c=discover_sum(j['term'])
    elif k=='calculus': c=calculus_certificate(j)
    elif k in ('operator','hermitian'): c=psd_certificate([plist(r) for r in (operator_matrix(j) if k=='operator' else hermitian_matrix(j))])
    elif k=='ideal': c=ideal_certificate(j)
    elif k=='logic': c=solve(j['axioms'],j['goal'],**j.get('budget',{}))['certificate']
    elif k=='repair': c=repair(j['axioms'],j['goal'],j.get('candidates'),j.get('max_additions',2),**j.get('budget',{}))['repairs'] or None
    elif k=='algebra': c=algebra_solve(j)['certificate']
    elif k=='sat':
        n,cl=j['n'],j['clauses']
        if type(n)!=int or n<1 or any(type(l)!=int or not 1<=abs(l)<=n for a in cl for l in a): raise ValueError('invalid SAT job')
        r=sat_search(n,cl,j.get('budget',100000)); c=r if r['verdict']!='UNRESOLVED' else None
    elif k=='millennium': c=run_prizes(j['track'],j.get('N',1000))
    v='UNRESOLVED' if c is None else evidence_verdict(j,c)
    if v is None: raise RuntimeError('native verifier rejected generated evidence')
    r={'schema':'agent-gi11-v1','claim':j,'scope':SCOPES[k],'verdict':v,'evidence':c}
    return {**r,'sha256':digest(r)}


def verify_report(r,expected=None):
    try:
        if set(r)!={'schema','claim','scope','verdict','evidence','sha256'} or r['schema']!='agent-gi11-v1': return False
        if expected is not None and r['claim']!=expected: return False
        if digest({k:v for k,v in r.items() if k!='sha256'})!=r['sha256']: return False
        j=r['claim']; c=r['evidence']
        if r['scope']!=SCOPES[j['kind']]: return False
        if c is None: return r['verdict']=='UNRESOLVED'
        return evidence_verdict(j,c)==r['verdict'] and r['verdict'] is not None
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError,RecursionError): return False

# A compositional proof DAG. Each leaf is a verified native real-polynomial
# certificate. The only inference rules are nonnegative addition, product,
# and scaling. Every derived polynomial is reconstructed from its parents.
def verify_dag(d):
    try:
        if set(d)!={'schema','nodes','conclusion'} or d['schema']!='agent-gi11-real-dag-v1': return False
        proved={}
        for node in d['nodes']:
            i=node['id']; body={k:v for k,v in node.items() if k!='id'}
            if i!=digest(body) or i in proved: return False
            p=pt(node['coefficients']); dom=node['domain']; rule=node['rule']; domain_transform(p,dom)
            if rule=='leaf':
                c=node['certificate']
                if c['mode']=='negative' or not verify_real(c) or pt(c['coefficients'])!=p or c['domain']!=dom: return False
            elif rule in ('add','multiply','scale'):
                parents=[proved[x] for x in node['parents']]
                if any(d!=dom for _,d in parents): return False
                if rule=='scale':
                    a=Q(node['scalar'])
                    if len(parents)!=1 or a<0 or ps(parents[0][0],a)!=p: return False
                else:
                    if len(parents)!=2: return False
                    f=pa if rule=='add' else pm
                    if f(parents[0][0],parents[1][0])!=p: return False
            else: return False
            proved[i]=(p,dom)
        return bool(proved) and d['conclusion'] in proved
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,AttributeError,RecursionError): return False


def dag_demo():
    dom={'kind':'real'}; nodes=[]
    def add_node(body):
        i=digest(body); nodes.append({'id':i,**body}); return i
    p=pt([1,-2,1]); q=pt([1,0,1]); r=pm(p,q)
    ids=[add_node({'rule':'leaf','coefficients':plist(x),'domain':dom,'certificate':real_certificate(plist(x),dom)}) for x in (p,q)]
    i=add_node({'rule':'multiply','coefficients':plist(r),'domain':dom,'parents':ids})
    return {'schema':'agent-gi11-real-dag-v1','nodes':nodes,'conclusion':i}

# ============================================================
# PRACTITIONER LAB: proposal, adversarial testing, verification.
# ============================================================
REAL={'kind':'real'}
RAY={'kind':'ray','lower':'0'}
UNIT={'kind':'interval','lower':'0','upper':'1'}


def example_jobs(N=1000):
    # The exponential example B=e^-q-8e^-2q+9e^-3q has
    # S(a)=e^-a(1-e^-a)^2, globally nonnegative despite signed density.
    E={'kind':'exponential','density':[[1,'1'],[2,'-8'],[3,'9']]}
    return [
      ('real_repeated_irrational_roots',{'kind':'real','coefficients':['4','0','-4','0','1'],'domain':REAL}),
      ('real_negative_between_roots',{'kind':'real','coefficients':['2','0','-3','0','1'],'domain':REAL}),
      ('real_halfline_odd_degree',{'kind':'real','coefficients':['0','1','-2','1'],'domain':RAY}),
      ('real_interval_nonnegative',{'kind':'real','coefficients':['0','1','-1'],'domain':UNIT}),
      ('real_interval_false',{'kind':'real','coefficients':['1/9','-1','1'],'domain':UNIT}),
      ('quadratic_auto_sos',{'kind':'quadratic','variables':['x','y'],'expression':'(+ (^ (- x y) 2) (^ (+ x 1) 2))'}),
      ('quadratic_false',{'kind':'quadratic','variables':['x','y'],'expression':'(+ (* x y) 1)'}),
      ('psd_singular',{'kind':'psd','matrix':[[1,2,3],[2,4,6],[3,6,9]]}),
      ('psd_indefinite',{'kind':'psd','matrix':[[2,1,0],[1,0,1],[0,1,0]]}),
      ('compact_signed_cone',{'kind':'cone','atoms':[[1,1],[2,-2],[3,1]],'densities':[]}),
      ('compact_failed_cone',{'kind':'cone','atoms':[[2,-1]],'densities':[[0,2,2]]}),
      ('exponential_cone',E),
      ('exponential_false',{'kind':'exponential','density':[[1,1],[2,-12],[3,9]]}),
      ('optimal_exponential_repair',{'kind':'exponential_repair','density':[[1,1],[2,-12],[3,9]],'decay':1}),
      ('optimal_atomic_repair',{'kind':'atomic_repair','atoms':[[1,1],[2,-2]],'location':'3'}),
      ('mixed_repair',{'kind':'mixed_repair','atoms':[[2,-1]],'densities':[[0,2,2]],'location':'3','steps':20}),
      ('dual_coercivity',{'kind':'dual','state':E,'phi':['0','0','1','0','1'],'curvature_floor':'2'}),
      ('centered_arithmetic',{'kind':'centered','N':N,'steps':12}),
      ('centered_exact_extremum',{'kind':'centered_extremum','N':N}),
      ('discover_sum_cubes',{'kind':'discover_sum','term':[0,0,0,1]}),
      ('sum_false',{'kind':'sum','term':[0,1],'closed_form':[0,0,1]}),
      ('strong_convexity',{'kind':'calculus','coefficients':[0,0,1,0,1],'property':'strong_convex','constant':'2','domain':REAL}),
      ('lipschitz_bound',{'kind':'calculus','coefficients':[0,0,1],'property':'lipschitz','constant':'2','domain':UNIT}),
      ('lipschitz_false',{'kind':'calculus','coefficients':[0,0,1],'property':'lipschitz','constant':'1','domain':UNIT}),
      ('operator_contraction',{'kind':'operator','matrix':[['3/5','4/5'],['-4/5','3/5']],'property':'upper_norm','constant':'1'}),
      ('operator_gap',{'kind':'operator','matrix':[[2,0],[0,3]],'property':'lower_norm','constant':'2'}),
      ('operator_false',{'kind':'operator','matrix':[[1,0],[0,3]],'property':'upper_norm','constant':'2'}),
      ('hermitian_positive',{'kind':'hermitian','matrix':[[[1,0],[0,1]],[[0,-1],[1,0]]]}),
      ('ideal_elimination',{'kind':'ideal','variables':['x','y'],'generators':['(- y (^ x 2))','(- (^ y 2) 1)'],'target':'(- (^ x 4) 1)','degree':2}),
      ('logic_injective',{'kind':'logic','axioms':['(forall ?x (= (f (f ?x)) ?x))'],'goal':'(forall ?x (forall ?y (implies (= (f ?x) (f ?y)) (= ?x ?y))))'}),
      ('logic_countermodel',{'kind':'logic','axioms':['(forall ?x (= (f (f ?x)) ?x))'],'goal':'(forall ?x (= (f ?x) ?x))'}),
      ('logic_repair',{'kind':'repair','axioms':['P'],'goal':'Q','candidates':['(implies P Q)'],'max_additions':1}),
      ('algebra_cauchy',{'kind':'algebra','variables':['x','y','z','w'],'relation':'>=','expression':'(- (* (+ (^ x 2) (^ y 2)) (+ (^ z 2) (^ w 2))) (^ (+ (* x z) (* y w)) 2))','squares':[['1','(- (* x w) (* y z))']]}),
      ('sat_unsat',{'kind':'sat','n':2,'clauses':[[1],[-1,2],[-2]]}),
      ('unresolved_ideal',{'kind':'ideal','variables':['x'],'generators':['(^ x 2)'],'target':'x','degree':2}),
      ('unresolved_logic',{'kind':'logic','axioms':['(forall ?y (exists ?x (= (f ?x) ?y)))'],'goal':'(forall ?x (forall ?y (implies (= (f ?x) (f ?y)) (= ?x ?y))))','budget':{'max_weight':2,'steps':150,'max_size':2,'max_models':100}}),
    ]


def proposal_lab(N=1000):
    # Propose a family of curvature and concentration hypotheses, then
    # attempt exact proofs or counterexamples. No statistical promotion.
    jobs=[]
    for c in range(-4,5):
        jobs.append((f'exponential_middle_{c}',{'kind':'exponential','density':[[1,1],[2,4*c],[3,9]]}))
    for c in range(0,7):
        jobs.append((f'quartic_curvature_{c}',{'kind':'calculus','coefficients':[0,0,2,0,1],'property':'strong_convex','constant':str(c),'domain':REAL}))
    jobs += [(f'centered_bound_{N}',{'kind':'centered','N':N,'steps':12})]
    return jobs


def run_jobs(jobs):
    out={}
    for name,j in jobs:
        r=solve_job(j)
        if not verify_report(r,j): raise RuntimeError('report replay failed: '+name)
        out[name]=r
    return out


def rehash(r):
    return {**r,'sha256':digest({k:v for k,v in r.items() if k!='sha256'})}


def selftest(N=1000,random_trials=120):
    import copy
    reports=run_jobs(example_jobs(N)); proposals=run_jobs(proposal_lab(N)); dag=dag_demo()
    if not verify_dag(dag): raise RuntimeError('proof DAG rejected')
    expected={
      'real_repeated_irrational_roots':'PROVED','real_negative_between_roots':'DISPROVED',
      'real_halfline_odd_degree':'PROVED','real_interval_nonnegative':'PROVED','real_interval_false':'DISPROVED',
      'quadratic_auto_sos':'PROVED','quadratic_false':'DISPROVED','psd_singular':'PROVED','psd_indefinite':'DISPROVED',
      'compact_signed_cone':'PROVED','compact_failed_cone':'DISPROVED','exponential_cone':'PROVED','exponential_false':'DISPROVED',
      'optimal_exponential_repair':'CERTIFIED_OPTIMAL_REPAIR','optimal_atomic_repair':'CERTIFIED_OPTIMAL_REPAIR','mixed_repair':'CERTIFIED_REPAIR_BRACKET','dual_coercivity':'PROVED',
      'centered_arithmetic':'CERTIFIED_INTERVAL_BRACKET','centered_exact_extremum':'PROVED_ON_INTERVAL','discover_sum_cubes':'PROVED','sum_false':'DISPROVED',
      'strong_convexity':'PROVED','lipschitz_bound':'PROVED','lipschitz_false':'DISPROVED','operator_contraction':'PROVED',
      'operator_gap':'PROVED','operator_false':'DISPROVED','hermitian_positive':'PROVED','ideal_elimination':'PROVED',
      'logic_injective':'PROVED','logic_countermodel':'DISPROVED','logic_repair':'CERTIFIED_REPAIR','algebra_cauchy':'PROVED','sat_unsat':'UNSAT',
      'unresolved_ideal':'UNRESOLVED','unresolved_logic':'UNRESOLVED'}
    assert {k:r['verdict'] for k,r in reports.items()}==expected
    rng=random.Random(1100); tests=Counter()
    # Construct polynomials with a known exact sign on R from products.
    # Square factors can have repeated irrational or rational roots.
    for i in range(random_trials):
        s=(F(1),); o=(F(1),)
        for _ in range(rng.randint(1,4)):
            a=rng.randint(-4,4); b=rng.randint(1,5)
            t=pt([a*a+b,2*a,1]); o=pm(o,t)
            s=pm(s,pt([rng.randint(-4,4),1]))
        p=pm(pm(s,s),o)
        if i%2: p=pm(p,pt([-rng.randint(1,4),1]))
        c=real_certificate(plist(p),REAL)
        assert c and verify_real(c) and (c['mode']=='negative')==bool(i%2)
        tests['known_polynomial_sign']+=1
        # Random symmetric matrices with guaranteed sign or constructed
        # negative eigen-direction, verified by exact decompositions.
        d=rng.randint(2,5); X=[[rng.randint(-3,3) for _ in range(d)] for _ in range(d)]
        A=[[sum(r[j]*r[k] for r in X) for k in range(d)] for j in range(d)]
        if i%2: A[0][0]=-1
        c=psd_certificate(A)
        assert verify_psd(c) and (c['mode']=='negative')==bool(i%2)
        tests['known_matrix_sign']+=1
        A=[[rng.randint(0,5),rng.randint(-4,4)] for _ in range(5)]
        D=[[0,3,rng.randint(-2,2)],[1,4,rng.randint(-2,2)]]
        c=cone_certificate(A,D); assert verify_cone(c)
        bad=copy.deepcopy(c); bad['minimum']=str(Q(c['minimum'])+1); assert not verify_cone(bad)
        tests['compact_crosscheck']+=1; tests['compact_corruption_rejected']+=1
        g=[rng.randint(-6,6) for _ in range(rng.randint(1,6))]
        c=discover_sum(g); assert c and c['mode']=='induction' and verify_sum(c)
        for n in range(8): assert pe(pt(c['closed_form']),F(n))==sum(pe(pt(g),F(k)) for k in range(n))
        tests['summation_crosscheck']+=1
    # Attack claim binding even after recalculating the hash.
    for name,r in reports.items():
        b=copy.deepcopy(r); b['scope']='UNIVERSAL ALL MATHEMATICS'; b=rehash(b)
        assert not verify_report(b); tests['scope_attack_rejected']+=1
        b=copy.deepcopy(r); b['verdict']='PROVED' if r['verdict']!='PROVED' else 'DISPROVED'; b=rehash(b)
        assert not verify_report(b); tests['verdict_attack_rejected']+=1
        b=copy.deepcopy(r); b['claim']['untrusted_change']=True; b=rehash(b)
        assert not verify_report(b,r['claim']); tests['expected_claim_attack_rejected']+=1
    # Mutate mathematically essential certificate fields and recompute hash.
    attacks=[('real_repeated_irrational_roots',lambda e:e['square'].__setitem__(0,'999')),
      ('real_negative_between_roots',lambda e:e.__setitem__('point','99')),
      ('psd_singular',lambda e:e['terms'][0].__setitem__(0,'-1')),
      ('exponential_cone',lambda e:e['density'][0].__setitem__(1,'-1')),
      ('optimal_exponential_repair',lambda e:e.__setitem__('upper','0')),
      ('optimal_atomic_repair',lambda e:e.__setitem__('mass','0')),
      ('mixed_repair',lambda e:e.__setitem__('upper','0')),
      ('dual_coercivity',lambda e:e.__setitem__('pairing','-1')),
      ('discover_sum_cubes',lambda e:e['closed_form'].__setitem__(0,'1')),
      ('centered_arithmetic',lambda e:e.__setitem__('global_RH','PROVED')),
      ('centered_exact_extremum',lambda e:e.__setitem__('N',e['N']+1)),
      ('ideal_elimination',lambda e:e['multipliers'].__setitem__(0,'0')),
      ('logic_injective',lambda e:e['evidence'].__setitem__(0,{'close':True})),
      ('logic_repair',lambda e:e[0].__setitem__('deletions',[])),
      ('sat_unsat',lambda e:e['proof'].__setitem__('var',0))]
    for name,f in attacks:
        b=copy.deepcopy(reports[name]); f(b['evidence']); b=rehash(b); assert not verify_report(b); tests['semantic_attack_rejected']+=1
    b=copy.deepcopy(dag); b['nodes'][-1]['coefficients']=['-1']; b['nodes'][-1]['id']=digest({k:v for k,v in b['nodes'][-1].items() if k!='id'}); b['conclusion']=b['nodes'][-1]['id']; assert not verify_dag(b); tests['dag_attack_rejected']+=1
    # The six historical adapters remain operational. Do not infer prizes.
    prizes=run_prizes('all',min(N,1000)); assert verify_ledger(prizes)
    for t,row in prizes['tracks'].items():
        b=copy.deepcopy(prizes); b['tracks'][t]['prize_verdict']='PROVED'; assert not verify_ledger(b); tests['false_prize_promotion_rejected']+=1
    tests['prize_certificates_replayed']=sum(len(r['certificates']) for r in prizes['tracks'].values())
    return {'summary':{'version':'11.0','example_verdicts':dict(Counter(r['verdict'] for r in reports.values())),
            'proposal_verdicts':dict(Counter(r['verdict'] for r in proposals.values())),
            'stress_tests':dict(tests),'dag_verified':True,'prize_statuses':{t:r['prize_verdict'] for t,r in prizes['tracks'].items()}},
            'reports':reports,'proposals':proposals,'dag':dag,'prizes':prizes}


def main():
    p=argparse.ArgumentParser(description='Agent GI 11 native mathematical discovery and certification kernel')
    g=p.add_mutually_exclusive_group()
    g.add_argument('--demo',action='store_true'); g.add_argument('--selftest',action='store_true')
    g.add_argument('--job'); g.add_argument('--verify'); g.add_argument('--verify-run'); g.add_argument('--verify-dag'); g.add_argument('--proposal-lab',action='store_true')
    g.add_argument('--prize',choices=['all',*TRACKS]); g.add_argument('--library',action='store_true'); g.add_argument('--write-examples')
    g.add_argument('--logic'); g.add_argument('--repair'); g.add_argument('--algebra'); g.add_argument('--sat'); g.add_argument('--propose')
    g.add_argument('--verify-prizes'); g.add_argument('--verify-logic'); g.add_argument('--verify-repair'); g.add_argument('--verify-algebra'); g.add_argument('--verify-sat'); g.add_argument('--algebra-demo',action='store_true')
    g.add_argument('--spectral-demo',action='store_true'); g.add_argument('--spectral-verify')
    p.add_argument('--expected'); p.add_argument('--rh-limit',type=int,default=1000); p.add_argument('--random-trials',type=int,default=120); p.add_argument('--out',default='gi11_results.json')
    args=p.parse_args()
    if not 2<=args.rh_limit<=100000 or not 0<=args.random_trials<=10000: p.error('invalid research budget')
    def load(path): return json.loads(Path(path).read_text(encoding='utf-8'))
    def verified(ok): print('REPLAY:',ok); return 0 if ok else 2
    if args.verify: return verified(verify_report(load(args.verify),load(args.expected) if args.expected else None))
    if args.verify_dag: return verified(verify_dag(load(args.verify_dag)))
    if args.verify_run:
        d=load(args.verify_run)
        return verified(bool(d['reports']) and bool(d['proposals']) and all(verify_report(r) for r in list(d['reports'].values())+list(d['proposals'].values())) and verify_dag(d['dag']) and verify_ledger(d['prizes']))
    if args.verify_prizes: return verified(verify_ledger(load(args.verify_prizes)))
    if args.verify_logic:
        d=load(args.verify_logic); return verified(check(d.get('certificate',d)))
    if args.verify_repair:
        d=load(args.verify_repair); rs=d['result']['repairs']; return verified(bool(rs) and all(verify_repair(d['axioms'],d['goal'],r) for r in rs))
    if args.verify_algebra:
        d=load(args.verify_algebra); cs=d if isinstance(d,list) else [d]; return verified(bool(cs) and all(verify_algebra(c.get('certificate',c)) for c in cs))
    if args.verify_sat: return verified(verify_sat(load(args.verify_sat)))
    if args.spectral_verify: return verified(spectral_verify(load(args.spectral_verify)))
    if args.library:
        print(json.dumps(SCOPES,indent=2)); return 0
    if args.write_examples:
        directory=Path(args.write_examples); directory.mkdir(parents=True,exist_ok=True)
        for n,j in example_jobs(args.rh_limit): (directory/(n+'.json')).write_text(json.dumps(j,indent=2)+'\n')
        print('Examples:',directory); return 0
    if args.job: d=solve_job(load(args.job)); print(d['verdict'],d['scope'])
    elif args.prize: d=run_prizes(args.prize,args.rh_limit); summarize_prizes(d)
    elif args.logic or args.repair or args.algebra or args.sat:
        k,path=next((k,getattr(args,k)) for k in ('logic','repair','algebra','sat') if getattr(args,k)); j=load(path); j['kind']=k; d=solve_job(j); print(d['verdict'])
    elif args.propose:
        j=load(args.propose); d=run_jobs([(str(i),{'kind':'logic','axioms':j['axioms'],'goal':x,'budget':j.get('budget',{})}) for i,x in enumerate(propose(j['axioms'],j['goal']))]); print([(k,r['verdict']) for k,r in d.items()])
    elif args.algebra_demo: d=algebra_demo(); print([(r['name'],r['verdict']) for r in d])
    elif args.spectral_demo: d=spectral_demo(args.rh_limit); print('Spectral replay:',spectral_verify(d))
    elif args.selftest: d=selftest(args.rh_limit,args.random_trials); print(json.dumps(d['summary'],indent=2))
    elif args.proposal_lab: d=run_jobs(proposal_lab(args.rh_limit)); print([(k,r['verdict']) for k,r in d.items()])
    else: d=run_jobs(example_jobs(args.rh_limit)); print('\n'.join(f'{k}: {r["verdict"]}' for k,r in d.items()))
    Path(args.out).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8'); return 0


if __name__=='__main__': raise SystemExit(main())
'''

MANIFEST['omega-prism'] = {'filename': 'jones_omega_prism.py', 'description': 'Omega Prism: exact affine spectral quotient, polynomial-budget research engine', 'dependencies': (), 'sha256': '9b629292bcde222ecf2dfc0aeece79548bc8d6becfb194daee14d829e21b746e', 'bytes': 12698}
SOURCES['omega-prism'] = r'''#!/usr/bin/env python3
# OMEGA PRISM | Nonlinear spectral quotient SAT research engine
# Robert W. Jones | CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Foundations of the Spectral Computer: DOI 10.17605/OSF.IO/4VPUF
# Exact affine-direction elimination; polynomial-budget mode may return UNKNOWN.
# Independent implementation using established GF(2) and Walsh mathematics.
import argparse
import itertools
import json
import random
import time
from collections import defaultdict
from pathlib import Path


def parity(x):
    return x.bit_count() & 1


def basis(rows):
    p = {}
    for x in rows:
        while x:
            j = x.bit_length()-1
            if j in p:
                x ^= p[j]
            else:
                p[j] = x
                break
    return tuple(p[j] for j in sorted(p, reverse=True))


def dual(rows):
    # d_i satisfies parity(rows[j] & d_i) = delta(i,j).
    out = []
    for i in range(len(rows)):
        x = 0
        for j in reversed(range(len(rows))):
            r = rows[j]
            if parity(r & x) != int(i == j):
                x ^= 1 << (r.bit_length()-1)
        out.append(x)
    return tuple(out)


def generator_dual(rows):
    # Preserve provenance of independent original generators.
    pivots = {}
    k = 0
    for row in rows:
        x, tag = row, 1 << k
        while x:
            j = x.bit_length()-1
            if j in pivots:
                r, t = pivots[j]
                x, tag = x ^ r, tag ^ t
            else:
                pivots[j] = (x, tag)
                k += 1
                break
    out = []
    for i in range(k):
        x = 0
        for j in sorted(pivots):
            r, tag = pivots[j]
            if parity(r & x) != ((tag >> i) & 1):
                x ^= 1 << j
        out.append(x)
    return out


def samples(rows):
    xs = [0]
    for d in dual(rows):
        xs += [x ^ d for x in xs]
    return xs


def evaluate(f, x):
    rows, table = f
    index = sum(parity(r & x) << i for i, r in enumerate(rows))
    return table[index]


def lift(rows, frequency):
    x = 0
    while frequency:
        b = frequency & -frequency
        x ^= rows[b.bit_length()-1]
        frequency ^= b
    return x


def compact(rows, table):
    # Exact Walsh support: remove every invisible affine direction.
    w = list(table)
    h = 1
    while h < len(w):
        for j in range(0, len(w), 2*h):
            for i in range(j, j+h):
                a, b = w[i], w[i+h]
                w[i], w[i+h] = a+b, a-b
        h *= 2
    reduced = basis(lift(rows, i) for i, a in enumerate(w) if a)
    f = (rows, tuple(table))
    return reduced, tuple(evaluate(f, x) for x in samples(reduced))


TRUE = ((), (1,))
FALSE = ((), (0,))


def normalize(cs, n):
    if type(n) is not int or n < 0:
        raise ValueError('invalid n')
    out = set()
    for c in cs:
        c = tuple(c)
        if any(type(l) is not int or not 1 <= abs(l) <= n for l in c):
            raise ValueError('invalid literal')
        s = set(c)
        if not any(-l in s for l in s):
            out.add(tuple(sorted(s)))
    return tuple(sorted(out))


def ternary(cs, n):
    # Equisatisfiable 3-CNF; auxiliary coordinates are projected away.
    out = []
    for c in cs:
        while len(c) > 3:
            n += 1
            out.append((c[0], c[1], n))
            c = (-n,) + c[2:]
        out.append(c)
    return out, n


def initial(cs):
    groups = defaultdict(list)
    for c in cs:
        groups[tuple(sorted(map(abs, c)))].append(c)
    factors = set()
    for vs, group in sorted(groups.items()):
        rows = basis(1 << (v-1) for v in vs)
        table = tuple(int(all(any(((x >> (abs(l)-1)) & 1) == (l > 0)
                                    for l in c) for c in group))
                      for x in samples(rows))
        factors.add(compact(rows, table))
    return factors - {TRUE}


def choose(factors, N, affine):
    # Compare ordinary axes with dual directions of the global row space.
    ordered = sorted(factors)
    global_rows = basis(r for rows, _ in ordered for r in rows)
    candidates = {1 << i for i in range(N)}
    if affine:
        candidates.update(dual(global_rows))
        candidates.update(generator_dual(r for f in ordered for r in f[0]))
    best = None
    tested = 0
    for d in sorted(candidates):
        bucket = tuple(f for f in ordered if any(parity(r & d) for r in f[0]))
        if not bucket:
            continue
        tested += 1
        rows = basis(r for f in bucket for r in f[0])
        key = (len(rows), len(bucket), d.bit_count(), d)
        if best is None or key < best[0]:
            best = key, d, bucket, rows
    return best, tested


def project(bucket, rows, d):
    # Compute the existential projection along the direction d.
    pivot = next(r for r in rows if parity(r & d))
    reduced = basis(r ^ (pivot if parity(r & d) else 0)
                    for r in rows if r != pivot)
    table = tuple(int(any(all(evaluate(f, z) for f in bucket)
                          for z in (x, x ^ d))) for x in samples(reduced))
    return compact(reduced, table)


def model_ok(cs, n, model):
    return (isinstance(model, list) and len(model) == n
            and all(type(b) is int and b in (0, 1) for b in model)
            and all(any(model[abs(l)-1] == int(l > 0) for l in c) for c in cs))


def solve(clauses, n, uncapped=False, affine=True, rank_limit=None):
    cs = normalize(clauses, n)
    small, N = ternary(cs, n)
    L = 1 + N + sum(1+len(c) for c in small)
    cap = None if uncapped else (L.bit_length()+2 if rank_limit is None else rank_limit)
    if cap is not None and (type(cap) is not int or cap < 3):
        raise ValueError('rank limit must be at least 3')
    factors = initial(small)
    history, ledger = [], []
    tested = 0
    peak = 0
    options = dict(uncapped=uncapped, affine=affine, rank_limit=rank_limit)

    def result(verdict, model=None, reason=None):
        return dict(verdict=verdict, model=model, reason=reason, options=options,
                    rank_cap=cap, input_size=L, peak_rank=peak,
                    directions_tested=tested, ledger=ledger)

    while factors:
        if FALSE in factors:
            return result('UNSAT')
        choice, count = choose(factors, N, affine)
        tested += count
        if choice is None:
            raise AssertionError('nonconstant factor without direction')
        _, d, bucket, rows = choice
        rank = len(rows)
        if cap is not None and rank > cap:
            return result('UNKNOWN', reason=f'next interaction rank {rank} exceeds {cap}')
        old_rank = len(basis(r for f in factors for r in f[0]))
        p = project(bucket, rows, d)
        factors.difference_update(bucket)
        if p != TRUE:
            factors.add(p)
        new_rank = len(basis(r for f in factors for r in f[0]))
        if new_rank >= old_rank:
            raise AssertionError('global quotient failed to reduce dimension')
        peak = max(peak, rank)
        history.append((d, bucket))
        ledger.append(dict(direction=hex(d), bucket_rank=rank,
                           quotient_rank=len(p[0]), global_rank=new_rank,
                           factors=len(factors)))

    x = 0
    for d, bucket in reversed(history):
        if not all(evaluate(f, x) for f in bucket):
            x ^= d
        if not all(evaluate(f, x) for f in bucket):
            raise AssertionError('reconstruction failure')
    model = [(x >> i) & 1 for i in range(n)]
    if not model_ok(cs, n, model):
        raise AssertionError('invalid original witness')
    return result('SAT', model)


def verify_result(cs, n, r):
    cs = normalize(cs, n)
    if r.get('verdict') == 'SAT':
        return model_ok(cs, n, r.get('model'))
    if r.get('verdict') != 'UNSAT':
        return False
    try:
        return solve(cs, n, **r['options'])['verdict'] == 'UNSAT'
    except (ValueError, TypeError, KeyError):
        return False


def selftest(trials=400, seed=20261201):
    if trials < 0:
        raise ValueError("negative trial count")
    rng = random.Random(seed)
    checks = 0
    for i in range(trials):
        n = rng.randrange(9)
        cs = [[rng.choice((-1, 1))*v for v in rng.sample(range(1,n+1),
               rng.randint(0 if i%4==0 else min(1,n), n))]
              for _ in range(rng.randrange(4*n+2))]
        truth = any(model_ok(cs,n,[(x>>j)&1 for j in range(n)]) for x in range(1<<n))
        for affine in (False, True):
            r = solve(cs, n, uncapped=True, affine=affine)
            assert r['verdict'] == ('SAT' if truth else 'UNSAT')
            assert verify_result(cs, n, r)
            checks += 1
    affine_checks = 0
    for _ in range(150):
        n = rng.randint(1, 7)
        rows = basis(rng.randrange(1 << n) for _ in range(rng.randint(1,n)))
        table = tuple(rng.getrandbits(1) for _ in range(1 << len(rows)))
        f = (rows, table)
        g = compact(rows, table)
        for x in range(1 << n):
            assert evaluate(f,x) == evaluate(g,x)
            affine_checks += 1
        if rows:
            d = rng.choice(dual(rows))
            p = project((f,), rows, d)
            for x in range(1 << n):
                assert evaluate(p,x) == (evaluate(f,x) or evaluate(f,x^d))
                affine_checks += 1
    assert not verify_result([[1]],1,dict(verdict='UNSAT',options={}))
    assert not verify_result([[1]],1,dict(verdict='SAT',model=[0]))
    return dict(status='PASS', checks=checks, affine_checks=affine_checks, seed=seed)


def probe():
    records = []
    def run(cs,n,affine,**tags):
        t = time.perf_counter()
        r = solve(cs,n,affine=affine)
        records.append(dict(n=n, affine=affine, verdict=r['verdict'],
                            peak_rank=r['peak_rank'], cap=r['rank_cap'],
                            directions=r['directions_tested'], reason=r['reason'],
                            seconds=time.perf_counter()-t, **tags))
        return r
    for n in (10,16,25,40):
        rng = random.Random(n)
        hidden = [rng.getrandbits(1) for _ in range(n)]
        cs = []
        for i in range(n):
            vs = [i+1,(i+1)%n+1,(i+2)%n+1]
            target = sum(hidden[v-1] for v in vs)%2
            for vals in itertools.product((0,1), repeat=3):
                if sum(vals)%2 != target:
                    cs.append([v if not b else -v for v,b in zip(vs,vals)])
        for affine in (False,True):
            r = run(cs,n,affine,family='cyclic_xor')
            assert r['verdict'] == 'SAT' and verify_result(cs,n,r)
    for n in (20,30,40,50):
        for seed in (51,52):
            rng = random.Random(seed)
            cs = [[rng.choice((-1,1))*v for v in rng.sample(range(1,n+1),3)]
                  for _ in range(round(4.26*n))]
            run(cs,n,True,family='random_3sat',seed=seed)
    # Dense implication tournament: SAT, but every nonzero direction
    # touches factors spanning all n dimensions in this representation.
    n = 25
    cs = [[-i,j] if (j-i)%n <= n//2 else [i,-j]
          for i,j in itertools.combinations(range(1,n+1),2)]
    assert model_ok(cs,n,[0]*n)
    r = run(cs,n,True,family='dense_rank_obstruction')
    assert r['verdict'] == 'UNKNOWN'
    return dict(records=records)


def main():
    p = argparse.ArgumentParser(description='Omega Prism research engine')
    p.add_argument('command', choices=('solve','verify','selftest','probe'))
    p.add_argument('file', nargs='?')
    p.add_argument('result', nargs='?')
    p.add_argument('--uncapped', action='store_true')
    p.add_argument('--axes-only', action='store_true')
    p.add_argument('--rank-limit', type=int)
    p.add_argument('--trials', type=int, default=400)
    p.add_argument('--out')
    a = p.parse_args()
    if a.command == 'selftest':
        out = selftest(a.trials)
    elif a.command == 'probe':
        out = probe()
    else:
        # Input JSON format: {"n": 3, "clauses": [[1,-2,3],[-1]]}
        data = json.loads(Path(a.file).read_text())
        if a.command == 'solve':
            out = solve(data['clauses'],data['n'],a.uncapped,not a.axes_only,a.rank_limit)
        else:
            out = dict(verified=verify_result(data['clauses'],data['n'],json.loads(Path(a.result).read_text())))
    s = json.dumps(out, indent=2)
    print(s)
    if a.out:
        Path(a.out).write_text(s+'\n')
    return int(a.command == 'verify' and not out['verified'])


if __name__ == '__main__':
    raise SystemExit(main())
'''

# ===========================================================================
MANIFEST['omega-prism-pinned'] = {'filename': 'omega_prism_compression_audit.py', 'description': 'Omega Prism affine-pinning extension and compression audit', 'dependencies': ('omega-prism',), 'sha256': 'cae0518371472ef21b875d5838c476296637dcb5dbf5f1d671430f028a06b3c7', 'bytes': 5335}
SOURCES['omega-prism-pinned'] = r'''#!/usr/bin/env python3
# Omega Prism compression audit and affine pinning extension.
# Robert W. Jones | CornfieldLabs LLC | December 2026
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# Uses the accompanying, unmodified jones_omega_prism.py.
import itertools
import json
import random
from pathlib import Path
import jones_omega_prism as p


def pin(factors, unit):
    """Exact projection of a rank-one constraint without bucket expansion."""
    (u,), table = unit
    if table not in ((0, 1), (1, 0)):
        raise ValueError('not a nonconstant rank-one constraint')
    b = int(table[1] == 1)
    d = u & -u
    out = set()
    for f in sorted(factors - {unit}):
        rows = p.basis(r ^ (u if p.parity(r & d) else 0) for r in f[0])
        values = tuple(p.evaluate(f, x ^ (d if p.parity(u & x) != b else 0))
                       for x in p.samples(rows))
        out.add(p.compact(rows, values))
    return out - {p.TRUE}, (u, b, d)


def solve_pinned(clauses, n, rank_limit=None):
    """Research variant: pin first, then use the original bounded quotient."""
    cs = p.normalize(clauses, n)
    small, N = p.ternary(cs, n)
    L = 1 + N + sum(1 + len(c) for c in small)
    cap = L.bit_length() + 2 if rank_limit is None else rank_limit
    if type(cap) is not int or cap < 3:
        raise ValueError('rank limit must be an integer >= 3')
    fs = p.initial(small)
    history = []
    pins = peak = 0
    def result(verdict, model=None):
        return dict(verdict=verdict, model=model, pins=pins,
                    peak_bucket_rank=peak, cap=cap, steps=len(history))
    while fs:
        if p.FALSE in fs:
            return result('UNSAT')
        before = len(p.basis(r for f in fs for r in f[0]))
        units = sorted(f for f in fs if len(f[0]) == 1)
        if units:
            fs, info = pin(fs, units[0])
            history.append(('pin', info))
            pins += 1
        else:
            choice, _ = p.choose(fs, N, True)
            _, d, bucket, rows = choice
            if len(rows) > cap:
                return result('UNKNOWN')
            peak = max(peak, len(rows))
            fs.difference_update(bucket)
            f = p.project(bucket, rows, d)
            if f != p.TRUE:
                fs.add(f)
            history.append(('quotient', (d, bucket)))
        assert len(p.basis(r for f in fs for r in f[0])) < before
    x = 0
    for kind, info in reversed(history):
        if kind == 'pin':
            u, b, d = info
            if p.parity(u & x) != b:
                x ^= d
        else:
            d, bucket = info
            if not all(p.evaluate(f, x) for f in bucket):
                x ^= d
            assert all(p.evaluate(f, x) for f in bucket)
    model = [(x >> i) & 1 for i in range(n)]
    assert p.model_ok(cs, n, model)
    return result('SAT', model)


def dense(n):
    return [[-i, j] if j-i <= n//2 else [i, -j]
            for i, j in itertools.combinations(range(1, n+1), 2)]


def audit():
    checks = 0
    for n in range(2, 11):
        fs = p.initial(p.normalize(dense(n), n))
        for d in range(1, 1 << n):
            rs = p.basis(r for f in fs if any(p.parity(s & d) for s in f[0])
                         for r in f[0])
            assert len(rs) == n
            checks += 1
    rng = random.Random(7122026)
    pin_points = 0
    for _ in range(250):
        n = rng.randint(1, 7)
        u = rng.randrange(1, 1 << n)
        b = rng.getrandbits(1)
        unit = ((u,), (1-b, b))
        fs = {unit}
        for _ in range(rng.randint(0, 7)):
            rows = p.basis(rng.randrange(1 << n) for _ in range(3))
            fs.add(p.compact(rows, tuple(rng.getrandbits(1)
                                         for _ in range(1 << len(rows)))))
        new, (_, _, d) = pin(fs, unit)
        for x in range(1 << n):
            actual = all(p.evaluate(f, x) for f in new)
            expected = any(all(p.evaluate(f, z) for f in fs) for z in (x, x ^ d))
            assert actual == expected
            pin_points += 1
    decisions = 0
    for _ in range(500):
        n = rng.randint(1, 8)
        cs = [[rng.choice((-1, 1))*v for v in rng.sample(range(1,n+1),
               rng.randint(0,min(4,n)))] for _ in range(rng.randrange(4*n+1))]
        truth = any(p.model_ok(cs,n,[(x>>i)&1 for i in range(n)]) for x in range(1<<n))
        r = solve_pinned(cs, n, rank_limit=20)
        assert r['verdict'] == ('SAT' if truth else 'UNSAT')
        decisions += 1
    records = []
    for n in (16, 24, 32, 48, 64):
        # A dense collection of implications plus a single linear pin.
        # All variables must equal one in the strongly connected tournament.
        cs = dense(n) + [[1]]
        old = p.solve(cs, n)
        new = solve_pinned(cs, n)
        assert new['verdict'] == 'SAT' and p.model_ok(cs,n,new['model'])
        records.append(dict(n=n, clauses=len(cs), original=old['verdict'],
                            original_reason=old['reason'], pinned=new['verdict'],
                            pins=new['pins'], peak_bucket_rank=new['peak_bucket_rank']))
    return dict(status='PASS', all_direction_checks=checks,
                pin_point_checks=pin_points, decision_checks=decisions,
                dense_pinned_examples=records)


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
'''

# ===========================================================================
MANIFEST['omega-genesis'] = {'filename': 'omega_genesis.py', 'description': 'Omega Genesis: guarded nonlinear functional closure (draft)', 'dependencies': (), 'sha256': 'f990a3da5a11963819e979d25a01ea235a5ced46e067451365d79dfc682e0eb2', 'bytes': 23108}
SOURCES['omega-genesis'] = r'''#!/usr/bin/env python3
# OMEGA GENESIS | Nonlinear Functional Closure | research edition 1.0
# Robert W. Jones / CornfieldLabs LLC | December 2026
# Copyright 2026 Robert W. Jones and CornfieldLabs LLC.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Commercial licensing: CornfieldLabsllc@gmail.com
# Draft implementation: test and benchmark commands have not yet been run.
# Python 3.10+; standard library only.
import argparse
import itertools
import json
import random
from collections import defaultdict
from pathlib import Path

VERSION = '1.0-draft'

class Budget(Exception):
    pass

class Meter:
    def __init__(self, work, nodes, edges):
        self.limits = (work, nodes, edges)
        self.work = self.nodes = self.edges = 0

    def tick(self, k=1):
        self.work += k
        if self.limits[0] is not None and self.work > self.limits[0]:
            raise Budget('work')

    def allocate(self, edges):
        if (self.limits[1] is not None and self.nodes+1 > self.limits[1]
                or self.limits[2] is not None and
                self.edges+edges > self.limits[2]):
            raise Budget('circuit storage')
        self.nodes += 1
        self.edges += edges

    def report(self):
        return dict(work=self.work, nodes=self.nodes, edges=self.edges,
                    limits=self.limits)


def prepare(clauses, n):
    """Dense internal labels; unused declared variables need no storage."""
    if type(n) is not int or n < 0:
        raise ValueError('invalid declared variable count')
    out = set()
    for c in clauses:
        c = tuple(c)
        if any(type(l) is not int or not 1 <= abs(l) <= n for l in c):
            raise ValueError('invalid literal')
        s = set(c)
        if not any(-l in s for l in s):
            out.add(tuple(sorted(s)))
    original = tuple(sorted(out))
    labels = sorted({abs(l) for c in original for l in c})
    dense = {v: i+1 for i, v in enumerate(labels)}
    cs = tuple(tuple(dense[abs(l)] if l > 0 else -dense[abs(l)]
                     for l in c) for c in original)
    return original, labels, cs


def model_ok(clauses, n, true_variables):
    original, _, _ = prepare(clauses, n)
    if not isinstance(true_variables, list):
        return False
    if any(type(v) is not int or not 1 <= v <= n for v in true_variables):
        return False
    t = set(true_variables)
    return len(t) == len(true_variables) and all(
        any((abs(l) in t) == (l > 0) for l in c) for c in original)


def variables(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()
        mask ^= b


class Circuit:
    """Hash-consed Boolean DAG. IDs 0 and 1 are constants.

    Nodes: variable, negation, conjunction, if-then-else.
    OR uses De Morgan. Support is a syntactic upper bound.
    All children are allocated before their parent.
    """
    def __init__(self, meter):
        self.m = meter
        self.nodes = [('const', (0,)), ('const', (1,))]
        self.support = [0, 0]
        self.unique = {}

    def intern(self, op, args, support):
        args = tuple(args)
        self.m.tick(1+len(args))
        key = (op, args)
        if key in self.unique:
            return self.unique[key]
        self.m.allocate(0 if op == 'var' else len(args))
        u = len(self.nodes)
        self.unique[key] = u
        self.nodes.append(key)
        self.support.append(support)
        return u

    def var(self, v):
        return self.intern('var', (v,), 1 << (v-1))

    def neg(self, u):
        self.m.tick()
        if u < 2:
            return 1-u
        op, args = self.nodes[u]
        if op == 'not':
            return args[0]
        return self.intern('not', (u,), self.support[u])

    def conj(self, roots):
        roots = tuple(roots)
        original = set(roots)
        # Detect direct complements before flattening conjunctions.
        for u in roots:
            self.m.tick()
            if u > 1 and self.nodes[u][0] == 'not':
                if self.nodes[u][1][0] in original:
                    return 0
        out = set()
        for u in roots:
            self.m.tick()
            if u == 0:
                return 0
            if u == 1:
                continue
            op, args = self.nodes[u]
            if op == 'and':
                self.m.tick(len(args))
                out.update(args)
            else:
                out.add(u)
        for u in sorted(out):
            self.m.tick()
            op, args = self.nodes[u]
            if op == 'not':
                a = args[0]
                if a in out:
                    return 0
                aop, aa = self.nodes[a]
                if aop == 'and':
                    self.m.tick(len(aa))
                    if all(z in out for z in aa):
                        return 0
        if not out:
            return 1
        if len(out) == 1:
            return next(iter(out))
        mask = 0
        for u in out:
            self.m.tick()
            mask |= self.support[u]
        return self.intern('and', sorted(out), mask)

    def disj(self, roots):
        return self.neg(self.conj(self.neg(u) for u in roots))

    def ite(self, g, a, b):
        self.m.tick()
        if g < 2:
            return a if g else b
        if a == b:
            return a
        if a == 1 and b == 0:
            return g
        if a == 0 and b == 1:
            return self.neg(g)
        return self.intern('ite', (g, a, b),
                           self.support[g] | self.support[a] | self.support[b])

    def literal(self, l):
        u = self.var(abs(l))
        return u if l > 0 else self.neg(u)

    def clause(self, c):
        return self.disj(self.literal(l) for l in c)

    def reachable(self, roots, mask=None):
        seen = set()
        stack = list(roots)
        while stack:
            self.m.tick()
            u = stack.pop()
            if u < 2 or u in seen:
                continue
            if mask is not None and not self.support[u] & mask:
                continue
            seen.add(u)
            op, args = self.nodes[u]
            if op != 'var':
                self.m.tick(len(args))
                stack.extend(args)
        return sorted(seen)

    def substitute(self, roots, v, replacement):
        """One shared, nonrecursive traversal for all affected factors."""
        roots = tuple(roots)
        bit = 1 << (v-1)
        if self.support[replacement] & bit:
            raise ValueError('cyclic substitution')
        done = {}
        for u in self.reachable(roots, bit):
            op, args = self.nodes[u]
            if op == 'var':
                done[u] = replacement
                continue
            aa = tuple(done.get(a, a) for a in args)
            self.m.tick(len(aa))
            if op == 'not':
                done[u] = self.neg(aa[0])
            elif op == 'and':
                done[u] = self.conj(aa)
            elif op == 'ite':
                done[u] = self.ite(*aa)
            else:
                raise AssertionError('unknown node')
        return tuple(done.get(u, u) for u in roots)

    def evaluate(self, roots, assignment):
        roots = tuple(roots)
        values = {0: 0, 1: 1}
        for u in self.reachable(roots):
            op, args = self.nodes[u]
            self.m.tick(len(args))
            if op == 'var':
                values[u] = (assignment >> (args[0]-1)) & 1
            elif op == 'not':
                values[u] = 1-values[args[0]]
            elif op == 'and':
                values[u] = int(all(values[a] for a in args))
            elif op == 'ite':
                g, a, b = args
                values[u] = values[a if values[g] else b]
        return tuple(values[u] for u in roots)


def gate_hints(cs, roots, m):
    """Recognize CNF encodings t=AND(inputs) or t=OR(inputs).

    Inputs may be signed literals. Hints are not trusted: each
    proposed core must pass the exact exclusivity check.
    """
    by_clause = {tuple(sorted(c)): u for c, u in zip(cs, roots)}
    out = defaultdict(set)
    for c in cs:
        for l in c:
            m.tick()
            # A long clause l OR not(a1) OR ... OR not(ak),
            # plus every (not(l) OR ai), enforces l=AND(ai).
            required = [tuple(sorted((-l, -a))) for a in c if a != l]
            m.tick(len(required))
            if all(k in by_clause for k in required):
                core = tuple(sorted({by_clause[tuple(sorted(c))]} |
                                    {by_clause[k] for k in required}))
                out[abs(l)].add(core)
    return out


def buckets(c, factors):
    out = defaultdict(list)
    for u in sorted(factors):
        for v in variables(c.support[u]):
            c.m.tick()
            out[v].append(u)
    return out


def variable_order(c, bs):
    scores = []
    for v, roots in bs.items():
        mask = 0
        for u in roots:
            c.m.tick()
            mask |= c.support[u]
        scores.append((mask.bit_count(), len(roots), v))
    return [v for _, _, v in sorted(scores)]


def candidate_cores(c, v, bucket, hints):
    """Deterministic stream, not an exponential subset search."""
    seen = set()
    groups = defaultdict(list)
    for u in bucket:
        c.m.tick()
        groups[c.support[u]].append(u)
    available = set(bucket)
    def candidates():
        for core in sorted(hints.get(v, ())):
            c.m.tick(len(core))
            if set(core) <= available:
                yield core
        for u in bucket:
            yield (u,)
        for group in sorted(groups.values(), key=lambda g: (len(g), g)):
            yield tuple(group)
        for a, b in itertools.combinations(bucket, 2):
            yield (a, b)
        yield tuple(bucket)
    for core in candidates():
        c.m.tick(1+len(core))
        core = tuple(sorted(set(core)))
        if core not in seen:
            seen.add(core)
            yield core


def exclusive(c, h0, h1, local_limit):
    """Return proof method, or None (not proved exclusive)."""
    overlap = c.conj((h0, h1))
    if overlap == 0:
        return 'syntactic-zero'
    if overlap == 1:
        return None
    vs = list(variables(c.support[overlap]))
    if len(vs) > local_limit:
        return None
    # Bounded local proof, not enumeration of the full instance.
    for z in range(1 << len(vs)):
        c.m.tick(1+len(vs))
        x = sum(((z >> i) & 1) << (v-1) for i, v in enumerate(vs))
        if c.evaluate((overlap,), x)[0]:
            return None
    return 'local-exhaustion'


def find_pin(c, bs, order, hints, local_limit):
    for v in order:
        for core in candidate_cores(c, v, bs[v], hints):
            h0 = c.conj(c.substitute(core, v, 0))
            h1 = c.conj(c.substitute(core, v, 1))
            proof = exclusive(c, h0, h1, local_limit)
            if proof is not None:
                return v, core, h0, h1, proof
    return None


def project_pin(c, factors, bucket, pin):
    """Guarded nonlinear functional substitution, factor by factor."""
    v, core, h0, h1, proof = pin
    rest = sorted(set(bucket)-set(core))
    # h=H1; D=H0 OR H1. The guard D cannot be discarded.
    domain = c.disj((h0, h1))
    new = set(factors)-set(bucket)
    new.update(c.substitute(rest, v, h1))
    new.add(domain)
    return new-{1}, h1, domain


def project_generic(c, factors, v, bucket):
    """Exact quotient without building a truth table for the bucket."""
    lo = set(c.substitute(bucket, v, 0))-{1}
    hi = set(c.substitute(bucket, v, 1))-{1}
    common = lo & hi
    # Keep common residual factors outside the nonlinear OR.
    a = c.conj(sorted(lo-common))
    b = c.conj(sorted(hi-common))
    residual = c.disj((a, b))
    return (set(factors)-set(bucket)) | common | ({residual}-{1})


def live_size(c, factors):
    live = c.reachable(factors)
    edges = sum(len(c.nodes[u][1]) for u in live if c.nodes[u][0] != 'var')
    c.m.tick(len(live))
    return len(live), edges


def solve(clauses, n, *, uncapped=False, pins=True, work_limit=None,
          node_limit=None, edge_limit=None):
    original, labels, cs = prepare(clauses, n)
    N = len(labels)
    S = 1+N+sum(1+len(c) for c in cs)
    # Fixed polynomial budgets in the normalized explicit input size.
    defaults = (None, None, None) if uncapped else (64*S**3, 8*S**2, 32*S**3)
    supplied = (work_limit, node_limit, edge_limit)
    limits = tuple(d if x is None else x for x, d in zip(supplied, defaults))
    if any(x is not None and (type(x) is not int or x < 0) for x in limits):
        raise ValueError('invalid budget')
    local_limit = S.bit_length()+1
    m = Meter(*limits)
    c = Circuit(m)
    ledger, history = [], []
    peak_live = peak_edges = 0
    options = dict(uncapped=uncapped, pins=pins, work_limit=work_limit,
                   node_limit=node_limit, edge_limit=edge_limit)
    def result(verdict, model=None, reason=None):
        return dict(version=VERSION, verdict=verdict, true_variables=model,
                    reason=reason, size=S, active_variables=N,
                    local_limit=local_limit, options=options, ledger=ledger,
                    peak_live_nodes=peak_live, peak_live_edges=peak_edges,
                    accounting=m.report())
    try:
        roots = tuple(c.clause(cl) for cl in cs)
        factors = set(roots)-{1}
        hints = gate_hints(cs, roots, m) if pins else {}
        while True:
            live, edges = live_size(c, factors)
            peak_live = max(peak_live, live)
            peak_edges = max(peak_edges, edges)
            if 0 in factors:
                return result('UNSAT')
            if not factors:
                break
            bs = buckets(c, factors)
            order = variable_order(c, bs)
            if not order:
                raise AssertionError('nonconstant factor without support')
            pin = find_pin(c, bs, order, hints, local_limit) if pins else None
            v = pin[0] if pin is not None else order[0]
            bucket = tuple(bs[v])
            if pin is not None:
                new, h, domain = project_pin(c, factors, bucket, pin)
                history.append(('pin', v, h))
                row = dict(route='functional', core=len(pin[1]),
                           proof=pin[4], function_support=c.support[h].bit_count(),
                           domain_node=domain)
            else:
                new = project_generic(c, factors, v, bucket)
                history.append(('quotient', v, bucket))
                row = dict(route='quotient')
            # Elimination must remove v without introducing any new support.
            after = 0
            for u in new:
                m.tick()
                after |= c.support[u]
            before = sum(1 << (w-1) for w in bs)
            if after & (1 << (v-1)) or after & ~before:
                raise AssertionError('support invariant failed')
            row.update(variable=labels[v-1], bucket=len(bucket),
                       active_after=after.bit_count(), factors=len(new))
            ledger.append(row)
            factors = new
            if len(ledger) > N:
                raise AssertionError('termination invariant failed')
        # Reverse the exact transformations. Omitted variables start at 0.
        x = 0
        for kind, v, payload in reversed(history):
            m.tick()
            bit = 1 << (v-1)
            x &= ~bit
            if kind == 'pin':
                if c.evaluate((payload,), x)[0]:
                    x |= bit
            else:
                if not all(c.evaluate(payload, x)):
                    x |= bit
                if not all(c.evaluate(payload, x)):
                    raise AssertionError('quotient witness recovery failed')
        model = [v for i, v in enumerate(labels) if x & (1 << i)]
        m.tick(1+sum(len(cl)+1 for cl in original))
        if not model_ok(original, n, model):
            raise AssertionError('invalid witness')
        return result('SAT', model)
    except Budget as e:
        return result('UNKNOWN', reason=str(e))


def verify_result(clauses, n, record):
    """Direct SAT check; deterministic same-engine UNSAT replay."""
    if record.get('version') != VERSION:
        return False
    if record.get('verdict') == 'SAT':
        return model_ok(clauses, n, record.get('true_variables'))
    if record.get('verdict') != 'UNSAT':
        return False
    try:
        other = solve(clauses, n, **record['options'])
        return other['verdict'] == 'UNSAT' and other['ledger'] == record['ledger']
    except (TypeError, ValueError, KeyError):
        return False


def read_dimacs(path):
    n = count = None
    cs, current = [], []
    for line in Path(path).read_text().splitlines():
        s = line.strip()
        if not s or s.startswith('c'):
            continue
        if s.startswith('%'):
            break
        if s.startswith('p'):
            p, kind, ns, ms = s.split()
            if p != 'p' or kind != 'cnf' or n is not None:
                raise ValueError('invalid header')
            n, count = int(ns), int(ms)
            if min(n, count) < 0:
                raise ValueError('negative dimension')
            continue
        if n is None:
            raise ValueError('missing header')
        for token in s.split():
            l = int(token)
            if l:
                current.append(l)
            else:
                cs.append(current)
                current = []
    if n is None or current or len(cs) != count:
        raise ValueError('invalid DIMACS')
    prepare(cs, n)
    return cs, n


def and_gate(t, inputs):
    return [[-t, a] for a in inputs]+[[t]+[-a for a in inputs]]


def or_gate(t, inputs):
    return [[t, -a] for a in inputs]+[[-t]+list(inputs)]


def gate_chain(k):
    """k nonlinear gates over k+1 primary inputs, with a required output."""
    n = k+1
    cs = []
    prev = 1
    for j in range(k):
        t = n+j+1
        a = j+2
        cs.extend((and_gate if j % 2 == 0 else or_gate)(t, [prev, a]))
        prev = t
    cs.append([prev])
    return cs, n+k


def random_cnf(n, m, seed):
    rng = random.Random(seed)
    return [[rng.choice((-1, 1))*v for v in rng.sample(range(1,n+1),min(n,3))]
            for _ in range(m)]


def exhaustive(clauses, n):
    """Independent small-instance reference, not used in solve()."""
    return any(model_ok(clauses, n, [i+1 for i in range(n) if x >> i & 1])
               for x in range(1 << n))


def selftest(trials=300, seed=20261201):
    """Planned correctness suite. No test outcomes are pre-populated."""
    rng = random.Random(seed)
    cases = [([],0), ([[]],0), ([[1],[-1]],1), ([[1,-1]],1),
             ([[1,1],[2,-1]],2), ([[1_000_000]],1_000_000)]
    for _ in range(trials):
        n = rng.randrange(1,8)
        cs = [[rng.choice((-1,1))*v for v in rng.sample(range(1,n+1),
               rng.randrange(min(n,4)+1))] for _ in range(rng.randrange(4*n+1))]
        cases.append((cs,n))
    checks = 0
    for cs,n in cases:
        expected = True if n == 1_000_000 else exhaustive(cs,n)
        for pins in (False, True):
            r = solve(cs,n,uncapped=True,pins=pins)
            assert r['verdict'] == ('SAT' if expected else 'UNSAT')
            assert verify_result(cs,n,r)
            checks += 1
    # Pointwise challenge of the guarded nonlinear substitution identity.
    points = 0
    for _ in range(trials):
        m = Meter(None,None,None)
        c = Circuit(m)
        v = 4
        a,b,d,t = [c.var(i) for i in (1,2,3,4)]
        h = c.ite(a,b,c.neg(d))
        domain = c.disj((a,d))
        core = c.conj((domain,c.ite(t,h,c.neg(h))))
        rest = c.ite(b,c.neg(t),c.disj((t,d)))
        h0 = c.substitute((core,),v,0)[0]
        h1 = c.substitute((core,),v,1)[0]
        proof = exclusive(c,h0,h1,4)
        assert proof is not None
        new,_,_ = project_pin(c,{core,rest},(core,rest),(v,(core,),h0,h1,proof))
        for x in range(8):
            expected = any(all(c.evaluate((core,rest),z)) for z in (x,x|8))
            assert all(c.evaluate(sorted(new),x)) == expected
            points += 1
        # The ambiguous relation H=1 must not become a functional pin.
        assert exclusive(c,1,1,4) is None
    assert solve([[1]],1,work_limit=0)['verdict'] == 'UNKNOWN'
    assert not verify_result([[1]],1,dict(version=VERSION,verdict='SAT',true_variables=[]))
    return dict(status='PASS',decision_checks=checks,pinning_points=points,seed=seed)


def probe(seed=20261201):
    """Predeclared ablation: same budgets, with and without pinning."""
    records = []
    cases = [('gate_chain',k,*gate_chain(k)) for k in (4,8,16,32)]
    for n in (12,20,30,40):
        for j in range(3):
            cases.append(('random_3sat',j,random_cnf(n,round(4.26*n),seed+100*n+j),n))
    # Explicit finite experiment budgets; do not confuse with asymptotics.
    for family,k,cs,n in cases:
        reference = exhaustive(cs,n) if n <= 14 else None
        for pins in (False,True):
            r = solve(cs,n,pins=pins,work_limit=2000000,node_limit=30000,edge_limit=300000)
            if reference is not None and r['verdict'] != 'UNKNOWN':
                assert r['verdict'] == ('SAT' if reference else 'UNSAT')
            if r['verdict'] == 'SAT':
                assert model_ok(cs,n,r['true_variables'])
            records.append(dict(family=family,case=k,n=n,clauses=len(cs),
                                pins=pins,reference=reference,result=r))
    return dict(version=VERSION,seed=seed,records=records)


def main():
    p = argparse.ArgumentParser(description='Omega Genesis research engine')
    p.add_argument('command',choices=('solve','verify','selftest','probe'))
    p.add_argument('file',nargs='?')
    p.add_argument('record',nargs='?')
    p.add_argument('--uncapped',action='store_true')
    p.add_argument('--no-pins',action='store_true')
    p.add_argument('--work-limit',type=int)
    p.add_argument('--node-limit',type=int)
    p.add_argument('--edge-limit',type=int)
    p.add_argument('--trials',type=int,default=300)
    p.add_argument('--seed',type=int,default=20261201)
    p.add_argument('--out')
    a = p.parse_args()
    if a.command == 'selftest':
        out = selftest(a.trials,a.seed)
    elif a.command == 'probe':
        out = probe(a.seed)
    else:
        if not a.file:
            p.error('DIMACS file required')
        cs,n = read_dimacs(a.file)
        if a.command == 'solve':
            out = solve(cs,n,uncapped=a.uncapped,pins=not a.no_pins,
                        work_limit=a.work_limit,node_limit=a.node_limit,edge_limit=a.edge_limit)
        else:
            if not a.record:
                p.error('JSON record required')
            out = dict(verified=verify_result(cs,n,json.loads(Path(a.record).read_text())))
    text = json.dumps(out,indent=2,sort_keys=True)
    print(text)
    if a.out:
        Path(a.out).write_text(text+'\n')
    return int(a.command == 'verify' and not out['verified'])


if __name__ == '__main__':
    raise SystemExit(main())
'''

# =============================================================================
# COMPLETE EDITION: VERSION-ISOLATED LOADER AND UNIFIED PUBLIC API
# =============================================================================
SOLVERS = ('spectral-v1','sat-v2','sat-v3','sat-v31','architecture-v1',
           'architecture-v2','omega-v1','omega-v2','omega-v3','omega-prism',
           'omega-prism-pinned','omega-genesis')
_MODULES = {}


def _check_source(version):
    if version not in MANIFEST:
        raise ValueError('unknown module: ' + str(version))
    src = SOURCES[version]
    if hashlib.sha256(src.encode('utf-8')).hexdigest() != MANIFEST[version]['sha256']:
        raise RuntimeError('embedded source integrity mismatch: ' + version)
    return src


def _execute(version, namespace):
    # Only dependencies bundled here are made temporarily visible under their
    # historical import names. Existing unrelated modules are restored.
    aliases = {}
    missing = object()
    try:
        for dep in MANIFEST[version]['dependencies']:
            mod = engine(dep)
            name = Path(MANIFEST[dep]['filename']).stem
            aliases[name] = sys.modules.get(name, missing)
            sys.modules[name] = mod
        exec(compile(_check_source(version), '<embedded:' + MANIFEST[version]['filename'] + '>', 'exec'), namespace)
    finally:
        for name, old in aliases.items():
            if old is missing:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = old


def engine(version=DEFAULT_ENGINE):
    """Load a preserved module in its own namespace. Use its original API."""
    if version in _MODULES:
        return _MODULES[version]
    _check_source(version)
    name = __name__ + '._embedded_' + version.replace('-', '_')
    mod = types.ModuleType(name)
    mod.__file__ = '<embedded:' + MANIFEST[version]['filename'] + '>'
    sys.modules[name] = mod
    try:
        _execute(version, mod.__dict__)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    _MODULES[version] = mod
    return mod


def _validated(clauses, n):
    if type(n) is not int or n < 0:
        raise ValueError('invalid variable count')
    cs = [list(c) for c in clauses]
    if any(type(l) is not int or not 1 <= abs(l) <= n for c in cs for l in c):
        raise ValueError('invalid literal')
    return cs


def _digest_problem(cs, n):
    # Bind records to the exact input, including clause and literal order.
    data = json.dumps([n, cs], separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(data).hexdigest()


def _model_list(model, n):
    if isinstance(model, dict):
        return [int(model[v]) for v in range(1, n+1)]
    return list(model) if model is not None else None


def _check_model(cs, n, model):
    return (isinstance(model, list) and len(model) == n
            and all(type(v) is int and v in (0, 1) for v in model)
            and all(any(model[abs(l)-1] == int(l > 0) for l in c) for c in cs))


def solve(clauses, n, version=DEFAULT_ENGINE, **options):
    """Run one solver and return a JSON-compatible envelope with native evidence.

    Options are passed to the chosen historical solver; they are not uniform.
    For example omega-v1 accepts max_width/max_pairs; omega-v2/v3 accept
    max_nodes/max_work; architecture-v1/v2 accept max_nodes. Partial projection
    uses engine('omega-v3').solve(..., partial=True) instead of this API.
    """
    cs = _validated(clauses, n)
    if version not in SOLVERS:
        raise ValueError('not a SAT solver: ' + str(version))
    if options.get('partial'):
        raise ValueError('use native engine API for partial projection')
    m = engine(version)
    start = time.perf_counter()
    if version == 'spectral-v1':
        raw = m.SpectralRelaxationSolver(**options).solve(cs, n)
    elif version == 'omega-prism-pinned':
        raw = m.solve_pinned(cs, n, **options)
    else:
        raw = m.solve(cs, n, **options)
    if isinstance(raw, tuple):
        if version.startswith('architecture-'):
            native = m.result_record(raw)
        else:
            verdict, model, energy, stats = raw
            native = dict(verdict=verdict, model=model, energy=energy, stats=stats)
    else:
        native = raw
    verdict = native['verdict']
    if verdict not in ('SAT', 'UNSAT', 'UNKNOWN'):
        raise RuntimeError('unexpected native verdict: ' + str(verdict))
    if verdict == 'SAT' and version == 'omega-genesis':
        # Native Genesis records sparse true-variable labels, not a dense model.
        true_variables = native.get('true_variables')
        if not m.model_ok(cs, n, true_variables):
            raise AssertionError('native Genesis witness rejected')
        true_set = set(true_variables)
        model = [int(v in true_set) for v in range(1, n+1)]
    else:
        model = _model_list(native.get('model'), n) if verdict == 'SAT' else None
    if verdict == 'SAT' and not _check_model(cs, n, model):
        raise AssertionError('native SAT witness rejected by unified checker')
    # JSON round-trip makes old integer-keyed models portable.
    return dict(bundle_version=VERSION, engine=version, source_sha256=MANIFEST[version]['sha256'],
                problem_sha256=_digest_problem(cs, n), n=n, options=json.loads(json.dumps(options)),
                verdict=verdict, model=model, native=json.loads(json.dumps(native)),
                elapsed_seconds=time.perf_counter()-start)


def verify(clauses, n, record):
    """Check a model or replay a contradiction using the recorded native route.

    The legacy SAT V2/V3/V3.1 routes do not all have portable proof checkers;
    for those UNSAT records this function repeats the original decision. For
    the architecture and Omega versions it calls the native proof checker.
    UNKNOWN is never a verified decision.
    """
    try:
        cs = _validated(clauses, n)
        version = record['engine']
        if (version not in SOLVERS or record['n'] != n
                or record['source_sha256'] != MANIFEST[version]['sha256']
                or record['problem_sha256'] != _digest_problem(cs, n)
                or record['native']['verdict'] != record['verdict']):
            return False
        if record['verdict'] == 'SAT':
            return _check_model(cs, n, record['model'])
        if record['verdict'] != 'UNSAT' or record.get('model') is not None:
            return False
        m = engine(version)
        if version.startswith('architecture-'):
            return bool(m.verify_record(cs, n, record['native']))
        if version == 'omega-prism-pinned':
            # The historical pinning extension has no separate proof checker.
            return m.solve_pinned(cs, n, **record['options'])['verdict'] == 'UNSAT'
        if version.startswith('omega-'):
            return bool(m.verify_result(cs, n, record['native']))
        if version == 'spectral-v1':
            return False
        return solve(cs, n, version, **record['options'])['verdict'] == 'UNSAT'
    except (KeyError, TypeError, ValueError, AttributeError, IndexError):
        return False


def gi_check(clauses, n, budget=100000):
    """Invoke the original bundled Agent GI 11 SAT job, no kernel file needed."""
    cs = _validated(clauses, n)
    gi = engine('agent-gi11')
    job = dict(kind='sat', n=n, clauses=cs, budget=budget)
    report = gi.solve_job(job)
    if not gi.verify_report(report, job):
        raise AssertionError('Agent GI report failed replay')
    return report


def read_dimacs(path):
    """Strict common DIMACS parser; supports multiline and empty clauses."""
    n = m = None
    clauses, current = [], []
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('c'):
            continue
        if line.startswith('%'):
            break
        if line.startswith('p'):
            parts = line.split()
            if n is not None or len(parts) != 4 or parts[1] != 'cnf':
                raise ValueError('invalid DIMACS header')
            n, m = map(int, parts[2:])
            if n < 0 or m < 0:
                raise ValueError('invalid DIMACS dimensions')
            continue
        if n is None:
            raise ValueError('missing DIMACS header')
        for token in line.split():
            literal = int(token)
            if literal:
                current.append(literal)
            else:
                clauses.append(current)
                current = []
    if n is None or current or len(clauses) != m:
        raise ValueError('invalid DIMACS clause count or terminator')
    return _validated(clauses, n), n


def compare(clauses, n, versions=SOLVERS, options=None):
    cs = _validated(clauses, n)
    options = options or {}
    results = []
    for version in versions:
        r = solve(cs, n, version, **options.get(version, {}))
        checked = verify(cs, n, r)
        if r['verdict'] != 'UNKNOWN' and not checked:
            raise AssertionError('decision replay failed: ' + version)
        results.append(dict(engine=version, verdict=r['verdict'], verified=checked,
                            elapsed_seconds=r['elapsed_seconds']))
    if len({r['verdict'] for r in results} - {'UNKNOWN'}) > 1:
        raise AssertionError('engines disagree')
    return results


def export_sources(directory):
    """Recover the exact original source bytes; refuse conflicting overwrites."""
    dest = Path(directory)
    dest.mkdir(parents=True, exist_ok=True)
    for version, meta in MANIFEST.items():
        src = _check_source(version).encode('utf-8')
        target = dest / meta['filename']
        if target.exists() and target.read_bytes() != src:
            raise FileExistsError('refusing to overwrite ' + str(target))
        target.write_bytes(src)
    return dict(directory=str(dest), modules=MANIFEST)


def native(version, argv):
    """Run an original embedded CLI without writing source files to disk."""
    if version in ('sat-v2', 'sat-v3', 'sat-v31'):
        raise ValueError('this version has no historical CLI; use solve or engine()')
    old = sys.argv
    try:
        sys.argv = [MANIFEST[version]['filename']] + list(argv)
        _execute(version, dict(__name__='__main__', __file__='<embedded:' + MANIFEST[version]['filename'] + '>'))
        return 0
    finally:
        sys.argv = old


def selftest(trials=100, seed=20261201):
    """Fresh integration tests. Not a performance benchmark or a proof of P=NP."""
    for version in MANIFEST:
        engine(version)
    rng = random.Random(seed)
    cases = [(0, []), (0, [[]]), (1, [[1]]), (1, [[1], [-1]]),
             (2, [[1, -1], [2, 2]]), (2, [[1,2],[1,-2],[-1,2],[-1,-2]])]
    for _ in range(trials):
        n = rng.randint(1, 7)
        cs = [[v if rng.getrandbits(1) else -v for v in rng.sample(range(1,n+1), rng.randint(1,min(4,n)))]
              for _ in range(rng.randint(0,5*n))]
        cases.append((n,cs))
    counts = {v: dict(correct=0, unknown=0) for v in SOLVERS}
    for n, cs in cases:
        truth = 'SAT' if any(_check_model(cs,n,[(x>>i)&1 for i in range(n)]) for x in range(1<<n)) else 'UNSAT'
        for version in SOLVERS:
            opts = ({'max_restarts': 2, 'steps_per_restart': 40} if version == 'spectral-v1'
                    else {'restarts': 2, 'steps': 40} if version.startswith(('sat-', 'architecture-')) else {})
            r = solve(cs,n,version,**opts)
            # Test serialized results, not only in-memory structures.
            r = json.loads(json.dumps(r))
            if r['verdict'] == 'UNKNOWN':
                counts[version]['unknown'] += 1
                assert not verify(cs,n,r)
                if version.startswith(('omega-', 'architecture-')) and version not in ('omega-prism', 'omega-prism-pinned', 'omega-genesis'):
                    raise AssertionError('uncapped exact engine returned UNKNOWN')
            else:
                assert r['verdict'] == truth, (version,cs,r['verdict'],truth)
                assert verify(cs,n,r), (version,cs,r)
                counts[version]['correct'] += 1
    good = solve([[1]],1)
    good['model'] = [0]
    assert not verify([[1]],1,good)
    assert solve([[1]],1,'omega-v3',max_work=0)['verdict']=='UNKNOWN'
    for cs in ([[1]], [[1],[-1]]):
        report = gi_check(cs,1)
        assert report['verdict'] == ('SAT' if len(cs)==1 else 'UNSAT')
    return dict(status='PASS', modules_loaded=len(MANIFEST), formulas=len(cases),
                engine_runs=len(cases)*len(SOLVERS), seed=seed, counts=counts,
                mutated_witness='rejected', budget='UNKNOWN', agent_gi='PASS')


def _emit(data, path=None):
    s = json.dumps(data, indent=2, ensure_ascii=False)
    if path:
        Path(path).write_text(s+'\n', encoding='utf-8')
    print(s)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('list', help='list all preserved engines and source hashes')
    s = sub.add_parser('solve'); s.add_argument('cnf'); s.add_argument('--engine',choices=SOLVERS,default=DEFAULT_ENGINE); s.add_argument('--options',default='{}',help='JSON object of engine-specific keyword arguments'); s.add_argument('--out')
    v = sub.add_parser('verify'); v.add_argument('cnf'); v.add_argument('result')
    c = sub.add_parser('compare'); c.add_argument('cnf'); c.add_argument('--engines',nargs='+',choices=SOLVERS,default=list(SOLVERS)); c.add_argument('--options',default='{}',help='JSON mapping engine names to keyword arguments'); c.add_argument('--out')
    g = sub.add_parser('gi-check'); g.add_argument('cnf'); g.add_argument('--budget',type=int,default=100000); g.add_argument('--out')
    t = sub.add_parser('selftest'); t.add_argument('--trials',type=int,default=100); t.add_argument('--seed',type=int,default=20261201); t.add_argument('--out')
    e = sub.add_parser('export'); e.add_argument('directory')
    a = sub.add_parser('native'); a.add_argument('engine',choices=tuple(MANIFEST)); a.add_argument('args',nargs=argparse.REMAINDER)
    args = p.parse_args()
    if args.command == 'list':
        _emit(dict(bundle_version=VERSION, default=DEFAULT_ENGINE, solvers=SOLVERS, modules=MANIFEST))
    elif args.command == 'export':
        _emit(export_sources(args.directory))
    elif args.command == 'selftest':
        if args.trials < 0: p.error('trials must be nonnegative')
        _emit(selftest(args.trials,args.seed),args.out)
    elif args.command == 'native':
        return native(args.engine,args.args)
    else:
        cs,n = read_dimacs(args.cnf)
        if args.command == 'solve':
            _emit(solve(cs,n,args.engine,**json.loads(args.options)),args.out)
        elif args.command == 'compare':
            _emit(compare(cs,n,args.engines,json.loads(args.options)),args.out)
        elif args.command == 'gi-check':
            _emit(gi_check(cs,n,args.budget),args.out)
        elif args.command == 'verify':
            ok = verify(cs,n,json.loads(Path(args.result).read_text(encoding='utf-8')))
            _emit(dict(verified=ok)); return 0 if ok else 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
