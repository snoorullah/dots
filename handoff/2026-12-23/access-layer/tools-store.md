# Where to store the record register

Research only, 2026-12-23.
Marks: **[P]** primary source, **[V]** vendor claim, **[I]** my inference.

## TL;DR

- **Pick: SQLite with SQLite3 Multiple Ciphers, plus our own small program.**
- One encrypted file per label set. The program runs as its own OS user; agents only talk to it.
- **Runner-up: PostgreSQL**, if several programs must write, or the database must enforce labels.
- **Fix before building:** register 1.2 makes `id` a plain hash of the body. It stays in the envelope after removal, so a short personal body can be guessed. Use a keyed hash (HMAC). Also add `body_commitment` to the common fields, written at insert. [I]

## Why

- Tiny volumes (register 11).
- No candidate covers labels, computed status, chain and removal together. [I]
- SQLite's `bm25` uses whole-table statistics, so one shared index leaks hidden rows into scores. Separate files stop that. [P] [fts5](https://www.sqlite.org/fts5.html)

## Comparison

| Candidate, version, licence, upkeep | Truly gives | Cannot | Model writes facts? | Leaving |
|---|---|---|---|---|
| **SQLite** 3.55.0, 2026-12-07, public domain. **SQLite3MC** 2.8.0, 2026-12-10, MIT, active [P] [1][2] | strict column types, FTS5, encrypted file and journals | labels, bitemporal logic, chain | No, unless our program lets it | SQL dump, JSON |
| **PostgreSQL** 19.0, 2026-11-19, PostgreSQL licence [I], active | row security; no-overlap time keys; text ranking uses no global statistics [P] [3][4][5] | no encryption at rest in core; no system-versioned history found [P/I] [6] | No | `pg_dump` |
| **loreweave** 0.39.0, 2026-10-09, MIT. One contributor, 0 stars [P] [7] | `valid_from`, `valid_until`, `recorded_at`, as-known queries | free subject/predicate facts, no strict types; no labels, chain or encryption found; one shared search index | **Yes**: `lore_assert_fact`, `lore_invalidate_fact`, `lore_capture`; no off switch found. **Disqualified** | markdown files |
| **XTDB** 2.2.1, 2026-11-26, MPL-2.0, active [P] [8][9] | both times; `ERASE` removes all history | no declared schema; no row permissions, full-text or encryption found | No | query it out |
| **Datomic Pro** 1.0.7745, 2026-10-16, Apache-2.0 binaries [P] [10] | declared attributes; history as of transaction time; excision | valid time is ours to model; **full-text attributes cannot be excised** [P] [11][12] | No | query or backup |
| **immudb** 1.12.3, 2026-12-07, BSL 1.1 [P] [13] | tamper proof, SQL history | delete is logical, values stay [P] [14]; no full-text or encryption found | No | SQL or scan |
| **Graphiti** 1.0.1, 2026-12-17, Apache-2.0 [P] [15] | two times, provenance | ingestion needs an LLM; needs a graph backend; sends usage statistics | **Yes, by design. Disqualified** | graph export [I] |

"None found" does not prove absence.

## Requirements against the pick

| Id | Met by tool | Needs our code | Not met |
|---|---|---|---|
| FR-01, 02 unknown type or field | column types only [P] [16] | closed schemas, `additionalProperties: false` | |
| FR-04 body never changes | triggers [I] | refuse updates; chain check | against the file owner |
| FR-05, 20 two times, as known on D | plain SQL | columns and queries | |
| FR-06, NFR-01, 02, 15 computed status | transactions | pure functions at read time, no stored status; rebuild and compare | |
| NFR-03 doubt visible after commit | yes, one writer [I] | evaluate in the reading transaction | |
| FR-16, 09a hidden means undetectable | separate files help | open only granted files; never serve chain hashes or row numbers | timing is not proven |
| FR-34 to 36 blocking records | | status engine reads all files; grant opens one record | |
| NFR-08, FR-21, 27 removal | `secure_delete` | body table, envelope, removal log | old backups, disk remnants |
| NFR-09 tampering | page authentication [P] [2] | hash chain | full rewrite, unless the chain head is kept off the PC |
| NFR-18 encryption | whole file | key handling, cited rows only | against root, or a running store |
| FR-60 weekly numbers | SQL | the queries | |

