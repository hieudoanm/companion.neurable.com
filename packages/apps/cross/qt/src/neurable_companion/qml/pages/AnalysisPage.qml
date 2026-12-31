import QtQuick
import QtQuick.Layouts
import "../components"

RowLayout {
    spacing: 16

    ColumnLayout {
        Layout.fillWidth: true
        Layout.fillHeight: true
        Layout.preferredWidth: 2
        spacing: 12

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 195
            Layout.maximumHeight: 195
            Layout.minimumHeight: 195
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
                TrendChart { Layout.fillWidth: true; Layout.fillHeight: true; values: session.focusTrend; markers: session.trendMarkers; lineColor: theme.accent }
            }
        }

        RowLayout {
            Layout.fillWidth: true
            Layout.preferredHeight: 155
            Layout.maximumHeight: 155
            Layout.minimumHeight: 155
            spacing: 12

            Panel {
                Layout.fillWidth: true
                Layout.fillHeight: true
                padding: 14
                ColumnLayout {
                    anchors.fill: parent
                    spacing: 8
                    RowLayout { Layout.fillWidth: true; Text { text: "Load trajectory"; color: theme.text; font.pixelSize: 13; font.weight: Font.DemiBold } Item { Layout.fillWidth: true } Text { text: session.reportable ? "reportable" : "gated"; color: session.reportable ? theme.success : theme.warning; font.pixelSize: 10 } }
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
                    RowLayout { Layout.fillWidth: true; Text { text: "Sleepiness trajectory"; color: theme.text; font.pixelSize: 13; font.weight: Font.DemiBold } Item { Layout.fillWidth: true } Text { text: session.reportable ? "reportable" : "gated"; color: session.reportable ? theme.success : theme.warning; font.pixelSize: 10 } }
                    TrendChart { Layout.fillWidth: true; Layout.fillHeight: true; values: session.sleepinessTrend; lineColor: theme.warning }
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 220
            Layout.maximumHeight: 220
            Layout.minimumHeight: 220
            padding: 14
            ColumnLayout {
                anchors.fill: parent
                spacing: 8
                RowLayout {
                    Layout.fillWidth: true
                    Column {
                        Layout.fillWidth: true
                        Text { text: "Time × channel heatmap"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                        Text { text: "RMS amplitude in the active analysis window · display normalization only"; color: theme.textMuted; font.pixelSize: 10 }
                    }
                    Text { text: session.analysisWindowSeconds.toFixed(0) + " s window"; color: theme.textMuted; font.pixelSize: 11 }
                }
                HeatmapCanvas {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    matrix: session.rawHeatmap
                    rowLabels: ["L1", "L2", "L3", "L4", "L5", "L6", "R1", "R2", "R3", "R4", "R5", "R6"]
                    heatColor: theme.cyan
                }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.fillHeight: true
            Layout.minimumHeight: 140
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
        spacing: 12

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 216
            Layout.maximumHeight: 216
            Layout.minimumHeight: 216
            ColumnLayout {
                anchors.fill: parent
                spacing: 9
                Column {
                    Layout.fillWidth: true
                    Text { text: "Spectral composition"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { text: "Mean relative band power across 12 channels"; color: theme.textMuted; font.pixelSize: 10 }
                }
                BandBars { Layout.fillWidth: true; bands: session.bandModel }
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
            Layout.preferredHeight: 218
            Layout.maximumHeight: 218
            Layout.minimumHeight: 218
            padding: 12
            ColumnLayout {
                anchors.fill: parent
                spacing: 7
                Column {
                    Layout.fillWidth: true
                    Text { text: "Band × channel heatmap"; color: theme.text; font.pixelSize: 13; font.weight: Font.DemiBold }
                    Text { text: "Normalized within each band for spatial comparison"; color: theme.textMuted; font.pixelSize: 10 }
                }
                HeatmapCanvas {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    matrix: session.bandHeatmap
                    rowLabels: ["δ", "θ", "α", "β", "γ"]
                    heatColor: theme.violet
                }
                Text { text: "columns: L1–L6 then R1–R6 · labels are neutral, not a proprietary montage"; color: theme.textMuted; font.pixelSize: 9 }
            }
        }

        Panel {
            Layout.fillWidth: true
            Layout.preferredHeight: 190
            Layout.maximumHeight: 190
            Layout.minimumHeight: 190
            ColumnLayout {
                anchors.fill: parent
                spacing: 6
                Text { text: "Session inventory"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                RowLayout { Layout.fillWidth: true; Text { text: "Channels"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.channelCount; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                RowLayout { Layout.fillWidth: true; Text { text: "Samples"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.sampleCount; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                RowLayout { Layout.fillWidth: true; Text { text: "Events"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.eventCount; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                RowLayout { Layout.fillWidth: true; Text { text: "Source"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.sourceKind; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                RowLayout { Layout.fillWidth: true; Text { text: "Session type"; color: theme.textSecondary; font.pixelSize: 11 } Item { Layout.fillWidth: true } Text { text: session.sessionType; color: theme.text; font.pixelSize: 11; font.weight: Font.DemiBold } }
                Rectangle { Layout.fillWidth: true; height: 1; color: theme.line }
                Text {
                    Layout.fillWidth: true
                    text: session.checkinSummary
                    color: theme.cyan
                    font.pixelSize: 10
                    wrapMode: Text.WordWrap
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
