# L5 Primary Proofs, Exact Frozen Tables & Bounds (`SSK-004`)

**Links:** [L4 Kaggle & Gutenberg](L4_kaggle_pvf_gutenberg_bridge.md) · [Essay I](../essays/ESSAY_I_QUANTITATIVE_LABAN_AND_SAMPLING.md) · [Prereg U1-U5](../prereg/PREREG_SSK004_DANCE_PHOROPTER_DELTA.json)

## Attention-Window Summary (108 words)

This layer pins every primary forensic measurement across all five SSK-004 frozen PDFs (1,252 pages), the public-domain 1894-1930 early-film archival bibliography, and exact mathematical bounds. It verifies Truong's (2016) 15 fps Nyquist limit (pp. 119, 127), five conducting-emotion F1 scores (59.1%-79.1%, p. 146), and probable pose similarity (p. 154); Lo Iacono's (2019) venue-space observation and interview report (pp. 349-350); Chen's (2022) Eq. 2.11-2.12 BTL minimax exponent under np/(log n) -> inf and sufficient top-5 SNR condition (pp. 22-23); Karle's (2024) citations [8]/[9] and Shah et al. SST definition; Francois's (2023) toy orbit mismatch (p. 150); and exact finite-error Fano bounds.

## 1. Frozen Corpus Identity & Page Map (`5` Verified PhDs, `1,252` pp.)

| Slug | Author & Verified Thesis/Defense Date | Institution & Supervisors | Pages / Bytes | Exact Verified Primary Anchor |
|---|---|---|---|---|
| `truong_2016_imt_expressive_gesture` | Arthur Truong (defense `21 Sep 2016`) | Télécom SudParis / UPMC (`T. Zaharia`) | `211` pp. / `10,829,011` B | Quantitative Laban LMA (`100` raw / `24` true); `15 fps` bottleneck outside `MSRC-12` (`~30 fps`, pp. 119, 127); emotion F1 `59.1%–79.1%` (p. 146); probable cross-category pose similarity (p. 154). |
| `lo_iacono_2022_cardiffmet_bellydance` | Valeria Lo Iacono (thesis April `2019`, dep `2022`) | Cardiff Metropolitan Univ. (`D.H.K. Brown; L. Edwards; G. Jennings`) | `431` pp. / `3,573,273` B | Egyptian *raqs sharqi* ICH (`186` sources from `321`, `46` raw Laban, `2` Boas anthropology refs pp. 53–54); notes possible venue restriction on travelling steps (p. 349) and interview report of video *feel* (p. 350). |
| `chen_2022_uchicago_ranking` | Pinhan Chen (thesis March `2022`) | Univ. of Chicago (`C. Gao`) | `270` pp. / `4,008,359` B | BTL 1-bit pairwise top-`k` minimax (Eq. 2.11–2.12 pp. 22–23): under `np/(log n) -> inf`, `kappa = O(1)`, `k ≍ n` (same order), `SNR -> inf`, MLE hits `exp(-(1-o(1)) SNR/8)`; top-`5` sufficient condition `SNR > (1+eps) 2 log n`. |
| `karle_2024_lille_dynamic_ranking` | Eglantine Karlé (defense `16 May 2024`) | Univ. de Lille / INRIA (`C. Preda; H. Tyagi`) | `123` pp. / `1,924,522` B | Dynamic BTL + `SO(2)` sync on `G(n, p(t))`; cites Yuxin Chen et al. `[9]` (pp. 22, 120) & Pinhan Chen `[8]` (pp. 77, 120); motivates nonparametric `SST` (p. 22). |
| `francois_2023_pariscite_lddmm` | Anton François (defense `23 May 2023`, dep `2024`) | Univ. Paris Cité (`J.A. Glaunès; P. Gori`; jury incl. `A. Trouvé`) | `217` pp. / `16,803,569` B | Extends Grenander (`1993`) & Dupuis–Grenander–Miller (`1998`) (`150` LDDMM hits); documents glioblastoma toy deformation-orbit mismatch motivating Constrained Metamorphosis (p. 150). |

## 2. Exact Proof 1 — Truong (`2016`) Laban Conducting F1 & Nyquist Limits (`NG-REC-89`)

- **Sampling ceiling (PDF pp. 119, 127):** Aside from `MSRC-12` (`~30 fps`, `15 Hz` Nyquist), existing Kinect benchmarks (`UTKinect`) run at `15 trames/s` (`7.5 Hz` Nyquist), motivating Truong's own `30 fps` sequences. Because `UTKinect` and `MSRC-12` also differ in classes and subjects, same-corpus decimation is required in `U1`.
- **Conducting emotion F1 scores (PDF p. 146 / printed p. 125, `ORCHESTRE-3D`):** `éveillé` (awake) `79.1%`, `calme` (calm) `76.2%`, `serein` (serene) `66.7%`, `facile` (easy) `60.8%`, `agité` (agitated) `59.1%` (note: `1 - F1` is NOT classification error rate).
- **Probable key-pose overlap (PDF p. 154):** Truong states that obtaining similar key poses across distinct category dictionaries is *probable* (`"il est probable que l'on obtienne des poses similaires"`), motivating inter-category centroid fusion under threshold `rho` (an engineering motivation rather than a demonstrated collision measurement).

