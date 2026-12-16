---
name: setup-matt-pocock-skills
description: "Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills."
disable-model-invocation: true
---

# Setup Matt Pocock's Skills

Scaffold the per-repo configuration that the engineering skills assume:

- **Issue tracker**: where issues live (an Obsidian vault by default; GitHub, GitLab and local markdown are also supported out of the box)
- **Triage labels**: the strings used for the five canonical triage roles
- **Domain docs**: where `GLOSSARY.md` and ADRs live, and the consumer rules for reading them

In **vault mode** the configuration lives outside the repo: an `_agents/` folder in the project's vault folder, a row in the vault's repo map, and the `## Agent skills (vault)` block in the user's global `~/.claude/CLAUDE.md` ([global-claude-block.md](./global-claude-block.md) defines the vault root, workspaces root, repo map and vault project). The repo's `CLAUDE.md`, `AGENTS.md` and `docs/agents/` stay exactly as they are.

This is a prompt-driven skill, not a deterministic script. Explore, present what you found, confirm with the user, then write.

## Process

### 1. Explore

Look at the current repo to understand its starting state. Read whatever exists; don't assume:

- `git remote -v` and `.git/config`: is this a GitHub repo? Which one?
- The vault: does `~/.claude/CLAUDE.md` already hold the `## Agent skills (vault)` block? If so, take the vault root from it. Otherwise read Obsidian's `obsidian.json` (`~/Library/Application Support/obsidian/` on macOS, `~/.config/obsidian/` on Linux, `%APPDATA%\obsidian\` on Windows): each entry under `vaults` has a `path`, and the one marked `open` is the likely pick.
- The repo map (`<vault root>/workspaces/_repos.md`): is `git remote get-url origin` listed, and under which project? Which project folders exist in `workspaces/`, and does the matching one already have `_agents/`?
- `AGENTS.md` and `CLAUDE.md` at the repo root: does either exist? Is there already an `## Agent skills` section in either?
- `GLOSSARY.md` and `GLOSSARY-MAP.md` at the repo root, and the legacy `CONTEXT.md` / `CONTEXT-MAP.md`. If a legacy file exists and is a glossary of domain terms (not, say, the agent context file `CLAUDE.md` links to), once Section A settles on a tracker other than Vault, offer to `git mv` it to its `GLOSSARY` name and rewrite those names in `docs/agents/domain.md`.
- `docs/adr/` and any `src/*/docs/adr/` directories
- `docs/agents/`: does this skill's prior output already exist?
- `.scratch/`: a sign that a local-markdown issue tracker convention is already in use
- Is the `triage` skill installed? (a `triage` skill folder alongside this one, or `triage` in your available skills.) This decides whether Section B runs at all.
- [Bounded contexts](https://martinfowler.com/bliki/BoundedContext.html), in the DDD sense. Almost every repo has just one.

### 2. Present findings and ask

Summarise what's present and what's missing. Then take the sections in order. One section, one answer, then the next.

Lead each section with the recommended answer so the user can accept it in a word. Give a one-line explainer only when the choice genuinely branches; skip the section entirely when exploration already settled it (Section B when `triage` isn't installed, Section C when there's only one bounded context).

**Section A: Issue tracker.**

> Explainer: The "issue tracker" is where issues live for this repo. Skills like `to-tickets`, `triage`, and `to-spec` read from and write to it. They need to know whether to write a note in your Obsidian vault, call `gh issue create`, write a markdown file under `.scratch/`, or follow some other workflow you describe. Pick the place you actually track work for this repo.

Default posture: propose **Vault**. When the user prefers a tracker tied to the repo, a `git remote` pointing at GitHub suggests GitHub, and one pointing at GitLab (`gitlab.com` or a self-hosted host) suggests GitLab. The options:

- **Vault (Obsidian)**: specs, tickets and every other artifact live as notes in the user's Obsidian vault under `workspaces/<project>/`; nothing is written to the repo
- **GitHub**: issues live in the repo's GitHub Issues (uses the `gh` CLI)
- **GitLab**: issues live in the repo's GitLab Issues (uses the [`glab`](https://gitlab.com/gitlab-org/cli) CLI)
- **Local markdown**: issues live as files under `.scratch/<feature>/` in this repo (good for solo projects or repos without a remote)
- **Other** (Jira, Linear, etc.): ask the user to describe the workflow in one paragraph; the skill will record it as freeform prose

On **Vault**, settle two values. The **vault root** comes from exploration; ask when `obsidian.json` is missing or lists several vaults. The **project** is the repo map's row for this remote (a `-` row counts as unlisted); otherwise ask, offering the existing project folders and the repo's name as a new one. A repo with no `origin` remote can't be keyed in the repo map: get one from the user or offer local markdown instead. When the project already has `_agents/` (another repo of the same project set it up), keep it and skip Sections B and C. When the repo's `CLAUDE.md` or `AGENTS.md` already has an `## Agent skills` block, skills keep using it over the vault: tell the user, who removes it if they still want Vault.

For the other options, record the choice in `docs/agents/issue-tracker.md`. The GitHub and GitLab templates carry a "PRs as a request surface" flag, defaulted **off**. Leave it off: a user who wants external PRs in the triage queue can flip the flag in the file later.

A GitHub or GitLab tracker needs a reachable repo. When the user picks one and no `git remote` points at that host, get the repo URL from them and wire it up (`git init` if needed, `git remote add origin <url>`) before going further. Done when `gh repo view` / `glab repo view` prints the project from inside this directory; if it can't, stop and tell the user what's missing.

**Section B: Triage label vocabulary.** Skip this section entirely if the `triage` skill isn't installed (exploration told you), since an uninstalled skill needs no labels. On Vault, skip it as well: the roles are frontmatter `status` values with no existing vocabulary to match, and step 4 always writes the vault mapping as-is.

If it is installed, ask exactly one question:

> Do you want to keep the default triage labels? (recommended: **yes**)

The defaults are the five canonical roles, each label string equal to its name: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. On **yes**, write them as-is. Only if the user says no, usually because their tracker already uses other names (e.g. `bug:triage` for `needs-triage`), collect the overrides so `triage` applies existing labels instead of creating duplicates.

**Section C: Domain docs.** Default to **single-context** (one `GLOSSARY.md` + `docs/adr/` at the repo root). This fits almost every repo; write it without asking.

Offer **multi-context** (a root `GLOSSARY-MAP.md` pointing to per-context `GLOSSARY.md` files) only when exploration found several bounded contexts. Then confirm which layout they want.

On Vault, write the vault domain doc without asking: single-context, with the glossary and ADRs in the project folder.

### 3. Confirm and edit

Show the user a draft of:

- The `## Agent skills` block to add to whichever of `CLAUDE.md` / `AGENTS.md` is being edited (see step 4 for selection rules)
- The contents of `docs/agents/issue-tracker.md`, `docs/agents/domain.md`, and `docs/agents/triage-labels.md` (the last only when `triage` is installed)

On Vault, the draft is instead: the three `_agents/` files, the repo map row, and the global block and `_tickets.base` when each is missing.

Let them edit before writing.

### 4. Write

**Vault mode** writes only into the vault and the global `~/.claude/CLAUDE.md`. In the `_agents/` templates and `tickets.base`, replace `<project>` with the project folder's name.

1. `_agents/` in `<vault root>/workspaces/<project>/`, unless it already exists: `issue-tracker.md` from [issue-tracker-vault.md](./issue-tracker-vault.md), `domain.md` from [domain-vault.md](./domain-vault.md), `triage-labels.md` from [triage-labels-vault.md](./triage-labels-vault.md).
2. The repo map: create `<vault root>/workspaces/_repos.md` from [repos-map.md](./repos-map.md) if missing, then record `| <remote URL> | <project> | <yyyy-mm-dd> |` for this remote: append it when the remote is unlisted, replace the row in place when its project is `-`, and leave a row naming a project as it is.
3. `<vault root>/workspaces/<project>/_tickets.base` from [tickets.base](./tickets.base) if missing: an Obsidian Base grouping the project's tickets by `status`.
4. The global block: if `~/.claude/CLAUDE.md` has no `## Agent skills (vault)` heading, append [global-claude-block.md](./global-claude-block.md) with `<vault root>` replaced by the vault's absolute path, creating the file if needed. An existing block stays untouched.

Vault mode is done when those files exist and `git status` in the repo shows nothing new. Go to step 5.

The rest of this step covers the other trackers. When `~/.claude/CLAUDE.md` holds the `## Agent skills (vault)` block and the repo has an `origin` remote, also set this remote's row in the repo map to project `-` (replace its row, or append one, creating `_repos.md` from [repos-map.md](./repos-map.md) if missing), so the vault never overrides this choice.

**Pick the file to edit:**

- If `CLAUDE.md` exists, edit it.
- Else if `AGENTS.md` exists, edit it.
- If neither exists, ask the user which one to create; don't pick for them.

Never create `AGENTS.md` when `CLAUDE.md` already exists (or vice versa); always edit the one that's already there.

If an `## Agent skills` block already exists in the chosen file, update its contents in-place rather than appending a duplicate. Don't overwrite user edits to the surrounding sections.

The block:

```markdown
## Agent skills

### Issue tracker

[one-line summary of where issues are tracked]. See `docs/agents/issue-tracker.md`.

### Triage labels

[one-line summary of the label vocabulary]. See `docs/agents/triage-labels.md`.

### Domain docs

[one-line summary of layout: "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

On GitLab, end the `### Issue tracker` summary with: "Write merge request (MR) descriptions with the `pr` skill."

Include the `### Triage labels` sub-block, and write `docs/agents/triage-labels.md`, only when `triage` is installed and Section B ran. When it isn't, both are omitted.

When Section B ran on GitHub or GitLab, create each configured label the tracker lacks (`gh label create` / `glab label create`).

Then write the docs files using the seed templates in this skill folder as a starting point:

- [issue-tracker-github.md](./issue-tracker-github.md): GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md): GitLab issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md): local-markdown issue tracker
- [triage-labels.md](./triage-labels.md): label mapping (only if `triage` is installed)
- [domain.md](./domain.md): domain doc consumer rules + layout

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description.

### 5. Done

Tell the user the setup is complete. Mention they can edit `docs/agents/*.md` (on Vault, the project's `_agents/*.md`) directly later; re-running this skill is only necessary if they want to switch issue trackers or restart from scratch.
