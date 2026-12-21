Type: grilling
Status: resolved
Blocked by: 01
Map: [DPSE map](../map.md)

## Question

What must a chapter contain before it counts as specified?

The source proposed eight levels per subsystem (theory, semantics, architecture, contracts,
algorithms, failure semantics, verification, examples) but delivered requirements with no
checker and tests with no inputs. Decide the definition of done: whether every normative
statement must compile to a schema, checker and fixtures; minimum example spread across kinds
of work; how requirement ids are allocated so they never collide.

## Resolution (2026-12-22)

Answer: [CHAPTER-DOD.md](../CHAPTER-DOD.md). Terms coined: [GLOSSARY.md](../GLOSSARY.md).

Mechanism-first is **adopted, but split across the status ladder**, and `reviewed` is the
series' exit bar.

1. **A MUST needs a check that could fail.** Every normative statement carries an inline id, a
   named check written as `check: <input> -> <verdict>` where the input is a concrete artifact
   and the verdict is binary and computable from it alone, and a one-to-three-line fixture
   written out. "Judgement", "reviewer confirms", "appropriate", "reasonable" and "reads well"
   are banned inside a check. A statement whose check cannot be written that way is demoted to
   rationale in the same sitting. This is the whole answer to the source's failure
   (requirements with no checker, tests with no inputs); the rest is bookkeeping around it.
2. **`reviewed` is the exit bar, not `final`.** A running checker is not required to call a
   chapter specified. At roughly ten statements a chapter, `final` is about 700 checkers, a
   larger project than the one registered. `final` stays defined for later.
3. **Requirement ids.** `DPSE-V1.C04-R007`: chapter-scoped, zero-padded, allocated in order,
   append-only, never reused, frozen when allocated so a chapter that moves keeps its ids. Ids
   live inline in the chapter text; a script extracts them and fails on a duplicate or reused
   id, a MUST with no id, no check or no fixture, or a banned word in a check. That script is
   the series' first checker and is not yet written.
4. **Five headings, not ten.** Purpose and scope; objects and relations the chapter owns;
   normative statements; failure and edge cases; worked examples. "None, and why" is required
   only for the second and fourth, the two chapters skip by accident. Ten headings across 68
   chapters would have produced several hundred filler stubs.
5. **Examples.** Five fixed work kinds. At least two worked examples spanning at least two
   kinds, and **the first MUST NOT be software** — the rule with no exemption, because it is
   what stops software becoming the default. Chapters whose subject is the series' own
   machinery may use one example, claimed only by appearing in a list capped at ten.

The drafted answer was larger on four counts (ten headings, three work kinds, a hand-kept
JSON Lines ledger, `final` as the exit bar). A subagent argued the smallest version that still
reaches the destination, and the user took the smaller option on all four. The one thing the
challenge argued to keep is the one thing kept in full: no MUST without a concrete input and a
binary verdict.
