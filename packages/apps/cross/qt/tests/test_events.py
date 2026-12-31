from neurable_companion.core.events import SessionEvent


def test_session_event_model() -> None:
    event = SessionEvent(timestamp=1.0, session_time=65.0, name="check-in", value="quality 91%")

    model = event.as_model()

    assert model["timeLabel"] == "01:05"
    assert model["label"] == "check-in — quality 91%"
    assert model["source"] == "manual"
