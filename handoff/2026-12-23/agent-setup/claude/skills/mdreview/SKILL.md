---
name: mdreview
description: Live markdown review with the user. Opens `mdr` (a Bubble Tea viewer) in a herdr pane; the user comments on points, whole sections or selected text in place, and Claude replies or edits the doc, which shows up live. Use when the user says /mdreview, "review these docs", or wants to talk to Claude from inside markdown files.
---

# mdreview

The user reads docs in `mdr` beside this session and comments in place.
Your replies appear in the thread; your doc edits reload live.

Tools:
- `~/.local/bin/mdr` (viewer; source `~/.local/share/mdreview/src`, `go test ./...`)
- `~/.local/bin/mdreview` (your side)

## 1. Start

1. `mdreview open <path>`. A file or folder; a folder lets the user switch files.
2. Start a **Monitor** (30 min, re-arm on expiry):
   `mdreview watch <path> 2>&1 | grep --line-buffered -E '^(NEW|PENDING|ACTION) |Traceback|Error'`
3. Tell the user: `?` in the viewer lists every key. They type Colemak-DH;
   never suggest ctrl/alt keys (herdr owns those).

## 2. Events

`NEW thread=<id> <file>:<line> [<section>] on <scope> (lines A-B) you: <text>`

| Scope | Means |
|---|---|
| `block` | One point, paragraph, table or heading line: read lines A-B |
| `the WHOLE SECTION "X"` | The heading and everything under it, A-B. Answer for the whole section |
| `selected text "…"` | Exactly that text inside lines A-B |

A `NEW` with no file/line context is a follow-up in an existing thread: read the thread first
(`<root>/.mdreview/threads.jsonl`).

## 3. On each comment

| Comment is | Do |
|---|---|
| An edit request | Edit the file. Reply: what changed, one line. Pass `--line <new start>` if it moved. |
| A decision ("agreed", "C", "email") | Apply it in the doc, mark it decided, reply with what changed. |
| A question | Answer in ≤3 short lines. |
| Needs facts | Check them, then reply. Never guess. |
| Unclear | Reply with one short question. |

Reply: `mdreview reply <path> <thread> "<text>"`. Answer promptly; the user sees "Claude is replying".
Chat gets one line per comment.

## 4. Visuals in review docs

Draw a picture wherever prose describes a flow, a structure or a choice.
Never hand-draw ASCII diagrams in a plain code fence.

| Need | Make | Embed as |
|---|---|---|
| Quick flow, tree, mindmap | Mermaid (`flowchart`, `mindmap`) | a ```` ```mermaid ```` fence |
| Polished, branded diagram | `diagram-design` skill → `media/<name>.html` | `![Alt text](media/<name>.html)` |
| Short looped explainer motion | `hyperframes` skill → render MP4, then `ffmpeg` to GIF in `media/` | `![Alt text](media/<name>.gif)` |

The viewer draws Mermaid as real images (headless Chrome, Kitty graphics) and lets the
user drill down. Write diagrams so that works:

1. **Group with `subgraph`.** The overview shows each subgraph as one box with
   "N inside"; `enter` opens it. A flowchart over ~14 nodes with no subgraphs has no overview.
2. **Mindmaps:** top-level branches are the overview; deeper levels open on demand.
3. **Sequence diagrams:** wrap phases in `loop`/`alt`/`opt`/`rect`; each folds to one note.
4. Flowcharts render top-to-bottom; don't fight it with `LR` unless the graph is a chain.
5. Every Mermaid type renders (class, state, ER, gantt, timeline…); only the three above drill.

`enter` on a diagram opens the explorer in a floating Hyprland window (`dots.mdrview`);
closing it reports back to the pane. Comments made there arrive as `NEW ... on node`.

**Navigation.** `s` opens a symbol tree (sections, decisions, questions, actions, cards,
comments, tables, diagrams) as a popup; the right rail is the always-on outline. Decisions and
questions are found by wording, so write them plainly ("Decide: …", a line ending in "?").

**Reading guide.** The map (`m`) shows reading time, open questions and decisions per
section. Make it accurate by writing `<root>/.mdreview/guide.json`:
`{"<file>": {"summary": "…", "sections": {"<heading text>": {"priority": "read|skim|skip", "why": "…"}},
"decisions": [{"line": N, "title": "…", "effect": "what choosing it does"}]}}`.

Event scopes from the viewer also include `cell`, `row`, `column`, `table`,
`diagram`, `node` and `media`. The quote names the exact cell, row, column or node.

## 5. Decision cards (A2UI)

Any open question with fixed options becomes a card the user answers with one key.

`mdreview ask <root> <file> <line> <surface_id> "<question>" a="Option A" b="Option B" [--multi]`

The answer arrives as `ACTION surface=<id> name=answer context={"answer": [...]}`.
Apply it like a decided comment, then update or remove the card:
`mdreview ui <root> '{"deleteSurface": {"surfaceId": "<id>"}}'`.
Custom cards: append A2UI 1.0 messages (basic catalog: Text, Column, Row, Card,
Divider, Button, ChoicePicker, CheckBox, TextField, Slider) with `mdreview ui`.
Place a new surface with `metadata.extensions["mdreview/placement"] = {"file", "line"}`.

## 6. Rules

1. Changes stay in the local files. Never send, post, publish, commit or
   ticket any content because of a comment, unless the user confirms in chat.
   "Ask him" means write the question down, not contact the person.
2. Don't change more than the comment asks.
3. Only the user resolves threads, unless they ask you to.
4. Check every claim in a reply (section numbers included) before sending it.

## 7. Stop

Stop the Monitor, then `mdreview close`. `mdreview pending <path>` lists unanswered threads.
