import numpy as np

from neurable_companion.core.display import channel_display_series, channel_quality_model


def test_channel_display_series_normalizes_selected_channels() -> None:
    window = np.zeros((12, 500), dtype=np.float32)
    for index in range(12):
        window[index] = np.sin(np.linspace(0, 8 * np.pi, 500)) * (index + 1)

    series = channel_display_series(window, samples=100)

    assert len(series) == 6
    assert all(len(row) == 100 for row in series)
    assert all(max(row) <= 1.0 and min(row) >= -1.0 for row in series)


def test_channel_quality_model_marks_operator_states() -> None:
    window = np.ones((2, 100), dtype=np.float32)
    window[1] = np.linspace(-100, 100, 100)

    model = channel_quality_model(window, ("L1", "R1"), ("L1",), ("R1",))

    assert model[0]["state"] == "flatline"
    assert model[1]["state"] == "artifact"
    assert model[1]["peakToPeak"] > 150


def test_time_channel_and_band_heatmaps_are_bounded() -> None:
    window = np.random.default_rng(3).normal(size=(12, 500)).astype(np.float32)
    raw = channel_display_series(window)
    assert raw

    from neurable_companion.core.display import band_power_heatmap, time_channel_heatmap

    heatmap = time_channel_heatmap(window, columns=32)
    assert len(heatmap) == 12
    assert len(heatmap[0]) == 32
    assert all(0.0 <= value <= 1.0 for row in heatmap for value in row)

    bands = {
        band: {f"L{index}": float(index) for index in range(1, 7)}
        for band in ("delta", "theta", "alpha", "beta", "gamma")
    }
    band_heatmap = band_power_heatmap(bands)
    assert len(band_heatmap) == 5
    assert band_heatmap[0][0] == 0.0
    assert band_heatmap[0][-1] == 1.0
