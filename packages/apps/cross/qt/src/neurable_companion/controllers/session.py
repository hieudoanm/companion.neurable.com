"""QML-facing session controller for local headphone-shaped EEG telemetry."""

from __future__ import annotations

import threading
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
from neurablecore.archive import (
    build_baseline,
    compare_to_baseline,
    load_checkin,
    longitudinal_summary,
    scan_session_archives,
)
from neurablecore.checkin import evaluate_check_in
from neurablecore.export import (
    write_checkin_json,
    write_events_json,
    write_metrics_json,
    write_notes_txt,
    write_samples_csv,
    write_session_manifest,
)
from neurablecore.metrics import compute_metrics
from neurablecore.stream import (
    CSVReplayStream,
    LSLStream,
    RingBuffer,
    StreamConfig,
    SyntheticNeurableEEG,
)
from PySide6.QtCore import Property, QObject, QTimer, QUrl, Signal, Slot
from PySide6.QtGui import QDesktopServices

from neurable_companion.core.display import (
    band_power_heatmap,
    channel_display_series,
    channel_quality_model,
    time_channel_heatmap,
)
from neurable_companion.core.events import SessionEvent


class WorkerBridge(QObject):
    """Thread-safe completion bridge back onto the GUI thread."""

    finished = Signal(str, object)


def export_root() -> Path:
    """Return the user-visible local archive root."""
    return Path.home() / "Documents" / "neurable-companion" / "exports"


def _path_from_qml(value: str) -> str:
    text = str(value).strip()
    if text.startswith("file://"):
        return QUrl(text).toLocalFile()
    return text


