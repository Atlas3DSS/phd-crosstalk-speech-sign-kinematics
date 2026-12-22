# Bullion Leaf P3: W10-12 / W10-12B Architectural Split & Atlas-Ears Limits (`SSK-001`)

**Support Mask:** `[0, 1, 0, 0, 1, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T2_WHISPER_SILENT_CENTER_FLIP`
`Whisper-small.en` flips from Silent-Center dominance at `L0–L2` (`0.8646/0.8854` vs `0.7396/0.7917`) to static-center dominance across `L4..L12` on Klatt `600` (`L6 0.6250 vs 0.9062`), whereas `WavLM-Base+` sustains `L02..L12` (`L06 0.7812 vs 0.2292`, `+55.20 pp`) and real-human `LibriTTS-R` restores Silent-Center > Static-Center across `4/4` encoders (`NG-REC-78`).

### Ridge `T5_ATLAS_EARS_L12_AND_UNDERSHOOT`
Symmetric `S=0` audit exposes three concrete weaknesses on `Atlas-Ears-45M`: (1) final-layer `L12` decays to a slight Klatt flip (`0.4167 vs 0.4479`) and human tie (`-0.0042`); (2) fast-rate `gay_undershoot` trails `Whisper-small.en` across both heads (`M+TM` `0.4167–0.6667` vs `0.7500–0.9167`; `mean_only_base_M` `0.4583–0.7083` vs `0.7917–0.9583`); and (3) `WavLM-Base+` beats `Atlas-Ears` on both Klatt `L06` and real-human `LibriTTS-R` (`0.6862 vs 0.5774`), refuting `Atlas-Ears` exclusivity (`U1`, `U2`).

## Punched Holes

- `T1_STATIC_DCT0_VS_DYNAMIC_TM` (`0`): routed to [Essay III](../essays/ESSAY_III_W1012_SILICON_SILENT_CENTER_SPLIT.md) and [P1](LEAF_P1_DYNAMIC_TM_VS_DCT0.md).
- `T3_RATKO_STIFFNESS_VS_UNDERSHOOT` (`0`): routed to [Essay I](../essays/ESSAY_I_ARTICULATORY_STIFFNESS_AND_UNDERSHOOT.md) and [P2](LEAF_P2_STIFFNESS_AND_NORMALIZATION.md).
- `T4_OASA_NONUNIFORM_NORM_SCREEN` (`0`): routed to [Essay II](../essays/ESSAY_II_NORMALIZATION_AND_SOUND_CHANGE.md) and [P2](LEAF_P2_STIFFNESS_AND_NORMALIZATION.md).
- `T6_KAGGLE_PVF_AND_VILLE_CLUSTER` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P4](LEAF_P4_KAGGLE_PVF_AND_VILLE.md).
- `T7_M97_VISC_VOID_AND_BRINE002` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_ANCESTORS_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. `L12` readout fixes and fast-rate undershoot recovery await `U1` and `U2`.
