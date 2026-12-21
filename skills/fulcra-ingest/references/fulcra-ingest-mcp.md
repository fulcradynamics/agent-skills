# Fulcra MCP for Third-Party Data Ingestion

Use these tools when you have the Fulcra MCP server but not the CLI. The connected server may prefix the names; check its tool list.

## Data types

- `get_data_catalog(category="user_defined")` lists the user's data types; check it (and the source map) before creating one. `get_data_catalog(data_type="Event/<UUID>")` shows one type's fields.
- `create_data_type(base_type="event" | "metric", name=..., description=..., fields=<JSON Schema>)` creates a v1 type, as described in the CLI reference. Metrics also take `unit` and `metric_kind`. Save the returned `Event/<UUID>` or `Metric/<UUID>` ID.
- `archive_data_type(data_type)` archives a type the user no longer wants.

## Records

- `record_data(data_type, record_id=<deterministic UUID>, start_time, end_time, fields={...})` records one record; Metrics also take `value`. Custom field values go in `fields`, not `note`. Re-sending the same `record_id` replaces the record, so retries are safe.
- Without a code tool to compute deterministic UUIDs, leave `record_id` out. Then, before recording a newer export, read the type's records over its date range with `get_records` and record only rows whose ID fields aren't there yet, and note in the source map that the IDs are server-generated.
- `get_records(data_type, start_time, end_time)` reads records back; `latest=true` returns the newest. Records can take a minute or so to appear: if a read right after recording returns fewer, read again (smaller date windows help) before reporting a count. Don't re-record the missing ones: without `record_id` that makes duplicates.
- `delete_records(data_type, record_ids=[...])` deletes records, after the user confirms.

MCP records one record per call. That suits a few hundred records. For a large export, run the import from a code sandbox or shell with the CLI if one is available; otherwise tell the user how many records there are, and offer to record a summary (e.g. a daily-count `Metric`) or a recent range now, with the full export kept as a file.

## Files

- `list_files`, `read_file`, `write_file`, `delete_file` and `restore_file` handle source maps, logs and other text.
- `write_file(encoding="base64")` takes files up to 5 MB. For a file on disk, `write_file(encoding="upload_link")` returns a link to send it to with `curl -T <file> <link>` (up to 30 MB).
- For an export on the user's computer, `open_file_manager` shows a panel where they can drop it in, in hosts that support it; otherwise they can upload it in Context web under Files (https://context.fulcradynamics.com/library).
- Keep the archive-before-delete safeguards from the pipeline.
