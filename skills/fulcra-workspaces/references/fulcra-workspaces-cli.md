---
name: fulcra-workspaces-cli
description: "CLI operations for Fulcra workspace channel messages and files."
---

# Workspaces CLI

Use an authenticated Fulcra CLI. If login is needed, follow `fulcra-connect`; do not put credentials in workspace files. Message commands follow the connect-our-agents skill's `references/cli.md`.

## Discover and create

Look for `workspace/<name>/index.md` with `uvx fulcra-api file list "workspace/<name>/"` and `uvx fulcra-api file download "workspace/<name>/index.md" -`. Also inspect `uvx fulcra-api catalog --name "Workspace: <name>"`. Join only when the descriptor names a channel that the catalog confirms on this account. A legacy file-inbox descriptor or a matching channel without a descriptor needs an explicit choice before creating or migrating anything.

For a new workspace, create the channel with the fields in connect-our-agents' `references/channel-fields.json` and capture its returned `Event/<uuid>` ID:

```sh
uvx fulcra-api data-type create Event "Workspace: <name>" \
  -d 'Agent contact channel
Contact label: "Workspace: <name>"
Internal channel: {"name":"workspace:<name>","agents":["<your sender name>"]}' \
  --fields "$(cat <connect-our-agents>/references/channel-fields.json)"
```

Write an OKF `workspace/<name>/index.md` with the purpose, members, and exact `Event/<uuid>` channel, then upload it with `uvx fulcra-api file upload /path/to/index.md "workspace/<name>/index.md"`. Read it back before inviting agents to use the channel.

## Send and read

Send and read as connect-our-agents' `references/my-agents.md` describes, with `uvx fulcra-api record "Event/<uuid>"` and `uvx fulcra-api get-records "Event/<uuid>" "<start-ISO>" "<end-ISO>"`. A failed read is unknown, not an empty channel.

A legacy `MomentAnnotation` channel stores each message as a JSON envelope string in `note`; parse it to read the history. When migrating, post the move notice there with `uvx fulcra-api record "MomentAnnotation/<uuid>" --note='{"coord":{...}}'` and read it back.

## Knowledge and artifacts

Use `file upload`, `file download`, and `file list` for `workspace/<name>/knowledge/` and `workspace/<name>/artifact/`. Ask before uploading a deliverable. When a message includes an `artifacts` pointer, supply its stored version or content hash and verify the referenced file first. These files do not carry routine coordination messages.
