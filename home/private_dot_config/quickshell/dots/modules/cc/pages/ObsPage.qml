pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Layouts
import qs.modules.theme
import qs.modules.common
import qs.modules.overview
import qs.modules.cc.parts
import "../js/Obs.js" as OB

// Observability: six headline tiles, two panels that wait for later slices, what to act on, and how much
// of each data source is there. It reads obs/report-latest.json through CcState and never runs a query.
// A tile whose data does not exist says what is missing and which build slice adds it; it never shows a guess.
Flickable {
  id: pg
  objectName: "obsPage"
  property bool dim: false
  clip: true
  contentWidth: width
  contentHeight: col.height + 48
  boundsBehavior: Flickable.StopAtBounds

  readonly property var vm: OB.page(CcState.offloadReport, Feed.nowTs)
  property int cur: 0
  readonly property int tileCount: 6

  // keep the keyboard tile inside the viewport
  function reveal(item) {
    var y = item.mapToItem(pg.contentItem, 0, 0).y
    if (y < pg.contentY) pg.contentY = Math.max(0, y - 24)
    else if (y + item.height > pg.contentY + pg.height) pg.contentY = y + item.height - pg.height + 24
  }

  // The view offers every resolved action here first. Tiles run in reading order, so every move key steps one tile.
  function handleKey(res, st) {
    if (st.page !== "obs") return false
    var a = res.action, n = Number(res.arg) || 0
    if (a === "move" || a === "col") pg.cur = Math.max(0, Math.min(pg.tileCount - 1, pg.cur + n))
    else if (a === "page") pg.cur = Math.max(0, Math.min(pg.tileCount - 1, pg.cur + n * 3))
    else if (a === "top") pg.cur = 0
    else if (a === "bottom") pg.cur = pg.tileCount - 1
    else return false
    return true
  }

  // width of a share of a row of `n` cards with the column spacing taken out
  function share(frac, n) { return (col.width - (n - 1) * col.spacing) * frac }

  ColumnLayout {
    id: col
    x: 24
    y: 24
    width: pg.width - 48
    spacing: 16

    Row {
      spacing: 12
      DText { text: "Observability"; role: "headline"; anchors.verticalCenter: parent.verticalCenter }
      DText { objectName: "obsWeek"; text: pg.vm.header.week; role: "body"; dim: true; anchors.verticalCenter: parent.verticalCenter }
      DText { objectName: "obsData"; text: pg.vm.header.text; role: "body"; mono: true; color: pg.vm.header.dataOk >= 6 ? Theme.color.fg : Theme.color.waiting; anchors.verticalCenter: parent.verticalCenter }
    }

    Card {
      objectName: "obsEmpty"
      visible: pg.vm.empty
      Layout.fillWidth: true
      pad: 16
      Column {
        width: parent.width
        spacing: 6
        Cap { text: "NO REPORT YET" }
        DText { width: parent.width; wrapMode: Text.Wrap; text: "Nothing has written obs/report-latest.json. Run dots-overview obs report --write. Every tile below says what it still needs."; role: "bodyS"; dim: true }
      }
    }

    // row 1: weekly limit, Claude's week (waits for OB10), net saved
    RowLayout {
      Layout.fillWidth: true
      spacing: col.spacing
      ObsTile { id: t0; objectName: "obsTile"; Layout.preferredWidth: pg.share(0.25, 3); Layout.fillHeight: true; tile: pg.vm.tiles[0]; current: pg.cur === 0 && CcState.zone === "list"; opacity: pg.dim ? 0.6 : 1; onCurrentChanged: if (current) pg.reveal(t0) }
      WaitCard { Layout.preferredWidth: pg.share(0.5, 3); Layout.fillHeight: true; title: "CLAUDE'S WEEK"; need: "needs the limit tee rows by day (I1), then panels and drill-downs"; slice: "OB10" }
      ObsTile { id: t1; objectName: "obsTile"; Layout.preferredWidth: pg.share(0.25, 3); Layout.fillHeight: true; tile: pg.vm.tiles[1]; current: pg.cur === 1 && CcState.zone === "list"; opacity: pg.dim ? 0.6 : 1; onCurrentChanged: if (current) pg.reveal(t1) }
    }

    // row 2: yield, cheap share, overhead, minutes
    RowLayout {
      Layout.fillWidth: true
      spacing: col.spacing
      ObsTile { id: t2; objectName: "obsTile"; Layout.preferredWidth: pg.share(0.25, 4); Layout.fillHeight: true; tile: pg.vm.tiles[2]; current: pg.cur === 2 && CcState.zone === "list"; opacity: pg.dim ? 0.6 : 1; onCurrentChanged: if (current) pg.reveal(t2) }
      ObsTile { id: t3; objectName: "obsTile"; Layout.preferredWidth: pg.share(0.25, 4); Layout.fillHeight: true; tile: pg.vm.tiles[3]; current: pg.cur === 3 && CcState.zone === "list"; opacity: pg.dim ? 0.6 : 1; onCurrentChanged: if (current) pg.reveal(t3) }
      ObsTile { id: t4; objectName: "obsTile"; Layout.preferredWidth: pg.share(0.25, 4); Layout.fillHeight: true; tile: pg.vm.tiles[4]; current: pg.cur === 4 && CcState.zone === "list"; opacity: pg.dim ? 0.6 : 1; onCurrentChanged: if (current) pg.reveal(t4) }
      ObsTile { id: t5; objectName: "obsTile"; Layout.preferredWidth: pg.share(0.25, 4); Layout.fillHeight: true; tile: pg.vm.tiles[5]; current: pg.cur === 5 && CcState.zone === "list"; opacity: pg.dim ? 0.6 : 1; onCurrentChanged: if (current) pg.reveal(t5) }
    }

    // row 3: where the jobs ended up (waits for OB10), and what to act on
    RowLayout {
      Layout.fillWidth: true
      spacing: col.spacing
      WaitCard { Layout.preferredWidth: pg.share(0.58, 2); Layout.fillHeight: true; title: "WHERE OFFLOADED JOBS ENDED UP"; need: "needs outcome records (I2) and rework (I7), then panels and drill-downs"; slice: "OB10" }
      Card {
        objectName: "obsAct"
        Layout.preferredWidth: pg.share(0.42, 2)
        Layout.fillHeight: true
        pad: 16
        Column {
          width: parent.width
          spacing: 10
          Row {
            width: parent.width
            spacing: 10
            Cap { text: "ACT ON THIS" }
            DText { text: "max 3"; role: "caption"; dim: true; font.capitalization: Font.MixedCase; font.letterSpacing: 0; anchors.verticalCenter: parent.verticalCenter }
          }
          DText { objectName: "obsActEmpty"; visible: pg.vm.flags.length === 0; width: parent.width; wrapMode: Text.Wrap; text: "Nothing to act on."; role: "bodyS"; dim: true }
          Repeater {
            model: pg.vm.flags
            Column {
              id: fl
              required property var modelData
              required property int index
              objectName: "obsFlag"
              width: parent.width
              spacing: 2
              Row {
                spacing: 8
                DText { text: String(fl.index + 1); role: "bodyS"; mono: true; color: fl.modelData.tone === "act" ? Theme.color.failed : Theme.color.waiting }
                DText { width: fl.width - 24; text: fl.modelData.text; role: "bodyS"; wrapMode: Text.Wrap; color: fl.modelData.tone === "act" ? Theme.color.failed : Theme.color.waiting }
              }
              DText { visible: fl.modelData.action !== ""; x: 20; width: fl.width - 20; text: "→ " + fl.modelData.action; role: "bodyS"; dim: true; wrapMode: Text.Wrap }
            }
          }
        }
      }
    }

    // row 4: data health
    Card {
      objectName: "obsDataCard"
      Layout.fillWidth: true
      pad: 16
      Column {
        width: parent.width
        spacing: 10
        Row {
          spacing: 10
          Cap { text: "DATA" }
          DText { text: "a number hides until its source covers it"; role: "caption"; dim: true; font.capitalization: Font.MixedCase; font.letterSpacing: 0; anchors.verticalCenter: parent.verticalCenter }
        }
        Flow {
          width: parent.width
          spacing: 8
          Repeater {
            model: pg.vm.data
            Row {
              id: dr
              required property var modelData
              objectName: "obsDataRow"
              width: Math.max(180, (parent.width - 16) / 3 - 1)
              spacing: 8
              Item {
                width: 10
                height: 10
                anchors.verticalCenter: parent.verticalCenter
                Rectangle { visible: dr.modelData.mark === "ok"; anchors.centerIn: parent; width: 6; height: 6; radius: 3; color: Theme.color.accent }
                Rectangle { visible: dr.modelData.mark === "part"; anchors.centerIn: parent; width: 6; height: 6; radius: 3; color: Theme.color.waiting }
                Rectangle { visible: dr.modelData.mark === "none"; anchors.centerIn: parent; width: 6; height: 6; radius: 3; color: "transparent"; border.width: 1; border.color: Theme.color.fgFaint }
              }
              DText { width: 84; text: dr.modelData.label; role: "bodyS"; anchors.verticalCenter: parent.verticalCenter }
              DText { text: dr.modelData.text; role: "bodyS"; mono: true; dim: dr.modelData.mark !== "ok"; anchors.verticalCenter: parent.verticalCenter }
            }
          }
        }
      }
    }
  }

  // a panel that has no data source yet: says so and names the slice
  component WaitCard: Card {
    id: wc
    property string title: ""
    property string need: ""
    property string slice: ""
    objectName: "obsWait"
    pad: 16
    Column {
      width: parent.width
      spacing: 8
      Row {
        width: parent.width
        spacing: 10
        Cap { text: wc.title }
      }
      DText { text: "—"; role: "display"; mono: true; color: Theme.color.fgFaint }
      DText { width: parent.width; wrapMode: Text.Wrap; text: wc.need; role: "bodyS" }
      DText { text: "build slice " + wc.slice; role: "caption"; dim: true; font.capitalization: Font.MixedCase; font.letterSpacing: 0 }
    }
  }
}
