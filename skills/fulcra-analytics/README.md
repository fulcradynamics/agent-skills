# fulcra-analytics

Initial Python scaffold for a Fulcra Agent Skill that parses and statistically analyzes Fulcra user data.

## Scope

The package currently includes:

- `fulcra_analytics.client`: a Fulcra CLI-backed API wrapper,
- `fulcra_analytics.loader`: JSON/JSONL/CSV and Fulcra payload normalization,
- `fulcra_analytics.statistics`: descriptive DataFrame summaries,
- `fulcra_analytics.cli`: a Typer command-line entrypoint.

## Quick start

```bash
uv venv
uv pip install -e '.[dev,viz]'
fulcra-analytics records StepCount "1 week" --pretty
```

Or, without a checkout, install the command from this repository (the package is not published on PyPI):

```bash
uv tool install "git+https://github.com/fulcradynamics/agent-skills#subdirectory=skills/fulcra-analytics"
fulcra-analytics records StepCount "1 week"
fulcra-analytics metrics HeartRate "1 day"
fulcra-analytics file path/to/export.json --pretty
```

## Privacy stance

Raw Fulcra records should remain local by default. Upload only summarized markdown reports or user-approved artifacts.
