# 11 — Testing and demo

## Automated validation

```bash
pnpm check
```

This runs:

- landing lint, typecheck, static content validation, and static build;
- Python core tests and Ruff;
- Qt tests, Ruff lint/format, and offscreen application smoke.

Qt-specific validation:

```bash
cd packages/apps/cross/qt
uv run pytest
uv run ruff check .
uv run ruff format --check .
QT_QPA_PLATFORM=offscreen uv run python -m neurable_companion --smoke
```

## Demo screenshot matrix

The final gallery must cover:

| State                   | Pages/themes                       |
| ----------------------- | ---------------------------------- |
| normal live session     | dark + light                       |
| analysis                | dark + light                       |
| quality                 | dark + light                       |
| review/archive          | dark + light                       |
| settings                | dark + light                       |
| compact layout          | representative dark/light captures |
| artifact state          | quality + analysis captures        |
| event-rich session      | live + analysis captures           |
| replay session          | live/review captures               |
| check-in/baseline state | review/analysis captures           |

Generated PNGs are committed references. Regenerate them with:

```bash
cd packages/apps/cross/qt
uv run python scripts/capture_screenshots.py
```

Do not hand-edit generated screenshots.

## Demo script

1. Launch the desktop app with synthetic telemetry.
2. Start a session and select a session type.
3. Show raw traces, quality gates, trends, and heatmaps.
4. Add markers and notes.
5. Run a spectral check-in.
6. Export the session.
7. Open Review, inspect archive metadata and baseline comparison.
8. Replay the exported CSV.
9. Toggle light/dark themes and compact layout.
10. Show artifact-state screenshots and explain missing-value behavior.
