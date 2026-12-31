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
                Layout.fillWidth: true; Layout.fillHeight: true
                label: "Quality"; value: session.qualityScore
                detail: session.reportable ? "clean enough for display" : "metrics suppressed"
                meterColor: session.qualityScore >= 55 ? theme.success : theme.error
            }
            MetricCard {
                Layout.fillWidth: true; Layout.fillHeight: true
                label: "Artifact"; value: session.artifactRatio
                detail: "transient samples in current window"
                meterColor: session.artifactRatio > 8 ? theme.warning : theme.cyan
            }
            MetricCard {
                Layout.fillWidth: true; Layout.fillHeight: true
                label: "Mean p-p"; value: session.meanPeakToPeak; suffix: " µV"
                detail: "synthetic units in development mode"
                meterColor: theme.violet
            }
            MetricCard {
                Layout.fillWidth: true; Layout.fillHeight: true
                label: "Flatline"; value: session.flatlineCount; suffix: ""
                detail: "low-variance channels"
                meterColor: session.flatlineCount ? theme.error : theme.success
            }
            MetricCard {
                Layout.fillWidth: true; Layout.fillHeight: true
                label: "High amp"; value: session.highAmplitudeCount; suffix: ""
                detail: "clipping/contact suspects"
                meterColor: session.highAmplitudeCount ? theme.error : theme.success
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.fillHeight: true
            ColumnLayout {
                anchors.fill: parent
                spacing: 12
                Column {
                    Layout.fillWidth: true
                    Text { text: "Channel quality"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Neutral L/R labels — not a proprietary electrode montage"; color: theme.textMuted; font.pixelSize: 11 }
                }

                GridLayout {
                    Layout.fillWidth: true
                    columns: 3
                    columnSpacing: 10
                    rowSpacing: 10
                    Repeater {
                        model: session.channelModel
                        delegate: Rectangle {
                            required property var modelData
                            Layout.fillWidth: true
                            Layout.preferredHeight: 72
                            radius: 11
                            color: theme.surfaceAlt
                            border.width: 1
                            border.color: modelData.state === "ok" ? theme.successBorder : modelData.state === "quiet" ? theme.border : theme.error
                            Column {
                                anchors.fill: parent
                                anchors.margins: 10
                                spacing: 3
                                Row {
                                    spacing: 6
                                    Rectangle {
                                        width: 7; height: 7; radius: 4
                                        anchors.verticalCenter: parent.verticalCenter
                                        color: modelData.state === "ok" ? theme.success : modelData.state === "quiet" ? theme.textMuted : theme.error
                                    }
                                    Text { text: modelData.name; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                                }
                                Text { text: modelData.state; color: theme.textMuted; font.pixelSize: 10 }
                                Text { text: modelData.peakToPeak.toFixed(1) + " µV p-p"; color: theme.textSecondary; font.pixelSize: 10 }
                            }
                        }
                    }
                }
                Item { Layout.fillHeight: true }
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
            Layout.fillHeight: true
            ColumnLayout {
                anchors.fill: parent
                spacing: 11
                Column {
                    Layout.fillWidth: true
                    Text { text: "Artifact alerts"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Conservative operator warnings from simple quality rules"; color: theme.textMuted; font.pixelSize: 11; wrapMode: Text.WordWrap; width: parent.width }
                }
                Repeater {
                    model: session.warningModel
                    delegate: Rectangle {
                        required property var modelData
                        Layout.fillWidth: true
                        Layout.preferredHeight: 54
                        radius: 10
                        color: modelData.severity === "ok" ? theme.successSoft : theme.surfaceAlt
                        border.width: 1
                        border.color: modelData.severity === "ok" ? theme.successBorder : modelData.severity === "critical" ? theme.error : theme.warning
                        RowLayout {
                            anchors.fill: parent
                            anchors.leftMargin: 11
                            anchors.rightMargin: 11
                            Rectangle {
                                width: 8; height: 8; radius: 4
                                color: modelData.severity === "ok" ? theme.success : modelData.severity === "critical" ? theme.error : theme.warning
                            }
                            Text {
                                Layout.fillWidth: true
                                text: modelData.title
                                color: theme.text
                                font.pixelSize: 12
                                wrapMode: Text.WordWrap
                            }
                        }
                    }
                }
                Item { Layout.fillHeight: true }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 238
            ColumnLayout {
                anchors.fill: parent
                spacing: 9
                Text { text: "Quality playbook"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                Repeater {
                    model: [
                        "Move hair clear of the ear cushions and reseat the headphones.",
                        "Sit still during the first seconds of a reading; chewing and talking can artifact the signal.",
                        "Treat charging or wired-operation periods as acquisition-invalid unless hardware documentation says otherwise.",
                        "Prefer a dash or missing value over a confident-looking metric during artifact."
                    ]
                    delegate: RowLayout {
                        required property var modelData
                        Layout.fillWidth: true
                        spacing: 8
                        Rectangle { width: 6; height: 6; radius: 3; color: theme.cyan; Layout.alignment: Qt.AlignTop }
                        Text { Layout.fillWidth: true; text: modelData; color: theme.textSecondary; font.pixelSize: 11; wrapMode: Text.WordWrap }
                    }
                }
            }
        }
    }
}
