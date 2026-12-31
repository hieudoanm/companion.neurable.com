# Neurable Companion Desktop (Qt)

PySide6 + QtQuick/QML local-first workstation for 12-channel headphone EEG.

## Commands

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run neurable-companion-qt
QT_QPA_PLATFORM=offscreen uv run python -m neurable_companion --smoke
```

## Architecture

- `neurablecore` — shared acquisition, quality, spectral metrics, check-in logic, CSV/JSON export.
- `core/events.py` — portable manual/session event model.
- `controllers/session.py` — GUI-thread session state, ring-buffer ownership, worker-boundary export/source jobs exposed to QML.
- `controllers/theme.py` — dark/light design tokens.
- `qml/` — Live, Analysis, Quality, Review, and Settings pages. Scientific logic must not move into QML.

## Conventions

- Keep acquisition, metrics, rendering, export, and UI separate.
- Real hardware or LSL support must implement the same non-blocking `read()` acquisition contract as synthetic telemetry.
- Potentially blocking source initialization or export work must run behind the controller worker boundary.
- Do not present spectral heuristics as proprietary Neurable metrics, medical measurements, diagnoses, productivity scores, thought decoding, or cortical source localization.
