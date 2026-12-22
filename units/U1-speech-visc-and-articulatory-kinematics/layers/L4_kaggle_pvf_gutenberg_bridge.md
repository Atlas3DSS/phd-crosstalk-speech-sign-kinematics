# L4 Kaggle Zero-LLM-Judge PVF & Gutenberg Press Bridge (`SSK-001`)

**Links:** [L3 Conflict Board](L3_adversarial_conflict_board.md) · [L5 Proofs](L5_primary_proofs.md) · [PREREG](../prereg/PREREG_SSK001_SPEECH_VISC_DELTA.json)

## Attention-Window Summary (99 words)

To bridge frontier articulatory phonetics and neural speech geometry to the fat middle without LLM judges, this layer pairs two zero-LLM deterministic Kaggle PVF specimens with a five-rule Gutenberg Press practitioner card. Specimen A constructs an exact 3-point mirror-twin glide proving any Base M static/mean-pooled classifier is strictly blind to time reversal (I(Y; M) = 0, 50% chance) while Tangent Fiber TM achieves 100% separation. Specimen B computes exact anytime Ville supermartingale wealth bounds on W10-12B's 239 real-human LibriTTS-R segments under an explicit conditional-null caveat noting 20-speaker clustering, followed by five actionable engineering rules for speech ML teams.

## 1. Zero-LLM-Judge Kaggle PVF Specimens (`T13` / `T14`)

### Specimen A (`T13` Exact 3-Point Mirror-Twin Glide `Base M` vs `Tangent Fiber TM`)
- **Construct:** Define balanced binary classes (`P(Y = +) = P(Y = -) = 1/2`) over rising glide `x_+ = (-1, 0, +1)` and its exact time-reversal `x_- = (+1, 0, -1)` (`n = 3` frames).
- **Exact Invariants (scoped strictly to time-order-invariant statistics under balanced priors):**
  - Static mean (`DCT-0` / `Base M`): `mean(x_+) = mean(x_-) = 0`; midpoint (`static_center`): `x_+(0) = x_-(0) = 0`; total squared energy: `norm_2(x_+)^2 = norm_2(x_-)^2 = 2`.
  - Consequently, for EVERY time-order-invariant statistic `f(mean, midpoint, energy)` under balanced priors, `f(x_+) = f(x_-)` identically (`I(Y; M) = 0`, Bayes-optimal accuracy `= 50.0%` chance!).
  - Discrete first difference (`Tangent Fiber TM` / `DCT-1`): `Delta(x_+) = (+1, +1)` vs `Delta(x_-) = (-1, -1)` (`cos = -1.0000`, `100.0%` linearly separable) — explaining `W10-12` `raw_logmel_80` `t3` (`mean_pooled = 0.5417` vs `temporal_diff = 1.0000`, `NG-REC-77`). By contrast, contextual layers that encode temporal order into frame states before mean pooling (`W10-12` `Atlas-Ears L2–L12 mean_pooled = 1.0000`, `W10-12B` `WavLM L02 time_rev_mean_acc = 0.9812`) are NOT time-order-invariant statistics.

### Specimen B (`T14` Anytime Ville E-Process for `W10-12B` Real-Human Silent-Center Recovery)
- **Conditional-Null Contract (four explicit statistical scope labels):** Across `n = 239` voiced `280 ms` `LibriTTS-R` segments (`3`-class slope task, chance `p_0 = 1/3`), under the segment-level conditional null `H_0: P(X_i = 1 | F_{i-1}) <= 1/3` with fixed bet `lambda = 1/2` (`E_i = 1 + (1/2)(X_i - 1/3) in {5/6, 4/3}`):
  - `raw_logmel_80` (`L00`, `144/239 = 60.25%`): `log10(M_239) = 10.4690` (`M_239 = 2.944e10`, exact `2.9441484014e10 >> 20`).
  - `Atlas-Ears-45M` (`L08`, `138/239 = 57.74%`): `log10(M_239) = 9.2442` (`M_239 = 1.755e9`, exact `1.7548491963e9 >> 20`).
  - `WavLM-Base+` (`L06`, `164/239 = 68.62%`): `log10(M_239) = 14.5514` (`M_239 = 3.559e14`, exact `3.5592570193e14 >> 20`).
  - `Whisper-small.en` (`L08`, `168/239 = 70.29%`): `log10(M_239) = 15.3678` (`M_239 = 2.333e15`, exact `2.3325946801e15 >> 20`).
- **Four Mandatory Statistical Scope Labels:** (1) **Post-selected layers** (`L08`/`L06`/`L08` chosen by peak real-human slope accuracy); (2) **Single-arm `1/3` chance odds != paired Silent-Center > Static-Center superiority**; (3) **Conditional-null assumption** `P(X_i = 1 | F_{i-1}) <= 1/3`; and (4) **20-speaker segment clustering** (segments within a speaker are correlated). Stage-0 `U2` requires pre-selected speaker-level (`N >= 20` independent speakers) paired e-process certification!

## 2. Gutenberg Press Fat-Middle Practitioner Decision Card

1. **Never mean-pool dynamic speech embeddings before checking `t3` time-reversal.** Mean pooling erases `DCT-1` slope (`0.5417` vs `1.0000` on `raw_logmel_80`, `NG-REC-77`).
2. **Audit deep layers of text-supervised ASR encoders on Silent-Center & fast-rate glides.** `Whisper-small.en` flips to static-center dominance at `L4..L12` on Klatt `600`, whereas `Atlas-Ears` trails `Whisper` on fast-rate `gay_undershoot` (`NG-REC-78`, `NG-REC-79`).
3. **Do not treat uniform scaling or Lobanov/Gerstman range normalization as distortion-free across ages/dialects.** Oasa (`1993`) proves both leave residuals or distort vowel space; test unscreened vs screened cohorts (`U3`).
4. **Separate velocity scaling from intrinsic articulatory stiffness.** Fast speech can compress trajectories without collapsing category contrast (`Ratko 2021`, `U1`).
5. **Respect `BRINE-002` Floor-vs-Roof boundaries.** Acoustic formant/EMA metrics never override speaker or clinical community self-determination.

## What We Cannot Say

- `certifies_zero_unknowns: false`. Deterministic witnesses verify finite-sample math and sealed `W10-12`/`W10-12B` outputs; speaker-clustered `U1-U5` remain Stage-0.
