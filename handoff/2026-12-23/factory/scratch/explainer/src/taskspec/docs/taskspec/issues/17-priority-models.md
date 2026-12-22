Type: research
Status: resolved
Blocked by: 08
Map: [TaskSpec map](../map.md)

## Question

Which impact, risk and priority models exist, and how do they combine and roll up a hierarchy? E.g. WSJF and cost of delay, RICE, ICE, risk priority numbers (FMEA), expected value, OKR scoring. What does each need as inputs, and which fit work done by agents?

## Resolution (2026-12-21)

Findings: [research/17-priority-models.md](../research/17-priority-models.md).

**Ordinal arithmetic is forbidden.** Adding or multiplying authored impact and risk scores
produces a number with no meaning: it creates ties between unlike things, compresses ranges,
and can invert rank (Cox 2008). This is the known defect in FMEA's RPN, in RICE and ICE, and
in CVSS run over ordinal choices. Allowed operations on scores: compare, min, max, dominance,
and declared lookup tables. Arithmetic is allowed only on counted or dated quantities: size,
unblocked size, days. The "times criticality" factor from ticket 09 survives only as a 0-or-1
selection, never as a fraction.

**The recommended function is tables and sort keys, not a formula.** Precedents are SSVC
(CERT/CC and CISA) and the 2019 AIAG-VDA Action Priority tables that replaced RPN.

1. `impact_eff = min(authored, ceiling)`, where the ceiling is the parent's effective impact
   if the child is required and the floor level otherwise. "Required" is derived from the
   parent's tests and the dependency edges, never authored. Authoring above the ceiling is a
   validation error, not a silent clamp.
2. Priority flows up `blocks` edges as a max, like priority inheritance; the effective
   deadline is the earliest over a Task and everything it blocks.
3. A declared table maps effective impact against deadline class to a tier, P0 to P4. P0 is
   the expedite class and carries a hard cap on how many may be in flight.
4. Inside a tier: earliest effective deadline, then largest absolute unblocked size, then
   smallest own size, then stable id. Ties are flagged, never hidden.
5. **Risk never raises rank.** It sets the token allowance through a second lookup, and caps
   how many high-risk Tasks run at once, which is the error-budget idea.

**There is no priority score.** The output is a tier plus a queue position, with the basis
shown, including which inherited input decided it. Unblocked share is a sort key and a
display, never a term in a formula, and shares are not comparable across ancestors, so
cross-subtree comparison uses absolute unblocked size.

**It must refuse to output** a tier or an allowance when impact has no grounded metric (the
Task is "unscored" and sits in an unprioritised list, never at a middle value), when
"required" cannot be derived, when risk is missing, when a score has no rater or date, or
when `blocks` contains a cycle. A missing deadline is valid and means none.

Caveat: no controlled study shows any prioritisation framework improves outcomes, and
inter-rater evidence was found only for CVSS. Five claims were checked this session; the rest
are marked from memory in the note.