## 3. Exact Proof 2 — Chen (`2022`), Karlé (`2024`), Shah et al. (`2016`) `SST` & Exact Fano Bounds (`NG-REC-91`)

- **Chen (`2022`, PDF pp. 22–23):** Under **`np / (log n) -> inf`**, `kappa = O(1)`, **`k ≍ n`** (same order, e.g., `k = n/4`; NOT `k ~ n` ratio `-> 1`), and **`SNR -> inf`**, MLE satisfies `H_k(r_hat, r*) <= exp(-(1 - o(1)) SNR / 8)` with probability `1 - o(1)` (Corollary 2.3.1 Eq. 2.12). Theorem 2.3.2 gives the **sufficient** partial-recovery condition `SNR > (1 + eps) 2 log n` for `k = 5` (not a necessity proof on p. 23).
- **Karlé (`2024`) citations & `SST` definition:** On p. 22 & p. 120, Karlé cites **`[9]` Yuxin Chen et al. (`2019`)** on MLE regularity (whereas **Pinhan Chen** is **`[8]`**, cited at pp. 77 & 120). For nonparametric Strong Stochastic Transitivity (`SST`), **Shah et al. (`2016` §2.2, arXiv:1510.05610 p. 4)** define `P(i > l) >= max(P(i > j), P(j > l))` whenever `i > j > l` (e.g., BTL weights `4, 2, 1` yield `P(1 > 3) = 0.800 > P(1 > 2) = 0.667`; no SST guarantee holds for cyclic probabilities). Note transparently that Karlé p. 22 prints the reversed inequality `P(i > j) >= P(i > l)`.
- **Exact `BSC(p)` idealized budget `4 / C(p)` vs finite-error Fano lower bound `[4 - H_2(P_e) - P_e log2(15)] / C(p)` (`K = 16`, uniform prior, memoryless `BSC(p)`, fixed-length `n >= ceil(...)` distinct from expected-query budgets):**

| Human 1-Bit `p` | `H_2(p)` (bits) | Capacity `C(p)` | Idealized `4 / C(p)` | Finite-Error Fano `P_e = 0.05` (fixed) | Finite-Error Fano `P_e = 0.01` (fixed) |
|---:|---:|---:|---:|---:|---:|
| `0.90` | `0.468996` | `0.531004` | `7.532894` | `>= 6.625667` (`>= 7`) | `>= 7.307167` (`>= 8`) |
| `0.85` | `0.609840` | `0.390160` | `10.252212` | **`>= 9.017483` (`>= 10`)** | **`>= 9.944999` (`>= 10`)** |
| `0.75` | `0.811278` | `0.188722` | `21.195211` | `>= 18.642558` (`>= 19`) | `>= 20.560086` (`>= 21`) |

## 4. Exact Proof 3 — François (`2023`) Toy Orbit Mismatch, Thin-Bridge/Anisotropy Nuance & `B3D`/`B3E` Voids (`NG-REC-90`, `NG-REC-92`)

- **Orbit mismatch vs `beta_0` invariance (François p. 150 vs independent model):** François p. 150 documents that the glioblastoma toy target lies outside the baseline deformation orbit, requiring Constrained Metamorphosis. Independently, smooth diffeomorphisms preserve `beta_0` exactly, yet thin connected bridges allow small `L^2` error and volume-preserving maps `diag(t, 1/t)` (`det = 1`) allow unbounded anisotropy—hence `U4` enforces **bi-Lipschitz singular-value bounds (`sigma_min >= 0.25, sigma_max <= 4.0`)** rather than `det` alone.
- **Verified `B3D` & `B3E` Query-Scoped Voids:** Reconciling both raw census batches (`292` retained raw titles + `11` curated seeds `#293–303` = `303` historical -> `<= 275` unverified remaining after `28` quarantines) retains **`0` `B3D`-query records** (`68` raw normalized `B3D` titles, `0` retained; distinct from outside works such as Sykes `2023` Bournemouth PhD p. 19 on *Carmencita* `1894`) and **`0` computational contrastive explicit-vs-implicit `B3E` PhDs** (reconciled `B3E = 28` historical -> `25` post-quarantine after excluding `#267` Scheelar `MA`, `#270` Lo Iacono dup, `#272` Kelly `MA`, with `#240` Truong computational Laban LMA and `Lo Iacono 2019` ethnographic PhD).

## What We Cannot Say

- `certifies_zero_unknowns: false`. All equations and archival voids reflect verified frozen records; live closed-loop dance and 1-bit control gates await `U1-U5`.
