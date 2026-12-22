# Bullion Leaf P2: Temporal Stroke Gating vs Spatial Handshape Occlusion (`SSK-002`)

**Support Mask:** `[1, 0, 1, 0, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_NMF_MANUAL_ZERO_INFO`
Manual-only pipelines lose non-manual-only negation clauses and lexical minimal pairs (`Lackner 2013` pp. 79, 81, 223; `Ten Holt 2010` p. 61 `minute`/`second` reliance), yielding `I(Y; Manual) = 0` on constructed balanced non-manual-only minimal pairs (`NG-REC-81`).

### Ridge `T3_NGT_STROKE_VS_OCCLUSION`
Ten Holt (`2010`, TU Delft) cleanly separates temporal stroke salience from spatial occlusion: Ch. 2 (`27` NGT users, `1,262` obs/segment, pp. 33–35) groups `P+, S, S+` strokes as information-rich vs poor `P, R`, **yet** Ch. 3 (`80` stimuli, Table 3.3 p. 65) proves Groups I & II stay near zero without handshape even though path movement (`*`) occurs in `3/5` Group I, `4/9` Group II, and `3/5` Group III, and unmodified isolated signs hit `42%` error (p. 61). Both `M` and `TM` are strictly required (`U3`).

## Punched Holes

- `T2_AUSLAN_CLU_AND_ASPECT` (`0`): routed to [Essay I](../essays/ESSAY_I_AUSLAN_COMPOSITE_AND_ASPECT.md) and [P1](LEAF_P1_COMPOSITE_AND_NMF.md).
- `T4_BSL_UNSEEN_SIGNER_COLLAPSE` (`0`): routed to [Essay III](../essays/ESSAY_III_NGT_STROKE_AND_BSL_COLLAPSE.md) and [P3](LEAF_P3_UNSEEN_SIGNER_COLLAPSE.md).
- `T5_VILLE_CLU_AND_ZERO_INFO_PVF` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P4](LEAF_P4_KAGGLE_PVF_AND_VILLE.md).
- `T6_BRINE002_KATA_KOLOK_ROOFS` (`0`): routed to [Essay II](../essays/ESSAY_II_KATA_KOLOK_AND_OGS_NMF.md) and [P5](LEAF_P5_BRINE002_AND_GAZE_VOID.md).
- `T7_B3F_GAZE_VOID_AND_M97` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_BRINE002_AND_GAZE_VOID.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Joint `M + TM` path-vs-non-path ablation awaits `U3`.
