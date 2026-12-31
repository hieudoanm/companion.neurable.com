"""Local CSV/JSON export helpers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np

from neurablecore.metrics import MetricsSnapshot
from neurablecore.stream import StreamConfig


def write_samples_csv(
    path: str | Path,
    samples: np.ndarray,
    config: StreamConfig,
) -> Path:
    """Write sample-major EEG data with a time column and channel labels."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    data = np.asarray(samples, dtype=np.float32)
    if data.ndim != 2 or data.shape[1] != len(config.channels):
        raise ValueError(
            f"expected samples shaped (n, {len(config.channels)}), got {data.shape}"
        )
    time = np.arange(data.shape[0], dtype=np.float64) / config.sampling_rate
    table = np.column_stack([time, data])
    header = "time_s," + ",".join(config.channels)
    np.savetxt(output, table, delimiter=",", header=header, comments="", fmt="%.6f")
    return output


def write_metrics_json(path: str | Path, snapshot: MetricsSnapshot) -> Path:
    """Write a metrics snapshot as stable, human-readable JSON."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(snapshot.as_dict(), indent=2, sort_keys=True) + "\n")
    return output


def write_session_manifest(
    path: str | Path,
    *,
    samples_path: Path,
    metrics_path: Path,
    sample_count: int,
    config: StreamConfig,
    extra: dict[str, Any] | None = None,
) -> Path:
    """Write provenance for a local simulated or recorded session."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    payload: dict[str, Any] = {
        "format": "neurable-companion-session/v1",
        "source": "synthetic",
        "sampling_rate": config.sampling_rate,
        "channels": list(config.channels),
        "sample_count": sample_count,
        "samples_csv": samples_path.name,
        "metrics_json": metrics_path.name,
        "units": "microvolts-shaped synthetic units",
        "guardrail": "synthetic development data; not a biological or cognitive measurement",
    }
    if extra:
        payload.update(extra)
    output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    return output


def write_events_json(path: str | Path, events: list[dict[str, Any]]) -> Path:
    """Write ordered session events as stable JSON."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(events, indent=2, sort_keys=True) + "\n")
    return output


def write_notes_txt(path: str | Path, notes: str) -> Path:
    """Write operator-authored session notes as plain UTF-8 text."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(notes.rstrip() + "\n")
    return output


def write_checkin_json(path: str | Path, payload: dict[str, Any]) -> Path:
    """Write a check-in summary and optional personal baseline comparison."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    return output
