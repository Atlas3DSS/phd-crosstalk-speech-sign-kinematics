# Bullion Leaf P4: Zero-LLM 5-Parameter Witness & Hodge Ville Sensitivity (`SSK-002`)

**Support Mask:** `[0, 1, 0, 0, 1, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T2_AUSLAN_CLU_AND_ASPECT`
Hodge (`2013` Table 5.1 pp. 138–139) records `34/146` (`23.29%`) Round-1 CLU disagreement across `8` strata (`Single Certain 17/88 = 19.32%` through `DependEmbed Certain 40.00%` and `DependEmbed Uncertain 50.00%`); removing all four `Embed`-containing strata still leaves `22/113 = 19.47%`, and `~50%` stems from chunk boundary delineation (`NG-REC-82`).

### Ridge `T5_VILLE_CLU_AND_ZERO_INFO_PVF`
Kaggle `T13`/`T14` (`L4`) certifies two zero-LLM bounds: (1) constructed balanced non-manual-only negation holds exact `I(Y; H, O, L, M) = 0` (`50%` Bayes error) until non-manual `E` enters; and (2) testing Hodge's `34/146` against `p_0 = 0.15` under token-level conditional null yields anytime Ville wealth `M_146 = 27.389207 > 20` at `lambda = 0.5` and `31.466769 > 20` at `lambda = 0.6`, but `15.092405 < 20` at `lambda = 1.0`—exposing bet-fraction sensitivity while locking retelling-clustered certification into `U1`.

## Punched Holes

- `T1_NMF_MANUAL_ZERO_INFO` (`0`): routed to [Essay II](../essays/ESSAY_II_KATA_KOLOK_AND_OGS_NMF.md) and [P1](LEAF_P1_COMPOSITE_AND_NMF.md).
- `T3_NGT_STROKE_VS_OCCLUSION` (`0`): routed to [Essay III](../essays/ESSAY_III_NGT_STROKE_AND_BSL_COLLAPSE.md) and [P2](LEAF_P2_STROKE_AND_OCCLUSION.md).
- `T4_BSL_UNSEEN_SIGNER_COLLAPSE` (`0`): routed to [Essay III](../essays/ESSAY_III_NGT_STROKE_AND_BSL_COLLAPSE.md) and [P3](LEAF_P3_UNSEEN_SIGNER_COLLAPSE.md).
- `T6_BRINE002_KATA_KOLOK_ROOFS` (`0`): routed to [Essay II](../essays/ESSAY_II_KATA_KOLOK_AND_OGS_NMF.md) and [P5](LEAF_P5_BRINE002_AND_GAZE_VOID.md).
- `T7_B3F_GAZE_VOID_AND_M97` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_BRINE002_AND_GAZE_VOID.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Retelling-clustered Ville tests await `U1`.
