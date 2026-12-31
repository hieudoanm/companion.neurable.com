# 05 — Data model

## Stream shape

| Object         | Shape/type                                   | Notes                                                           |
| -------------- | -------------------------------------------- | --------------------------------------------------------------- |
| `StreamConfig` | frozen dataclass                             | `sampling_rate=500`, `chunk_size=50`, neutral 12-channel labels |
| source chunk   | `(samples, channels)` float32                | source edge contract                                            |
| `RingBuffer`   | `(channels, capacity)` float32               | bounded, channel-major                                          |
| metrics window | `(channels, window_samples)` float32/float64 | copied before analysis                                          |

Neutral labels are `L1..L6` and `R1..R6`. They do not assert a proprietary or
standard clinical electrode montage.

## Frequency bands

| Band  | Range    |
| ----- | -------- |
| delta | 1–4 Hz   |
| theta | 4–8 Hz   |
| alpha | 8–13 Hz  |
| beta  | 13–30 Hz |
| gamma | 30–45 Hz |

Power is relative within the 1–45 Hz analysis set after mean-centering and a
Hann taper.

## Metric snapshot

`MetricsSnapshot` contains focus/load/sleepiness heuristic values, alpha peak,
mean band power, per-channel band power, quality, reportable state, and warnings.
`display_metrics()` intentionally returns `None` when quality is insufficient.

## Quality snapshot

`QualitySnapshot` contains score, flatline channels, high-amplitude channels,
artifact ratio, and mean peak-to-peak amplitude. Thresholds are documented in
[08 — Quality and science](08-quality-and-science.md).

## Event model

Each event has wall-clock timestamp, session-relative seconds, name, optional
value, and source (`manual`, `session`, `check-in`, `system`, or `replay`).
Events are serialized newest-last in files and newest-first in the UI.

## Session archive

An export directory is a self-contained local archive:

```text
YYYYMMDD-HHMMSS/
  eeg.csv          # time_s plus sample-major channel columns
  metrics.json     # final MetricsSnapshot
  events.json      # timestamped annotations and system events
  notes.txt        # operator-authored plain-text notes
  checkin.json     # latest check-in when available
  session.json     # manifest/provenance
```

## Manifest schema (`neurable-companion-session/v1`)

Required keys:

- `format`
- `source`
- `sampling_rate`
- `channels`
- `sample_count`
- `samples_csv`
- `metrics_json`
- `units`
- `guardrail`

Optional keys include `session_type`, `event_count`, `elapsed_seconds`,
`notes_file`, `events_json`, `checkin_json`, `created_at`, `software_version`,
`seed`, `analysis_window_seconds`, `artifact_sensitivity`, and
`session_target_minutes`.

## Application settings

Theme preference is persisted through Qt settings. Analysis window length,
artifact sensitivity, and session-duration target are session-local controls
until a durable settings schema is needed; they must never alter
already-exported raw samples.

## Personal baseline

A baseline is derived only from reportable archived check-ins belonging to the
same local archive. It is a transparent mean of prior alpha/band/quality values,
not a clinical norm or population comparison.
