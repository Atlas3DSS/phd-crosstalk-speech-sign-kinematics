# Essay II: Non-Uniform Speaker Normalization & Systemic Sound Change (`SSK-001`)

**Mirrors:** Oasa (`1993`, ANU) & Sóskuthy (`2013`, Edinburgh) · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention-Window Summary (97 words)

Hiroaki Oasa (1993, Australian National University) and Marton Soskuthy (2013, University of Edinburgh) expose two structural walls that modern neural speech encoders routinely overlook: non-uniform anatomical scaling across women, men, and children, and population-level dispersion dynamics over generations. Across 594 Australian English vowels from nine speakers including two male children, Oasa demonstrates that uniform scaling leaves large non-uniform residuals while Gerstman and Lobanov range normalizers distort phonetic relationships. Soskuthy models how phonetic bias interacts with ambiguity-driven dispersion across prototype and exemplar architectures. Yet Oasa's 21.04% phonetic screening drop and Soskuthy's observational equivalence demand unscreened cross-age benchmarks.

## 1. Non-Uniform Vocal-Tract Geometry (`Oasa 1993`, `NG-REC-79`)

We credit **Hiroaki Oasa** (PhD April `1993`, ANU; supervisor Bruce Millar; `275` pp.) for building a rigorously controlled Australian English benchmark (`594` `/hVd/` monophthongs: `11` vowels x `9` speakers [`4` adult females, `3` adult males, `2` male children] x `6` repetitions, PDF pp. 5, 58, 144, 178) and dissecting `Fant (1966)`, `Gerstman (1968)`, `Lobanov (1971)`, `Nordström & Lindblom`, and `Nearey` (`34` hits).

Oasa's central geometric result directly mirrors Hotelling's (`1936`) anisotropic-scaling theorem (`NG-REC-68`):
- **Uniform normalization fails** to eliminate substantial non-uniform vocal-tract differences across sex and child-to-adult anatomy;
- **Range normalizers (`Gerstman`/`Lobanov`) distort phonetic relationships** across vowels and dialects.

Yet blind critique (`flea_A2_target_breaker`) spots a critical methodological risk: Oasa's stricter `1/3` cardinal-distance phonetic screening removes **`125/594` (`21.04%`)** tokens (`90%` survival at `1/2` -> `79%` at `1/3`, PDF p. 144), and six repetitions per vowel yield only `9` independent speakers (`2` male children), risking selection bias against the exact non-uniform deviations being tested (`U3`).

## 2. Prototype vs Exemplar Dispersion (`Sóskuthy 2013`)

**Márton Sóskuthy** (PhD March `2013`, Univ. of Edinburgh; supervisors Patrick Honeybone, James Kirby & Simon Kirby; `277` pp., PDF pp. 10–12, 64, 100) demonstrates via multi-agent simulations and a French/Hungarian/English production study that phonetic biases (such as articulatory undershoot) actuate sound change only when coupled with systemic ambiguity-driven dispersion across adaptive landscapes. Both prototype and exemplar learners can converge on overlapping macro-trajectories—an identification lesson that rebukes static frozen-snapshot speech encoders (`W10-12`/`W10-12B`) lacking any diachronic or listener-feedback loop (`U5`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Unscreened child-to-adult normalization sensitivity and diachronic drift on neural speech encoders remain Stage-0 (`U3`, `U5`).
