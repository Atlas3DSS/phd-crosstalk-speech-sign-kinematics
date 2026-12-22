# L5 Primary Proofs, Frozen PDF Forensics & Live Silicon Audit (`SSK-001`)

**Links:** [L4 Kaggle & Gutenberg](L4_kaggle_pvf_gutenberg_bridge.md) · [Essay I](../essays/ESSAY_I_ARTICULATORY_STIFFNESS_AND_UNDERSHOOT.md) · [PREREG](../prereg/PREREG_SSK001_SPEECH_VISC_DELTA.json)

## Attention-Window Summary (99 words)

This primary proof layer pins exact cryptographic identities, thesis dates, supervisors, and verified page citations for all four frozen Stage-0 speech doctoral dissertations (1,202 total pages) alongside verbatim layer-by-layer telemetry from sealed RTX 3090 runs W10-12 (600 Klatt glides, 29.37 s, toggle_off_diff = 0.0 across 3 encoders) and W10-12B (239 real-human LibriTTS-R segments across 20 speakers plus part_a_wavlm_klatt_600 with toggle_off_diff = 0.0, 47.90 s). It records both the convergent ker(W_DCT0) dynamic-slope survival across 4/4 encoders (0.2552-0.3975 all-layer erasure range) and the honest negative findings on Atlas-Ears-45M (L12 decay and fast-rate undershoot deficit).

## 1. Frozen Stage-0 Primary Doctoral Dissertations (`4` PhDs, `1,202` pp., `0` Redistributed)

| Slug | Author & Thesis Date (Deposit Yr) | Institution & Supervisors | Pages | Bytes | SHA-256 (`16`) | Verified Speech Ancestors |
|---|---|---|---:|---:|---|---|
| `ratko_2023_macquarie_auseng` | Louise Ratko, June `2021` (`2023`) | Macquarie Univ. (M. Proctor; F. Cox) | `284` | `24,101,924` | `4b774e0808b52f25` | Lehiste, Lindblom, Gay (`9`), Nearey, Strange, Browman |
| `hind_2017_edinburgh_artphon` | Kevin Hind, `1997` (`2017`) | Univ. of Edinburgh (W. Gillies; J. Anderson) | `366` | `55,948,284` | `b0c77ca10bacf3df` | Lindblom, Browman (`112`), Brentari & Bosch (`4`, syllable) |
| `oasa_1993_anu_vowel_norm` | Hiroaki Oasa, April `1993` (`1993`) | Australian National Univ. (B. Millar) | `275` | `23,984,273` | `ea02486e1fe25576` | Lindblom (`22`), Nearey (`34`), Strange (`1`) |
| `soskuthy_2014_edinburgh_sound_change` | Márton Sóskuthy, March `2013` (`2014`) | Univ. of Edinburgh (P. Honeybone; J. Kirby; S. Kirby) | `277` | `3,158,091` | `eeb2760e448cae87` | Lehiste (`4`), Lindblom (`11`), Browman (`2`) |

## 2. Proof A — Sealed Live Silicon `W10-12` (`RTX 3090`, `600` Klatt Glides, `29.37 s`)

Verified verbatim from `w10_12_diphthong_visc_falsifier.json` (`sha256=c60117970ab7a847`, `SHA256SUMS.txt` `537cce8115d0`, `toggle_off_diff = 0.0` on all 3 encoders, `4` F0s `110/145/185/220 Hz`, `4` durations `180/240/320/420 ms`, `t1=144, t2=48, t3=96, t4_full=96, t4_silent=96, t4_center=96, t4_undershoot=24`, sum `= 600`):
- **`raw_logmel_80` (`dim=80`):** `t3` time-reversal `mean_pooled = 0.5417` (`cls6 0.4062`) vs `temporal_diff = 1.0000` (`cls6 0.8229`); `t4` `mean_only_base_M` (`full 0.5104`, `silent 0.3646`, `static 0.2604`, `gay 0.4167`) vs `phase_space_M_plus_TM` (`full 0.8958`, **`silent 0.7708` vs `static 0.3646`**, `gay 0.6250`).
- **`atlas_ears_45m_conformer` (`dim=384`):** Contextual `t3` `mean_pooled` hits `0.9896` (`L0`) and `1.0000` (`L2–L12`); in `phase_space_M_plus_TM`, `strange_silent_center_zs_acc` beats `static_center_only_zs_acc` at **`L0` (`0.7396` vs `0.3542`)**, `L2` (`0.6771` vs `0.1979`), `L4` (`0.5729` vs `0.1771`), `L6` (`0.5729` vs `0.4375`), `L8` (`0.6771` vs `0.3438`), and `L10` (`0.5104` vs `0.4688`), flipping slightly at **`L12` (`0.4167` vs `0.4479`)**; `dct1_mean_acc` (`0.9583–0.9722`) beats `dct0_mean_acc` (`0.7569–0.8611`), yet `gay_undershoot_zs_acc` (`0.4167–0.6667` `phase_space_M_plus_TM`; `0.4583–0.7083` `mean_only_base_M`; `0.4167–0.7083` combined across both heads) trails `Whisper-small.en`!
- **`whisper_small_en` (`dim=768`):** Starts edge-dominant at `L0` (`0.8646` vs `0.7396`) and `L2` (`0.8854` vs `0.7917`), then **inverts to static-center dominance across `L4..L12`**: `L4` (`0.8021` vs `0.8542`), **`L6` (`0.6250` vs `0.9062`, `-28.12 pp`)**, `L8` (`0.5312` vs `0.8438`, `-31.26 pp`), `L10` (`0.5417` vs `0.7604`), **`L12` (`0.6771` vs `0.8646`, `-18.75 pp`)**, while keeping high `gay_undershoot` (`0.7500–0.9167` `phase_space_M_plus_TM`; `0.7917–0.9583` `mean_only_base_M`; `0.7500–0.9583` combined).
- **`t1` subspace alignment (all layers incl. raw):** `max_principal_cos` spans `0.1597–0.3988` vs `random_null_max_cos` `0.0942–0.2699`.

