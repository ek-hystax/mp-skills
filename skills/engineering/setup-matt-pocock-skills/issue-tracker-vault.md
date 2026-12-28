# Issue tracker: Obsidian vault

Specs, tickets and every other skill artifact for this project live as notes in the Obsidian vault, in the **project folder** `workspaces/<project>/` (the folder holding this `_agents/`). Nothing is written to the repo.

Jira stays the team's tracker, and the user updates it by hand. Skills never create or edit Jira issues, and read one (description and comments) only when a skill asks for the ticket as the team sees it. A note's `jira:` field only records a key the user gave or the current branch name carries (`feature/KF-1234_roi-tabs` carries `KF-1234`).

## Artifact locations

Skills cite these locations by name. Paths are relative to the project folder; create folders as needed.

| Location       | Path                                                                           | `type`                                                |
| -------------- | ------------------------------------------------------------------------------ | ----------------------------------------------------- |
| Feature folder | `features/<KEY>-<slug>/` when a Jira key is known (`features/KF-1499-roi-tabs/`), else `features/<slug>/` | (folder)                    |
| Closed feature | `features/_done/<feature>/` (see **Closing a feature**)                        | (folder)                                              |
| Spec           | `features/<feature>/spec.md`                                                            | `spec`                                                |
| Tickets        | `features/<feature>/issues/NN <KEY> <emoji> <slug>.md` (see **Status emoji**), numbered from `01`                            | `ticket`, `research`, `prototype`, `grilling`, `task` |
| Map            | `features/<feature>/map.md`                                                             | `map`                                                 |
| Research       | `_research/<slug>.md`                                                          | `research-note`                                       |
| Questionnaires | `_questionnaires/<slug>.md`                                                    | `questionnaire`                                       |
| Handoffs       | `_handoffs/<yyyy-mm-dd>-<slug>.md`                                             | `handoff`                                             |
| Reviews        | `features/<feature>/reviews/<yyyy-mm-dd>-<slug>.md`                                     | `review`                                              |
| Reports        | `_reports/architecture-review-<timestamp>.html`                                | (HTML, no frontmatter)                                |
| Out-of-scope   | `_out-of-scope/<slug>.md`                                                      | `out-of-scope`                                        |

`<feature>` is the feature folder's name; a `<slug>` is short kebab-case. A feature folder holds everything about one piece of work, whether that is a feature, a problem or a clean-up. Once it is closed, every `features/<feature>/` path here reads `features/_done/<feature>/`. The glossary and ADRs are in the domain doc.

**A Jira key arrives after the feature folder exists**: rename `features/<slug>/` to `features/<KEY>-<slug>/`, rewrite every wikilink containing `workspaces/<project>/features/<slug>/` anywhere in the workspaces root, set `jira: <KEY>` in the spec and its tickets, and set the spec's `feature:` to the new folder name. A rename done inside Obsidian rewrites the links itself.

## Note format

Every note starts with YAML frontmatter. Notes outside a feature folder carry `type` (from the table), `project: <project>` and `created: <yyyy-mm-dd>`. Specs and tickets carry the fields below; the upstream in-body `Status:` and `Blocked by:` lines live here instead, and the body keeps "What to build" and the acceptance criteria.

Spec:

```yaml
---
type: spec
project: <project>
feature: <feature>
status: ready-for-agent
jira: KF-1499 # empty when no key is known
closed: # date the feature was closed; empty while it is open
created: 2026-11-02
---
```

Ticket:

```yaml
---
type: ticket # or research, prototype, grilling, task
status: ready-for-agent
category: # bug or enhancement, set by triage; optional
parent: "[[workspaces/<project>/features/<feature>/spec|Spec]]" # omitted when there is no spec note
blocked_by: # [] when nothing blocks it
  - "[[workspaces/<project>/features/<feature>/issues/01 ✅ <slug>|01 <Ticket title>]]"
jira:
worktree: # absolute path of the checkout holding the work; set only while in-progress or in-review
branch: # that checkout's branch; same lifetime
preview: # URL of the work's local deployment, when one is up; same lifetime
created: 2026-11-02
---
```

**Links**: path-qualified wikilinks from the vault root, without `.md`, with an alias: `[[workspaces/<project>/features/<feature>/spec|Spec]]`. Every feature has a `spec.md`, so a bare `[[spec]]` is ambiguous.

**Status**: one of the five triage roles from `triage-labels.md` (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`), `in-progress` (someone is building it) or `in-review` (built, staged, waiting for the user's approval), `claimed` or `resolved` (wayfinder tickets), or `done` (finished). A finished ticket stays in place with `status: done`. On a spec, `done` and `wontfix` close the whole feature, so set them only through **Closing a feature**. A ticket is unblocked when every note in its `blocked_by` is `done` or `wontfix`.

**Status emoji**: a ticket's file name carries its Jira key and its status emoji between the number and the slug (`03 KF-1499 🤖 export-csv.md`), so the file list shows every ticket's key and status. The key is the ticket's `jira` field, the first one if it lists several; a ticket without a key leaves it out (`03 🤖 export-csv.md`). A status not in this table gets no emoji (`03 KF-1499 export-csv.md`). The H1 stays plain (`# 03: Export CSV`). Whenever you set or change a ticket's `status` or `jira`, in the same step:

1. Rename the file to the new key and emoji (`git mv` when the vault is a git repo).
2. Rewrite every wikilink to the old path in every note under the vault root: replace `<feature>/issues/<old name>` with `<feature>/issues/<new name>` inside `[[...]]`, keeping any `|alias` or `#heading`. Obsidian rewrites links only for renames made inside Obsidian, so a rename from outside must rewrite them itself.

Find a ticket by its number (`03 *.md`), never by its full file name, since the name changes with the status and the key.

| `status`          | Emoji |
| ----------------- | ----- |
| `needs-triage`    | 📥    |
| `needs-info`      | ❓    |
| `ready-for-agent` | 🤖    |
| `ready-for-human` | 🙋    |
| `in-progress`     | 🔨    |
| `in-review`       | 👀    |
| `claimed`         | 🚧    |
| `resolved`        | 💡    |
| `done`            | ✅    |
| `wontfix`         | 🚫    |
| empty (open wayfinder child) | ⚪ |

**Comments**: append to the bottom of the note under a `## Comments` heading (create it on the first comment), each comment starting with its date in bold: `**2026-11-02**: ...`.

## When a skill says "publish to the issue tracker"

Write a new note at the matching location (a spec to Spec, a ticket to Tickets at the next free `NN`) with the frontmatter above. Applying a triage label means setting `status` and, in the same step, the file name's emoji (`category` for a category role, which doesn't rename). Closing a ticket means appending the reason under `## Comments`, then setting `status: done` (or `wontfix`), emptying `worktree`, `branch` and `preview`, and renaming the file to ✅ (or 🚫) per **Status emoji**.

