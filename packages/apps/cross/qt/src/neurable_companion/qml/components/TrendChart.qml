import QtQuick

Canvas {
    id: chart
    property var values: []
    property var markers: []
    property color lineColor: theme.cyan

    onValuesChanged: requestPaint()
    onMarkersChanged: requestPaint()
    onWidthChanged: requestPaint()
    onHeightChanged: requestPaint()

    Connections {
        target: theme
        function onChanged() { requestPaint() }
    }

    onPaint: {
        var ctx = getContext("2d")
        ctx.reset()
        ctx.clearRect(0, 0, width, height)
        ctx.fillStyle = theme.canvasBg
        ctx.fillRect(0, 0, width, height)
        ctx.strokeStyle = theme.chartLine
        ctx.lineWidth = 1
        for (var y = 0; y <= 4; y++) {
            ctx.beginPath()
            ctx.moveTo(0, y * height / 4)
            ctx.lineTo(width, y * height / 4)
            ctx.stroke()
        }
        if (markers && markers.length) {
            ctx.font = "9px sans-serif"
            for (var m = 0; m < markers.length; m++) {
                var mx = Math.max(0, Math.min(1, markers[m].x)) * width
                ctx.strokeStyle = theme.warning
                ctx.globalAlpha = 0.62
                ctx.lineWidth = 1
                ctx.beginPath()
                ctx.moveTo(mx, 0)
                ctx.lineTo(mx, height)
                ctx.stroke()
                ctx.globalAlpha = 0.95
                ctx.fillStyle = theme.warning
                ctx.fillText(markers[m].timeLabel, Math.min(width - 30, mx + 4), 11)
            }
            ctx.globalAlpha = 1.0
        }
        if (!values || values.length < 2)
            return
        ctx.strokeStyle = lineColor
        ctx.lineWidth = 2
        ctx.beginPath()
        for (var i = 0; i < values.length; i++) {
            var x = i / (values.length - 1) * width
            var yy = height - (Math.max(0, Math.min(100, values[i])) / 100) * height
            if (i === 0) ctx.moveTo(x, yy)
            else ctx.lineTo(x, yy)
        }
        ctx.stroke()
    }
}
