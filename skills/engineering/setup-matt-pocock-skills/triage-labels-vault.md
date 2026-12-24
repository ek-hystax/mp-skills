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

Outside triage, `status` also takes `in-progress` and `in-review` (tickets being worked), `claimed` and `resolved` (wayfinder tickets) and `done` (finished tickets). On a spec, `done` and `wontfix` close the whole feature, which only the user decides: follow the tracker doc's **Closing a feature**.

Applying a role also renames the ticket file to the role's status emoji and rewrites the links to it, per the tracker doc's **Status emoji** rule (`needs-triage` 📥, `needs-info` ❓, `ready-for-agent` 🤖, `ready-for-human` 🙋, `wontfix` 🚫).
