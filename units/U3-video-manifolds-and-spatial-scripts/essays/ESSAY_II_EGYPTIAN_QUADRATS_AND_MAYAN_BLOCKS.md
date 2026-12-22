# Essay II: Egyptian Quadrats & Classic Mayan 2D Blocks (`SSK-003`)

**Mirrors:** Fournier (`2023` Nîmes) & Gronemeyer (`2014` La Trobe) · **Links:** [Essay I](ESSAY_I_GRASSMANN_AND_HYPERBOLIC_VIDEO.md) · [Essay III](ESSAY_III_STRUCTURAL_TWIN_AND_ATLAS_LIMITS.md)

## Attention-Window Summary (109 words)

This essay engages Pierre Fournier (2023, 706 pages, Nimes) and Sven Gronemeyer (2014, 738 pages, La Trobe) on why ancient 2D spatial scripts—Egyptian hieroglyphic cadrats and Classic Mayan glyph blocks—resist rigid 1D linear tokenization. Fournier documents ~7,000 Egyptian hieroglyphs including graphic variants (p. 47) and the ANRT-VEgA project's typographic critique of degree-zero rows (p. 578); separately, our independent Catalan combinatorial model gives maximum conditional entropy 2.321928 bits at k=4 and 3.807355 bits at k=5 under uniform binary trees. Gronemeyer formalizes Mayan synharmonic and disharmonic spelling groups (pp. 72-79) while proving small-sample non-identifiability (versive -Vy control 2INCH fails at n=9, p. 286).

## 1. Egyptian `Cadrats` Break Degree-Zero 1D Typography (`NG-REC-87`)

**Pierre Fournier** (defense `30 Nov 2023`, Univ. de Nîmes; supervisors **Alessandro Zinna** & **Frédéric Servajean**; `706` pp.) investigates what happens when modern linear typography tries to compress Pharaonic Egyptian hieroglyphs—a figurative 2D writing system anchored in **Champollion (1824)**, **Gardiner (1927)**, **Goldwasser (2002)**, and **Peirce** (p. 86).

Egyptian scribes compose signs inside two-dimensional spatial squares (`cadrats` / quadrats, p. 44) across `~7,000` hieroglyphs including graphic variants (`sept mille`, Thiers `2022`, p. 47), simultaneously binding phonetic cues, logograms, and semantic classifiers/determinatives. Fournier's closing synthesis (p. 578) explains why `ANRT-VÉgA` breaks with historical "degree-zero typography" by retaining graphic variability and figurative paleographic tension.

Keeping Fournier's historical typographic critique strictly separate from our independent algebraic model (`L4` Specimen B), collapsing a `k`-glyph 2D binary nesting tree into an unbracketed 1D token string yields `C_{k-1}` possible trees—giving **maximum conditional entropy `2.321928` bits** at `k = 4` (`C_3 = 5`) and **`3.807355` bits** at `k = 5` (`C_4 = 14`) under uniform binary trees (whereas a deterministic layout grammar yields `0` conditional entropy, and explicit brackets restore exact trees; `U3`).

## 2. Classic Mayan 2D Blocks & Honest Small-Sample Underdetermination (`NG-REC-88`)

**Sven Gronemeyer** (statement of authorship signature `10 Oct 2014` p. 3, La Trobe Univ.; principal supervisor **Peter Mathews**, replacement **Tim Murray**, co-supervisors **David Frankel** & **Steven Falconer**, p. 19; `738` pp.) tackles the parallel 2D spatial script of Classic Mayan glyph blocks, classifying synharmonic and disharmonic orthographic conventions across `Groups 1–4` (pp. 72, 75, 78, 79) to test phonemic reconstructions of vowel length, glottalization, and suffix morphology.

What makes Gronemeyer's dissertation an exemplary `S=0` benchmark is his refusal to invent certainty when corpus counts run thin. On the versive suffix `-Vy` (control group `2INCH`, Fig. 37, p. 286), he explicitly reports `NF(2INCH) = 9`, noting that spelling group 1 (`n_1 = 4 < k = 8`, `p ~ 0.51`) and spelling group 2 (`n_2 = 2 < k = 6`, `p ~ 0.30`) support neither `H_1` nor `H_0`. By p. 520 he concludes plainly where phonemic reconstruction remains underdetermined by the surviving epigraphic record.

Both computational epigraphy and modern machine learning should inherit Gronemeyer's rule: when a rare 2D compound appears `n = 9` times, log the uncertainty floor rather than hallucinating a confident classification (`U4`), while respecting `BRINE-002` sovereignty over living Maya and Egyptian cultural Roofs (`U5`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Tree-preserving 2D script encoding tests (`U3`) and small-sample epigraphic calibration (`U4`) remain Stage-0 (`M_0 = 1.0`).
