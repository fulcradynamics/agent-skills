---
name: fulcra-ingest
description: "Turn third-party data exports (e.g. Spotify, Netflix, Google Takeout) in the Fulcra File Store into records of Fulcra v1 Event and Metric data types, idempotently."
homepage: "https://github.com/fulcradynamics/agent-skills"
license: "MIT"
user-invocable: true
metadata: { "openclaw": { "emoji": "📥" } }
---

# Fulcra Ingest

This skill turns third-party data exports in the user's Fulcra File Store into records of their own Fulcra data types. It profiles each export, creates or reuses a v1 `Event` or `Metric` data type for it, and records every row with a deterministic ID, so importing the same or a newer export never duplicates data.

## General Guidelines

- **Zero user friction:** Assume the user has put a raw ZIP, JSON or CSV export in their Fulcra `ingest/` folder, or that another skill points you at a file. Don't ask them to map schemas unless the format is unrecognizable.
- **v1 data types:** Create an `Event` type for things that happen (a video watched, a song played, a purchase, a message) and a `Metric` type for numbers measured over time (daily steps, weight, an account balance). Give each type real custom fields for the export's columns (title, URL, artist, amount, ...) rather than packing them into text. Imports made before this skill used v1 may be in annotation types (`MomentAnnotation`, `NumericAnnotation`, ...): leave those as they are, and use a v1 type for new imports. Re-import an older source into a v1 type only when the user asks.
- **Automation:** You can set up a cron job, a loop or a heartbeat (whatever suits the running agent) to check `ingest/` for new files or fetch data from APIs and other sources. Before automating, confirm with the user what will be collected, how often, where it's stored and how to stop it.
- **First run:** If the user is setting this skill up for the first time, help them ingest and verify one source end to end, so they see it working.
- **File filtering:** Ignore the `_meta/` subdirectory and any `.md` files in the `ingest/` root: they are this skill's own records.
- **Idempotency:** Never create a duplicate data type. Look the source up in `ingest/_meta/source_map.md`, then in the user's data types, before creating one.
- **Feedback and logging:** Keep a running log in `ingest/_meta/ingest_log.md` of what was ingested, with record counts and start and end dates. When finishing an interactive ingest, or when asked about recent ones, use the log to draw a fun, simple ASCII chart of the data (a timeline, or counts per source).

## Advanced Data Capabilities

Beyond a straight transfer, you can make the data more useful:

1. **Enhance data:** Fetch extra context before ingesting, e.g. look up genres, actors or release years for a Netflix history, and store them as fields.
2. **Computed data:** Create new data types derived from ingested data, e.g. a "Weekly Song Count" `Metric`, and record the computed values into them.
3. **Adjust existing data:**
   - **Add fields** to a v1 type when new data has columns the type lacks (`data-type add-fields`). Added fields are optional, and fields can't be removed, renamed, retyped or made required. Wait 5 minutes after adding fields before recording values for them.
   - **Any other change** (values, removing or renaming fields, retyping): delete the old records, create a new data type if needed, and re-ingest from the archived file. Get the user's explicit confirmation before deleting records.

## References

- **`references/fulcra-ingest-cli.md`**: The primary reference: commands for data types, files, batch recording, reading back and deleting, with record examples.
- **`references/fulcra-ingest-mcp.md`**: The MCP equivalents, for agents without the CLI.
- **`references/fulcra-ingest-source-mapping.md`**: How to keep `ingest/_meta/source_map.md`, the registry of sources, their data types and archived files.
- **`scripts/generate_deterministic_id.py`**: Returns the same UUID for the same arguments. Use it, or the same logic in your script, for every record ID.

## The Pipeline

0. **Fetch (if applicable)**
   - You can process files the user uploads, or extract data from APIs, local services and CLI tools on their behalf.
   - Get the user's explicit consent before fetching from any external API, local service or CLI tool. Confirm the source, destination, frequency and privacy implications.
   - Save what you fetch to a structured file (CSV or JSON), upload it with `uvx fulcra-api file upload <local_file> ingest/<filename>`, and continue below.

1. **Triage**
   - Run `uvx fulcra-api file list ingest/`, ignoring `_meta/` and `.md` files, and process any data files found.
   - If the user or another skill names a file elsewhere (e.g. `my-data/google/20261219_takeout.zip`), process that file where it is.
   - If the user says they uploaded a file and `ingest/` has none, look at the top of the file store (`/`): Context web uploads land there.

2. **Profile and ingest**
   - **Retrieve:** `uvx fulcra-api file download <remote_path> ./<filename>`.
   - **Resolve the data type:** Follow `references/fulcra-ingest-source-mapping.md`. For a new source, design fields from the export's columns and create the type as in `references/fulcra-ingest-cli.md`.
   - **Record:** Write and run a script that parses the file and writes one JSON record per line, then record the file in one command, as in `references/fulcra-ingest-cli.md`:
     - `id` from `scripts/generate_deterministic_id.py`, passing the source identifier first and then the values that identify the row, so IDs never collide across services.
     - `start_time` and `end_time` (the same timestamp for an instant), the type's custom fields at the top level, and `sources`.
   - **Verify:** Read the records back with `get-records` and check the count and a few values before telling the user they're saved.

3. **Clean up and archive**
   - `ingest/` is a drop zone: once a file there is recorded, move it to `ingest/_meta/archive/artifact/`, prefixing its name with a `YYYYMMDD-HHMMSS` timestamp. The CLI has no move, so upload a copy, check it exists with `uvx fulcra-api file stat <archive path>`, and only then delete the original. A missing copy would mean lost data. For example:
     - `uvx fulcra-api file upload ./NetflixViewingHistory.csv ingest/_meta/archive/artifact/20260625-143000_NetflixViewingHistory.csv`
   - Delete the original from `ingest/` on your own only if the user approved the full ingest-and-archive lifecycle when setting up the skill or automation; otherwise ask first.
   - A file outside `ingest/` is already where it's meant to be kept: leave it in place and record its path as the archived location.
   - Update `source_map.md` as the source mapping reference describes: download the latest version first so you don't overwrite concurrent changes, then upload it.
   - Append a summary to `ingest/_meta/ingest_log.md` (create it if missing): source, data type, start and end dates of the data, and records ingested.
   - **Hand off to the user:** Show a small ASCII chart of what you ingested. Point them to https://context.fulcradynamics.com/data-types, where the data type appears by name with when it was last recorded (v1 types don't appear on the Timeline yet). For large imports, mention that records can take a few minutes to all appear. Tell them that if they want a different structure or spot a mistake, you can correct the data and re-ingest it.
