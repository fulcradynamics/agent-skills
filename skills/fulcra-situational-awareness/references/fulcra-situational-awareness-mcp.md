# Fulcra Situational Awareness MCP Reference

Call `get_data_updates(start_time, end_time)` with timezone-aware timestamps. Inspect `data_types` and `file_changes`, then use `get_data_catalog` and its reported compatible tools to query changed data, or `read_file` for changed files.

Read `workspace/<name>/index.md` for its channel ID (`Event/<uuid>`, or legacy `MomentAnnotation/<uuid>`), then use `get_records` with timezone-aware bounds. Event records carry the message fields at the top level; a legacy channel's records carry the message as JSON in `note`. Follow `fulcra-workspaces` for addressing, replies, and deduplication.
