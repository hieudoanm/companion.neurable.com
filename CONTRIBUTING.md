# Contributing to companion.neurable.com

## Setup

```bash
pnpm install
pnpm dev                                        # landing on :3000
cd packages/libs/python/neurablecore && uv sync --group dev
cd packages/apps/cross/qt && uv sync --python 3.12 --group dev
```

## Workflow

- Branch from `master`; keep changes scoped.
- `pnpm exec lint-staged` runs on pre-commit (prettier); commitlint enforces
  Conventional Commits on commit-msg.
- Run the gates before pushing:

```bash
pnpm lint && pnpm typecheck && pnpm test && pnpm build
cd packages/libs/python/neurablecore && uv run pytest && uv run ruff check .
cd packages/apps/cross/qt && uv run pytest && uv run ruff check .
```

## Conventions

- The landing is a static export: no API routes, server actions, or runtime
  backend. Production `basePath`/`assetPrefix` is `/companion.neurable.com`.
- Scientific logic lives in `neurablecore`; the Qt app shell and landing stay
  presentational.
- Hardware-specific ingestion must implement the same non-blocking `read()`
  acquisition boundary as synthetic telemetry.
- Heuristic focus/load/sleepiness estimates are never medical measurements,
  diagnoses, or vendor-validated metrics — keep the disclaimer language intact.
- After changing branding SVGs in `assets/branding/svg/`, run
  `assets/svg-to-png.sh` and `assets/sync-assets.sh` and commit the
  regenerated PNGs and synced public assets.
- Neurable Companion is independent community software, not affiliated with
  or endorsed by Neurable — no copied trademarks, artwork, or product copy.

## Releasing

The landing deploys continuously to GitHub Pages via `ci-landing.yaml` on
pushes to `master` that touch `packages/landing`.
