import QtQuick

Rectangle {
    id: root
    default property alias content: container.data
    property int padding: 18

    radius: 14
    color: theme.surface
    border.width: 1
    border.color: theme.border

    Item {
        id: container
        anchors.fill: parent
        anchors.margins: root.padding
    }
}
