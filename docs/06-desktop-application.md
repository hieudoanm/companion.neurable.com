# 06 — Desktop application

## Shell

The shell contains a navigation sidebar, a header with status/session controls,
a page stack, and a persistent scientific-guardrail footer.

Header controls:

- Start/Pause
- Reset
- Export
- Dark/light theme toggle
- elapsed session time
- streaming/paused state
- worker/job status when busy

## Live session page

Purpose: operate the current acquisition safely.

Required elements:

- Focus, load, sleepiness, and signal-quality metric cards.
- Raw EEG traces for a representative left/right channel subset.
- Display-normalization warning.
- Focus trend chart with marker positions when available.
- Session type selector.
- Spectral check-in action.
- Band-power bars and alpha peak.
- Manual marker buttons and event timeline.

## Analysis page

Purpose: inspect temporal evolution and spectral composition.

Required elements:

- Focus trajectory.
- Load and sleepiness trajectories.
- Quality trajectory.
- Time/channel heatmap for the current raw window.
- Channel band-power heatmap.
- Spectral composition bars.
- Session inventory and event timeline.
- Quality-gate state in every metric header.

## Quality page

Purpose: make artifact state actionable before interpretation.

Required elements:

- Quality score, artifact ratio, mean peak-to-peak, flatline count, and high-
  amplitude count.
- Per-channel quality cards.
- Active warnings or an explicit no-alert state.
- Operator guidance for fit, hair, motion, chewing/talking, charging/wired-use,
  and electrical interference.
- Artifact states must be visually distinct without implying clinical channel
  localization.

## Review page

Purpose: preserve and reopen local history.

Required elements:

- Newest-first archive inventory.
- Session type, date/time, sample count, quality, events, and export path.
- Baseline comparison panel when prior reportable check-ins exist.
- Replay selected archive action.
- Refresh archive action.
- Export/notes/check-in status.
- Clear statement that files are ordinary local user data.

## Settings page

Purpose: configure acquisition, analysis, export, and guardrails.

Required elements:

- Theme selector.
- Source selector: synthetic, CSV replay, LSL.
- CSV replay file picker and validation status.
- Analysis-window and artifact-sensitivity controls.
- Session-duration target selection and completion behavior.
- Export directory display and explicit export action.
- Scientific guardrails and hardware roadmap.

## Accessibility and responsiveness

- Minimum desktop layout remains usable at compact widths.
- Text has sufficient contrast in both themes.
- Color is never the only quality indicator; text state is also present.
- Charts include textual labels and units/percentages where applicable.
