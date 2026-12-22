# Which rules already bind the work factory?

Type: research
Status: resolved
Blocked by: none

## Question

Collect every standing rule that constrains what agents may do, with its source: ~/.claude/CLAUDE.md, the memory files in ~/.claude/projects/-home-snoorullah/memory/, the erp-tracking and task-discipline skills, the dots public-repo rule and lint, timetrack's local-only rule, the never-send rule, model routing. One table: rule, scope, source path, and whether it is a hard rule or a preference.

## Answer

Collected 25 standing rules across model routing (Tier 0–3 model selection, no Opus 5.5), response style (text width, hierarchy, bare IDs never), ERP tracking (company work only), dots public repo (no secrets/names in renders), timetrack local-only (no egress), mail never-send, design approval, intake validation, accessibility (AskUserQuestion), and shell safety (dead-man's-switch import-free, stay_focused gating).

Five conflicts identified: ERP integration scope (read-only vs writes?), token tracking architecture (local vs egress?), standing assistant role (retrieval router vs persistent context?), weekly planning model (overrides ticket-gating or sits alongside?), naming convention scope (Control Centre only or rendered scripts?).

Findings: research/04-binding-rules.md
