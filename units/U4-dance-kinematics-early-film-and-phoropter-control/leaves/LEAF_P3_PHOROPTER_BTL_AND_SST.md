# Bullion Leaf P3: 1-Bit Phoropter Minimax, `SST` & Fano Click Floor (`SSK-004`)

**Support Mask:** `[0, 0, 1, 0, 1, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T3_BTL_MINIMAX_AND_SST`
Chen (`2022` p. 22 Eq. 2.12) gives a w.h.p. BTL MLE upper bound `exp(-(1-o(1)) SNR/8)` under `np/(log n) -> inf`, `kappa = O(1)`, `k ≍ n`, `SNR -> inf`; Theorem `2.4.3` (pp. 27–28, `k -> inf`, Eq. `2.19`) shows spectral ranking can be suboptimal in general (with two-level `kappa = Delta` equality permitted pp. 33–34), and p. 23 gives sufficient top-`5` `SNR > (1+eps) 2 log n`. Karlé (`2024` pp. 22, 77, 120) cites Yuxin Chen `[9]` & Pinhan Chen `[8]` and motivates nonparametric `SST` (Shah et al. `2016` §2.2, `NG-REC-91`).

### Ridge `T5_FANO_PHOROPTER_CLICK_FLOOR`
For `K = 16` 1-bit Rekoss-disc states under uniform prior & memoryless `BSC(0.85)`, capacity `C = 0.390160` bits/click gives idealized `4/C = 10.252212` clicks and exact finite-error Fano **`>= 9.017483` at `P_e = 0.05`** (fixed `n >= 10`; `>= 9.944999` at `P_e = 0.01`; zero-error impossible in finite clicks). Coupled with `Study 1339` `82.4%` probe tax, naive loops face steep overhead (`U3`, `U5`).

## Punched Holes

- `T1_LABAN_NYQUIST_AND_COLLISION` (`0`): routed to [Essay I](../essays/ESSAY_I_QUANTITATIVE_LABAN_AND_SAMPLING.md) and [P1](LEAF_P1_LABAN_AND_SAMPLING.md).
- `T2_RAQS_SHARQI_AND_FILM_VOIDS` (`0`): routed to [Essay II](../essays/ESSAY_II_RAQS_SHARQI_AND_EARLY_FILM_VOID.md) and [P2](LEAF_P2_RAQS_SHARQI_AND_FILM_VOID.md).
- `T4_LDDMM_DEFORMATION_ORBIT_WALL` (`0`): routed to [Essay III](../essays/ESSAY_III_PHOROPTER_RANKING_AND_LDDMM_ORBITS.md) and [P4](LEAF_P4_LDDMM_ORBIT_AND_FANO.md).
- `T6_EARLY_FILM_ARCHIVAL_BRINE002` (`0`): routed to [Essay II](../essays/ESSAY_II_RAQS_SHARQI_AND_EARLY_FILM_VOID.md) and [P2](LEAF_P2_RAQS_SHARQI_AND_FILM_VOID.md).
- `T7_M97_PHOROPTER_AND_NOTATION_SILO` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_ANCESTORS_AND_BRINE002.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Adaptive `SST` click-efficiency and closed-loop overhead gates await `U3` and `U5`.
