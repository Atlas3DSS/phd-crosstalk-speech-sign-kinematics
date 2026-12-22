# Essay IV: Mutual Critique & Pre-Registered Joint Tests U1-U5 (`SSK-002`)

**Mirrors:** Symmetric Critique & Stage-0 Prereg U1-U5 · **Links:** [L3 Conflict Board](../layers/L3_adversarial_conflict_board.md) · [Prereg JSON](../prereg/PREREG_SSK002_SIGN_GAZE_DELTA.json)

## Attention-Window Summary (102 words)

This closing essay synthesizes the six blind cross-provider panels into a symmetric scorecard holding both the six SSK-002 sign-language dissertations and Atlas's geometric architecture to identical falsification criteria, then locks five pre-registered Stage-0 joint tests (U1-U5). On the target side, Hodge's 23.29% CLU boundary instability, Ten Holt's Ch. 3 handshape necessity across Groups I-II (despite 3/5 and 4/9 path signs), and Bull's single-episode +0.56 pp BSL-1K_aligned collapse remain open. On Atlas's side, zero live sign-video or gaze silicon has been run, W10-12 speech invariance does not imply sign transfer, and BRINE-002 restricts all telemetry to public Floor kinematics.

## 1. Symmetric `S=0` Scorecard

1. **Segmentation & Composition (`NG-REC-82`).** Hodge (`2013`) and Gray (`2012`) break naive gloss-inflection assumptions, yet Hodge's `23.29%` Round-1 disagreement (`22/113 = 19.47%` after removing all four `Embed` strata, `~50%` boundary delineation) exposes severe chunking fragility—shared symmetrically by Atlas's fixed `280 ms` windows (`U1`).
2. **Five-Parameter Coupling (`NG-REC-81`).** Lackner (`2013` pp. 79, 81) motivates non-manual-only minimal-pair failure (`I(Y; Manual) = 0` on constructed pairs) while Ten Holt (`2010` Ch. 3 Table 3.3) breaks trajectory-only slogans because Groups I & II stay near zero without handshape despite `3/5` and `4/9` containing path movement (`*`). Both `M`, `TM`, and non-manual `E` must be modeled jointly (`U2`, `U3`).
3. **Broadcast OOD & Unverified Atlas Sign Transfer (`NG-REC-83`).** Bull (`2023` `BSL-1K_aligned` Table 5.9) exposes `+18.28 pp -> +0.56 pp` collapse on unseen signer + unseen genre (confounded by single-episode cells); symmetrically, Atlas holds **zero** live sign-video or eye-tracking silicon runs and suffers OOD tears (`GH3`, `Wall 2`, `Wall 5`, `Atlas-Ears L12`).
4. **Community Roofs & `B3F` Gaze Reconciliation (`NG-REC-84`).** Breau (`2020`) anchors `BRINE-002` Floor-vs-Roof sovereignty; reconciling both raw census batches recovers `27` `B2 ∩ B3F` records (`B3F = 30 -> 29` post-`#303`, `0` dance gaze; Bull pp. 4,10,16,21 is generic modality description, not an eye-tracking study; `Yarbus = 0/19`, `Muir & Richardson = 1/19`).

## 2. Pre-Registered Stage-0 Joint Falsification Gates (`U1-U5`)

- **`U1` (Retelling-Clustered Boundary Stability Gate — Hodge `2013` & Gray `2012` vs Atlas Windowing):** Evaluate leave-retelling-out boundary perturbation on public Auslan/BSL/LSF pose streams and retelling-clustered anytime Ville bounds.
  - *Falsifies target if:* Excluding boundary-delineation disputes reduces Hodge-style CLU disagreement below `10%` across `>= 20` retellings or discrete aspectual templates predict `>= 90%` of Auslan `AVM` tokens without depicting-verb parameters.
  - *Falsifies Atlas if:* Shifting temporal segmentation windows by `+- 50 ms` degrades `TM` dynamic classification by `> 15 pp` or retelling-clustered Ville wealth fails `M_N >= 20` (`alpha = 0.05`).
- **`U2` (Coupled Manual + Non-Manual Fusion Gate — Lackner `2013` vs Atlas Multi-Channel Floor):** Fuse public manual pose trajectories with head/torso/brow kinematics (`E`) without text supervision on public sign negation and conditional benchmarks.
  - *Falsifies target if:* Manual-only `[H, O, L, M]` trajectories achieve `>= 85%` polarity accuracy on non-manual-only ÖGS/BSL minimal-pair negation clips without head or torso cues.
  - *Falsifies Atlas if:* Adding non-manual kinematics (`E`) fails to improve leave-signer-out F1 by `>= 3.0 pp` over best single stream or triggers Wall-5 adapter interference `> 0`.
- **`U3` (Spatial Handshape vs Temporal Stroke Ablation Gate — Ten Holt `2010` Ch. 2–3 vs `M + TM`):** Replicate Ch. 2 temporal stroke gating (`P+, S, S+` vs `P, R`) and Ch. 3 spatial occlusion (`M`-masked vs `TM`-masked) on public sign pose benchmarks separating handshape-dependent (Groups I–II analog) from high-recognition (Group III analog) sign strata.
  - *Falsifies target if:* Motion-and-location-only features exceed `75%` accuracy on handshape-dependent signs (Ten Holt Groups I–II analog) without handshape or orientation.
  - *Falsifies Atlas if:* Joint `M + TM` fails to outperform both `M`-only and `TM`-only ablations by `>= 5.0 pp` across both Groups I–II and Group III sign strata.
- **`U4` (Multi-Episode Unseen-Signer + Unseen-Genre Gate — Bull `2023` Table 5.9 vs Atlas `O(k)` Alignment):** Evaluate across `>= 10` unseen-signer + unseen-genre episodes on public `BOBSL`/`MEDIAPI-RGB` pose streams, erasing static handshape/orientation (`ker(W_DCT0)` analog) while retaining `TM` + head/torso kinematics.
  - *Falsifies target if:* Multi-episode `SAT` beats `S+ audio` by `>= 10.0 pp` `F1@0.50` across `>= 10` unseen-signer + unseen-genre episodes (proving `BSL-1K_aligned` Table 5.9's `+0.56 pp` was a single-episode artifact).
  - *Falsifies Atlas if:* `M + TM` dynamic alignment fails to beat `S+ audio` by `>= 5.0 pp` `F1@0.50` on unseen signer + unseen genre (`vs +0.56 pp`) or drops `> 10 pp` under signer shift.
- **`U5` (Empirical Gaze n-Gon & `BRINE-002` Sovereignty Gate — Breau `2020`, Muir & Richardson `2005` vs Atlas):** Measure empirical human gaze fixation graphs (`face/eyes` vs `hands/torso`) strictly on public consented sign corpora before any 1-bit dart probing, with zero private clinical/Auslan vault access.
  - *Falsifies target if:* Human gaze fixations on public fluent signing concentrate `>= 40%` of fixations on moving hands rather than the face/upper-chest anchor, refuting Muir & Richardson (`2005`).
  - *Falsifies Atlas if:* Gaze-weighted kinematic graphs fail to cut 1-bit query budget by `>= 20%` vs uniform joint grids or violate `BRINE-002` Floor-only reporting.

## What We Cannot Say

- `certifies_zero_unknowns: false`. All five gates (`U1-U5`) remain pre-registered at Stage-0 (`M_0 = 1.0`).
