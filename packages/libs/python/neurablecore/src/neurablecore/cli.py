"""Command-line interface for local synthetic acquisition and export."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

from neurablecore.checkin import evaluate_check_in
from neurablecore.export import write_metrics_json, write_samples_csv, write_session_manifest
from neurablecore.metrics import compute_metrics
from neurablecore.stream import StreamConfig, SyntheticNeurableEEG


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="neurable-companion",
        description="Local-first 12-channel EEG development tools",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    simulate = subparsers.add_parser(
        "simulate", help="generate a deterministic synthetic session and export it locally"
    )
    simulate.add_argument("--seconds", type=float, default=10.0)
    simulate.add_argument("--output", type=Path, required=True)
    simulate.add_argument("--seed", type=int, default=11)
    simulate.add_argument("--sampling-rate", type=int, default=500)
    simulate.add_argument("--chunk-size", type=int, default=50)

    checkin = subparsers.add_parser(
        "check-in", help="run a synthetic resting-state check-in and print or write JSON"
    )
    checkin.add_argument("--seconds", type=float, default=60.0)
    checkin.add_argument("--output", type=Path)
    checkin.add_argument("--seed", type=int, default=11)
    checkin.add_argument("--sampling-rate", type=int, default=500)
    checkin.add_argument("--chunk-size", type=int, default=50)

    validate = subparsers.add_parser(
        "validate-csv", help="validate a companion CSV export before replay"
    )
    validate.add_argument("input", type=Path)
    validate.add_argument("--sampling-rate", type=int, default=500)
    return parser


def run_simulate(args: argparse.Namespace) -> int:
    if args.seconds <= 0:
        raise SystemExit("--seconds must be positive")
    config = StreamConfig(sampling_rate=args.sampling_rate, chunk_size=args.chunk_size)
    stream = SyntheticNeurableEEG(config=config, seed=args.seed)
    sample_target = max(1, int(round(args.seconds * config.sampling_rate)))
    chunks_needed = math.ceil(sample_target / config.chunk_size)
    chunks = [stream.read() for _ in range(chunks_needed)]
    samples = np.concatenate(chunks, axis=0)[:sample_target]

    output = args.output
    samples_path = write_samples_csv(output, samples, config)
    window = samples.T[:, -min(samples.shape[0], config.sampling_rate * 4) :]
    snapshot = compute_metrics(window, config.sampling_rate, config.channels)
    metrics_path = write_metrics_json(output.with_suffix(".metrics.json"), snapshot)
    manifest_path = write_session_manifest(
        output.with_suffix(".session.json"),
        samples_path=samples_path,
        metrics_path=metrics_path,
        sample_count=int(samples.shape[0]),
        config=config,
        extra={"seed": args.seed},
    )

    display = snapshot.display_metrics()
    focus = "—" if display["focus"] is None else f"{display['focus']:.1f}"
    print(
        f"wrote {samples.shape[0]} samples to {samples_path}\n"
        f"metrics: {metrics_path}\n"
        f"manifest: {manifest_path}\n"
        f"quality={snapshot.quality.score:.2f} focus={focus} "
        f"reportable={str(snapshot.reportable).lower()}"
    )
    return 0


def run_check_in(args: argparse.Namespace) -> int:
    if args.seconds <= 0:
        raise SystemExit("--seconds must be positive")
    config = StreamConfig(sampling_rate=args.sampling_rate, chunk_size=args.chunk_size)
    stream = SyntheticNeurableEEG(config=config, seed=args.seed)
    sample_target = max(1, int(round(args.seconds * config.sampling_rate)))
    chunks_needed = math.ceil(sample_target / config.chunk_size)
    samples = np.concatenate([stream.read() for _ in range(chunks_needed)], axis=0)[:sample_target]
    result = evaluate_check_in(samples, config)
    payload = json.dumps(result.as_dict(), indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n")
        print(f"check-in written to {args.output}")
    else:
        print(payload)
    return 0


def run_validate_csv(args: argparse.Namespace) -> int:
    from neurablecore.io import validate_samples_csv
    from neurablecore.stream import CHANNELS

    try:
        count = validate_samples_csv(args.input, CHANNELS, args.sampling_rate)
    except ValueError as exc:
        print(f"invalid CSV: {exc}")
        return 1
    print(f"valid CSV: {count} samples at {args.sampling_rate} Hz")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "simulate":
        return run_simulate(args)
    if args.command == "check-in":
        return run_check_in(args)
    if args.command == "validate-csv":
        return run_validate_csv(args)
    parser.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
