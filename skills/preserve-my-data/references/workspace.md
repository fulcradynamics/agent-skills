# The my-data workspace

What's preserved is recorded in a `fulcra-workspaces` workspace named `my-data`. Follow that skill for the workspace itself (descriptor, members, sessions); this page covers what's specific to preserving data. Paths are relative to `workspace/my-data/`. Write OKF Markdown: YAML frontmatter with a `type`, and relative links.

The exports themselves live outside the workspace, at `my-data/<source>/`, so the user can browse them in Context web next to their other files.

| Path | Holds |
| --- | --- |
| `index.md` | Purpose ("<user>'s data preserved from other services"), members, and links to `knowledge/` and `task/` |
| `progress.md` | What's kept so far, what's waiting, and what's next |
| `knowledge/index.md` | One line per source: name, what's kept, last refreshed, link to its page |
| `knowledge/<source>.md` | Everything about one source (below) |
| `task/index.md` | Links to open and done tasks |
| `task/<source>-export.md` | One export being waited for, or a refresh that's due |
| `log.md` | Dated milestones: a source added or refreshed |

Create the workspace's channel when you create the workspace, as `fulcra-workspaces` describes, so the user's other agents can join it. Post a short message on it when a source is added or refreshed, or an export arrives, naming the source and linking its knowledge page.

## A source page

```markdown
---
type: DataSource
title: Google
source: com.google
last_refreshed: 2026-12-19
refresh: quarterly
---
# Google

Kept from a Google Takeout export of YouTube history, Chrome history and Gmail.

## Files
- `my-data/google/20261219_takeout-20261219T101500Z-001.zip`: the complete export (2.1 GB)

## Records
- **YouTube Watch History** (`Event/<UUID>`): 18,204 videos watched, 2015-03-02 to 2026-12-18. Fields: `title`, `url`, `channel`.
- **Chrome History** (`Event/<UUID>`): 40,117 page visits, 2025-06-01 to 2026-12-18. Fields: `title`, `url`, `transition`.

Gmail stays in the export as an `.mbox` file.

## Getting a newer copy
Takeout at https://takeout.google.com, YouTube and Chrome only, JSON format (see the sources reference). Re-import with `fulcra-ingest`: record IDs are stable, so overlapping history isn't duplicated.

## Notes
- Chrome history only goes back about 90 days per export, so refresh at least quarterly to keep a continuous record.
```

## A task

```markdown
---
type: Task
title: LinkedIn export
status: waiting
---
# LinkedIn export

Requested by the user on 2026-12-19 (full archive); LinkedIn says about 24 hours.

Next: when the file arrives, store it at `my-data/linkedin/`, record connections, messages and posts, write `knowledge/linkedin.md`, and mark this done.
```

Mark a task `done` with the date and a link to the source page, and keep it listed under done in `task/index.md`.
