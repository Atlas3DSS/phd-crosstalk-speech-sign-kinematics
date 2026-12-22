# Essay III: NGT Stroke/Occlusion & BSL/LSF Broadcast Collapse (`SSK-002`)

**Mirrors:** Ten Holt (`2010` TU Delft) & Bull (`2023` Paris-Saclay) · **Links:** [Essay II](ESSAY_II_KATA_KOLOK_AND_OGS_NMF.md) · [Essay IV](ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md)

## Attention-Window Summary (140 words)

This essay audits Gineke Anna Ten Holt's (2010) NGT recognition psychophysics alongside Hannah Bull's (2023) broadcast BSL/LSF subtitle alignment dissertation—a verified sign-language PhD matched by our B3F gaze query (mentions gaze generically pp. 4,10,16,21, not an eye-tracking study). Ten Holt's Ch. 2 (27 experienced NGT users) splits informative strokes (P+, S, S+) from poor preparation/retraction, yet Ch. 3 Table 3.3 (p. 65) falsifies any trajectory-only simplification: Groups I and II stay near zero without handshape even though 3/5 and 4/9 contain path movement, and unmodified isolated signs hit 42% error without non-manuals. Bull's Table 5.9 on BSL-1K_aligned (4 test episodes) exposes sharp OOD fragility: SAT (Subtitle Aligner Transformer) F1@0.50 gains drop from +18.28 pp on seen signers to +0.56 pp on unseen signer plus unseen genre.

## 1. Ten Holt (`2010`): Why Both `M` and `TM` Are Non-Negotiable (`NG-REC-81`)

**Gineke Anna Ten Holt** (defense `23 June 2010`, TU Delft; supervisors **Marcel J.T. Reinders** & **Huib de Ridder**; committee including **Karen Emmorey** & **Jan J. Koenderink**; `208` pp.) supplies the sharpest controlled bridge between human sign perception and automated recognition—and is the **only** dissertation in our `19`-PDF corpus that cites **Muir & Richardson (2005)** on sign gaze (p. 194).

A sloppy reading would declare Ten Holt a direct Sign replica of Strange (`1989`) Silent-Center speech. Reading the frozen pages carefully splits that claim into two sharper empirical laws:

1. **Temporal stroke dominance (Ch. 2, pp. 32–35):** Across `27` experienced SLN/NGT users (`18` deaf, `9` hearing; `52` full-sign controls; `1,262` measurements per segment), post-hoc tests separate preparation/retraction (`P, R`, information-poor) from stroke-bearing fragments (`P+, S, S+`, narrow high-recognition distributions). Dynamic stroke kinematics carry lexical salience.
2. **Spatial handshape necessity (Ch. 3, pp. 58–65):** Testing `20` signs × `4` manipulations (`80` stimuli: Cond 1 blob, Cond 2 orientation ellipse, Cond 3 10-Fourier handshape silhouette, Cond 4 unmodified; `19` signs in Table 3.3 ANOVA), Ten Holt finds **Groups I and II stay near zero in Cond 1 and Cond 2** and recover only when handshape returns in Cond 3—crucially, path-movement stars (`*`) appear in **`3/5` Group I signs, `4/9` Group II signs, and `3/5` Group III signs**, proving path movement alone does NOT guarantee handshape-free survival! Only Group III (best-recognized signs) reaches low-to-high recognition in Cond 1 & 2. Moreover, unmodified isolated signs still produced a `0.42` error fraction (`30%` alternate meanings, `12%` unrecognized) because signers depend on non-manuals for minimal pairs like `minute`/`second` (p. 61).

The lesson hits any over-eager `TM`-only slogan squarely: **dynamic velocity cannot replace static handshape `M` or non-manual `E`**; all three fibers are structurally required (`U3`).

## 2. Bull (`2023`): Broadcast Scale Exposes Unseen-Signer Collapse (`NG-REC-83`)

**Hannah Bull** (defense `27 Feb 2023`, Univ. Paris-Saclay; supervisors **Michèle Gouiffès** & **Annelies Braffort**; `173` pp.; canonical cover title *Learning Sign Language from Subtitles*) scales sign-subtitle alignment to broadcast reality: `BOBSL` (`1,962` BBC BSL episodes across `426` shows, `36` test videos, pp. 57, 89), `BSL-1K_aligned` (Tables 5.1–5.2 pp. 87–88), and `MEDIAPI-RGB` (`86` hours of native LSF, p. 134).

Her Table 5.9 (p. 94) on the **`4` `BSL-1K_aligned` test episodes** is an exemplary honest failure dissection. Comparing her **Subtitle Aligner Transformer (`SAT`, pp. 83, 90)** against the `S+ audio` baseline on `F1@0.50`:
- `seen signer, seen genre`: `49.00` vs `31.84` (`+17.16 pp`)
- `seen signer, unseen genre`: `52.47` vs `34.19` (`+18.28 pp`)
- `unseen signer, seen genre`: `52.82` vs `44.95` (`+7.87 pp`)
- `unseen signer, unseen genre`: `34.32` vs `33.76` (**`+0.56 pp`**)

As blind `critic_ortho_codex` noted, `BSL-1K_aligned` Table 5.9 reports one test episode per `(signer, genre)` cell, so episode effects remain tangled with signer/genre shift. Yet the sharp collapse from `+18.28 pp` to `+0.56 pp` mirrors Atlas's own OOD cracks (`GH3` `91.0% -> 65.28%`, `Wall 2` local SVD tear `0.6250 -> 0.2812`, `Atlas-Ears L12` decay) and confirms that seen-signer benchmarks certify zero cross-signer generalization (`U4`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Multi-episode unseen-signer trajectory-erasure tests (`U3`, `U4`) remain Stage-0 (`M_0 = 1.0`).
