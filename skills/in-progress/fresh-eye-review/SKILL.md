---
name: fresh-eye-review
description: "Review a change with a panel of subagents on different models, each blind to this conversation, then merge their findings. Use when the user asks for a fresh-eye review, independent reviews, or a review by several named models."
---

A **panel** reviews the change: one reviewer per model, at least two models, each starting with a fresh context window and nothing from this conversation. Different models miss different things, and a finding two reviewers reach on their own outweighs either alone. The blindness is the point: you are anchored on the work, the panel is not.

## 1. Pin the target

- **Checkout**: the worktree the user names, else the current one.
- **Diff**: staged only (`git diff --cached`) when the user says staged; since a fixed point (`git diff <fixed-point>...HEAD`) when they name one; otherwise everything uncommitted (`git diff HEAD` plus untracked files).
- **Ticket and spec**: fetch the ticket from the issue tracker and note the spec it links. With neither, the panel judges the change on its own terms.

Confirm the diff is non-empty before spawning anyone.

## 2. Pick the panel

Default: Claude Opus 5.5 and GPT-6.1 Sol, both at high effort. The user's message overrides models, efforts, and panel size. Start each on the harness's tool for its model; if one is unavailable, say so and ask instead of substituting.

## 3. Spawn the panel in parallel

Every reviewer gets the same brief, and only this:

- The checkout path and the diff command.
- The ticket and spec paths.
- Read-only: modify, stage, stash, or commit nothing; revert any file a command writes incidentally (a lockfile field, a `packageManager` line).
- Look for, reading whatever surrounding code it takes:
  - **Correctness**: bugs and flawed flows, each with the inputs that trigger it.
  - **Spec**: requirements the ticket or spec asks for that are missing, partial, or wrong, and behaviour nobody asked for. Quote the line.
  - **Standards**: breaches of every file that documents how code is written here (`CLAUDE.md` and `AGENTS.md` at each level the diff touches, `CODING_STANDARDS.md`, `CONTRIBUTING.md`). Cite the file and rule. Skip what tooling already enforces.
  - Anything else worth pushing back on in review.

  Bugs the change did not introduce are out of scope.
- Report findings most severe first, each with file and line, what is wrong, a concrete failure scenario, the fix, and confidence.

## 4. Merge

Check each finding against the code, then present one list, most severe first. Per finding: what is wrong, which reviewers raised it, and your verdict (real, not real, or unsure) with a one-line reason. Agreement breaks ties in severity. End with each reviewer's finding count.

## 5. Fix

If the user already said to fix, fix the real findings in the same checkout and stage them. Otherwise stop at the report.
