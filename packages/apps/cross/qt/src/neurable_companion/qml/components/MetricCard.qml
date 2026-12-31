import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    property string label: ""
    property real value: 0
    property string detail: ""
    property color meterColor: theme.accent
    property string suffix: "%"
    property string valueText: ""

    radius: 13
    color: theme.surface
    border.width: 1
    border.color: theme.border

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 15
        spacing: 8

        RowLayout {
            Layout.fillWidth: true
            Text {
                text: root.label
                color: theme.textSecondary
                font.pixelSize: 12
                font.weight: Font.Medium
                elide: Text.ElideRight
                Layout.fillWidth: true
            }
            Text {
                text: root.valueText.length ? root.valueText : Math.round(root.value) + root.suffix
                color: theme.text
                font.pixelSize: 21
                font.weight: Font.DemiBold
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 5
            radius: 3
            color: theme.line
            Rectangle {
                width: parent.width * Math.max(0, Math.min(100, root.value)) / 100
                height: parent.height
                radius: parent.radius
                color: root.meterColor
                Behavior on width { NumberAnimation { duration: 180; easing.type: Easing.OutCubic } }
            }
        }

        Text {
            text: root.detail
            color: theme.textMuted
            font.pixelSize: 11
            elide: Text.ElideRight
            Layout.fillWidth: true
        }
    }
}
