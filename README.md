# Neurable Companion

**Neurable Companion** is an independent, open-source, local-first EEG companion and research workstation inspired by the public capabilities of Neurable One and the announced Neurable Research Kit.

The project starts from the product surface described in Neurable's public FAQ — 12-channel dry-electrode EEG, live focus sessions, one-minute check-ins, signal-quality feedback, longitudinal trends, raw 500 Hz research access, Lab Streaming Layer interoperability, and CSV export — while keeping the implementation inspectable, portable, and explicit about scientific limits.

Neurable Companion is independent community software. It is **not affiliated with or endorsed by Neurable**, does not include proprietary Neurable models or firmware, does not decode thoughts, and does not make medical, diagnostic, or vendor-validated cognitive-metric claims.

## Product direction

| Public Neurable capability  | Neurable Companion implementation direction                                                                    | Status                 |
| --------------------------- | -------------------------------------------------------------------------------------------------------------- | ---------------------- |
| Neurable One focus sessions | Local session recorder with live focus-style heuristic, signal quality, annotations, and session review        | Foundation             |
| One-minute brain check-in   | Reproducible resting-state summary with alpha peak, band power, quality gates, and trend export                | Foundation             |
| Research Kit raw EEG        | Hardware-neutral 12-channel 500 Hz acquisition boundary, synthetic stream, CSV export, future LSL/BLE adapters | Foundation             |
| Consumer app trends         | Local archive inventory, personal baseline comparison, and open exports rather than an account-bound cloud     | Implemented foundation |
| Audio feedback              | Open session event model that can trigger local sounds or external automation when attention dips              | Planned                |
| Desktop research software   | Cross-platform PySide6/QML workstation UI using the same Python scientific core                                | Implemented foundation |

## Repository layout

```text
packages/
  apps/cross/qt/            # PySide6/QtQuick desktop companion workstation
  landing/                  # static Next.js product and documentation site
  libs/python/neurablecore/ # pure Python acquisition, metrics, quality, export
docs/                       # public-source research and architecture notes
assets/                     # branding sources
scripts/                    # development utilities
```

## Quick start

### Landing site

```bash
pnpm install
pnpm dev
```

Validation:

```bash
pnpm lint
pnpm typecheck
pnpm test
pnpm build
```

### Desktop companion

```bash
cd packages/apps/cross/qt
uv sync --python 3.12 --group dev
uv run pytest
uv run ruff check .
uv run neurable-companion-qt
```

For a headless smoke test:

```bash
QT_QPA_PLATFORM=offscreen uv run python -m neurable_companion --smoke
```

### Python scientific core

```bash
cd packages/libs/python/neurablecore
uv sync --group dev
uv run pytest
uv run ruff check .
uv run neurable-companion simulate --seconds 2 --output /tmp/neurable-session.csv
```

The simulator emits a deterministic 12-channel, 500 Hz, Neurable-One-shaped synthetic EEG stream. It is intended for development and testing only; it is not a biological signal and must not be interpreted as a cognitive measurement. The desktop also replays validated companion CSV exports, archives explicit local sessions, compares check-ins against personal baselines, summarizes 7/30/90-day local trends, supports optional session-duration targets, renders time/channel and band-power heatmaps, and exports notes, events, metrics, and provenance as ordinary local files.

## Visual references

Generated Qt desktop references live in [`packages/apps/cross/qt/screenshots/`](packages/apps/cross/qt/screenshots/). The gallery covers Live, Analysis, Quality, Review, Settings, compact layouts, replay, artifact, event, check-in, dark, and light states. Regenerate it with:

```bash
cd packages/apps/cross/qt
uv run python scripts/capture_screenshots.py
```

## Scientific and privacy guardrails

- EEG measures population-level electrical activity; this project must not claim to read thoughts, words, images, or emotions.
- Focus, load, stress, sleepiness, and similar outputs are transparent heuristics unless individually validated.
- Signal quality and artifact rejection are first-class output. Missing or low-quality data should remain missing rather than being replaced by confident-looking numbers.
- Raw data, derived metrics, session annotations, and exports stay local by default.
- Cloud synchronization, if added later, must be optional, encrypted, and deletion-friendly.
- Hardware adapters must account for the real constraints visible in Neurable's public engineering roles: BLE wearables, embedded memory/power limits, sensor noise, biopotential ADC behavior, and testability.

## Learnings incorporated from public Neurable material

See [`docs/product-research.md`](docs/product-research.md) for the detailed source-grounded notes. The short version:

1. The consumer product loop is **check-in → focus session → feedback → trend**.
2. The research product loop is **acquire raw EEG → assess quality → stream/record → export/openly integrate**.
3. The engineering stack spans **embedded C/C++, ARM microcontrollers, BLE SoCs, biopotential ADCs, DSP, Python/Bash automation, cloud/security/compliance review**.
4. Trust depends on conservative claims, visible data quality, user control, deletion, and interoperability.
