import QtQuick
import QtQuick.Layouts
import "../components"

RowLayout {
    spacing: 16

    ColumnLayout {
        Layout.fillWidth: true
        Layout.fillHeight: true
        Layout.preferredWidth: 2
        spacing: 16

        RowLayout {
            Layout.fillWidth: true
            Layout.preferredHeight: 92
            Layout.maximumHeight: 92
            Layout.minimumHeight: 92
            spacing: 12

            MetricCard {
                Layout.fillWidth: true
                Layout.fillHeight: true
                label: "Focus heuristic"
                value: session.focus
                valueText: session.reportable ? "" : "—"
                detail: session.reportable ? "experimental spectral ratio" : "waiting for clean signal"
                meterColor: theme.accent
            }
            MetricCard {
                Layout.fillWidth: true
                Layout.fillHeight: true
                label: "Load heuristic"
                value: session.load
                valueText: session.reportable ? "" : "—"
                detail: session.reportable ? "transparent theta/gamma ratio" : "quality gate active"
                meterColor: theme.violet
            }
            MetricCard {
                Layout.fillWidth: true
                Layout.fillHeight: true
                label: "Sleepiness heuristic"
                value: session.sleepiness
                valueText: session.reportable ? "" : "—"
                detail: "closed-eye confound applies"
                meterColor: theme.warning
            }
            MetricCard {
                Layout.fillWidth: true
                Layout.fillHeight: true
                label: "Signal quality"
                value: session.qualityScore
                detail: session.reportable ? "reportable window" : "insufficient clean data"
                meterColor: session.qualityScore >= 55 ? theme.success : theme.error
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.fillHeight: true
            padding: 14

            ColumnLayout {
                anchors.fill: parent
                spacing: 10

                RowLayout {
                    Layout.fillWidth: true
                    Column {
                        Layout.fillWidth: true
                        Text { text: "Raw EEG traces"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                        Text { text: "Selected left/right channels · normalized independently for display"; color: theme.textMuted; font.pixelSize: 11 }
                    }
                    Text {
                        text: session.sampleCount + " samples · " + session.samplingRate.toFixed(0) + " Hz"
                        color: theme.textMuted
                        font.pixelSize: 11
                    }
                }

                EegCanvas {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    series: session.eegSeries
                }

                Text {
                    Layout.fillWidth: true
                    text: "Display normalization is visual only. Raw exported samples remain unmodified; channel labels L1–L6/R1–R6 do not imply a proprietary electrode montage."
                    color: theme.textMuted
                    font.pixelSize: 10
                    wrapMode: Text.WordWrap
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 178
            padding: 14

            ColumnLayout {
                anchors.fill: parent
                spacing: 8
                RowLayout {
                    Layout.fillWidth: true
                    Text { text: "Focus trend"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Item { Layout.fillWidth: true }
                    Text { text: session.reportable ? "reportable" : "quality gated"; color: session.reportable ? theme.success : theme.warning; font.pixelSize: 11 }
                }
                TrendChart {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    values: session.focusTrend
                    lineColor: theme.accent
                }
            }
        }
    }

    ColumnLayout {
        Layout.fillWidth: true
        Layout.fillHeight: true
        Layout.preferredWidth: 1
        spacing: 16

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 208

            ColumnLayout {
                anchors.fill: parent
                spacing: 11
                Column {
                    Layout.fillWidth: true
                    Text { text: "Session setup"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Consumer-inspired loop, local implementation"; color: theme.textMuted; font.pixelSize: 11 }
                }

                GridLayout {
                    Layout.fillWidth: true
                    columns: 3
                    columnSpacing: 8
                    rowSpacing: 8
                    Repeater {
                        model: ["Work", "Study", "Creative", "Entertainment", "Other"]
                        delegate: Rectangle {
                            required property var modelData
                            Layout.fillWidth: true
                            Layout.preferredHeight: 34
                            radius: 8
                            color: session.sessionType === modelData ? theme.accentSoft : theme.surfaceAlt
                            border.width: 1
                            border.color: session.sessionType === modelData ? theme.accent : theme.border
                            Text {
                                anchors.centerIn: parent
                                text: modelData
                                color: theme.text
                                font.pixelSize: 12
                                font.weight: Font.Medium
                            }
                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: session.setSessionType(modelData)
                            }
                        }
                    }
                }

                ActionButton {
                    Layout.fillWidth: true
                    primary: true
                    text: "Run spectral check-in"
                    onClicked: session.runCheckIn()
                }

                Text {
                    Layout.fillWidth: true
                    text: "Check-ins summarize band power, alpha peak, and quality. They are not Brain Age, Brain Battery, Speed, or clinical measurements."
                    color: theme.textMuted
                    font.pixelSize: 10
                    wrapMode: Text.WordWrap
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 190

            ColumnLayout {
                anchors.fill: parent
                spacing: 11
                Column {
                    Layout.fillWidth: true
                    Text { text: "Band power"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Relative 1–45 Hz FFT power"; color: theme.textMuted; font.pixelSize: 11 }
                }
                BandBars {
                    Layout.fillWidth: true
                    bands: session.bandModel
                }
                Text {
                    Layout.fillWidth: true
                    text: session.alphaPeak > 0 ? "Alpha peak " + session.alphaPeak.toFixed(1) + " Hz" : "Alpha peak —"
                    color: theme.cyan
                    font.pixelSize: 11
                    font.weight: Font.Medium
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 108
            Layout.maximumHeight: 108
            Layout.minimumHeight: 108

            ColumnLayout {
                anchors.fill: parent
                spacing: 7
                Column {
                    Layout.fillWidth: true
                    Text { text: "Session notes"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Plain-text notes exported with the local archive"; color: theme.textMuted; font.pixelSize: 10 }
                }
                Rectangle {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    radius: 8
                    color: theme.surfaceAlt
                    border.width: 1
                    border.color: notesInput.activeFocus ? theme.accent : theme.border
                    TextEdit {
                        id: notesInput
                        anchors.fill: parent
                        anchors.margins: 8
                        color: theme.text
                        font.pixelSize: 11
                        wrapMode: TextEdit.Wrap
                        selectByMouse: true
                        text: session.sessionNotes
                        onTextChanged: session.setSessionNotes(text)
                        Connections {
                            target: session
                            function onNotesChanged() {
                                if (notesInput.text !== session.sessionNotes)
                                    notesInput.text = session.sessionNotes
                            }
                        }
                        Text {
                            visible: !notesInput.text
                            text: "Fit, task context, artifacts, or observations…"
                            color: theme.textMuted
                            font.pixelSize: 11
                        }
                    }
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.fillHeight: true

            ColumnLayout {
                anchors.fill: parent
                spacing: 10
                Text { text: "Markers"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                RowLayout {
                    Layout.fillWidth: true
                    spacing: 7
                    Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 30
                        radius: 7
                        color: theme.surfaceAlt
                        border.width: 1
                        border.color: markerInput.activeFocus ? theme.accent : theme.border
                        TextInput {
                            id: markerInput
                            anchors.fill: parent
                            anchors.leftMargin: 8
                            anchors.rightMargin: 8
                            verticalAlignment: TextInput.AlignVCenter
                            color: theme.text
                            font.pixelSize: 10
                            clip: true
                            selectByMouse: true
                            Keys.onReturnPressed: addMarkerButton.clicked()
                            Keys.onEnterPressed: addMarkerButton.clicked()
                            Text {
                                anchors.verticalCenter: parent.verticalCenter
                                visible: !markerInput.text
                                text: "Custom marker"
                                color: theme.textMuted
                                font.pixelSize: 10
                            }
                        }
                    }
                    ActionButton {
                        id: addMarkerButton
                        Layout.preferredWidth: 48
                        compact: true
                        text: "Add"
                        onClicked: {
                            session.addMarker(markerInput.text)
                            markerInput.text = ""
                        }
                    }
                }
                RowLayout {
                    Layout.fillWidth: true
                    spacing: 8
                    ActionButton { Layout.fillWidth: true; compact: true; text: "Noise"; onClicked: session.addMarker("noise") }
                    ActionButton { Layout.fillWidth: true; compact: true; text: "Movement"; onClicked: session.addMarker("movement") }
                    ActionButton { Layout.fillWidth: true; compact: true; text: "Rest"; onClicked: session.addMarker("rest") }
                }
                EventTimeline {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    events: session.eventModel
                }
            }
        }
    }
}
