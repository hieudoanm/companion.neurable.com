# Neurable Companion documentation

This documentation series specifies the complete local-first application before
implementation details are allowed to drift. It is normative for current work:
features marked **implemented** must have tests or executable validation, while
features marked **planned** must remain visibly bounded rather than implied in
the product UI.

## Index

| Document                                                          | Scope                                                                    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------ |
| [00 — Overview](00-overview.md)                                   | Product purpose, users, principles, and non-goals                        |
| [01 — Requirements](01-requirements.md)                           | Functional, non-functional, privacy, and validation requirements         |
| [02 — Features](02-features.md)                                   | Complete feature inventory and implementation status                     |
| [03 — User stories](03-user-stories.md)                           | Operator, researcher, and developer workflows                            |
| [04 — Architecture](04-architecture.md)                           | Repository, runtime, threading, and module boundaries                    |
| [05 — Data model](05-data-model.md)                               | Streams, metrics, events, session archives, settings, and export schemas |
| [06 — Desktop application](06-desktop-application.md)             | Page-by-page Qt/QML product specification                                |
| [07 — CLI and formats](07-cli-and-formats.md)                     | Command-line tools and portable file formats                             |
| [08 — Quality and science](08-quality-and-science.md)             | Metric formulas, artifact rules, confounds, and claim boundaries         |
| [09 — Hardware and integrations](09-hardware-and-integrations.md) | Synthetic, replay, LSL, and future real-hardware adapter contract        |
| [10 — Roadmap](10-roadmap.md)                                     | Milestones, completion criteria, and deferred work                       |
| [11 — Testing and demo](11-testing-and-demo.md)                   | Verification matrix and screenshot/demo script                           |

Primary source-grounding remains in [product-research.md](product-research.md).
