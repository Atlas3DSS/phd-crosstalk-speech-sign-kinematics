# L0 Elevator — Speech VISC, Articulatory Kinematics & `W10-12`/`W10-12B` (`SSK-001`)

**Up:** [Hub README](../../../README.md) · **Next:** [L1 Slide Box](L1_speech_visc_slide_box.md) · **Full Proofs:** [L5](L5_primary_proofs.md)

Auditing four open PhDs (`1,202` pp. across Macquarie, Edinburgh, ANU) alongside live `RTX 3090` silicon (`W10-12` `600` Klatt glides; `W10-12B` `239` `LibriTTS-R` segments, `20` speakers) exposes four boundaries (`NG-REC-77..80`):

1. **Static `DCT-0` blindness (`NG-REC-77`):** Time-order-invariant mean pooling fails reversed glides (`raw_logmel_80` `0.5417` vs `1.0000` diff; balanced 3-point `I(Y; M) = 0`), while `ker(W_DCT0)` erasure leaves `DCT-0` near nominal `1/3` chance (`0.2552–0.3975` all layers, no formal equivalence test) yet preserves `DCT-1` across `4/4` encoders (`0.6025–0.7280` all layers; `0.6611–0.7280` peaks).
2. **Whisper Klatt flip (`NG-REC-78`):** On Klatt `600`, `raw` (`0.7708 vs 0.3646`), `Atlas-Ears` (`L0..L10`), and `WavLM` (`L02..L12`, `L06 +55.20 pp`) keep Strange (1989) Silent-Center dominance; text-supervised `Whisper-small.en` flips static>silent at `L4..L12` (`L6 0.6250 vs 0.9062`), yet `LibriTTS-R` restores silent>static across `4/4` encoders.
3. **Symmetric breaks (`NG-REC-79`):** Ratko (`2021`, `9` AusE speakers EMA) shows fast speech raises stiffness while preserving displacement contrast, and Oasa (`1993`, `594` AusE vowels) proves uniform scaling fails; symmetrically, `Atlas-Ears` decays at `L12` (`-0.0042`), trails `Whisper` on `gay_undershoot` (`0.4167–0.7083` vs `0.7500–0.9583` across both heads), and trails `WavLM` (`0.5774 vs 0.6862`).
4. **VISC vs Silent-Center split (`NG-REC-80`):** 6-API sweep finds `>= 1` indexed `%PDF-` VISC PhD (`#10` Almurashi `2022` Newcastle, plus author-hosted Morrison `2006`) yet `0` indexed `%PDF-` PhDs dedicated specifically to Strange (`1989`) Silent-Center perception.

## What We Cannot Say

- `certifies_zero_unknowns: false`. `U1-U5` remain Stage-0 (`M_0 = 1.0`).
