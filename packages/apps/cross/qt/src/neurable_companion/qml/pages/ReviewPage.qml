import QtQuick
import QtQuick.Layouts
import "../components"

RowLayout {
    spacing: 16

    Panel {
        Layout.fillWidth: true
        Layout.fillHeight: true
        Layout.preferredWidth: 2
        padding: 14

        ColumnLayout {
            anchors.fill: parent
            spacing: 12

            RowLayout {
                Layout.fillWidth: true
                Column {
                    Layout.fillWidth: true
                    Text { text: "Local session archive"; color: theme.text; font.pixelSize: 15; font.weight: Font.DemiBold }
                    Text { text: "Newest-first inventory of explicit exports stored as ordinary files on this machine"; color: theme.textMuted; font.pixelSize: 11 }
                }
                Text { text: session.archiveCount + " sessions"; color: theme.textSecondary; font.pixelSize: 12 }
                ActionButton {
                    Layout.preferredWidth: 88
                    compact: true
                    text: "Refresh"
                    enabled: !session.deviceBusy
                    onClicked: session.refreshArchive()
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 54
                radius: 10
                color: theme.surfaceAlt
                border.width: 1
                border.color: theme.border
                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: 12
                    anchors.rightMargin: 12
                    spacing: 10
                    Column {
                        Layout.fillWidth: true
                        Text { text: "Archive location"; color: theme.textMuted; font.pixelSize: 10 }
                        Text { text: session.exportRoot; color: theme.textSecondary; font.pixelSize: 11; elide: Text.ElideMiddle; width: parent.width }
                    }
                    ActionButton {
                        Layout.preferredWidth: 104
                        compact: true
                        text: "Open folder"
                        onClicked: session.openExportFolder()
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 172
                radius: 12
                color: theme.surfaceAlt
                border.width: 1
                border.color: theme.border

                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 7
                    Column {
                        Layout.fillWidth: true
                        Text { text: "Longitudinal archive summary"; color: theme.text; font.pixelSize: 13; font.weight: Font.DemiBold }
                        Text { text: "Local session counts and mean quality over 7/30/90-day windows"; color: theme.textMuted; font.pixelSize: 10 }
                    }
                    Repeater {
                        model: session.trendSummary
                        delegate: Rectangle {
                            required property var modelData
                            Layout.fillWidth: true
                            Layout.preferredHeight: 25
                            radius: 6
                            color: theme.surface
                            border.width: 1
                            border.color: theme.border
                            RowLayout {
                                anchors.fill: parent
                                anchors.leftMargin: 8
                                anchors.rightMargin: 8
                                Text { text: modelData.window; color: theme.textSecondary; font.pixelSize: 10; Layout.preferredWidth: 54 }
                                Text { text: modelData.sessions + " sessions"; color: theme.text; font.pixelSize: 10; Layout.fillWidth: true; elide: Text.ElideRight }
                                Text { text: modelData.checkins + " check-ins"; color: theme.textMuted; font.pixelSize: 10; Layout.preferredWidth: 72; elide: Text.ElideRight }
                                Text { text: modelData.meanQuality.toFixed(0) + "% quality"; color: theme.cyan; font.pixelSize: 10; font.weight: Font.DemiBold }
                            }
                        }
                    }
                    Text {
                        Layout.fillWidth: true
                        text: "Descriptive local statistics, not cognitive-aging or clinical measures."
                        color: theme.textMuted
                        font.pixelSize: 9
                        wrapMode: Text.WordWrap
                    }
                }
            }

            Flickable {
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.preferredHeight: 220
                Layout.minimumHeight: 120
                contentWidth: width
                contentHeight: archiveColumn.implicitHeight
                clip: true
                boundsBehavior: Flickable.StopAtBounds

                ColumnLayout {
                    id: archiveColumn
                    width: parent.width
                    spacing: 9

                    Rectangle {
                        visible: session.archiveCount === 0
                        Layout.fillWidth: true
                        Layout.preferredHeight: 150
                        radius: 12
                        color: theme.surfaceAlt
                        border.width: 1
                        border.color: theme.border
                        Column {
                            anchors.centerIn: parent
                            spacing: 6
                            Text { anchors.horizontalCenter: parent.horizontalCenter; text: "No archived sessions yet"; color: theme.text; font.pixelSize: 13; font.weight: Font.DemiBold }
                            Text { anchors.horizontalCenter: parent.horizontalCenter; text: "Run a session and choose Export to create a local archive"; color: theme.textMuted; font.pixelSize: 11 }
                        }
                    }

                    Repeater {
                        model: session.archiveModel
                        delegate: Rectangle {
                            required property var modelData
                            Layout.fillWidth: true
                            Layout.preferredHeight: 96
                            radius: 12
                            color: theme.surfaceAlt
                            border.width: 1
                            border.color: theme.border

                            RowLayout {
                                anchors.fill: parent
                                anchors.margins: 12
                                spacing: 12
                                Rectangle {
                                    width: 8
                                    height: 48
                                    radius: 4
                                    color: modelData.reportable ? theme.success : theme.warning
                                }
                                Column {
                                    Layout.fillWidth: true
                                    spacing: 3
                                    Row {
                                        spacing: 8
                                        Text { text: modelData.name; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                                        Text { text: modelData.sessionType; color: theme.accent; font.pixelSize: 11; font.weight: Font.Medium }
                                    }
                                    Text {
                                        width: parent.width
                                        text: modelData.sampleCount + " samples · quality " + modelData.qualityScore.toFixed(0) + "% · " + modelData.eventCount + " events · " + modelData.source
                                        color: theme.textSecondary
                                        font.pixelSize: 11
                                        elide: Text.ElideRight
                                    }
                                    Text {
                                        width: parent.width
                                        text: (modelData.hasCheckin ? "check-in present" : "no check-in") + " · " + (modelData.hasNotes ? "notes present" : "no notes")
                                        color: theme.textMuted
                                        font.pixelSize: 10
                                        elide: Text.ElideRight
                                    }
                                    Text {
                                        width: parent.width
                                        text: modelData.path
                                        color: theme.textMuted
                                        font.pixelSize: 9
                                        elide: Text.ElideMiddle
                                    }
                                }
                                ActionButton {
                                    Layout.preferredWidth: 82
                                    compact: true
                                    text: "Replay"
                                    enabled: !session.deviceBusy
                                    onClicked: session.replayArchive(modelData.samplesCsv)
                                }
                            }
                        }
                    }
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
            Layout.preferredHeight: 286
            padding: 14

            ColumnLayout {
                anchors.fill: parent
                spacing: 10
                Column {
                    Layout.fillWidth: true
                    Text { text: "Personal baseline"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Transparent comparison against your own reportable archived check-ins"; color: theme.textMuted; font.pixelSize: 11; wrapMode: Text.WordWrap; width: parent.width }
                }

                Repeater {
                    model: session.baselineModel
                    delegate: Rectangle {
                        required property var modelData
                        Layout.fillWidth: true
                        Layout.preferredHeight: 48
                        radius: 9
                        color: theme.surfaceAlt
                        border.width: 1
                        border.color: theme.border
                        RowLayout {
                            anchors.fill: parent
                            anchors.leftMargin: 10
                            anchors.rightMargin: 10
                            Column {
                                Layout.fillWidth: true
                                Text { text: modelData.label; color: theme.textSecondary; font.pixelSize: 11 }
                                Text { text: modelData.detail; color: theme.textMuted; font.pixelSize: 9; elide: Text.ElideRight; width: parent.width }
                            }
                            Text { text: modelData.value; color: theme.text; font.pixelSize: 13; font.weight: Font.DemiBold }
                        }
                    }
                }

                Text {
                    Layout.fillWidth: true
                    text: session.checkinSummary
                    color: theme.cyan
                    font.pixelSize: 11
                    wrapMode: Text.WordWrap
                }
                Item { Layout.fillHeight: true }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.fillHeight: true
            padding: 14

            ColumnLayout {
                anchors.fill: parent
                spacing: 10
                Text { text: "Review guardrails"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                Repeater {
                    model: [
                        "Archives are ordinary local files; deletion is controlled by the user through the file system.",
                        "Replay is visibly labelled and never represented as live biological acquisition.",
                        "Baseline comparisons are personal spectral summaries, not clinical norms or cognitive diagnoses.",
                        "Low-quality or missing check-ins remain absent rather than being replaced with confident-looking values."
                    ]
                    delegate: RowLayout {
                        required property var modelData
                        Layout.fillWidth: true
                        spacing: 8
                        Rectangle { width: 6; height: 6; radius: 3; color: theme.warning; Layout.alignment: Qt.AlignTop }
                        Text { Layout.fillWidth: true; text: modelData; color: theme.textSecondary; font.pixelSize: 11; wrapMode: Text.WordWrap }
                    }
                }
                Item { Layout.fillHeight: true }
                EventTimeline {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    events: session.eventModel
                }
            }
        }
    }
}
