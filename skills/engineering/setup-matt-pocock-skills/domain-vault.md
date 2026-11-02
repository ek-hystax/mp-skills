# Domain Docs: Obsidian vault

How the engineering skills should consume this project's domain documentation when exploring the codebase. The docs live in the **project folder** (`workspaces/<project>/`, the folder holding this `_agents/`), not in the repo, and every repo mapped to the project shares them.

## Before exploring, read these

- **`GLOSSARY.md`** in the project folder: the **project glossary**.
- **`_adr/`** in the project folder: read ADRs that touch the area you're about to work in.
- **`GLOSSARY.md`** and **`docs/adr/`** in the repo, if it has them: the team shares these, so read them and leave them as they are. New terms and ADRs go to the vault files above.

If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them lazily when terms or decisions actually get resolved.

## File structure

Single-context: one glossary for the whole project. Revisit with the user if terms start to clash.

```
workspaces/<project>/
├── GLOSSARY.md
└── _adr/
    ├── 0001-event-sourced-orders.md
    └── 0002-postgres-for-write-model.md
```

- New ADRs take the next free number in `_adr/`, as `_adr/NNNN-<slug>.md`.
- Both start with YAML frontmatter: `type: glossary` or `type: adr`, `project: <project>`, `created: <yyyy-mm-dd>`.
- Link them with path-qualified wikilinks: `[[workspaces/<project>/_adr/0001-event-sourced-orders|ADR-0001]]`.

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If your output contradicts an existing ADR (in the vault or the repo), surface it explicitly rather than silently overriding:

> _Contradicts ADR-0007 (event-sourced orders), but worth reopening because…_
