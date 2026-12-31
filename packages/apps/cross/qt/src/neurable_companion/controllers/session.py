"""QML-facing session controller for local headphone-shaped EEG telemetry."""

from __future__ import annotations

import threading
import time
from datetime import datetime
from pathlib import Path

import numpy as np
from neurablecore.checkin import evaluate_check_in
from neurablecore.export import write_metrics_json, write_samples_csv, write_session_manifest
from neurablecore.metrics import compute_metrics
from neurablecore.stream import LSLStream, RingBuffer, StreamConfig, SyntheticNeurableEEG
from PySide6.QtCore import Property, QObject, QTimer, Signal, Slot

from neurable_companion.core.display import channel_display_series, channel_quality_model
from neurable_companion.core.events import SessionEvent


class WorkerBridge(QObject):
    """Thread-safe completion bridge back onto the GUI thread."""

    finished = Signal(str, object)


class SessionController(QObject):
    metricsChanged = Signal()
    stateChanged = Signal()
    eventsChanged = Signal()
    exportChanged = Signal()

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self.config = StreamConfig()
        self.stream = SyntheticNeurableEEG(config=self.config, seed=11)
        self.buffer = RingBuffer(
            capacity=self.config.sampling_rate * 12,
            channels=len(self.config.channels),
        )
        self._running = False
        self._status = "Synthetic 12-channel telemetry — start a session when ready"
        self._source_kind = "synthetic"
        self._source_detail = "Deterministic hardware-free development stream"
        self._elapsed = 0.0
        self._active_started_at = 0.0
        self._sample_count = 0
        self._session_type = "Work"
        self._focus = 0.0
        self._load = 0.0
        self._sleepiness = 0.0
        self._alpha_peak = 0.0
        self._quality_score = 0.0
        self._artifact_ratio = 0.0
        self._mean_peak_to_peak = 0.0
        self._flatline_count = 0
        self._high_amplitude_count = 0
        self._reportable = False
        self._band_model: list[dict[str, object]] = []
        self._channel_model: list[dict[str, object]] = []
        self._warning_model: list[dict[str, object]] = []
        self._eeg_series: list[list[float]] = []
        self._focus_trend: list[float] = []
        self._load_trend: list[float] = []
        self._sleepiness_trend: list[float] = []
        self._quality_trend: list[float] = []
        self._events: list[SessionEvent] = []
        self._event_model: list[dict[str, object]] = []
        self._last_export_path = ""
        self._export_status = "No export yet"
        self._job_active = False
        self._job_label = ""

        self._worker_bridge = WorkerBridge(self)
        self._worker_bridge.finished.connect(self._job_finished)

        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.timer.timeout.connect(self._tick)

    # ----- session state -----------------------------------------------------
    @Property(bool, notify=stateChanged)
    def running(self) -> bool:
        return self._running

    @Property(float, notify=stateChanged)
    def elapsed(self) -> float:
        return self._elapsed_now()

    @Property(str, notify=stateChanged)
    def status(self) -> str:
        return self._status

    @Property(str, notify=stateChanged)
    def sourceKind(self) -> str:
        return self._source_kind

    @Property(str, notify=stateChanged)
    def sourceDetail(self) -> str:
        return self._source_detail

    @Property(str, notify=stateChanged)
    def sessionType(self) -> str:
        return self._session_type

    @Property(bool, notify=stateChanged)
    def deviceBusy(self) -> bool:
        return self._job_active

    @Property(str, notify=stateChanged)
    def jobLabel(self) -> str:
        return self._job_label

    # ----- metrics -----------------------------------------------------------
    @Property(float, notify=metricsChanged)
    def focus(self) -> float:
        return self._focus

    @Property(float, notify=metricsChanged)
    def load(self) -> float:
        return self._load

    @Property(float, notify=metricsChanged)
    def sleepiness(self) -> float:
        return self._sleepiness

    @Property(float, notify=metricsChanged)
    def alphaPeak(self) -> float:
        return self._alpha_peak

    @Property(float, notify=metricsChanged)
    def qualityScore(self) -> float:
        return self._quality_score * 100.0

    @Property(float, notify=metricsChanged)
    def artifactRatio(self) -> float:
        return self._artifact_ratio * 100.0

    @Property(float, notify=metricsChanged)
    def meanPeakToPeak(self) -> float:
        return self._mean_peak_to_peak

    @Property(int, notify=metricsChanged)
    def flatlineCount(self) -> int:
        return self._flatline_count

    @Property(int, notify=metricsChanged)
    def highAmplitudeCount(self) -> int:
        return self._high_amplitude_count

    @Property(bool, notify=metricsChanged)
    def reportable(self) -> bool:
        return self._reportable

    @Property(int, notify=metricsChanged)
    def channelCount(self) -> int:
        return len(self.config.channels)

    @Property(int, notify=metricsChanged)
    def sampleCount(self) -> int:
        return self._sample_count

    @Property(float, notify=metricsChanged)
    def samplingRate(self) -> float:
        return float(self.config.sampling_rate)

    @Property(list, notify=metricsChanged)
    def bandModel(self) -> list:
        return self._band_model

    @Property(list, notify=metricsChanged)
    def channelModel(self) -> list:
        return self._channel_model

    @Property(list, notify=metricsChanged)
    def warningModel(self) -> list:
        return self._warning_model

    @Property(list, notify=metricsChanged)
    def eegSeries(self) -> list:
        return self._eeg_series

    @Property(list, notify=metricsChanged)
    def focusTrend(self) -> list:
        return self._focus_trend

    @Property(list, notify=metricsChanged)
    def loadTrend(self) -> list:
        return self._load_trend

    @Property(list, notify=metricsChanged)
    def sleepinessTrend(self) -> list:
        return self._sleepiness_trend

    @Property(list, notify=metricsChanged)
    def qualityTrend(self) -> list:
        return self._quality_trend

    # ----- events and export --------------------------------------------------
    @Property(list, notify=eventsChanged)
    def eventModel(self) -> list:
        return self._event_model

    @Property(int, notify=eventsChanged)
    def eventCount(self) -> int:
        return len(self._events)

    @Property(str, notify=exportChanged)
    def lastExportPath(self) -> str:
        return self._last_export_path

    @Property(str, notify=exportChanged)
    def exportStatus(self) -> str:
        return self._export_status

    # ----- control slots -------------------------------------------------------
    @Slot()
    def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._active_started_at = time.monotonic()
        self._status = (
            "Streaming synthetic 12-channel EEG"
            if self._source_kind == "synthetic"
            else "Streaming EEG from Lab Streaming Layer"
        )
        self.timer.start()
        self.stateChanged.emit()

    @Slot()
    def pause(self) -> None:
        if not self._running:
            return
        self._running = False
        self._elapsed += time.monotonic() - self._active_started_at
        self.timer.stop()
        self._status = "Paused — local session data retained in memory"
        self.stateChanged.emit()

    @Slot()
    def reset(self) -> None:
        self.pause()
        self.buffer = RingBuffer(
            capacity=self.config.sampling_rate * 12,
            channels=len(self.config.channels),
        )
        self._elapsed = 0.0
        self._sample_count = 0
        self._events.clear()
        self._event_model = []
        self._focus_trend.clear()
        self._load_trend.clear()
        self._sleepiness_trend.clear()
        self._quality_trend.clear()
        self._eeg_series = []
        self._band_model = []
        self._channel_model = []
        self._warning_model = []
        self._quality_score = 0.0
        self._reportable = False
        self._status = "Session reset — start when ready"
        self.metricsChanged.emit()
        self.eventsChanged.emit()
        self.stateChanged.emit()

    @Slot(str)
    def setSessionType(self, value: str) -> None:
        allowed = {"Work", "Study", "Creative", "Entertainment", "Other"}
        if value not in allowed or value == self._session_type:
            return
        self._session_type = value
        self._record_event("session type", value, source="session")
        self.stateChanged.emit()

    @Slot(str)
    def addMarker(self, name: str) -> None:
        clean = name.strip() or "marker"
        self._record_event(clean, source="manual")

    @Slot()
    def runCheckIn(self) -> None:
        window = self._current_window(min(self._sample_count, self.config.sampling_rate * 4))
        if window.size == 0:
            self._status = "No samples yet — start streaming before running a check-in"
            self.stateChanged.emit()
            return
        result = evaluate_check_in(window.T, self.config)
        quality = f"{result.quality.score * 100.0:.0f}%"
        apf = (
            "no alpha peak"
            if result.alpha_peak_frequency is None
            else f"alpha peak {result.alpha_peak_frequency:.1f} Hz"
        )
        self._record_event("check-in", f"quality {quality} · {apf}", source="check-in")
        self._status = "Resting-state spectral check-in added to the session timeline"
        self.stateChanged.emit()

    @Slot()
    def useSynthetic(self) -> None:
        if self._job_active:
            return
        was_running = self._running
        self.pause()
        self.stream = SyntheticNeurableEEG(config=self.config, seed=11)
        self._source_kind = "synthetic"
        self._source_detail = "Deterministic hardware-free development stream"
        self._status = "Synthetic source selected"
        if was_running:
            self.start()
        self.stateChanged.emit()

    @Slot()
    def useLSL(self) -> None:
        if self._job_active:
            return
        self._begin_job("Resolving LSL stream")

        def work() -> dict[str, object]:
            try:
                stream = LSLStream(self.config)
            except Exception as exc:  # noqa: BLE001 - surfaced as operator status
                return {"ok": False, "error": str(exc)}
            return {"ok": True, "stream": stream}

        self._run_worker("lsl-connect", work)

    @Slot()
    def exportSession(self) -> None:
        if self._job_active:
            return
        sample_count = min(self._sample_count, self.config.sampling_rate * 12)
        if sample_count == 0:
            self._export_status = "Nothing to export yet"
            self.exportChanged.emit()
            return
        window = self._current_window(sample_count).copy()
        events = list(self._events)
        session_type = self._session_type
        elapsed_seconds = round(self._elapsed_now(), 3)
        self._begin_job("Exporting local session")

        def work() -> dict[str, object]:
            try:
                export_dir = (
                    Path.home()
                    / "Documents"
                    / "neurable-companion"
                    / "exports"
                    / datetime.now().strftime("%Y%m%d-%H%M%S")
                )
                samples_path = write_samples_csv(export_dir / "eeg.csv", window.T, self.config)
                snapshot = compute_metrics(window, self.config.sampling_rate, self.config.channels)
                metrics_path = write_metrics_json(export_dir / "metrics.json", snapshot)
                manifest_path = write_session_manifest(
                    export_dir / "session.json",
                    samples_path=samples_path,
                    metrics_path=metrics_path,
                    sample_count=int(window.shape[1]),
                    config=self.config,
                    extra={
                        "session_type": session_type,
                        "event_count": len(events),
                        "elapsed_seconds": elapsed_seconds,
                    },
                )
                return {"ok": True, "path": str(manifest_path.parent)}
            except Exception as exc:  # noqa: BLE001 - surfaced as operator status
                return {"ok": False, "error": str(exc)}

        self._run_worker("export", work)

    @Slot()
    def shutdown(self) -> None:
        self.timer.stop()
        self._running = False

    # ----- internals -----------------------------------------------------------
    def _current_window(self, samples: int) -> np.ndarray:
        if samples <= 0:
            return np.empty((len(self.config.channels), 0), dtype=np.float32)
        return self.buffer.window(min(samples, self.buffer.capacity))

    def _elapsed_now(self) -> float:
        if not self._running:
            return self._elapsed
        return self._elapsed + time.monotonic() - self._active_started_at

    def _record_event(self, name: str, value: str = "", source: str = "manual") -> None:
        event = SessionEvent(
            timestamp=time.time(),
            session_time=self._elapsed_now(),
            name=name,
            value=value,
            source=source,
        )
        self._events.append(event)
        self._events = self._events[-160:]
        self._event_model = [item.as_model() for item in reversed(self._events[-32:])]
        self.eventsChanged.emit()

    def _begin_job(self, label: str) -> None:
        self._job_active = True
        self._job_label = label
        self.stateChanged.emit()

    def _run_worker(self, name: str, work) -> None:  # type: ignore[no-untyped-def]
        def target() -> None:
            result = work()
            self._worker_bridge.finished.emit(name, result)

        thread = threading.Thread(target=target, daemon=True)
        thread.start()

    def _job_finished(self, name: str, result: object) -> None:
        payload = result if isinstance(result, dict) else {"ok": False, "error": "invalid result"}
        self._job_active = False
        self._job_label = ""
        if name == "lsl-connect":
            if payload.get("ok"):
                self.stream = payload["stream"]  # type: ignore[assignment,index]
                self._source_kind = "lsl"
                self._source_detail = (
                    "Lab Streaming Layer inlet · not proprietary Neurable hardware"
                )
                self._status = "LSL source connected — start streaming when ready"
            else:
                self._source_detail = "LSL connection failed"
                self._status = f"LSL unavailable: {payload.get('error', 'unknown error')}"
        elif name == "export":
            if payload.get("ok"):
                self._last_export_path = str(payload.get("path", ""))
                self._export_status = "Export complete"
                self._record_event("export", self._last_export_path, source="system")
            else:
                self._export_status = f"Export failed: {payload.get('error', 'unknown error')}"
            self.exportChanged.emit()
        self.stateChanged.emit()

    def _tick(self) -> None:
        if not self._running:
            return
        try:
            chunk = self.stream.read()
        except Exception as exc:  # noqa: BLE001 - acquisition failure must reach operator
            self.pause()
            self._status = f"Acquisition error: {exc}"
            self.stateChanged.emit()
            return

        if len(chunk):
            self.buffer.append(chunk)
            self._sample_count += int(len(chunk))
        self._update_metrics()
        self.stateChanged.emit()

    def _update_metrics(self) -> None:
        samples = min(self._sample_count, self.config.sampling_rate * 4)
        if samples < 16:
            return
        window = self._current_window(samples)
        snapshot = compute_metrics(window, self.config.sampling_rate, self.config.channels)
        self._focus = snapshot.focus
        self._load = snapshot.load
        self._sleepiness = snapshot.sleepiness
        self._alpha_peak = snapshot.alpha_peak_frequency or 0.0
        self._quality_score = snapshot.quality.score
        self._artifact_ratio = snapshot.quality.artifact_ratio
        self._mean_peak_to_peak = snapshot.quality.mean_peak_to_peak_uv
        self._flatline_count = len(snapshot.quality.flatline_channels)
        self._high_amplitude_count = len(snapshot.quality.high_amplitude_channels)
        self._reportable = snapshot.reportable
        self._band_model = [
            {"name": name, "value": snapshot.band_power[name] * 100.0}
            for name in ("delta", "theta", "alpha", "beta", "gamma")
        ]
        self._channel_model = channel_quality_model(
            window,
            self.config.channels,
            snapshot.quality.flatline_channels,
            snapshot.quality.high_amplitude_channels,
        )
        self._warning_model = [
            {
                "title": warning,
                "severity": "critical" if "insufficient" in warning else "warning",
            }
            for warning in snapshot.warnings
        ] or [
            {
                "title": "No active artifact alert",
                "severity": "ok",
            }
        ]
        self._eeg_series = channel_display_series(window, samples=180)

        for trend, value in (
            (self._focus_trend, snapshot.focus),
            (self._load_trend, snapshot.load),
            (self._sleepiness_trend, snapshot.sleepiness),
            (self._quality_trend, snapshot.quality.score * 100.0),
        ):
            trend.append(float(value))
            del trend[:-240]
        self.metricsChanged.emit()
