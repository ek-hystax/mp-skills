## Agent skills (vault)

The engineering skills keep every artifact (specs, tickets, glossary, ADRs, research, questionnaires, handoffs, reports) in an Obsidian vault, one folder per project, never in the repo.

- **Vault root**: `<vault root>`
- **Workspaces root**: `<vault root>/workspaces`, one folder per project.
- **Repo map**: `<vault root>/workspaces/_repos.md`, a table `| Remote URL | Project | Added |` keyed by `git remote get-url origin`, never by directory name (worktrees change it). Several repos can map to one project.

Whenever a skill needs its config or an artifact location, resolve the **vault project** first, once per session:

1. Look up `git remote get-url origin` in the repo map. The SSH and HTTPS forms of the same repo match.
2. Not listed: ask the user once which project this repo belongs to, offering the existing folders in the workspaces root, and append `| <remote URL> | <project> | <yyyy-mm-dd> |` to the repo map. If the user declines, append the row with project `-`.
3. Project `-`, or no `origin` remote: no vault project resolves, and the skill uses its upstream defaults.
4. Otherwise read the project's `_agents/` folder in the workspaces root: `issue-tracker.md` (**the tracker doc**), `domain.md` (**the domain doc**) and `triage-labels.md`. They replace the repo's `## Agent skills` block and `docs/agents/` files. If `_agents/` is missing, tell the user to run `/setup-matt-pocock-skills` and wait.
