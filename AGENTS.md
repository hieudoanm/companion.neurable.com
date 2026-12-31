# AGENTS.md — companion.neurable.com

Independent open-source local-first EEG companion and research workstation
inspired by public Neurable One and Research Kit capabilities.

## Structure

- `packages/apps/cross/qt` — PySide6 + QtQuick/QML desktop application.
- `packages/landing` — static-export Next.js landing site deployed to GitHub Pages.
- `packages/libs/python/neurablecore` — pure Python/NumPy acquisition, metric,
  quality-control, and export foundation.
- `docs/` — product research and architecture notes grounded in public sources.
- `assets/` — branding sources.
- `scripts/` — local development utilities.

## Commands

```bash
pnpm install
pnpm dev
pnpm lint && pnpm typecheck && pnpm test && pnpm build

cd packages/libs/python/neurablecore
uv sync --group dev
uv run pytest
uv run ruff check .
uv run neurable-companion simulate --seconds 2 --output /tmp/neurable-session.csv

cd packages/apps/cross/qt
uv sync --python 3.12 --group dev
uv run pytest
uv run ruff check .
uv run ruff format --check .
QT_QPA_PLATFORM=offscreen uv run python -m neurable_companion --smoke
uv run python scripts/capture_screenshots.py
```

## Conventions

- Static export only for the landing: no API routes, server actions, or runtime backend.
- Production `basePath` and `assetPrefix` are `/companion.neurable.com`.
- Keep acquisition, signal processing, visualization, export, and UI separate.
- Hardware-specific ingestion must implement the same non-blocking `read()` acquisition boundary as synthetic telemetry.
- Do not describe heuristic focus/load/sleepiness estimates as medical measurements, diagnoses, thought decoding, or vendor-validated Neurable metrics.
- Neurable Companion is independent community software and is not affiliated with or endorsed by Neurable.
- Prefer local-first operation, explicit data provenance, exportability, and deletion-friendly storage.
- Conventional Commits. Do not add AI attribution or co-author trailers.

## Validation

```bash
pnpm lint && pnpm typecheck && pnpm test && pnpm build
cd packages/libs/python/neurablecore && uv run pytest && uv run ruff check .
```
