"""Archive, replay, notes, and export integration tests for the session controller."""

import json
import time
from pathlib import Path

import numpy as np
from neurablecore.export import write_samples_csv
from neurablecore.stream import StreamConfig

import neurable_companion.controllers.session as session_module
from neurable_companion.controllers.session import SessionController


def wait_for(predicate, qapp, timeout=5.0):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if predicate():
            return True
        qapp.processEvents()
        time.sleep(0.02)
    return False


def wait_idle(controller, qapp):
    assert wait_for(lambda: not controller.deviceBusy, qapp)


def test_replay_source_loads_valid_csv(qapp, tmp_path: Path):
    config = StreamConfig()
    samples = np.random.default_rng(2).normal(size=(500, 12)).astype(np.float32)
    csv_path = write_samples_csv(tmp_path / "eeg.csv", samples, config)
    controller = SessionController()
    try:
        wait_idle(controller, qapp)
        controller.useReplay(str(csv_path))
        assert wait_for(lambda: controller.sourceKind == "replay", qapp)
        assert "Validated 500 samples" in controller.replayStatus
        controller.start()
        assert wait_for(lambda: controller.sampleCount >= 250, qapp)
        controller.pause()
        assert controller.sourceDetail.startswith("CSV replay")
    finally:
        controller.shutdown()
        controller.deleteLater()


def test_replay_source_starts_a_clean_session(qapp, tmp_path: Path):
    config = StreamConfig()
    samples = np.random.default_rng(3).normal(size=(500, 12)).astype(np.float32)
    csv_path = write_samples_csv(tmp_path / "eeg.csv", samples, config)
    controller = SessionController()
    try:
        wait_idle(controller, qapp)
        controller.start()
        assert wait_for(lambda: controller.sampleCount >= 250, qapp)
        controller.useReplay(str(csv_path))
        assert wait_for(lambda: controller.sourceKind == "replay", qapp)
        assert controller.sampleCount == 0
        assert controller.eventCount == 1
        assert controller.eventModel[0]["source"] == "replay"
    finally:
        controller.shutdown()
        controller.deleteLater()


def test_notes_settings_and_export_archive(qapp, tmp_path: Path, monkeypatch):
    monkeypatch.setattr(session_module, "export_root", lambda: tmp_path / "exports")
    controller = SessionController()
    try:
        wait_idle(controller, qapp)
        controller.setAnalysisWindowSeconds(99.0)
        controller.setArtifactSensitivity(99.0)
        assert controller.analysisWindowSeconds == 12.0
        assert controller.artifactSensitivity == 2.0

        controller.setSessionTargetMinutes(15.0)
        controller.setSessionNotes("resting state demo\nhair adjusted")
        assert "resting state" in controller.sessionNotes

        controller.start()
        assert wait_for(lambda: controller.sampleCount >= 500, qapp)
        controller.addMarker("test marker")
        controller.runCheckIn()
        controller.pause()
        controller.exportSession()
        assert wait_for(lambda: controller.exportStatus == "Export complete", qapp, timeout=8.0)

        export_dir = Path(controller.lastExportPath)
        assert (export_dir / "eeg.csv").exists()
        assert (export_dir / "metrics.json").exists()
        assert (export_dir / "events.json").exists()
        assert (export_dir / "notes.txt").exists()
        assert (export_dir / "checkin.json").exists()
        manifest = json.loads((export_dir / "session.json").read_text())
        assert manifest["events_json"] == "events.json"
        assert manifest["notes_file"] == "notes.txt"
        assert manifest["checkin_json"] == "checkin.json"
        assert manifest["session_target_minutes"] == 15.0
        assert "resting state" in (export_dir / "notes.txt").read_text()

        assert wait_for(lambda: controller.archiveCount >= 1, qapp, timeout=8.0)
        assert controller.archiveModel[0]["hasCheckin"]
    finally:
        controller.shutdown()
        controller.deleteLater()
