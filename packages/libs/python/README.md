# packages/libs/python — Python libraries

| Path                             | Package        | Purpose                                                                                     |
| -------------------------------- | -------------- | ------------------------------------------------------------------------------------------- |
| [`neurablecore/`](neurablecore/) | `neurablecore` | Local-first acquisition, quality, metric and export primitives for 12-channel headphone EEG |

## Tooling

Each library is a standalone `uv` project (hatchling build, pytest, ruff,
explicit type annotations) with its own `uv.lock`:

```bash
cd neurablecore
uv sync --group dev
uv run pytest
uv run ruff check .
```

## Conventions

- NumPy-only signal logic; no GUI, Qt, or application imports.
- Public data shapes follow the public Research Kit shape (12 channels,
  500 Hz) so downstream tools stay hardware-neutral.
- Heuristic outputs carry their experimental status in type and field naming —
  callers must not rebrand them as validated metrics.
