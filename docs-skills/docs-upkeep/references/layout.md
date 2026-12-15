# Repository docs layout

Contents: folders · root files · glossary · names · frontmatter · statuses · ADRs · index and links ·
tool-owned folders · what is never moved · adoption

This is the default layout for a repository's own documents. It applies only where the project has no layout
of its own, and only once the project adopts it: its docs index gets the "How this folder is organized"
section, through `docs-reorg` or the user's own request. From then on that index is the authority and this file
is only the fallback. Until then, new documents copy the form of their neighbours, and the check reads links
only.

## Folders

Create a folder only when at least one real document goes into it. Never create empty folders or placeholder
pages to "complete" the layout. The question that places a document is: what does its reader do with it?

| Folder | The reader... | Holds | Does not hold |
|---|---|---|---|
| `docs/architecture/` | wants to understand why the system is shaped this way | Boundaries, ownership, data flow, current design explained | Step lists; decisions still open |
| `docs/reference/` | looks up a fact while working | Contracts (API, events, permissions, errors, data), configuration keys | Reasons; procedures |
| `docs/guides/` | follows steps to finish a task | Development setup, integration, release, migration how-tos | Background essays |
| `docs/runbooks/` | follows steps under pressure in operation | Deploy, rollback, incident response, on-call checks | Anything a non-operated project would need |
| `docs/adr/` | wants to know why a decision was made and what was rejected | Architecture decision records, `NNNN-title.md` | Current behavior; meeting notes |
| `docs/plans/` | tracks work not yet decided or not yet done | Proposals, designs under review, execution plans with progress | Anything decided and done |
| `docs/reports/` | needs a record fixed at a point in time | Postmortems, audits, evaluation results, `YYYY-MM-DD-title.md` | Living documents |
| `docs/generated/` | reads output of a tool | Generated schema docs, API docs, diagrams | Hand-edited text |
| `docs/archive/` | rarely: needs an old version | Superseded and dropped living documents and plans | Anything current; ADRs |

Diátaxis: `guides` and `runbooks` are how-to, `reference` is reference, `architecture` and `adr` are
explanation. A tutorial (learning by doing) is rare in an internal repository; put it under `guides/` and say
so in its first line. A small project may stop at `docs/README.md` plus one or two folders; that is the
expected outcome, not a partial adoption.

Split a folder only when it passes about 15 documents, by the project's own areas (`reference/api/`,
`reference/events/`), not by document type again. Machine-readable contracts that live next to the code
(OpenAPI, protobuf, JSON Schema) stay there; `reference/` links to them and adds only what the file cannot say.

## Root files

- `README.md`: what the project is, the fastest path to running it, a link to `docs/README.md`.
- `AGENTS.md` / `CLAUDE.md`: the project's own agent instructions. These Skills never edit them. They should
  point to `docs/README.md` with one line that says what is there and when to open it, not copy documents.
- `GLOSSARY.md`: the project's terms (next section).
- `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE`: stay where tools expect them. A changelog is
  append-only: add entries, never rewrite released ones.
- Nested `README.md` files in code folders stay where they are; they document that folder.

## Glossary

One `GLOSSARY.md` at the repository root, created when the first term is settled, not before. A repository
with separate contexts keeps one `GLOSSARY.md` per context next to its code and a root `GLOSSARY-MAP.md` that
lists them and how they relate. Format and rules are in the Glossary section of `templates.md`.

## Names

- Lowercase kebab-case English file names: `token-refresh.md`, not `TokenRefresh.md`. Titles inside may be in
  any language.
- ADRs: `NNNN-short-title.md`, four digits, never renumbered, numbers never reused.
- Reports: `YYYY-MM-DD-short-title.md`.
- One subject per file name. Avoid `misc.md`, `notes.md`, `new-design-v2-final.md`.
- A project with an established naming style (for example `UPPER_SNAKE.md`) keeps it.

## Frontmatter

Every document under `docs/` except the indexes (`README.md` files), `generated/` and tool-owned folders
starts with:

```yaml
---
status: current        # required; values per folder below
owner: team-or-person  # required in a team project
updated: 2026-12-14    # required in a team project: last check against the code, not last typo fix
---
```

A project is a team project when more than one person maintains its documents; its `docs/README.md` says
"Team project: owner and updated are required." Optional keys: `superseded_by: <relative path>` (required
with `status: superseded`), `supersedes: <relative path>` (on the ADR or document that replaces another),
`sources:` (code or config paths the document describes, used to find documents a change affects).

## Statuses

| Where | Allowed values |
|---|---|
| `architecture`, `reference`, `guides`, `runbooks` | `draft`, `current`, `deprecated`, `superseded` |
| `adr` | `proposed`, `accepted`, `rejected`, `deprecated`, `superseded` |
| `plans` | `proposed`, `active`, `done`, `dropped` |
| `reports` | `final` (never updated afterwards; correct it with a dated addendum) |
| `archive` | `archived` |

- A `superseded` or `deprecated` living document moves to `archive/` once nothing links to it except the
  index and its successor.
- A plan that is `done` leaves its lasting content where it belongs (an ADR for the decision, `architecture/`
  or `reference/` for the result) and then moves to `archive/`; a `dropped` plan moves with one line on why.

## ADRs

Write an ADR only when all three hold: the decision is hard to reverse, a future reader would be surprised by
it without context, and it came from a real trade-off. Otherwise the decision goes into the document it
affects. ADRs are never moved or deleted: a changed decision gets a new ADR with `supersedes`, and the old one
becomes `superseded` with `superseded_by`; its body stays as written. The folder is `docs/adr/` unless the
project already has one: an `.adr-dir` file at the root, or existing ADRs elsewhere (`docs/decisions/`).

## Index and links

- `docs/README.md` is the one entry point; GitHub shows it when the folder is opened. A docs site (MkDocs,
  Docusaurus) keeps the index file its tool expects instead.
- It opens with "How this folder is organized": the folders in use and every rule that differs from this
  layout. Then it lists every document outside `archive/`, grouped by folder, one line each: link, purpose,
  status when not `current`. It links to `archive/` once.
- Every document is reachable from the index. A document nobody links to is missing from the index or dead.
- Links are relative (`../reference/errors.md`); anchors match a heading (`errors.md#retry-codes`).
- Say a fact once. Other documents link to the one that owns it and add at most a one-line summary.
- When a document moves or a heading is renamed, every link to it changes in the same commit. A link in
  generated output changes through its generator. If a file these Skills never edit links to it, the move
  waits: it happens only after the user has seen that line and approves the move as an exception for it.

## Tool-owned folders

Some tools write documents under `docs/` by path, for example `docs/superpowers/plans/` from the
`writing-plans` Skill. Do not move or restyle them and do not add frontmatter to them. List each such folder
once in `docs/README.md` under "Tool-owned folders", with the tool that writes it; pass it to the check with
`--skip`. If one overlaps `plans/`, say which one the project uses for new plans.

## What is never moved or rewritten

- The root files above.
- Generated files: change the generator (find its source and command first), never the output.
- Documents that other tools, sites or CI read by path, unless their configuration changes in the same commit.
- Preserved originals: vendored or upstream text, legal text, signed records.
- Report and ADR bodies: only status and links may change.

## Adoption

Adopt per area, not all at once: pick one area whose documents cross several places, move it, check that a
reader without context finds what they need from the index, then continue. `docs-reorg` runs this;
`docs-upkeep` keeps it current afterwards.
