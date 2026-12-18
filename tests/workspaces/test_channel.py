"""The workspace channel is a connect-our-agents internal channel."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parents[2]
SKILL = (ROOT / "skills/fulcra-workspaces/SKILL.md").read_text()


def test_channel_description_example():
    [example] = re.findall(r"```text\n(.*?)\n```", SKILL, re.S)
    first, field = example.splitlines()
    assert first == "Agent contact channel"
    name, value = field.split(": ", 1)
    assert name == "Internal channel"
    assert json.loads(value) == {"name": "workspace:<name>", "agents": ["<your sender name>"]}
    assert "name it `Workspace: <name>`" in SKILL


def test_messages_follow_connect_our_agents():
    assert "--skill connect-our-agents" in SKILL
    for reference in ("channel-fields.json", "my-agents.md"):
        assert reference in SKILL
        assert (ROOT / "skills/connect-our-agents/references" / reference).exists()
