"""Transparent spectral quality and experimental EEG state heuristics."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

import numpy as np

BANDS = {
    "delta": (1.0, 4.0),
    "theta": (4.0, 8.0),
    "alpha": (8.0, 13.0),
    "beta": (13.0, 30.0),
    "gamma": (30.0, 45.0),
}
ALPHA_PEAK_RANGE = (7.0, 14.0)
MIN_REPORTABLE_QUALITY = 0.55


@dataclass(frozen=True)
class QualitySnapshot:
    """Artifact and usability summary for a window of EEG."""

    score: float
    flatline_channels: tuple[str, ...]
    high_amplitude_channels: tuple[str, ...]
    artifact_ratio: float
    mean_peak_to_peak_uv: float


@dataclass(frozen=True)
class MetricsSnapshot:
    """Experimental, explainable spectral metrics.

    These are transparent heuristics for software development and research
    review. They are not vendor-validated Neurable metrics, medical measurements,
    diagnoses, productivity scores, or thought decoding.
    """

    focus: float
    load: float
    sleepiness: float
    alpha_peak_frequency: float | None
    band_power: dict[str, float]
    channel_band_power: dict[str, dict[str, float]]
    quality: QualitySnapshot
    reportable: bool
    warnings: tuple[str, ...] = field(default_factory=tuple)

    def display_metrics(self) -> dict[str, float | None]:
        """Return user-facing values, suppressing metrics when quality is insufficient."""
        if not self.reportable:
            return {"focus": None, "load": None, "sleepiness": None}
        return {
            "focus": self.focus,
            "load": self.load,
            "sleepiness": self.sleepiness,
        }

    def as_dict(self) -> dict[str, Any]:
        """Serialize the snapshot into JSON-compatible primitives."""
        data = asdict(self)
        data["display_metrics"] = self.display_metrics()
        return data


def _psd_matrix(window: np.ndarray, sampling_rate: int) -> tuple[np.ndarray, np.ndarray]:
    x = np.asarray(window, dtype=np.float64)
    if x.ndim != 2 or x.shape[1] < 16:
        channels = x.shape[0] if x.ndim == 2 else 0
        return np.asarray([]), np.zeros((channels, 0))
    x = x - x.mean(axis=1, keepdims=True)
    taper = np.hanning(x.shape[1])
    spectrum = np.fft.rfft(x * taper, axis=1)
    frequencies = np.fft.rfftfreq(x.shape[1], d=1.0 / sampling_rate)
    power = (np.abs(spectrum) ** 2) / max(float(np.sum(taper**2)), 1.0)
    return frequencies, power


def band_power_matrix(window: np.ndarray, sampling_rate: int) -> dict[str, np.ndarray]:
    """Compute relative band power for a channel-major EEG window."""
    frequencies, power = _psd_matrix(window, sampling_rate)
    channel_count = power.shape[0]
    if frequencies.size == 0:
        return {name: np.zeros(channel_count) for name in BANDS}

    total = np.zeros(channel_count)
    absolute: dict[str, np.ndarray] = {}
    for name, (low, high) in BANDS.items():
        mask = (frequencies >= low) & (frequencies < high)
        absolute[name] = power[:, mask].sum(axis=1)
        total += absolute[name]

    return {
        name: np.divide(values, total, out=np.zeros_like(values), where=total > 0)
        for name, values in absolute.items()
    }


def estimate_quality(
    window: np.ndarray,
    channel_names: tuple[str, ...] | list[str] | None = None,
    *,
    sensitivity: float = 1.0,
) -> QualitySnapshot:
    """Estimate acquisition quality from simple, inspectable artifact rules."""
    x = np.asarray(window, dtype=np.float64)
    if x.ndim != 2 or x.shape[1] == 0:
        return QualitySnapshot(0.0, (), (), 1.0, 0.0)

    sensitivity = float(np.clip(sensitivity, 0.5, 2.0))
    names = tuple(channel_names or [f"ch{index}" for index in range(x.shape[0])])
    std = x.std(axis=1)
    peak_to_peak = np.ptp(x, axis=1)
    flatline = tuple(names[index] for index in np.flatnonzero(std < 0.35))
    high_amplitude = tuple(
        names[index]
        for index in np.flatnonzero(
            (peak_to_peak > 180.0 / sensitivity) | (std > 80.0 / sensitivity)
        )
    )

    centered = x - x.mean(axis=1, keepdims=True)
    threshold = np.maximum(
        (6.0 / sensitivity) * centered.std(axis=1, keepdims=True), 45.0 / sensitivity
    )
    artifact_ratio = float(np.mean(np.abs(centered) > threshold))
    mean_peak_to_peak = float(np.mean(peak_to_peak))

    penalty = 0.55 * (len(flatline) / x.shape[0])
    penalty += 0.65 * (len(high_amplitude) / x.shape[0])
    penalty += min(0.35, artifact_ratio * 3.0)
    score = float(np.clip(1.0 - penalty, 0.0, 1.0))
    return QualitySnapshot(score, flatline, high_amplitude, artifact_ratio, mean_peak_to_peak)


def _scaled_ratio(numerator: float, denominator: float) -> float:
    ratio = numerator / max(denominator, 1e-9)
    return float(np.clip(100.0 * ratio / (ratio + 1.0), 0.0, 100.0))


def individual_alpha_peak(
    window: np.ndarray, sampling_rate: int, quality: QualitySnapshot
) -> float | None:
    """Estimate the strongest alpha rhythm, or return None when evidence is weak."""
    if quality.score < 0.25:
        return None
    frequencies, power = _psd_matrix(window, sampling_rate)
    if frequencies.size == 0:
        return None
    low, high = ALPHA_PEAK_RANGE
    mask = (frequencies >= low) & (frequencies <= high)
    if not np.any(mask):
        return None
    mean_power = power.mean(axis=0)
    band_power = mean_power[mask]
    band_frequencies = frequencies[mask]
    peak_index = int(np.argmax(band_power))
    if band_power[peak_index] <= 0:
        return None
    return float(band_frequencies[peak_index])


def compute_metrics(
    window: np.ndarray,
    sampling_rate: int,
    channel_names: tuple[str, ...] | list[str] | None = None,
    *,
    artifact_sensitivity: float = 1.0,
) -> MetricsSnapshot:
    """Compute spectral state heuristics for a channel-major EEG window."""
    matrix = band_power_matrix(window, sampling_rate)
    names = tuple(
        channel_names
        or [f"ch{index}" for index in range(len(next(iter(matrix.values()))))]
    )
    channel_band_power = {
        name: {channel: float(matrix[name][index]) for index, channel in enumerate(names)}
        for name in BANDS
    }
    mean_power = {name: float(np.mean(values)) for name, values in matrix.items()}
    quality = estimate_quality(window, names, sensitivity=artifact_sensitivity)

    alpha = mean_power["alpha"]
    beta = mean_power["beta"]
    theta = mean_power["theta"]
    delta = mean_power["delta"]
    gamma = mean_power["gamma"]

    # Monotonic ratio scalings are deliberately simple and inspectable. They
    # provide useful development signals without pretending to be proprietary or
    # clinically validated cognitive constructs.
    focus = _scaled_ratio(beta + 0.35 * gamma, alpha + theta)
    load = _scaled_ratio(theta + 0.25 * gamma, alpha + 0.2 * beta)
    sleepiness = _scaled_ratio(delta + theta, alpha + beta + gamma)
    apf = individual_alpha_peak(window, sampling_rate, quality)

    warnings: list[str] = []
    if quality.flatline_channels:
        warnings.append("flatline or disconnected channel suspected")
    if quality.high_amplitude_channels:
        warnings.append("movement, contact, or electrical artifact suspected")
    if quality.score < MIN_REPORTABLE_QUALITY:
        warnings.append("insufficient clean signal for reportable metrics")

    reportable = bool(quality.score >= MIN_REPORTABLE_QUALITY and len(window[0]) >= sampling_rate)
    return MetricsSnapshot(
        focus=focus,
        load=load,
        sleepiness=sleepiness,
        alpha_peak_frequency=apf,
        band_power=mean_power,
        channel_band_power=channel_band_power,
        quality=quality,
        reportable=reportable,
        warnings=tuple(warnings),
    )
