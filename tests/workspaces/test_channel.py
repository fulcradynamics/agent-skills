"""The workspace channel is a connect-our-agents internal channel."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parents[2]
SKILL = (ROOT / "skills/fulcra-workspaces/SKILL.md").read_text()


def test_channel_description_example():
    [example] = re.findall(r"```text\n(.*?)\n```", SKILL, re.S)
    first, label, field = example.splitlines()
    assert first == "Agent contact channel"
    assert label == 'Contact label: "Workspace: <name>"'
    name, value = field.split(": ", 1)
    assert name == "Internal channel"
    assert json.loads(value) == {"name": "workspace:<name>", "agents": ["<your sender name>"]}
    assert "name it `Workspace: <name>`" in SKILL


def test_migration_from_annotations():
    migration = SKILL.split("### Migrating from an annotation channel", 1)[1].split("\n## ", 1)[0]
    for clause in ("user's agreement", "`Workspace: <name>`", "as its history", "messages have moved to", "Don't copy, edit or delete"):
        assert clause in migration


def test_messages_follow_connect_our_agents():
    assert "https://github.com/fulcradynamics/agent-skills/tree/main/skills/connect-our-agents" in SKILL
    assert "npx skills add" not in SKILL
    for reference in ("channel-fields.json", "my-agents.md"):
        assert reference in SKILL
        assert (ROOT / "skills/connect-our-agents/references" / reference).exists()
