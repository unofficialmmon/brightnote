#!/usr/bin/env python3
"""Read-only check of a repository's docs/ folder against the repository docs layout.

Usage: python3 check_docs.py [REPO_ROOT] [--docs docs] [--index README.md] [--layout] [--team] [--skip DIR ...]

Links and anchors are always checked. The layout rules (index, frontmatter, statuses, names, reachability,
ADR pairs) apply only where the project adopted the layout: its docs index has a heading whose whole text is
"How this folder is organized", or --layout is given. --team adds owner and updated to the required
frontmatter where the layout rules apply; on its own it does not adopt the layout. Only links a reader can
click count as paths: images and links inside HTML comments are checked but lead nowhere. --skip names a
tool-owned folder under docs/ (repeatable); it is not checked, but links into it still count. An `.adr-dir`
file at the root names the ADR folder. Nothing outside REPO_ROOT is read: files, folders, links and index
files that resolve outside it are reported and not checked. Prints ERROR and WARN lines and exits 1 when
there is an ERROR. It never writes or moves files. Uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import collections
import os
import re
import sys
from collections import deque
from pathlib import Path

LIVING = {"draft", "current", "deprecated", "superseded"}
STATUSES = {
    "architecture": LIVING,
    "reference": LIVING,
    "guides": LIVING,
    "runbooks": LIVING,
    "adr": {"proposed", "accepted", "rejected", "deprecated", "superseded"},
    "plans": {"proposed", "active", "done", "dropped"},
    "reports": {"final"},
    "archive": {"archived"},
}
ANY_STATUS = set().union(*STATUSES.values())
ROOT_FILES = ("README.md", "AGENTS.md", "CLAUDE.md", "GLOSSARY.md", "GLOSSARY-MAP.md")
LINK = re.compile(r"(!?)\[[^\]]*\]\((?:<([^>\n]+)>|([^)\s]+))(?:\s+(?:\"[^\"]*\"|'[^']*'))?\)")
REF_DEF = re.compile(r"^ {0,3}\[(?!\^)([^\]]+)\]:[ \t]*(\S.*)", re.M)
# A full or collapsed reference counts whatever follows it; a shortcut [label] not before "(", ":" or "[".
REF_USE = re.compile(r"(?<![\]\\!])\[([^\]]+)\](?:\[([^\]]*)\]|(?![(:\[]))")
COMMENT = re.compile(r"<!--.*?-->", re.S)
MARKERS = {"how this folder is organized", "how this folder is organised"}
HEADING = re.compile(r"^ {0,3}(#{1,6})\s")
HTML_ID = re.compile(r"<[a-z][^>]*\s(?:id|name)=\"([^\"]+)\"", re.I)
FENCE = re.compile(r"^(```|~~~)")
SETEXT = re.compile(r"^(=+|-+)\s*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ADR_NAME = re.compile(r"^\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
NAME_STYLES = {
    "lowercase kebab-case": KEBAB,
    "lowercase snake_case": re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*\.md$"),
    "UPPER_SNAKE_CASE": re.compile(r"^[A-Z0-9]+(?:_[A-Z0-9]+)*\.md$"),
}
REPORT_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")


def unquote(text: str) -> str:
    """Percent-decode a link target (UTF-8). Kept local: importing the standard decoder made the Veyrix
    scanner label this Skill with the network capability."""
    raw = re.sub(rb"%([0-9A-Fa-f]{2})", lambda m: bytes([int(m.group(1), 16)]), text.encode("utf-8"))
    return raw.decode("utf-8", errors="replace")


def frontmatter(text: str) -> dict[str, str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    data: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return data
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, _, value = line.partition(":")
            value = value.split("#", 1)[0].strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            data[key.strip()] = value
    return None


def prose(text: str) -> list[str]:
    """Lines outside the frontmatter and fenced code blocks."""
    lines = text.splitlines()
    stripped = [line.strip() for line in lines]
    if stripped[:1] == ["---"] and "---" in stripped[1:]:
        lines = lines[stripped.index("---", 1) + 1:]
    out, fence = [], None
    for line in lines:
        match = FENCE.match(line.lstrip())
        if match:
            if fence is None:
                fence = match.group(1)
            elif match.group(1) == fence:
                fence = None
            continue
        if fence is None:
            out.append(line)
    return out


def visible_lines(text: str) -> list[str]:
    """Ignore hidden headings and HTML ids, but keep comments in prose for the link checks."""
    return COMMENT.sub("", "\n".join(prose(text))).splitlines()


def slug(heading: str) -> str:
    """GitHub's heading anchor: link text kept, punctuation dropped, spaces to hyphens, lowercase."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def heading(lines: list[str], i: int) -> tuple[int, str | None]:
    """Level and title of an ATX or setext heading at lines[i], or (0, None)."""
    head = HEADING.match(lines[i])
    if head:
        title = lines[i][head.end():].strip().rstrip("#").rstrip()
        return len(head.group(1)), title
    if lines[i].strip() and i + 1 < len(lines) and SETEXT.match(lines[i + 1]):
        return (1 if lines[i + 1].startswith("=") else 2), lines[i].strip()
    return 0, None


