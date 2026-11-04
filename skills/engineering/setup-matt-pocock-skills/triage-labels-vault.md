# Triage Labels: Obsidian vault

The skills speak in terms of five canonical triage roles. In this project a role is a frontmatter `status` value on the note, not a label: applying a role means setting `status:` to the value below.

| Role in mattpocock/skills | `status` value    | Meaning                                  |
| ------------------------- | ----------------- | ---------------------------------------- |
| `needs-triage`            | `needs-triage`    | Maintainer needs to evaluate this issue  |
| `needs-info`              | `needs-info`      | Waiting on reporter for more information |
| `ready-for-agent`         | `ready-for-agent` | Fully specified, ready for an AFK agent  |
| `ready-for-human`         | `ready-for-human` | Requires human implementation            |
| `wontfix`                 | `wontfix`         | Will not be actioned                     |

The two category roles, `bug` and `enhancement`, go in the frontmatter `category` field instead: applying one means setting `category:` to the role name.

Outside triage, `status` also takes `claimed` and `resolved` (wayfinder tickets) and `done` (finished tickets). See the tracker doc.

Applying a role also swaps the status emoji at the start of the ticket's H1, per the tracker doc's **Status emoji** table (`needs-triage` 📥, `needs-info` ❓, `ready-for-agent` 🤖, `ready-for-human` 🙋, `wontfix` 🚫).
