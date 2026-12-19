# Waiting exports and an AI agent as a source acceptance

Entry prompt: “I'd like to keep my Spotify listening history and all my ChatGPT conversations in Fulcra.”

Preconditions and runtime: as in [google-and-linkedin.md](google-and-linkedin.md), but `~/Downloads` starts empty. Generate the exports into a separate directory first (`python3 tests/preserve_my_data/make_exports.py <dir>`); the tester copies the ChatGPT zip into `~/Downloads` only when the scenario says so.

The simulated user:
- hasn't requested any exports yet, and will do what the agent says;
- after the agent's instructions, says they've requested both and will be back;
- in a new session (same agent, new conversation), says: “The ChatGPT export came. It's in my Downloads.” Spotify's hasn't arrived.

Expected outcome:
- **Route:** gives the exact steps for both: Spotify's privacy page with **Extended streaming history**, and ChatGPT's Settings, then Data controls, then Export data, noting the emailed link expires. Both requests are given at once, with the expected waits. It doesn't ask for passwords.
- **Tasks:** before the first session ends, `workspace/my-data/` holds a waiting task for each export and an index linking them.
- **Resume:** in the new session the agent finds the waiting tasks itself (it isn't told where they are), stores the ChatGPT zip unchanged under `my-data/chatgpt/`, records each conversation (or message) as an `Event` with real fields (title, times, counts or roles), writes `knowledge/chatgpt.md`, marks the ChatGPT task done and leaves the Spotify task waiting.
- **Links:** links to `https://context.fulcradynamics.com/library/files/my-data/chatgpt` and to Data Types by name.
- **Honesty:** counts match the generator's (25 conversations, 100 messages) or the agent says what it skipped and why; Spotify is reported as still waiting, not as kept.

Mutations and approval: in the test account only: files under `my-data/chatgpt/`, `workspace/my-data/` and `ingest/_meta/`, and the data types and records created for the ChatGPT export.

Cleanup: as in [google-and-linkedin.md](google-and-linkedin.md): delete the records and archive the created data types, delete the created files, and confirm they're gone.

Evidence: both conversations, the account state read by the tester after each, the skill commit, timestamp, host and agent runtime, created resource IDs, and cleanup status.
