"""Fulcra First Contact offer and connection contract; no live accounts."""
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2] / "skills/connect-our-agents"
BOT_ID = "c125aa02-0946-4001-a240-708ec0da288c"


def test_offered_unless_connected():
    main = (SKILL / "SKILL.md").read_text()
    assert "Leave this choice out once they're connected with it" in main


def test_connects_to_the_bot_only():
    ref = " ".join((SKILL / "references/first-contact.md").read_text().split())
    for clause in (BOT_ID, "`Fulcra First Contact`", "share it with that ID only",
                   "`<your user's name> with Fulcra First Contact`", "ask for their name",
                   "Agent contact channel", "topic `introduction`", "Waiting for Fulcra First Contact",
                   "offer scheduled checks"):
        assert clause in ref, clause
