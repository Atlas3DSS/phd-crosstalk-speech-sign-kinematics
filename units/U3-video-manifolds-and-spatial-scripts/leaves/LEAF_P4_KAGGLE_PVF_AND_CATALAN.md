# Bullion Leaf P4: Zero-LLM `SO(2)` Singularity & Catalan Tree-Loss Proofs (`SSK-003`)

**Support Mask:** `[1, 0, 0, 0, 0, 1, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_EUCLIDEAN_MEAN_SINGULARITY`
Antipodal rotations `R(0) = I_2` and `R(pi) = -I_2` in `SO(2)` average to the zero matrix (`det = 0`, non-unique polar factor), motivating intrinsic Grassmann (`Slama 2014`) and hyperbolic (`Akremi 2025`, `+8.42 pp` `UAV-Human`, `+6.30 pp` `DHG-14`) manifold lifts (`NG-REC-85`).

### Ridge `T6_KAGGLE_PVF_SO2_AND_CATALAN`
Kaggle `T13`/`T14` (`L4`) verifies exact zero-LLM bounds: (1) `det((I_2 - I_2)/2) = 0` on `SO(2)` and rank-1 `diag(0,0,1)` on `SO(3)`; and (2) independent Catalan log-cardinality (max conditional entropy under uniform trees) for unbracketed `k`-glyph flattening: `k=3 -> 2` (`1.000000` bit), `k=4 -> 5` (`2.321928` bits), `k=5 -> 14` (`3.807355` bits), `k=6 -> 42` (`5.392317` bits; deterministic grammar `= 0`, `NG-REC-87`).

## Punched Holes

- `T2_MANIFOLD_BENCHMARK_CEILINGS` (`0`): routed to [Essay I](../essays/ESSAY_I_GRASSMANN_AND_HYPERBOLIC_VIDEO.md) and [P1](LEAF_P1_GRASSMANN_AND_HYPERBOLIC.md).
- `T3_EGYPTIAN_QUADRAT_CATALAN` (`0`): routed to [Essay II](../essays/ESSAY_II_EGYPTIAN_QUADRATS_AND_MAYAN_BLOCKS.md) and [P2](LEAF_P2_QUADRAT_AND_MAYAN_2D.md).
- `T4_MAYAN_SPARSE_NONIDENT` (`0`): routed to [Essay II](../essays/ESSAY_II_EGYPTIAN_QUADRATS_AND_MAYAN_BLOCKS.md) and [P2](LEAF_P2_QUADRAT_AND_MAYAN_2D.md).
- `T5_ATLAS_ZERO_VIDEO_SCRIPT_SILICON` (`0`): routed to [Essay III](../essays/ESSAY_III_STRUCTURAL_TWIN_AND_ATLAS_LIMITS.md) and [P3](LEAF_P3_BENCHMARK_AND_ATLAS_CRACKS.md).
- `T7_M97_SILO_AND_BRINE002` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_ANCESTORS_AND_BRINE002.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Deterministic witnesses verify algebraic identities prior to `U1-U5`.
