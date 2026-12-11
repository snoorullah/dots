pragma ComponentBehavior: Bound
import QtQuick
import qs.modules.theme
import qs.modules.common
import qs.modules.cc.parts
import "../js/Offload.js" as OL

// Offload: what moved off Claude, where today's work went, the OpenRouter ledger, the queue, and the nightly flags.
// Reads agent-metrics.json `models` and obs/report-latest.json through CcState. No sound, no popup: flags are a quiet badge.
Card {
  id: oc
  objectName: "offloadCard"
  pad: 16
  property bool open: false
  readonly property var v: OL.card(CcState.agentMetrics.doc, CcState.offloadReport)

  Column {
    id: body
    width: parent.width
    spacing: 8
    Row {
      spacing: 10
      Cap { text: "OFFLOAD" }
      Btn {
        objectName: "offloadToggle"
        visible: oc.v.has || oc.v.flagCount > 0
        small: true
        text: oc.v.flagCount > 0 ? (oc.v.flagCount + (oc.v.flagCount === 1 ? " flag" : " flags")) : "Details"
        anchors.verticalCenter: parent.verticalCenter
        onClicked: oc.open = !oc.open
      }
    }
    DText { objectName: "offloadEmpty"; visible: !oc.v.has; text: oc.v.empty; role: "bodyS"; dim: true; width: parent.width; wrapMode: Text.Wrap }

    Column {
      visible: oc.v.has
      width: parent.width
      spacing: 8
      Row {
        spacing: 12
        DText { objectName: "offloadSaved"; text: oc.v.saved; role: "headline"; mono: true; anchors.baseline: note.baseline }
        DText { id: note; objectName: "offloadSavedNote"; text: oc.v.savedNote; role: "bodyS"; dim: true }
      }
      Cap { visible: oc.v.lanes.length > 0; text: "WHERE TODAY'S WORK WENT" }
      Repeater {
        model: oc.v.lanes
        Row {
          id: lr
          required property var modelData
          objectName: "offloadLane"
          width: body.width
          spacing: 8
          DText { width: 84; text: lr.modelData.name; role: "bodyS"; anchors.verticalCenter: parent.verticalCenter }
          Meter { width: parent.width - 84 - 70 - 90 - 24; value: lr.modelData.share * 100; anchors.verticalCenter: parent.verticalCenter }
          DText { width: 70; horizontalAlignment: Text.AlignRight; text: lr.modelData.tokens; role: "bodyS"; mono: true; anchors.verticalCenter: parent.verticalCenter }
          DText { width: 90; horizontalAlignment: Text.AlignRight; text: lr.modelData.usd; role: "bodyS"; mono: true; dim: true; anchors.verticalCenter: parent.verticalCenter }
        }
      }
    }

    Column {
      objectName: "offloadDetail"
      visible: oc.open
      width: parent.width
      spacing: 6
      DText { objectName: "offloadKept"; visible: text !== ""; text: oc.v.kept; role: "bodyS"; dim: true; width: parent.width; wrapMode: Text.Wrap }
      DText { objectName: "offloadLedger"; visible: text !== ""; text: oc.v.ledger; role: "bodyS"; width: parent.width; wrapMode: Text.Wrap }
      DText { objectName: "offloadLocal"; visible: text !== ""; text: oc.v.local; role: "bodyS"; dim: true; width: parent.width; wrapMode: Text.Wrap }
      DText { objectName: "offloadQueue"; visible: text !== ""; text: oc.v.queue; role: "bodyS"; width: parent.width; wrapMode: Text.Wrap }

      Column {
        visible: oc.v.flagCount > 0
        width: parent.width
        spacing: 4
        Cap { text: "FLAGS" }
        Repeater {
          model: oc.v.flags
          Column {
            id: fl
            required property var modelData
            objectName: "offloadFlag"
            width: body.width
            DText { text: fl.modelData.text; role: "bodyS"; color: Theme.color.waiting; width: parent.width; wrapMode: Text.Wrap }
            DText { visible: fl.modelData.action !== ""; text: "next: " + fl.modelData.action; role: "bodyS"; dim: true; width: parent.width; wrapMode: Text.Wrap }
          }
        }
        DText { visible: oc.v.flagMore > 0; text: "and " + oc.v.flagMore + " more in report-latest.md"; role: "bodyS"; dim: true }
      }
    }
  }
}