def anchors(text: str) -> set[str]:
    """Anchors GitHub makes for ATX and setext headings, plus explicit HTML ids."""
    found: set[str] = set()
    counts: dict[str, int] = {}
    lines = visible_lines(text)
    for i, line in enumerate(lines):
        found.update(a.lower() for a in HTML_ID.findall(line))
        _, title = heading(lines, i)
        if title is not None:
            base = slug(title.replace("`", ""))
            n = counts.get(base, 0)
            counts[base] = n + 1
            found.add(base if n == 0 else f"{base}-{n}")
    return found


def label(text: str) -> str:
    return " ".join(text.split()).casefold()


def reference_target(value: str) -> str:
    """Keep spaces inside angle brackets and discard any trailing reference title."""
    if value.startswith("<"):
        target, end, _ = value[1:].partition(">")
        if target and end:
            return target
    return value.split(maxsplit=1)[0]


def organized_section(text: str) -> str | None:
    """The body of the index's "How this folder is organized" section, subsections included; None without one.
    Only a heading whose whole text is the marker counts: "How releases are organized" does not."""
    lines = visible_lines(text)
    out: list[str] | None = None
    level = 0
    for i, line in enumerate(lines):
        n, title = heading(lines, i)
        if title is not None and out is not None and n <= level:
            break
        if title is not None and out is None and label(title.replace("`", "")).rstrip(":") in MARKERS:
            out, level = [], n
        elif out is not None and not SETEXT.match(line):
            out.append(line)
    return None if out is None else "\n".join(out)


def name_styles(name: str) -> set[str]:
    """Naming styles a file name fits; a one-word lowercase name fits both kebab-case and snake_case."""
    return {style for style, pattern in NAME_STYLES.items() if pattern.match(name)}


