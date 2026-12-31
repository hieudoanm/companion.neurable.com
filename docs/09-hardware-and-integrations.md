# 09 — Hardware and integrations

## Adapter contract

Every source implements:

```python
read() -> numpy.ndarray  # sample-major (samples, channels), non-blocking
```

Sources must expose enough metadata to map onto `StreamConfig` or fail clearly.
No UI code may depend on a specific hardware SDK.

## Synthetic source

Implemented. Deterministic by seed, 12 channels, 500 Hz, slow spectral-state
variation, occasional artifacts. It is development data only.

## CSV replay source

Specified for the completion pass. It loads a validated exported CSV and returns
chunks in acquisition order. Replay must be visibly labelled and must not claim
live biological acquisition.

## LSL inlet

Partially implemented. The adapter resolves a user-provided local LSL EEG inlet
when `pylsl` is installed. This is interoperability, not proprietary hardware
support. Future work needs integration fixtures and channel/resampling mapping.

## Future Neurable hardware adapter

Real hardware support requires public or permissioned documentation for the
device protocol. It must account for BLE behavior, packet loss, timestamps,
charging/wired acquisition constraints, offline buffering, clock drift, and
disconnect recovery. It must not be inferred from marketing copy.

## Future integrations

- LSL metric outlet for lab synchronization.
- OSC metric output for creative applications.
- Local audio cues for session feedback.
- Optional encrypted user-controlled sync.

None of these are currently implied as implemented.

## Security posture

Integration defaults remain loopback/local. Remote access, cloud sync, or multi-
user sharing would require a separate threat model, explicit opt-in, encryption,
access control, deletion behavior, and audit documentation.
