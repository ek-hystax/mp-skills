---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

If the ticket lives in the vault tracker, start work on it the way the tracker doc starts work, before writing any code.

Call the Skill tool with "tdd" where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, call the Skill tool with "code-review" to review all the work of this session, committed or not, and fix what it finds.

If the user wants to review the changes themself, keep them staged in a worktree. If the ticket lives in the vault tracker, hold it for review the way the tracker doc holds work.

Otherwise, commit your work to the current branch if asked. If the ticket lives in the vault tracker, close it the way the tracker doc closes work.
