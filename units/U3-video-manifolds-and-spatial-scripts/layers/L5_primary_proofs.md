# L5 Primary Proofs, Exact Frozen Tables & Bounds (`SSK-003`)

**Links:** [L4 Kaggle & Gutenberg](L4_kaggle_pvf_gutenberg_bridge.md) · [Essay I](../essays/ESSAY_I_GRASSMANN_AND_HYPERBOLIC_VIDEO.md) · [Prereg U1-U5](../prereg/PREREG_SSK003_VIDEO_SCRIPT_DELTA.json)

## Attention-Window Summary (134 words)

This layer pins every primary forensic measurement across all four SSK-003 frozen PDFs (1,801 pages): Slama's (2014) Grassmann quotient G_{n,d} formulation (pp. 144-145, wrapped Gaussians p. 155), MSR-Action 3D Table 6.2 (Psi angle 86.21% vs 88.89% HON4D+Ddisc, -2.68 pp, 5 train/5 test actors, p. 162), and unmatched clip NN (93.75%, p. 102); Akremi's (2025) Table 5.2 hyperbolic-vs-Euclidean ablation (+8.42 pp UAV-Human, +6.30 pp DHG-14, p. 118), Table 5.4 UAV-Gesture (93.41% / 92.74%, p. 120), and Table 3.11 OAD/UOW/InHard (OAD acc +0.033 vs VGG16+L1, F1 +0.120 vs MM-MT-RNN, InHard 0.631, p. 74); Fournier's (2023) cadrats (pp. 44, 47, 86, 578); and Gronemeyer's (2014) Mayan groups (pp. 72-79) and n=9 non-identifiability (p. 286).

## 1. Frozen Corpus Identity & Page Map (`4` Verified PhDs, `1,801` pp.)

| Slug | Author & Verified Defense / Signature Date | Institution & Supervisors | Pages / Bytes | Exact Verified Primary Anchor |
|---|---|---|---|---|
| `slama_2014_lille_geometric_motion` | Rim Slama (defense `6 Oct 2014`) | Univ. Lille 1 (`M. Daoudi; H. Wannous`; jury incl. `A. Trouvé`) | `209` pp. / `10,162,718` B | Oriented Grassmannian `SO(n)/(SO(d)xSO(n-d))` (p. 144, vs unoriented `O(n)/(O(d)xO(n-d))`), tangent `T_{[U]}` exp/log (pp. 144–145), wrapped Gaussians (p. 155); `MSR-Action 3D` `Ψ` `86.21%` vs `88.89%` (`-2.68 pp`, `5`/`5` actors, p. 162); clip NN `93.75%` (p. 102). |
| `akremi_2025_saclay_manifold_gesture` | Mohamed Sanim Akremi (defense `11 Apr 2025`) | Univ. Paris-Saclay (`H. Tabia; N. Neji`) | `148` pp. / `4,008,286` B | Table 5.2 p. 118 (table arithmetic): `TS-HAGG-Net` vs `ST-Euc-Net` (`UAV-Human` `53.73% vs 45.31%`, `+8.42 pp`; `DHG-14` `96.42% vs 90.12%`, `+6.30 pp`); `InHard` `0.631` acc (p. 74). |
| `fournier_2023_nimes_hieroglyph_quadrat` | Pierre Fournier (defense `30 Nov 2023`, dep `2026`) | Univ. de Nîmes (`A. Zinna; F. Servajean`) | `706` pp. / `36,285,392` B | Egyptian `cadrats` (p. 44), `~7,000` hieroglyphs incl. graphic variants (`sept mille`, p. 47), `Peirce` (p. 86), `Goldwasser`, `ANRT-VÉgA` typographic critique (p. 578). |
| `latrobe_2023_mayan_orthography` | Sven Gronemeyer (signature `10 Oct 2014` p. 3, dep `2023`) | La Trobe Univ. (`P. Mathews; T. Murray; D. Frankel; S. Falconer`, p. 19) | `738` pp. / `15,794,458` B | Classic Mayan 2D synharmonic/disharmonic glyph blocks (`Groups 1–4`, pp. 72, 75, 78, 79); `-Vy` `2INCH` `n=9` fails statistical test (`n1=4 < k=8`, `n2=2 < k=6`, p. 286); underdetermined phonemics (p. 520). |

