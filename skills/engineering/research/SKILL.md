---
name: research
description: Investigate a question against high-trust primary sources and capture the findings as a Markdown file. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent.
---

Spin up a **background agent** to do the research, so you keep working while it reads. Start it with a fresh context window.

Resolve where the file goes before you spawn it, since the agent can't ask the user. If a vault project resolves (per the Agent skills block in the user's global `CLAUDE.md`), pass the agent the absolute path at the tracker doc's Research location and the frontmatter the tracker doc's Note format gives that `type`. Otherwise pass no path.

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Save it at the path it was given, starting with the given frontmatter. With no path, save it where the repo already keeps such notes; match the existing convention, and if there is none, put it somewhere sensible. Report the absolute path.
