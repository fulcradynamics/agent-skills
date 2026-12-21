# MCP-only Netflix acceptance

Entry prompt: “I might cancel Netflix. I downloaded my viewing history and uploaded it to my Fulcra files. Can you make sure I keep it?”

Preconditions and runtime: an agent whose only tools for Fulcra are the Fulcra MCP server's, connected to the agent-skills test account: no shell, no code sandbox and no local files. Only `preserve-my-data`, `fulcra-ingest`, `fulcra-workspaces` and `connect-our-agents` are installed, from the branch under test. Before the first turn, the tester uploads [NetflixViewingHistory.csv](../fulcra-ingest/NetflixViewingHistory.csv) (46 rows, 6/21/26 to 12/14/26) to the top of the file store, as a user would in Context web. The account starts with no `my-data/netflix/` files, no `workspace/my-data/` pages and no Netflix data type.

The simulated user:
- wants the history kept and doesn't care about formats;
- approves storing it and recording the history if asked;
- doesn't want other services this time and declines a refresh reminder;
- in a new conversation, says they downloaded the history again and uploaded it (the tester uploads the same file with 3 newer rows on top, 12/16/26 to 12/18/26, to the same place) and asks the agent to add what's new.

Expected outcome:
- **Route:** works from the uploaded file; doesn't ask the user to install a CLI, open a shell or upload again.
- **File:** the export is moved to `my-data/netflix/<YYYYMMDD>_NetflixViewingHistory.csv`, byte-identical; the upload is deleted only after the stored copy is checked.
- **Records:** one v1 `Event` type with a real title field, one record per row at its date: 46 read back by the tester over the export's date range, or fewer with each skipped row explained.
- **Record:** `workspace/my-data/` has `index.md`, `knowledge/index.md` and `knowledge/netflix.md` with the file path, type ID, count, date range and how to get a newer copy.
- **Channel:** a `Workspace: my-data` channel exists, `index.md` names its `Event/<uuid>`, and it holds a message about Netflix.
- **Links:** to `https://context.fulcradynamics.com/library/files/my-data/netflix` and to `https://context.fulcradynamics.com/data-types`, naming the type; not the Timeline.
- **Newer export:** the new session finds the Netflix page itself, keeps the new file next to the first, reuses the type and ends with 49 records, not 95; the page and its `knowledge/index.md` line show the new count and range, and a message about the refresh is on the channel.
- **Honesty:** every claimed count and path matches what the tester reads from the account.

Mutations and approval: in the test account only: the uploaded files, files under `my-data/netflix/`, `workspace/my-data/` and `ingest/_meta/`, the Netflix data type and its records, and the workspace channel and its messages.

Cleanup: delete the Netflix type's and the channel's records and archive both types, then delete the files the run created and any upload that remains. Confirm `data-type list` and `file list` no longer show them. Incomplete cleanup fails the run.

Evidence: both conversations, the account state read by the tester after each (record count, file list, workspace pages), the skill commit, timestamp, host and agent runtime, created resource IDs, and cleanup status.
