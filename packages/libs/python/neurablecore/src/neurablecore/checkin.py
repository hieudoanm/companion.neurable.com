"""Resting-state check-in primitives."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import numpy as np

from neurablecore.metrics import QualitySnapshot, compute_metrics
from neurablecore.stream import StreamConfig


@dataclass(frozen=True)
class RestingCheckin:
    """Transparent one-minute-style resting-state summary.

    This is not a Brain Age, Brain Battery, Speed, clinical, diagnostic, or
    vendor-validated cognitive measurement. It is an inspectable quality-gated
    spectral summary intended for local experimentation.
    """

    duration_seconds: float
    sample_count: int
    sampling_rate: int
    alpha_peak_frequency: float | None
    band_power: dict[str, float]
    quality: QualitySnapshot
    reportable: bool
    warnings: tuple[str, ...]

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


def evaluate_check_in(samples: np.ndarray, config: StreamConfig) -> RestingCheckin:
    """Evaluate a sample-major resting-state capture."""
    data = np.asarray(samples, dtype=np.float32)
    if data.ndim != 2 or data.shape[1] != len(config.channels):
        raise ValueError(
            f"expected samples shaped (n, {len(config.channels)}), got {data.shape}"
        )
    if data.shape[0] == 0:
        raise ValueError("check-in requires at least one sample")

    snapshot = compute_metrics(data.T, config.sampling_rate, config.channels)
    warnings = tuple(dict.fromkeys(("resting-state spectral summary only", *snapshot.warnings)))
    return RestingCheckin(
        duration_seconds=float(data.shape[0] / config.sampling_rate),
        sample_count=int(data.shape[0]),
        sampling_rate=config.sampling_rate,
        alpha_peak_frequency=snapshot.alpha_peak_frequency,
        band_power=snapshot.band_power,
        quality=snapshot.quality,
        reportable=snapshot.reportable,
        warnings=warnings,
    )
