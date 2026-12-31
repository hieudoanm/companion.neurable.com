# 08 — Quality and science

## Spectral pipeline

1. Copy a bounded channel-major window.
2. Mean-center each channel.
3. Apply a Hann taper.
4. Compute FFT power.
5. Integrate delta/theta/alpha/beta/gamma ranges.
6. Normalize each band by the summed 1–45 Hz band power.

## Transparent heuristics

The current indices are monotonic ratio transformations chosen for inspectability:

- focus: beta plus a small gamma contribution relative to alpha plus theta;
- load: theta plus a small gamma contribution relative to alpha plus beta;
- sleepiness: delta plus theta relative to alpha plus beta plus gamma.

They are useful software-development signals only. They are not proprietary
Neurable metrics, medical measurements, diagnoses, productivity scores, or
thought decoding.

## Quality rules

- Flatline: very low channel standard deviation.
- High amplitude: very high peak-to-peak or standard deviation.
- Artifact ratio: fraction of samples outside a conservative amplitude threshold.
- Reportability: minimum clean-quality score plus enough samples for analysis.

Thresholds are intentionally simple and visible in `neurablecore.metrics` so
researchers can critique or replace them.

## Confounds

- Eye closure strongly increases alpha and can mimic relaxation or absorption.
- Movement, chewing, talking, poor fit, hair, and electrical noise can dominate
  ear-cushion EEG.
- Sleepiness, focused immersion, and relaxed attention can overlap spectrally.
- Short windows are unstable and must not be overinterpreted.
- Headphone-adjacent sensors do not support cortical source localization claims.

## Claim boundaries

The UI must use language such as “experimental spectral heuristic”, “quality
gate”, and “synthetic/replay/LSL source”. It must not use clinical, diagnostic,
vendor-equivalence, productivity, emotion, or thought-reading language.

## Validation strategy

Scientific validation means reproducibility and artifact behavior, not cognitive
truth. Tests cover deterministic bands, empty windows, flatlines, high amplitude,
quality suppression, alpha-peak behavior, export integrity, and replay schema.
