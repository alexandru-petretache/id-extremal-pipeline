# A Verification-First Pipeline for Extremal Degree-Based Graph Indices

Reproducibility repository for the SYNASC 2026 submission *"A Verification-First Computational
Pipeline for Extremal Problems on Degree-Based Graph Indices."* Every table and every number in the
paper regenerates from the scripts below; per-script reference outputs are in `expected_outputs/`.

## Install

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt        # networkx only; pure Python, single machine
```

Run everything from the repository root (`python3 experiments/<script>.py`).

## Layout

| path | contents |
|---|---|
| `src/indices.py` | independence number (exact; leaf-decomposed fast path + its random cross-validation), inverse degree, the 8-function convex battery |
| `src/candidates.py` | deficiency-one candidate degree multisets (partition-indexed) |
| `src/realizations.py` | exhaustive **labelled** realization enumerator (each labelled simple graph exactly once; min-alpha, counts, early exit, caps) |
| `src/factorized.py` | exhaustive **leaf-factorized** realizability test (alpha = L + alpha(G[F]); F-clique pruning) and certificate extraction |
| `src/classes.py` | connected c-cyclic class enumeration as spanning trees + c edges (exact and WL-assisted tiers) |
| `src/walks.py` | unbiased / alpha-guided double-edge-swap walk estimators |

## Paper-to-script reproduction map

| paper object | script | runtime (1 core, pure Python) |
|---|---|---|
| pre-flight validations (Sec. III) | `exp0_validate.py` | ~5 s |
| Table I (exhaustive min-alpha, D_2..D_5) | `exp1_min_alpha_table.py` | ~30 s |
| Table II rows (10,5),(12,6); full c=4 exclusion list; c=5 strata | `exp2_scan_c4_c5.py` | ~4 min |
| Table II rows (11,6),(13,7) | `exp3_second_instances.py` | ~10 s |
| Table II rows (14,7),(16,8),(18,9) + both falsification checks | `exp4_c6_c7_c8.py` | ~1 min |
| Table I walk columns (replication) | `exp5_walk_replication.py` (`--quick` for a fast pass) | ~4 min (quick: ~1 min) |
| Case III batteries (48 cases) + deficiency-2 checks | `exp6_batteries.py` | ~2 min |
| the five printed certificates, verified independently | `exp7_certificates.py` | instant |
| c=9 (20,10) frontier scan (open; resumable) | `exp8_c9_frontier.py [seconds]` | user-chosen budget |

## Evidential tiers

Every claim in the paper carries one of: **exhaustive** / **WL-assisted** / **protocol-based (walk)** /
**heuristic**. In this repository: `exp1`–`exp4` and `exp7` are exhaustive; `exp6`'s tricyclic half is
WL-assisted (its bicyclic half is exact); `exp5` is the protocol layer, validated against the exhaustive
ground truth of `exp1`; guided walks appear only as the object of study, never as evidence.

## Citation

If you use this code, please cite the SYNASC paper (bibliographic details after publication) and its
companion manuscripts referenced therein.

## License

MIT (see `LICENSE`).
