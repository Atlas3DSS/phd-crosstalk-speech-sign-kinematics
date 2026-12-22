# L4 Kaggle Zero-LLM PVF Bridge & Gutenberg Press Card (`SSK-003`)

**Links:** [L3 Conflict Board](L3_adversarial_conflict_board.md) · [L5 Primary Proofs](L5_primary_proofs.md) · [Hub README](../../../README.md)

## Attention-Window Summary (118 words)

This layer encodes two exact zero-LLM Kaggle T13/T14 mathematical witnesses for SSK-003 plus a plain-language Gutenberg Press practitioner card. Specimen A proves the exact SO(2) and SO(3) Euclidean-mean singularity: averaging antipodal SO(2) rotations R(0) = I_2 and R(pi) = -I_2 yields the rank-zero matrix (det = 0), and averaging I_3 with diag(-1, -1, 1) in SO(3) yields rank-1 diag(0, 0, 1) (det = 0), whereas intrinsic geodesics stay on-manifold. Specimen B computes the exact Catalan log-cardinality (maximum conditional entropy under uniform trees) for unbracketed 1D flattening of 2D quadrats: k = 4 yields C_3 = 5 trees (2.321928 bits max) and k = 5 yields C_4 = 14 trees (3.807355 bits max; deterministic grammar = 0).

## 1. Zero-LLM Kaggle `T13`/`T14` Deterministic Specimens

### Specimen A (`T13`): Exact `SO(2)`/`SO(3)` Euclidean-Mean Singularity (`NG-REC-85`)
- **Setup:** Let `R_1 = I_2` (`theta = 0`) and `R_2 = -I_2` (`theta = pi`) in `SO(2)` (`det(-I_2) = +1`), or `I_3` and `diag(-1, -1, 1)` (`det = +1`) in `SO(3)` around axis `z`.
- **Euclidean Mean Failure:** On `SO(2)`, `R_bar = (R_1 + R_2) / 2 = 0_2` has `det(R_bar) = 0 != +1` and `||R_bar||_F = 0`—leaving `SO(2)` completely with non-unique polar projection; on `SO(3)`, `(I_3 + diag(-1, -1, 1)) / 2 = diag(0, 0, 1)` has rank `1` and `det = 0` (also off `SO(3)`).
- **Intrinsic Manifold Resolution (`Slama 2014` pp. 144–145):** On `SO(2)`/`SO(3)` intrinsic geodesics `exp_x(t v)` stay strictly in the rotation group (`det = +1`), while Slama's oriented Grassmannian `SO(n)/(SO(d) x SO(n-d))` keeps subspaces on-manifold (Grassmann points are linear subspaces without an intrinsic determinant) and Akremi's (`2025` Table 5.2 p. 118) hyperbolic `TS-HAGG-Net`—which jointly changes `exp/log` maps AND hyperbolic midpoint pooling rather than isolating the midpoint alone—lifts `UAV-Human` `+8.42 pp` and `DHG-14` `+6.30 pp` over Euclidean `ST-Euc-Net`.

### Specimen B (`T14`): Independent Catalan Combinatorial Bound Under Unbracketed 1D Quadrat Flattening (`NG-REC-87`)
- **Setup (independent combinatorial model, distinct from Fournier's historical typographic critique p. 578):** A 2D quadrat (`Fournier 2023` p. 44) or Maya glyph block (`Gronemeyer 2014` pp. 72–79) nests `k` ordered glyphs in a binary spatial tree. When flattened to a bare 1D sequence `(g_1, ..., g_k)` without grouping operators:
  - Distinct binary nesting trees = Catalan number `C_{k-1} = (1 / k) * binom(2k - 2, k - 1)`.
  - **`log2(C_{k-1})` is the log-cardinality / maximum conditional entropy** (attained under a uniform distribution over trees, before H/V orientation choices):
    - `k = 3`: `C_2 = 2` trees -> **`1.000000` bit** max conditional entropy.
    - `k = 4`: `C_3 = 5` trees -> **`2.321928` bits** max conditional entropy.
    - `k = 5`: `C_4 = 14` trees -> **`3.807355` bits** max conditional entropy.
    - `k = 6`: `C_5 = 42` trees -> **`5.392317` bits** max conditional entropy.
- **Exact Scope:** This is NOT a universal `>=` loss floor: a deterministic layout grammar yields `0` conditional entropy, and explicit nesting brackets (`:` / `*`) restore exact trees.

## 2. Gutenberg Press Practitioner Card (Fat-Middle Transfer)

1. **Never average 3D joint rotations in Euclidean space:** Antipodal `SO(2)` rotations cancel to zero and antipodal `SO(3)` rotations collapse to rank `1` (`det = 0`); use intrinsic `SO(3)`/Grassmann/hyperbolic exp/log maps (`Slama 2014`, `Akremi 2025`).
2. **Audit matched protocols before trusting manifold headlines:** Slama's Grassmann `Ψ` angle (`86.21%`) trailed `HON4D+Ddisc` (`88.89%`) on matched `MSR-Action 3D`, and Akremi's online `InHard` fell to `0.631`—always run matched baselines with multi-seed CIs.
3. **Never flatten 2D scripts or simultaneous sign channels into bare 1D strings without auditing grouping entropy:** Unbracketed 1D flattening admits up to `log2(C_{k-1})` bits of grouping ambiguity (`2.32` bits max at `k=4`, `3.81` at `k=5`) unless grammar constraints or explicit brackets pin the tree (`Fournier 2023`).
4. **Refuse forced certainty on sparse epigraphy:** When a suffix class has `n = 9` tokens (`Gronemeyer 2014` p. 286), report underdetermination honestly instead of overfitting a phonemic rule.
5. **Treat cross-modal analogies as hypotheses until tested:** A shared topological constraint across video, sign, and scripts proves nothing until live silicon clears pre-registered gates (`U1-U5`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Algebraic witnesses verify exact geometry and Catalan combinatorics without executing Stage-0 gates `U1-U5`.
