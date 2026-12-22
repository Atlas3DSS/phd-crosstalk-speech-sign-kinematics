# Bullion Leaf P1: Grassmann & Hyperbolic Skeleton Manifolds (`SSK-003`)

**Support Mask:** `[1, 1, 0, 0, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_EUCLIDEAN_MEAN_SINGULARITY`
Antipodal `SO(2)` rotations `(I, -I)` average to `0` (`det = 0`) and `SO(3)` `(I_3, diag(-1,-1,1))` averages to rank-1 `diag(0,0,1)`. Slama (`2014` pp. 144–145, 155) models skeletons on the oriented Grassmannian `SO(n)/(SO(d) x SO(n-d))` (vs ordinary `O(n)/(O(d) x O(n-d))`) via `T_{[U]}` exp/log maps; Akremi (`2025` Table 5.2 p. 118) shows hyperbolic `TS-HAGG-Net` beats `ST-Euc-Net` by `+8.42 pp` (`UAV-Human`) and `+6.30 pp` (`DHG-14`, `NG-REC-85`).

### Ridge `T2_MANIFOLD_BENCHMARK_CEILINGS`
Manifold lifts do not guarantee universal dominance: Slama's `MSR-Action 3D` `Ψ` angle (`86.21%`, Table 6.2 p. 162, `5` train/`5` test actors) trails `HON4D+Ddisc` (`88.89%`, `-2.68 pp`; `93.75%` clip NN p. 102 unmatched), and Akremi's online `InHard` drops to `0.631` acc (`0.661` F1, Table 3.11 p. 74) while `UAV-Gesture` (`93.41%`/`92.74%`, p. 120) inherits `OpenPose` noise (`NG-REC-86`).

## Punched Holes

- `T3_EGYPTIAN_QUADRAT_CATALAN` (`0`): routed to [Essay II](../essays/ESSAY_II_EGYPTIAN_QUADRATS_AND_MAYAN_BLOCKS.md) and [P2](LEAF_P2_QUADRAT_AND_MAYAN_2D.md).
- `T4_MAYAN_SPARSE_NONIDENT` (`0`): routed to [Essay II](../essays/ESSAY_II_EGYPTIAN_QUADRATS_AND_MAYAN_BLOCKS.md) and [P2](LEAF_P2_QUADRAT_AND_MAYAN_2D.md).
- `T5_ATLAS_ZERO_VIDEO_SCRIPT_SILICON` (`0`): routed to [Essay III](../essays/ESSAY_III_STRUCTURAL_TWIN_AND_ATLAS_LIMITS.md) and [P3](LEAF_P3_BENCHMARK_AND_ATLAS_CRACKS.md).
- `T6_KAGGLE_PVF_SO2_AND_CATALAN` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P4](LEAF_P4_KAGGLE_PVF_AND_CATALAN.md).
- `T7_M97_SILO_AND_BRINE002` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_ANCESTORS_AND_BRINE002.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Multi-seed subject-level comparisons await `U1` and `U2`.
