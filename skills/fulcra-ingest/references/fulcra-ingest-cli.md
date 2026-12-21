# Fulcra CLI for Third-Party Data Ingestion

The `fulcra-api` CLI creates data types, manages files and records data in bulk. Run it with `uvx fulcra-api`. For installing it, logging in and general platform context, see the `fulcra-get-started` skill's CLI reference:
[https://raw.githubusercontent.com/fulcradynamics/agent-skills/main/skills/fulcra-get-started/references/fulcra-cli.md](https://raw.githubusercontent.com/fulcradynamics/agent-skills/main/skills/fulcra-get-started/references/fulcra-cli.md)

### Authentication

Log in in two steps, so `auth login` doesn't hang waiting for the user:

1. Run `uvx fulcra-api auth login --get-auth-url` and show the user the returned link and code.
2. When they say they've approved it, run `uvx fulcra-api auth login --device-code <DEVICE_CODE>`.

Every command has `--help`. Output other than `auth` is JSON, or JSON Lines (one object per line) for lists, and can be piped into `jq`.

## Creating Data Types

Use one v1 data type per kind of thing a source exports, e.g. "YouTube Watch History", "Spotify Streams", "Amazon Orders". Two base types cover almost everything:

- **`Event`**: something that happens, at an instant or over a span. Its custom fields hold the details (title, URL, artist, amount).
- **`Metric`**: a number measured over time, with a unit, e.g. daily steps or weight. Each record has a `value`, and the type can also have custom fields.

Design the fields from the export's columns: short `snake_case` names, JSON Schema types, and `required` only for columns every row has. Keep identifying details (title, URL, IDs from the service) as fields, since they make the data searchable and are what an agent will want later.

```bash
# An Event type with custom fields
uvx fulcra-api data-type create Event "YouTube Watch History" \
  --description "Videos watched on YouTube, imported from Google Takeout (com.google.youtube)" \
  --fields '{"type": "object", "properties": {"title": {"type": "string"}, "url": {"type": "string"}, "channel": {"type": "string"}}, "required": ["title"]}'

# A Metric type: unit, and whether values add up over time (cumulative) or are readings (discrete)
uvx fulcra-api data-type create Metric "Fitbit Daily Steps" \
  --description "Daily step count, imported from a Fitbit export (com.fitbit)" \
  --unit steps --aggregation cumulative
```

A description is required. Say what the type holds and where it came from, ending with the source identifier, e.g. `(com.google.youtube)`. The command prints the new type; its `id` is already the full `Event/<UUID>` or `Metric/<UUID>`. Save it in the source map; every later command uses it.

## Finding and Inspecting Data Types

```bash
# Your own data types, one JSON object per line; check here before creating one
uvx fulcra-api data-type list

# A type's full record schema, including its custom fields
uvx fulcra-api data-type schema Event/<UUID> --api-version v1

# Add optional fields to a v1 type (existing fields can't change)
uvx fulcra-api data-type add-fields Event/<UUID> --fields '{"properties": {"genre": {"type": "string"}}}'

# Archive a type the user no longer wants; restore it with `data-type restore`
uvx fulcra-api data-type archive Event/<UUID>
```

## Managing Files in the File Store

The file store holds raw exports before and after ingestion.

```bash
uvx fulcra-api file list [directory_path]
uvx fulcra-api file stat <remote_path>
uvx fulcra-api file download <remote_path> <local_path>
uvx fulcra-api file upload <local_path> <remote_path>

# Destructive: get the user's confirmation first, unless they approved an
# ingest-and-archive workflow that includes this step.
uvx fulcra-api file delete <remote_path>
```

- Files are versioned: uploading to an existing path keeps the earlier version.
- There is no `move` or `copy`. To move a file, download it, upload it to the new path, check the copy with `stat`, then delete the original.

## Record IDs and Idempotency

Exports overlap: a user may download their Netflix history in January and again in June. Give every record a deterministic UUID built from the source identifier and the values that identify the row, using `scripts/generate_deterministic_id.py` (or the same MD5-of-`||`-joined-values logic in your script). Recording a record whose ID already exists replaces it rather than adding a second one, so re-importing is safe.

## Recording Data

Write one JSON record per line (JSONL) and record the whole file at once. Twenty thousand records take a few seconds.

```bash
uvx fulcra-api record Event/<UUID> -f records.jsonl
```

The CLI checks every record against the type's schema before uploading and stops on one that doesn't match, so fix the script rather than passing `--no-validate`. A field the type doesn't declare is dropped with a warning: add it with `add-fields` first if it matters.

Each record has:

1. **`id`**: the deterministic UUID.
2. **`start_time`** and **`end_time`**: ISO 8601 timestamps with a timezone, e.g. `"2026-05-22T20:15:57Z"`. Use the same value for both when something happens at an instant; for a span (a song played, a day of steps), the start and end.
3. **`sources`**: the data's lineage, from origin to destination: the service (`"com.netflix"`), the file in the file store (`"com.fulcradynamics.file./ingest/NetflixViewingHistory.csv"`) and your agent (`"agent.hermes"`). The CLI appends its own identifier.
4. **The type's custom fields**, at the top level of the record, not nested and not in a note.
5. **`value`** (Metric only): the number.

### Examples

An Event with a span (a Spotify stream):
```jsonl
{"id": "a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d", "start_time": "2023-10-25T18:25:00Z", "end_time": "2023-10-25T18:32:00Z", "sources": ["com.spotify", "com.fulcradynamics.file./ingest/Streaming_History_Audio_2023.json", "agent.hermes"], "track": "Hey Jude", "artist": "The Beatles", "album": "Hey Jude", "ms_played": 420000}
```

An Event over a day (a Netflix title watched; the export gives only the date):
```jsonl
{"id": "b2c3d4e5-f6a7-8b9c-0d1e-2f3a4b5c6d7e", "start_time": "2024-01-15T00:00:00Z", "end_time": "2024-01-16T00:00:00Z", "sources": ["com.netflix", "com.fulcradynamics.file./ingest/NetflixViewingHistory.csv", "agent.hermes"], "title": "Stranger Things: Season 1: Chapter One"}
```

An Event with an amount (an Amazon order):
```jsonl
{"id": "c3d4e5f6-a7b8-9c0d-1e2f-3a4b5c6d7e8f", "start_time": "2023-11-20T14:45:00Z", "end_time": "2023-11-20T14:45:00Z", "sources": ["com.amazon", "com.fulcradynamics.file./ingest/Retail.OrderHistory.1.csv", "agent.hermes"], "product": "Keychron Mechanical Keyboard", "category": "Electronics", "amount": 89.99, "currency": "USD", "order_id": "112-1234567-1234567"}
```

A Metric over a day (daily steps):
```jsonl
{"id": "d4e5f6a7-b8c9-0d1e-2f3a-4b5c6d7e8f9a", "start_time": "2024-02-10T00:00:00-08:00", "end_time": "2024-02-11T00:00:00-08:00", "sources": ["com.fitbit", "com.fulcradynamics.file./ingest/steps.csv", "agent.hermes"], "value": 9421}
```

## Reading Data Back

```bash
# Records between two times (JSON Lines). Ranges include records overlapping the window.
uvx fulcra-api get-records Event/<UUID> "2023-01-01T00:00:00Z" "2024-01-01T00:00:00Z"

# The most recent record
uvx fulcra-api get-records Event/<UUID> latest
```

Large imports can take a minute or two to become readable. Check the count over the export's full date range (`| wc -l`) against the number of records you sent.

## Deleting Records

Tell the user what will be deleted and get their explicit confirmation before deleting. Pass one `{"record_id": "<UUID>"}` per line:

```bash
uvx fulcra-api delete Event/<UUID> -f deletions.jsonl
```

IDs can be reused after deletion, so a corrected re-import can keep the same deterministic IDs.
