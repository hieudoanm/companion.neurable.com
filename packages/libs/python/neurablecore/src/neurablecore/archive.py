"""Local session-archive discovery and personal baseline summaries."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _read_json(path: Path) -> dict[str, Any] | None:
    try:
        payload = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return None
    return payload if isinstance(payload, dict) else None


def summarize_archive(path: str | Path) -> dict[str, Any] | None:
    """Summarize one export directory, returning None when it is incompatible."""
    directory = Path(path)
    manifest = _read_json(directory / "session.json")
    if not manifest or manifest.get("format") != "neurable-companion-session/v1":
        return None

    metrics = _read_json(directory / str(manifest.get("metrics_json", "metrics.json"))) or {}
    quality = metrics.get("quality") if isinstance(metrics.get("quality"), dict) else {}
    checkin_name = str(manifest.get("checkin_json", "checkin.json"))
    checkin = _read_json(directory / checkin_name)
    events_name = str(manifest.get("events_json", "events.json"))
    events_path = directory / events_name

    return {
        "path": str(directory),
        "name": directory.name,
        "createdAt": str(manifest.get("created_at", directory.name)),
        "source": str(manifest.get("source", "unknown")),
        "sessionType": str(manifest.get("session_type", "Other")),
        "sampleCount": int(manifest.get("sample_count", 0) or 0),
        "eventCount": int(manifest.get("event_count", 0) or 0),
        "elapsedSeconds": float(manifest.get("elapsed_seconds", 0.0) or 0.0),
        "qualityScore": float(quality.get("score", 0.0) or 0.0) * 100.0,
        "reportable": bool(metrics.get("reportable", False)),
        "hasCheckin": checkin is not None,
        "checkinReportable": bool(checkin and checkin.get("reportable", False)),
        "alphaPeak": float(checkin.get("alpha_peak_frequency") or 0.0) if checkin else 0.0,
        "hasEvents": events_path.exists(),
        "hasNotes": (directory / str(manifest.get("notes_file", "notes.txt"))).exists(),
        "samplesCsv": str(directory / str(manifest.get("samples_csv", "eeg.csv"))),
    }


def scan_session_archives(root: str | Path) -> list[dict[str, Any]]:
    """Return compatible archives newest-first from a local export root."""
    base = Path(root).expanduser()
    if not base.exists() or not base.is_dir():
        return []
    summaries = []
    for child in base.iterdir():
        if child.is_dir():
            summary = summarize_archive(child)
            if summary is not None:
                summaries.append(summary)
    return sorted(summaries, key=lambda item: str(item["name"]), reverse=True)


def load_checkin(path: str | Path) -> dict[str, Any] | None:
    """Load a check-in JSON object if compatible."""
    payload = _read_json(Path(path))
    if payload is None or "band_power" not in payload or "quality" not in payload:
        return None
    return payload


def build_baseline(checkins: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Build a transparent personal baseline from reportable check-in dictionaries."""
    reportable = [item for item in checkins if item.get("reportable")]
    if not reportable:
        return None

    bands = ("delta", "theta", "alpha", "beta", "gamma")
    band_means: dict[str, float] = {}
    for band in bands:
        values = [
            float(item.get("band_power", {}).get(band, 0.0))
            for item in reportable
            if isinstance(item.get("band_power"), dict)
        ]
        band_means[band] = sum(values) / len(values) if values else 0.0

    alpha_values = [
        float(item["alpha_peak_frequency"])
        for item in reportable
        if item.get("alpha_peak_frequency") is not None
    ]
    quality_values = [
        float(item.get("quality", {}).get("score", 0.0))
        for item in reportable
        if isinstance(item.get("quality"), dict)
    ]
    return {
        "count": len(reportable),
        "band_power": band_means,
        "alpha_peak_frequency": sum(alpha_values) / len(alpha_values) if alpha_values else None,
        "quality_score": sum(quality_values) / len(quality_values) if quality_values else 0.0,
    }


def compare_to_baseline(
    checkin: dict[str, Any], baseline: dict[str, Any] | None
) -> dict[str, Any] | None:
    """Compare one check-in with a personal baseline using simple deltas."""
    if baseline is None or not checkin.get("reportable"):
        return None
    current_bands = checkin.get("band_power", {})
    baseline_bands = baseline.get("band_power", {})
    band_delta = {
        band: float(current_bands.get(band, 0.0)) - float(baseline_bands.get(band, 0.0))
        for band in ("delta", "theta", "alpha", "beta", "gamma")
    }
    current_alpha = checkin.get("alpha_peak_frequency")
    baseline_alpha = baseline.get("alpha_peak_frequency")
    alpha_delta = None
    if current_alpha is not None and baseline_alpha is not None:
        alpha_delta = float(current_alpha) - float(baseline_alpha)
    current_quality = float(checkin.get("quality", {}).get("score", 0.0))
    quality_delta = current_quality - float(baseline.get("quality_score", 0.0))
    return {
        "baseline_count": int(baseline.get("count", 0)),
        "band_delta": band_delta,
        "alpha_peak_delta": alpha_delta,
        "quality_delta": quality_delta,
    }


def longitudinal_summary(archives: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Summarize local archive quality over 7/30/90-day lookback windows.

    The summary is intentionally small and transparent: counts, mean quality,
    mean alpha peak when present, and reportable check-in counts. It is a local
    personal trend helper, not a clinical or cognitive-aging measurement.
    """
    from datetime import UTC, datetime

    def archive_time(item: dict[str, Any]) -> datetime | None:
        raw = str(item.get("createdAt", ""))
        try:
            return datetime.fromisoformat(raw.replace("Z", "+00:00"))
        except ValueError:
            pass
        try:
            return datetime.strptime(str(item.get("name", "")), "%Y%m%d-%H%M%S").replace(tzinfo=UTC)
        except ValueError:
            return None

    now = datetime.now(UTC)
    rows: list[dict[str, Any]] = []
    for days in (7, 30, 90):
        selected = []
        for item in archives:
            stamp = archive_time(item)
            if stamp is None:
                continue
            if stamp.tzinfo is None:
                stamp = stamp.replace(tzinfo=UTC)
            if 0 <= (now - stamp).days < days:
                selected.append(item)
        quality_values = [float(item.get("qualityScore", 0.0)) for item in selected]
        alpha_values = [
            float(item.get("alphaPeak", 0.0))
            for item in selected
            if float(item.get("alphaPeak", 0.0)) > 0
        ]
        rows.append(
            {
                "window": f"{days} days",
                "sessions": len(selected),
                "meanQuality": sum(quality_values) / len(quality_values) if quality_values else 0.0,
                "meanAlphaPeak": sum(alpha_values) / len(alpha_values) if alpha_values else 0.0,
                "checkins": sum(1 for item in selected if item.get("checkinReportable")),
            }
        )
    return rows
