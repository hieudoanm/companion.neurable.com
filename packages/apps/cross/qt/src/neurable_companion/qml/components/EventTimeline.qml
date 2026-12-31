import QtQuick
import QtQuick.Layouts

ColumnLayout {
    id: timeline
    property var events: []
    spacing: 10

    function sourceColor(source) {
        if (source === "manual") return theme.cyan
        if (source === "check-in") return theme.violet
        if (source === "session") return theme.success
        return theme.warning
    }

    RowLayout {
        Layout.fillWidth: true
        Text {
            text: "Event timeline"
            color: theme.text
            font.pixelSize: 14
            font.weight: Font.DemiBold
        }
        Item { Layout.fillWidth: true }
        Text {
            text: timeline.events.length + " shown"
            color: theme.textMuted
            font.pixelSize: 10
        }
    }

    Rectangle {
        Layout.fillWidth: true
        Layout.fillHeight: true
        radius: 10
        color: theme.surfaceAlt
        border.width: 1
        border.color: theme.border
        clip: true

        ColumnLayout {
            anchors.fill: parent
            anchors.margins: 10
            spacing: 7

            Text {
                visible: !timeline.events || timeline.events.length === 0
                Layout.fillWidth: true
                Layout.fillHeight: true
                text: "No events yet. Drop a marker, run a check-in, or export a session."
                color: theme.textMuted
                font.pixelSize: 11
                wrapMode: Text.WordWrap
                verticalAlignment: Text.AlignVCenter
            }

            Repeater {
                model: timeline.events
                delegate: RowLayout {
                    required property var modelData
                    Layout.fillWidth: true
                    spacing: 8

                    Rectangle {
                        width: 7
                        height: 7
                        radius: 4
                        color: timeline.sourceColor(modelData.source)
                        Layout.alignment: Qt.AlignVCenter
                    }
                    Text {
                        text: modelData.timeLabel
                        color: theme.textMuted
                        font.pixelSize: 10
                        Layout.preferredWidth: 38
                    }
                    Text {
                        Layout.fillWidth: true
                        text: modelData.label
                        color: theme.text
                        font.pixelSize: 11
                        font.weight: Font.Medium
                        elide: Text.ElideRight
                    }
                    Text {
                        text: modelData.source
                        color: theme.textMuted
                        font.pixelSize: 9
                        Layout.preferredWidth: 38
                        horizontalAlignment: Text.AlignRight
                    }
                }
            }
            Item { Layout.fillHeight: true }
        }
    }
}
