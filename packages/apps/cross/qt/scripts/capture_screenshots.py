"""Capture reproducible offscreen screenshots of the Neurable Companion UI."""

from __future__ import annotations

import argparse
import os
import statistics
import tempfile
import time
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_SCALE_FACTOR", "1")

import numpy as np
from neurablecore.archive import build_baseline, compare_to_baseline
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
from neurablecore.stream import StreamConfig, SyntheticNeurableEEG
from PySide6.QtGui import QGuiApplication, QImage
from PySide6.QtQuickControls2 import QQuickStyle

from neurable_companion.app import build_engine

STANDARD_CAPTURES = [
    (0, "dark", "live-dark.png"),
    (1, "dark", "analysis-dark.png"),
    (2, "dark", "quality-dark.png"),
    (3, "dark", "review-dark.png"),
    (4, "dark", "settings-dark.png"),
    (0, "light", "live-light.png"),
    (1, "light", "analysis-light.png"),
    (2, "light", "quality-light.png"),
    (3, "light", "review-light.png"),
    (4, "light", "settings-light.png"),
]

COMPACT_CAPTURES = [
    (0, "dark", "live-compact-dark.png"),
    (1, "light", "analysis-compact-light.png"),
    (2, "dark", "quality-compact-dark.png"),
    (2, "light", "quality-compact-light.png"),
    (3, "light", "review-compact-light.png"),
    (4, "dark", "settings-compact-dark.png"),
]

CHECKIN_CAPTURES = [
    (3, "dark", "review-checkin-dark.png"),
    (3, "light", "review-checkin-light.png"),
]

REPLAY_CAPTURES = [
    (0, "dark", "live-replay-dark.png"),
    (3, "dark", "review-replay-dark.png"),
    (0, "light", "live-replay-light.png"),
    (3, "light", "review-replay-light.png"),
]

ARTIFACT_CAPTURES = [
    (2, "dark", "quality-artifact-dark.png"),
    (2, "light", "quality-artifact-light.png"),
    (1, "dark", "analysis-artifact-dark.png"),
]

EVENT_CAPTURES = [
    (0, "dark", "live-events-dark.png"),
    (1, "dark", "analysis-events-dark.png"),
    (0, "light", "live-events-light.png"),
    (1, "light", "analysis-events-light.png"),
]


def pump(app: QGuiApplication, milliseconds: int) -> None:
    deadline = time.monotonic() + milliseconds / 1000
    while time.monotonic() < deadline:
        app.processEvents()
        time.sleep(0.01)


def wait_until(app: QGuiApplication, predicate, timeout: float = 6.0) -> bool:  # type: ignore[no-untyped-def]
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        app.processEvents()
        time.sleep(0.02)
    return False


