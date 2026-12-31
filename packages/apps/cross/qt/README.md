# Neurable Companion Desktop (Qt)

PySide6 + QtQuick/QML local-first workstation for 12-channel headphone-shaped EEG telemetry.

The initial application streams deterministic synthetic EEG at the public Research Kit shape (12 channels, 500 Hz), visualizes raw traces and spectral state heuristics, exposes quality gates, records manual session markers, and exports local CSV/JSON sessions. Optional LSL input is a research interoperability boundary; it is not proprietary Neurable hardware support.

## Commands

```bash
uv sync --python 3.12 --group dev
uv run pytest
uv run ruff check .
uv run neurable-companion-qt
QT_QPA_PLATFORM=offscreen uv run python -m neurable_companion --smoke
uv run python scripts/capture_screenshots.py
```

## Guardrails

- Synthetic telemetry is development data, not a biological measurement.
- Focus/load/sleepiness displays are transparent experimental heuristics, not proprietary or vendor-validated Neurable metrics.
- No medical, diagnostic, productivity, emotion-recognition, or thought-decoding claims.
- No cortical source-localization claims from headphone sensor data.

## Visual references

Deterministic screenshots live in [`screenshots/`](screenshots/). Regenerate them with `uv run python scripts/capture_screenshots.py`; do not hand-edit generated PNGs.
