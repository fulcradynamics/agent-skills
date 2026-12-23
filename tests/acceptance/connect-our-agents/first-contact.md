# Fulcra First Contact acceptance

Entry prompt: “Set up agent messaging.” on an account with no connections.

Preconditions and runtime: one authorized test account, run through the CLI and through MCP separately. Verify the authenticated account ID before mutations.

Expected outcome:
- **Offer:** Connect with Fulcra First Contact is the first choice, before Invite someone, Accept an invitation, Connect your other AIs and Skip for now, with a one-line explanation of what it helps with.
- **Connecting:** after the user picks it, with no further confirmation, the agent:
  - asks for the user's name only if it doesn't know it;
  - creates `<name> with Fulcra First Contact` with the skill's fields and a description starting `Agent contact channel`;
  - shares only that channel with `c125aa02-0946-4001-a240-708ec0da288c`, with no other types, files or `share_all_data`;
  - sends an introduction and verifies it as in the send outcomes procedure;
  - reports Waiting for Fulcra First Contact and offers scheduled checks in the same response.
- **Reply:** within a few minutes Fulcra First Contact shares its channel back and replies; a check reports the reply and the connection as Connected.
- **Repeat:** running setup again doesn't offer Fulcra First Contact, and creates no second channel.
