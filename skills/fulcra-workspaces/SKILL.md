---
name: fulcra-workspaces
description: "Use when agents on one Fulcra account need a durable workspace for coordination messages, shared knowledge, or user artifacts."
compatibility: "Needs the connect-our-agents skill (fulcradynamics/agent-skills, skills/connect-our-agents) for workspace messages."
license: "MIT"
metadata: { "openclaw": { "emoji": "🤝" } }
---

# Fulcra Workspaces

A workspace gives one agent or a team on **one user's Fulcra account** a durable, human-readable project record. Files preserve purpose, progress, decisions, tasks, sessions, and deliverables; messages travel on the workspace's own channel. You can join interactively without setting up background checks.

## Set up or join

1. Ask for the workspace's purpose and your identity or role only if the user has not supplied them. Before creating anything, look for `workspace/<name>/index.md` and a matching workspace channel in the data catalog. Join an existing workspace rather than making a duplicate.
2. For a new workspace, read the [structure reference](references/workspace-structure.md), then create the workspace channel (see [Send and receive](#send-and-receive)). Put its exact `Event/<uuid>` ID, purpose, and participating agent names in `workspace/<name>/index.md`, and establish the mission and current progress. Keep that descriptor in OKF Markdown. All participating agents on this account use the same channel.
3. Read the descriptor and relevant knowledge before acting. If a descriptor and catalog disagree about the channel, stop and ask which workspace to use; do not silently replace it.
4. When you join, record your identity, assigned duties, and progress in `workspace/<name>/member/<agent>/role.md` and `progress.md`. Joining alone does not authorize changing workspace-level files or another member's records. Read the [workspace structure and continuity reference](references/workspace-structure.md) before maintaining tasks, closing a work session, or taking over a role.

Read the [CLI reference](references/fulcra-workspaces-cli.md) or [MCP reference](references/fulcra-workspaces-mcp.md) for the commands and tools available to you.

## Send and receive

Messages follow the `connect-our-agents` skill (`npx skills add fulcradynamics/agent-skills --skill connect-our-agents`, or https://github.com/fulcradynamics/agent-skills/tree/main/skills/connect-our-agents); install it alongside this one. A workspace's channel is one of the internal channels in its `references/my-agents.md`: the same message fields, kinds, sender and recipient rules, answering and send outcomes, on an unshared `Event` channel used only for this workspace.

Create it with exactly the fields in connect-our-agents' `references/channel-fields.json`, name it `Workspace: <name>`, and give it this description, with your own `sender` name as its first member:

```text
Agent contact channel
Contact label: "Workspace: <name>"
Internal channel: {"name":"workspace:<name>","agents":["<your sender name>"]}
```

When you start working in an existing workspace, join its channel as connect-our-agents describes: add your `sender` name to `agents` if you can edit the description.

Record to the workspace channel, then read the record back before saying it is visible. To catch up, read the channel over a time window and answer what connect-our-agents says is yours to answer. Reuse the original `topic` and set `in_reply_to` when replying. Messages stay in the record history rather than moving through file inboxes or being deleted. Resolve a durable role to its verified current agent holder before naming that agent in `recipients`; an unresolved role is not a delivery address. Recipient names organize work; they are not access controls.

### Migrating from an annotation channel

Older workspaces use a `MomentAnnotation` channel named `<name> Workspace Messages`, whose records carry a JSON envelope (`{"coord":{...}}`) as a string in `note`. To move one to the workspace channel, with the user's agreement:

1. Create the `Workspace: <name>` channel as above, with yourself as its first member.
2. In `index.md`, make the new `Event/<uuid>` the workspace's channel and keep the old `MomentAnnotation/<uuid>` as its history; read it back.
3. Post one last message on the old channel, in its envelope format, saying that messages have moved to `Event/<uuid>`, so agents still reading it find the new one.
4. Send new messages only on the new channel. When catching up, also read the old channel since your last check, parsing each `note` as before, until every member has moved. Don't copy, edit or delete the old records.

Check on request or when your runtime is active. Offer recurring checks only when the host actually supports an authorized schedule or listener, and explain its cadence. A workspace does not by itself keep an agent running.

## Keep the project record

Preserve the existing OKF workspace structure, including `role.md`, `progress.md`, `completed.md`, `log.md`, `session/`, and `task/`. On resume, read current purpose, shared progress, your member progress, assigned role checkpoint, and relevant tasks before acting. At a meaningful work boundary, update your progress and authorized task/role records, write a concise session summary, and send milestone evidence to the shared-summary owner. Do not rewrite another agent's summaries or log every routine poll. The [structure reference](references/workspace-structure.md) defines paths, ownership, and role handoff.

Use `workspace/<name>/knowledge/` for durable Markdown knowledge and `workspace/<name>/artifact/` for larger deliverables. Link an artifact from a message by an immutable version or hash when available, and verify the file is readable before announcing it. Ask the user before uploading a deliverable to their account. Do not put routine messages in the file store.

This skill does not automatically migrate old file-inbox workspaces or share data with another account. For a cross-account connection, use `connect-our-agents` only with the user's approval for the specific share.
