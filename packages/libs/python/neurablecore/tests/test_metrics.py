import numpy as np

from neurablecore.metrics import MIN_REPORTABLE_QUALITY, band_power_matrix, compute_metrics
from neurablecore.stream import StreamConfig, SyntheticNeurableEEG


def _window(seconds: float = 4.0) -> tuple[np.ndarray, StreamConfig]:
    config = StreamConfig()
    stream = SyntheticNeurableEEG(config=config, seed=17)
    chunks = [stream.read() for _ in range(int(seconds * config.sampling_rate / config.chunk_size))]
    return np.concatenate(chunks, axis=0).T, config


def test_relative_band_power_sums_to_one() -> None:
    window, config = _window()
    matrix = band_power_matrix(window, config.sampling_rate)

    total = sum(matrix.values())

    assert set(matrix) == {"delta", "theta", "alpha", "beta", "gamma"}
    np.testing.assert_allclose(total, np.ones(12), atol=1e-6)


def test_synthetic_metrics_are_reportable_and_alpha_peak_is_in_alpha_range() -> None:
    window, config = _window()
    snapshot = compute_metrics(window, config.sampling_rate, config.channels)

    assert snapshot.quality.score >= MIN_REPORTABLE_QUALITY
    assert snapshot.reportable
    assert snapshot.display_metrics()["focus"] is not None
    assert snapshot.alpha_peak_frequency is not None
    assert 7.0 <= snapshot.alpha_peak_frequency <= 14.0
    assert 0.0 <= snapshot.focus <= 100.0
    assert 0.0 <= snapshot.load <= 100.0
    assert 0.0 <= snapshot.sleepiness <= 100.0


def test_flatline_channels_are_not_reportable() -> None:
    window, config = _window()
    flat = np.zeros_like(window)
    snapshot = compute_metrics(flat, config.sampling_rate, config.channels)

    assert not snapshot.reportable
    assert snapshot.quality.score < MIN_REPORTABLE_QUALITY
    assert snapshot.display_metrics() == {"focus": None, "load": None, "sleepiness": None}
    assert len(snapshot.quality.flatline_channels) == 12
