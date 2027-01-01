.PHONY: dev build lint typecheck test test-python lint-python test-qt lint-qt format-qt smoke-qt check clean

dev:
	pnpm --filter @companion.neurable.com/landing dev

build:
	pnpm --filter @companion.neurable.com/landing build

lint:
	pnpm --filter @companion.neurable.com/landing lint

typecheck:
	pnpm --filter @companion.neurable.com/landing typecheck

test:
	pnpm --filter @companion.neurable.com/landing test

test-python:
	cd packages/libs/python/neurablecore && uv run pytest

lint-python:
	cd packages/libs/python/neurablecore && uv run ruff check .

test-qt:
	cd packages/apps/cross/qt && uv run pytest

lint-qt:
	cd packages/apps/cross/qt && uv run ruff check .

format-qt:
	cd packages/apps/cross/qt && uv run ruff format --check .

smoke-qt:
	cd packages/apps/cross/qt && QT_QPA_PLATFORM=offscreen uv run python -m neurable_companion --smoke

check: lint typecheck test build test-python lint-python test-qt lint-qt format-qt smoke-qt

clean:
	rm -rf packages/landing/.next packages/landing/out packages/landing/node_modules node_modules
