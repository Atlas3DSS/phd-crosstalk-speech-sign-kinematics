# L4 Kaggle Zero-LLM PVF Bridge & Gutenberg Press Card (`SSK-004`)

**Links:** [L3 Conflict Board](L3_adversarial_conflict_board.md) · [L5 Primary Proofs](L5_primary_proofs.md) · [Hub README](../../../README.md)

## Attention-Window Summary (120 words)

This layer constructs two exact zero-LLM Kaggle T13/T14 mathematical witnesses for SSK-004 plus a plain-language Gutenberg Press practitioner card. Specimen A separates the idealized BSC(p) information budget 4/C(p) (10.252212 clicks at p=0.85, where exact zero error is impossible in finite clicks) from the finite-error Fano lower bound [4 - H_2(P_e) - P_e log2(15)] / C(p) under uniform prior over K=16 hypotheses (9.017483 clicks at P_e=0.05, fixed n >= 10; 9.944999 at P_e=0.01). Specimen B separates Francois's (2023 p. 150) toy orbit mismatch from exact beta_0 invariance, noting thin bridges allow small L2 error and diag(t, 1/t) keeps det = 1, requiring bi-Lipschitz singular-value controls.

## 1. Zero-LLM Kaggle `T13`/`T14` Deterministic Specimens

### Specimen A (`T13`): Exact 1-Bit Phoropter / Rekoss-Disc Capacity Budget & Finite-Error Fano Bound (`NG-REC-91`)
- **Setup:** Model Helmholtz (`1851`) / Rekoss (`1852`) 1-bit conditional stepping (`"1 or 2 — better or worse?"`, `Fechner 1860`, `Horstein 1963`, `Burnashev & Zigangirov 1974`, `Chen 2022`) under a **uniform prior** over `K = 16` discrete distortion/lens hypotheses (`H(X) = log2(16) = 4.000000` bits) observed through a **memoryless Binary Symmetric Channel `BSC(p)`** (`p in (0.5, 1)`). Because `p < 1`, finite-click zero-error identification (`P_e = 0`) is mathematically impossible; the exact finite-error Fano lower bound is `n >= [4 - H_2(P_e) - P_e log2(15)] / C(p)` (fixed-length `n >= ceil(...)`; expected-query bounds must be tracked separately from fixed-length `n`):
  - **`p = 0.90` (`C = 0.531004`):** idealized `4/C = 7.532894`; finite-error Fano **`P_e = 0.05` -> `>= 6.625667`** (fixed `>= 7`), **`P_e = 0.01` -> `>= 7.307167`** (fixed `>= 8`).
  - **`p = 0.85` (`C = 0.390160`):** idealized `4/C = 10.252212`; finite-error Fano **`P_e = 0.05` -> `>= 9.017483`** (fixed `n >= 10`; `2 x Fano = 18.034966`), **`P_e = 0.01` -> `>= 9.944999`** (fixed `n >= 10`).
  - **`p = 0.75` (`C = 0.188722`):** idealized `4/C = 21.195211`; finite-error Fano **`P_e = 0.05` -> `>= 18.642558`** (fixed `n >= 19`), **`P_e = 0.01` -> `>= 20.560086`** (fixed `n >= 21`).
- **Operational Meaning:** Matched target error `P_e` must always be pinned alongside click budgets (`U3`). Under real non-BTL preferences (`Karlé 2024` p. 22; `Shah et al. 2016` §2.2), parametric BTL assumptions can fail—though misspecified BTL can still recover rankings, and non-BTL preference matrices need not satisfy `SST`.

### Specimen B (`T14`): Independent Topological `beta_0` Invariance vs Thin-Bridge & Anisotropy Nuance (`NG-REC-90`)
- **Setup (independent mathematical model, strictly separate from François `2023` p. 150's glioblastoma toy orbit mismatch):** Let `phi: Omega -> Omega` be any orientation-preserving diffeomorphism (`C^1` bijection with `C^1` inverse, `det(D phi) > 0`).
- **Exact Invariant, Thin-Bridge & Singular-Value Nuance:** Because `phi` is a homeomorphism, connected components are strictly preserved: `beta_0(phi(A)) = beta_0(A)`, so no exact diffeomorphism maps a `beta_0 = 1` domain bijectively onto a `beta_0 = 2` domain. **Two crucial `S=0` nuances:** (1) in `L^2` pixel/intensity space, squeezing a **vanishingly thin connected bridge** achieves arbitrarily small `L^2` error (`< 5%`) while maintaining `beta_0 = 1`; and (2) bounding **`det(D phi)` alone does NOT prevent thin-bridge pinching**, because `diag(t, 1/t)` has `det = 1` for every `t > 0` with unbounded anisotropy! Therefore `U4` enforces **bi-Lipschitz singular-value controls (`sigma_min(D phi) >= 0.25, sigma_max(D phi) <= 4.0`)** on smooth warps vs metamorphic/chart-switching residuals.

## 2. Gutenberg Press Practitioner Card (Fat-Middle Transfer)

1. **Check capture frame rate before diagnosing kinematics:** `15 fps` (`7.5 Hz` Nyquist) aliases fast wrists, fingers, and percussion strokes (`Truong 2016` p. 127); always control frame rate within the same corpus before comparing algorithms.
2. **Enforce bi-Lipschitz singular-value checks (not `det` alone) across topological splits:** Volume-preserving anisotropic scaling (`diag(t, 1/t)`, `det = 1`) still permits thin-bridge pinching under raw `L^2` error (`François 2023` p. 150); add explicit metamorphic or chart-switching residuals when topology changes.
3. **Budget noisy 1-bit clicks at matched error `P_e` and audit `SST`:** Under `BSC(0.85)` with uniform prior over `K = 16`, finite-error Fano forces `>= 9.017483` (`n >= 10` fixed clicks) at `P_e = 0.05`; compare MLE and nonparametric `SST` (`Chen 2022`, `Karlé 2024`, `Shah et al. 2016`).
4. **Separate explicit-code gestures from implicit-affect dance:** Do not assume expressive salience (`ee-nah`) lives in the same joints across Auslan, Bharatanatyam, and *raqs sharqi*, and control venue geometry (`Lo Iacono 2019` p. 349).
5. **Hold `BRINE-002` firm on dance and `1894–1930` early film:** Keep archival work strictly to public-domain metadata and open scholarship; never scrape non-public/sacred recordings or claim Floor telemetry owns community Roofs.

## What We Cannot Say

- `certifies_zero_unknowns: false`. Deterministic witnesses verify Fano capacity and topological invariance without certifying unexecuted Stage-0 gates `U1-U5`.
