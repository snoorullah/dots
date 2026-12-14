pragma ComponentBehavior: Bound
import QtQuick
import qs.modules.theme
import qs.modules.common
import qs.modules.cc.parts

// One headline tile of the Observability page. It draws the tile object Obs.page() built and nothing else:
// a value only when the model has one, otherwise the dash, what is missing and the build slice that adds it.
// A Card cannot hold the focus ring outside its padding, so the tile draws its own panel surface.
Item {
  id: t
  objectName: "obsTile"
  property var tile: ({})
  property bool current: false
  readonly property string tileId: (tile && tile.id) || ""
  readonly property var trendPoints: (tile && tile.trend && tile.trend.points) || []
  readonly property bool hasProgress: !!(tile && tile.progress && tile.progress.total > 0)

  implicitHeight: body.implicitHeight + 32
  implicitWidth: 240
  Rectangle { anchors.fill: parent; color: Theme.color.surface; radius: Theme.radius.card }
  FocusRing { focused: t.current; radius: Theme.radius.card; anchors.margins: -2 }

  Column {
    id: body
    x: 16
    y: 16
    width: parent.width - 32
    spacing: 8
    opacity: (t.tile && t.tile.dim) ? 0.55 : 1

    Item {
      width: parent.width
      height: 20
      Cap { text: (t.tile && t.tile.title) || ""; anchors.verticalCenter: parent.verticalCenter }
      Rectangle {
        id: chip
        anchors.right: parent.right
        anchors.verticalCenter: parent.verticalCenter
        width: chipText.implicitWidth + 14
        height: 20
        radius: Theme.radius.chip
        color: "transparent"
        border.width: 1
        border.color: chipText.color
        DText {
          id: chipText
          objectName: "obsChip"
          anchors.centerIn: parent
          text: (t.tile && t.tile.chip) || ""
          role: "caption"
          mono: true
          font.capitalization: Font.MixedCase
          font.letterSpacing: 0
          color: text === "ACT" ? Theme.color.failed : (text === "WATCH" ? Theme.color.waiting : (text === "OK" ? Theme.color.accent : Theme.color.fgDim))
        }
      }
    }

    Row {
      id: valueRow
      width: parent.width
      spacing: 10
      DText {
        id: valueText
        objectName: "obsValue"
        text: (t.tile && t.tile.value) || "—"
        role: "display"
        mono: true
        color: text === "—" ? Theme.color.fgFaint : Theme.color.fg
      }
      DText {
        id: unitBeside
        objectName: "obsUnit"
        visible: implicitWidth <= valueRow.width - valueText.width - valueRow.spacing
        anchors.baseline: valueText.baseline
        text: (t.tile && t.tile.unit) || ""
        role: "bodyS"
        dim: true
      }
    }
    // a unit too long for the space beside the value goes under it
    DText { objectName: "obsUnit"; visible: !unitBeside.visible && text !== ""; width: parent.width; text: unitBeside.text; role: "bodyS"; dim: true; wrapMode: Text.Wrap }

    ObsViz { width: parent.width; viz: (t.tile && t.tile.viz) || ({ kind: "" }) }

    Meter { objectName: "obsProgress"; visible: t.hasProgress; width: parent.width; barHeight: 6; value: t.hasProgress ? 100 * t.tile.progress.done / t.tile.progress.total : 0 }

    Repeater {
      model: (t.tile && t.tile.lines) || []
      DText { required property string modelData; objectName: "obsLine"; width: parent.width; text: modelData; role: "bodyS"; dim: true; wrapMode: Text.Wrap }
    }

    DText { objectName: "obsNeeds"; visible: text !== ""; width: parent.width; text: (t.tile && t.tile.needs) || ""; role: "bodyS"; wrapMode: Text.Wrap }
    DText { objectName: "obsSlice"; visible: text !== ""; text: (t.tile && t.tile.slice) ? "build slice " + t.tile.slice : ""; role: "caption"; dim: true; font.capitalization: Font.MixedCase; font.letterSpacing: 0 }

    Row {
      objectName: "obsTrend"
      visible: !!(t.tile && t.tile.trend)
      spacing: 10
      Row {
        spacing: 6
        anchors.verticalCenter: parent.verticalCenter
        Repeater {
          model: 4
          Rectangle {
            id: dot
            required property int index
            readonly property int at: t.trendPoints.length - 4 + index
            readonly property bool on: at >= 0 && at < t.trendPoints.length && typeof t.trendPoints[at] === "number"
            width: 8
            height: 8
            radius: 4
            color: on ? Theme.color.accent : "transparent"
            border.width: on ? 0 : 1
            border.color: Theme.color.fgFaint
          }
        }
      }
      DText { text: (t.tile && t.tile.trend && t.tile.trend.label) || ""; role: "caption"; dim: true; font.capitalization: Font.MixedCase; font.letterSpacing: 0; anchors.verticalCenter: parent.verticalCenter }
    }
  }
}
