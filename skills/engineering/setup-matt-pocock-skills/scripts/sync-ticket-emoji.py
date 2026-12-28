#!/usr/bin/env python3
"""Keep vault feature folders and ticket file names in step with their frontmatter.

Runs as a Claude Code PostToolUse hook (hook JSON on stdin) or by hand:

    sync-ticket-emoji.py <vault root> [--check]

Features: a feature's status is the frontmatter `status` of its spec.md, or of
its map.md when it has no spec. `done` or `wontfix` puts the folder in
<vault>/workspaces/<project>/features/_done/, any other status puts it in
features/. A feature with neither note stays where it is.

Tickets: for every <feature>/issues/*.md, the file name must be
"NN <KEY> <emoji> <slug>.md": the Jira key from its `jira` field, then the emoji
for its `status` (see the tracker doc's Status emoji table). A ticket with no key
or a status with no emoji leaves that part out. Older "NN-<slug>.md" names are
migrated too.

Every path in the vault's notes that goes through a feature's outdated folder,
and every wikilink that points at a ticket by an outdated name (including
table-escaped "[[path\\|alias]]" links), is rewritten to the current one.

As a hook it stays silent unless it changed something, then reports the changes
back to the agent. It never blocks the tool call: any error exits 0.
"""
import json
import pathlib
import re
import sys

EMOJI = {
    "needs-triage": "📥",
    "needs-info": "❓",
    "ready-for-agent": "🤖",
    "ready-for-human": "🙋",
    "in-progress": "🔨",
    "in-review": "👀",
    "claimed": "🚧",
    "resolved": "💡",
    "done": "✅",
    "wontfix": "🚫",
    "": "⚪",
}
ANY_EMOJI = "|".join(re.escape(e) for e in EMOJI.values())
JIRA_KEY = r"[A-Z][A-Z0-9]+-\d+"
STEM = re.compile(rf"^(\d+)(?:-| (?:{JIRA_KEY} )?(?:(?:{ANY_EMOJI}) )?)(.+)$")
FRONTMATTER = re.compile(r"---\n(.*?)\n---\n", re.S)
STATUS = re.compile(r"^status:[ \t]*(.*?)[ \t]*$", re.M)
# A scalar, an inline list or a block list. A key on a later line counts only inside
# "[" or after "- ", so an empty field never takes one from the next field.
JIRA = re.compile(rf"^jira:[ \t]*(?:\[\s*|(?:#.*)?\n\s*-[ \t]+)?['\"]?({JIRA_KEY})\b", re.M)
LINK = re.compile(r"\[\[(workspaces/[^\]|#\\]*?/issues/[^\]|#\\]+?)(\.md)?(?=\\?[\]|#])")
FEATURE_PATH = re.compile(r"workspaces/([^/\]|#\\\n]+)/features/(?:_done/)?([^/\]|#\\\n]+)/")
CLOSED = {"done", "wontfix"}
FINISHED = CLOSED | {"resolved"}
SKIP_DIRS = {".obsidian", ".git", ".trash"}


def note_status(path):
    """The note's `status`, or None when it has no frontmatter."""
    fm = FRONTMATTER.match(path.read_text(encoding="utf-8"))
    if not fm:
        return None
    sm = STATUS.search(fm.group(1))
    return sm.group(1).split(" #")[0].strip().strip("'\"") if sm else ""


def note_jira(path):
    """The first Jira key in the note's `jira`, or None."""
    fm = FRONTMATTER.match(path.read_text(encoding="utf-8"))
    jm = JIRA.search(fm.group(1)) if fm else None
    return jm.group(1) if jm else None


def feature_status(folder):
    for name in ("spec.md", "map.md"):
        if (folder / name).exists():
            return note_status(folder / name)
    return None


def subfolders(folder):
    if not folder.is_dir():
        return []
    return sorted(d for d in folder.iterdir() if d.is_dir() and d.name[0] not in "._")


