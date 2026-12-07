# CornfieldLabs SAT-SQUATCH 13.0 — industry challenge: public pilot report

2026-12-07. Robert W. Jones / CornfieldLabs LLC. New reproduction script: PolyForm Noncommercial 1.0.0. Third-party tools and input formulas are not included. This public report excludes raw benchmark-derived assignments, proof streams, input formulas, benchmark caches and third-party executables. The full certificate archive is retained privately pending redistribution review. The reproduction script regenerates certificates using independently obtained inputs and tools.

A fresh extraction and build of the public research ZIP was compared with the prebuilt Satsuma-Iter+Kissat binaries in the supplied Anders competition archive. Both were run sequentially pinned to logical CPU 0, with 30 seconds and 3,000 MiB per-process virtual address-space limit. This is not the official competition environment and the limit is not aggregate process-tree RSS. The comparator uses its supplied original-run.sh because its outer wrapper does not correctly preserve solver exit status. Original DIMACS input hashes match Harvest 01 exactly. Both selected completed cases were development cases, not unseen tests. Three Carry Bits runs and one ais8 run per solver are recorded. SAT-SQUATCH's solving wall time includes internal certificate verification; independent post-run check time is separate for both engines. Source hash checks passed. No archived answers were replayed. No engine changes were made.

All recorded verdicts passed the appropriate checker (husk for SAT, VeriPB for SAT-SQUATCH UNSAT, DSR-trim for comparator UNSAT). A separate Python clause evaluation also validated all six SAT models. The comparison is not a formally verified competition proof pipeline. DSR-trim's binary LSR stream was omitted from its text log; the original proof is retained in the private evidence archive. The mdp case was attempted by SAT-SQUATCH but the outer tool interrupted parent recording; the solver emitted UNKNOWN and its stages were recovered. It has 33 timeout records in the supplied competition results. No local comparator run was completed for mdp.

To replay (Linux, first obtain the matching public research source release, benchmark files and champion distribution separately; binaries and checkers must be executable):

```
python reproduce.py --sq /path/to/CornfieldLabs_SAT_SQUATCH_13.0_Public_Research --champ /path/to/anders/satsuma-iter-kissat/src --veripb /path/to/veripb --harvest /path/to/Harvest_01.zip --out /path/to/new-results
```

This replays the completed pairings, not mdp. `summary.json` contains input and archive hashes; `results.csv` contains actual recorded times. Runtime measurements are hardware-dependent. The 10x threshold, full championship score, solution to a previously universally timed-out instance, new operator, and causal benefit from autonomous learning remain unachieved in this pilot. This report was prepared for publication; no upload has been performed.

## Public release scope

The CSV and summary are measured results from the original pilot, not fresh runs. The source-integrity log is retained for provenance. The benchmark-specific assignments, proof files and solver logs are not redistributed here. The raw results report the successful local checker outcomes, but independent reproduction requires the inputs and tools listed above. Copyright 2026 Robert W. Jones and CornfieldLabs LLC. The original reproduction script is licensed under PolyForm Noncommercial 1.0.0 (https://polyformproject.org/licenses/noncommercial/1.0.0/). AI-assisted development and experiment preparation; no claim of an overall competition victory.
