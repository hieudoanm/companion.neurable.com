"""Application entry point — QML shell over the local EEG companion core."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle

from neurable_companion.controllers.session import SessionController
from neurable_companion.controllers.theme import Theme

QML_DIR = Path(__file__).parent / "qml"


def build_engine() -> tuple[QQmlApplicationEngine, dict[str, object]]:
    engine = QQmlApplicationEngine()
    theme = Theme(engine)
    session = SessionController(engine)
    controllers = {"theme": theme, "session": session}
    engine.rootContext().setContextProperty("theme", theme)
    engine.rootContext().setContextProperty("session", session)
    engine.load(QUrl.fromLocalFile(str(QML_DIR / "Main.qml")))
    return engine, controllers


def run(argv: list[str] | None = None) -> int:
    raw_argv = list(sys.argv if argv is None else argv)
    parser = argparse.ArgumentParser(prog="neurable-companion-qt")
    parser.add_argument(
        "--smoke",
        action="store_true",
        help="start offscreen, process synthetic telemetry briefly, then exit",
    )
    args, qt_args = parser.parse_known_args(raw_argv[1:])
    program = raw_argv[0] if raw_argv else "neurable-companion-qt"

    QQuickStyle.setStyle("Basic")
    app = QGuiApplication.instance() or QGuiApplication([program, *qt_args])
    app.setApplicationName("Neurable Companion")
    app.setOrganizationName("NeurableCompanion")

    import signal

    signal.signal(signal.SIGINT, lambda _signum, _frame: app.quit())
    engine, controllers = build_engine()
    if not engine.rootObjects():
        return 1
    session = controllers["session"]
    session.start()
    if args.smoke:
        from PySide6.QtCore import QTimer

        QTimer.singleShot(1200, app.quit)
    code = app.exec()
    session.shutdown()
    import shiboken6

    shiboken6.delete(engine)
    return code
