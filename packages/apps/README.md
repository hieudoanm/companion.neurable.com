# packages/apps — applications

User-facing applications for Neurable Companion, organized by platform family.
Each application is a thin shell over the shared scientific core in
[`../libs/python/neurablecore`](../libs/python/neurablecore/) — acquisition,
metrics, quality gates and export logic live in the library, never in the UI.

| Path               | Platform family        | Status |
| ------------------ | ---------------------- | ------ |
| [`cross/`](cross/) | Cross-platform desktop | Active |

## Product contract every shell must keep

- **Local-first** — no accounts, cloud sync, telemetry, or required network.
- **Honest science** — spectral focus/load/sleepiness displays are transparent
  experimental heuristics, never presented as medical measurements, diagnoses,
  productivity scores, thought decoding, or vendor-validated Neurable metrics.
- **Hardware-neutral acquisition** — real devices (LSL, future BLE adapters)
  implement the same non-blocking `read()` boundary as the synthetic stream.
- **Exportable provenance** — sessions export to local CSV/JSON; raw data is
  immutable and derived caches must be regenerable.

New platform shells belong in a `<platform-family>/` directory here and must
reuse `neurablecore` rather than reimplementing signal logic.
