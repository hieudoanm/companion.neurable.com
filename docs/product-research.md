# Product research — public Neurable sources

This note distills public information from `neurable.com/faqs` and the currently posted Neurable career descriptions into implementation requirements for Neurable Companion. It is not a copy of Neurable documentation and should be revised as the product evolves.

## Public product facts that shape the companion

### Hardware and acquisition

- Neurable One is described as premium wireless noise-cancelling headphones with **12 channels of dry fabric EEG sensors** woven into the ear cushions.
- EEG is passive: sensors listen to voltage activity rather than stimulating the brain.
- The Research Kit is described as Neurable One hardware with **12-channel EEG at 500 Hz**, desktop software for macOS/Windows, raw EEG access, **Lab Streaming Layer (LSL)** streaming, CSV recording, and a command-line interface.
- Consumer battery life is described as up to 22 hours of audio or 12 hours with EEG running. EEG turns off while charging or using wired audio because charging/wired operation degrades or conflicts with clean acquisition.
- Signal quality depends on skin contact around the ears, hair clearance, stillness, fit, chewing/talking/movement, and electrical interference.
- Bluetooth 5.2, multipoint, USB-C digital audio, analog input, SBC/AAC/aptX Adaptive, ANC, and microphone behavior affect system integration even when they are outside the scientific core.

### Consumer application loop

- A **check-in** takes about one minute and produces Brain Age, Brain Battery, and Speed in the vendor app.
- A **focus session** has a type (Work, Entertainment, Study, Creative, Other), a duration, optional notes/voice notes, a live Focus curve, elapsed time, audio controls, and explicit session completion.
- Audio feedback can respond to focus dips using a tone, volume increase/decrease, or tempo shift.
- The vendor describes eight metrics: Brain Age, Brain Battery, Speed, Focus, Load, Stress, Sleepiness, and Alpha Peak Frequency.
- Trends are viewed over 7/30/90 days.
- The vendor emphasizes comparison against the user's own baseline rather than population averages.
- Dashes are preferable to numbers when clean signal is insufficient.

Neurable Companion should not clone proprietary metrics or imply equivalence. It can implement transparent, documented analogues such as band-power ratios, alpha peak frequency, artifact-aware quality gates, session annotations, and personal baseline comparisons.

### Research and developer surface

- Raw EEG is positioned as a Research Kit feature, not a consumer-app feature.
- LSL and CSV are the key interoperability surfaces.
- Planned processed signals/frequency bands mentioned publicly include alpha, beta, delta, and gamma.
- An open companion should treat acquisition, processing, visualization, storage, and export as separate replaceable layers.

## Public engineering signals from careers

The firmware posting publicly emphasizes:

- Embedded **C/C++** for microcontrollers, DSPs, sensors, and peripherals.
- ARM-based processor families such as STM32.
- Bluetooth-enabled wearable devices and Qualcomm or similar Bluetooth SoCs.
- EEG/biopotential sensing, possibly including TI ADS129x-class ADCs.
- Hardware bring-up, prototype validation, serial logs, oscilloscopes, logic analyzers, and repeatable testing.
- Embedded memory, power, timing, and performance constraints.
- DSP, digital filters, embedded signal processing, sensor data pipelines, bootloaders, RTOS concepts, and firmware-update flows.
- Python/Bash scripting for testing and automation.

The IT/security posting publicly emphasizes:

- Python/Bash scripting.
- AWS or similar cloud-platform familiarity.
- IAM, SSO, MFA, endpoint security, device management, vulnerability scanning, SIEM, and audit support.
- SOC 2, GDPR, HIPAA, ISO 27001, CCPA, and FedRAMP as relevant compliance contexts.
- Privacy/security review of systems, vendors, integrations, and infrastructure.

These signals imply that a credible companion architecture should have:

1. a narrow hardware ingestion boundary that can be implemented by BLE/LSL/replay/synthetic sources;
2. timestamped, channel-labelled, units-aware sample frames suitable for resource-constrained embedded pipelines;
3. pure and testable signal-processing code independent of UI;
4. local-first storage with explicit export and deletion behavior;
5. security-sensitive defaults even before cloud features exist.

## Product principles derived from the FAQ

- **Show quality before interpretation.** Poor contact, movement, chewing, talking, hair, loose fit, and interference can invalidate readings.
- **Prefer missing values over false confidence.** A quality gate should produce `None`/dash state when evidence is insufficient.
- **Compare people with themselves.** Personal baselines and trend windows are safer than universal cognitive scores.
- **Separate measurement from productivity.** Attention quality is one input into output, not a productivity score.
- **Be explicit about sleep/closed-eye confounds.** Relaxed or sleep-like states can resemble absorption under simple spectral heuristics.
- **Do not claim thought reading.** EEG reflects coarse population dynamics, not individual semantic content.
- **Make data portable.** CSV, JSON, and eventually LSL/EDF-style exports matter more than a closed dashboard.

## Initial implementation scope

Implemented now:

- deterministic 12-channel 500 Hz synthetic acquisition;
- non-blocking stream contract and ring buffer;
- relative delta/theta/alpha/beta/gamma band power;
- alpha peak frequency estimation;
- artifact/quality heuristics;
- transparent focus/load/sleepiness-style indices labelled as experimental;
- JSON/CSV session export and a CLI;
- validated CSV replay through the same acquisition boundary;
- desktop session notes, marker export, archive inventory, baseline comparison, and 7/30/90-day local trend summaries;
- optional session-duration targets with explicit completion events;
- raw time/channel and band-power heatmaps;
- static landing site explaining scope, architecture, guardrails, and demo screenshots.

Explicitly not implemented yet:

- real Neurable hardware communication;
- proprietary Neurable algorithms or metric parity;
- medical/diagnostic claims;
- thought decoding;
- cloud accounts or remote data collection;
- audio feedback coupled to media playback;
- vendor-validated Brain Age, Brain Battery, or Speed estimates.
