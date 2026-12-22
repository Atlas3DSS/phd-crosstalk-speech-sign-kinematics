# Essay I: Auslan Composite Utterances & Gestural Aspect (`SSK-002`)

**Mirrors:** Hodge (`2013` Macquarie) & Gray (`2012` Macquarie) · **Links:** [L5 Proofs](../layers/L5_primary_proofs.md) · [Essay II](ESSAY_II_KATA_KOLOK_AND_OGS_NMF.md)

## Attention-Window Summary (93 words)

This essay engages Gabrielle Hodge (2013) and Michael Gray (2012), both supervised by Trevor Johnston at Macquarie University, on how continuous depicting and enactment kinematics challenge rigid discrete syntax and morphology in Australian Sign Language (Auslan). Hodge's 20-retelling Auslan Corpus study documents 34/146 (23.29%) Round-1 clause-like unit disagreement—remaining 19.47% even after removing all Embed strata—with roughly half arising from boundary segmentation. Gray's 469-page dissertation reframes aspectual verb modification as gestural metaphoric double mapping derived from depicting verbs. Symmetrically, Atlas's 280 ms speech windows inherit the same boundary-dependence problem.

## 1. Credit & The Macquarie Corpus Contribution

Modern computational sign recognition routinely assumes clean gloss-level segmentation and discrete inflectional morphemes. **Gabrielle Hodge** (PhD Oct `2013`, `260` pp.) and **Michael Gray** (PhD Dec `2012`, `469` pp.), working under **Trevor Johnston** on the Auslan Corpus at Macquarie University, break both shortcuts with sustained empirical documentation.

Hodge demonstrates that natural Auslan narratives are *composite utterances* interleaving conventionalized lexical telling, spatially gradient depicting signs, and embodied enactment across `20` corpus retellings. Rather than burying coder friction, she reports complete Round-1 reliability checking (`70` hours over `n = 146` CLU composites, `~16%` of the corpus) against an explicit `15%` critical threshold (pp. 138–140). Gray sweeps `469` pages of aspectual verb modification (`AVM`) tokens and rejects Klima & Bellugi-style inflectional paradigms, arguing instead that non-spatial aspectual markings derive from real-world spatial events in depicting verbs (`DV`) via *metaphoric double mapping* (pp. 5, 437–438).

## 2. Where the Corpus Evidence Bites Both Ways (`NG-REC-82`)

Look closely at Hodge's Table 5.1 (pp. 138–139). While `DependEmbed Uncertain` (`1/2 = 50.00%`), `DependEmbed Certain` (`2/5 = 40.00%`), and `Embed Certain` (`8/21 = 38.10%`) display the highest disagreement rates, the blind cross-provider audit (`flea_A2`) catches a sharper structural fact: removing `Embed Certain` and `DependEmbed Uncertain` leaves `25/123 = 20.33%` (still retaining `Embed Uncertain` and `DependEmbed Certain`), and removing **all four** `Embed`-containing strata still leaves **`22/113 = 19.47%`** (`Single Certain` alone is `17/88 = 19.32%`), remaining `+4.47 pp` above the `15%` threshold. Under token-level conditional null `H_0: p <= 0.15`, an anytime Ville e-process hits `M_146 = 27.3892 > 20` at `lambda = 0.5` (`31.4668` at `lambda = 0.6`), while an over-aggressive bet `lambda = 1.0` stops at `15.0924 < 20` (`L4`, `L5`).

Crucially, Hodge reports that approximately `50%` of Round-1 disagreements stemmed from **chunk boundary delineation** (deciding where one CLU ends and another begins) and `50%` from internal analysis (p. 138). That finding hits Atlas's own `W10-12B` pipeline symmetrically: fixed `280 ms` acoustic windows and sliding-window pose segments condition tangent-fiber velocities `TM` on segmentation boundaries that have never been proved boundary-invariant (`U1`).

## 3. Continuous Kinematics Without Collapsing Grammar

Gray's gestural account aligns naturally with a continuous `M + TM` manifold: aspectual repetitions, holds, and acceleration arcs live directly in velocity and curvature fibers over articulatory configuration space rather than in binary suffix tables. Yet continuous trajectories alone cannot distinguish a conventionalized lexicalized stem from a novel iconic depiction without community-grounded discourse context. Neither rigid discrete gloss trees nor ungrounded Euclidean pose trajectories close Auslan composition; both must survive retelling-clustered boundary perturbation (`U1`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Retelling-clustered Ville certification and boundary-invariant segmentation remain Stage-0 (`U1`, `M_0 = 1.0`).
