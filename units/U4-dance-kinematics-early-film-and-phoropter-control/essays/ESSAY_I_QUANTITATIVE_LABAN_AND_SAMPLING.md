# Essay I: Quantitative Laban LMA & Sampling Bottlenecks (`SSK-004`)

**Mirrors:** Truong (`2016` Télécom SudParis / UPMC) · **Links:** [L5 Proofs](../layers/L5_primary_proofs.md) · [Essay II](ESSAY_II_RAQS_SHARQI_AND_EARLY_FILM_VOID.md)

## Attention-Window Summary (101 words)

This essay audits Arthur Truong's (2016) 211-page dissertation on quantitative Laban Movement Analysis (LMA) for 3D skeletal gestures, supervised by Titus Zaharia at Telecom SudParis and UPMC. Truong translates Rudolf Laban's (1928) Effort and Shape qualities into measurable Kinect kinematic descriptors across MSR-Action 3D, MSRC-12, UTKinect, HTI, and his own ORCHESTRE-3D conducting corpus. His empirical diagnostics isolate three structural constraints: 15 fps capture caps Nyquist at 7.5 Hz outside MSRC-12, static key-pose dictionaries collide across distinct gesture categories, and conducting-emotion F1 plateaus at 59.1%-79.1%—while blind audits warn that UTKinect vs MSRC-12 confounds frame rate with corpus.

## 1. Credit & Quantitative Laban Kinematics (`NG-REC-89`)

Most computer-vision action models treat full-body movement as anonymous joint coordinates detached from a century of dance notation. **Arthur Truong** (PhD `21 Sep 2016`, Télécom SudParis / UPMC; supervisor **Titus Zaharia**; `211` pp.; `100` Laban hits) bridges **Rudolf Laban (1928)** directly into 3D Kinect skeleton dynamics—translating Effort (Weight, Time, Space, Flow) and Shape descriptors into explicit mathematical observables evaluated on `MSR-Action 3D`, `MSRC-12`, `UTKinect-HumanDetection`, `HTI`, and his musician-annotated `ORCHESTRE-3D` conducting dataset (p. 36).

Two empirical findings in Truong's thesis hit the core of Track C's `Base M + Tangent Fiber TM` decomposition:

1. **Probable key-pose overlap (p. 154):** When Truong builds representative key-pose dictionaries per gesture class, he notes it is *probable* (`"il est probable"`) that similar skeletal poses recur across distinct categories, motivating inter-category centroid merging under distance threshold `rho`—an engineering motivation for pairing static pose `x in M` with dynamic effort and velocity `v in T_x M`.
2. **Conducting-emotion F1 ceiling (p. 146):** On `ORCHESTRE-3D`, Truong's LMA descriptors achieve F1 scores of `79.1%` (`éveillé`/awake), `76.2%` (`calme`/calm), `66.7%` (`serein`/serene), `60.8%` (`facile`/easy), and `59.1%` (`agité`/agitated)—showing quantitative Laban descriptors capture substantial expressive variance while remaining well below ceiling (note: `1 - F1` is NOT classification error rate).

## 2. The `15 fps` Nyquist Wall & Corpus Confound

Truong explicitly diagnoses an acquisition bottleneck across public 3D benchmarks (pp. 119, 127): aside from `MSRC-12` (`~30 fps`, `15 Hz` Nyquist), skeleton sequences like `UTKinect` are captured at only `15 trames/s` (`7.5 Hz` Nyquist), prompting him to record his own `30 fps` action sequences.

Blind cross-provider panels (`flea_A2` & `critic_ortho_codex`) flag a subtle confound shared by both Truong and Atlas: comparing `UTKinect` (`15 fps`) against `MSRC-12` (`30 Hz`) simultaneously changes the action lexicon, capture environment, and subjects—mirroring Atlas's own jump from synthetic Klatt glides (`W10-12`) to `LibriTTS-R` (`W10-12B`). Similarly, `1894–1930` early archival films vary widely in effective capture vs transfer frame rates—for example, `1894` Edison Kinetoscopes acquired at `~40 fps` before slower display/transfer, whereas uniform `14–18 fps` hand-cranked/transferred footage sets a `7–9 Hz` Nyquist limit—and downsampling cannot recover lost high-frequency samples; same-corpus frame-rate decimation (`30 -> 15 fps`) isolates rate sensitivity directly (`U1`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Same-corpus `30 -> 15 fps` decimation and `M + TM` expressive separation remain Stage-0 (`U1`, `M_0 = 1.0`).
