# 02 — Features

Status values: **implemented** means executable in this repository; **partial**
means a foundation exists; **planned** means specified but intentionally not yet
claimed in the UI.

## Feature inventory

| Area          | Feature                                          | Status                      | Completion evidence                                |
| ------------- | ------------------------------------------------ | --------------------------- | -------------------------------------------------- |
| Acquisition   | Deterministic 12-channel 500 Hz synthetic stream | Implemented                 | `test_stream.py`, CLI smoke                        |
| Acquisition   | Non-blocking acquisition boundary                | Implemented                 | stream tests, controller tests                     |
| Acquisition   | Bounded ring buffer                              | Implemented                 | stream tests                                       |
| Acquisition   | CSV session replay                               | Implemented                 | replay tests + demo screenshot                     |
| Acquisition   | Optional LSL inlet                               | Partial                     | adapter exists; hardware/integration test deferred |
| Acquisition   | Real Neurable hardware communication             | Planned                     | requires documented protocol/hardware access       |
| Session       | Start/pause/reset                                | Implemented                 | Qt controller tests                                |
| Session       | Session type selection                           | Implemented                 | Qt controller tests                                |
| Session       | Elapsed/sample/source state                      | Implemented                 | Qt screenshots                                     |
| Session       | Manual markers                                   | Implemented                 | Qt controller tests                                |
| Session       | Session notes                                    | Implemented                 | controller/export tests                            |
| Session       | Event timeline                                   | Implemented                 | event tests + screenshots                          |
| Session       | Session-duration target and completion event     | Implemented                 | controller tests + settings UI                     |
| Metrics       | Relative band power                              | Implemented                 | core metric tests                                  |
| Metrics       | Alpha peak frequency                             | Implemented                 | core metric tests                                  |
| Metrics       | Focus/load/sleepiness heuristics                 | Implemented                 | core metric tests                                  |
| Metrics       | Quality score and artifact gates                 | Implemented                 | core metric tests                                  |
| Metrics       | Metric trend history                             | Implemented                 | Qt screenshots                                     |
| Metrics       | Check-in summary                                 | Implemented                 | core and controller tests                          |
| Metrics       | Personal baseline comparison                     | Implemented                 | archive/baseline tests                             |
| Visualization | Raw EEG traces                                   | Implemented                 | `live-*.png` screenshots                           |
| Visualization | Band-power bars                                  | Implemented                 | screenshots                                        |
| Visualization | Metric trend charts                              | Implemented                 | screenshots                                        |
| Visualization | Channel quality grid                             | Implemented                 | screenshots                                        |
| Visualization | Time/channel heatmap                             | Implemented                 | heatmap tests + screenshots                        |
| Visualization | Channel band-power heatmap                       | Implemented                 | heatmap tests + screenshots                        |
| Visualization | Dark/light themes                                | Implemented                 | screenshots                                        |
| Visualization | Compact layouts                                  | Implemented                 | screenshots                                        |
| Review        | CSV/metrics/manifest export                      | Implemented                 | export tests                                       |
| Review        | Event and notes export                           | Implemented                 | export tests                                       |
| Review        | Local session archive list                       | Implemented                 | controller tests + screenshots                     |
| Review        | Replay exported sessions                         | Implemented                 | controller/replay tests                            |
| Review        | Export folder reveal/open action                 | Implemented                 | manual + smoke validation                          |
| Review        | 7/30/90-day local archive summary                | Implemented                 | archive tests + review screenshots                 |
| Settings      | Source selection                                 | Implemented                 | settings screenshots                               |
| Settings      | Scientific guardrails                            | Implemented                 | settings screenshots                               |
| Settings      | Artifact sensitivity/window controls             | Implemented                 | settings tests                                     |
| CLI           | Synthetic session simulation                     | Implemented                 | CLI test                                           |
| CLI           | Resting-state check-in export                    | Implemented                 | CLI test                                           |
| CLI           | CSV replay validation                            | Implemented                 | CLI test                                           |
| Landing       | Static product/architecture site                 | Implemented                 | validation/build                                   |
| Landing       | Demo screenshot gallery links                    | Implemented                 | static validation                                  |
| Integration   | CSV/JSON portability                             | Implemented                 | export tests                                       |
| Integration   | LSL input                                        | Partial                     | optional adapter                                   |
| Integration   | LSL metric outlet                                | Planned                     | future interoperability milestone                  |
| Integration   | OSC/audio feedback                               | Planned                     | future companion milestone                         |
| Privacy       | No cloud/account/telemetry                       | Implemented by architecture | static/code review                                 |

## Feature groups for the completion pass

The local-first completion pass is complete for features that do not require
proprietary hardware access:

1. CSV replay and archive reload.
2. Session notes, event export, and richer manifests.
3. Archive inventory and baseline comparison.
4. Time/channel and band-power heatmaps.
5. Review page in the desktop shell.
6. Artifact sensitivity and analysis-window settings.
7. CLI replay validation.
8. Session-duration targets and local 7/30/90-day trend summaries.
9. Full demo screenshot gallery.

Hardware communication, audio feedback, OSC, and cloud synchronization remain
explicit roadmap items rather than hidden partial implementations.
