# 03 — User stories

## Hardware-free evaluation

As a prospective contributor, I can launch the app without hardware, watch a
deterministic 12-channel stream, change theme/layout, generate artifacts, add
markers, export the session, and compare screenshots with the documented demo.

## Companion session

As a headphone-EEG operator, I can choose Work/Study/Creative/Entertainment/
Other, start a session, watch quality first, inspect focus/load/sleepiness only
when reportable, choose an optional duration target, run a check-in, write notes,
add markers, receive an explicit completion event, and export an archive I control.

## Research replay

As a researcher, I can export a CSV session, reopen it through the replay
source, verify that metrics and events remain reproducible, and use the files in
external Python/R/Jupyter workflows without a proprietary database.

## LSL laboratory workflow

As a lab operator, I can select LSL when an EEG inlet is already present. The
app treats LSL as user-provided interoperability, never as proof of proprietary
Neurable hardware support.

## Longitudinal self-review

As a returning user, I can open the Review page, see previous local sessions,
inspect quality and session type, review 7/30/90-day local summaries, compare
the latest reportable check-in with my own prior baseline, and delete files
externally if I choose.

## Artifact recovery

As an operator with poor contact, I can see which channels are flatline or high
amplitude, receive conservative recovery guidance, and watch metrics become
missing rather than misleading.

## Contributor workflow

As a developer, I can run one root validation command, inspect pure Python
metric code independently from QML, add an adapter behind the same `read()`
contract, and regenerate deterministic screenshots for review.
