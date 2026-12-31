import numpy as np

from neurablecore.stream import CHANNELS, RingBuffer, StreamConfig, SyntheticNeurableEEG


def test_channel_model_matches_public_research_shape() -> None:
    config = StreamConfig()
    assert len(config.channels) == 12
    assert config.sampling_rate == 500
    assert config.channels == CHANNELS
    assert not {"AF3", "Fz", "O1"}.intersection(config.channels)


def test_synthetic_stream_shape_and_determinism() -> None:
    config = StreamConfig(chunk_size=25)
    first = SyntheticNeurableEEG(config=config, seed=3)
    second = SyntheticNeurableEEG(config=config, seed=3)

    first_chunk = first.read()
    second_chunk = second.read()

    assert first_chunk.shape == (25, 12)
    np.testing.assert_array_equal(first_chunk, second_chunk)
    assert np.isfinite(first_chunk).all()


def test_ring_buffer_keeps_latest_channel_major_window() -> None:
    buffer = RingBuffer(capacity=6, channels=2)
    buffer.append(np.arange(8, dtype=np.float32).reshape(4, 2))
    buffer.append(np.arange(8, 14, dtype=np.float32).reshape(3, 2))

    window = buffer.window(5)

    assert window.shape == (2, 5)
    assert window[:, -1].tolist() == [12.0, 13.0]
