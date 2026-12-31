import QtQuick

Canvas {
    id: canvas
    property var series: []

    onSeriesChanged: requestPaint()

    Connections {
        target: theme
        function onChanged() { canvas.requestPaint() }
    }
    onWidthChanged: requestPaint()
    onHeightChanged: requestPaint()

    onPaint: {
        var ctx = getContext("2d")
        ctx.reset()
        ctx.clearRect(0, 0, width, height)
        ctx.fillStyle = theme.canvasBg
        ctx.fillRect(0, 0, width, height)

        var rows = series && series.length ? series.length : 1
        var rowH = height / rows
        ctx.strokeStyle = theme.gridLine
        ctx.lineWidth = 1
        for (var g = 0; g <= rows; g++) {
            ctx.beginPath()
            ctx.moveTo(0, g * rowH)
            ctx.lineTo(width, g * rowH)
            ctx.stroke()
        }

        var colors = ["#4CB8FF", "#8B5CF6", "#4ADE80", "#FACC15", "#F97316", "#F87171", "#5E6AD2", "#22D3EE"]
        for (var ch = 0; ch < rows; ch++) {
            var values = series[ch]
            if (!values || values.length < 2)
                continue
            var center = ch * rowH + rowH / 2
            ctx.strokeStyle = colors[ch % colors.length]
            ctx.globalAlpha = 0.92
            ctx.lineWidth = 1.35
            ctx.beginPath()
            for (var i = 0; i < values.length; i++) {
                var x = i / (values.length - 1) * width
                var y = center - values[i] * rowH * 0.37
                if (i === 0) ctx.moveTo(x, y)
                else ctx.lineTo(x, y)
            }
            ctx.stroke()
        }
        ctx.globalAlpha = 1.0
    }
}
