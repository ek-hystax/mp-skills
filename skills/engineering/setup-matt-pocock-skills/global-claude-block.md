## Agent skills (vault)

The engineering skills keep every artifact (specs, tickets, glossary, ADRs, research, questionnaires, handoffs, reports) in an Obsidian vault, one folder per project, never in the repo.

- **Vault root**: `<vault root>`
- **Workspaces root**: `<vault root>/workspaces`, one folder per project.
- **Repo map**: `<vault root>/workspaces/_repos.md`, a table `| Remote URL | Project | Added |` keyed by `git remote get-url origin`, never by directory name (worktrees change it). Several repos can map to one project.

Whenever a skill cites the issue tracker, the tracker doc, the domain doc, triage labels or the Agent skills block, resolve the **vault project** first, once per session:

1. If the repo's `CLAUDE.md` or `AGENTS.md` has an `## Agent skills` block (upstream per-repo config), no vault project resolves: ask nothing, and the skill uses that block.
2. Look up `git remote get-url origin` in the repo map. The SSH and HTTPS forms of the same repo match.
3. Not listed: ask the user once which project this repo belongs to, offering the existing folders in the workspaces root, and append `| <remote URL> | <chosen project> | <yyyy-mm-dd> |` to the repo map. If the user declines, append the row with project `-`.
4. Project `-`, or no `origin` remote: no vault project resolves, and the skill uses its upstream defaults.
5. Otherwise read the project's `_agents/` folder in the workspaces root: `issue-tracker.md` (**the tracker doc**), `domain.md` (**the domain doc**) and `triage-labels.md`. They take the place of upstream's `docs/agents/` files. If `_agents/` is missing, tell the user to run `/setup-matt-pocock-skills` and wait.

**Ticket status**: changing a vault ticket's `status` or `jira`, inside a skill or not, also renames its file to match (`NN <KEY> <emoji> <slug>.md`, without `<KEY>` when `jira` is empty) and rewrites the links to it, per the tracker doc's **Status emoji** rule. Find a ticket by its number (`NN *.md`), since the name changes. If you read the tracker doc earlier in a long session, re-read it before changing a ticket.

**Feature status**: a project's feature folders live in `features/`, closed ones in `features/_done/`. Setting a spec's `status` to `done` or `wontfix` closes the whole feature and moves its folder, so do it only when the user says to close that feature, per the tracker doc's **Closing a feature** rule. Tickets in `features/_done/` are not open work.
