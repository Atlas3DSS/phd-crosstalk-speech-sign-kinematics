# L4 Kaggle Zero-LLM PVF Bridge & Gutenberg Press Card (`SSK-002`)

**Links:** [L3 Conflict Board](L3_adversarial_conflict_board.md) · [L5 Primary Proofs](L5_primary_proofs.md) · [Hub README](../../../README.md)

## Attention-Window Summary (94 words)

This layer translates SSK-002's sign-phonology and gaze boundaries into deterministic, zero-LLM Kaggle T13/T14 falsification specimens and a plain-language Gutenberg Press practitioner card. Specimen A constructs an exact 5-parameter minimal pair matching Lackner's (2013) OGS headshake negation where manual-only channels carry exactly 0 bits of polarity information (I(Y; H,O,L,M) = 0). Specimen B verifies Hodge's (2013) 34/146 (23.29%) Round-1 CLU disagreement under exact anytime Ville wealth against her 15% threshold (M_146 = 27.3892 > 20 at lambda = 0.5, yet 15.0924 < 20 at lambda = 1.0), proving bet-fraction sensitivity.

## 1. Zero-LLM Kaggle `T13`/`T14` Deterministic Specimens

### Specimen A (`T13`): Constructed Balanced 5-Parameter Non-Manual-Only Minimal-Pair Witness (`NG-REC-81`)
- **Setup (constructed minimal-pair model inspired by Lackner `2013` p. 81's non-manual-only clause):** Note empirically that Lackner (`2013` p. 79) reports most ÖGS headshakes **co-occur** with manual negators, while p. 81 documents a clause negated solely by the non-manual marker. Restricting to that non-manual-only minimal-pair regime, construct balanced class `Y in {0, 1}` (`P(Y=0) = P(Y=1) = 1/2`) over 5-parameter vector `(H, O, L, M, E)` where manual channels `(H, O, L, M) = m_0` are identical across classes while non-manual head-rotation `E = (-1)^Y * omega_0` (`omega_0 != 0`).
- **Deterministic Check:** For every classifier `f(H, O, L, M)` on this balanced constructed pair, `I(Y; H, O, L, M) = 0` bits and Bayes error is identically `0.5000`; adding non-manual `E` yields `I(Y; E) = 1.0000` bit (`0.0000` error). This does NOT claim universal `I(Neg; Manual | NMF) = 0` across natural ÖGS clauses where manual negators co-occur.
- **Symmetric Caveat (Ten Holt Ch. 3):** Conversely, setting `(M, L)` identical across two distinct static handshapes `H_0 != H_1` gives `I(Y; M, L) = 0` bits—matching Ten Holt Table 3.3 (p. 65), where Groups I & II fail without static handshape despite `3/5` and `4/9` containing path movement (`*`).

### Specimen B (`T14`): Anytime Ville Calibration on Hodge (`2013`) Round-1 Disagreement (`NG-REC-82`)
- **Inputs (exact Table 5.1 pp. 138–139):** `n = 146` Round-1 CLU tokens checked (`112` agree, `k = 34` disagree, `r = 23.2877%`), tested against Hodge's explicit `p_0 = 0.15` critical threshold (p. 140) under conditional null `H_0: P(D_i = 1 | F_{i-1}) <= 0.15` with Ville increment `E_i = 1 + lambda (D_i - 0.15)`:
  - At **`lambda = 0.5`**: `E(1) = 1.425000`, `E(0) = 0.925000` -> `M_146 = 1.425^34 * 0.925^112 = 27.389207 > 20` (`log10 = 1.437579`, anytime `alpha = 0.05` crossing!).
  - At **`lambda = 0.6`**: `E(1) = 1.510000`, `E(0) = 0.910000` -> `M_146 = 31.466769 > 20` (`log10 = 1.497852`).
  - At **`lambda = 1.0`**: `E(1) = 1.850000`, `E(0) = 0.850000` -> **terminal wealth** `M_146 = 15.092405 < 20` (`log10 = 1.178758`). Crucially, terminal `M_146 < 20` does **not** establish absence of an anytime crossing: ordering is path-dependent (`5` disagreements first hits `1.85^5 = 21.669987 > 20`, whereas all `112` agreements first caps peak wealth at `15.092405`).
- **Clustering Caveat:** Because the `146` tokens come from `20` Auslan Corpus retellings with cluster-varying sampling (`12%` of `Single Certain` to `100%` of `DependEmbed Uncertain`), retelling-clustered Ville certification is locked into `U1`.

## 2. Gutenberg Press Practitioner Card (Fat-Middle Transfer)

1. **Never build a manual-only sign pipeline:** Stripping headshakes, brow raises, eye gaze, and torso shifts (`E`) erases non-manual-only negation clauses (`Lackner 2013` p. 81), conditional/modal cues, and lexical minimal pairs (`Ten Holt 2010` p. 61).
2. **Never trust seen-signer accuracy:** Bull (`2023` Table 5.9) proves `+18.28 pp` seen-signer gains can collapse to `+0.56 pp` on an unseen signer in an unseen genre. Always report leave-signer-and-genre-out scores.
3. **Keep both handshape (`M`) and path velocity (`TM`):** Ten Holt (`2010` Ch. 3) proves motion/location alone fails for non-path signs (Groups I & II), while Ch. 2 proves strokes (`P+, S, S+`) carry lexical timing.
4. **Separate segmentation from labeling:** Half of Hodge's (`2013`) `23.29%` disagreements occurred on where a clause-like unit begins and ends—audit chunk boundaries before blaming classifiers.
5. **Respect `BRINE-002` community sovereignty:** Automated pose/gaze models measure Floor kinematics only; Deaf and Indigenous communities define meaning, fluency, and linguistic Roofs (`Breau 2020`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Deterministic witnesses verify algebraic identities and frozen Table 5.1 arithmetic without certifying unexecuted Stage-0 gates `U1-U5`.
