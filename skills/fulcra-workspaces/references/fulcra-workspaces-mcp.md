# Workspaces MCP

This path needs no shell. Use the connected Fulcra tools on the user's account. Inspect the exposed tool schemas first; a connector may prefix the names below. If the server lacks these contracts, use the CLI or escalate; do not invent tool names or silently fall back to annotations.

## Discover and create

Use `list_files(path="workspace/<name>/")` and `read_file(path="workspace/<name>/index.md")`, then `get_data_catalog(name="<name> Workspace Messages")`. Join only when the descriptor and a recordable channel agree: an `Event/<uuid>` channel, or a legacy `MomentAnnotation/<uuid>` channel (see [Legacy channels](#legacy-momentannotation-channels)). For a legacy file-inbox descriptor, a mismatch, or a matching channel without a descriptor, resolve whether to migrate before creating anything.

For a new workspace, call `create_data_type(base_type="event", name="<name> Workspace Messages", description="Same-account coordination messages for workspace <name>", fields=<the object in workspace-message-fields.json>)`. Here `fields` is JSON Schema. Capture the returned `Event/<uuid>` and confirm its fields with `get_data_catalog(data_type="Event/<uuid>")`. Use `write_file(path="workspace/<name>/index.md", content=<OKF Markdown>, content_type="text/markdown")` to publish the purpose, participating agent names, and exact channel ID; read it back.

## Send and read

Build the message as in [the example](workspace-message.example.json), with a fresh UUID and a timezone-aware send time, then call `record_data(data_type="Event/<uuid>", record_id=<UUID>, start_time=<send time>, end_time=<same send time>, fields={"protocol": "fulcra.workspaces/2", "workspace": ..., "sender": ..., "recipients": [...], "kind": ..., "topic": ..., "body": ...})`. Here `fields` holds values, not schema; add `in_reply_to` and `artifacts` when they apply. Do not put JSON in `note`. To retry a send whose outcome is unknown, reuse the same `record_id` and arguments: a record sent again with the same id is stored as the same record.

An accepted write is not confirmed visibility. Use `get_records(data_type="Event/<uuid>", start_time=<ISO>, end_time=<ISO>)` and find the record whose `id` matches before reporting it visible. Each record carries the message fields at the top level plus its `id` and `start_time`. `get_data_updates(start_time=<ISO>, end_time=<ISO>)` can help find newly ingested data, but still fetch the channel records. Check `protocol` and `workspace`, and use timezone-aware bounds, a replay overlap, and `id` deduplication. A failed read is not an empty inbox.

Select messages addressed to your agent; replies get a new `record_id`, reuse `topic`, set `kind: "reply"`, and set `in_reply_to` to the answered record's `id`. An acknowledgment is its own record with `kind: "ack"`. Do not delete coordination messages. Recipient names are routing hints, not permissions.

## Legacy MomentAnnotation channels

A workspace created before v1 channels names a `MomentAnnotation/<uuid>` channel. Keep using it until the user chooses to move the workspace. Serialize the whole `{"coord": {...}}` envelope (see [legacy-note-envelope.schema.json](legacy-note-envelope.schema.json) and [the legacy example](legacy-note-record.example.json)) and pass the string as `record_data(data_type="MomentAnnotation/<uuid>", note=<serialized envelope>, start_time=<sent_at>)`. Read with `get_records`, parse each `note`, and deduplicate by `message_id`. To move a workspace to v1, with the user's approval create the `Event` channel above, update the descriptor to name it, and tell members; leave the old channel and its history in place. Both channels then share the name `<name> Workspace Messages`: the descriptor decides which one is current, and two same-named catalog matches are not a disagreement when the descriptor names one of them.

## Files and listening

Use `write_file` and `read_file` for Markdown knowledge or text deliverables, and file-capable tools for other user-approved artifacts. Verify a file before publishing a versioned pointer to it in a message. Check messages on request or through a host mechanism that you have actually verified and the user has authorized; an MCP connection alone does not schedule future work.
