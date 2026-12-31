"""Portable CSV input validation for local EEG session files."""

from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np


def read_samples_csv(
    path: str | Path,
    channel_names: tuple[str, ...] | list[str],
    sampling_rate: int,
) -> np.ndarray:
    """Read and validate a sample-major companion CSV file.

    The v1 format has a `time_s` column followed by the configured channel labels.
    Values are returned without the time column, shaped `(samples, channels)`.
    """
    source = Path(path)
    if not source.exists():
        raise ValueError(f"CSV file does not exist: {source}")
    if not source.is_file():
        raise ValueError(f"CSV path is not a file: {source}")

    with source.open(newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration as exc:
            raise ValueError("CSV file is empty") from exc
        expected_header = ["time_s", *channel_names]
        if header != expected_header:
            raise ValueError(
                "CSV header mismatch; expected " + ",".join(expected_header)
            )

        rows: list[list[float]] = []
        times: list[float] = []
        for line_number, row in enumerate(reader, start=2):
            if len(row) != len(expected_header):
                raise ValueError(
                    f"row {line_number} has {len(row)} columns; expected {len(expected_header)}"
                )
            try:
                values = [float(value) for value in row]
            except ValueError as exc:
                raise ValueError(f"row {line_number} contains a non-numeric value") from exc
            if not all(math.isfinite(value) for value in values):
                raise ValueError(f"row {line_number} contains a non-finite value")
            times.append(values[0])
            rows.append(values[1:])

    if not rows:
        raise ValueError("CSV file contains no samples")
    if len(times) > 1:
        diffs = np.diff(np.asarray(times, dtype=np.float64))
        if np.any(diffs <= 0):
            raise ValueError("time_s must be strictly increasing")
        expected_dt = 1.0 / float(sampling_rate)
        if float(np.max(np.abs(diffs - expected_dt))) > 0.0005:
            raise ValueError(
                f"time_s spacing does not match the configured {sampling_rate} Hz sampling rate"
            )

    return np.asarray(rows, dtype=np.float32)


def validate_samples_csv(
    path: str | Path,
    channel_names: tuple[str, ...] | list[str],
    sampling_rate: int,
) -> int:
    """Return the sample count for a valid CSV or raise ValueError."""
    return int(read_samples_csv(path, channel_names, sampling_rate).shape[0])
