# neurablecore

Pure Python acquisition, quality-control, spectral-metric, and export primitives for Neurable Companion.

The package models the public Research Kit shape — 12 EEG channels, 500 Hz sampling, CSV export, and an LSL-ready boundary — without claiming compatibility with proprietary Neurable firmware or algorithms.

Implemented primitives include deterministic synthetic acquisition, non-blocking ring-buffer streaming, CSV validation/replay, relative band power, alpha peak estimation, transparent focus/load/sleepiness heuristics, quality gates, resting-state check-ins, archive scanning, personal baselines, and CSV/JSON/TXT export.
