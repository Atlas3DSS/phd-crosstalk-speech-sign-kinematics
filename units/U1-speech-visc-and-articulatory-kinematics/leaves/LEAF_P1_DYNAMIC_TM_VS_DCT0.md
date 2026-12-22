# Bullion Leaf P1: Dynamic Tangent Fiber TM vs Static DCT-0 (`SSK-001`)

**Support Mask:** `[1, 1, 0, 0, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_STATIC_DCT0_VS_DYNAMIC_TM`
Exact 3-point mirror-twin glide `(-1, 0, +1)` vs `(+1, 0, -1)` yields identical time-order-invariant mean, midpoint, and energy (`I(Y; M) = 0`, `50%` balanced chance) while temporal diff hits `100%`. On `W10-12` `raw_logmel_80`, mean-pooled time-reversal drops to `0.5417` vs `1.0000` diff (`Atlas L2–L12` contextual mean-pooled hits `1.0`); on `W10-12B` `LibriTTS-R` (`239` segments), `ker(W_DCT0)` moves `DCT-0` near `0.3333` (`0.2552–0.3975` all layers, no equivalence test) while `DCT-1` holds (`0.6025–0.7280` all layers; `0.6611–0.7280` peaks, `NG-REC-77`).

### Ridge `T2_WHISPER_SILENT_CENTER_FLIP`
On controlled Klatt `600`, `raw_logmel_80` (`0.7708 vs 0.3646`), `Atlas-Ears-45M` (`L0..L10`), and `WavLM-Base+` (`L02..L12`, `L06 +55.20 pp`) preserve Strange (1989) Silent-Center dominance, whereas text-supervised `Whisper-small.en` uniquely flips to static-center dominance at `L4..L12` (`L6 0.6250 vs 0.9062`, `L12 0.6771 vs 0.8646`); real `LibriTTS-R` restores Silent-Center > Static-Center across `4/4` encoders (`NG-REC-78`).

## Punched Holes

- `T3_RATKO_STIFFNESS_VS_UNDERSHOOT` (`0`): routed to [Essay I](../essays/ESSAY_I_ARTICULATORY_STIFFNESS_AND_UNDERSHOOT.md) and [P2](LEAF_P2_STIFFNESS_AND_NORMALIZATION.md).
- `T4_OASA_NONUNIFORM_NORM_SCREEN` (`0`): routed to [Essay II](../essays/ESSAY_II_NORMALIZATION_AND_SOUND_CHANGE.md) and [P2](LEAF_P2_STIFFNESS_AND_NORMALIZATION.md).
- `T5_ATLAS_EARS_L12_AND_UNDERSHOOT` (`0`): routed to [Essay III](../essays/ESSAY_III_W1012_SILICON_SILENT_CENTER_SPLIT.md) and [P3](LEAF_P3_W1012_ARCHITECTURAL_SPLIT.md).
- `T6_KAGGLE_PVF_AND_VILLE_CLUSTER` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P4](LEAF_P4_KAGGLE_PVF_AND_VILLE.md).
- `T7_M97_VISC_VOID_AND_BRINE002` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_ANCESTORS_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Nonlinear erasure and speaker-level Silent-Center verification await `U2`.
