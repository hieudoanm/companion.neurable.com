"""Portable session event model."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SessionEvent:
    """A local event with wall-clock and active-session timing."""

    timestamp: float
    session_time: float
    name: str
    value: str = ""
    source: str = "manual"

    def as_model(self) -> dict[str, object]:
        minutes = int(self.session_time // 60)
        seconds = int(self.session_time % 60)
        label = self.name if not self.value else f"{self.name} — {self.value}"
        return {
            "timeLabel": f"{minutes:02d}:{seconds:02d}",
            "label": label,
            "source": self.source,
            "x": 0.0,
        }