def image_has_content(image: QImage) -> bool:
    if image.isNull() or image.width() < 100 or image.height() < 100:
        return False
    xstep = max(1, image.width() // 24)
    ystep = max(1, image.height() // 16)
    luminance = []
    for y in range(0, image.height(), ystep):
        for x in range(0, image.width(), xstep):
            color = image.pixelColor(x, y)
            luminance.append(0.2126 * color.red() + 0.7152 * color.green() + 0.0722 * color.blue())
    return statistics.pstdev(luminance) > 2.0


def capture(root: object, output: Path) -> None:
    image = root.grabWindow()
    if not image_has_content(image):
        raise RuntimeError(f"captured image appears blank: {output}")
    if not image.save(str(output)):
        raise RuntimeError(f"failed to save screenshot: {output}")


def capture_state(
    root: object,
    theme: object,
    app: QGuiApplication,
    captures: list[tuple[int, str, str]],
    output_dir: Path,
    written: list[Path],
) -> None:
    for page, mode, filename in captures:
        root.setProperty("currentPage", page)
        theme.setMode(mode)
        pump(app, 420)
        output = output_dir / filename
        capture(root, output)
        written.append(output)


def seed_archive(home: Path) -> Path:
    """Create a deterministic archived baseline session inside the temporary HOME."""
    config = StreamConfig()
    stream = SyntheticNeurableEEG(config=config, seed=31)
    samples = np.concatenate([stream.read() for _ in range(80)], axis=0)
    archive = home / "Documents" / "neurable-companion" / "exports" / "20250101-090000"
    samples_path = write_samples_csv(archive / "eeg.csv", samples, config)
    window = samples.T[:, -config.sampling_rate * 4 :]
    snapshot = compute_metrics(window, config.sampling_rate, config.channels)
    metrics_path = write_metrics_json(archive / "metrics.json", snapshot)
    write_events_json(
        archive / "events.json",
        [
            {
                "timestamp": 1735711200.0,
                "session_time": 30.0,
                "name": "rest baseline",
                "value": "seeded demo archive",
                "source": "manual",
            }
        ],
    )
    write_notes_txt(
        archive / "notes.txt",
        "Seeded baseline archive for deterministic demo screenshots.",
    )
    checkin = evaluate_check_in(samples[-config.sampling_rate * 4 :], config).as_dict()
    baseline = build_baseline([checkin])
    checkin["baseline_comparison"] = compare_to_baseline(checkin, baseline)
    write_checkin_json(archive / "checkin.json", checkin)
    write_session_manifest(
        archive / "session.json",
        samples_path=samples_path,
        metrics_path=metrics_path,
        sample_count=int(samples.shape[0]),
        config=config,
        extra={
            "source": "synthetic",
            "session_type": "Study",
            "event_count": 1,
            "elapsed_seconds": 8.0,
            "events_json": "events.json",
            "notes_file": "notes.txt",
            "checkin_json": "checkin.json",
            "created_at": "2025-01-01T09:00:00+00:00",
            "software_version": "0.1.0",
        },
    )
    return samples_path


def inject_artifact(session: object) -> None:
    """Write a high-amplitude chunk into the demo buffer for quality-gate captures."""
    rng = np.random.default_rng(41)
    chunk = rng.normal(0.0, 95.0, (50, 12)).astype(np.float32)
    session.buffer.append(chunk)  # type: ignore[attr-defined]
    session._sample_count += len(chunk)  # type: ignore[attr-defined]
    session._update_metrics()  # type: ignore[attr-defined]


def capture_screenshots(output_dir: Path) -> list[Path]:
    QQuickStyle.setStyle("Basic")
    app = QGuiApplication.instance() or QGuiApplication(["neurable-companion-screenshots"])
    app.setApplicationName("Neurable Companion Screenshots")
    app.setOrganizationName("NeurableCompanion")

    original_home = os.environ.get("HOME")
    temporary_home = tempfile.TemporaryDirectory()
    os.environ["HOME"] = temporary_home.name
    seeded_csv = seed_archive(Path(temporary_home.name))
    engine = None
    session = None
    written: list[Path] = []

    try:
        engine, controllers = build_engine()
        if not engine.rootObjects():
            raise RuntimeError("QML root object did not load")

        root = engine.rootObjects()[0]
        theme = controllers["theme"]
        session = controllers["session"]
        output_dir.mkdir(parents=True, exist_ok=True)
        wait_until(app, lambda: not session.deviceBusy, timeout=4.0)  # type: ignore[attr-defined]

        session.start()  # type: ignore[attr-defined]
        pump(app, 1100)
        session.setSessionType("Study")  # type: ignore[attr-defined]
        session.setSessionTargetMinutes(15.0)  # type: ignore[attr-defined]
        session.setSessionNotes("Demo session: adjusted fit, resting baseline, then task onset.")  # type: ignore[attr-defined]
        session.addMarker("rest baseline")  # type: ignore[attr-defined]
        pump(app, 1050)
        session.addMarker("task onset")  # type: ignore[attr-defined]
        pump(app, 1050)
        session.runCheckIn()  # type: ignore[attr-defined]
        session.addMarker("artifact check")  # type: ignore[attr-defined]
        pump(app, 500)
        session.exportSession()  # type: ignore[attr-defined]
        wait_until(app, lambda: session.exportStatus == "Export complete", timeout=8.0)  # type: ignore[attr-defined]
        wait_until(app, lambda: session.archiveCount >= 1 and not session.deviceBusy, timeout=8.0)  # type: ignore[attr-defined]

        capture_state(root, theme, app, STANDARD_CAPTURES, output_dir, written)

        root.resize(1120, 760)
        pump(app, 420)
        capture_state(root, theme, app, COMPACT_CAPTURES, output_dir, written)

        root.resize(1440, 920)
        pump(app, 500)
        capture_state(root, theme, app, CHECKIN_CAPTURES, output_dir, written)

        session.useReplay(str(seeded_csv))  # type: ignore[attr-defined]
        wait_until(app, lambda: session.sourceKind == "replay", timeout=6.0)  # type: ignore[attr-defined]
        session.start()  # type: ignore[attr-defined]
        pump(app, 1300)
        capture_state(root, theme, app, REPLAY_CAPTURES, output_dir, written)

        session.pause()  # type: ignore[attr-defined]
        inject_artifact(session)
        pump(app, 500)
        capture_state(root, theme, app, ARTIFACT_CAPTURES, output_dir, written)

        session.addMarker("eyes closed")  # type: ignore[attr-defined]
        session.addMarker("movement noted")  # type: ignore[attr-defined]
        pump(app, 700)
        capture_state(root, theme, app, EVENT_CAPTURES, output_dir, written)
    finally:
        if session is not None:
            session.shutdown()  # type: ignore[attr-defined]
        if engine is not None:
            engine.deleteLater()
        app.processEvents()
        if original_home is None:
            os.environ.pop("HOME", None)
        else:
            os.environ["HOME"] = original_home
        temporary_home.cleanup()

    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).parents[1] / "screenshots",
        help="directory for generated PNG screenshots",
    )
    args = parser.parse_args(argv)
    written = capture_screenshots(args.output_dir)
    for path in written:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
