# Fulcra Situational Awareness MCP Reference

Call `get_data_updates(start_time, end_time)` with timezone-aware timestamps. Inspect `data_types` and `file_changes`, then use `get_data_catalog` and its reported compatible tools to query changed data, or `read_file` for changed files.

Read `workspace/<name>/index.md` for its `Event/<uuid>` channel, then use `get_records` with timezone-aware bounds and follow `fulcra-workspaces` for addressing and replies.
