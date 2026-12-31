import QtQuick
import QtQuick.Layouts

Rectangle {
    id: sidebar
    property int currentIndex: 0
    signal navigate(int index)

    Layout.fillHeight: true
    Layout.preferredWidth: 218
    color: theme.sidebarBg
    border.width: 0

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 14
        spacing: 4

        RowLayout {
            Layout.fillWidth: true
            Layout.bottomMargin: 18
            spacing: 10
            Rectangle {
                width: 29
                height: 29
                radius: 8
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: theme.accent }
                    GradientStop { position: 1; color: theme.cyan }
                }
                Text {
                    anchors.centerIn: parent
                    text: "N"
                    color: "white"
                    font.pixelSize: 14
                    font.weight: Font.Bold
                }
            }
            Column {
                Layout.fillWidth: true
                spacing: 1
                Text { text: "Neurable Companion"; color: theme.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                Text { text: "12-channel EEG"; color: theme.textMuted; font.pixelSize: 11 }
            }
        }

        Repeater {
            model: [
                { label: "Live session", index: 0 },
                { label: "Analysis", index: 1 },
                { label: "Quality", index: 2 },
                { label: "Review", index: 3 },
                { label: "Settings", index: 4 }
            ]
            delegate: Rectangle {
                required property var modelData
                Layout.fillWidth: true
                Layout.preferredHeight: 34
                radius: 8
                color: sidebar.currentIndex === modelData.index ? theme.accentSoft : (navArea.containsMouse ? theme.hover : "transparent")

                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: 10
                    anchors.rightMargin: 10
                    spacing: 9
                    Rectangle {
                        width: 6
                        height: 6
                        radius: 3
                        color: sidebar.currentIndex === modelData.index ? theme.cyan : theme.textMuted
                    }
                    Text {
                        text: modelData.label
                        color: sidebar.currentIndex === modelData.index ? theme.text : theme.textSecondary
                        font.pixelSize: 13
                        font.weight: sidebar.currentIndex === modelData.index ? Font.Medium : Font.Normal
                    }
                }
                MouseArea {
                    id: navArea
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onClicked: sidebar.navigate(modelData.index)
                }
            }
        }

        Item { Layout.fillHeight: true }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 82
            radius: 12
            color: theme.surfaceAlt
            border.width: 1
            border.color: theme.border
            Column {
                anchors.fill: parent
                anchors.margins: 12
                spacing: 4
                Text { text: "Acquisition"; color: theme.text; font.pixelSize: 12; font.weight: Font.DemiBold }
                Text {
                    width: parent.width
                    text: session.sourceKind === "lsl" ? "LSL inlet · research interoperability" : (session.sourceKind === "replay" ? "CSV replay · local archive" : "Synthetic hardware-free telemetry")
                    color: theme.textMuted
                    font.pixelSize: 11
                    wrapMode: Text.WordWrap
                }
            }
        }
    }
}
