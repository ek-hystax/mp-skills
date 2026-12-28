---
"mattpocock-skills": minor
---

`setup-matt-pocock-skills`: a vault ticket's file name now carries its Jira key between the number and the status emoji (`03 KF-1499 🤖 export-csv.md`), taken from its `jira` field. Tickets without a key keep the old name. The `sync-ticket-emoji.py` hook renames existing tickets and rewrites the links to them on its next run.
