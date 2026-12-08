# Reviewer mode

The user reviews a teammate's PR. Steps 2 to 4 run as written, with one addition to step 4. The steps below replace step 1 and steps 5 to 7. The result is a list of findings for the user to judge: nothing reaches the PR until the user picks what to post. The user fixes nothing, writes no PR description lines, and runs no second round.

## 1. Pin the target

- **PR**: `gh pr view <n> --json number,title,body,author,baseRefName,headRefOid,url`. Record `headRefOid` as the **reviewed SHA**.
- **Checkout**: a new worktree in the OS temp directory, detached at the PR head: `git fetch origin <baseRefName> pull/<n>/head`, then `git worktree add --detach <path> <headRefOid>`. Leave the user's own checkouts alone.
- **Diff**: `git diff origin/<baseRefName>...<headRefOid>`, what GitHub shows on the PR.
- **Existing threads**: every review comment and review body already on the PR, from people and bots alike (`gh api --paginate repos/<owner>/<repo>/pulls/<n>/comments` and `.../reviews`), kept for the merge in step 4. They stay out of the packet, so the reviewers read the code first-hand.
- **Workspace**: as step 1 of the skill describes.

Confirm the diff is non-empty before going on.

## 4. Merge against existing threads

Before spawning verifiers, set aside each finding an existing thread already raises, noting the thread's link. Verify only the rest.

## 5. Present the findings

Present the confirmed and unsure findings, most severe first, numbered. For each: what is wrong, `file:line`, the scenario, which reviewers raised it, the verdict, and a proposed severity for the comment (**blocker**, **should-fix**, **minor**). Where the PR description, the ticket or the author's replies already explain the choice the finding objects to, quote that explanation beside the finding: the user decides whether it answers the objection.

Pre-existing findings get proposed as non-blocking follow-ups.

After the list, name the refuted findings and the ones existing threads already cover, one line each.

End with the path of the review note, and stop. The user reads the list and decides which findings are relevant: the run is done here.

## 6. Post on request

Only when the user names findings to post, and how (as a comment or as a question), call the Skill tool with "publish-findings", handing it the PR, the reviewed SHA as the `commit_id`, and exactly those findings, keeping the numbers the user saw. That skill shows the comments before posting them, and the user approves there. Record in the review note which findings were posted, and the review's link.

## 7. Clean up

When the user is done with the PR, offer to remove the worktree from step 1.
