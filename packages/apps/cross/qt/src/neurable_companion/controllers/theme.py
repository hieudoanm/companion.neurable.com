"""Linear-inspired design tokens exposed to QML, with dark and light palettes."""

from __future__ import annotations

import json
from pathlib import Path

from PySide6.QtCore import Property, QObject, Signal, Slot

DARK = {
    "bg": "#08090D",
    "sidebarBg": "#0C0E13",
    "surface": "#10131A",
    "surfaceAlt": "#151923",
    "hover": "#1D2230",
    "text": "#F7F8FA",
    "textSecondary": "#A6ADBB",
    "textMuted": "#626C7D",
    "border": "#222736",
    "line": "#181C27",
    "accent": "#5E6AD2",
    "accentSoft": "#252A56",
    "accentHover": "#6D78E2",
    "accentPressed": "#4A55B8",
    "cyan": "#4CB8FF",
    "violet": "#8B5CF6",
    "success": "#4ADE80",
    "warning": "#FACC15",
    "error": "#F87171",
    "onAccent": "#FFFFFF",
    "successSoft": "#123423",
    "successBorder": "#22543A",
    "successText": "#B7F7CF",
    "violetSoft": "#2B2740",
    "violetBorder": "#695FD0",
    "violetText": "#D9D4FF",
    "canvasBg": "#0C0F15",
    "gridLine": "#1D2230",
    "chartLine": "#202635",
    "figureBg": "#0B0D12",
}

LIGHT = {
    "bg": "#F4F5F8",
    "sidebarBg": "#FAFBFC",
    "surface": "#FFFFFF",
    "surfaceAlt": "#EFF1F5",
    "hover": "#E4E7EE",
    "text": "#12151C",
    "textSecondary": "#4B5261",
    "textMuted": "#8A92A2",
    "border": "#DDE1E9",
    "line": "#E8EBF1",
    "accent": "#5E6AD2",
    "accentSoft": "#E4E7FA",
    "accentHover": "#4F5CCD",
    "accentPressed": "#4553C0",
    "cyan": "#0E93C4",
    "violet": "#7C3AED",
    "success": "#16A34A",
    "warning": "#B45309",
    "error": "#DC2626",
    "onAccent": "#FFFFFF",
    "successSoft": "#DCFCE7",
    "successBorder": "#86EFAC",
    "successText": "#15803D",
    "violetSoft": "#EDE9FE",
    "violetBorder": "#C4B5FD",
    "violetText": "#6D28D9",
    "canvasBg": "#F8F9FC",
    "gridLine": "#E2E5EC",
    "chartLine": "#D8DDE7",
    "figureBg": "#FFFFFF",
}

PALETTES = {"dark": DARK, "light": LIGHT}


def settings_path() -> Path:
    return Path.home() / "Documents" / "neurable-companion" / "settings.json"


def load_mode() -> str:
    try:
        payload = json.loads(settings_path().read_text())
        if payload.get("theme") in PALETTES:
            return payload["theme"]
    except (OSError, json.JSONDecodeError):
        pass
    return "dark"


def _build_theme_class():
    changed = Signal()

    def _init(self, parent=None) -> None:
        QObject.__init__(self, parent)
        self._mode = load_mode()

    def _color(self, key: str) -> str:
        return PALETTES[self._mode][key]

    def _mode_get(self) -> str:
        return self._mode

    def _is_dark(self) -> bool:
        return self._mode == "dark"

    def _set_mode(self, mode: str) -> None:
        if mode not in PALETTES or mode == self._mode:
            return
        self._mode = mode
        try:
            settings_path().parent.mkdir(parents=True, exist_ok=True)
            settings_path().write_text(json.dumps({"theme": mode}) + "\n")
        except OSError:
            pass
        self.changed.emit()

    def _toggle(self) -> None:
        self.setMode("light" if self._mode == "dark" else "dark")

    attrs = {
        "__init__": _init,
        "_color": _color,
        "changed": changed,
        "mode": Property(str, _mode_get, notify=changed),
        "isDark": Property(bool, _is_dark, notify=changed),
        "setMode": Slot(str)(_set_mode),
        "toggle": Slot()(_toggle),
    }
    for key in DARK:
        attrs[key] = Property(str, lambda self, k=key: self._color(k), notify=changed)
    return type("Theme", (QObject,), attrs)


Theme = _build_theme_class()
