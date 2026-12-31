# 00 — Overview

## Purpose

Neurable Companion is an independent, open-source, local-first EEG companion and
research workstation shaped by the public Neurable One and Research Kit product
surface. It provides a transparent place to acquire, inspect, annotate, quality-
gate, review, and export 12-channel headphone-shaped EEG data.

The application is designed around two loops visible in public Neurable material:

1. **Companion loop** — select a session type, stream live EEG, inspect quality,
   run a short resting-state check-in, annotate the session, and export/review it.
2. **Research loop** — acquire or replay raw 500 Hz data, assess artifacts,
   compute inspectable spectral features, synchronize through interoperable
   formats, and preserve provenance.

## Users

- **Curious Neurable One owners** who want a local, inspectable companion rather
  than an opaque account-bound dashboard.
- **Neurotechnology researchers** who need portable raw data, quality control,
  markers, CSV/JSON export, and an LSL boundary.
- **Developers** who want a small, testable reference architecture for wearable
  EEG acquisition and visualization.
- **Privacy-sensitive operators** who require local storage and explicit data
  movement.

## Product principles

- Local-first: no account, telemetry, hidden sync, or network dependency.
- Quality before interpretation: artifact state is visible wherever metrics are.
- Missing values over false confidence: low-quality metrics become dashes.
- Transparent heuristics: formulas are documented and exportable.
- Personal longitudinal context: comparisons are against the operator's own
  archived baseline, never a population diagnosis.
- Hardware-neutral acquisition: synthetic, replay, LSL, and future hardware use
  one non-blocking stream contract.
- Portable provenance: every export carries channel labels, rates, units-shaped
  metadata, events, warnings, and software version context.
- Conservative claims: no medical, diagnostic, clinical, productivity,
  thought-reading, emotion-recognition, or proprietary-vendor metric claims.

## Non-goals

- Clone proprietary Neurable algorithms or claim Brain Age, Brain Battery, or
  Speed equivalence.
- Decode thoughts, words, images, intent, emotion, or identity.
- Control stimulation hardware or provide therapeutic interventions.
- Infer cortical source locations from headphone sensors.
- Require cloud infrastructure or collect user data.
- Represent synthetic data or replay data as a live biological measurement.

## Independent-status language

The project is independent community software. It is not affiliated with,
sponsored by, endorsed by, or validated by Neurable. Public Neurable information
informs scope only; no proprietary firmware, models, branding, or documentation
are copied into this repository.
