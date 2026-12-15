---
name: docs-upkeep
description: 'Keeps a repository''s own documents placed, indexed and in step with the code: decides where a new document goes or which existing one it belongs in, writes ADRs only for decisions that deserve them, keeps the glossary, updates the index, links and, where the project adopted the layout, frontmatter in the same change, answers placement questions without editing, and finds the documents a code change makes wrong. Use when adding or moving a document under docs/, recording a decision or a term, or changing behavior that a current document describes, and for requests such as "이 문서 어디에 둬?", "ADR 써 줘", "결정 기록 남겨 줘", "용어 정리해 줘", "문서 최신화해 줘", "문서 색인 갱신", "코드 바꿨는데 문서도 맞춰 줘", "where should this doc go", "update the docs index". What a single document says and in what order belongs to tech-docs; sentence wording to natural-writing; API contract content to api-contract; module boundaries to architecture; reorganizing a whole docs folder to docs-reorg, which the user starts by name.'
---

# docs-upkeep

Keep the project's documents where a reader will look for them, say each fact once, and keep them true when
the code changes. A document set is healthy when a reader who knows nothing about the work can start at
`docs/README.md` and find the current answer, and no document contradicts the code.

- Follow the project's own layout first: the "How this folder is organized" section of its docs index, then
  the folders and names it already uses. [The default layout](references/layout.md) applies only where the
  project has adopted it (that section exists). In a project that has not, a new document copies its
  neighbours: no frontmatter, status or `docs/README.md` that they lack. Suggest the layout; adopting it is
  `docs-reorg`'s job.
- **A question, an audit or a draft changes no file.** "이 문서 어디에 둘까?", "회원과 고객을 어떻게 구분할까?",
  a review or a draft gets an answer or a proposal. Change files only when the user asked for the change. A
  decision or a term is written down only when the user settled it in their own words (your proposal and
  their question are not that) and the project's instructions allow writing it there or the user named the
  file. If the user limited the work to certain files, the index lines, changelog entries and generator
  changes outside them are proposed in the report, not made.
- Write only the documents the task needs, plus the index lines, links and frontmatter those changes require.
  Never edit `AGENTS.md`, `CLAUDE.md`, generated output, tool-owned folders, preserved originals or released
  changelog entries. Before you move or rename a document or heading, search those files for the old path
  yourself; the check does not read all of them. If one of them names it, do not move it: report the line and
  the new path, and move only after the user has seen that line and approves the move anyway. That line is a
  **user line** in the report. A link in generated output is fixed in its generator, then regenerated; if the
  generator is out of reach, the move waits the same way.
- Write reports to the user in Korean unless they use another language. Documents keep the language the
  project's documents of the same kind use.

## When not to use

- Deciding what one document contains and in what order: `tech-docs`. Use it for the body; this Skill decides
  where the document lives and what must change around it.
- Rewording sentences: `natural-writing`. HTTP contract design: `api-contract`. Boundary review: `architecture`.
- Moving or merging many existing documents, or adopting a layout: `docs-reorg`. If the user asks for that
  here, tell them to start `docs-reorg` and stop.
- Documents outside the repository (wikis, Notion, Google Docs).

## Process

1. **Find the layout.** Read the docs index (`docs/README.md`, or the file a docs site uses) and list
   `docs/`. Note the project's folders, naming style, required frontmatter ("Team project" line), ADR folder
   (`.adr-dir`, `docs/adr/`, `docs/decisions/`) and tool-owned folders. These win over the default. Run the
   check from step 8 now, before any edit, and keep its output.
2. **Look for the owner of the subject before writing.** Search the index, `GLOSSARY.md` and the docs for the
   subject's terms and identifiers. If a document already covers this subject for this reader, change that
   document. Create a new file only when no existing document can take the content without mixing readers or
   kinds (steps, look-up facts, reasons). Never start a second document on a subject because the first one is
   messy; report it instead.
3. **Place it by what the reader does with it** (details in [layout](references/layout.md)):
   understands why → `architecture/`; looks up a fact → `reference/`; follows steps → `guides/`, or
   `runbooks/` for operations; why a decision was made → `adr/`; not yet decided or done → `plans/`; record
   fixed at a date → `reports/`. Create a folder only for a real document.
