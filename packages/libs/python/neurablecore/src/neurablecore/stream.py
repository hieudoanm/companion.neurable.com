"""EEG acquisition boundary and deterministic headphone-shaped synthetic stream."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

# Neurable does not publish a consumer-facing standard 10-20 montage for the
# ear-cushion sensors. These neutral labels avoid implying a proprietary or
# clinically validated electrode layout.
CHANNELS = tuple(f"L{index}" for index in range(1, 7)) + tuple(
    f"R{index}" for index in range(1, 7)
)


@dataclass(frozen=True)
class StreamConfig:
    """Acquisition settings matching the public Research Kit shape."""

    sampling_rate: int = 500
    chunk_size: int = 50
    channels: tuple[str, ...] = CHANNELS


class RingBuffer:
    """Fixed-size channel-major sample buffer."""

    def __init__(self, capacity: int, channels: int) -> None:
        if capacity <= 0 or channels <= 0:
            raise ValueError("capacity and channels must be positive")
        self._data = np.zeros((channels, capacity), dtype=np.float32)
        self.capacity = capacity

    def append(self, chunk: np.ndarray) -> None:
        """Append a sample-major `(samples, channels)` chunk."""
        chunk = np.asarray(chunk, dtype=np.float32).T
        if chunk.shape[0] != self._data.shape[0]:
            raise ValueError(f"expected {self._data.shape[0]} channels, got {chunk.shape[0]}")
        n = min(chunk.shape[1], self.capacity)
        self._data = np.roll(self._data, -n, axis=1)
        self._data[:, -n:] = chunk[:, -n:]

    def window(self, samples: int) -> np.ndarray:
        """Return the latest channel-major window."""
        samples = min(samples, self.capacity)
        return self._data[:, -samples:].copy()


class SyntheticNeurableEEG:
    """Deterministic 12-channel headphone-EEG simulator.

    The generator creates slow shifts in spectral state so metric and UI code can
    be tested without hardware. It is not a biological signal and must never be
    interpreted as evidence about a person.
    """

    def __init__(self, config: StreamConfig | None = None, seed: int = 11) -> None:
        self.config = config or StreamConfig()
        self.rng = np.random.default_rng(seed)
        self.sample_index = 0
        self.attention_truth = 0.58

    def read(self) -> np.ndarray:
        """Read one non-blocking sample-major chunk shaped `(samples, channels)`."""
        cfg = self.config
        n = cfg.chunk_size
        t = (self.sample_index + np.arange(n)) / cfg.sampling_rate
        self.sample_index += n
        seconds = self.sample_index / cfg.sampling_rate

        slow_drift = 0.5 + 0.5 * np.sin(seconds * 0.073 + 0.4)
        task_switching = 0.5 + 0.5 * np.sin(seconds * 0.021 + 1.3)
        self.attention_truth = float(
            np.clip(0.20 + 0.58 * slow_drift + 0.18 * task_switching, 0.04, 0.97)
        )

        alpha_amp = 0.88 - 0.30 * self.attention_truth
        beta_amp = 0.12 + 0.42 * self.attention_truth
        theta_amp = 0.58 - 0.18 * self.attention_truth
        delta_amp = 0.34
        rows = []
        for index, name in enumerate(cfg.channels):
            left = name.startswith("L")
            lateral_gain = 1.0 + (0.035 if left else -0.015) * np.sin(seconds * 0.05)
            spatial = (1.0 + 0.06 * np.sin(index * 1.31)) * lateral_gain
            alpha = alpha_amp * np.sin(2 * np.pi * 10.1 * t + index * 0.19)
            beta = beta_amp * np.sin(2 * np.pi * 20.4 * t + index * 0.29)
            theta = theta_amp * np.sin(2 * np.pi * 5.7 * t + index * 0.13)
            delta = delta_amp * np.sin(2 * np.pi * 2.2 * t + index * 0.07)
            gamma = 0.07 * np.sin(2 * np.pi * 34.0 * t + index * 0.11)
            noise = self.rng.normal(0, 0.13, n)
            signal = (alpha + beta + theta + delta + gamma + noise) * 11.0 * spatial

            # Occasional short movement/contact artifacts exercise quality gates.
            if self.rng.random() < 0.004:
                signal += self.rng.normal(0, 42, n) * np.hanning(n)
            rows.append(signal)

        return np.asarray(rows, dtype=np.float32).T


class CSVReplayStream:
    """Replay a validated companion CSV through the same acquisition boundary."""

    def __init__(
        self,
        path: str,
        config: StreamConfig | None = None,
        *,
        loop: bool = False,
    ) -> None:
        from neurablecore.io import read_samples_csv

        self.config = config or StreamConfig()
        self.samples = read_samples_csv(
            path,
            self.config.channels,
            self.config.sampling_rate,
        )
        self.loop = loop
        self.position = 0
        self.exhausted = False

    @property
    def sample_count(self) -> int:
        return int(self.samples.shape[0])

    def read(self) -> np.ndarray:
        """Read the next sample-major chunk, or an empty chunk at end of replay."""
        if self.position >= self.sample_count:
            if not self.loop:
                self.exhausted = True
                return np.empty((0, len(self.config.channels)), dtype=np.float32)
            self.position = 0
        end = min(self.position + self.config.chunk_size, self.sample_count)
        chunk = self.samples[self.position : end].copy()
        self.position = end
        return chunk


class LSLStream:
    """Optional Lab Streaming Layer inlet implementing the same acquisition boundary."""

    def __init__(self, config: StreamConfig | None = None, source_name: str = "Neurable") -> None:
        self.config = config or StreamConfig()
        try:
            import pylsl  # type: ignore[import-not-found]
        except ImportError as exc:
            raise RuntimeError("Install neurablecore[lsl] to use LSLStream") from exc

        streams = pylsl.resolve_byprop("name", source_name, timeout=2.0)
        if not streams:
            streams = pylsl.resolve_byprop("type", "EEG", timeout=2.0)
        if not streams:
            raise RuntimeError("No matching LSL EEG stream found")
        self.inlet = pylsl.StreamInlet(streams[0])

    def read(self) -> np.ndarray:
        chunk, _timestamps = self.inlet.pull_chunk(
            timeout=0.0, max_samples=self.config.chunk_size
        )
        if not chunk:
            return np.empty((0, len(self.config.channels)), dtype=np.float32)
        return np.asarray(chunk, dtype=np.float32)
