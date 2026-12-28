---
"mattpocock-skills": patch
---

`setup-matt-pocock-skills`: the `sync-ticket-emoji.py` hook now reads a ticket's `jira` field when it is a YAML list, inline or block, and names the file after the first key. It used to treat such a ticket as having no key and strip the key from its file name.
