---
name: fulcra-ingest-source-mapping
description: "Keeps a registry of third-party data sources, their Fulcra data types and archived files."
---

# Fulcra Ingest Source Mapping

Keep one registry file, `ingest/_meta/source_map.md`, so every agent reuses the same data types, builds record IDs the same way, and knows which files were already imported.

## The Source Map

One `## <source>` heading per data type, where `<source>` is the service's identifier plus what was exported when a service has several (`com.google.youtube`, `com.google.chrome`). Under each heading, list the properties below, then `### Archived Locations` and `### Notes` for anything the next agent should know (parsing quirks, data shapes).

```markdown
# Fulcra Ingest Source Map

## com.netflix
**Data Type ID**: `Event/12345678-abcd-4ef0-9876-9876543210ab`
**Data Type Name**: `Netflix Viewing History`
**Fields**: `title`, `profile`
**Deterministic ID Fields**: `["com.netflix", "Title", "Date"]`

### Archived Locations
- `ingest/_meta/archive/artifact/20260625-143000_NetflixViewingHistory.csv`

### Notes
- The CSV uses DD/MM/YYYY dates.
- Titles include the season and episode name.

## com.spotify
**Data Type ID**: `Event/abcdef12-3456-4890-abcd-ef1234567890`
**Data Type Name**: `Spotify Streams`
**Fields**: `track`, `artist`, `album`, `ms_played`
**Deterministic ID Fields**: `["com.spotify", "ts", "master_metadata_track_name"]`

### Archived Locations
- `ingest/_meta/archive/artifact/20260510-091500_Streaming_History_Audio_2025.json`
- `my-data/spotify/20261219_my_spotify_data.zip`

### Notes
- `ts` is the end of playback; start is `ts` minus `ms_played`.
```

Older entries may name an annotation (`**Annotation ID**`, `**Type**: MomentAnnotation`) from before this skill used v1 types. Keep them as they are: they record where that source's earlier imports went.

## Workflow

### 1. Download
Download `ingest/_meta/source_map.md`. If it doesn't exist yet, start one in memory with the `# Fulcra Ingest Source Map` header.

### 2. Look up the source

**If the source has a v1 entry:**
- Use its data type ID and deterministic ID fields exactly, so re-imports replace records instead of duplicating them.
- Check the new export still fits the type. New columns worth keeping: add them with `add-fields`. A clash (e.g. the type is an `Event` but the data is now a measurement): ask the user.

**If the source only has an annotation entry, or none:**
- Check the user's data types (`uvx fulcra-api data-type list`) for one made for this source, e.g. by hand. If there is one, use it.
- Otherwise create a v1 type as in the CLI reference. Leave the annotation and its records alone; mention them to the user, and re-import that history into the new type only if they ask.

### 3. Update and upload
After the records are verified and the file is archived:
- For a new source, add its section with every property above and an empty Notes section.
- Add the file's archived path under `### Archived Locations`.
- Add anything useful about the file format to `### Notes`.
- Download the latest version again before uploading, so you don't overwrite another agent's changes, then upload it with `uvx fulcra-api file upload ./source_map.md ingest/_meta/source_map.md`.

### 4. Correct and re-ingest
If the user wants ingested data corrected (a different structure, or the source data changed):
- Read the existing records for the data type with `get-records`.
- Tell the user clearly what will be deleted and get their explicit confirmation.
- Delete the records (see the CLI reference), re-ingest with the same deterministic ID logic, and update the source map as in step 3.
