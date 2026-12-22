# Essay I: Grassmann & Hyperbolic Skeleton Manifolds (`SSK-003`)

**Mirrors:** Slama (`2014` Lille) & Akremi (`2025` Paris-Saclay) · **Links:** [L5 Proofs](../layers/L5_primary_proofs.md) · [Essay II](ESSAY_II_EGYPTIAN_QUADRATS_AND_MAYAN_BLOCKS.md)

## Attention-Window Summary (103 words)

This essay examines Rim Slama (2014, Lille 1) and Mohamed Sanim Akremi (2025, Paris-Saclay), who lift 3D human skeleton trajectories off flat Euclidean coordinates onto Grassmann, SPD, and hyperbolic Riemannian manifolds. Their geometry directly counters Euclidean averaging collapse on SO(2)/SO(3), and Akremi's Table 5.2 demonstrates real gains of +8.42 pp on UAV-Human and +6.30 pp on DHG-14 over Euclidean ST-Euc-Net. Yet S=0 inspection exposes matched-protocol ceilings: Slama trails HON4D+Ddisc by -2.68 pp on MSR-Action 3D (86.21% vs 88.89%), Akremi's online InHard accuracy drops to 0.631, and upstream OpenPose noise remains unablated.

## 1. Credit & The Intrinsic Motion-Manifold Lineage (`NG-REC-85`)

Static-frame video models and naive Euclidean skeleton averages violate the geometry of articulated limbs: averaging antipodal rotations `R(0) = I` and `R(pi) = -I` yields the singular zero matrix (`det = 0`), collapsing orientation completely (`L4` Specimen A). **Rim Slama** (PhD `6 Oct 2014`, Univ. Lille 1; advisors **Mohamed Daoudi** & **Hazem Wannous**; jury including **Alain Trouvé**; `209` pp.) and **Mohamed Sanim Akremi** (PhD `11 Apr 2025`, Univ. Paris-Saclay; supervisors **Hedi Tabia** & **Najett Neji**; `148` pp.) confront this collapse head-on.

Slama represents temporal windows of 3D skeletal trajectories as linear subspaces on the oriented Grassmannian `SO(n) / (SO(d) x SO(n-d))` (p. 144, distinct from the ordinary unoriented Grassmannian `O(n) / (O(d) x O(n-d))`), transporting motion dynamics through tangent-space `T_{[U]}(G_{n,d})` exponential and logarithmic maps (pp. 144–145) and Truncated Wrapped Gaussians (p. 155). Eleven years later, Akremi scales intrinsic geometry into deep neural layers—SPD Siamese networks, `SPDAGG-TransNet`, and fully hyperbolic `TS-HAGG-Net`—and runs a clean architectural ablation (Table 5.2, p. 118, table arithmetic): replacing hyperbolic exp/log maps and midpoints with Euclidean counterparts (`ST-Euc-Net`) drops `UAV-Human` from `53.73%` to `45.31%` (`-8.42 pp`) and `DHG-14` from `96.42%` to `90.12%` (`-6.30 pp`).

## 2. Where Manifold Inductive Bias Still Cracks (`NG-REC-86`)

Strict `S=0` auditing refuses to turn a genuine geometric gain into a universal victory claim:

1. **Matched-protocol deficit (`Slama 2014`):** On `MSR-Action 3D` Table 6.2 (p. 162, first `5` actors train / last `5` test), Slama's Grassmann `Ψ`-angle representation achieves `86.21%`, beating Grassmann sparse coding (`78.48%`) and `EigenJoints` (`82.33%`), **yet trailing `HON4D+Ddisc` (`88.89%`) by `-2.68 pp`**. Her higher `93.75%` clip nearest-neighbor score (p. 102) evaluates a separate setting and cannot overturn Table 6.2 without matched splits. As a hypothetical sign-test illustration (`flea_A2`), even `8-2` across `10` independent subjects yields two-sided `p = 0.1094`.
2. **Online complexity ceiling (`Akremi 2025`):** While `SPDAGG-TransNet` (`93.41%`) and `TS-HAGG-Net` (`92.74%`) edge out `PSD` (`92.44%`) and `P-GNN` (`91.9%`) on `UAV-Gesture` (Table 5.4, p. 120) and reach `0.915` F1 / `0.901` Acc on `OAD` (`+0.120` F1 over `MM-MT-RNN 0.795`, `+0.033` Acc over `VGG16+L1 0.868`) and `0.881` F1 on `UOW`, accuracy drops sharply on the complex industrial `InHard` benchmark to **`0.631`** (`F1 = 0.661`, Table 3.11, p. 74).
3. **Upstream pose-tracker noise:** On `UAV-Gesture`, Akremi extracts skeletons via `OpenPose` (p. 118), meaning downstream manifold layers inherit 2D-to-3D keypoint jitter without reported multi-seed variance or tracker-perturbation bounds (`U1`, `U2`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Multi-seed subject-level comparisons and keypoint-jitter stress tests remain Stage-0 (`U1`, `U2`, `M_0 = 1.0`).
