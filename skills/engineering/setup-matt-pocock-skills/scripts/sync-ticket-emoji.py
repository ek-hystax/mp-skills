#!/usr/bin/env python3
"""Keep vault ticket file names in step with their frontmatter status.

Runs as a Claude Code PostToolUse hook (hook JSON on stdin) or by hand:

    sync-ticket-emoji.py <vault root> [--check]

For every ticket at <vault>/workspaces/<project>/<feature>/issues/*.md, the file
name must be "NN <emoji> <slug>.md" for its `status` (see the tracker doc's
Status emoji table), or "NN <slug>.md" for a status with no emoji. Older
"NN-<slug>.md" names are migrated too. After any rename, every wikilink in the
vault that points at a ticket by an outdated name (including table-escaped
"[[path\\|alias]]" links) is rewritten to the current name.

As a hook it stays silent unless it changed something, then reports the renames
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
STEM = re.compile(rf"^(\d+)(?:-| (?:(?:{ANY_EMOJI}) )?)(.+)$")
FRONTMATTER = re.compile(r"---\n(.*?)\n---\n", re.S)
STATUS = re.compile(r"^status:[ \t]*(.*?)[ \t]*$", re.M)
LINK = re.compile(r"\[\[(workspaces/[^\]|#\\]*?/issues/[^\]|#\\]+?)(\.md)?(?=\\?[\]|#])")
SKIP_DIRS = {".obsidian", ".git", ".trash"}


def ticket_status(path):
    text = path.read_text(encoding="utf-8")
    fm = FRONTMATTER.match(text)
    sm = STATUS.search(fm.group(1)) if fm else None
    return sm.group(1).strip().strip("'\"") if sm else ""


def sync(vault, write=True):
    renames, skipped = [], []
    current = {}  # (issues dir, number, slug) -> current vault-relative stem path
    for path in sorted(vault.glob("workspaces/*/*/issues/*.md")):
        m = STEM.match(path.stem)
        if not m:
            continue
        num, slug = m.groups()
        emoji = EMOJI.get(ticket_status(path))
        want = f"{num} {emoji} {slug}" if emoji else f"{num} {slug}"
        target = path.with_name(want + ".md")
        if want != path.stem:
            if target.exists():
                skipped.append(f"{path.name} -> {target.name} (target exists)")
            else:
                if write:
                    path.rename(target)
                renames.append((path.name, target.name))
                path = target
        rel_dir = str(path.parent.relative_to(vault))
        current[(rel_dir, num, slug)] = str(path.relative_to(vault).with_suffix(""))

    links = 0
    for f in vault.rglob("*"):
        if f.suffix not in (".md", ".base", ".canvas") or SKIP_DIRS & set(f.parts):
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        if "/issues/" not in text:
            continue
        count = [0]

        def fix(m):
            target = m.group(1)
            if (vault / (target + ".md")).exists():
                return m.group(0)
            rel_dir, _, stem = target.rpartition("/")
            sm = STEM.match(stem)
            new = current.get((rel_dir, *sm.groups())) if sm else None
            if not new:
                return m.group(0)
            count[0] += 1
            return "[[" + new + (m.group(2) or "")

        new_text = LINK.sub(fix, text)
        if count[0]:
            links += count[0]
            if write:
                f.write_text(new_text, encoding="utf-8")
    return renames, links, skipped


def main():
    vault = pathlib.Path(sys.argv[1]).expanduser()
    if not (vault / "workspaces").is_dir():
        return
    as_hook = not sys.stdin.isatty() and "--check" not in sys.argv
    if as_hook:
        raw = sys.stdin.read()
        try:
            cwd = json.loads(raw).get("cwd", "")
        except ValueError:
            cwd = ""
        if "workspaces" not in raw and not cwd.startswith(str(vault)):
            return
    renames, links, skipped = sync(vault, write="--check" not in sys.argv)
    if not (renames or links or skipped):
        return
    lines = [f"renamed {a} -> {b}" for a, b in renames]
    if links:
        lines.append(f"rewrote {links} wikilink(s) to renamed tickets")
    lines += [f"skipped {s}" for s in skipped]
    summary = "Vault ticket sync: " + "; ".join(lines)
    if as_hook:
        print(json.dumps({
            "systemMessage": summary,
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": summary + ". Ticket file names carry the status emoji; "
                "refer to these tickets by their new paths.",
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
