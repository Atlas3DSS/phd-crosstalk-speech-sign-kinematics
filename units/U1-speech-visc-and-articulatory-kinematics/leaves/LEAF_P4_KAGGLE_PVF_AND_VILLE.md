# Bullion Leaf P4: Zero-LLM Kaggle PVF & Anytime Ville Bounds (`SSK-001`)

**Support Mask:** `[1, 0, 0, 0, 0, 1, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_STATIC_DCT0_VS_DYNAMIC_TM`
Kaggle `T13` Specimen A (`L4`) certifies an exact 3-point glide `(-1, 0, +1)` vs `(+1, 0, -1)` where static mean, midpoint, and squared energy are identical (`I(Y; M) = 0`), whereas first-difference `TM` has `cos = -1.0000` (`100%` separation), directly matching `W10-12` `raw_logmel_80` `t3` (`0.5417` vs `1.0000`).

### Ridge `T6_KAGGLE_PVF_AND_VILLE_CLUSTER`
Under the segment-level conditional null `H_0: P(X_i = 1 | F_{i-1}) <= 1/3` (`lambda = 1/2`, `E_i in {5/6, 4/3}`) on `W10-12B`'s `239` `LibriTTS-R` segments, exact anytime wealth hits `M_239 = 2.944e10` (`raw`), `1.755e9` (`Atlas-Ears L08`), `3.559e14` (`WavLM L06`), and `2.333e15` (`Whisper L08`)—explicitly labeling post-selected layers, `1/3` chance odds != paired superiority, conditional null, and `20`-speaker clustering (`U2`).

## Punched Holes

- `T2_WHISPER_SILENT_CENTER_FLIP` (`0`): routed to [Essay III](../essays/ESSAY_III_W1012_SILICON_SILENT_CENTER_SPLIT.md) and [P1](LEAF_P1_DYNAMIC_TM_VS_DCT0.md).
- `T3_RATKO_STIFFNESS_VS_UNDERSHOOT` (`0`): routed to [Essay I](../essays/ESSAY_I_ARTICULATORY_STIFFNESS_AND_UNDERSHOOT.md) and [P2](LEAF_P2_STIFFNESS_AND_NORMALIZATION.md).
- `T4_OASA_NONUNIFORM_NORM_SCREEN` (`0`): routed to [Essay II](../essays/ESSAY_II_NORMALIZATION_AND_SOUND_CHANGE.md) and [P2](LEAF_P2_STIFFNESS_AND_NORMALIZATION.md).
- `T5_ATLAS_EARS_L12_AND_UNDERSHOOT` (`0`): routed to [Essay III](../essays/ESSAY_III_W1012_SILICON_SILENT_CENTER_SPLIT.md) and [P3](LEAF_P3_W1012_ARCHITECTURAL_SPLIT.md).
- `T7_M97_VISC_VOID_AND_BRINE002` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_ANCESTORS_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Speaker-level paired Ville certification awaits `U2`.
