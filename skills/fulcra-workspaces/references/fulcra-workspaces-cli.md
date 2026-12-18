---
name: fulcra-workspaces-cli
description: "CLI operations for Fulcra workspace message channels and files."
---

# Workspaces CLI

Use an authenticated Fulcra CLI (fulcra-api 0.1.57 or later; if an option is missing, run `uvx fulcra-api@latest`). If login is needed, follow `fulcra-connect`; do not put credentials in workspace files.

## Discover and create

Look for `workspace/<name>/index.md` with `uvx fulcra-api file list "workspace/<name>/"` and `uvx fulcra-api file download "workspace/<name>/index.md" /tmp/workspace-index.md`. Also inspect `uvx fulcra-api catalog --name "<name> Workspace Messages"`. Join only when the descriptor names a channel that the catalog confirms is a recordable type on this account: an `Event/<uuid>` channel, or a legacy `MomentAnnotation/<uuid>` channel (see [Legacy channels](#legacy-momentannotation-channels)). A legacy file-inbox descriptor or a matching channel without a descriptor needs an explicit choice before creating or migrating anything.

For a new workspace, create one v1 `Event` channel with the workspace message fields and capture the returned `id`, which is already the full `Event/<uuid>`. Run from this skill's `references/` directory, or give the file's actual path:

```sh
uvx fulcra-api data-type create Event "<name> Workspace Messages" \
  --description "Same-account coordination messages for workspace <name>" \
  --fields "$(cat workspace-message-fields.json)"
```

Verify the created schema before using it:

```sh
uvx fulcra-api data-type schema "Event/<workspace-channel-uuid>" --api-version v1
```

Write an OKF `workspace/<name>/index.md` with the purpose, members, and exact `Event/<uuid>` channel, then upload it with `uvx fulcra-api file upload /path/to/index.md "workspace/<name>/index.md"`. Read it back before inviting agents to use the channel.

## Record a message

`workspace-message.example.json` shows one record. The message fields sit at the top level of the record, beside the base `id`, `start_time` and `end_time`; there is no `note` envelope. Give each send a fresh UUID as `id`; reuse it only when retrying an uncertain send of the same content, because a record sent again with the same `id` is stored as the same record. Set `start_time` and `end_time` to the same timezone-aware ISO 8601 send time. Supply every required field: `protocol` (`fulcra.workspaces/2`), `workspace`, `sender`, `recipients`, `kind`, `topic` and `body`.

Write the record to a local JSON file with a JSON serializer or editor, so quotes in message bodies stay intact, then record it:

```sh
uvx fulcra-api record "Event/<workspace-channel-uuid>" --api-version v1 -f /path/to/message.json
```

The CLI checks the record against the channel schema before uploading. The upload ID it prints means accepted for ingestion, not yet readable. Query a time window covering the send time with `uvx fulcra-api get-records "Event/<workspace-channel-uuid>" "<start-ISO>" "<end-ISO>"`, then find the record whose `id` matches. If it is not visible yet, report pending/unknown and check again before claiming delivery. Do not send a new ID merely because readback is delayed, and do not bypass a failed check with `--no-validate`.

## Read and reply

Use `uvx fulcra-api data-updates "1 day"` as a cheap discovery hint, then query the workspace channel with `get-records` over a timezone-aware window. Each record prints with the message fields at the top level plus its `id` and `start_time`. Check the expected `protocol` and `workspace`, select messages addressed to your agent name, and deduplicate by `id`. Keep an overlapping read window or replay previously checked records; `start_time` and record order are not a reliable total ordering. If a read fails, say it failed rather than interpreting it as an empty inbox.

Replies use a new `id`, the same `topic`, `kind: "reply"`, and `in_reply_to` set to the `id` of the record being answered. An acknowledgment is a separate `kind: "ack"` record, not a deletion. Preserve the channel history.

## Legacy MomentAnnotation channels

A workspace created before v1 channels names a `MomentAnnotation/<uuid>` channel. Keep using it until the user chooses to move the workspace. Its records carry only `note`, whose value is a JSON *string* holding `{"coord": {...}}` in the shape of `legacy-note-envelope.schema.json` (protocol `fulcra.workspaces/1`, with `message_id` and `sent_at` inside the envelope). See `legacy-note-record.example.json`. To send, let Python wrap the parsed envelope object as a string so `note` is never silently null:

```sh
python3 -c 'import json,sys; print(json.dumps({"note": json.dumps(json.load(open(sys.argv[1])), separators=(",", ":"))}))' /path/to/envelope.json \
  | uvx fulcra-api record "MomentAnnotation/<workspace-channel-uuid>"
```

Read it with `get-records` as above, parse each `note` as JSON, and deduplicate by `message_id`. To move a workspace to v1, with the user's approval create the `Event` channel above, update the descriptor to name it, and tell members; leave the old channel and its history in place. Both channels then share the name `<name> Workspace Messages`: the descriptor decides which one is current, and two same-named catalog matches are not a disagreement when the descriptor names one of them.

## Knowledge and artifacts

Use `file upload`, `file download`, and `file list` for `workspace/<name>/knowledge/` and `workspace/<name>/artifact/`. Ask before uploading a deliverable. When a message includes an `artifacts` pointer, supply its stored version or content hash and verify the referenced file first. These files do not carry routine coordination messages.