## 3. Proof B — Sealed Live Silicon `W10-12B` (`RTX 3090`, `LibriTTS-R` `239` Real-Human Segments + `WavLM-Base+` Klatt `600`, `47.90 s`)

Verified verbatim from `w10_12b_real_human_4enc_visc.json` (`sha256=bf9b260d01c5aa3b`, `SHA256SUMS.txt` `ed3c1a3179b5`, `20` speakers in `LibriTTS-R dev-clean/test-clean`, `280 ms`, `3`-class nominal chance `0.3333`; `toggle_off_diff = 0.0` recorded on `part_a_wavlm_klatt_600` only; no per-real-encoder toggle, train/test split metadata, or speaker-age metadata appear in `part_b_real_human_4encoders`; zero Auslan files touched). Across all layers in `part_b`, `after_erase_dct0__dct0_acc` straddles nominal `0.3333` (`0.2552–0.3975` all layers, no formal chance-equivalence test in JSON; `0.2762–0.3556` on selected peak layers) while `after_erase_dct0__dct1_acc` spans **`0.6025–0.7280` across all layers (`0.6611–0.7280` across per-encoder peaks below)**; `WavLM L02` contextual `time_rev_mean_acc = 0.9812`:

| Encoder (Peak Layer) | Real-Human `Erase0 -> DCT0` | Real-Human `Erase0 -> DCT1` (`pre`) | Real-Human Silent vs Static Slope (`diff`) | Klatt `600` Silent vs Static (`M+TM`) |
|---|---:|---:|---:|---:|
| `raw_logmel_80` (`L00`) | `0.2762` | `0.6611` (`0.6527`) | `0.6025` vs `0.4937` (`+0.1088`) | `0.7708` vs `0.3646` (`+0.4062`) |
| `Atlas-Ears-45M` (`L06`/`L08`) | `0.3305` (`L06`) / `0.3556` (`L08`) | `0.6820` (`0.6778`, `L06`) | `0.5774` vs `0.4351` (`+0.1423`, `L08`; `L12 -0.0042`) | `L0 0.7396 vs 0.3542` -> `L12 0.4167 vs 0.4479` |
| `WavLM-Base+` (`L02`/`L06`) | `0.2971` (`L02`) / `0.3556` (`L06`) | `0.7113` (`0.7029`, `L02`) | `0.6862` vs `0.5063` (`+0.1799`, `L06`) | **`L06 0.7812 vs 0.2292` (`+0.5520`)**, `L02..L12` all `+` |
| `Whisper-small.en` (`L08`) | `0.2803` (`L08`) | `0.7280` (`0.7238`, `L08`) | `0.7029` vs `0.5565` (`+0.1464`, `L08`) | `L0–L2 +` -> **`L4–L12` flips static (`L6 0.6250 vs 0.9062`)** |

## 4. Proof C — Exact Primary PDF Forensic Anchors

1. **Ratko (`2021`):** `9` Australian English speakers EMA tongue-dorsum & labial sensors on `/i:-ɪ/` and `/ɐ:-ɐ/` in `/pVp/` & `/pVb/` at normal (`1500 ms` screen) vs fast (`2x` presentation rate, PDF pp. 7–8, 43, 54–55, 84, 92, 116, 224–225); Table 5.8 p. 92 TD–TB correlation is **`0.90` (`/i:-ɪ/`), `0.87` (`/ɐ:-ɐ/`) for gesture duration** and **`0.72` (`/i:-ɪ/`), `0.80` (`/ɐ:-ɐ/`) for gesture displacement** (`FI PeakVel 0.73/0.78`, `RI PeakVel 0.85/0.78`); fast-rate vowels raise stiffness without collapsing long-short displacement contrast.
2. **Oasa (`1993`):** `594` AusE `/hVd/` monophthongs (`11` vowels x `9` speakers [`4F, 3M, 2 male children`] x `6` reps, PDF pp. 5, 58, 144, 178); `1/2` cardinal-distance screening retains `90%`, `1/3` retains `79%` (`125` removed = `21.04%`); proves uniform scaling leaves non-uniform residuals while Gerstman/Lobanov range normalizers distort phonetic relationships.
3. **Hind (`1997`) & Sóskuthy (`2013`):** Hind PDF p. 18 specifies Browman & Goldstein's `8` tract variables (`LP, LA, TTCL, TTCD, TBCL, TBCD, VEL, GLO`) and pp. 201, 252 cite `Brentari & Bosch (1990)` on syllable theory; Sóskuthy PDF pp. 10–12, 64, 100 models adaptive-landscape stability across prototype and exemplar learners and tests French, Hungarian, and English voicing-conditioned vowel length.

## What We Cannot Say

- `certifies_zero_unknowns: false`. `W10-12`/`W10-12B` probe synthetic Klatt glides and `LibriTTS-R` (`20` speakers without age metadata) only; EMA-to-acoustic coupling, child-speaker scaling, and dysarthric speech await `U1-U5`.
