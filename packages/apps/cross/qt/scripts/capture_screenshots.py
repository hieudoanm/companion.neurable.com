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

from PySide6.QtGui import QGuiApplication, QImage
from PySide6.QtQuickControls2 import QQuickStyle

from neurable_companion.app import build_engine

CAPTURES = [
    (0, "dark", "live-dark.png"),
    (1, "dark", "analysis-dark.png"),
    (2, "dark", "quality-dark.png"),
    (3, "dark", "settings-dark.png"),
    (0, "light", "live-light.png"),
    (1, "light", "analysis-light.png"),
    (2, "light", "quality-light.png"),
    (3, "light", "settings-light.png"),
]

COMPACT_CAPTURES = [
    (0, "dark", "live-compact-dark.png"),
    (1, "light", "analysis-compact-light.png"),
    (2, "dark", "quality-compact-dark.png"),
    (2, "light", "quality-compact-light.png"),
]

QUALITY_CAPTURES = [
    (2, "dark", "quality-artifact-dark.png"),
    (2, "light", "quality-artifact-light.png"),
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


def capture_screenshots(output_dir: Path) -> list[Path]:
    QQuickStyle.setStyle("Basic")
    app = QGuiApplication.instance() or QGuiApplication(["neurable-companion-screenshots"])
    app.setApplicationName("Neurable Companion Screenshots")
    app.setOrganizationName("NeurableCompanion")

    original_home = os.environ.get("HOME")
    temporary_home = tempfile.TemporaryDirectory()
    os.environ["HOME"] = temporary_home.name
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

        session.start()
        pump(app, 1100)
        session.addMarker("rest baseline")
        pump(app, 1050)
        session.addMarker("task onset")
        pump(app, 1050)
        session.addMarker("artifact check")
        pump(app, 500)
        for page, mode, filename in CAPTURES:
            root.setProperty("currentPage", page)
            theme.setMode(mode)
            pump(app, 420)
            output = output_dir / filename
            capture(root, output)
            written.append(output)

        root.resize(1120, 760)
        pump(app, 420)
        for page, mode, filename in COMPACT_CAPTURES:
            root.setProperty("currentPage", page)
            theme.setMode(mode)
            pump(app, 420)
            output = output_dir / filename
            capture(root, output)
            written.append(output)

        root.resize(1440, 920)
        pump(app, 1500)
        for page, mode, filename in QUALITY_CAPTURES:
            root.setProperty("currentPage", page)
            theme.setMode(mode)
            pump(app, 420)
            output = output_dir / filename
            capture(root, output)
            written.append(output)

        session.addMarker("eyes closed")
        pump(app, 700)
        for page, mode, filename in EVENT_CAPTURES:
            root.setProperty("currentPage", page)
            theme.setMode(mode)
            pump(app, 420)
            output = output_dir / filename
            capture(root, output)
            written.append(output)
    finally:
        if session is not None:
            session.shutdown()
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
