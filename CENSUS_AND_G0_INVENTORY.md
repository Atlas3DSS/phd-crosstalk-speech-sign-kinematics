# Track C Global Open-PhD Census, Quarantine Ledger, G0 Freeze & Silicon Inventory

**Hub:** [README.md](README.md) · **Machine-Readable:** [CENSUS_AND_G0_INVENTORY.json](CENSUS_AND_G0_INVENTORY.json) · **M97 Matrix:** [M97_ANCESTOR_DERIVATIONS.md](M97_ANCESTOR_DERIVATIONS.md)

## Attention-Window Summary (134 words)

This inventory reports our empirical global sweep across all nine Track C bridges (B1 through B3G) via six open scholarly APIs under standard HTTP with zero WAF bypasses. Raw retrieval fetched 1,293 records across two batches (1,205 batch-sum; 1,159 distinct lowercase strip-nonword titles: 1,110 single, 47 dual, 2 triple = 49 multi-bridge), yielding 292 retained raw titles plus 11 curated seeds (#293-303) = 303 historical probe records. Reconciling both raw batches recovers 28/303 exactly dual-bridge records (27 B2-cap-B3F plus #240 Truong B3C-cap-B3E, replacing the lossy 1/303 single-pass tag on Bull #122), while quarantining 28 non-PhD/duplicate/cover/misresolved records leaves <=275 unverified candidates (109 historical G0 labels, 38 generic degree_hints). Separately, #10 Almurashi (2022) verifies an indexed VISC PhD alongside 19 frozen PhDs (5,910 pages) and W10-12/W10-12B silicon.

## 1. Global Open-PhD Sweep, Raw-Batch Union Reconciliation & `28`-Record Quarantine (`0` WAF Bypasses)

- **APIs succeeded:** `OpenAIRE Graph v2`, `CORE v3` (rate-limited after `B1`), `HAL / TEL`, `theses.fr`, `DataCite`, `Figshare v2` + `11` curated open-repository seeds (`#293–303`, including `#293` Morrison and `#294` Stanley).
- **Rate-limit disclosures:** `OpenAlex` and `Semantic Scholar` returned `HTTP 429`; `4/9` `arXiv` companion queries timed out/`429`. Zero WAF bypasses (`waf_bypass_attempts = 0`).
- **Raw Retrieval & Pipeline Reconciliation:** `764` Batch-1 records (`676` normalized titles) + `529` Batch-2 records = **`1,293` total raw records** (`1,205` batch-sum; **`1,159`** distinct lowercase strip-nonword titles: `1,110` single-bridge + `47` exactly dual + `2` triple [Figshare `35458222`, `35362792`, each `B1+B2+B3D`] = **`49/1,159` multi-bridge `>= 2`**; `68` raw normalized `B3D` titles, `0` retained). Filtering retains **`292` raw titles + `11` curated seeds (`#293–303`) = `303` historical probe records**.
- **Historical Automated Probe Totals (`303` records, preserved intact):** `130` historical `G0_VERIFIED_OPEN_PDF` labels | `89` `OPEN_LANDING_NO_DIRECT_PDF` | `57` `DEFERRED_BOT_GATE` | `14` `NET_ERROR` | `10` `HTTP_ERROR` | `3` `NO_URL`. Note: `13` historical `G0` records (`#17–22, 185, 194, 217, 244, 245, 268, 292`; `6` unquarantined: `#17, 20, 217, 245, 268, 292`) retain `probe_detail = OPEN_LANDING` because Figshare v2 API follow-up resolved `files[0].download_url` without overwriting `probe_detail`; aggregate `G0` totals therefore denote **historical `G0` labels** rather than exclusively direct raw-probe `%PDF-` signatures.
- **Post-Quarantine Remainder (`28` excluded -> `<= 275` unverified thesis-tagged candidates):** `109` historical `G0` labels | `88` open landing | `53` `DEFERRED_BOT_GATE` | `12` `NET_ERROR` | `10` `HTTP_ERROR` | `3` `NO_URL`. **Explicit degree-hint caveat:** **`38/275`** (`56/293 -> 38/275` under the same `doctor|ph.?d` rule after all `18` Round-2 generic exclusions, with `#207` `Ph.D. Thesis` doctoral-hinted) still have generic `degree_hint` strings, so the `<= 275` remainder is strictly labeled **unverified thesis-tagged candidates**, NEVER `"confirmed doctorates"`.
- **Reconciled Cross-Bridge Union (`28/303` exact dual vs lossy `1/303`):** The historical `matched_bridges` field in `track_c_final_clean_census.json` preserved only `1/303` (**Bull `#122` `tel-04055873`**; note `#52` is Ochiuto `2022` `dedup_wf_002::e61fc83c971aededd651126712f4d51e`, historical `B2` only) because Batch 2 did not union bridge tags onto Batch 1 keys. Uniting BOTH raw batches keyed by lowercase strip-nonword title recovers **`28/303` reconciled exact dual-bridge records** (`0` quarantined; `15` `G0`, `12` open landing, `1` `NET_ERROR`; `23` same-source-ID + `5` same title/author/year `#121, 126, 128, 129, 131`):
  - **`27` `B2 ∩ B3F`:** `#52, 55, 57, 119, 121, 122, 124, 126, 127, 128, 129, 131, 133, 134, 136, 146, 154, 155, 156, 158, 167..173` (both `#52` Ochiuto and `#122` Bull belong in these `27` rows, reconciling `B3F` to `30` historical -> **`29`** post-`#303`, `14` `G0`). Note: Bull (`2023` pp. 4, 10, 16, 21) discusses gaze generically as sign modality, NOT an eye-tracking study.
  - **`1` `B3C ∩ B3E`:** `#240` Arthur Truong (`tel-01382722`, same HAL ID, computational Laban LMA), reconciling `B3E` to `28` historical (`4` `G0`) -> **`25`** post-quarantine (`3` `G0`, after excluding `#267` Scheelar `MA`, `#270` Lo Iacono dup, `#272` Kelly `MA`).
- **Verified `B1` VISC PhDs vs Dedicated Silent-Center Void (`NG-REC-80`):** Census `#10` (**Wael Abdulrahman O Almurashi**, PhD cover Aug `2022`, Newcastle Univ., `264` pp., `10,666,242` B, `SHA256 = 9967575537070ca4a803e3a8a42f87d872853a2cb9771675cbd6bd3a2282a6f2`, `https://ndownloader.figshare.com/files/70288518`, Figshare `34685208`) explicitly studies VISC (`pp. 2, 21` citing Nearey & Assmann `1986`), alongside curated seed `#293` **Geoffrey Stewart Morrison** (`2006`, UAlberta, `285` pp., pp. 3–5 Nearey supervisor & Canadian English vowel-specific VISC). Separating VISC from Strange (`1989`) Silent-Center perception confirms **`>= 1` indexed `%PDF-` VISC PhD (`#10`)** yet **`0` indexed `%PDF-` PhDs dedicated specifically to Silent-Center perception**.

| Bridge (Reconciled Raw-Batch Union) | Historical Union | Post-Quarantine (`<= 275`) | Post-Q `G0` Labels | Post-Q Open Landing | Post-Q `DEFERRED_BOT_GATE` | Post-Q HTTP / Net / No-URL |
|---|---:|---:|---:|---:|---:|---:|
| `B1_SPEECH_VISC_ARTICULATORY` | `29` | `25` | `10` | `6` | `9` | `0` |
| `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `185` | `172` | `77` | `55` | `23` | `17` |
| `B3A_VIDEO_MANIFOLD_TM_KINEMATICS` | `7` | `7` | `4` | `1` | `1` | `1` |
| `B3B_HIEROGLYPHICS_QUADRAT_DETERMINATIVES` | `18` | `15` | `5` | `8` | `2` | `0` |
| `B3C_DANCE_LABANOTATION_KINESTHETICS` | `18` | `14` | `3` | `4` | `4` | `3` |
| `B3D_EARLY_FILM_CHOREOMETRICS_HORIZON` | `0` | `0` | `0` | `0` | `0` | `0` |
| `B3E_EXPRESSIVE_DANCE_CONTRASTIVE_STRATA` | `28` | `25` | `3` | `12` | `9` | `1` |
| `B3F_GAZE_EYETRACKING_SIGN_DANCE` | `30` | `29` | `14` | `13` | `1` | `1` |
| `B3G_PHOROPTER_2AFC_STAIRCASE_DIFFEOMORPHIC` | `16` | `16` | `8` | `1` | `4` | `3` |

*(Per-bridge post-quarantine totals sum to `275 + 28 = 303` because all `28` dual-bridge records sit outside the `28` quarantined rows; exact lossy historical counts are preserved in `historical_lossy_per_bridge_counts` inside [CENSUS_AND_G0_INVENTORY.json](CENSUS_AND_G0_INVENTORY.json).)*

### Quarantined Post-Inspection Records (`28` Excluded From Candidate Pool)

| 1-Based Index | Bridge | Historical Probe Status | Quarantine Reason (Title-Page / Metadata Audit) |
|---|---|---|---|
| `#18` | `B1_SPEECH_VISC_ARTICULATORY` | `G0_VERIFIED_OPEN_PDF` | Macquarie MRes (Walker, Figshare 19433621), not PhD |
| `#19` | `B1_SPEECH_VISC_ARTICULATORY` | `G0_VERIFIED_OPEN_PDF` | Macquarie MRes (Ratko, Figshare 19436645; distinct from frozen PhD #23 Figshare 24167490), not PhD |
| `#21` | `B1_SPEECH_VISC_ARTICULATORY` | `G0_VERIFIED_OPEN_PDF` | Macquarie MRes (Liu, Figshare 19439945), not PhD |
| `#22` | `B1_SPEECH_VISC_ARTICULATORY` | `G0_VERIFIED_OPEN_PDF` | Macquarie MRes (Szalay, Figshare 19444064), not PhD |
| `#41` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | 2-page open cover PDF only (Schuit 2014 UvA DARE), not full dissertation |
| `#185` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | MAppSci thesis (Lake, Figshare file 72704947 p. 1), not PhD |
| `#186` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `OPEN_LANDING_NO_DIRECT_PDF` | La Trobe Masters thesis (Lightfoot, Figshare 32294229), not PhD |
| `#191` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | Macquarie MRes (Treloar, Figshare 19444406), not PhD |
| `#192` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | Macquarie MRes (Ashleigh Jones, thesis March 2023 / dep 2024), not PhD |
| `#194` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | MAppLing thesis (Mindum, Figshare file 60890155 p. 1), not PhD |
| `#200` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | MASc thesis (Kudrinko, queensu.scholaris.ca/handle/1974/28633), not PhD |
| `#202` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | MSc thesis (Hunter, ualberta.scholaris.ca/handle/123456789/87280), not PhD |
| `#203` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `DEFERRED_BOT_GATE` | MastersThesis (Ingimundarson, 10.5167/uzh-436015), not PhD |
| `#204` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `NET_ERROR` | MSc thesis in census abstract (Tubaiz, 10.82366/518), not PhD |
| `#205` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `NET_ERROR` | MSc thesis in census abstract (Hassan, 10.82366/449), not PhD |
| `#206` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | Masters thesis (Ye, Figshare 33092588), not PhD |
| `#208` | `B2_SIGN_PHONOLOGY_AUSLAN_5PARAM` | `G0_VERIFIED_OPEN_PDF` | MSc project report (Zulfiqar, Figshare file 71024139 p. 1), not PhD |
| `#230` | `B3B_HIEROGLYPHICS_QUADRAT_DETERMINATIVES` | `G0_VERIFIED_OPEN_PDF` | Macquarie MRes (Bree Kelly, submitted 23 March 2021 / dep 2022), not PhD |
| `#231` | `B3B_HIEROGLYPHICS_QUADRAT_DETERMINATIVES` | `G0_VERIFIED_OPEN_PDF` | Master of Arts thesis (Andrew Knudsen 2023, 10.17615/pvyv-1774), not PhD |
| `#242` | `B3C_DANCE_LABANOTATION_KINESTHETICS` | `G0_VERIFIED_OPEN_PDF` | MA thesis (Brown, ualberta.scholaris.ca/handle/123456789/87038), not PhD |
| `#244` | `B3C_DANCE_LABANOTATION_KINESTHETICS` | `G0_VERIFIED_OPEN_PDF` | Master of Science thesis (Clover Chau 2025, CMU), not PhD |
| `#246` | `B3C_DANCE_LABANOTATION_KINESTHETICS` | `DEFERRED_BOT_GATE` | MFA thesis (Boyette, scholarscompass.vcu.edu/etd/2776/), not PhD |
| `#267` | `B3E_EXPRESSIVE_DANCE_CONTRASTIVE_STRATA` | `G0_VERIFIED_OPEN_PDF` | MA thesis (Scheelar, ualberta.scholaris.ca/handle/123456789/82300), not PhD |
| `#270` | `B3E_EXPRESSIVE_DANCE_CONTRASTIVE_STRATA` | `DEFERRED_BOT_GATE` | Duplicate of record #268 (Valeria Lo Iacono under surname spelling variants lacono/Iacono) |
| `#272` | `B3E_EXPRESSIVE_DANCE_CONTRASTIVE_STRATA` | `DEFERRED_BOT_GATE` | MA thesis (Kelly, ir.canterbury.ac.nz/items/6378a248-28ee-46ad-8200-efc0684265aa), not PhD |
| `#300` | `B3B_HIEROGLYPHICS_QUADRAT_DETERMINATIVES` | `G0_VERIFIED_OPEN_PDF` | Misresolved curated seed URL (Lincke handle resolved to unrelated 'Utilitarismus als Methode der Ethik') |
| `#302` | `B3C_DANCE_LABANOTATION_KINESTHETICS` | `G0_VERIFIED_OPEN_PDF` | Misresolved curated seed URL (Samadani handle resolved to unrelated Shahini cell-lysis thesis) |
| `#303` | `B3F_GAZE_EYETRACKING_SIGN_DANCE` | `G0_VERIFIED_OPEN_PDF` | Misresolved curated seed URL (Cheloha handle resolved to unrelated Jeffries astronomical-noise thesis) |

- **Confirmed Query-Tagged Empirical Voids (`0` Retained Records):** dedicated Strange (`1989`) Silent-Center live-`%PDF-` PhDs (`B1`, distinct from `>= 1` indexed VISC PhD `#10` Almurashi + `#293` Morrison), Eshkol-Wachman/Benesh PhDs (`B3C`), `B3D`-query Early-Film/Choreometrics records (`68` raw normalized `B3D` titles, `0` retained; distinct from outside works like Sykes `2023` p. 19), computational contrastive explicit-vs-implicit dance kinematics PhDs (`B3E`; `#240` Truong is computational Laban LMA), and dance eye-tracking PhDs (`B3F`).

## 2. Stage-0 Frozen Primary Doctoral Corpus (`19` Verified PhDs, `5,910` Pages)

Zero third-party PDFs are redistributed; exact canonical cover-page titles, defense vs title/signature dates, supervisors, SHA-256 hashes, byte sizes, and public URLs live in [CENSUS_AND_G0_INVENTORY.json](CENSUS_AND_G0_INVENTORY.json).

| Unit | Slug | Author | Date (`date_basis`) | Institution | Pages | Bytes | SHA-256 Prefix |
|---|---|---|---|---|---:|---:|---|
| `SSK-001` | `ratko_2023_macquarie_auseng` | Louise Ratko | `June 2021` (`thesis_title_or_submission_date`) | Macquarie University | `284` | `24,101,924` | `4b774e0808b52f25...` |
| `SSK-001` | `hind_2017_edinburgh_artphon` | Kevin Hind | `1997` (`thesis_title_or_submission_date`) | University of Edinburgh | `366` | `55,948,284` | `b0c77ca10bacf3df...` |
| `SSK-001` | `oasa_1993_anu_vowel_norm` | Hiroaki Oasa | `April 1993` (`thesis_title_or_submission_date`) | Australian National University | `275` | `23,984,273` | `ea02486e1fe25576...` |
| `SSK-001` | `soskuthy_2014_edinburgh_sound_change` | Márton Sóskuthy | `March 2013` (`thesis_title_or_submission_date`) | University of Edinburgh | `277` | `3,158,091` | `eeb2760e448cae87...` |
| `SSK-002` | `hodge_2014_macquarie_auslan` | Gabrielle Hodge | `October 2013` (`thesis_title_or_submission_date`) | Macquarie University | `260` | `5,256,930` | `70fd5bdb9859433c...` |
| `SSK-002` | `gray_2013_macquarie_auslan_aspect` | Michael Gray | `December 2012` (`thesis_title_or_submission_date`) | Macquarie University | `469` | `32,980,332` | `e68b3c6a70c43054...` |
| `SSK-002` | `breau_2020_bengkala_kata_kolok` | Jessica Breau | `2020` (`thesis_title_or_submission_date`) | Sapienza University of Rome / University of Ottawa | `130` | `1,154,453` | `d941ffe3e48b88db...` |
| `SSK-002` | `lackner_2013_graz_ogs_nmf` | Andrea Lackner | `2013` (`thesis_title_or_submission_date`) | University of Graz | `415` | `4,864,608` | `42f5244720454635...` |
| `SSK-002` | `ten_holt_2010_tudelft_slr` | Gineke Anna Ten Holt | `23 June 2010` (`formal_defense_date`) | Delft University of Technology (TU Delft) | `208` | `29,078,370` | `d3da5942faf1464a...` |
| `SSK-002` | `bull_2023_saclay_sign_subtitles` | Hannah Bull | `27 February 2023` (`formal_defense_date`) | Université Paris-Saclay | `173` | `53,588,033` | `1abfd84182eed103...` |
| `SSK-003` | `slama_2014_lille_geometric_motion` | Rim Slama | `6 October 2014` (`formal_defense_date`) | Université Lille 1 | `209` | `19,667,459` | `7fc93f7e2521fb5b...` |
| `SSK-003` | `akremi_2025_saclay_manifold_gesture` | Mohamed Sanim Akremi | `11 April 2025` (`formal_defense_date`) | Université Paris-Saclay | `148` | `10,119,244` | `b983ece666a4f695...` |
| `SSK-003` | `fournier_2023_nimes_hieroglyph_quadrat` | Pierre Fournier | `30 November 2023` (`formal_defense_date`) | Université de Nîmes | `706` | `253,002,080` | `25df561f9019d305...` |
| `SSK-003` | `latrobe_2023_mayan_orthography` | Sven Gronemeyer | `10 October 2014` (`statement_of_authorship_signature_p3`) | La Trobe University | `738` | `10,453,237` | `db188ad847b832cd...` |
| `SSK-004` | `truong_2016_imt_expressive_gesture` | Arthur Truong | `21 September 2016` (`formal_defense_date`) | Télécom SudParis / UPMC | `211` | `9,872,556` | `01dece27fbc5a552...` |
| `SSK-004` | `lo_iacono_2022_cardiffmet_bellydance` | Valeria Lo Iacono | `April 2019` (`thesis_title_or_submission_date`) | Cardiff Metropolitan University | `431` | `5,014,248` | `a0e156efd2907a65...` |
| `SSK-004` | `chen_2022_uchicago_ranking` | Pinhan Chen | `March 2022` (`thesis_title_or_submission_date`) | University of Chicago | `270` | `3,061,215` | `132e075f96b3ca64...` |
| `SSK-004` | `karle_2024_lille_dynamic_ranking` | Eglantine Karlé | `16 May 2024` (`formal_defense_date`) | Université de Lille / INRIA | `123` | `2,378,727` | `1852bd9a74c575b6...` |
| `SSK-004` | `francois_2023_pariscite_lddmm` | Anton François | `23 May 2023` (`formal_defense_date`) | Université Paris Cité | `217` | `133,816,414` | `b3549c398fbfa2ff...` |

## 3. Bound Live Silicon Cross-Audit (`W10-12` & `W10-12B`, Zero Private Clinical/Auslan Contact)

| Artifact | File | GPU & Runtime | `toggle_off_diff` (`scope`) | Exact SHA-256 |
|---|---|---|---|---|
| **`W10-12`** | `w10_12_diphthong_visc_falsifier.json` (`31,912` B) | `NVIDIA GeForce RTX 3090`, `29.37 s` | `0.0` (`all_3_encoders`) | `c60117970ab7a8478d3b4dc8dc8ea70f58d0f7542988c49e4e411c4122c2e4e4` |
| **`W10-12B`** | `w10_12b_real_human_4enc_visc.json` (`29,261` B) | `NVIDIA GeForce RTX 3090`, `47.90 s` | `0.0` (`part_a_wavlm_klatt_600_only`; no per-real-encoder toggle/age in JSON) | `bf9b260d01c5aa3b08bba7bd0a4b614ea7f03eb255f37b79342a40517806635a` |

## 4. Monotonic Nogood Ledger Extension (`NG-REC-01..76` -> `NG-REC-77..92`)

| ID | Unit | Nogood Title | Verified Mechanism |
|---|---|---|---|
| `NG-REC-77` | `SSK-001` | **Static DCT-0 Time-Reversal Blindness vs Surviving DCT-1 Tangent Fiber** | Time-order-invariant mean pooling yields exact I(Y; M)=0 on balanced mirror-twin glides (W10-12 raw_logmel_80 t3 0.5417 vs 1.0000 diff; contextual Atlas L2-L12 hits 1.0), while W10-12B ker(W_DCT0) moves DCT-0 near nominal 1/3 chance (0.2552-0.3975 all layers; 0.2762-0.3556 selected; no equivalence test in JSON) yet preserves DCT-1 across 4/4 LibriTTS-R encoders (0.6025-0.7280 all layers; 0.6611-0.7280 peaks). |
| `NG-REC-78` | `SSK-001` | **Whisper Deep-Layer Klatt Static-Center Flip vs Real-Human Restoration** | On 600 Klatt glides, Whisper-small.en uniquely flips to static-center dominance at L4..L12 (L6 0.6250 vs 0.9062) while WavLM-Base+ holds L02..L12 (L06 +55.20 pp) and Atlas-Ears-45M holds L0..L10; real-human LibriTTS-R restores Silent-Center > Static-Center across 4/4 encoders. |
| `NG-REC-79` | `SSK-001` | **Symmetric Articulatory Stiffness, Non-Uniform Screening & Atlas-Ears Limits** | Ratko (2021, 9 AusE speakers EMA; Table 5.8 TD-TB duration r=0.90/0.87, displacement r=0.72/0.80) shows fast-rate stiffness preserves displacement contrast (subject to temporal-compression confound) and Oasa (1993, 594 AusE vowels) proves uniform scaling fails while 1/3 screening drops 21.04%; symmetrically, Atlas-Ears decays at L12 (-0.0042) and trails Whisper on gay_undershoot across both heads (phase_space_M_plus_TM 0.4167-0.6667 vs 0.7500-0.9167; mean_only_base_M 0.4583-0.7083 vs 0.7917-0.9583) and WavLM on LibriTTS-R. |
| `NG-REC-80` | `SSK-001` | **Global Open-PhD VISC Coverage vs Silent-Center Void** | Six-API query-tagged sweep (303 historical probe records -> <=275 unverified candidates after 28 quarantines) verifies >=1 indexed %PDF- VISC PhD (#10 Almurashi Aug 2022 Newcastle, 264 pp., plus author-hosted Morrison 2006) yet 0 indexed %PDF- PhDs dedicated specifically to Strange (1989) Silent-Center perception. |
| `NG-REC-81` | `SSK-002` | **Non-Manual Coupling & Spatial Handshape Necessity in Sign** | Lackner (2013, 13 fluent OGS signers) shows head/torso code negation (mostly co-occurring with manual negators p.79, non-manual-only p.81; constructed balanced minimal-pair witness I(Y; Manual)=0), conditionals, space, and modality; symmetrically, Ten Holt (2010 Ch.3 Table 3.3) shows Groups I-II fail without static handshape despite 3/5 and 4/9 containing path movement (*), with 42% unmodified isolated-sign error—M, TM, and E are all required. |
| `NG-REC-82` | `SSK-002` | **Auslan Composite Boundary Instability & Gestural Double Mapping** | Hodge (2013 Table 5.1, 20 Auslan retellings) logs 34/146 (23.29%) Round-1 CLU disagreement vs 15% threshold (22/113 = 19.47% after removing all four Embed-containing strata; ~50% boundary delineation; Ville terminal M_146 = 27.3892 > 20 at lam=0.5 vs 15.0924 at lam=1.0, order-dependent since 5 early hits reach 1.85^5 = 21.67), and Gray (2012) models AVM via gestural metaphoric double mapping. |
| `NG-REC-83` | `SSK-002` | **Broadcast Unseen-Signer + Unseen-Genre Collapse & Zero Atlas Sign Silicon** | Bull (2023 BSL-1K_aligned Table 5.9, 4 test episodes pp.87-88, SAT = Subtitle Aligner Transformer; verified sign PhD matched by B3F gaze query, gaze generic pp.4,10,16,21) shows F1@0.50 gain over S+ audio collapses from +17.16/+18.28 pp (seen signers) to +0.56 pp (34.32 vs 33.76) on unseen signer + unseen genre (1 episode/cell confound); Atlas holds zero live sign-video silicon. |
| `NG-REC-84` | `SSK-002` | **BRINE-002 Community Roof Sovereignty & Reconciled B3F Gaze Corpus** | Breau (2020, 30 Bengkala Kata Kolok interviews) refutes Western disability-vs-difference Roofs, binding telemetry strictly to public Floor observables; raw-batch union recovers 28/303 dual-bridge records (27 B2-cap-B3F; B3F=30->29 post-#303, 0 dance eye-tracking; Yarbus = 0/19, Muir & Richardson = 1/19). |
| `NG-REC-85` | `SSK-003` | **SO(2)/SO(3) Euclidean-Mean Singularity vs Oriented Grassmann/Hyperbolic Lift** | Antipodal SO(2) rotations (I, -I) average to 0 (det=0) and SO(3) (I_3, diag(-1,-1,1)) averages to rank-1 diag(0,0,1); Slama (2014 p.144) lifts skeletons to the oriented Grassmannian SO(n)/(SO(d)xSO(n-d)) (vs ordinary O(n)/(O(d)xO(n-d))), and Akremi (2025 Table 5.2 table arithmetic) shows hyperbolic TS-HAGG-Net beats Euclidean ST-Euc-Net by +8.42 pp on UAV-Human (53.73% vs 45.31%) and +6.30 pp on DHG-14 (96.42% vs 90.12%). |
| `NG-REC-86` | `SSK-003` | **Matched-Protocol Manifold Ceilings & Atlas Curvature Tears** | Slama's MSR-Action 3D Psi angle (86.21% Table 6.2, 5 train/5 test actors) trails HON4D+Ddisc (88.89%, -2.68 pp; 93.75% clip NN unmatched); Akremi drops to 0.631 on InHard (Table 3.11; OAD acc +0.033 vs VGG16+L1, F1 +0.120 vs MM-MT-RNN) and inherits OpenPose noise; Atlas holds zero live video/script silicon and logs Wall 2 and Wall 5 tears. |
| `NG-REC-87` | `SSK-003` | **Catalan Maximum Conditional Entropy Under Unbracketed 1D Quadrat Flattening** | Fournier (2023, 706 pp., ~7,000 Egyptian hieroglyphs incl. graphic variants p.47, ANRT-VEgA typographic critique p.578) motivates preserving 2D cadrat layout; independently, unbracketed 1D flattening admits C_{k-1} binary trees (log-cardinality / max conditional entropy 2.321928 bits at k=4, 3.807355 at k=5; deterministic grammar = 0). |
| `NG-REC-88` | `SSK-003` | **Sparse Epigraphic Non-Identifiability & Zero B3A-B3B Citation Bridge** | Gronemeyer (2014, 738 pp., spelling groups pp.72-79) shows Classic Mayan -Vy 2INCH fails statistical testing at n=9 (p.286) with underdetermined phonemics (p.520); 0/4 SSK-003 PhDs cross-cite between B3A and B3B or cite Cartan/Stokoe, keeping structural-twin transfer an untested Stage-0 hypothesis. |
| `NG-REC-89` | `SSK-004` | **15 fps Nyquist Aliasing & Probable Static Key-Pose Redundancy** | Truong (2016, 100 raw Laban matches) flags 15 fps (7.5 Hz Nyquist) capture outside MSRC-12 (~30 fps, pp.119,127, corpus-confounded), notes probable cross-category key-pose similarity motivating centroid fusion (p.154), and reports ORCHESTRE-3D emotion F1 59.1%-79.1% (p.146; 1-F1 != error rate). |
| `NG-REC-90` | `SSK-004` | **Diffeomorphic Deformation-Orbit Obstruction Bounding Bi-Lipschitz ViT=DiT** | Francois (2023 p.150, Dupuis-Grenander-Miller LDDMM) documents a glioblastoma toy deformation-orbit mismatch requiring Constrained Metamorphosis; independently, beta_0 invariance blocks exact homeomorphic splits (while thin bridges permit small L2 error and det=1 alone permits diag(t,1/t) anisotropy without bi-Lipschitz singular-value controls), bounding ViT=DiT alongside Atlas Wall 2/5 and SA3 (7/12). |
| `NG-REC-91` | `SSK-004` | **1-Bit Phoropter Finite-Error Fano Bound, BTL Regularity Break & Control Tax** | Chen (2022 p.22 Eq.2.12, np/(log n)->inf, kappa=O(1), k≍n, SNR->inf) gives w.h.p. BTL MLE upper bound exp(-(1-o(1))SNR/8), Thm 2.4.3 (pp.27-28, k->inf, Eq.2.19) shows spectral can be suboptimal in general (two-level kappa=Delta ties permitted pp.33-34), and p.23 gives sufficient top-5 SNR>(1+eps)2log n; Karle (2024 pp.22,77,120) cites Yuxin Chen [9] & Pinhan Chen [8] and motivates nonparametric SST (Shah et al. 2016 s2.2); uniform-prior BSC(0.85) idealized 4/C=10.252212 and finite-error Fano Pe=0.05 is >=9.017483 clicks (fixed n>=10) alongside Study 1339 82.4% probe tax. |
| `NG-REC-92` | `SSK-004` | **Query-Scoped B3D Early-Film & Contrastive Computational B3E Dance Voids Under BRINE-002** | Lo Iacono (2019 pp.349-350) notes possible venue effects on raqs sharqi travelling steps and practitioner interview reports of embodied feel; 6-API sweep retains 0 B3D-query records (68 raw normalized, 0 retained) and 0 computational contrastive explicit-vs-implicit B3E PhDs (reconciled 28->25 post-quarantine incl. #240 Truong Laban LMA; 0/19 Eshkol-Wachman/Benesh/Lomax/Phoropter lexical proxies). |

## What We Cannot Say

- `certifies_zero_unknowns: false`. Open-index counts reflect public standard-HTTP API coverage on `2026-12-22`; `<= 275` remaining candidates beyond our `19` frozen PhDs (plus audited `#10` Almurashi & Morrison) have not each undergone full cover-page degree verification; Stage-0 gates `U1-U5` across `SSK-001..SSK-004` remain unexecuted (`M_0 = 1.0`).
