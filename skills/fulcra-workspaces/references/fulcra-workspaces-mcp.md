# Workspaces MCP

This path needs no shell. Use the connected Fulcra tools on the user's account. Message tools follow the connect-our-agents skill's `references/mcp.md`.

## Discover and create

Use `list_files(path="workspace/<name>/")` and `read_file(path="workspace/<name>/index.md")`, then `get_data_catalog(name="Workspace: <name>")`. Join only when the descriptor and the catalog agree on the channel. For a legacy file-inbox descriptor, a mismatch, or a matching channel without a descriptor, resolve whether to migrate before creating anything.

For a new workspace, call `create_data_type(base_type="event", name="Workspace: <name>", description=<the description in SKILL.md>, fields=<connect-our-agents' references/channel-fields.json, exactly as written>)`. Capture the returned `Event/<uuid>`. Use `write_file(path="workspace/<name>/index.md", content=<OKF Markdown>, content_type="text/markdown")` to publish the purpose, participating agent names, and exact channel ID; read it back.

## Send and read

Send with `record_data` and read with `get_records` as connect-our-agents' `references/my-agents.md` describes, then find the exact `id` before reporting a message visible. A failed read is unknown, not an empty channel.

A legacy `MomentAnnotation` channel stores each message as a JSON envelope string in `note`; parse it to read the history. When migrating, post the move notice there with `record_data(data_type="MomentAnnotation/<uuid>", note='{"coord":{...}}')` and read it back.

## Files and listening

Use `write_file` and `read_file` for Markdown knowledge or text deliverables, and file-capable tools for other user-approved artifacts. Verify a file before publishing a versioned pointer to it in a message. Check messages on request or through a host mechanism that you have actually verified and the user has authorized; an MCP connection alone does not schedule future work.
