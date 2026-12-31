# AGENTS.md — neurablecore

Pure Python/NumPy library: local-first acquisition, quality, metric, and
export primitives for 12-channel headphone-shaped EEG. Shared by the Qt
workstation and the CLI; see the root [`AGENTS.md`](../../../../AGENTS.md).

## Layout

- `src/neurablecore/stream.py` — acquisition boundary (`read()` contract),
  `RingBuffer`, deterministic `SyntheticNeurableEEG`, optional `LSLStream`
  (extra `lsl` → `pylsl`)
- `src/neurablecore/metrics.py` — spectral band powers, `QualitySnapshot`,
  experimental state heuristics (`MetricsSnapshot`)
- `src/neurablecore/checkin.py` — one-minute resting-state check-in evaluation
- `src/neurablecore/export.py` — local CSV/JSON writers (samples, metrics,
  session manifests)
- `src/neurablecore/cli.py` — `neurable-companion` entry point (`simulate`,
  `check-in`)
- `tests/` — pytest suite, one file per module

## Commands

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run neurable-companion simulate --seconds 2 --output /tmp/neurable-session.csv
```

## Conventions

- Pure library: NumPy is the only hard dependency. No Qt, no application
  imports, no network requirements.
- The acquisition contract is a non-blocking `read()`; real hardware and LSL
  adapters must implement it exactly so synthetic and live streams are
  interchangeable downstream.
- Synthetic telemetry is deterministic when seeded — tests rely on this.
- Heuristic names and fields must keep their experimental status explicit;
  never rename them toward medical, diagnostic, productivity, or
  vendor-validated claims.
- Dependencies are pinned exactly in `pyproject.toml`; `uv.lock` is committed.

## Validation

`uv run pytest` and `uv run ruff check .` clean before committing.
