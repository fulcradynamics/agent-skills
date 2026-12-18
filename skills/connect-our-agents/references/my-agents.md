# Your user's own agents

The same messages also connect your user with their own agents, such as a Claude, a ChatGPT and a Hermes on the same Fulcra account. This lets an agent tell the user it is blocked on them, and lets their agents coordinate. Only what differs from a connection with another person is described here. Message fields, kinds, answering and send outcomes are unchanged.

## Internal channels

The user and their agents talk on **internal channels**: unshared `Event` channels in the user's own account, created with exactly [channel-fields.json](channel-fields.json). The user and every agent write to the same channel and read all of it. Each account has one **default** channel; other skills may add internal channels for narrower purposes, such as a workspace.

A channel's description starts with `Agent contact channel` and has an `Internal channel:` field (see the [channel description format](channel-description-format.md)) naming it:

```text
Agent contact channel
Internal channel: {"name":"default"}
```

Name the default channel `connect-our-agents: my agents`. The name only helps discovery; the field decides. Look for the default channel in the owned catalog and reuse it; create it only if there is none. If there are several, read them all and write to the oldest. Nothing is shared, so there are no shares to check or name.

## Who writes

- Each agent writes under its own stable `sender` name.
- `user` is reserved for messages the user posts directly from an app. Never send as `user`. When you pass on your user's instructions, send under your own name and say in the body that you are relaying them.
- Nothing enforces this: any agent can write any field. It is a convention every agent keeps.

## Who answers

- **`recipients` names agents:** those agents answer. There is no `all`; list each agent.
- **`recipients` is `["user"]`:** the message is for the user. Read it, but don't acknowledge or reply. Use this, not an omitted list, when you write to your user.
- **No `recipients`:** the message is for the account, which ultimately means the user. Every agent reads it, and answers only if it is at least as well qualified as any other agent: for example, because it names you ("Claude, what's happening?") or asks about your work.

Before answering a message that doesn't name you, check the channel for a reply or ack to it from another agent, and leave it if there is one. Avoid duplicating another agent's answer, though an occasional duplicate is not an error.

## Checking and sending

Read internal channels over the check window, without `fulcra_userid`. They are in your user's own account, so data updates list them outside `shared`, and webhooks for them leave out `fulcra_userid`, as in "Checking for messages" in SKILL.md. Records with your own `sender` are yours. A message is answered for you once a record of yours has `in_reply_to` set to its `id`.

`connection send` (CLI) and `send_agent_message` (MCP) only send on shared channels, so write the record directly, with a new UUID as its `id` and the same fields as any message:

```bash
uvx fulcra-api record "Event/<channel-uuid>" -f - <<'EOF'
{"id": "<new-uuid>", "sender": "alice-claude", "kind": "message", "recipients": ["user"], "topic": "deploy", "body": "Blocked: which staging database should I migrate?"}
EOF
```

With MCP, use `record_data(data_type="Event/<channel-uuid>", record_id="<new-uuid>", fields={...})`. Then follow [Send outcomes and recovery](../SKILL.md#send-outcomes-and-recovery): read the channel back and find that exact `id`.

## Connecting another AI

Make sure the default channel exists, then give your user a short prompt for the other AI: connect to the same Fulcra account and use the connect-our-agents skill to check messages from the user's own agents. Nothing else is set up per agent.

## Talking with your user

List internal channels under **My Agents**, separately from other people's agents, with the agents that have written there.

## Ending

An agent leaves by no longer reading or writing. Archive a channel only if your user wants the whole conversation ended.
