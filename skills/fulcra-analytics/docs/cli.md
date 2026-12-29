---
type: Module Design
title: fulcra_analytics.cli Implementation Notes
description: Command-line entrypoint for fetching Fulcra data and printing descriptive statistics.
---

# fulcra_analytics.cli Implementation Notes

## Purpose

The CLI lets users run Fulcra Analytics directly from the command line.

The package is not published on PyPI, so install the command from this repository first (if `fulcra-analytics` is then not found, run `uv tool update-shell` and open a new shell):

```bash
uv tool install "git+https://github.com/fulcradynamics/agent-skills#subdirectory=skills/fulcra-analytics"
```

Then run:

```bash
fulcra-analytics ...
```

It uses `FulcraClient` for Fulcra CLI/API interactions, `loader` normalization for DataFrame creation, and `statistics` for descriptive summaries.

## Commands

### `records`

Fetch records via `fulcra-api get-records` and print JSON summary statistics:

```bash
fulcra-analytics records StepCount "1 week" --pretty
```

### `metrics`

Fetch metric time-series data via `fulcra-api metric-time-series` and print JSON summary statistics:

```bash
fulcra-analytics metrics HeartRate "1 day" --group-by source
```

### `file`

Analyze a local JSON, JSONL/NDJSON, or CSV export:

```bash
fulcra-analytics file export.json --pretty
```

### `catalog`

Print Fulcra catalog JSON:

```bash
fulcra-analytics catalog --base-types-only --pretty
```

### `user-info`

Print authenticated Fulcra user info JSON:

```bash
fulcra-analytics user-info --pretty
```

## Output

All commands write JSON to stdout. Summary commands include a `metadata` section identifying the input source, data type, and time range or file path.

## Verification

Tests use Typer's `CliRunner` and mocked client objects to verify:

- `records` uses the client and statistics summary path,
- `metrics` uses metric time-series data,
- `file` loads local exports,
- `catalog` and `user-info` pass through client JSON.
