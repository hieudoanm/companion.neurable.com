import QtQuick
import QtQuick.Layouts
import "../components"

RowLayout {
    spacing: 16

    Panel {
        Layout.fillWidth: true
        Layout.fillHeight: true

        Flickable {
            anchors.fill: parent
            contentWidth: width
            contentHeight: leftCol.implicitHeight
            clip: true
            boundsBehavior: Flickable.StopAtBounds

            ColumnLayout {
                id: leftCol
                width: parent.width
                spacing: 12

                Column {
                    Layout.fillWidth: true
                    Text { text: "Appearance"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Interface palette persisted across launches"; color: theme.textMuted; font.pixelSize: 11 }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 10
                    Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 40
                        radius: 10
                        color: theme.isDark ? theme.accentSoft : theme.surfaceAlt
                        border.width: 1
                        border.color: theme.isDark ? theme.accent : theme.border
                        Text { anchors.centerIn: parent; text: "☾  Dark"; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                        MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: theme.setMode("dark") }
                    }
                    Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 40
                        radius: 10
                        color: !theme.isDark ? theme.accentSoft : theme.surfaceAlt
                        border.width: 1
                        border.color: !theme.isDark ? theme.accent : theme.border
                        Text { anchors.centerIn: parent; text: "☀  Light"; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                        MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: theme.setMode("light") }
                    }
                }

                Rectangle { Layout.fillWidth: true; height: 1; color: theme.line }

                Column {
                    Layout.fillWidth: true
                    Text { text: "Acquisition source"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Synthetic telemetry or a user-provided Lab Streaming Layer EEG inlet"; color: theme.textMuted; font.pixelSize: 11; wrapMode: Text.WordWrap; width: parent.width }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 10
                    Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 70
                        radius: 10
                        color: session.sourceKind === "synthetic" ? theme.accentSoft : theme.surfaceAlt
                        border.width: 1
                        border.color: session.sourceKind === "synthetic" ? theme.accent : theme.border
                        Column {
                            anchors.fill: parent
                            anchors.margins: 10
                            spacing: 2
                            Text { text: "Synthetic headphone EEG"; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                            Text { text: "12 channels · 500 Hz · deterministic"; color: theme.textMuted; font.pixelSize: 10; width: parent.width; elide: Text.ElideRight }
                        }
                        MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: session.useSynthetic() }
                    }
                    Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 70
                        radius: 10
                        color: session.sourceKind === "lsl" ? theme.accentSoft : theme.surfaceAlt
                        border.width: 1
                        border.color: session.sourceKind === "lsl" ? theme.accent : theme.border
                        Column {
                            anchors.fill: parent
                            anchors.margins: 10
                            spacing: 2
                            Text { text: "Lab Streaming Layer"; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                            Text { text: "Research inlet · requires neurablecore[lsl]"; color: theme.textMuted; font.pixelSize: 10; width: parent.width; elide: Text.ElideRight }
                        }
                        MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: session.useLSL() }
                    }
                }

                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: statusCol.implicitHeight + 20
                    radius: 10
                    color: theme.surfaceAlt
                    border.width: 1
                    border.color: theme.border
                    Column {
                        id: statusCol
                        anchors.fill: parent
                        anchors.margins: 10
                        spacing: 4
                        Row {
                            spacing: 7
                            Rectangle {
                                width: 7; height: 7; radius: 4
                                anchors.verticalCenter: parent.verticalCenter
                                color: session.sourceKind === "lsl" ? theme.success : theme.warning
                            }
                            Text { text: session.sourceDetail; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                        }
                        Text { width: parent.width; text: session.status; color: theme.textMuted; font.pixelSize: 10; wrapMode: Text.WordWrap }
                        Text { width: parent.width; text: "LSL is an interoperability boundary, not proprietary Neurable hardware support."; color: theme.textMuted; font.pixelSize: 9; wrapMode: Text.WordWrap }
                    }
                }

                Item { Layout.fillHeight: true }
            }
        }
    }

    Panel {
        Layout.fillWidth: true
        Layout.fillHeight: true

        Flickable {
            anchors.fill: parent
            contentWidth: width
            contentHeight: rightCol.implicitHeight
            clip: true
            boundsBehavior: Flickable.StopAtBounds

            ColumnLayout {
                id: rightCol
                width: parent.width
                spacing: 12

                Column {
                    Layout.fillWidth: true
                    Text { text: "Local export"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "CSV samples, JSON metrics, and provenance manifests stay on this machine"; color: theme.textMuted; font.pixelSize: 11; wrapMode: Text.WordWrap; width: parent.width }
                }

                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: exportCol.implicitHeight + 22
                    radius: 10
                    color: theme.surfaceAlt
                    border.width: 1
                    border.color: theme.border
                    Column {
                        id: exportCol
                        anchors.fill: parent
                        anchors.margins: 11
                        spacing: 5
                        Text { text: session.exportStatus; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                        Text { width: parent.width; text: session.lastExportPath || "Exports are written under ~/Documents/neurable-companion/exports"; color: theme.textMuted; font.pixelSize: 10; wrapMode: Text.WrapAnywhere }
                    }
                }

                ActionButton {
                    Layout.fillWidth: true
                    primary: true
                    text: "Export current session"
                    enabled: !session.deviceBusy
                    onClicked: session.exportSession()
                }

                Rectangle { Layout.fillWidth: true; height: 1; color: theme.line }

                Column {
                    Layout.fillWidth: true
                    Text { text: "Scientific guardrails"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "These boundaries are part of the product, not fine print"; color: theme.textMuted; font.pixelSize: 11 }
                }

                Repeater {
                    model: [
                        "Synthetic telemetry is development data and never evidence about a person.",
                        "Focus, load, and sleepiness are transparent experimental spectral heuristics.",
                        "The app does not clone proprietary Neurable algorithms or claim vendor-validated metrics.",
                        "No medical, diagnostic, therapeutic, productivity, emotion-recognition, or thought-decoding claims.",
                        "No cortical source localization is inferred from headphone sensor data.",
                        "Cloud synchronization must remain optional, encrypted, exportable, and deletion-friendly if added later."
                    ]
                    delegate: RowLayout {
                        required property var modelData
                        Layout.fillWidth: true
                        spacing: 8
                        Rectangle { width: 6; height: 6; radius: 3; color: theme.warning; Layout.alignment: Qt.AlignTop }
                        Text { Layout.fillWidth: true; text: modelData; color: theme.textSecondary; font.pixelSize: 11; wrapMode: Text.WordWrap }
                    }
                }

                Rectangle { Layout.fillWidth: true; height: 1; color: theme.line }

                Column {
                    Layout.fillWidth: true
                    Text { text: "Hardware roadmap"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text {
                        Layout.fillWidth: true
                        width: parent.width
                        text: "Real wearable support should enter through a documented BLE/LSL/replay adapter behind the same non-blocking read() contract, with explicit tests for sample loss, clock drift, disconnects, charging state, and offline buffering."
                        color: theme.textMuted
                        font.pixelSize: 11
                        wrapMode: Text.WordWrap
                    }
                }

                Item { Layout.fillHeight: true }
            }
        }
    }
}
