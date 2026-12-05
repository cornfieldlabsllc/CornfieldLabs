#!/usr/bin/env python3
"""Open Genesis reproducible synthesis challenge, not a SAT-solver benchmark.
Place next to CornfieldLabs_Open_Genesis.py and run with Python 3.10+.
Copyright 2026 Robert W. Jones | CornfieldLabs LLC.
SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import json
import CornfieldLabs_Open_Genesis as g


def main():
    a = {'carrier': 2, 'operations': {'seed': {'arity': 2, 'table': [1, 1, 1, 0]}}}
    seed = g.finite_discover(g.job_finite(a, 2, lambda x, y: x ^ y))
    assert seed['status'] == 'PROVED_FINITE_TARGET'
    good = {seed['sha256']: seed}
    job = g.job_finite(a, 3, lambda x, y, z: x ^ y ^ z, nodes=31, budget=1000)
    cold = g.finite_discover(job)
    warm = g.finite_discover(job, good)
    full = g.finite_discover(dict(job, budget=100000))
    for r, lib in ((seed, {}), (cold, {}), (warm, good), (full, {})):
        assert g.verify(r, lib) and g.replay(r, lib)
    assert cold['status'] == 'UNRESOLVED' and cold['attempts'] == 1000
    assert warm['status'] == full['status'] == 'PROVED_FINITE_TARGET'
    assert warm['table'] == full['table'] == [0, 1, 1, 0, 1, 0, 0, 1]
    ex = g.explore_machine({'inputs': 2, 'registers': 2, 'max_length': 3,
                            'budget': 500, 'fuel': 40, 'limit': 20})
    assert g.verify(ex) and g.replay(ex)
    add = next(r for r in ex['records'] if r['law'] == [0, 1, 1])
    assert add['status'] == 'PROVED_ALL_NATURALS' and g.verify(add)
    print(json.dumps({'xor_training_attempts': seed['attempts'],
                      'cold': [cold['status'], cold['attempts']],
                      'warm': [warm['status'], warm['attempts']],
                      'warm_including_xor_training': seed['attempts'] + warm['attempts'],
                      'cold_extended': [full['status'], full['attempts']],
                      'parity_truth_table_000_to_111': warm['table'],
                      'targetless_attempts': ex['attempts'],
                      'certified_laws': len(ex['records']),
                      'addition_program': add['program'],
                      'addition_status': add['status'],
                      'termination_ranking': add['proof']['ranking'],
                      'certificate_verification_and_replay': 'PASS'}, indent=2))

if __name__ == '__main__':
    main()
