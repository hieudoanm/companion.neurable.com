import QtQuick

Canvas {
    id: canvas
    property var matrix: []
    property var rowLabels: []
    property color heatColor: theme.accent
    property color emptyColor: theme.surfaceAlt
    property bool showGrid: true

    onMatrixChanged: requestPaint()
    onWidthChanged: requestPaint()
    onHeightChanged: requestPaint()
    onHeatColorChanged: requestPaint()

    function colorWithAlpha(base, alpha) {
        return Qt.rgba(base.r, base.g, base.b, alpha)
    }

    onPaint: {
        var ctx = getContext("2d")
        ctx.reset()
        ctx.fillStyle = theme.canvasBg
        ctx.fillRect(0, 0, width, height)
        if (!matrix || matrix.length === 0) {
            ctx.fillStyle = theme.textMuted
            ctx.font = "11px sans-serif"
            ctx.textAlign = "center"
            ctx.fillText("Waiting for samples", width / 2, height / 2)
            return
        }

        var rows = matrix.length
        var cols = matrix[0] ? matrix[0].length : 0
        if (cols === 0)
            return
        var labelWidth = rowLabels && rowLabels.length ? 34 : 0
        var plotWidth = width - labelWidth
        var cellWidth = plotWidth / cols
        var cellHeight = height / rows

        for (var row = 0; row < rows; row++) {
            for (var col = 0; col < cols; col++) {
                var value = Math.max(0, Math.min(1, Number(matrix[row][col] || 0)))
                ctx.fillStyle = colorWithAlpha(heatColor, 0.06 + value * 0.94)
                ctx.fillRect(labelWidth + col * cellWidth, row * cellHeight, Math.max(1, cellWidth), Math.max(1, cellHeight))
                if (showGrid) {
                    ctx.strokeStyle = colorWithAlpha(theme.border, 0.45)
                    ctx.lineWidth = 0.5
                    ctx.strokeRect(labelWidth + col * cellWidth, row * cellHeight, cellWidth, cellHeight)
                }
            }
        }

        if (rowLabels && rowLabels.length) {
            ctx.fillStyle = theme.textMuted
            ctx.font = "9px sans-serif"
            ctx.textAlign = "right"
            ctx.textBaseline = "middle"
            for (var labelRow = 0; labelRow < Math.min(rows, rowLabels.length); labelRow++) {
                ctx.fillText(String(rowLabels[labelRow]), labelWidth - 6, (labelRow + 0.5) * cellHeight)
            }
        }
    }
}
