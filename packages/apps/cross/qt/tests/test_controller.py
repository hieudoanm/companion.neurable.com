"""Controller behavior tests using hardware-free synthetic telemetry."""

import time

from neurable_companion.controllers.session import SessionController


def wait_for(predicate, qapp, timeout=3.0):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if predicate():
            return True
        qapp.processEvents()
        time.sleep(0.02)
    return False


def test_controller_synthetic_tick_updates_metrics(qapp):
    controller = SessionController()
    try:
        controller.start()
        assert wait_for(lambda: controller.sampleCount >= 500, qapp)
        controller.pause()

        assert controller.channelCount == 12
        assert controller.samplingRate == 500.0
        assert controller.sourceKind == "synthetic"
        assert len(controller.eegSeries) == 6
        assert len(controller.bandModel) == 5
        assert len(controller.channelModel) == 12
        assert 0.0 <= controller.qualityScore <= 100.0
        assert 0.0 <= controller.focus <= 100.0
    finally:
        controller.shutdown()
        controller.deleteLater()


def test_controller_marker_checkin_and_reset(qapp):
    controller = SessionController()
    try:
        controller.start()
        assert wait_for(lambda: controller.sampleCount >= 500, qapp)
        controller.addMarker("noise")
        assert controller.eventCount == 1
        assert controller.eventModel[0]["label"] == "noise"
        assert controller.eventModel[0]["timeLabel"] in {"00:00", "00:01"}

        controller.runCheckIn()
        assert controller.eventCount == 2
        assert controller.eventModel[0]["source"] == "check-in"
        assert "quality" in controller.eventModel[0]["label"]

        controller.pause()
        controller.reset()
        assert controller.eventCount == 0
        assert controller.eventModel == []
        assert controller.sampleCount == 0
    finally:
        controller.shutdown()
        controller.deleteLater()


def test_controller_session_type_is_constrained(qapp):
    controller = SessionController()
    try:
        assert controller.sessionType == "Work"
        controller.setSessionType("Study")
        assert controller.sessionType == "Study"
        controller.setSessionType("Invalid")
        assert controller.sessionType == "Study"
    finally:
        controller.shutdown()
        controller.deleteLater()
