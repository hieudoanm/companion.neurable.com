import json
from pathlib import Path

import numpy as np

from neurablecore.checkin import evaluate_check_in
from neurablecore.cli import main
from neurablecore.stream import StreamConfig, SyntheticNeurableEEG


def test_evaluate_check_in_returns_quality_gated_resting_summary() -> None:
    config = StreamConfig()
    stream = SyntheticNeurableEEG(config=config, seed=23)
    samples = np.concatenate([stream.read() for _ in range(10)], axis=0)

    result = evaluate_check_in(samples, config)

    assert result.duration_seconds == 1.0
    assert result.sample_count == 500
    assert result.reportable
    assert result.quality.score >= 0.55
    assert result.alpha_peak_frequency is not None
    assert "resting-state spectral summary only" in result.warnings
    assert set(result.band_power) == {"delta", "theta", "alpha", "beta", "gamma"}


def test_check_in_cli_writes_json(tmp_path: Path) -> None:
    output = tmp_path / "checkin.json"

    assert main(["check-in", "--seconds", "1", "--output", str(output)]) == 0

    payload = json.loads(output.read_text())
    assert payload["sample_count"] == 500
    assert payload["sampling_rate"] == 500
    assert payload["reportable"] is True
