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


def time_channel_heatmap(window: np.ndarray, *, columns: int = 64) -> list[list[float]]:
    """Reduce a channel-major raw window into a bounded amplitude heatmap."""
    data = np.asarray(window, dtype=np.float32)
    if data.ndim != 2 or data.shape[0] == 0 or data.shape[1] < 2:
        return []
    columns = max(4, min(columns, data.shape[1]))
    edges = np.linspace(0, data.shape[1], columns + 1).astype(int)
    rows: list[list[float]] = []
    for row in data:
        values = []
        for index in range(columns):
            start, end = int(edges[index]), int(edges[index + 1])
            segment = row[start : max(end, start + 1)]
            values.append(float(np.sqrt(np.mean(segment**2))))
        scale = max(float(np.percentile(values, 90)), 1e-6)
        rows.append([float(np.clip(value / scale, 0.0, 1.0)) for value in values])
    return rows


def band_power_heatmap(
    channel_band_power: dict[str, dict[str, float]],
    bands: tuple[str, ...] = ("delta", "theta", "alpha", "beta", "gamma"),
) -> list[list[float]]:
    """Normalize per-channel band power into rows suitable for a QML heatmap."""
    rows: list[list[float]] = []
    for band in bands:
        values = [float(value) for value in channel_band_power.get(band, {}).values()]
        if not values:
            continue
        high = max(values)
        low = min(values)
        span = high - low
        if span <= 1e-9:
            rows.append([0.5 for _ in values])
        else:
            rows.append([float((value - low) / span) for value in values])
    return rows
