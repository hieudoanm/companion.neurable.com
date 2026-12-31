# 01 — Requirements

## Functional requirements

### Acquisition

- Stream deterministic synthetic 12-channel EEG at 500 Hz for hardware-free
  development and demo use.
- Replay exported CSV sessions through the same acquisition boundary.
- Resolve a user-provided Lab Streaming Layer EEG inlet when `pylsl` is present.
- Keep all acquisition reads non-blocking and sample-major at the source edge.
- Surface acquisition failures as operator-readable status rather than crashing.

### Live session operation

- Start, pause, resume, and reset a session.
- Track elapsed time, sample count, channel count, sampling rate, source kind,
  and session type.
- Support Work, Study, Creative, Entertainment, and Other session types.
- Support an optional duration target with an explicit completion event.
- Add manual markers with optional labels.
- Add session notes before export.
- Preserve the most recent samples in a bounded in-memory ring buffer.

### Metrics and quality

- Compute relative delta, theta, alpha, beta, and gamma power.
- Compute transparent focus, load, and sleepiness heuristics.
- Estimate alpha peak frequency when evidence is sufficient.
- Estimate flatline, high-amplitude, artifact-ratio, mean peak-to-peak, and
  quality-score state.
- Suppress reportable metrics when quality is insufficient.
- Maintain bounded focus/load/sleepiness/quality trend histories.

### Review and persistence

- Export raw samples, metrics, events, notes, check-in summaries, and manifest
  provenance to a local timestamped archive.
- Scan the local archive and list prior sessions newest-first.
- Reload a compatible exported CSV for replay/review.
- Compare the current check-in against the most recent reportable archived
  baseline where available.
- Summarize local archive counts, reportable check-ins, and mean quality over
  7/30/90-day windows without clinical interpretation.
- Keep all storage in user-visible files under the local export directory.

### Visualization

- Show selected left/right raw EEG traces with display-only normalization.
- Show band-power composition and per-channel quality cards.
- Show trend charts for focus, load, sleepiness, and quality.
- Show a scrolling channel/time heatmap and channel band-power heatmap.
- Show an event timeline aligned with session time.
- Support dark and light themes plus compact layouts.

### Integration and packaging

- Provide a Python CLI for deterministic simulation and check-ins.
- Provide a PySide6/QtQuick desktop application.
- Provide a static Next.js landing page documenting capabilities and limits.
- Keep scientific logic in `neurablecore`; keep QML free of scientific logic.

## Non-functional requirements

- GUI remains responsive; export and source connection work run behind worker
  boundaries.
- Tests run offscreen and without hardware.
- Synthetic output is deterministic for a fixed seed.
- Python code uses uv, type annotations, Ruff lint/format, and pytest.
- Landing uses static export only; no server runtime or API routes.
- CI runs landing, Python core, and Qt validation independently.

## Privacy and security requirements

- No telemetry, analytics, hidden outbound requests, account dependency, or
  automatic cloud upload.
- Exports are written only after explicit operator action.
- Documentation must explain deletion: archives are ordinary files users can
  remove themselves.
- LSL is a local interoperability boundary and must not be framed as proprietary
  hardware support.
- Future network or cloud features must be opt-in, encrypted, exportable, and
  deletion-friendly.

## Validation requirements

A feature is not complete until it has at least one of:

- deterministic unit tests;
- offscreen Qt integration tests;
- CLI smoke coverage;
- static-content validation;
- generated demo screenshots;
- documented manual validation steps.
