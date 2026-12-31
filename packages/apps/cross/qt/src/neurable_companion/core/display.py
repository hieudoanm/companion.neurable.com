"""Display-oriented transformations kept separate from scientific computation."""

from __future__ import annotations

import numpy as np


def channel_display_series(
    window: np.ndarray,
    *,
    samples: int = 180,
    channel_indices: tuple[int, ...] = (0, 2, 4, 6, 8, 10),
) -> list[list[float]]:
    """Downsample and normalize selected channel-major EEG rows for QML drawing."""
    data = np.asarray(window, dtype=np.float32)
    if data.ndim != 2 or data.shape[0] == 0 or data.shape[1] < 2:
        return []
    rows: list[list[float]] = []
    for index in channel_indices:
        if index >= data.shape[0]:
            continue
        series = data[index, -min(samples, data.shape[1]) :]
        if len(series) < 2:
            continue
        centered = series - float(np.mean(series))
        scale = float(np.max(np.abs(centered)))
        normalized = centered / scale if scale > 1e-6 else centered * 0.0
        rows.append([float(value) for value in normalized])
    return rows


def channel_quality_model(
    window: np.ndarray,
    channel_names: tuple[str, ...],
    flatline: tuple[str, ...],
    high_amplitude: tuple[str, ...],
) -> list[dict[str, object]]:
    """Build a per-channel operator view from simple amplitude diagnostics."""
    data = np.asarray(window, dtype=np.float32)
    model: list[dict[str, object]] = []
    if data.ndim != 2:
        return model
    for index, name in enumerate(channel_names[: data.shape[0]]):
        row = data[index]
        ptp = float(np.ptp(row)) if len(row) else 0.0
        if name in flatline:
            state = "flatline"
        elif name in high_amplitude:
            state = "artifact"
        elif ptp < 1.0:
            state = "quiet"
        else:
            state = "ok"
        model.append({"name": name, "peakToPeak": ptp, "state": state})
    return model
