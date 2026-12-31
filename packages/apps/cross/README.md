# packages/apps/cross — cross-platform applications

Applications that ship across desktop platforms from a single codebase.

| Path         | Framework             | Application                            |
| ------------ | --------------------- | -------------------------------------- |
| [`qt/`](qt/) | PySide6 + QtQuick/QML | Neurable Companion desktop workstation |

## qt — desktop workstation

The Qt application is the primary product surface: it streams 12-channel
500 Hz EEG at the public Research Kit shape (deterministic synthetic telemetry
by default, optional LSL input), visualizes raw traces and spectral state
heuristics, exposes signal-quality gates, records manual session markers, and
exports local CSV/JSON sessions.

Key rules (see `qt/AGENTS.md` for the full set):

- Scientific logic belongs to `neurablecore`; QML stays presentational.
- Potentially blocking source initialization and export work runs behind the
  controller worker boundary, never on the GUI thread.
- Deterministic screenshots in `qt/screenshots/` are regenerated with
  `uv run python scripts/capture_screenshots.py`, not hand-edited.