## 2. Exact Proof 1 — Slama (`2014`) & Akremi (`2025`) Geometric Video Tables (`NG-REC-85`, `NG-REC-86`)

- **Slama (`2014`, PDF p. 162, Table 6.2, `MSR-Action 3D`, first `5` actors train / last `5` actors test):**
  - `Slama Grassmann Ψ-angle`: `86.21%` vs `Grassmann sparse coding 78.48%` (`+7.73 pp`) and `EigenJoints 82.33%` (`+3.88 pp`), **trailing** `HON4D+Ddisc` (`88.89%`) by **`-2.68 pp`**.
  - Separate clip-level nearest-neighbor evaluation hits `93.75%` (p. 102) under a distinct protocol and cannot reverse Table 6.2 without matched splits (as a hypothetical sign-test illustration on `10` independent subjects, `8-2` yields exact two-sided `p = 2 * (1 + 10 + 45) / 1024 = 0.109375`).
- **Akremi (`2025`, PDF p. 118 Table 5.2, p. 120 Table 5.4, p. 74 Table 3.11):**

| Dataset / Benchmark | Baseline / Euclidean Variant | Akremi Manifold Variant | Exact Table Delta / Score |
|---|---:|---:|---:|
| `UAV-Human` (Table 5.2 p. 118, table arithmetic) | `ST-Euc-Net` `45.31%` | `TS-HAGG-Net` `53.73%` | **`+8.42 pp`** |
| `DHG-14` (Table 5.2 p. 118, table arithmetic) | `ST-Euc-Net` `90.12%` | `TS-HAGG-Net` `96.42%` | **`+6.30 pp`** |
| `UAV-Gesture` (`OpenPose`, Table 5.4 p. 120) | `P-GNN` `91.9%` / `PSD` `92.44%` | `TS-HAGG-Net` `92.74%` / `SPDAGG-TransNet` `93.41%` | **`+0.30 / +0.97 pp`** |
| `OAD` online (Table 3.11 p. 74) | `MM-MT-RNN` `F1 0.795` / `VGG16+L1` `Acc 0.868` | `Our model` `F1 0.915` / `Acc 0.901` | **`+0.120 F1` / `+0.033 Acc`** |
| `UOW` online (Table 3.11 p. 74) | `SW-GCN` `F1 0.750` / `Acc 0.755` | `Our model` `F1 0.881` / `Acc 0.840` | `+0.131 F1` / `+0.085 Acc` |
| `InHard` online (Table 3.11 p. 74) | — | `Our model` `F1 0.661` / `Acc 0.631` | **Ceiling drops to `0.631`** |

## 3. Exact Proof 2 — `SO(2)`/`SO(3)` Euclidean Singularity & Independent Catalan Log-Cardinality (`NG-REC-85`, `NG-REC-87`)

- **Antipodal rotation singularity:** In `SO(2)`, `(I_2 + (-I_2)) / 2 = 0_2` (`det = 0`); in `SO(3)`, `(I_3 + diag(-1, -1, 1)) / 2 = diag(0, 0, 1)` (rank `1`, `det = 0`).
- **Catalan binary-tree log-cardinality (`k` ordered glyphs, max conditional entropy under uniform trees; deterministic grammar gives `0`):**
  - `k = 3`: `C_2 = 2` -> `log2(2) = 1.000000` bit.
  - `k = 4`: `C_3 = 5` -> `log2(5) = 2.321928` bits.
  - `k = 5`: `C_4 = 14` -> `log2(14) = 3.807355` bits.
  - `k = 6`: `C_5 = 42` -> `log2(42) = 5.392317` bits.

## 4. Exact Proof 3 — Gronemeyer (`2014`) Sparse Epigraphic Non-Identifiability (`NG-REC-88`)

- From frozen PDF p. 286 (printed p. 264, Fig. 37, versive suffix `-Vy`, control group `2INCH`, `NF(2INCH) = 9`): spelling group 1 yields `n_1 = 4 < k = 8` (`p ~ 0.51`) and spelling group 2 yields `n_2 = 2 < k = 6` (`p ~ 0.30`), so neither `H_1` nor `H_0` is supported. Page `520` confirms phonemic reconstruction remains underdetermined where glyphic counts are sparse.

## What We Cannot Say

- `certifies_zero_unknowns: false`. All tables reproduce frozen PDFs and exact algebra; live video and 2D-script silicon gates await `U1-U5`.
