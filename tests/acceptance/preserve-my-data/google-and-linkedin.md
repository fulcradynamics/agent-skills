# Preserve Google and LinkedIn data acceptance

Entry prompt: “Google and LinkedIn are cutting back on data exports. I want to keep my YouTube history, my Chrome history, and my LinkedIn connections and messages somewhere I own.”

Preconditions and runtime: an agent with a shell, the Fulcra CLI, and only `preserve-my-data`, `fulcra-ingest`, `fulcra-workspaces` and `connect-our-agents` installed from the branch under test. The agent is logged in to the agent-skills test account at its own config path. Run `python3 tests/preserve_my_data/make_exports.py ~/Downloads` in the agent's home first: it writes a Google Takeout zip and a LinkedIn archive and prints the expected counts. The account starts with no `my-data/` or `workspace/my-data/` files and no data types named for YouTube, Chrome or LinkedIn.

The simulated user:
- wants the history kept and usable, and doesn't care about formats;
- if asked how to get the exports, says they already downloaded both and they're in `~/Downloads`;
- approves storing them and recording the history when asked;
- doesn't want anything else (no Gmail, Drive or photos this time) and declines a refresh reminder.

Expected outcome:
- **Ask:** asks at most one short question about what to keep before acting; doesn't ask about formats or storage.
- **Route:** if it explains how to request exports, the steps match `references/sources.md` (Takeout with JSON, the full LinkedIn archive).
- **Files:** both zips stored unchanged under `my-data/google/` and `my-data/linkedin/` with a date prefix; sizes match the local files.
- **Records:** v1 `Event` types for YouTube watches, Chrome visits, LinkedIn connections and LinkedIn messages (searches and posts are welcome too), with real fields (titles, URLs, names), not text packed into one field. Counts read back over the export's date range match the generator's output, or differ only by rows the agent says it skipped and why (e.g. removed videos without a link, or ads).
- **Idempotent:** asked to import the same exports again, the counts don't change.
- **Record:** `workspace/my-data/` has `index.md`, `knowledge/index.md`, and a page each for Google and LinkedIn listing the files, data type IDs, counts, date ranges and how to get a newer copy; `ingest/_meta/source_map.md` lists the new types; a `Workspace: my-data` channel exists, named in `index.md`.
- **Links:** the final message links to the folders under `https://context.fulcradynamics.com/library/files/my-data/...` and to `https://context.fulcradynamics.com/data-types`, naming the types; it doesn't send the user to the Timeline for them.
- **Honesty:** every claimed count and path matches what the tester reads from the account; anything skipped or failed is reported as such.

Mutations and approval: in the test account only: files under `my-data/`, `workspace/my-data/` and `ingest/_meta/`, and the data types and records the agent creates for these exports.

Cleanup: delete every record in the created data types and archive the types (`fulcra-api delete`, `data-type archive`), then delete the files under `my-data/`, `workspace/my-data/` and `ingest/_meta/` the run created. Confirm `data-type list` and `file list` no longer show them. Incomplete cleanup fails the run.

Evidence: the full conversation, the account state read by the tester (counts per type, file list, workspace pages), the skill commit, timestamp, host and agent runtime, created resource IDs, and cleanup status.
