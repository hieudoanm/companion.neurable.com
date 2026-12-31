import QtQuick
import QtQuick.Dialogs
import QtQuick.Layouts
import "../components"

RowLayout {
    spacing: 16

    FileDialog {
        id: replayDialog
        title: "Choose a Neurable Companion CSV export"
        nameFilters: ["Neurable Companion CSV (*.csv)", "CSV files (*.csv)"]
        onAccepted: {
            replayPathInput.text = String(replayDialog.currentFile)
            session.useReplay(String(replayDialog.currentFile))
        }
    }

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
                    Text { text: "Synthetic telemetry, validated CSV replay, or a user-provided LSL EEG inlet"; color: theme.textMuted; font.pixelSize: 11; wrapMode: Text.WordWrap; width: parent.width }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 8
                    Repeater {
                        model: [
                            { key: "synthetic", title: "Synthetic", detail: "12ch · 500 Hz · deterministic" },
                            { key: "replay", title: "CSV replay", detail: "local archive · validated schema" },
                            { key: "lsl", title: "LSL inlet", detail: "research interoperability" }
                        ]
                        delegate: Rectangle {
                            required property var modelData
                            Layout.fillWidth: true
                            Layout.preferredHeight: 68
                            radius: 10
                            color: session.sourceKind === modelData.key ? theme.accentSoft : theme.surfaceAlt
                            border.width: 1
                            border.color: session.sourceKind === modelData.key ? theme.accent : theme.border
                            Column {
                                anchors.fill: parent
                                anchors.margins: 9
                                spacing: 2
                                Text { text: modelData.title; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                                Text { text: modelData.detail; color: theme.textMuted; font.pixelSize: 9; width: parent.width; wrapMode: Text.WordWrap }
                            }
                            MouseArea {
                                anchors.fill: parent
                                cursorShape: Qt.PointingHandCursor
                                onClicked: {
                                    if (modelData.key === "synthetic") session.useSynthetic()
                                    else if (modelData.key === "lsl") session.useLSL()
                                    else replayDialog.open()
                                }
                            }
                        }
                    }
                }

                Column {
                    Layout.fillWidth: true
                    spacing: 3
                    Text { text: "Replay file"; color: theme.textSecondary; font.pixelSize: 11; font.weight: Font.Medium }
                    RowLayout {
                        width: parent.width
                        spacing: 8
                        Rectangle {
                            Layout.fillWidth: true
                            Layout.preferredHeight: 34
                            radius: 8
                            color: theme.surfaceAlt
                            border.width: 1
                            border.color: replayPathInput.activeFocus ? theme.accent : theme.border
                            TextInput {
                                id: replayPathInput
                                anchors.fill: parent
                                anchors.leftMargin: 9
                                anchors.rightMargin: 9
                                verticalAlignment: TextInput.AlignVCenter
                                color: theme.text
                                font.pixelSize: 11
                                clip: true
                                selectByMouse: true
                                text: session.replayPath
                                Text {
                                    anchors.verticalCenter: parent.verticalCenter
                                    visible: !replayPathInput.text
                                    text: "Choose or paste an exported eeg.csv path"
                                    color: theme.textMuted
                                    font.pixelSize: 11
                                }
                            }
                        }
                        ActionButton {
                            Layout.preferredWidth: 72
                            compact: true
                            text: "Browse"
                            enabled: !session.deviceBusy
                            onClicked: replayDialog.open()
                        }
                        ActionButton {
                            Layout.preferredWidth: 72
                            compact: true
                            text: "Load"
                            enabled: !session.deviceBusy
                            onClicked: session.useReplay(replayPathInput.text)
                        }
                    }
                    Text {
                        width: parent.width
                        text: session.replayStatus
                        color: session.sourceKind === "replay" ? theme.success : theme.textMuted
                        font.pixelSize: 10
                        wrapMode: Text.WordWrap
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
                        Text {
                            width: parent.width
                            text: session.sourceDetail
                            color: session.sourceKind === "synthetic" ? theme.warning : theme.success
                            font.pixelSize: 12
                            font.weight: Font.DemiBold
                            wrapMode: Text.WordWrap
                        }
                        Text { width: parent.width; text: session.status; color: theme.textMuted; font.pixelSize: 10; wrapMode: Text.WordWrap }
                        Text { width: parent.width; text: "Replay and LSL are interoperability paths, not proprietary Neurable hardware support."; color: theme.textMuted; font.pixelSize: 9; wrapMode: Text.WordWrap }
                    }
                }

                Rectangle { Layout.fillWidth: true; height: 1; color: theme.line }

                Column {
                    Layout.fillWidth: true
                    Text { text: "Analysis controls"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Window length affects live spectral estimates only; exported raw samples remain unmodified"; color: theme.textMuted; font.pixelSize: 11; wrapMode: Text.WordWrap; width: parent.width }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 8
                    Text { text: "Window"; color: theme.textSecondary; font.pixelSize: 11; Layout.preferredWidth: 54 }
                    Repeater {
                        model: [2, 4, 8, 12]
                        delegate: Rectangle {
                            required property var modelData
                            Layout.fillWidth: true
                            Layout.preferredHeight: 30
                            radius: 7
                            color: Math.round(session.analysisWindowSeconds) === modelData ? theme.accentSoft : theme.surfaceAlt
                            border.width: 1
                            border.color: Math.round(session.analysisWindowSeconds) === modelData ? theme.accent : theme.border
                            Text { anchors.centerIn: parent; text: modelData + " s"; color: theme.text; font.pixelSize: 11 }
                            MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: session.setAnalysisWindowSeconds(modelData) }
                        }
                    }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 8
                    Text { text: "Artifacts"; color: theme.textSecondary; font.pixelSize: 11; Layout.preferredWidth: 54 }
                    Repeater {
                        model: [
                            { label: "Lenient", value: 0.75 },
                            { label: "Standard", value: 1.0 },
                            { label: "Strict", value: 1.5 }
                        ]
                        delegate: Rectangle {
                            required property var modelData
                            Layout.fillWidth: true
                            Layout.preferredHeight: 30
                            radius: 7
                            color: Math.abs(session.artifactSensitivity - modelData.value) < 0.01 ? theme.accentSoft : theme.surfaceAlt
                            border.width: 1
                            border.color: Math.abs(session.artifactSensitivity - modelData.value) < 0.01 ? theme.accent : theme.border
                            Text { anchors.centerIn: parent; text: modelData.label; color: theme.text; font.pixelSize: 11 }
                            MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: session.setArtifactSensitivity(modelData.value) }
                        }
                    }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 8
                    Text { text: "Target"; color: theme.textSecondary; font.pixelSize: 11; Layout.preferredWidth: 54 }
                    Repeater {
                        model: [
                            { label: "Open", value: 0 },
                            { label: "5 min", value: 5 },
                            { label: "15 min", value: 15 },
                            { label: "25 min", value: 25 }
                        ]
                        delegate: Rectangle {
                            required property var modelData
                            Layout.fillWidth: true
                            Layout.preferredHeight: 30
                            radius: 7
                            color: Math.abs(session.sessionTargetMinutes - modelData.value) < 0.01 ? theme.accentSoft : theme.surfaceAlt
                            border.width: 1
                            border.color: Math.abs(session.sessionTargetMinutes - modelData.value) < 0.01 ? theme.accent : theme.border
                            Text { anchors.centerIn: parent; text: modelData.label; color: theme.text; font.pixelSize: 11 }
                            MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: session.setSessionTargetMinutes(modelData.value) }
                        }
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
                    Text { text: "CSV samples, metrics, events, notes, check-ins, and manifests stay on this machine"; color: theme.textMuted; font.pixelSize: 11; wrapMode: Text.WordWrap; width: parent.width }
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
                        Text { width: parent.width; text: session.lastExportPath || session.exportRoot; color: theme.textMuted; font.pixelSize: 10; wrapMode: Text.WrapAnywhere }
                    }
                }

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 8
                    ActionButton {
                        Layout.fillWidth: true
                        primary: true
                        text: "Export current session"
                        enabled: !session.deviceBusy
                        onClicked: session.exportSession()
                    }
                    ActionButton {
                        Layout.preferredWidth: 112
                        text: "Open folder"
                        onClicked: session.openExportFolder()
                    }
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
                        "Replay is labelled replay and never represented as live biological acquisition.",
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
