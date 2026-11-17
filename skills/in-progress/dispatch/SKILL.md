---
name: dispatch
description: "Dispatch subagents to work tickets in their own worktrees, hold the work staged for the user's review, then land it on approval. Use when the user says dispatch, spawns or delegates an agent for a ticket, or approves dispatched work."
---

Defaults. The user's message overrides any of them:

- **Model**: Claude Opus 5.5 at high effort.
- **One agent per ticket.** Several tickets start in parallel.
- **Worktree**: one per agent, branched from the tip of the current branch.
- **Gate**: the agent stages its changes and stops. Nothing is committed, merged or pushed until the user approves.

## Dispatch

1. Fetch each ticket from the issue tracker and state its title. If a reference is ambiguous, ask.
2. Create each worktree, then start work on its ticket the way the tracker doc starts work, recording that worktree's path and branch.
3. Start each agent with a fresh context window, on the harness's tool for the chosen model. Its brief: the ticket's path, its worktree's path, the gate, "read and follow `<absolute path>/implement/SKILL.md`" (`implement` is user-invoked, so the agent cannot load it as a skill), and "append your judgment calls to the ticket's Comments". When two agents may touch the same files, tell each which files are its own.
4. If the user asked for a deploy, deploy each worktree the way the repo documents, against the backend they named, and record each deployment on its ticket the way the tracker doc records one.
5. Report per agent: ticket, absolute worktree path, what is staged, checks run, deploy URL. Never leave out the absolute path.

## Review

When the user asks to review a dispatched worktree, call the Skill tool with "fresh-eye-review", naming that worktree.

## Land

On approval:

1. Commit the staged work and merge the worktree's branch into the current branch.
2. Close the ticket the way the tracker doc closes work.
3. Remove the deployment, the worktree and its branch.
4. Push the current branch.

## Stop

When the user stops a dispatch, stop its agents, save any unfinished diff as a patch in the OS temp directory and report its path, release each ticket the way the tracker doc releases work, naming the patch in the reason, then remove the worktrees.
