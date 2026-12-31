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
