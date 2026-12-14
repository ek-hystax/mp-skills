---
name: cold-review
description: "Review a branch before its PR opens, or a teammate's PR, as a reviewer without the author's context would, with every finding checked by blind verifiers. Use only when the user asks for a cold review by name, of their own branch or of a teammate's PR."
argument-hint: "A teammate's PR, or for your own branch: base branch, ticket, or PR description draft (optional)"
---

A **cold read** sees a branch the way a teammate reviewing it sees it: the shared ticket, the PR description when one exists, and the code, nothing else. The author's notes, specs and recorded decisions make the author's own reviews agree with the author. A cold read has none of that. Its findings get checked by cold verifiers too, because the session running this skill holds the same context that made the decisions, so it never decides whether a finding is real.

**Mode**: when the user names a PR whose author is not them (compare `gh pr view <n> --json author` with `gh api user --jq .login`), this is **reviewer mode**: read [REVIEWING.md](REVIEWING.md) now, and follow it wherever it replaces a step below. Otherwise it is **author mode**, and the steps below apply as written.

## 1. Pin the target

- **Checkout**: the worktree the user names, else the current one.
- **Base**: the branch the PR will target. The user's message, else the repository's default branch.
- **Diff**: the whole change, so nothing needs committing first: everything the branch adds on top of the base, whether committed, staged, unstaged or untracked. That is `git diff $(git merge-base <base> HEAD)` plus the files from `git ls-files --others --exclude-standard`. The user's message can narrow it: committed and staged, leaving unstaged and untracked work out (`git diff --cached $(git merge-base <base> HEAD)`), or committed only (`git diff <base>...HEAD`).
- **Workspace**: the feature folder the user names, else the one the tracker doc locates from the ticket key the branch carries. With neither, the conversation is the only record of the review: tell the user so.

Confirm the diff is non-empty before going on.

## 2. Build the packet

The **packet** is everything a reviewer gets, so it holds only what a teammate can open:

- **Ticket**: the issue as filed in the tracker the team shares, as the reviewer would see it: title, description, acceptance criteria, and every comment on it, in order with author and date. Comments often carry requirements the description never caught up with. Leave out private notes, specs, and the author's personal tracker.
- **PR description**, when one exists: the draft the user gives, else the body of the PR if one is already open. Locally, before any PR, there is none, and the ticket and the code are the whole packet.
- **Checkout and diff command** from step 1.

Tell the user what the packet holds before spawning anyone.

## 3. Read cold

Spawn two reviewers in parallel, each starting with a fresh context window. Default models: Claude Opus 5.5 and GPT-6.1 Sol, both at high effort. The user's message overrides models, efforts and panel size. Start each on the harness's tool for its model. If one is unavailable, say so and ask instead of substituting.

Each reviewer's brief is the packet, this framing: "You are the teammate reviewing this change. You know the codebase. Of the author's reasoning you know only what the ticket says, plus the PR description when the packet has one.", and "read and follow `<absolute path>/review-lenses/SKILL.md`" (`review-lenses` is user-invoked, so the reviewer cannot load it as a skill). Nothing from this conversation goes into the brief.

The step is done when both reviewers have reported.

## 4. Verify cold

Merge the two reports: findings that describe the same defect become one, noting which reviewers raised it. Agreement between reviewers raises a finding's severity when it is borderline.

Then spawn one verifier per finding, in parallel, each with a fresh context window, on Claude Opus 5.5 at high effort. A verifier gets the checkout, the diff command, the finding as written, and this instruction: "Decide whether this finding holds against the code. Trace it through the code or reproduce it. Answer **confirmed** with the concrete scenario that triggers it, **refuted** with the code that rules it out, or **unsure** with what would settle it. Read-only: modify, stage, stash or commit nothing." Leave the packet out, so the verifier judges the code alone.

The step is done when every finding has a verdict. Write this round's **review note** now (see below), before triage, so the round outlives the conversation.

## 5. Triage with the user

Present the confirmed and unsure findings, most severe first. For each: what is wrong, the scenario, which reviewers raised it, the verdict, and one of these classes:

- **Defect**: the code is wrong. Proposed action: fix.
- **Decision challenge**: the finding pushes against something the author decided on purpose (in notes, a spec, an ADR, or this conversation). Quote the decision and its stated reason beside the objection. The user picks **revisit** (fix it) or **keep**. A kept decision earns a line in the PR description saying what was chosen and why, because the teammate will raise the same objection. Offer to add the objection, and the answer to it, to wherever the decision is recorded.
- **Undisclosed**: the behaviour may be fine but the ticket and the PR description never mention it. Proposed action: a line in the PR description, or a fix if the user did not mean it.
- **Follow-up**: real, but pre-existing or out of this ticket's scope. Proposed action: a separate ticket.

Your context is for classifying and quoting decisions. The verdict already settled whether a finding is real. A decision challenge goes to the user even when the reason for the decision still convinces you.

After the list, name the refuted findings in one line each with the verifier's reason, so the user can overrule.

Then wait for the user's call on each finding, and record each call in the review note.

## 6. Act and repeat

Do what the user decided: fix the defects in the checkout, collect the PR description lines, file or draft the follow-ups. Leave the fixes uncommitted unless the user says to commit. Record each outcome in the review note.

Then offer a second round: steps 2 to 5 again on the new state, with new reviewers who get no list of earlier findings, and a review note of its own. When merging, skip a finding that repeats one the user already decided, unless it brings a new scenario. Stop when a round has no confirmed finding above **minor**, or after the second round unless the user asks for another.

## 7. Hand off

Report:

- Rounds run, and each finding with its outcome (fixed, kept, disclosed, follow-up, refuted).
- The PR description lines collected in step 5, ready to paste, grouped under "Decisions a reviewer may question" and "Also in this change".
- Follow-up tickets filed or drafted.
- The path of each round's review note.

Save the PR description lines in the last round's note as well.

## Review note

With a workspace, each round gets one note at the tracker doc's **Reviews** location, with the slug `cold-review-<N>`, where `<N>` is the next free round number in that folder. Without one, skip the note.

Frontmatter: the fields the tracker doc gives every note, plus `feature`, `jira`, `branch`, `base`, `reviewed_sha` (HEAD at the read), `uncommitted` (true when the read included uncommitted work), `round` and `reviewers` (the models).

Body:

- **Packet**: the ticket's key and title, and the PR description the reviewers saw, verbatim, or "none".
- **Findings**: one heading per finding, most severe first, carrying what is wrong, file and line, the scenario, the reviewers who raised it, lens, severity, the verdict with the verifier's reason, and the class. Add the user's call and the outcome (fix commit or uncommitted fix, PR description line, follow-up link) as they happen.
- **Refuted**: one line each, with the verifier's reason.
- **Checked and fine**: each reviewer's per-lens lines.
- **PR description lines**: in the last round's note, the lines from step 7.
