.PHONY: dev test lint format-check smoke

dev:
	uv run neurable-companion-qt

test:
	uv run pytest

lint:
	uv run ruff check .

format-check:
	uv run ruff format --check .

smoke:
	QT_QPA_PLATFORM=offscreen uv run python -m neurable_companion --smoke
