---
name: preserve-my-data
description: "Use when a user wants to keep their data from other services (Google, LinkedIn, Spotify, their AI agents, ...) in their own Fulcra account. Asks what to keep, gets it in with the least work for the user, records what's kept, and links to it."
compatibility: "Uses the fulcra-ingest, fulcra-workspaces and connect-our-agents skills (fulcradynamics/agent-skills); install them alongside this one."
homepage: "https://github.com/fulcradynamics/agent-skills"
license: "MIT"
user-invocable: true
metadata: { "openclaw": { "emoji": "🗄️" } }
---

# Preserve My Data

Services change what they let people take with them: Google and LinkedIn, for example, are narrowing their data exports. Fulcra is a store the user owns, whichever agent or platform they use later. This skill gets the data the user cares about into it, and keeps a record that the user and any of their agents can read to find out what's kept, where, and how to get it again.

Do the work yourself. The user should only have to say what they want, sign in to a service to request an export when nothing else works, and hand you the file.

## 1. Ask what to keep

Ask once, briefly, which services and which data matter to them. Give a few examples so they know what's possible: Google (YouTube and search history, Chrome history, Gmail, Drive, Photos), LinkedIn (connections, messages, posts), Spotify, Netflix, Amazon, social networks, banks. Mention in a few words that what their AI agents hold can be kept too: ChatGPT or Claude conversations and memories, or another agent's notes and files.

If they aren't sure, suggest the services they use most and any that are narrowing exports. Don't ask about formats or storage: choosing those is your job.

## 2. Check what's already kept

If `workspace/my-data/` exists in the file store, read its `index.md`, `knowledge/index.md` and the pages for the sources the user named, so you refresh what's there rather than starting over. The layout is in [references/workspace.md](references/workspace.md).

## 3. Find the easiest route for each source

[references/sources.md](references/sources.md) has the route, wait and contents for common services and agents. For anything else, look up the service's current export or API. Choose, in this order:

1. **You can already reach the data:** an API, CLI or connector you have, files on this computer, or your own memory and files. Tell the user exactly what you'll fetch, get their go-ahead, then fetch it.
2. **The service offers an export:** give the user the shortest steps: the link, what to select, which format, and how long it takes. If they named several services, give every request at once, since exports take hours or days and can run in parallel.
3. **Nothing exports it:** say so plainly and offer what's possible, e.g. saving pages they choose.

When an export arrives, the user can put it in Context web under Files (https://context.fulcradynamics.com/library), drop it into the Fulcra file manager panel if their app shows one, or tell you where it is on their computer. Prefer whichever needs the fewest steps from them.

Record each export you're waiting for as a task (step 6), so you or another agent picks it up when the file arrives.

## 4. Keep the original

Store each export unchanged at `my-data/<source>/<YYYYMMDD>_<original file name>`, where `<source>` is a short lowercase name (`google`, `linkedin`, `chatgpt`) and the date is the day it was exported. Keep zips zipped: the original is the faithful copy, and files are versioned and encrypted. Check the stored size matches before going further (`file stat`). If the user uploaded it somewhere else, move it there (upload the copy, check it, then delete the original).

Uploading with the CLI handles any size. Over MCP, `write_file` takes up to 5 MB, or 30 MB through an upload link; the user can upload anything larger in Context web.

## 5. Make it usable

Go through what's in the export and decide, part by part:

- **Records:** timestamped history, one row per thing that happened (videos watched, searches, pages visited, songs played, orders, messages, posts, connections made), becomes records of a v1 `Event` data type, one type per kind of thing. Numbers measured over time become a `Metric`. Follow the `fulcra-ingest` skill, pointing it at the file in `my-data/`; it records the file where it is. In the source's entry in `ingest/_meta/source_map.md`, add a note to update `workspace/my-data/knowledge/<source>.md` and its line in `knowledge/index.md`, and to post on the workspace channel, after each import: a later import may follow only `fulcra-ingest`.
- **Files:** everything else (documents, photos, mail, contacts, profile details, settings) stays in the export. When a part is something an agent will want to read directly, such as a profile or chat transcripts, you can also save a readable Markdown or CSV copy next to the export.

Often a source is both: the file is the complete copy, and the records make its history searchable and usable by other tools.

## 6. Record what's kept

Keep the record in a `fulcra-workspaces` workspace named `my-data` (`workspace/my-data/`), following that skill and [references/workspace.md](references/workspace.md):

- One knowledge page per source: what's kept, the file paths, the data types with their IDs, date ranges and record counts, how to get a newer copy, and when it was last refreshed.
- One task per export you're waiting for or refresh that's due.
- The workspace channel, so the user's other agents can follow along: create it with the workspace and post when a source is added or refreshed.

Read each page back after writing it.

## 7. Show the user

Finish with a short summary per source and links they can open to see it's there:

- **Files:** the folder that holds them, `https://context.fulcradynamics.com/library/files/<folder path>`, URL-encoding each segment (spaces as `%20`), e.g. https://context.fulcradynamics.com/library/files/my-data/google. Name the files they'll find there.
- **Records:** https://context.fulcradynamics.com/data-types lists each data type by name with when it was last recorded. Name the types you created, with their record counts and date ranges. v1 data types don't appear on the Timeline yet.
- **The record of it all:** https://context.fulcradynamics.com/library/files/workspace/my-data/knowledge, where each source has a page.

Only link to what you've checked: a file with `file stat`, records with `get-records` over the export's date range.

## 8. Keep it current

An export is a snapshot. Note a sensible refresh interval on each knowledge page (e.g. quarterly for history, before a service's export changes take effect). If the user wants reminders and your runtime supports schedules, offer one and confirm its cadence first. Re-importing a newer export is safe: records keep their IDs, so overlapping history isn't duplicated.

## Privacy and safety

- Exports hold private data, including other people's messages and contact details. Keep them in the user's own account; never share them or send them anywhere else.
- Quote only what you need in chat. Summarize contents rather than pasting them.
- Never ask for a service password. The user signs in to services themselves.
- Never delete or change anything at the source service.
