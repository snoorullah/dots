import QtQuick
import qs.modules.theme

// The small chart on an Observability tile: a 270 degree gauge (weekly limit), a range bar (yield with its
// interval) or a donut (cheap share). Every number is 0..100 and comes from the tile's `viz` object; the
// target mark is drawn in the waiting tone. Nothing here knows what the number means.
Item {
  id: v
  objectName: "obsViz"
  property var viz: ({ kind: "" })
  readonly property string kind: (viz && viz.kind) || ""
  readonly property real value: Math.max(0, Math.min(100, Number(viz && viz.value) || 0))
  readonly property real proj: Math.max(0, Math.min(100, Number(viz && viz.proj) || 0))
  readonly property real lo: Math.max(0, Math.min(100, Number(viz && viz.lo) || 0))
  readonly property real hi: Math.max(0, Math.min(100, Number(viz && viz.hi) || 0))
  readonly property real mark: Math.max(0, Math.min(100, Number(viz && viz.mark) || 0))
  visible: kind === "gauge" || kind === "range" || kind === "donut"
  implicitHeight: kind === "gauge" ? 92 : (kind === "donut" ? 64 : (kind === "range" ? 18 : 0))
  implicitWidth: 120

  // gauge and donut: one Canvas, repainted when the numbers or the size change
  Canvas {
    id: cv
    visible: v.kind === "gauge" || v.kind === "donut"
    anchors.verticalCenter: parent.verticalCenter
    anchors.horizontalCenter: v.kind === "gauge" ? parent.horizontalCenter : undefined
    width: v.kind === "gauge" ? 92 : 64
    height: width
    renderTarget: Canvas.Image
    onPaint: {
      var c = getContext("2d")
      c.reset()
      var gauge = v.kind === "gauge"
      var r = width / 2 - 7, cx = width / 2, cy = height / 2
      var a0 = gauge ? Math.PI * 0.75 : -Math.PI / 2           // gauge starts bottom left and sweeps 270 degrees
      var span = gauge ? Math.PI * 1.5 : Math.PI * 2
      c.lineWidth = gauge ? 8 : 9
      c.lineCap = gauge ? "round" : "butt"
      var arc = function (frac, col) {
        if (frac <= 0) return
        c.strokeStyle = col
        c.beginPath()
        c.arc(cx, cy, r, a0, a0 + span * Math.min(1, frac), false)
        c.stroke()
      }
      arc(1, Theme.color.outlineVariant)
      if (gauge) arc(v.proj / 100, Qt.alpha(Theme.color.waiting, 0.35))
      arc(v.value / 100, Theme.color.accent)
      if (v.mark > 0) {
        const ang = a0 + span * v.mark / 100
        const ri = r - 8
        const ro = r + 8
        c.strokeStyle = Theme.color.waiting
        c.lineWidth = 2
        c.lineCap = "butt"
        c.beginPath()
        c.moveTo(cx + Math.cos(ang) * ri, cy + Math.sin(ang) * ri)
        c.lineTo(cx + Math.cos(ang) * ro, cy + Math.sin(ang) * ro)
        c.stroke()
      }
    }
    Connections { target: v; function onVizChanged() { cv.requestPaint() } }
    onWidthChanged: requestPaint()
    onVisibleChanged: requestPaint()
  }

  // range bar: the interval as a band on a hairline, the value as a tick, the target as a pale line
  Item {
    visible: v.kind === "range"
    anchors.fill: parent
    Rectangle { x: 0; width: parent.width; y: 8; height: 2; color: Theme.color.outlineVariant }
    Rectangle { x: parent.width * v.lo / 100; width: Math.max(2, parent.width * (v.hi - v.lo) / 100); y: 5; height: 8; radius: 4; color: Qt.alpha(Theme.color.accent, 0.28) }
    Rectangle { x: parent.width * v.value / 100 - 1; width: 3; y: 2; height: 14; radius: 2; color: Theme.color.accent }
    Rectangle { visible: v.mark > 0; x: parent.width * v.mark / 100; width: 2; y: 0; height: 18; color: Qt.alpha(Theme.color.fg, 0.55) }
  }
}