class SessionController(QObject):
    metricsChanged = Signal()
    stateChanged = Signal()
    eventsChanged = Signal()
    exportChanged = Signal()
    archiveChanged = Signal()
    settingsChanged = Signal()
    notesChanged = Signal()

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
        self._session_target_minutes = 0.0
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
        self._raw_heatmap: list[list[float]] = []
        self._band_heatmap: list[list[float]] = []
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
        self._notes = ""
        self._analysis_window_seconds = 4.0
        self._artifact_sensitivity = 1.0
        self._latest_checkin: dict[str, Any] | None = None
        self._latest_baseline_comparison: dict[str, Any] | None = None
        self._checkin_summary = "No check-in yet"
        self._archive_model: list[dict[str, object]] = []
        self._trend_summary: list[dict[str, object]] = []
        self._baseline: dict[str, Any] | None = None
        self._baseline_model: list[dict[str, object]] = [
            {
                "label": "Baseline",
                "value": "No archived check-ins",
                "detail": "Export a reportable check-in first",
            }
        ]
        self._replay_path = ""
        self._replay_status = "No replay file selected"

        self._worker_bridge = WorkerBridge(self)
        self._worker_bridge.finished.connect(self._job_finished)

        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.timer.timeout.connect(self._tick)
        QTimer.singleShot(0, self.refreshArchive)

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

    @Property(float, notify=settingsChanged)
    def sessionTargetMinutes(self) -> float:
        return self._session_target_minutes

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
    def rawHeatmap(self) -> list:
        return self._raw_heatmap

    @Property(list, notify=metricsChanged)
    def bandHeatmap(self) -> list:
        return self._band_heatmap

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

    @Property(list, notify=metricsChanged)
    def trendMarkers(self) -> list:
        return self._trend_markers()

    # ----- events, notes, check-in, and export --------------------------------
    @Property(list, notify=eventsChanged)
    def eventModel(self) -> list:
        return self._event_model

    @Property(int, notify=eventsChanged)
    def eventCount(self) -> int:
        return len(self._events)

    @Property(str, notify=notesChanged)
    def sessionNotes(self) -> str:
        return self._notes

    @Property(str, notify=eventsChanged)
    def checkinSummary(self) -> str:
        return self._checkin_summary

    @Property(str, notify=exportChanged)
    def lastExportPath(self) -> str:
        return self._last_export_path

    @Property(str, notify=exportChanged)
    def exportStatus(self) -> str:
        return self._export_status

    @Property(str, notify=exportChanged)
    def exportRoot(self) -> str:
        return str(export_root())

    # ----- archive, baseline, replay, and analysis settings -------------------
    @Property(list, notify=archiveChanged)
    def archiveModel(self) -> list:
        return self._archive_model

    @Property(int, notify=archiveChanged)
    def archiveCount(self) -> int:
        return len(self._archive_model)

    @Property(list, notify=archiveChanged)
    def baselineModel(self) -> list:
        return self._baseline_model

    @Property(list, notify=archiveChanged)
    def trendSummary(self) -> list:
        return self._trend_summary

    @Property(str, notify=stateChanged)
    def replayPath(self) -> str:
        return self._replay_path

    @Property(str, notify=stateChanged)
    def replayStatus(self) -> str:
        return self._replay_status

    @Property(float, notify=settingsChanged)
    def analysisWindowSeconds(self) -> float:
        return self._analysis_window_seconds

    @Property(float, notify=settingsChanged)
    def artifactSensitivity(self) -> float:
        return self._artifact_sensitivity

    # ----- control slots -------------------------------------------------------
    @Slot()
    def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._active_started_at = time.monotonic()
        if self._source_kind == "synthetic":
            self._status = "Streaming synthetic 12-channel EEG"
        elif self._source_kind == "replay":
            self._status = "Replaying a validated local CSV session"
        else:
            self._status = "Streaming EEG from Lab Streaming Layer"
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
        self._raw_heatmap = []
        self._band_heatmap = []
        self._band_model = []
        self._channel_model = []
        self._warning_model = []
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
        self._latest_checkin = None
        self._latest_baseline_comparison = None
        self._checkin_summary = "No check-in yet"
        self._set_notes("")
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

    @Slot(float)
    def setSessionTargetMinutes(self, value: float) -> None:
        clipped = 0.0 if value <= 0 else float(np.clip(value, 1.0, 180.0))
        if clipped == self._session_target_minutes:
            return
        self._session_target_minutes = clipped
        label = "open-ended" if clipped == 0 else f"{clipped:g} minutes"
        self._record_event("session target", label, source="session")
        self.settingsChanged.emit()

    @Slot(str)
    def addMarker(self, name: str) -> None:
        clean = name.strip() or "marker"
        self._record_event(clean, source="manual")

    @Slot(str)
    def setSessionNotes(self, notes: str) -> None:
        self._set_notes(notes)

    @Slot(float)
    def setAnalysisWindowSeconds(self, value: float) -> None:
        clipped = float(np.clip(value, 2.0, 12.0))
        if clipped == self._analysis_window_seconds:
            return
        self._analysis_window_seconds = clipped
        self.settingsChanged.emit()
        self._update_metrics()

    @Slot(float)
    def setArtifactSensitivity(self, value: float) -> None:
        clipped = float(np.clip(value, 0.5, 2.0))
        if clipped == self._artifact_sensitivity:
            return
        self._artifact_sensitivity = clipped
        self.settingsChanged.emit()
        self._update_metrics()

    @Slot()
    def runCheckIn(self) -> None:
        window_seconds = max(2.0, self._analysis_window_seconds)
        window = self._current_window(
            min(self._sample_count, int(self.config.sampling_rate * window_seconds))
        )
        if window.size == 0:
            self._status = "No samples yet — start streaming before running a check-in"
            self.stateChanged.emit()
            return
        result = evaluate_check_in(window.T, self.config)
        payload = result.as_dict()
        payload["baseline_comparison"] = compare_to_baseline(payload, self._baseline)
        self._latest_checkin = payload
        quality = f"{result.quality.score * 100.0:.0f}%"
        apf = (
            "no alpha peak"
            if result.alpha_peak_frequency is None
            else f"alpha peak {result.alpha_peak_frequency:.1f} Hz"
        )
        comparison = payload["baseline_comparison"]
        self._latest_baseline_comparison = comparison
        baseline_text = ""
        if comparison and comparison.get("alpha_peak_delta") is not None:
            baseline_text = f" · baseline {comparison['alpha_peak_delta']:+.1f} Hz alpha"
        self._checkin_summary = f"quality {quality} · {apf}{baseline_text}"
        self._update_baseline_model(comparison)
        self._record_event("check-in", self._checkin_summary, source="check-in")
        self._status = "Resting-state spectral check-in added to the session timeline"
        self.stateChanged.emit()

    @Slot()
    def useSynthetic(self) -> None:
        if self._job_active:
            return
        was_running = self._running
        self.reset()
        self.stream = SyntheticNeurableEEG(config=self.config, seed=11)
        self._source_kind = "synthetic"
        self._source_detail = "Deterministic hardware-free development stream"
        self._status = "Synthetic source selected"
        if not self._replay_path:
            self._replay_status = "No replay file selected"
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

    @Slot(str)
    def useReplay(self, path: str) -> None:
        if self._job_active:
            return
        local_path = _path_from_qml(path)
        if not local_path:
            self._replay_status = "Choose a companion CSV export first"
            self.stateChanged.emit()
            return
        self._replay_path = local_path
        self._begin_job("Validating CSV replay")

        def work() -> dict[str, object]:
            try:
                stream = CSVReplayStream(local_path, config=self.config)
            except Exception as exc:  # noqa: BLE001 - surfaced as operator status
                return {"ok": False, "error": str(exc)}
            return {"ok": True, "stream": stream, "samples": stream.sample_count}

        self._run_worker("replay-connect", work)

    @Slot(str)
    def replayArchive(self, path: str) -> None:
        self.useReplay(path)

    @Slot()
    def refreshArchive(self) -> None:
        if self._job_active:
            return
        root = export_root()
        self._begin_job("Scanning local session archive")

        def work() -> dict[str, object]:
            try:
                archives = scan_session_archives(root)
                checkins = []
                for item in archives:
                    payload = load_checkin(Path(str(item["path"])) / "checkin.json")
                    if payload is not None:
                        checkins.append(payload)
                baseline = build_baseline(checkins)
                trends = longitudinal_summary(archives)
                return {
                    "ok": True,
                    "archives": archives,
                    "baseline": baseline,
                    "trends": trends,
                }
            except Exception as exc:  # noqa: BLE001 - surfaced as operator status
                return {"ok": False, "error": str(exc)}

        self._run_worker("archive-scan", work)

    @Slot()
    def openExportFolder(self) -> None:
        root = export_root()
        root.mkdir(parents=True, exist_ok=True)
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(root)))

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
        notes = self._notes
        checkin = self._latest_checkin
        elapsed_seconds = round(self._elapsed_now(), 3)
        source_kind = self._source_kind
        analysis_window = self._analysis_window_seconds
        sensitivity = self._artifact_sensitivity
        target_minutes = self._session_target_minutes
        self._begin_job("Exporting local session")

        def work() -> dict[str, object]:
            try:
                export_dir = export_root() / datetime.now().strftime("%Y%m%d-%H%M%S")
                samples_path = write_samples_csv(export_dir / "eeg.csv", window.T, self.config)
                snapshot = compute_metrics(
                    window,
                    self.config.sampling_rate,
                    self.config.channels,
                    artifact_sensitivity=sensitivity,
                )
                metrics_path = write_metrics_json(export_dir / "metrics.json", snapshot)
                events_payload = [event.as_dict() for event in events]
                events_path = write_events_json(export_dir / "events.json", events_payload)
                notes_path = write_notes_txt(export_dir / "notes.txt", notes)
                checkin_path = None
                if checkin is not None:
                    checkin_path = write_checkin_json(export_dir / "checkin.json", checkin)
                extra: dict[str, Any] = {
                    "source": source_kind,
                    "session_type": session_type,
                    "event_count": len(events),
                    "elapsed_seconds": elapsed_seconds,
                    "events_json": events_path.name,
                    "notes_file": notes_path.name,
                    "created_at": datetime.now(UTC).isoformat(),
                    "software_version": "0.1.0",
                    "analysis_window_seconds": analysis_window,
                    "artifact_sensitivity": sensitivity,
                    "session_target_minutes": target_minutes,
                }
                if checkin_path is not None:
                    extra["checkin_json"] = checkin_path.name
                manifest_path = write_session_manifest(
                    export_dir / "session.json",
                    samples_path=samples_path,
                    metrics_path=metrics_path,
                    sample_count=int(window.shape[1]),
                    config=self.config,
                    extra=extra,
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
    def _set_notes(self, notes: str) -> None:
        clipped = notes[:4000]
        if clipped == self._notes:
            return
        self._notes = clipped
        self.notesChanged.emit()

    def _current_window(self, samples: int) -> np.ndarray:
        if samples <= 0:
            return np.empty((len(self.config.channels), 0), dtype=np.float32)
        return self.buffer.window(min(samples, self.buffer.capacity))

    def _elapsed_now(self) -> float:
        if not self._running:
            return self._elapsed
        return self._elapsed + time.monotonic() - self._active_started_at

    def _trend_markers(self) -> list[dict[str, object]]:
        if not self._events:
            return []
        span_seconds = max(1.0, len(self._focus_trend) * 0.1)
        now = self._elapsed_now()
        markers = []
        for event in reversed(self._events[-24:]):
            age = now - event.session_time
            x = 1.0 - age / span_seconds
            if x < -0.02:
                continue
            model = event.as_model()
            model["x"] = max(0.0, min(1.0, x))
            markers.append(model)
        return markers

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

    def _update_baseline_model(self, comparison: dict[str, Any] | None = None) -> None:
        if self._baseline is None:
            self._baseline_model = [
                {
                    "label": "Baseline",
                    "value": "No archived check-ins",
                    "detail": "Export a reportable check-in to start a personal baseline",
                }
            ]
            self.archiveChanged.emit()
            return
        rows: list[dict[str, object]] = [
            {
                "label": "Baseline check-ins",
                "value": str(self._baseline.get("count", 0)),
                "detail": "reportable local archives",
            }
        ]
        if comparison:
            alpha_delta = comparison.get("alpha_peak_delta")
            rows.append(
                {
                    "label": "Alpha peak delta",
                    "value": "—" if alpha_delta is None else f"{alpha_delta:+.1f} Hz",
                    "detail": "current minus personal baseline",
                }
            )
            rows.append(
                {
                    "label": "Quality delta",
                    "value": f"{float(comparison.get('quality_delta', 0.0)) * 100.0:+.0f} points",
                    "detail": "current minus baseline quality",
                }
            )
            band_delta = comparison.get("band_delta", {})
            rows.append(
                {
                    "label": "Alpha power delta",
                    "value": f"{float(band_delta.get('alpha', 0.0)) * 100.0:+.1f} points",
                    "detail": "relative band-power difference",
                }
            )
        else:
            rows.append(
                {
                    "label": "Comparison",
                    "value": "Run a check-in",
                    "detail": "the current session is not compared yet",
                }
            )
        self._baseline_model = rows
        self.archiveChanged.emit()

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
                self.reset()
                self.stream = payload["stream"]  # type: ignore[assignment,index]
                self._source_kind = "lsl"
                self._source_detail = (
                    "Lab Streaming Layer inlet · not proprietary Neurable hardware"
                )
                self._status = "LSL source connected — start streaming when ready"
            else:
                self._source_detail = "LSL connection failed"
                self._status = f"LSL unavailable: {payload.get('error', 'unknown error')}"
        elif name == "replay-connect":
            if payload.get("ok"):
                self.reset()
                self.stream = payload["stream"]  # type: ignore[assignment,index]
                self._source_kind = "replay"
                samples = int(payload.get("samples", 0) or 0)
                self._source_detail = f"CSV replay · {samples} samples · local file"
                self._replay_status = f"Validated {samples} samples"
                self._status = "CSV replay selected — start when ready"
                self._record_event("replay source", self._replay_path, source="replay")
            else:
                self._replay_status = f"Replay invalid: {payload.get('error', 'unknown error')}"
                self._status = self._replay_status
        elif name == "archive-scan":
            if payload.get("ok"):
                self._archive_model = list(payload.get("archives", []))  # type: ignore[arg-type]
                self._baseline = payload.get("baseline")  # type: ignore[assignment]
                self._trend_summary = list(payload.get("trends", []))  # type: ignore[arg-type]
                self._update_baseline_model(self._latest_baseline_comparison)
            else:
                self._archive_model = []
                self._baseline_model = [
                    {
                        "label": "Archive scan failed",
                        "value": "—",
                        "detail": str(payload.get("error", "unknown error")),
                    }
                ]
            self.archiveChanged.emit()
        elif name == "export":
            if payload.get("ok"):
                self._last_export_path = str(payload.get("path", ""))
                self._export_status = "Export complete"
                self._record_event("export", self._last_export_path, source="system")
                self.exportChanged.emit()
                self.stateChanged.emit()
                self.refreshArchive()
                return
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
        if getattr(self.stream, "exhausted", False):
            self.pause()
            self._status = "Replay complete — local session data retained in memory"
        target_seconds = self._session_target_minutes * 60.0
        if self._running and target_seconds > 0 and self._elapsed_now() >= target_seconds:
            self._record_event(
                "session complete",
                f"{self._session_target_minutes:g} minute target",
                source="session",
            )
            self.pause()
            self._status = "Session target complete — review or export the local archive"
        self.stateChanged.emit()

    def _update_metrics(self) -> None:
        samples = min(
            self._sample_count,
            int(self.config.sampling_rate * self._analysis_window_seconds),
        )
        if samples < 16:
            return
        window = self._current_window(samples)
        snapshot = compute_metrics(
            window,
            self.config.sampling_rate,
            self.config.channels,
            artifact_sensitivity=self._artifact_sensitivity,
        )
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
        self._raw_heatmap = time_channel_heatmap(window, columns=56)
        self._band_heatmap = band_power_heatmap(snapshot.channel_band_power)

        for trend, value in (
            (self._focus_trend, snapshot.focus),
            (self._load_trend, snapshot.load),
            (self._sleepiness_trend, snapshot.sleepiness),
            (self._quality_trend, snapshot.quality.score * 100.0),
        ):
            trend.append(float(value))
            del trend[:-240]
        self.metricsChanged.emit()