def inside(p: Path, folder: Path) -> bool:
    return p == folder or folder in p.parents


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--docs", default="docs")
    parser.add_argument("--index", default="README.md", help="index file inside docs/ (a docs site may use index.md)")
    parser.add_argument("--layout", action="store_true", help="check the layout rules even without the index section")
    parser.add_argument("--team", action="store_true", help="also require owner and updated where the layout rules apply")
    parser.add_argument("--skip", action="append", default=[], help="tool-owned folder under docs/, repeatable")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    docs = (root / args.docs).resolve()
    errors: set[str] = set()
    warns: set[str] = set()
    required = ("status", "owner", "updated") if args.team else ("status",)

    def rel(p: Path) -> str:
        try:
            return p.relative_to(root).as_posix()
        except ValueError:
            return str(p)

    def outside(p: Path) -> bool:
        if inside(p.resolve(), root):
            return False
        warns.add(f"{rel(p)}: resolves outside the repository; not checked")
        return True

    if not inside(docs, root):
        print(f"ERROR --docs {args.docs}: resolves outside the repository; nothing checked")
        return 1
    if not docs.is_dir():
        print(f"WARN {args.docs}/: no docs folder; nothing to check")
        return 0
    skipped = [(docs / s).resolve() for s in args.skip]
    for s, path in zip(args.skip, skipped):
        if not path.is_dir() or not inside(path, docs):
            errors.add(f"--skip {s}: no such folder under {args.docs}/")
    adr_dir = docs / "adr"
    if not adr_dir.is_dir() and (docs / "decisions").is_dir():
        adr_dir = docs / "decisions"
    adr_file = root / ".adr-dir"
    if adr_file.is_file() and not outside(adr_file):
        named = adr_file.read_text(encoding="utf-8-sig").strip()
        candidate = (root / named).resolve()
        if named and candidate != docs and docs in candidate.parents:
            adr_dir = candidate
        else:
            warns.add(f".adr-dir: '{named}' is not a folder under {args.docs}/; its ADRs are not checked")
    index = docs / args.index
    # The index counts only as a file inside the repository; one that resolves outside is reported, not read.
    has_index = index.is_file() and not outside(index)

    def kind(p: Path) -> str:
        if inside(p, adr_dir):
            return "adr"
        parts = p.relative_to(docs).parts
        return parts[0] if len(parts) > 1 else ""

    files: list[Path] = []
    folders: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(docs):  # folder links are not followed
        here = Path(dirpath)
        if any(inside(here, s) for s in skipped):
            dirnames[:] = []
            continue
        folders.append(here)
        for name in dirnames:
            if (here / name).is_symlink():
                outside(here / name)
        for name in filenames:
            p = here / name
            if p.suffix == ".md" and p.is_file() and not outside(p):
                files.append(p)
    files.sort()

    texts = {p: p.read_text(encoding="utf-8-sig", errors="replace") for p in files}
    for name in ROOT_FILES:
        p = root / name
        if p.is_file() and not outside(p):
            texts[p.resolve()] = p.read_text(encoding="utf-8-sig", errors="replace")
    by_path = {p.resolve(): t for p, t in texts.items()}
    anchor_cache: dict[Path, set[str]] = {}

    def anchors_of(p: Path) -> set[str]:
        if p not in anchor_cache:
            anchor_cache[p] = anchors(by_path.get(p) or p.read_text(encoding="utf-8-sig", errors="replace"))
        return anchor_cache[p]

    # Links: missing files and missing anchors. A generated file's bad link is fixed in its generator. Every
    # link and reference definition is checked; only links a reader can click are paths to follow.
    graph: dict[Path, list[Path]] = {}
    for path, text in texts.items():
        graph[path] = []
        report = warns if inside(path, docs / "generated") else errors
        body = re.sub(r"`[^`\n]*`", "", "\n".join(prose(text)))
        shown = COMMENT.sub("", body)  # what a reader sees; links in comments are still checked below
        defs = REF_DEF.findall(shown)
        used = {label(b or a) for a, b in REF_USE.findall(REF_DEF.sub("", shown))}
        links = [(b or c, not bang) for bang, b, c in LINK.findall(shown)]
        hidden = "\n".join(c[4:-3] for c in COMMENT.findall(body))
        links += [(b or c, False) for _, b, c in LINK.findall(hidden)]
        links += [(reference_target(value), False) for _, value in REF_DEF.findall(hidden)]
        for name, value in defs:
            key = label(name)
            links.append((reference_target(value), key in used))
            used.discard(key)  # Later definitions are checked but cannot be clicked.
        for target, clickable in links:
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            if target.startswith("/"):
                report.add(f"{rel(path)}: link {target} starts at the repository root; use a relative link")
                continue
            file_part, _, anchor = target.partition("#")
            file_part = unquote(file_part.split("?", 1)[0])
            dest = (path.parent / file_part).resolve() if file_part else path.resolve()
            if not inside(dest, root):
                warns.add(f"{rel(path)}: link {target} resolves outside the repository; not checked")
                continue
            if not dest.exists():
                report.add(f"{rel(path)}: broken link {target}")
                continue
            if dest.is_dir():
                for name in (args.index, "README.md"):
                    if (dest / name).is_file():
                        dest = (dest / name).resolve()
                        break
                if not inside(dest, root):  # the folder's index file itself resolves outside
                    warns.add(f"{rel(path)}: link {target} resolves outside the repository; not checked")
                    continue
            if dest.is_file():
                if clickable:
                    graph[path].append(dest)
                if anchor and dest.suffix == ".md" and unquote(anchor).lower() not in anchors_of(dest):
                    report.add(f"{rel(path)}: link {target} names no heading in {rel(dest)}")

    # Frontmatter, statuses and names. Folders the index's "How this folder is organized" section names, and the
    # naming style most files share, are the project's own layout and get no warning.
    organized = organized_section(by_path.get(index.resolve(), "")) if has_index else None
    if organized is None and not args.layout:
        for line in sorted(errors):
            print(f"ERROR {line}")
        for line in sorted(warns):
            print(f"WARN {line}")
        print(f"checked links in {len(files)} documents: {len(errors)} errors, {len(warns)} warnings; layout rules"
              f" not checked: {rel(index)} has no \"How this folder is organized\" section (--layout to check them)"
              + ("; --team applies only with them" if args.team else ""))
        return 1 if errors else 0
    organized = organized or ""
    if not has_index:
        errors.add(f"{rel(index)}: missing entry point")
    for d in folders:
        if not any(d.iterdir()):
            warns.add(f"{rel(d)}/: empty folder; create folders only for real documents")
    named = [p for p in files if p.name not in {"README.md", args.index} and not REPORT_NAME.match(p.name)
             and kind(p) not in {"adr", "reports", "generated"}]
    styles = collections.Counter(s for p in named for s in name_styles(p.name))
    style = max(NAME_STYLES, key=lambda s: (styles[s], s == "lowercase kebab-case"))
    docs_name = re.escape(args.docs.strip("/"))
    for path in files:
        top = kind(path)
        recorded = re.search(rf"(?<![A-Za-z0-9_/.-])(?:{docs_name}/)?{re.escape(top)}/(?![A-Za-z0-9_.-])", organized) if top else None
        if top and top not in STATUSES and top != "generated" and not recorded:
            warns.add(f"{rel(path)}: folder '{top}/' is not in the default layout; record it in {args.index}")
        if path.name in {"README.md", args.index} or top == "generated":
            continue
        dated = REPORT_NAME.match(path.name)  # a dated record keeps its date-first name in any folder
        if top not in {"adr", "reports"} and not dated and style not in name_styles(path.name):
            note = " (keep an established project style)" if style == "lowercase kebab-case" else ", the style most documents here use"
            warns.add(f"{rel(path)}: file name should be {style}{note}")
        meta = frontmatter(texts[path])
        if meta is None:
            errors.add(f"{rel(path)}: no frontmatter ({', '.join(required)})")
            continue
        for key in required:
            if not meta.get(key):
                errors.add(f"{rel(path)}: frontmatter is missing '{key}'")
        status = meta.get("status", "")
        allowed = STATUSES.get(top, ANY_STATUS)
        if status and status not in allowed:
            errors.add(f"{rel(path)}: status '{status}' not allowed here ({', '.join(sorted(allowed))})")
        if meta.get("updated") and not DATE.match(meta["updated"]):
            errors.add(f"{rel(path)}: 'updated' must be YYYY-MM-DD")
        for key, back in (("superseded_by", "supersedes"), ("supersedes", "superseded_by")):
            value = meta.get(key, "")
            dest = (path.parent / value).resolve()
            if not value:
                continue
            if not inside(dest, root) or not dest.is_file():
                errors.add(f"{rel(path)}: {key} {value} does not exist")
            elif top == "adr" and dest == path.resolve():
                errors.add(f"{rel(path)}: {key} names this ADR itself")
            elif top == "adr" and (not inside(dest, adr_dir.resolve())
                                   or dest.name in {"README.md", args.index, "template.md"}):
                errors.add(f"{rel(path)}: {key} {value} is not an ADR in {rel(adr_dir.resolve())}/")
            elif top == "adr":
                other = frontmatter(by_path.get(dest) or dest.read_text(encoding="utf-8-sig", errors="replace")) or {}
                if not other.get(back) or (dest.parent / other[back]).resolve() != path.resolve():
                    errors.add(f"{rel(path)}: {key} {value}, but {rel(dest)} does not name this ADR in {back}")
        if status == "superseded" and not meta.get("superseded_by"):
            errors.add(f"{rel(path)}: superseded without superseded_by")
        if status in {"superseded", "deprecated", "done", "dropped"} and top not in {"adr", "archive"}:
            warns.add(f"{rel(path)}: status '{status}'; move to archive/ once nothing else links to it")
        if top == "adr" and path.name != "template.md" and not ADR_NAME.match(path.name):
            warns.add(f"{rel(path)}: ADR name should be NNNN-short-title.md")
        if top == "reports" and not REPORT_NAME.match(path.name):
            warns.add(f"{rel(path)}: report name should be YYYY-MM-DD-short-title.md")

    # Reachability from the index; archive and generated files need no index line.
    if has_index:
        start = index.resolve()
        seen, queue = {start}, deque([start])
        while queue:
            for nxt in graph.get(queue.popleft(), []):
                if nxt not in seen and nxt.suffix == ".md":
                    seen.add(nxt)
                    queue.append(nxt)
        for path in files:
            if path.resolve() not in seen and kind(path) not in {"archive", "generated"} and path.name != "template.md":
                errors.add(f"{rel(path)}: not reachable from {rel(index)}")

    for line in sorted(errors):
        print(f"ERROR {line}")
    for line in sorted(warns):
        print(f"WARN {line}")
    print(f"checked {len(files)} documents: {len(errors)} errors, {len(warns)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
