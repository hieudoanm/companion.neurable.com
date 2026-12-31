# 04 — Architecture

## Repository layout

```text
packages/
  apps/cross/qt/            # PySide6 + QtQuick desktop workstation
    src/neurable_companion/
      core/                 # Qt-independent display/event/session utilities
      controllers/          # QObject bridges and theme state
      qml/                  # UI shell, pages, reusable components
      app.py                # engine wiring
    scripts/                # deterministic screenshot capture
    tests/                  # pytest + pytest-qt offscreen tests
  landing/                  # static Next.js product/docs site
  libs/python/neurablecore/ # pure Python/NumPy scientific core
docs/                       # this specification series
assets/                     # branding sources
scripts/                    # development helpers
```

## Layering rule

```text
QML pages/components
        │ context properties only
        ▼
SessionController / ThemeController
        │ bounded windows, worker bridge
        ▼
neurablecore metrics/check-in/export
        │ pure NumPy/dataclasses
        ▼
stream adapters: synthetic / replay / LSL / future hardware
```

Scientific logic must not move into QML. Qt types must not move into
`neurablecore`. Acquisition code must not write exports directly. Export code
must not know about QWidget/QML objects.

## Runtime threading

- The GUI thread owns QML, controller properties, ring-buffer access, and metric
  updates over bounded windows.
- Potentially blocking operations — LSL resolution, archive scanning, replay
  loading, and export writes — run behind the controller worker boundary and
  return through a Qt signal.
- Acquisition `read()` contracts are non-blocking. Empty chunks are valid and
  must not pause the UI.
- No operation may mutate controller state directly from a worker thread.

## Data flow

1. A source emits sample-major chunks `(samples, channels)`.
2. The controller appends them to a channel-major ring buffer.
3. A bounded window is passed to pure metrics functions.
4. Metrics and quality produce immutable snapshots.
5. Controller converts snapshots into QML-friendly list/dict models.
6. QML renders without recalculating scientific values.
7. Explicit export freezes a bounded copy plus events/notes/manifest metadata.

## Landing architecture

The landing is a static-export Next.js application. It documents the actual
implementation and embeds/links generated desktop screenshots. It has no backend,
API routes, server actions, telemetry, or runtime data dependency.

## Failure architecture

- Missing source: status explains how to select synthetic/replay/LSL.
- Empty samples: metrics remain zero/missing and export is refused.
- Low quality: metrics become non-reportable while raw data remains visible.
- Export failure: error text is shown in Settings/Review and no partial success
  is claimed.
- Replay/schema mismatch: operator receives a validation error; the session is
  not silently corrupted.
