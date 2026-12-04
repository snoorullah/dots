pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Layouts
import qs.modules.theme
import qs.modules.common
import qs.modules.cc.parts
import "../../js/Close.js" as C

// Close: what blocks the month from being closed, one item at a time. j k move between items,
// h l between the selected item's answers, Enter sends the answer, r refreshes. It PREPARES the
// month only: freezing is a command the user types, so the ready state shows it as text and
// nothing here offers it as a button or a key. The numbers come from close.json (timetrack
// writes it); a missing key is said, never drawn as zero.
RowLayout {
  id: t
  property var parsed: null
  property var ks: ({ row: 0, col: 0, period: 1, weekOff: 0, detail: false, scroll: 0 })
  property bool inList: false
  property string status: ""
  property bool asked: false
  signal pick(int row, int col)

  readonly property var doc: parsed ? parsed.doc : null
  readonly property var model: C.model(doc)
  readonly property string kind: model ? model.kind : ""
  readonly property var rows: model ? model.rows : []

  // keep the selected item on screen, whatever its height
  function reveal(item) {
    if (!item) return
    var y = item.y, h = item.height
    if (y < flick.contentY) flick.contentY = Math.max(0, y - 8)
    else if (y + h > flick.contentY + flick.height) flick.contentY = Math.min(Math.max(0, flick.contentHeight - flick.height), y + h - flick.height + 8)
  }
  function scrollBy(dy) { flick.contentY = Math.max(0, Math.min(Math.max(0, flick.contentHeight - flick.height), flick.contentY + dy)) }

  objectName: "timeClose"
  spacing: 16

  // no usable file: the one line that says what to run
  NoData {
    visible: t.model === null
    Layout.fillWidth: true
    Layout.alignment: Qt.AlignTop
    title: "Close"
    icon: "file-text"
    text: C.emptyText(t.parsed, t.asked) + (t.status !== "" ? "  " + t.status : "")
  }

  NoData {
    visible: t.kind === "none"
    Layout.fillWidth: true
    Layout.alignment: Qt.AlignTop
    title: "Close"
    icon: "calendar-check"
    text: "Nothing needs closing. Every month with finished working days is already frozen." + (t.status !== "" ? "  " + t.status : "")
  }

  // ready and frozen: a statement, the figure, and for ready the command to type
  Card {
    objectName: "closeState"
    visible: t.kind === "ready" || t.kind === "frozen"
    Layout.fillWidth: true
    Layout.alignment: Qt.AlignTop
    Column {
      width: parent.width
      spacing: 10
      Head { text: t.model ? t.model.monthLabel : ""; icon: t.kind === "frozen" ? "lock" : "check-circle" }
      DText {
        objectName: "closeStateText"
        width: parent.width
        wrapMode: Text.Wrap
        role: "body"
        text: t.kind === "frozen" ? "This month is frozen. Its figure is fixed and cannot change here."
                                  : "This month is ready to close. Nothing blocks it."
      }
      DText { visible: t.model && t.model.figure !== ""; objectName: "closeFigure"; width: parent.width; wrapMode: Text.Wrap; role: "bodyS"; dim: true; text: t.model ? t.model.figure : "" }
      Column {
        visible: t.kind === "ready"
        width: parent.width
        spacing: 6
        Cap { text: "TO FREEZE IT, TYPE THIS YOURSELF" }
        Rectangle {
          width: parent.width
          height: cmd.implicitHeight + 16
          radius: Theme.radius.chip
          color: Theme.color.surfaceContainer
          DText { id: cmd; objectName: "closeSubmit"; x: 10; anchors.verticalCenter: parent.verticalCenter; width: parent.width - 20; wrapMode: Text.Wrap; mono: true; role: "body"; text: t.model ? t.model.submit : "" }
        }
        DText { width: parent.width; wrapMode: Text.Wrap; role: "bodyS"; dim: true; text: "This page never freezes a month. Run the line in a terminal when you are sure." }
      }
      DText { visible: t.status !== ""; objectName: "closeStatus"; width: parent.width; wrapMode: Text.Wrap; role: "bodyS"; text: t.status }
    }
  }

  // open: the items
  Card {
    id: listCard
    objectName: "closeCard"
    visible: t.kind === "open"
    Layout.fillWidth: true
    Layout.preferredWidth: 2
    Layout.fillHeight: true
    Layout.minimumHeight: 0
    Layout.minimumWidth: 0
    implicitHeight: 0
    pad: 20
    clip: true
    FocusRing { parent: listCard; kind: "pane"; focused: t.inList; radius: Theme.radius.card }
    Column {
      id: head
      width: parent.width
      spacing: 6
      Head { text: t.model ? t.model.monthLabel + ": " + t.rows.length + (t.rows.length === 1 ? " item" : " items") : ""; icon: "calendar-check" }
      DText { visible: t.model && t.model.figure !== ""; objectName: "closeFigure"; width: parent.width; text: t.model ? t.model.figure : ""; role: "bodyS"; dim: true; elide: Text.ElideRight }
    }
    Flickable {
      id: flick
      objectName: "closeScroll"
      anchors.top: head.bottom
      anchors.topMargin: 12
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.bottom: parent.bottom
      clip: true
      contentWidth: width
      contentHeight: col.height
      boundsBehavior: Flickable.StopAtBounds
      Column {
        id: col
        width: flick.width
        spacing: 2
        Repeater {
          model: t.rows
          Column {
            id: rc
            required property var modelData
            required property int index
            readonly property bool sel: t.ks.row === index
            width: col.width
            onSelChanged: if (sel) Qt.callLater(t.reveal, rc)
            Item {
              objectName: "closeRow"
              width: parent.width
              height: 40
              Rectangle { anchors.fill: parent; radius: Theme.radius.chip; color: rc.sel ? Theme.color.surfaceContainer : "transparent" }
              FocusRing { focused: rc.sel && t.inList && rc.modelData.readOnly }
              Rectangle { x: 10; width: 8; height: 8; radius: 4; anchors.verticalCenter: parent.verticalCenter; color: rc.modelData.blocking ? Theme.color.accent : Theme.color.fgDim }
              DText { x: 30; width: 150; anchors.verticalCenter: parent.verticalCenter; text: rc.modelData.title; role: "bodyS"; dim: true; elide: Text.ElideRight }
              DText {
                objectName: "closeRowText"
                x: 190
                anchors.verticalCenter: parent.verticalCenter
                width: parent.width - 190 - 110
                text: (rc.modelData.dayLabel !== "" ? rc.modelData.dayLabel + "  " : "") + rc.modelData.summary
                role: "body"
                elide: Text.ElideRight
              }
              DText { objectName: "closeRowMeta"; anchors.right: parent.right; anchors.rightMargin: 10; anchors.verticalCenter: parent.verticalCenter; text: rc.modelData.readOnly ? "read only" : rc.modelData.choices.length + " answers"; role: "bodyS"; mono: true; dim: true }
              MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: t.pick(rc.index, 0) }
            }
            // the answers of the selected item, one is chosen with h l and sent with Enter
            Flow {
              objectName: "closeChoices"
              visible: rc.sel && !rc.modelData.readOnly
              x: 30
              width: parent.width - 40
              spacing: 4
              topPadding: 2
              bottomPadding: 8
              Repeater {
                model: rc.modelData.choices
                Seg {
                  required property var modelData
                  required property int index
                  objectName: "closeChoice"
                  text: modelData.label
                  h: 28
                  pad: 12
                  on: t.ks.col === index
                  focused: on && t.inList
                  onColor: Theme.color.outlineVariant
                  onClicked: t.pick(rc.index, index)
                }
              }
            }
            DText {
              objectName: "closeFix"
              visible: rc.sel && rc.modelData.readOnly
              x: 30
              width: parent.width - 40
              wrapMode: Text.Wrap
              role: "bodyS"
              dim: true
              bottomPadding: 8
              text: "Nothing to answer here. " + (rc.modelData.fix !== "" ? rc.modelData.fix + "." : "It clears when the days beneath it are answered.")
            }
          }
        }
      }
    }
  }

  ColumnLayout {
    visible: t.kind === "open"
    Layout.fillWidth: true
    Layout.preferredWidth: 1
    Layout.fillHeight: true
    Layout.minimumHeight: 0
    Layout.minimumWidth: 0
    spacing: 16

    Card {
      objectName: "closeCounts"
      Layout.fillWidth: true
      Column {
        width: parent.width
        spacing: 8
        Head { text: "What is left"; icon: "file-text" }
        Repeater {
          model: t.model ? t.model.counts : []
          Row {
            id: cr
            required property var modelData
            width: parent.width
            spacing: 8
            DText { width: parent.width - 40; text: cr.modelData.title; role: "bodyS"; elide: Text.ElideRight }
            DText { text: cr.modelData.n; role: "bodyS"; mono: true; dim: true }
          }
        }
      }
    }
    Card {
      objectName: "closeNote"
      Layout.fillWidth: true
      Layout.fillHeight: true
      Layout.minimumHeight: 0
      implicitHeight: 0
      clip: true
      Column {
        width: parent.width
        spacing: 8
        Cap { text: "ABOUT THIS PAGE" }
        DText {
          objectName: "closeStatus"
          width: parent.width
          wrapMode: Text.Wrap
          role: "bodyS"
          dim: t.status === ""
          text: t.status !== "" ? t.status : "j k pick an item, h l pick its answer, Enter sends it to timetrack. r refreshes. This page prepares the month; it never freezes it."
        }
      }
    }
  }
}
