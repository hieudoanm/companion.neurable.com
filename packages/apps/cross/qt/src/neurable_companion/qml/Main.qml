import QtQuick
import QtQuick.Layouts
import QtQuick.Controls
import "components"
import "pages"

ApplicationWindow {
    id: win
    width: 1440
    height: 920
    minimumWidth: 1120
    minimumHeight: 760
    visible: true
    title: "Neurable Companion — 12-channel EEG"
    color: theme.bg
    property int currentPage: 0

    function formatTime(totalSeconds) {
        var s = Math.floor(totalSeconds)
        var m = Math.floor(s / 60)
        var r = s % 60
        return (m < 10 ? "0" + m : m) + ":" + (r < 10 ? "0" + r : r)
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        Sidebar {
            currentIndex: win.currentPage
            onNavigate: function(index) { win.currentPage = index }
        }

        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 0

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 72
                color: theme.bg

                Rectangle {
                    anchors.left: parent.left
                    anchors.right: parent.right
                    anchors.bottom: parent.bottom
                    height: 1
                    color: theme.line
                }

                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: 24
                    anchors.rightMargin: 24
                    spacing: 14

                    Column {
                        Layout.fillWidth: true
                        spacing: 2
                        Text {
                            text: "Headphone EEG companion workstation"
                            color: theme.text
                            font.pixelSize: 17
                            font.weight: Font.DemiBold
                        }
                        Text {
                            text: session.deviceBusy ? session.jobLabel : session.status
                            color: theme.textMuted
                            font.pixelSize: 12
                            elide: Text.ElideRight
                            width: parent.width
                        }
                    }

                    Rectangle {
                        Layout.preferredWidth: 108
                        Layout.preferredHeight: 34
                        radius: 17
                        color: session.running ? theme.successSoft : theme.surfaceAlt
                        border.width: 1
                        border.color: session.running ? theme.successBorder : theme.border
                        Row {
                            anchors.centerIn: parent
                            spacing: 7
                            Rectangle {
                                width: 7
                                height: 7
                                radius: 4
                                color: session.running ? theme.success : theme.textMuted
                                anchors.verticalCenter: parent.verticalCenter
                            }
                            Text {
                                text: session.running ? "Streaming" : "Paused"
                                color: session.running ? theme.successText : theme.textSecondary
                                font.pixelSize: 12
                                font.weight: Font.Medium
                            }
                        }
                    }

                    Text {
                        text: win.formatTime(session.elapsed)
                        color: theme.text
                        font.pixelSize: 18
                        font.weight: Font.DemiBold
                    }

                    ActionButton {
                        Layout.preferredWidth: 86
                        primary: !session.running
                        text: session.running ? "Pause" : "Start"
                        onClicked: session.running ? session.pause() : session.start()
                    }
                    ActionButton {
                        Layout.preferredWidth: 74
                        text: "Reset"
                        onClicked: session.reset()
                    }
                    ActionButton {
                        Layout.preferredWidth: 80
                        text: "Export"
                        enabled: !session.deviceBusy
                        onClicked: session.exportSession()
                    }
                    ActionButton {
                        Layout.preferredWidth: 44
                        text: theme.isDark ? "☾" : "☀"
                        onClicked: theme.toggle()
                    }
                }
            }

            StackLayout {
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.margins: 20
                currentIndex: win.currentPage

                LivePage {}
                AnalysisPage {}
                QualityPage {}
                ReviewPage {}
                SettingsPage {}
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 30
                color: theme.sidebarBg
                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: 20
                    anchors.rightMargin: 20
                    Text {
                        text: "Research software — experimental spectral heuristics are not medical, diagnostic, proprietary-vendor, or thought-decoding measurements"
                        color: theme.textMuted
                        font.pixelSize: 11
                    }
                    Item { Layout.fillWidth: true }
                    Text {
                        text: session.sourceKind === "lsl" ? "LSL input · local-first · independent" : session.sourceKind === "replay" ? "CSV replay · local file · independent" : "Synthetic 12-channel telemetry · hardware-free"
                        color: theme.textSecondary
                        font.pixelSize: 11
                    }
                }
            }
        }
    }
}
