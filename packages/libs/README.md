# packages/libs — libraries

Shared, application-independent libraries. Everything scientific or
hardware-facing lives here so the applications in [`../apps`](../apps/) can
remain thin shells.

| Path                 | Language | Contents                                               |
| -------------------- | -------- | ------------------------------------------------------ |
| [`python/`](python/) | Python   | `neurablecore` — acquisition, metrics, quality, export |

## Rules

- Libraries must not depend on any application package.
- Signal processing and dose/state logic is pure Python/NumPy, deterministic
  where seeded, and unit-tested without a display or device.
- Hardware-specific ingestion implements the shared non-blocking `read()`
  acquisition contract so synthetic and real streams are interchangeable.