## How it fits together

- **Files:** `internal`, `internal+security`, `internal+personal`, all three. A record goes in the file matching its label set. [I]
- **Chain:** one per file, so gaps reveal nothing. Each link hashes the envelope and a salted body commitment. Removing the body and salt leaves the chain checkable. [I]
- **Journal:** use rollback mode, not WAL. Under WAL a commit across attached files is atomic only per file. [P] [17]
- **Search:** enable FTS5 `secure-delete` and `PRAGMA secure_delete`, or deleted text stays recoverable. [P] [fts5](https://www.sqlite.org/fts5.html) Do not merge `bm25` scores across files; sort by time. [I]
- **Key:** `systemd-creds`, sealed to TPM2 and host key, loaded only into the store's service. [P] [18] Keep an offline recovery copy. Not your desktop keyring: any process running as you may ask it. [I]
- **Export:** JSON lines per type, plus chain and removal log.

**PostgreSQL trade-off:** superusers skip row security; uniqueness checks can reveal hidden rows. [P] [3] `pg_tde` needs Percona's server build. [V] [19]

## Three biggest risks

| Risk | Why it matters | Guard |
|---|---|---|
| 1. An agent running as you reads the file or key | labels and gate become optional | separate OS user, socket only, agents without sudo |
| 2. A "removed" body survives | in `id`, search index, journal, backups, SSD blocks | keyed id, secure delete, per-record body key destroyed on removal (keys kept apart from long-lived backups) |
| 3. A hidden record is inferred | shared chain, numbering, counts, errors, timing; one missed filter in our code | separate files, two-store test on every change |

## Smallest first test

One script, three made-up types, two label files.

1. Build store A with internal records. Build store B the same, plus 3 `security` records sharing search words.
2. With an `internal`-only grant, run list, count, search, as-known-on-D and a unique-key collision on both.
3. Add a `personal` record with a canary word. Remove it.
4. Run the chain check. Search the decrypted pages and all files for the canary.
5. Flip one byte in a copy and check again. Open the file without the key.

**Pass** = all true; anything else is **fail**:

- A and B outputs are byte-identical, fixing the clock and salts.
- Chain check passes after removal; canary appears nowhere.
- The flipped byte is detected.
- No key, no readable content.
- An agent-user shell can read neither file nor key.

## Not verified

- That FTS5 works with `secure-delete` inside the chosen encrypted build (Python: `apsw-sqlite3mc` 3.54.1.1 [P] [20]).
- That this PC has a usable TPM2.
- loreweave: source read only in part; behaviour not run.
- XTDB, immudb: encryption, permissions and full-text absence.
- immudb delete behaviour: from a search excerpt; the page fetch failed.
- Speed: NFR-05, NFR-06.

## Sources

1. https://sqlite.org/chronology.html
2. https://utelle.github.io/SQLite3MultipleCiphers/ and https://github.com/utelle/SQLite3MultipleCiphers
3. https://www.postgresql.org/docs/current/ddl-rowsecurity.html
4. https://www.postgresql.org/docs/current/sql-createtable.html
5. https://www.postgresql.org/docs/current/textsearch-controls.html
6. https://www.postgresql.org/docs/current/encryption-options.html
7. https://registry.npmjs.org/loreweave and https://github.com/lets-order-some-fries/loreweave
8. https://github.com/xtdb/xtdb
9. https://docs.xtdb.com/reference/main/sql/txs.html
10. https://docs.datomic.com/releases-pro.html
11. https://docs.datomic.com/operation/excision.html
12. https://docs.datomic.com/reference/filters.html
13. https://raw.githubusercontent.com/codenotary/immudb/master/LICENSE
14. https://docs.immudb.io/master/develop/deleting
15. https://github.com/getzep/graphiti
16. https://sqlite.org/stricttables.html
17. https://sqlite.org/lang_attach.html
18. https://www.freedesktop.org/software/systemd/man/latest/systemd-creds.html
19. https://docs.percona.com/pg-tde/index.html
20. https://pypi.org/project/apsw-sqlite3mc/
