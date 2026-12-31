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

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 270
            Layout.maximumHeight: 270
            Layout.minimumHeight: 270
            padding: 14
            ColumnLayout {
                anchors.fill: parent
                spacing: 8
                RowLayout {
                    Layout.fillWidth: true
                    Column {
                        Layout.fillWidth: true
                        Text { text: "Focus trajectory"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                        Text { text: "Experimental beta/gamma-to-alpha/theta heuristic"; color: theme.textMuted; font.pixelSize: 11 }
                    }
                    Text { text: session.reportable ? "quality gate open" : "quality gated"; color: session.reportable ? theme.success : theme.warning; font.pixelSize: 11 }
                }
                TrendChart { Layout.fillWidth: true; Layout.fillHeight: true; values: session.focusTrend; lineColor: theme.accent }
            }
        }

        RowLayout {
            Layout.fillWidth: true
            Layout.preferredHeight: 250
            Layout.maximumHeight: 250
            Layout.minimumHeight: 250
            spacing: 16

            Panel {
                Layout.fillWidth: true
                Layout.fillHeight: true
                padding: 14
                ColumnLayout {
                    anchors.fill: parent
                    spacing: 8
                    Text { text: "Load trajectory"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    TrendChart { Layout.fillWidth: true; Layout.fillHeight: true; values: session.loadTrend; lineColor: theme.violet }
                }
            }
            Panel {
                Layout.fillWidth: true
                Layout.fillHeight: true
                padding: 14
                ColumnLayout {
                    anchors.fill: parent
                    spacing: 8
                    Text { text: "Sleepiness trajectory"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    TrendChart { Layout.fillWidth: true; Layout.fillHeight: true; values: session.sleepinessTrend; lineColor: theme.warning }
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 190
            Layout.maximumHeight: 190
            Layout.minimumHeight: 190
            padding: 14
            ColumnLayout {
                anchors.fill: parent
                spacing: 8
                Text { text: "Quality trajectory"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                TrendChart { Layout.fillWidth: true; Layout.fillHeight: true; values: session.qualityTrend; lineColor: theme.success }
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
            Layout.preferredHeight: 236
            ColumnLayout {
                anchors.fill: parent
                spacing: 11
                Column {
                    Layout.fillWidth: true
                    Text { text: "Spectral composition"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Mean relative band power across 12 channels"; color: theme.textMuted; font.pixelSize: 11 }
                }
                BandBars { Layout.fillWidth: true; bands: session.bandModel }
                Item { Layout.fillHeight: true }
                Text {
                    Layout.fillWidth: true
                    text: "These spectral inputs are exported separately from downstream heuristics so the calculation remains inspectable."
                    color: theme.textMuted
                    font.pixelSize: 10
                    wrapMode: Text.WordWrap
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 196
            ColumnLayout {
                anchors.fill: parent
                spacing: 7
                Text { text: "Session inventory"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                RowLayout { Layout.fillWidth: true; Text { text: "Channels"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.channelCount; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                RowLayout { Layout.fillWidth: true; Text { text: "Samples"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.sampleCount; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                RowLayout { Layout.fillWidth: true; Text { text: "Sampling rate"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.samplingRate.toFixed(0) + " Hz"; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                RowLayout { Layout.fillWidth: true; Text { text: "Events"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.eventCount; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                RowLayout { Layout.fillWidth: true; Text { text: "Session type"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.sessionType; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                Rectangle { Layout.fillWidth: true; height: 1; color: theme.line }
                Text { text: "Last export"; color: theme.textSecondary; font.pixelSize: 11 }
                Text {
                    Layout.fillWidth: true
                    text: session.lastExportPath || session.exportStatus
                    color: session.lastExportPath ? theme.accent : theme.textMuted
                    font.pixelSize: 10
                    wrapMode: Text.WrapAnywhere
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.fillHeight: true
            EventTimeline {
                anchors.fill: parent
                events: session.eventModel
            }
        }
    }
}
