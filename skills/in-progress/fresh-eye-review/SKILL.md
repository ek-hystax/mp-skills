---
name: fresh-eye-review
description: "Review a change with a panel of subagents on different models, each blind to this conversation, then have blind verifiers check their findings. Use when the user asks for a fresh-eye review, independent reviews, or a review by several named models."
---

A **panel** reviews the change: one reviewer per model, at least two models, each starting with a fresh context window and nothing from this conversation. Different models miss different things, and a finding two reviewers reach on their own outweighs either alone. The blindness is the point: you are anchored on the work, the panel is not. It reaches past the panel too: the panel gets the requirements without the reasons behind recorded decisions, and blind verifiers, not you, decide which findings are real.

## 1. Pin the target

- **Checkout**: the worktree the user names, else the current one.
- **Diff**: staged only (`git diff --cached`) when the user says staged; since a fixed point (`git diff <fixed-point>...HEAD`) when they name one; otherwise everything uncommitted (`git diff HEAD` plus untracked files).
- **Requirements**: fetch the ticket from the issue tracker and the spec it links, and keep only what the change must do: the ticket's What to build and Acceptance criteria, and the spec's Problem Statement, Solution, User Stories and Out of Scope. Hold back the ticket's Comments and the spec's Implementation Decisions, Testing Decisions and Further Notes: they carry the reasoning the panel must not inherit. With no ticket or spec, the panel judges the change on its own terms.

Confirm the diff is non-empty before spawning anyone.

## 2. Pick the panel

Default: Claude Opus 5.5 and GPT-6.1 Sol, both at high effort. The user's message overrides models, efforts, and panel size. Start each on the harness's tool for its model; if one is unavailable, say so and ask instead of substituting.

## 3. Spawn the panel in parallel

Every reviewer gets the same brief, and only this:

- The checkout path and the diff command.
- The requirements from step 1, as text.
- "Read and follow `<absolute path>/review-lenses/SKILL.md`" (`review-lenses` is user-invoked, so the reviewer cannot load it as a skill).

The step is done when every reviewer has reported.

## 4. Verify blind

Merge the reports: findings that describe the same defect become one, noting which reviewers raised it. Agreement between reviewers raises a finding's severity when it is borderline.

Then spawn one verifier per finding, in parallel, each with a fresh context window, on Claude Opus 5.5 at high effort. A verifier gets the checkout, the diff command, the finding as written, and this instruction: "Decide whether this finding holds against the code. Trace it through the code or reproduce it. Answer **confirmed** with the concrete scenario that triggers it, **refuted** with the code that rules it out, or **unsure** with what would settle it. Read-only: modify, stage, stash or commit nothing."

The step is done when every finding has a verdict.

## 5. Report

Present the confirmed and unsure findings, most severe first. For each: what is wrong, the scenario, which reviewers raised it, the verdict, and one of these classes:

- **Defect**: the code is wrong. Proposed action: fix.
- **Decision challenge**: the finding pushes against something decided on purpose (the held-back spec sections, the ticket's Comments, an ADR, or this conversation). Quote the decision and its stated reason beside the objection. The user picks **revisit** (fix it) or **keep**. Offer to record a kept decision's objection, and the answer to it, beside the decision.
- **Follow-up**: real, but pre-existing or out of this ticket's scope. Proposed action: a separate ticket.

Your context is for classifying and quoting decisions. The verdict already settled whether a finding is real. A decision challenge goes to the user even when the reason for the decision still convinces you.

After the list, name the refuted findings in one line each with the verifier's reason, so the user can overrule. End with each reviewer's finding count.

## 6. Fix

If the user already said to fix, fix the confirmed defects in the same checkout and stage them, and leave every decision challenge and follow-up for the user's call. Otherwise stop at the report.