4. **Decisions.** Write any record only under the rule above. Offer an ADR only when the decision is hard to reverse, would surprise a future reader
   without context, and came from a real trade-off. Otherwise record it in the document it affects. Never
   rewrite or delete an ADR: a changed decision gets a new ADR with `supersedes`, and the old one becomes
   `superseded` with `superseded_by`. Use the project's ADR template, or [templates](references/templates.md).
5. **Terms.** When the user settles what a term means or which name to use, propose the entry for
   `GLOSSARY.md` in the format in [templates](references/templates.md#glossary-glossarymd), and write it, creating
   the file for the first term, only under the rule above.
   If the code and the user's description disagree on a term or a behavior, say so and ask which is right
   before writing either down.
6. **Change everything around the document in the same change,** within the files the user allowed:
   frontmatter if the layout is adopted (`status`; `owner` and `updated` in a team project), the line in the
   index, links and anchors to and from moved or renamed files and
   headings (except user lines), and `supersedes`/`superseded_by` on both sides. A changelog gets a new
   entry; released entries stay as they are.
7. **Code changes.** When the task changes behavior, a contract, a command or a configuration key, find the
   documents that describe it: those listing the changed paths under `sources:`, and those that mention its
   identifiers, endpoints, keys or commands. A document last changed before the code it describes is worth
   reading first; that is a signal, not a verdict. For each claim that changes, pair the document line with
   the code line that now contradicts it. Generated documents: find the generator and its command, change
   the source and regenerate. If the task includes documentation, or the project's instructions say documents
   change with code, update them; otherwise list the pairs in your report and ask.
8. **Check.** Run `python3 scripts/check_docs.py <repo-root>` from this Skill's folder when Python 3 is
   available (read-only). Add `--team` only when the project adopted the layout and its index says "Team
   project: owner and updated are required."; being a team is not adopting the layout. Add `--skip <folder>`
   for each tool-owned folder, given relative to `docs/` (`--skip superpowers` for `docs/superpowers/`), and
   `--index index.md` for a docs site. It checks links only until the project adopts the layout; do not add
   `--layout` to make it stricter than the project. Compare with the run from step 1: fix the lines that are
   new, except user lines, and leave the old ones. In the report, old lines get one short sentence at most, and
   none in a small edit; new lines the user told you to skip get one sentence. Then read the index as a
   newcomer: is the changed document two links away?

## Common rationalizations

| Thought | Answer |
|---|---|
| "A new file is cleaner than editing the old one." | Two documents on one subject drift apart. Change the owner. |
| "I'll update the index later." | An unlisted document is lost. The index line ships with the document. |
| "Every decision deserves an ADR." | Three conditions or none. Small decisions live in the document they affect. |
| "The ADR is outdated; I'll fix its decision text." | ADRs are history. Supersede it with a new one. |
| "The doc was edited after the code, so it's right." | Compare the claim with the code. Dates only tell you where to look. |
| "The generated page has a typo; I'll fix it there." | The next run undoes it. Fix the source. |
| "The default layout is better than the project's." | The project's layout wins. Propose a change; do not migrate on the side. |
| "I'll create the full folder skeleton so it looks complete." | Empty folders and placeholder pages are noise. |

## Red flags

- A file changed for a question, an audit or a draft, or a decision written that the user did not settle.
- Frontmatter or a docs index added in a project that has not adopted the layout.
- A document moved while a file this Skill never edits still names its old path, without the user's approval
  of that line.
- A new document whose subject already has a document.
- A moved or renamed file or heading with links still pointing at the old one, other than an approved user
  line.
- A `superseded` document with no successor link, or a successor with no index line.
- A document claim about the code that you did not check against the code.
- `AGENTS.md`, `CLAUDE.md`, a generated file, a tool-owned folder, a preserved original, a released changelog
  entry or an ADR's decision text edited by this Skill.

## Verification

- [ ] A question, audit or draft request changed no file; decisions and terms were written only once the user
  settled them and writing there was allowed.
- [ ] The project's layout was followed; the default was used only where the project adopted it.
- [ ] No second document on an existing subject was created.
- [ ] Index line and every affected link and anchor changed in the same change, within the allowed files;
  no move broke a line in a protected file without the user's approval of that line.
- [ ] ADRs were written only for decisions meeting all three conditions; none was rewritten or deleted.
- [ ] Documents affected by the code change were updated or listed for the user, each with its code line.
- [ ] `check_docs.py` ran (`ACTUAL_PASS`/`ACTUAL_FAIL`) or is reported `NOT_RUN` with the reason; the report
  mentions the result only as step 8 allows.