def place_features(vault, write):
    """Move each feature folder to where its status says it belongs.

    Returns the folders as (path on disk, vault-relative path it belongs at),
    the (project, feature) -> vault-relative path map, and the report lines.
    """
    folders, home, report = [], {}, []
    for root in sorted(vault.glob("workspaces/*/features")):
        project, done = root.parent.name, root / "_done"
        opened, closed = subfolders(root), subfolders(done)
        twice = {d.name for d in opened} & {d.name for d in closed}
        for folder in opened + closed:
            if folder.name in twice:
                if folder.parent == root:
                    report.append(f"skipped {project}/{folder.name} (in both features/ and features/_done/)")
                folders.append((folder, str(folder.relative_to(vault))))
                continue
            status = feature_status(folder)
            target = folder
            if status is not None:
                target = (done if status in CLOSED else root) / folder.name
            if target != folder:
                line = f"moved feature {folder.name} to {target.parent.relative_to(vault)}/"
                left = [t.stem for t in sorted(folder.glob("issues/*.md"))
                        if (note_status(t) or "") not in FINISHED]
                if status in CLOSED and left:
                    line += f" with {len(left)} open ticket(s): {', '.join(left)}"
                if write:
                    target.parent.mkdir(exist_ok=True)
                    folder.rename(target)
                    folder = target
                report.append(line)
            rel = str(target.relative_to(vault))
            folders.append((folder, rel))
            home[(project, target.name)] = rel
    return folders, home, report


def sync(vault, write=True):
    folders, home, report = place_features(vault, write)
    names = set()  # vault-relative stem paths of every ticket
    current = {}  # (issues dir, number, slug) -> vault-relative stem path
    for folder, rel in folders:
        for path in sorted(folder.glob("issues/*.md")):
            m = STEM.match(path.stem)
            if not m:
                continue
            num, slug = m.groups()
            emoji = EMOJI.get(note_status(path) or "")
            want = " ".join(filter(None, (num, note_jira(path), emoji, slug)))
            stem = path.stem
            if want != stem:
                target = path.with_name(want + ".md")
                if target.exists():
                    report.append(f"skipped {path.name} -> {target.name} (target exists)")
                else:
                    if write:
                        path.rename(target)
                    report.append(f"renamed {path.name} -> {target.name}")
                    stem = want
            names.add(f"{rel}/issues/{stem}")
            current[(f"{rel}/issues", num, slug)] = f"{rel}/issues/{stem}"

    links = 0
    for f in vault.rglob("*"):
        if f.suffix not in (".md", ".base", ".canvas") or SKIP_DIRS & set(f.parts):
            continue
        try:
            text = f.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if "/features/" not in text:
            continue
        count = [0]

        def fix_folder(m):
            new = home.get(m.groups())
            if not new or m.group(0) == new + "/":
                return m.group(0)
            count[0] += 1
            return new + "/"

        def fix_ticket(m):
            target = m.group(1)
            if target in names:
                return m.group(0)
            rel_dir, _, stem = target.rpartition("/")
            sm = STEM.match(stem)
            new = current.get((rel_dir, *sm.groups())) if sm else None
            if not new:
                return m.group(0)
            count[0] += 1
            return "[[" + new + (m.group(2) or "")

        new_text = LINK.sub(fix_ticket, FEATURE_PATH.sub(fix_folder, text))
        if count[0]:
            links += count[0]
            if write:
                f.write_bytes(new_text.encode("utf-8"))
    if links:
        report.append(f"rewrote {links} link(s) to moved features and renamed tickets")
    return report


def main():
    vault = pathlib.Path(sys.argv[1]).expanduser()
    if not (vault / "workspaces").is_dir():
        return
    as_hook = not sys.stdin.isatty() and "--check" not in sys.argv
    if as_hook:
        raw = sys.stdin.read()
        as_hook = bool(raw.strip())  # an agent running it by hand has no terminal either
    if as_hook:
        try:
            cwd = json.loads(raw).get("cwd", "")
        except ValueError:
            cwd = ""
        if "workspaces" not in raw and not cwd.startswith(str(vault)):
            return
    report = sync(vault, write="--check" not in sys.argv)
    if not report:
        return
    summary = "Vault sync: " + "; ".join(report)
    if as_hook:
        print(json.dumps({
            "systemMessage": summary,
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": summary + ". Feature folders follow their status, "
                "ticket file names their status and Jira key; use the new paths.",
            },
        }, ensure_ascii=False))
    else:
        print(summary)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # a hook must never break the tool call
        print(f"sync-ticket-emoji: {exc}", file=sys.stderr)
    sys.exit(0)
