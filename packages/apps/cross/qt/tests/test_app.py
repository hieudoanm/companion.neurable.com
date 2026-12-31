"""Application smoke tests."""

import os
import subprocess
import sys

from neurable_companion.app import build_engine


def test_offscreen_smoke():
    env = dict(os.environ)
    env["QT_QPA_PLATFORM"] = "offscreen"
    result = subprocess.run(
        [sys.executable, "-m", "neurable_companion", "--smoke"],
        env=env,
        timeout=15,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout
    assert "Cannot read property" not in result.stderr + result.stdout
    assert "is not installed" not in result.stderr + result.stdout


def test_controllers_are_owned_by_engine(qapp):
    engine, controllers = build_engine()
    assert engine.rootObjects()
    assert controllers["theme"].parent() is engine
    assert controllers["session"].parent() is engine
    engine.deleteLater()
