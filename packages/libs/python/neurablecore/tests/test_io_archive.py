import json
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import pytest

from neurablecore.archive import (
    build_baseline,
    compare_to_baseline,
    longitudinal_summary,
    scan_session_archives,
)
from neurablecore.cli import main
from neurablecore.export import write_samples_csv
from neurablecore.io import read_samples_csv, validate_samples_csv
from neurablecore.stream import CSVReplayStream, StreamConfig


def test_csv_round_trip_and_replay(tmp_path: Path) -> None:
    config = StreamConfig()
    samples = np.arange(120, dtype=np.float32).reshape(10, 12) / 10.0
    path = write_samples_csv(tmp_path / "eeg.csv", samples, config)

    loaded = read_samples_csv(path, config.channels, config.sampling_rate)

    assert loaded.shape == samples.shape
    assert np.allclose(loaded, samples, atol=1e-5)
    assert validate_samples_csv(path, config.channels, config.sampling_rate) == 10

    replay = CSVReplayStream(str(path), config=config)
    first = replay.read()
    assert first.shape == (10, 12)
    assert np.allclose(first, samples, atol=1e-5)
    assert replay.read().shape == (0, 12)
    assert replay.exhausted


def test_csv_validation_rejects_bad_header(tmp_path: Path) -> None:
    path = tmp_path / "bad.csv"
    path.write_text("time_s,L1\n0.0,1.0\n")

    with pytest.raises(ValueError, match="header mismatch"):
        read_samples_csv(path, StreamConfig().channels, 500)


def test_validate_csv_cli_success_and_failure(tmp_path: Path) -> None:
    config = StreamConfig()
    path = write_samples_csv(tmp_path / "eeg.csv", np.zeros((4, 12)), config)
    bad = tmp_path / "bad.csv"
    bad.write_text("not,a,valid,csv\n")

    assert main(["validate-csv", str(path)]) == 0
    assert main(["validate-csv", str(bad)]) == 1


def test_archive_scan_and_personal_baseline(tmp_path: Path) -> None:
    archive = tmp_path / "20260101-120000"
    archive.mkdir()
    (archive / "session.json").write_text(
        json.dumps(
            {
                "format": "neurable-companion-session/v1",
                "source": "synthetic",
                "sample_count": 500,
                "session_type": "Study",
                "samples_csv": "eeg.csv",
                "metrics_json": "metrics.json",
                "checkin_json": "checkin.json",
            }
        )
    )
    (archive / "metrics.json").write_text(
        json.dumps({"reportable": True, "quality": {"score": 0.8}})
    )
    checkin = {
        "reportable": True,
        "alpha_peak_frequency": 10.0,
        "band_power": {"delta": 0.1, "theta": 0.2, "alpha": 0.4, "beta": 0.25, "gamma": 0.05},
        "quality": {"score": 0.8},
    }
    (archive / "checkin.json").write_text(json.dumps(checkin))

    summaries = scan_session_archives(tmp_path)

    assert len(summaries) == 1
    assert summaries[0]["sessionType"] == "Study"
    assert summaries[0]["hasCheckin"]
    assert summaries[0]["qualityScore"] == 80.0

    baseline = build_baseline([checkin])
    assert baseline is not None
    assert baseline["count"] == 1
    comparison = compare_to_baseline(checkin, baseline)
    assert comparison is not None
    assert comparison["alpha_peak_delta"] == 0.0
    assert comparison["band_delta"]["alpha"] == 0.0


def test_longitudinal_summary_windows() -> None:
    now = datetime.now(UTC).isoformat()
    rows = longitudinal_summary(
        [
            {
                "createdAt": now,
                "name": "20260101-120000",
                "qualityScore": 80.0,
                "alphaPeak": 10.0,
                "checkinReportable": True,
            }
        ]
    )

    assert [row["window"] for row in rows] == ["7 days", "30 days", "90 days"]
    assert rows[0]["sessions"] == 1
    assert rows[0]["checkins"] == 1
    assert rows[0]["meanQuality"] == 80.0
