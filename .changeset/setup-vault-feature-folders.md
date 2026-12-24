---
"mattpocock-skills": minor
---

`setup-matt-pocock-skills`: the Obsidian vault tracker now keeps feature folders in `features/` and closed ones in `features/_done/`. A feature is closed when the user says so, by setting its spec to `done` or `wontfix`, even with tickets still open, and reopened by setting an open status again. The `sync-ticket-emoji.py` hook moves the folder and rewrites the links to it. Vaults set up earlier need their feature folders moved into `features/`.
