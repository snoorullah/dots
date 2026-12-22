# Extraction brief (shared by all readers)

You are reading a slice of a long ChatGPT conversation in which the user and the model designed
"DPSE" (Deterministic Problem Solving Engine), "PUFE" (Problem Understanding & Formulation
Engine), "PRT" (Problem Representation Theory), a "Problem Dossier", and later an agentic
"Enterprise Factory". Your job is a FAITHFUL, DENSE EXTRACT — not a summary. Someone will design
from your extract without re-reading the source, so anything you drop is lost.

Read every turn file you are assigned IN FULL. Ignore rendering markup (<box>, <badge>, <grid>
etc.) but keep its text. Code blocks that generate documents (python-docx etc.) CONTAIN the
document's prose: extract the prose, not the code.

Produce these sections, in this order:

1. **Section map** — headings in order, with the turn number each comes from.
2. **Defined terms** — every term the text defines or coins, with its definition quoted or
   closely paraphrased. Flag any term defined twice inconsistently.
3. **Normative statements** — every MUST/SHALL/SHOULD/MAY/REQUIRED statement, verbatim, each
   with an id like T16-N3 (turn-number, sequence). Also principles/invariants stated as rules.
4. **Models** — every entity, attribute, relationship, schema, state machine, lifecycle,
   taxonomy, layer stack or algorithm, reproduced COMPLETELY (all fields, all states, all
   transitions, all layers). Use tables or code blocks.
5. **Diagrams** — each diagram: type, what it shows; include the mermaid source if under ~40 lines.
6. **Methods and techniques** — every named method/framework (TRIZ, C-K, Cynefin, MECE, etc.),
   what role the text gives it, and at which stage.
7. **Decisions and rejected alternatives** — what the conversation settled, and what it
   explicitly ruled out, and why.
8. **Open questions** the text itself raises or defers.
9. **External claims needing verification** — factual claims about papers, products, benchmarks
   or numbers (e.g. "improved pass rate by 97.6%"), listed with where they appear.
10. **Weaknesses** — your critical read: contradictions, circular definitions, undefined terms,
    hand-waving, places that claim determinism or verifiability with no mechanism, scope creep,
    anything a careful engineer would push back on. Be specific and cite the turn.
11. **Mapping to the TaskSpec effort** — read /home/snoorullah/work/dots/docs/taskspec/map.md
    and /home/snoorullah/work/dots/docs/taskspec/GLOSSARY.md. For your slice, list where it
    SUPPORTS, CONTRADICTS, or EXTENDS a TaskSpec decision, and any concept TaskSpec lacks
    entirely. Name the TaskSpec ticket or glossary term each time.

Rules:
- Length is fine. Completeness beats brevity. Use tables for parallel items.
- Never invent content that is not in the slice. Mark your own inferences as [inference].
- This extract is PRIVATE (git-excluded folder). Do not commit. Do not modify any file other
  than your own output file. Do not copy it anywhere public.
- When done, report back: the 5 most important ideas in your slice, the 3 biggest weaknesses,
  and the single strongest link to the TaskSpec effort. Keep the report under 300 words.
