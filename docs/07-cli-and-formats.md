# 07 — CLI and formats

## Commands

```bash
cd packages/libs/python/neurablecore
uv run neurable-companion simulate --seconds 10 --output /tmp/session.csv
uv run neurable-companion check-in --seconds 60 --output /tmp/checkin.json
uv run neurable-companion validate-csv /path/to/eeg.csv
```

## CSV sample format

- Header row: `time_s,L1..L6,R1..R6` exactly in configured order.
- One row per sample; `time_s` is seconds since the start of the exported capture.
- Numeric float values in microvolts-shaped units.
- The fixed sampling rate must match the spacing of `time_s`; replay validation
  rejects inconsistent or non-monotonic sample times.

## JSON formats

- `metrics.json` — complete `MetricsSnapshot` plus display metrics.
- `events.json` — ordered event objects.
- `checkin.json` — duration, samples, alpha peak, bands, quality, reportability,
  warnings, and optional baseline comparison.
- `session.json` — provenance manifest tying files together.

## Compatibility rules

Readers must validate:

1. expected channel count and labels;
2. finite numeric values;
3. at least one sample;
4. monotonic row count consistency;
5. manifest format identifier when present.

Invalid files must not be partially replayed as if valid.

## CLI acceptance criteria

- `simulate` writes samples, metrics, and manifest in one invocation.
- `check-in` writes machine-readable JSON when `--output` is supplied.
- `validate-csv` exits zero for compatible files and non-zero with a concise
  error for incompatible files.
