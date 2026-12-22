# Essay IV: Mutual Critique & Pre-Registered Joint Tests U1-U5 (`SSK-001`)

**Mirrors:** Mutual Critique & Stage-0 Prereg · **Links:** [L0](../layers/L0_elevator.md) · [PREREG](../prereg/PREREG_SSK001_SPEECH_VISC_DELTA.json)

## Attention-Window Summary (102 words)

Evaluating four frozen doctoral dissertations symmetrically alongside Atlas's W10-12 and W10-12B live silicon exposes complementary blind spots across human articulatory phonetics and neural speech encoders. Ratko, Hind, Oasa, and Soskuthy supply real EMA vocal-tract trajectories, child-to-adult non-uniformity, and systemic sound-change pressures missing from synthetic Klatt glides and unaged LibriTTS-R windows—directly rebuking Atlas-Ears-45M's L12 decay, fast-rate undershoot deficit, and WavLM lag. Symmetrically, W10-12B's ker(W_DCT0) erasure and blind panel critique expose Ratko's temporal-compression confound, Oasa's 21.04% screening bias, and a zero-PDF global Silent-Center PhD void (distinct from VISC PhDs Almurashi 2022 and Morrison 2006). Five Stage-0 gates (U1-U5) test both symmetrically.

## 1. Symmetric Critique Summary

1. **Kinematics vs Compression (`NG-REC-77`, `NG-REC-79`).** Ratko's (`2021`) EMA data rebukes purely acoustic Klatt glides, yet uniform temporal compression and equal-shift contrast preservation confound stiffness attribution unless targets and achieved durations are modeled independently (`U1`).
2. **Real Speech vs Architectural Exclusivity (`NG-REC-78`).** `W10-12`/`W10-12B` expose `Whisper-small.en`'s deep-layer Klatt static-center inversion while confirming `4/4` real-human `ker(W_DCT0)` survival, yet `WavLM-Base+` (`0.6862` human, `+55.20 pp` Klatt `L06`) and `Whisper` (`0.7029` human, `0.7500–0.9583` `gay_undershoot`) beat `Atlas-Ears-45M` (`0.5774` human, `L12` decay), forbidding Atlas overclaiming (`U2`).
3. **Cross-Age Scaling, Context & Silos (`NG-REC-79`, `NG-REC-80`).** Oasa's (`1993`) child-to-adult non-uniformity exposes `W10-12B`'s unaged corpus scope even as Oasa's `21.04%` (`125/594`) screening risks selection distortion (`U3`), while fixed `280 ms` windows and `/pVp/` frames share context-conditioning confounds (`U4`).

## 2. Pre-Registered Stage-0 Joint Falsification Gates (`U1-U5`)

- **`U1` (Stiffness vs Temporal-Compression & Fast-Rate Undershoot Gate — Ratko `2021` vs `W10-12`):** Jointly evaluate EMA tongue-dorsum trajectories and neural encoders under matched normal-vs-fast speech rates with independent target-attainment and time-warped null controls.
  - *Falsifies target if:* Time-compressed invariant trajectories reproduce Ratko's fast-rate peak-velocity shifts within `<= 5%` RMS error or individual-speaker displacement collapses `> 15%` in both vowel classes.
  - *Falsifies Atlas if:* `Atlas-Ears-45M` trails `WavLM-Base+` or `Whisper-small.en` by `> 10 pp` on fast-rate `gay_undershoot` or fails `>= 75%` EMA-matched dynamic slope recovery.
- **`U2` (Speaker-Level Anytime Silent-Center & Non-Linear Erasure Gate — Strange `1989` vs `W10-12B`):** Run leave-one-speaker-out paired Silent-Center vs Static-Center tests (`N >= 20` independent speakers) plus nonlinear MLP erasure beyond linear `ker(W_DCT0)`.
  - *Falsifies target if:* Nonlinear `DCT-0` erasure preserves `>= 80%` of `DCT-1` accuracy while human/perceptual identification collapses to chance (`<= 40%`), breaking linear-decodability-as-representation claims.
  - *Falsifies Atlas if:* `Atlas-Ears-45M` fails speaker-level Ville `M_N >= 20` (`alpha = 0.05`) for Silent-Center > Static-Center at final readout layer `L12` or degrades `> 15 pp` from `L0` to `L12`.
- **`U3` (Unscreened Child-to-Adult Non-Uniform Normalization Gate — Oasa `1993` vs Atlas Local Charts):** Compare uniform scaling, Gerstman/Lobanov range normalization, and local-tangent `O(k)` charts across unscreened vs `1/2` and `1/3` screened adult-plus-child vowel corpora (`N >= 30` speakers including children).
  - *Falsifies target if:* Removing Oasa's `21.04%` screening reverses the ranking of Nearey log-mean vs Lobanov/Gerstman by `> 5 pp` leave-one-speaker-out accuracy.
  - *Falsifies Atlas if:* Local-tangent `O(k)` normalization fails to beat Nearey log-mean by `>= 3 pp` on unseen child-to-adult vowel trajectories or exceeds `10%` Wall-2 chart tear.
- **`U4` (Coda-Context Decoupling & Headedness Inversion Gate — Hind `1997`, Ratko `2021` vs `W10-12B`):** Test vowel `M + TM` invariance across voiced/voiceless codas and non-bilabial contexts, plus opposing CV dependency predictions for Hind's headedness rules.
  - *Falsifies target if:* Reversing Hind's head-dependent direction yields observationally equivalent CV distributions (`<= 2%` prediction divergence) or coda context drives `> 20 pp` vowel-slope drift.
  - *Falsifies Atlas if:* `W10-12B` `280 ms` windows lose `> 15 pp` `DCT-1` slope accuracy once consonantal transitions are masked out.
- **`U5` (Diachronic Dispersion & `BRINE-002` Clinical/Community Roof Gate — Sóskuthy `2013` vs Atlas):** Measure multi-generation speaker-listener drift and non-neurotypical / accented speech transfer strictly on public consented corpora without touching private clinical vaults.
  - *Falsifies target if:* Prototype and exemplar dispersion models diverge by `> 15%` Wasserstein distance under matched functional-load pressures across `>= 50` simulated generations, refuting Sóskuthy's (`2013` p. 11) system-level adaptive-landscape stability claim.
  - *Falsifies Atlas if:* Frozen `M + TM` encoders drop `> 20 pp` on public accented or dysarthric vowel trajectories or incur `>= 50%` probe overhead.

## What We Cannot Say

- `certifies_zero_unknowns: false`. `U1-U5` remain Stage-0 (`M_0 = 1.0`) beyond sealed `W10-12` and `W10-12B`.
