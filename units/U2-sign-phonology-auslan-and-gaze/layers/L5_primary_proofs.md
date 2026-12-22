# L5 Primary Proofs, Exact Frozen Tables & Bounds (`SSK-002`)

**Links:** [L4 Kaggle & Gutenberg](L4_kaggle_pvf_gutenberg_bridge.md) · [Essay I](../essays/ESSAY_I_AUSLAN_COMPOSITE_AND_ASPECT.md) · [Prereg U1-U5](../prereg/PREREG_SSK002_SIGN_GAZE_DELTA.json)

## Attention-Window Summary (114 words)

This layer pins every primary forensic measurement across all six SSK-002 frozen PDFs (1,655 pages), reproduces Hodge's full 8-row Round-1 CLU agreement table (n=146, 34/146 = 23.29%, all-Embed-removed 22/113 = 19.47%), exact anytime Ville wealth values at lambda in {0.5, 0.6, 1.0}, Bull's full 4-cell BSL-1K_aligned Table 5.9 seen/unseen signer-genre matrix (+17.16, +18.28, +7.87, and +0.56 pp), Ten Holt's Ch. 2 (27 NGT users) and Ch. 3 (42% unmodified error; path stars 3/5, 4/9, 3/5 across Groups I-III) splits, Lackner's 13-signer OGS non-manual grammar (pp. 79, 81), Gray's metaphoric double mapping, and Breau's 30 Bengkala Kata Kolok interviews.

## 1. Frozen Corpus Identity & Page Map (`6` Verified PhDs, `1,655` pp.)

| Slug | Author & Verified Thesis/Defense Date | Institution & Supervisors | Pages / Bytes | Exact Verified Primary Anchor |
|---|---|---|---|---|
| `hodge_2014_macquarie_auslan` | Gabrielle Hodge (thesis Oct `2013`, dep `2022`) | Macquarie (`Trevor Johnston`) | `260` pp. / `3,109,944` B | `20` Auslan Corpus retellings; Round-1 CLU disagreement `34/146 = 23.29%` vs `15%` cutoff (pp. 138–140). |
| `gray_2013_macquarie_auslan_aspect` | Michael Gray (thesis Dec `2012`, dep `2022`) | Macquarie (`Trevor Johnston`) | `469` pp. / `27,828,605` B | Auslan `AVM` modeled as gestural modification via *metaphoric double mapping* from depicting verbs (pp. 5, 437–438). |
| `breau_2020_bengkala_kata_kolok` | Jessica Breau (thesis `2020`) | Sapienza Rome / U Ottawa (`L. Negura; G. Leone; S. Seidmann`) | `130` pp. / `3,893,262` B | `6` months fieldwork (`2017–2019`) + `30` one-on-one interviews in Bengkala, Bali (`Kata Kolok`, pp. 57–58). |
| `lackner_2013_graz_ogs_nmf` | Andrea Lackner (thesis `2013`) | Univ. of Graz (`B. Hurch; R. B. Wilbur`) | `415` pp. / `10,947,760` B | `13` fluent ÖGS signers, Deaf annotators (p. 7); head/torso code negation (mostly co-occurring p. 79; non-manual-only p. 81), conditionals, space, modality (pp. 223, 307, 353). |
| `ten_holt_2010_tudelft_slr` | Gineke Anna Ten Holt (defense `23 June 2010`) | TU Delft (`M.J.T. Reinders; H. de Ridder`) | `208` pp. / `6,964,938` B | Ch. 2: `27` SLN users (`18` deaf, `9` hearing), `P+/S/S+` vs `P/R` (pp. 32–35). Ch. 3: `80` stimuli, `42%` unmodified error, Groups I–III (`*` path `3/5`, `4/9`, `3/5`, pp. 58–65). |
| `bull_2023_saclay_sign_subtitles` | Hannah Bull (defense `27 Feb 2023`) | Univ. Paris-Saclay (`M. Gouiffès; A. Braffort`) | `173` pp. / `41,105,672` B | Verified sign PhD matched by gaze query (gaze generic pp. 4,10,16,21, no eye-tracking study); `BOBSL` (`1,962` ep., `36` test videos, pp. 57,89) + `MEDIAPI-RGB` (`86` h LSF, p. 134); `BSL-1K_aligned` Table 5.9 p. 94 (`4` ep. pp. 87–88) `+0.56 pp`. |

## 2. Exact Proof 1 — Hodge (`2013`) Table 5.1 & Residual Non-Embedded Disagreement (`NG-REC-82`)

From frozen PDF pp. 138–139 (printed pp. 121–122), all `8` Round-1 CLU strata sum cleanly to `112` agree + `34` disagree = `146` checked (`~16%` of corpus, `70` hours):

| CLU Cluster (Table 5.1, pp. 138–139) | Agree | Disagree | Total `n` | Disagreement Rate `r` |
|---|---:|---:|---:|---:|
| `Single Certain` (`12%` checked) | `71` | `17` | `88` | `19.32%` |
| `Single Uncertain` | `4` | `0` | `4` | `0.00%` |
| `Embed Certain` | `13` | `8` | `21` | `38.10%` |
| `Embed Uncertain` | `4` | `1` | `5` | `20.00%` |
| `Depend Certain` | `12` | `4` | `16` | `25.00%` |
| `Depend Uncertain` | `4` | `1` | `5` | `20.00%` |
| `DependEmbed Certain` | `3` | `2` | `5` | `40.00%` |
| `DependEmbed Uncertain` (`100%` checked) | `1` | `1` | `2` | `50.00%` |
| **Total Round 1** | **`112`** | **`34`** | **`146`** | **`23.29%` (`23.2877%`)** |

