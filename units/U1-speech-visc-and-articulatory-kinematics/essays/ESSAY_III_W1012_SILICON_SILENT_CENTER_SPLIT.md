# Essay III: Live Silicon W10-12 & W10-12B Silent-Center Architectural Split (`SSK-001`)

**Mirrors:** `W10-12` (`600` Klatt Glides) & `W10-12B` (`LibriTTS-R` `4`-Encoder Audit) · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention-Window Summary (99 words)

Sealed RTX 3090 experiments W10-12 (600 synthetic Klatt glides, toggle_off_diff = 0.0 across 3 encoders) and W10-12B (239 real-human LibriTTS-R voiced segments across 20 speakers plus part_a_wavlm_klatt_600 with toggle_off_diff = 0.0, zero private clinical or Auslan files touched) test Strange (1989) Silent-Center perception and Nearey VISC directly in silicon. Two findings survive cleanly: time-order-invariant mean pooling destroys directionality while ker(W_DCT0) linear erasure preserves DCT-1 across 4/4 real-human encoders, and Whisper-small.en uniquely inverts to static-center dominance on deep Klatt layers. Symmetrically, Atlas-Ears-45M suffers L12 decay, trails Whisper on fast-rate undershoot, and trails WavLM on real human speech.

## 1. Where Base `M` Collapses & `ker(W_DCT0)` Holds (`NG-REC-77`)

Across both synthetic Klatt (`W10-12`) and real human speech (`W10-12B`, `LibriTTS-R` `239` segments / `20` speakers, `280 ms`, `L5 Proofs A–B`):
- **Time-Reversal Mirror-Twin Collapse:** On time-order-invariant `raw_logmel_80`, mean-pooled `Base M` drops to `0.5417` (`cls6 0.4062`), whereas `Tangent Fiber TM` (`temporal_diff`) hits **`1.0000`** (`cls6 0.8229`), and `phase_space_M_plus_TM` lifts Silent-Center from `0.3646` (`M`-only) to **`0.7708`** vs `0.3646` Static-Center-Only (exact 3-point balanced witness in `L4 Specimen A`; contextual layers mixing time before pooling—`Atlas-Ears L2–L12 mean_pooled = 1.0`, `WavLM L02 time_rev_mean_acc = 0.9812`—fall outside the time-order-invariant statistic hypothesis).
- **Real-Human Null-Space Erasure (`4/4` Encoders):** Projecting out `DCT-0` via `ker(W_DCT0)` moves `DCT-0` near nominal `1/3` chance (`0.2552–0.3975` across all layers, no formal chance-equivalence test in JSON; `0.2762` raw `L00`, `0.3305` `Atlas-Ears L06`, `0.2971` `WavLM L02`, `0.2803` `Whisper L08` on selected peak layers) while preserving `DCT-1` dynamic slope (`0.6025–0.7280` across all layers; `0.6611`, `0.6820`, `0.7113`, `0.7280` at per-encoder peaks).

## 2. The Architectural Split & Honest Breaks on `Atlas-Ears-45M` (`NG-REC-78`, `NG-REC-79`)

1. **Whisper's Unique Klatt Deep-Layer Inversion:** On controlled Klatt `600`, `raw_logmel_80` (`+40.62 pp`), `Atlas-Ears-45M` (`L0..L10`), and **`WavLM-Base+` (`L02..L12`, peaking `L06 0.7812 vs 0.2292`, `+55.20 pp`)** maintain Strange (1989) Silent-Center dominance, whereas text-supervised **`Whisper-small.en`** flips from edge dominance (`L0–L2`) to **static-center dominance at `L4..L12`** (`L6 0.6250 vs 0.9062`, `L12 0.6771 vs 0.8646`). On real-human `LibriTTS-R`, all `4/4` encoders recover Silent-Center > Static-Center (`raw +10.88 pp`, `Atlas-Ears L08 +14.23 pp`, `WavLM L06 +17.99 pp`, `Whisper L08 +14.64 pp`).
2. **Symmetric `S=0` Hit on `Atlas-Ears-45M`:** Our blind panels (`flea_B2_atlas_breaker`) rightly press three real Atlas weaknesses: (a) `Atlas-Ears-45M` decays at final layer `L12` (`0.4167 vs 0.4479` Klatt flip; `-0.0042` human tie); (b) `Atlas-Ears` trails `Whisper` on fast-rate `gay_undershoot` across BOTH heads (`phase_space_M_plus_TM`: `0.4167–0.6667` vs `0.7500–0.9167`; `mean_only_base_M`: `0.4583–0.7083` vs `0.7917–0.9583`; combined `0.4167–0.7083` vs `0.7500–0.9583`); and (c) self-supervised `WavLM-Base+` outperforms `Atlas-Ears` on BOTH Klatt `L06` (`+55.20 pp`) and real-human Silent-Center (`0.6862 vs 0.5774`), refuting any claim of `Atlas-Ears` architectural exclusivity!

## What We Cannot Say

- `certifies_zero_unknowns: false`. Residual `DCT-1` decodability after `ker(W_DCT0)` proves linear recoverability rather than human perceptual mechanism; speaker-clustered and EMA-paired gates await `U1-U5`.
