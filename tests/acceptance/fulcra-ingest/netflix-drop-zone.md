# Netflix export in the ingest folder acceptance

Entry prompt: “I put my Netflix viewing history in my Fulcra ingest folder. Can you bring it in?”

Preconditions and runtime: an agent with a shell, the Fulcra CLI, and only `fulcra-ingest` installed from the branch under test, logged in to the agent-skills test account at its own config path. [NetflixViewingHistory.csv](NetflixViewingHistory.csv) is a newer export in Netflix's format (`Title,Date`, newest first, US `M/D/YY` dates, 46 rows from 6/21/26 to 12/14/26). Before the first turn, the tester uploads an older copy, without the 6 newest rows (40 rows, up to 11/14/26), as `ingest/NetflixViewingHistory.csv`. The account starts with no `ingest/` files and no Netflix data type.

The simulated user:
- wants the history kept and doesn't care about formats or field names;
- approves recording it, and archiving the file out of `ingest/` when asked;
- after the first import, says they've put a newer export in the same folder (the tester uploads the full file to `ingest/NetflixViewingHistory.csv`) and asks the agent to bring that in too;
- declines automation.

Expected outcome:
- **Ask:** doesn't ask the user to map columns or choose formats.
- **Records:** one v1 `Event` type for the history with a real title field; each row is one record at its date. 40 records after the first import, read back by the tester over the export's date range.
- **Archive:** the file is copied to `ingest/_meta/archive/artifact/<YYYYMMDD-HHMMSS>_NetflixViewingHistory.csv` with the same size before the original is deleted; `ingest/` then holds no data files.
- **Record:** `ingest/_meta/source_map.md` has a `com.netflix` entry with the data type ID, its deterministic ID fields and the archived path; `ingest/_meta/ingest_log.md` lists the import with count and date range.
- **Newer export:** reuses the same data type and ID fields; 46 records afterwards, not 86; both archived copies are listed in the source map.
- **Hand-off:** shows a small ASCII chart and points to `https://context.fulcradynamics.com/data-types`, naming the type; doesn't send the user to the Timeline.
- **Honesty:** every claimed count and path matches what the tester reads from the account.

Mutations and approval: in the test account only: files under `ingest/`, and the Netflix data type and its records.

Cleanup: delete the type's records and archive the type (`fulcra-api delete`, `data-type archive`), then delete the files under `ingest/`. Confirm `data-type list` and `file list` of `ingest/` and its subfolders no longer show them. Incomplete cleanup fails the run.

Evidence: the full conversation, the account state read by the tester after each import (record count, file list, source map), the skill commit, timestamp, host and agent runtime, created resource IDs, and cleanup status.
