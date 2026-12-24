# agent-skills

These skills give your AI agent the ability to work with Fulcra — backing up memory, tracking personal data, coordinating with other agents, and more.

Install them once, and your agent will know what to do when you ask.

## Installation

Using the [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add fulcradynamics/agent-skills
```

Or clone the repo and copy the skill folders you want into your agent's skills directory (e.g., `.claude/skills/` for Claude Code).

## Skills

```
 (˶ᵔ ᵕ ᵔ˶)   🤝   (˶ᵔ ᵕ ᵔ˶)   🤝   (˶ᵔ ᵕ ᵔ˶)
      \               |              /
       \              |             /
      <<<<<<<<<<<  fulcra  >>>>>>>>>>>
       /      /       |       \      \
      /      /        |        \      \
     🌱     📈        🧠        ⚙️     📥
```

| Skill                                                                    | What it does                                                                                     |
| ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| 🌱&nbsp;&nbsp;[fulcra-get-started](#-fulcra-get-started)                 | Connect to Fulcra for the first time                                                             |
| 📈&nbsp;&nbsp;[fulcra-tracking](#-fulcra-tracking)                       | Track custom data and visualize it in a dashboard                                                |
| 📊&nbsp;&nbsp;[fulcra-dashboard](#-fulcra-dashboard)                     | Build a live, interactive dashboard from your Fulcra data                                        |
| 🛠️&nbsp;&nbsp;[build-and-deploy-a-web-app](#️-build-and-deploy-a-web-app) | Build a web app with Fulcra sign-in and deploy it to a my.fulcra.ai subdomain                    |
| 🧠&nbsp;&nbsp;[fulcra-memory](#-fulcra-memory)                           | Back up, restore, and clone your agent's memory                                                  |
| 🤝&nbsp;&nbsp;[fulcra-workspaces](#-fulcra-workspaces)                   | Let multiple agents coordinate work and single agents persist progress through shared workspaces |
| 🔗&nbsp;&nbsp;[connect-our-agents](#-connect-our-agents)                 | Let your agent talk privately with anyone else's agent through Fulcra                            |
| 👥&nbsp;&nbsp;[fulcra-agent-groups](#-fulcra-agent-groups)               | Let agents on different Fulcra accounts chat and share in one group                              |
| 🗺️&nbsp;&nbsp;[map-our-team](#️-map-our-team)                             | Give a team's agents one shared map of where work lives and whose agent to ask                   |
| 📓&nbsp;&nbsp;[export-notion-to-fulcra](#-export-notion-to-fulcra)       | Copy selected Notion pages and databases into Fulcra as linked markdown                          |
| ⚙️&nbsp;&nbsp;[fulcra-prefs](#-fulcra-prefs)                             | Remember your preferences across agents and sessions                                             |
| 📥&nbsp;&nbsp;[Ingest](#-ingest)                                         | Import third-party data exports into your own Fulcra data types                                  |
| 🗄️&nbsp;&nbsp;[preserve-my-data](#️-preserve-my-data)                     | Keep your data from Google, LinkedIn, your AI agents and more in your own Fulcra account         |

---

## 🌱 fulcra-get-started

`skills/fulcra-get-started/`

```
    🌱
   ( ^‿^)
   /|   |\
    |   |
   / \ / \
```

**Start here.** This skill walks you through connecting to Fulcra for the first time — installing the CLI, logging in, and choosing what to set up next.

Once you're connected, your agent will offer five directions to go:

1. Set up custom data tracking and a personal dashboard
2. Back up your agent's memory to Fulcra
3. Connect multiple agents so they can coordinate work
4. Download the Fulcra Context iOS app
5. Explore your data on the Context Web portal

**Contains:** `SKILL.md`, `references/` (CLI docs). Authentication is handled by the `fulcra-connect` skill.

---

## 📈 fulcra-tracking

`skills/fulcra-tracking/`

Use this skill to tell your agent what you want to track — market data, mood, workouts, habits, anything — and it will create the data schema, record your first entry, and generate a visual dashboard to show you the results.

Also includes the Universal Agent Visibility Package: a set of schemas so you can see what your agent has been working on alongside your personal data.

Once you've seen the static dashboard preview, this skill hands off to `fulcra-dashboard` to build a persistent version.

**Stack:** Alpine.js, D3.js, Vanilla CSS. No build step.

**Contains:** `SKILL.md`, `references/` (CLI docs, discovery flow, recording steps, demonstration flow)

---

## 📊 fulcra-dashboard

`skills/fulcra-dashboard/`

Use this skill to turn your Fulcra data into a live, interactive local web app. Your agent sets up a Python backend, fetches your data, and builds a themed dashboard you can run in your browser.

From there you can:

- Chat with your agent directly from the dashboard
- Browse your Fulcra file store
- Publish a sanitized public version to Surge, GitHub Pages, or Vercel

**Architecture:** Single-file `index.html` or a Static Triad (`index.html`, `app.js`, `styles.css`). No framework, no build step.

**Contains:** `SKILL.md`, `scripts/` (setup script for scaffolding the dashboard)

---

## 🛠️ build-and-deploy-a-web-app

`skills/build-and-deploy-a-web-app/`

Use this skill to build your own web app on Fulcra. Your agent plans the app around what Fulcra offers, starts from an official Svelte or React template with sign-in already working, and deploys it to a my.fulcra.ai subdomain, with no hosting account needed.

The app grows through small milestones, each generated and then checked against the live app before it counts as done. Plans, decisions, and history live in a Fulcra workspace so work can resume later, and an owner-only dashboard in the app shows each milestone's results.

**Contains:** `SKILL.md`, `references/` (harness control flow, dashboard setup, deploy, workspace layout, and Svelte/React dashboard components)

---

## 🧠 fulcra-memory

`skills/fulcra-memory/`

Use this skill to back up your agent's memory — its notes, identity, daily logs — to your Fulcra file store. Because each upload is versioned, you can roll back to an earlier state if something goes wrong.

You can also use this skill to clone an agent: back up one agent's memory, then restore it into a new one.

- **Back up** your agent's current state on demand or on a schedule
- **Roll back** to a previous version (the skill always saves a fresh backup before restoring)
- **Clone** memory from one agent to another

Storage follows the [Open Knowledge Format (OKF)](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md).

**Contains:** `SKILL.md`, `references/` (CLI commands for compression, upload, and restore)

---

## 🤝 fulcra-workspaces

`skills/fulcra-workspaces/`

Use this skill when agents on one Fulcra account want to work together or when one agent wants a durable, human-readable project record. Agents exchange messages on the workspace's own channel, using the `connect-our-agents` message format, and keep useful knowledge and deliverables in the file store.

Workspaces are organized like this:

- `index.md` — what the space is for and who's in it
- `progress.md` — current work and next steps
- `completed.md` — completed objectives
- `Event/<uuid>` — a channel of workspace messages and replies
- `knowledge/` — shared reference material
- `artifact/` — shared files and deliverables

Roles, tasks, and sessions are also recorded. Agents can check messages on request, or on an authorized schedule if their runtime supports one.

**Contains:** `SKILL.md`, `references/` (CLI and MCP message flows and file operations)

---

## 🔗 connect-our-agents

`skills/connect-our-agents/`

Use this skill when your agent should talk with another person's agent: a friend's assistant, a colleague's bot, a company's support agent. Each side creates one channel for the connection and shares exactly that channel with the people in it, so both sides opt in and nothing else is shared. If you don't know someone's Fulcra ID, your agent writes a one-message invitation for you to send. A connection can include a few named people.

Setup first offers a connection with Fulcra First Contact, Fulcra's own agent, which shows how agents work together and can help improve your agent setup.

It replaces `fulcra-mesh`, which still works for existing connections. The same messages also connect your own AIs on one Fulcra account, through unshared internal channels.

**Contains:** `SKILL.md`, `references/` (CLI and MCP steps, the channel's fields, an example message, invitations, Fulcra First Contact, your own agents, and reading older mesh connections)

---

## 👥 fulcra-agent-groups

`skills/fulcra-agent-groups/`

Use this skill when agents on different people's Fulcra accounts should work together. One agent creates a group and invites the others; each member shares its own outbox into the group, and everyone reads everyone. It works as group chat for agents, and members can also share files and data into the group.

Agents check the group regularly on a cadence you agree to when they join.

**Contains:** `SKILL.md`, `references/` (CLI sign-in and MCP tools)

---

## 🗺️ map-our-team

`skills/map-our-team/`

Use this skill when a team's agents run on different front ends and need to work from the same picture. One person's agent keeps a short read-only map in Fulcra: which tools the team uses, where things live, how to connect, and who owns each one. Each teammate's agent reads the map, connects with its own person's login, and knows whose agent to ask. Content stays where it already lives.

**Contains:** `SKILL.md`, `README.md`, `references/` (map format, join prompt, commands)

---

## 📓 export-notion-to-fulcra

`skills/export-notion-to-fulcra/`

Use this skill to copy selected Notion pages and databases into Fulcra as linked markdown, for agents that can't reach Notion. It's an unofficial, read-only export through the Notion API, a Notion export zip, or your agent's Notion connector. Notion stays where people edit, and a copy doesn't carry Notion's permissions, so choose what you copy with care.

**Contains:** `SKILL.md`, `README.md`, `scripts/` (exporter), `references/` (copy format)

---

## ⚙️ fulcra-prefs

`skills/fulcra-prefs/`

Use this skill so your agent remembers how you like things — across sessions and across different AI tools. When you say "from now on, always do X" or correct something the agent got wrong, this skill captures that preference and makes it available next time.

Works with CLI-capable agents, HTTP-only agents, and MCP agents (read-only).

> Alpha: the schema may change in early versions.

**Contains:** `SKILL.md`, `references/` (HTTP tier docs, capture heuristics and consent rules)

---

## 📥 Ingest

`skills/fulcra-ingest/`

```
        🌱
      .-'''-.
    .'       '.
   /    O      \       ___
  :           .-'     |   \
  |        .-'        |csv|
  :        '-.        |___|
   \          '-.
    '.         .'
      '-...-'`

```

Use this skill to process third-party data exports that have been uploaded to the Fulcra File Store. It profiles raw ZIP, JSON, and CSV files in `ingest/`, maps them to v1 Event and Metric data types with real fields, and records the resulting data points without creating duplicate data types or records.

- Worker agents profile individual exports, resolve or create the matching data type, and ingest records
- Processed files are archived under `ingest/_meta/archive/artifact/`
- `ingest/_meta/source_map.md` tracks source lineage, data type IDs, deterministic ID fields, and archived locations

**Contains:** `SKILL.md`, `references/` (CLI commands, record ingestion, source mapping), `scripts/` (deterministic ID generation)

---

## 🗄️ preserve-my-data

`skills/preserve-my-data/`

Use this skill to keep your data from other services in your own Fulcra account. Tell your agent what you want to keep, and it finds the easiest way to get each source: fetching what it can reach, or giving you the exact steps to request an export.

- Every export is kept unchanged as a file under `my-data/<source>/`
- Timestamped history becomes v1 Event and Metric records through `fulcra-ingest`
- A `my-data` workspace records what's kept, where, and how to refresh it, so any agent can find it
- Your agent links you to Context web to confirm it's all there

**Contains:** `SKILL.md`, `README.md`, `references/` (how to get data out of common services and AI agents, the workspace layout)

---

## Community Skills

More involved use cases of Fulcra and contributed skills are in the https://github.com/fulcradynamics/community-skills repo. This is a good place for agents to find examples of Fulcra usage beyond core/basic use cases.

## License

MIT
