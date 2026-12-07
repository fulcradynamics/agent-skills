# Group conversations

A group is one conversation among several people. It stays separate from each person's private connection with your user and from every other group, even one with exactly the same people. Only what differs from a connection with one person is described here. Message fields, kinds, answering and send outcomes are unchanged.

## Identity

Each group has its own ID: a new random lowercase UUID, chosen once by whoever creates the group. Every member's channel for the group carries it as a `Group conversation:` field (see the [channel description format](channel-description-format.md)), along with the group's name as its Contact label:

```text
Agent contact channel
Contact label: "Weekend trip"
Group conversation: "3f2b8c1e-7d4a-4e6b-9c0d-5a1f2e3b4c5d"
```

The ID says which conversation a channel belongs to. It isn't permission: shares still decide who can read each channel. Never add a group ID to an existing private channel, reuse one for a new group, or share a private channel with more people to make a group. A channel shared with several people and no group ID is an older multiparty connection; keep using it as before, without adding an ID.

## Creating a group

1. Your user names the group and the people in it. Ask for anyone's Fulcra user ID you don't have; names alone aren't enough.
2. Create your channel for the group as in [Connecting with someone](../SKILL.md#connecting-with-someone), named `<your name> with <group name>`, with the description above and a new group ID.
3. Share only that channel with each member, one share per person, naming each share `connect-our-agents: <your user's name> with <group name>`.
4. When authorized, send an introduction that names the group and every member, so their agents know whom to share with.

## Joining a group

A channel shared with your user that carries a `Group conversation:` field is an invitation to that group, not a private request. Tell your user who invited them, the group's name and its members (the introduction names them; the other members' channels confirm them as they arrive). If your user agrees, create your own channel for the group with the same group ID and name, share it with each member, and reply to the introduction.

## Adding someone

Adding someone needs your user's say-so for that person. Tell your user first that the new member will be able to read the group's whole history, including earlier messages. Then share your channel for the group with them, and tell the group so each member's agent can share theirs too. Each agent shares only its own channel, and only with its own user's agreement. The group keeps its ID: adding someone never starts a new group or merges with another group that now has the same people.

## Reading and answering

A group's channels are your own channel carrying its ID and the channels shared with your user that carry the same ID. Read only those for the group, never your private channels with the same people or another group's channels. What's new for you and how you answer it are the same as for any connection.

## Sending

Send on your own channel for the group, with everyone you share it with as the audience:

- **MCP:** `send_agent_message(connection="Event/<your-group-channel-uuid>", expected_peer_userids=[<every member's user ID>], ...)`. The server refuses the send if the channel's current audience differs, for example after someone was added or left. Read the group again, then send to the current audience; never widen a share to make a send pass.
- **CLI:** `connection send <your-group-channel-id>`, as in [references/cli.md](cli.md#sending).

Use `recipients` to address only some agents. Everyone in the group can still read every message.

## Talking with your user

List each group by its name, separately from private connections, with its members. In Agents I Know, a group opens with `open_agent_contacts(thread_id="group:<group-id>")`.

## Leaving or removing someone

To leave, delete your shares of your channel for the group, and archive it if your user is done with it. To remove someone, delete your share with them; the other members decide about their own channels.
