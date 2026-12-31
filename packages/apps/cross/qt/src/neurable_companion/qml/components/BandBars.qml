import QtQuick
import QtQuick.Layouts

ColumnLayout {
    property var bands: []
    spacing: 11

    Repeater {
        model: bands
        delegate: RowLayout {
            required property var modelData
            Layout.fillWidth: true
            spacing: 10

            Text {
                text: modelData.name
                color: theme.textSecondary
                font.pixelSize: 11
                Layout.preferredWidth: 48
            }
            Item {
                Layout.fillWidth: true
                Layout.preferredHeight: 8

                Rectangle {
                    anchors.fill: parent
                    radius: 4
                    color: theme.line
                }
                Rectangle {
                    anchors.left: parent.left
                    width: Math.max(2, parent.width * Math.min(65, modelData.value) / 65)
                    height: parent.height
                    radius: 4
                    gradient: Gradient {
                        orientation: Gradient.Horizontal
                        GradientStop { position: 0; color: theme.accent }
                        GradientStop { position: 1; color: theme.cyan }
                    }
                }
            }
            Text {
                text: modelData.value.toFixed(1) + "%"
                color: theme.text
                font.pixelSize: 11
                Layout.preferredWidth: 48
                horizontalAlignment: Text.AlignRight
            }
        }
    }
}
