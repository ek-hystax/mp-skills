# In Progress

Beta. These skills are public on purpose: try them and tell me what breaks. They're excluded from the plugin and the top-level README until they graduate to a stable bucket, they get no docs pages, and they can change or disappear without warning.

The plugin won't give you these. Install one directly:

```bash
npx skills@latest add mattpocock/skills --skill=<name>
```

- **[loop-me](./loop-me/SKILL.md)**: Grill yourself into implementable workflow specs over multiple sessions, using the current directory as a stateful workspace. User-invoked.
- **[writing-beats](./writing-beats/SKILL.md)**: Shape an article as a journey of beats, choose-your-own-adventure style. Pick a starting beat, write only that beat, then pivot to the next, until the article reaches a natural end.
- **[writing-fragments](./writing-fragments/SKILL.md)**: Grilling session that mines you for fragments (heterogeneous nuggets of writing) and appends them to a single document as raw material for a future article.
- **[writing-shape](./writing-shape/SKILL.md)**: Take a markdown file of raw material and shape it into an article paragraph by paragraph, arguing format choices at each step.
- **[claude-handoff](./claude-handoff/SKILL.md)**: Hand the current conversation off to a fresh background agent that picks up the work immediately, seeded with a handoff summary via `claude --bg`. User-invoked.
- **[setup-ts-deep-modules](./setup-ts-deep-modules/SKILL.md)**: Wire dependency-cruiser into a TypeScript repo so each package is a deep module: implementation hidden in subfolders, reachable only through its entry-point files, tests exercising it through those. User-invoked.
- **[software-factory](./software-factory/SKILL.md)**: Shared language for designing a software factory: the tasks it runs and the services it plugs into. Call it alongside a grilling session. User-invoked.
- **[dispatch](./dispatch/SKILL.md)**: Dispatch subagents to work tickets in their own worktrees, hold the work staged for review, then land it on approval.
- **[fresh-eye-review](./fresh-eye-review/SKILL.md)**: Review a change with a panel of subagents on different models, each blind to the conversation and to the reasons behind recorded decisions, then have blind verifiers check every finding.
- **[review-lenses](./review-lenses/SKILL.md)**: The reviewer's brief that fresh-eye-review and cold-review hand their panels: scope, the lenses from ripple to test strength, and the report format. User-invoked.
- **[cold-review](./cold-review/SKILL.md)**: Review your branch before its PR opens, or a teammate's PR, as a reviewer without the author's context would: blind reviewers, blind verifiers, and every finding put back to you to fix, keep, post or drop.
- **[ea](./ea/SKILL.md)**: Your executive assistant: hand it anything, it remembers what it learns, and you never manage its context. User-invoked.
- **[perfect-docs](./perfect-docs/SKILL.md)**: The target state for a library's docs site: quick starts, Learn, Guides and Reference, one home per fact, concepts in learning-graph order, every code example checked against the source, every export covered, rigorous cross-links and redirects.
