# Templates

Contents: docs/README.md · ADR · glossary · plan

Use these only where the project has no template of its own (`docs/adr/template.md`, `.github/` templates, an
existing document of the same kind). Leave out sections that have nothing in them.

## Index (`docs/README.md`)

```markdown
# Documents

## How this folder is organized

This project follows the repository docs layout (adopted 2026-12-14). Differences: none.
Team project: owner and updated are required.   <!-- only in a team project -->

| Folder | For |
|---|---|
| architecture/ | why the system is shaped this way |
| reference/ | facts to look up: contracts, configuration |
| guides/ | step-by-step development and integration tasks |
| adr/ | decisions and the options they rejected |

Tool-owned folders: `superpowers/plans/` (written by the writing-plans Skill; new plans go there, not plans/).

## Architecture

- [Service boundaries](architecture/service-boundaries.md): which service owns which data

## Reference

- [Error codes](reference/errors.md): every error code and what the client should do

## Decisions

- [0001 Use JWT access tokens with server-side refresh](adr/0001-jwt-access-refresh.md)
- [0002 Drop session cookies](adr/0002-drop-session-cookies.md) (superseded)

Glossary: [GLOSSARY.md](../GLOSSARY.md). Older documents: [archive](archive/).   <!-- only once archive/ exists -->
```

## ADR (`docs/adr/NNNN-title.md`)

Nygard's form with the MADR fields a later reader needs. Options and Consequences are optional for a small
decision; Context and Decision are not.

```markdown
---
status: proposed        # proposed | accepted | rejected | deprecated | superseded
owner: team-or-person   # team project
updated: 2026-12-14     # team project
supersedes:             # only when this replaces an earlier ADR
superseded_by:          # only when superseded
---

# NNNN. Decision in one line, as a statement

## Context

The problem, the forces and the constraints, with links to the code or documents they come from.

## Options

1. **Option A**: what it is. Good: ... Bad: ...
2. **Option B**: ...

## Decision

What was chosen, in one or two sentences, and the reason that decided it.

## Consequences

What becomes easier, what becomes harder, what must now be done, and what would make us revisit this.
```

## Glossary (`GLOSSARY.md`)

```markdown
# Scheduling

Plans when tenants' jobs run and on which workers.

## Language

**Workload**:
One unit of work a **Tenant** asks to run, with its schedule and limits.
_Avoid_: job, task

**Tenant**:
An organization whose users and data are kept apart from every other organization's.
_Avoid_: customer, account
```

- One entry per term. When the project uses several words for one thing, keep one and put the others under
  `_Avoid_`.
- Say what the term means in one or two sentences. Leave implementation out: class names, tables and
  endpoints belong in `reference/`.
- Only words with a meaning particular to this project; general programming words stay out.
- Bold another glossary term when a definition uses it. Add subheadings once terms fall into groups.
- `GLOSSARY-MAP.md` for several contexts: one line per context (link to its `GLOSSARY.md`, what it covers),
  then one line per relationship between contexts.

## Plan (`docs/plans/title.md`)

```markdown
---
status: active          # proposed | active | done | dropped
---

# Goal in one line

## Why
## Scope and out of scope
## Steps (with progress)
- [x] ...
- [ ] ...
## Decisions made during the work
## Open questions
```