## Working a ticket

The ticket shows the user where its work is while that work is open. Wayfinder children use **Claim** instead.

- **Start work**: before writing any code, set `status: in-progress`, `worktree` to the absolute path of the checkout the work happens in (`git rev-parse --show-toplevel` there), and `branch` to its branch, then rename the file to 🔨 per **Status emoji**. A ticket already `in-progress` with this `worktree` is started: leave it.
- **Record a deployment**: when a local deployment of the work comes up, set `preview` to its URL.
- **Hold for review**: when the work is staged or committed but waits for the user's approval, set `status: in-review` and rename the file to 👀. `worktree`, `branch` and `preview` stay.
- **Release**: when the work is abandoned, append the reason under `## Comments`, set `status: ready-for-agent`, empty `worktree`, `branch` and `preview`, and rename the file to 🤖.

## Closing a feature

A feature's status is the `status` of its `spec.md`, or of its `map.md` when it has no spec. `done` (shipped or accepted) and `wontfix` (dropped, no longer valid) mean closed, and the folder lives in `features/_done/`. Any other status, or none, means open, and the folder lives in `features/`. Status and folder always change together.

**Only the user closes a feature.** When its last open ticket closes, suggest closing the feature and leave it open until they say so. The same holds when the work was the spec itself, with no tickets.

When the user says to close one:

1. List its open tickets (any status but `done`, `wontfix` or `resolved`), marking those that block a ticket in another feature. Ask once which of them to move to another feature; the rest keep their status. If any is `in-progress` or `in-review`, name its `worktree` and close only on a clear yes.
2. Move each ticket they picked to the other feature's `issues/` at its next free `NN`, point its `parent` at that feature's spec, and rewrite the links to it.
3. When the feature has neither `spec.md` nor `map.md`, create a `spec.md` with the Spec frontmatter, the feature's title and one line on what it was.
4. In the note that holds the status, append the reason under `## Comments`, naming the tickets left open, and set `closed` to today's date.
5. Last, set `status` to `done` or `wontfix`, then move the folder to `features/_done/` and rewrite every link that goes through its old path. The `sync-ticket-emoji.py` hook, where installed, does the move and the links as soon as the status is saved, so look for the folder in `features/_done/` first.

**Reopen**: when the user asks for it, append the reason under `## Comments`, empty `closed`, and set `status` back to an open one; the folder moves back to `features/` the same way. Before adding a ticket to a closed feature, ask whether to reopen it or start a new feature.

## When a skill says "fetch the relevant ticket"

Read the note at the path or wikilink the user passes. Given a Jira key or a slug, find the feature folder whose name starts with the key or ends with the slug, in `features/` first, then in `features/_done/`; given a ticket number, read `features/<feature>/issues/NN *.md` (older tickets: `NN-*.md`). Ask when more than one note matches.

## When a skill queries open tickets

Scan the Tickets notes in `features/` by frontmatter `status`, skipping `features/_done/`: a closed feature's tickets are never open work, whatever their status. Skip wayfinder children (notes whose `parent` links a `map`): an empty `status` means "open" for them, not "never triaged", so they never belong in a triage bucket. `in-progress` and `in-review` tickets are taken: they belong in no triage bucket and no skill picks them up as new work.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a note with one **child** note per ticket, both in the effort's feature folder.

- **Map**: `features/<feature>/map.md` with frontmatter `type: map`, `project`, `created`, holding the Notes / Decisions-so-far / Fog body.
- **Child ticket**: `features/<feature>/issues/NN ⚪ <slug>.md` at the next free `NN`, with the question in the body. Frontmatter: `type` (`research`/`prototype`/`grilling`/`task`), `status` left empty while open, `parent: "[[workspaces/<project>/features/<feature>/map|Map]]"`, `blocked_by`, `created`. Children never take a triage status other than `wontfix`.
- **Blocking**: the `blocked_by` wikilinks. A ticket is unblocked when every note it lists has `status: resolved` or `wontfix`.
- **Frontier**: scan `features/<feature>/issues/` for notes with an empty `status` that are unblocked; first by number wins.
- **Claim**: set `status: claimed`, rename the file to 🚧 per **Status emoji**, and save before any work.
- **Resolve**: append the answer under an `## Answer` heading, set `status: resolved` and rename the file to 💡 per **Status emoji**, then append a context pointer (gist + path-qualified wikilink aliased with the ticket's title) to the map's Decisions-so-far.
- **Rule out of scope**: append the reason under `## Comments`, then set `status: wontfix` and rename the file to 🚫 per **Status emoji**.
- **Research findings**: saved as a note at the Research location, linked from the ticket's answer, in place of a pushed `research/<name>` branch.
