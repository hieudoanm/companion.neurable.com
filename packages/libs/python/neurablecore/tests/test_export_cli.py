import json
from pathlib import Path

import numpy as np

from neurablecore.cli import main
from neurablecore.export import write_samples_csv
from neurablecore.stream import StreamConfig


def test_write_samples_csv_header_and_shape(tmp_path: Path) -> None:
    config = StreamConfig()
    samples = np.zeros((10, 12), dtype=np.float32)
    output = write_samples_csv(tmp_path / "session.csv", samples, config)

    lines = output.read_text().splitlines()

    assert lines[0].startswith("time_s,L1")
    assert len(lines) == 11


def test_simulate_cli_writes_csv_metrics_and_manifest(tmp_path: Path) -> None:
    output = tmp_path / "synthetic.csv"

    assert main(["simulate", "--seconds", "1", "--output", str(output), "--seed", "5"]) == 0

    metrics = output.with_suffix(".metrics.json")
    manifest = output.with_suffix(".session.json")
    assert output.exists()
    assert metrics.exists()
    assert manifest.exists()
    metrics_payload = json.loads(metrics.read_text())
    manifest_payload = json.loads(manifest.read_text())
    assert metrics_payload["quality"]["score"] >= 0.55
    assert manifest_payload["format"] == "neurable-companion-session/v1"
    assert manifest_payload["sampling_rate"] == 500
    assert len(manifest_payload["channels"]) == 12