- **Exact residual audit:** Note that `DependEmbed Certain` (`40.00%`) exceeds `Embed Certain` (`38.10%`). Removing `Embed Certain` (`8/21`) and `DependEmbed Uncertain` (`1/2`) leaves `25/123 = 20.3252%` (still retaining `Embed Uncertain 1/5` and `DependEmbed Certain 2/5`), and removing **all four** `Embed`-containing strata still leaves **`22/113 = 19.4690%`**, `+4.47 pp` above Hodge's `15%` threshold (p. 140). Roughly `50%` of Round-1 disagreements occurred on CLU boundary delineation and `50%` on internal analysis (p. 138).
- **Exact terminal Ville wealth against `p_0 = 0.15` (under token-level conditional null):**
  - `lambda = 0.5`: `1.425^34 * 0.925^112 = 27.389207 > 20` (`log10 = 1.437579`).
  - `lambda = 0.6`: `1.510^34 * 0.910^112 = 31.466769 > 20` (`log10 = 1.497852`).
  - `lambda = 1.0`: `1.850^34 * 0.850^112 = 15.092405 < 20` (`log10 = 1.178758`; terminal wealth only — first `5` disagreements hit `1.85^5 = 21.669987 > 20` while agreements-first caps at `15.092405`).

## 3. Exact Proof 2 — Bull (`2023`) Table 5.9 (`BSL-1K_aligned`, `4` Test Episodes) Unseen-Signer + Unseen-Genre Collapse (`NG-REC-83`)

From frozen PDF p. 94 (`BSL-1K_aligned` `4` test episodes per Tables 5.1–5.2 pp. 87–88, distinct from `BOBSL`'s `36` test videos p. 89; `S+ audio` baseline vs `SAT` = **Subtitle Aligner Transformer**, pp. 83, 90):

| Test Episode `(Signer, Genre)` | `S+ audio` `frame-acc` | `SAT` `frame-acc` | `S+ audio` `F1@0.50` | `SAT` `F1@0.50` | Exact `F1@0.50` Delta |
|---|---:|---:|---:|---:|---:|
| `seen, seen` | `45.48` | `60.23` | `31.84` | `49.00` | **`+17.16 pp`** |
| `seen, unseen` | `64.31` | `72.56` | `34.19` | `52.47` | **`+18.28 pp`** |
| `unseen, seen` | `56.30` | `63.68` | `44.95` | `52.82` | **`+7.87 pp`** |
| `unseen, unseen` | `71.84` | `74.93` | `33.76` | `34.32` | **`+0.56 pp`** |

- **Confound note:** Because Table 5.9 breaks down `4` individual `BSL-1K_aligned` test episodes (`1` episode per cell), unseen-signer+genre generalization must be separated from single-episode variance in `U4`.

## 4. Exact Proof 3 — Ten Holt (`2010`) Temporal Stroke vs Spatial Occlusion Split (`NG-REC-81`)

- **Ch. 2 (PDF pp. 32–35):** `27` experienced SLN users (`18` deaf, `9` hearing; ages `19–67`, mean `31`, SD `11`; `52` full-sign controls; `1,262` measurements per segment). Post-hoc splits `P, R` (`information-poor`) from `P+, S, S+` (`information-rich`, narrow high-recognition distributions).
- **Ch. 3 (PDF pp. 58–65):** `20` signs × `4` manipulations = `80` stimuli (Cond 1 blob, Cond 2 orientation ellipse, Cond 3 10-Fourier handshape silhouette, Cond 4 unmodified; `19` signs in repeated-measures ANOVA, Table 3.3 p. 65). Unmodified error fraction was `0.42` (`30%` alternate meanings, `12%` unrecognized) partly due to missing non-manual cues distinguishing minimal pairs like `minute`/`second` (p. 61). Crucially, Table 3.3's path-movement stars (`*`) appear in **`3/5` Group I signs, `4/9` Group II signs, and `3/5` Group III signs**: Groups I & II stay near zero in Cond 1 & Cond 2 despite containing path-movement signs, while Group III (best-recognized signs) spans low-to-high in Cond 1 & Cond 2—proving path movement alone does NOT suffice and **both** `M` (static handshape/orientation) and `TM` (dynamic stroke/path) are strictly required.

## 5. Exact Proof 4 — `BRINE-002` & Empirical Gaze Void (`NG-REC-84`)

- **Breau (`2020`, pp. 57–58):** `6` months fieldwork (`2017–2019`) + `30` one-on-one interviews in Bengkala, Bali (`Kata Kolok`) demonstrate community social representations that reject Western medical/deficit binaries—anchoring `BRINE-002` Floor-vs-Roof separation.
- **Global `B3F` Gaze Reconciliation:** While the lossy historical `matched_bridges` field preserved only `1/303` (`Bull`), uniting both raw batches (`census_v2_records + census_add2_records`) recovers **`28/303` dual-bridge records (`27` `B2 ∩ B3F` + `#240` Truong `B3C ∩ B3E`)**, reconciling `B3F` to **`30` historical records (`15` `G0` labels, `13` landing, `1` `NET_ERROR`, `1` deferred) -> `29` (`14` `G0`)** after quarantining misresolved `#303`. Notably, Bull (`2023` pp. 4, 10, 16, 21) mentions gaze only as generic sign-language modality (not an empirical eye-tracking study), `0` dance eye-tracking PhDs appear, `Yarbus (1967) = 0/19`, and `Muir & Richardson (2005) = 1/19` (`Ten Holt` p. 194).

## What We Cannot Say

- `certifies_zero_unknowns: false`. All proofs pin frozen PDF records and arithmetic; multi-episode sign-gaze silicon tests await `U1-U5`.
