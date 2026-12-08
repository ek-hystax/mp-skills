---
name: review-lenses
description: Review a change through a fixed set of lenses, from ripple to test strength, and report each finding with a concrete failure scenario.
disable-model-invocation: true
---

The reviewer's brief: what is in scope, the lenses to apply, and the report to return. Whoever hands you this names the change (a checkout and a diff command) and gives you the requirements it answers to: a ticket, its comments, a spec, a PR description, or some of these.

Read-only: modify, stage, stash or commit nothing. Revert any file a command writes incidentally (a lockfile field, a `packageManager` line).

## Requirements

Read the requirements as what the change must do, and a PR description as claims to check against the diff. A ticket's comments are part of its requirements: where a later comment changes what the description or an earlier comment asks for, the later one stands.

## Scope

The diff, and every piece of code its effects reach, unchanged lines included. A bug that existed before but that this change touches, relies on or makes easier to hit is in scope: report it marked **pre-existing**.

## Lenses

Apply every lens. For each one, either report findings or note in one line what you checked and found fine.

- **Correctness**: bugs and flawed flows in the changed code itself, each with the inputs that trigger it.
- **Ripple**: list every contract the diff changes: a function's behaviour or signature, a type, a state shape, a persisted or remembered value, a URL or query parameter, an API field, an event, a config or translation key. For each, find every other reader, writer and sibling path (the parallel tab, the other link to the same place, the copy in another package, the test that imports it from elsewhere) and check that each still agrees with the change. The lens is done when every changed contract has its list of other sites.
- **Outliers**: data and users outside the author's picture: empty, zero, one, negative, null, duplicate and maximum values; the current, partial period; an account or organization without the feature; a value on the wrong side of a threshold the UI colours as good.
- **Sequences**, for UI and stateful code: do then undo, switch and switch back, keyboard only, reload, the back button, a link opened with hand-edited or repeated parameters, two writers updating the same state.
- **Undisclosed**: every behaviour change in the diff that none of the requirements mention; every claim in a PR description the diff does not deliver; and every requirement the diff leaves out or delivers only in part. Quote the requirement.
- **Environment**: each version, platform and tool the change says it supports (README, version checks, engine fields, scripts) against what CI actually runs. Note what CI never exercises.
- **Test strength**: for each new or changed test, name the bug it should catch and check that its assertions would fail if that bug were present.
- **Leftovers**: when the change applies a pattern or a migration, the places it missed. Code, types, constants, comments and docs the change left dead or stale.
- **Cost**: work added to hot paths, memoisation that cannot hold, a heavy request that blocks a view that needs little of it.
- **Standards**: breaches of the files that document how code is written here (`CLAUDE.md` and `AGENTS.md` at each level the diff touches, `CONTRIBUTING.md`, coding-standard docs). Cite the file and rule. Skip what tooling already enforces.
- **Anything else** a careful reviewer would push back on.

## Report

Findings, most severe first. Each one carries:

- File and line.
- What is wrong, in one sentence.
- The failure scenario: concrete inputs or steps, and the wrong result they produce.
- The fix you suggest.
- Severity: **blocker**, **should-fix** or **minor**.
- The lens that found it, **pre-existing** when it applies, and your confidence.

Then one line per lens with what you checked and found fine.
