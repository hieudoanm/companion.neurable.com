import QtQuick

Rectangle {
    id: root
    property string text: ""
    property bool primary: false
    property bool compact: false
    signal clicked()

    height: compact ? 30 : 34
    radius: 8
    opacity: enabled ? 1.0 : 0.55
    color: root.primary
        ? (area.pressed ? theme.accentPressed : area.containsMouse ? theme.accentHover : theme.accent)
        : (area.pressed ? theme.surfaceAlt : area.containsMouse ? theme.hover : "transparent")
    border.width: root.primary ? 0 : 1
    border.color: root.primary ? "transparent" : theme.border

    Text {
        anchors.centerIn: parent
        text: root.text
        color: root.primary ? theme.onAccent : theme.textSecondary
        font.pixelSize: 13
        font.weight: Font.Medium
    }

    MouseArea {
        id: area
        anchors.fill: parent
        enabled: root.enabled
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        onClicked: root.clicked()
    }
}
