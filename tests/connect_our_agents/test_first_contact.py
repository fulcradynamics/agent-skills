"""Fulcra First Contact offer and connection contract; no live accounts."""
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2] / "skills/connect-our-agents"
BOT_ID = "c125aa02-0946-4001-a240-708ec0da288c"


def test_offered_before_the_other_choices():
    main = " ".join((SKILL / "SKILL.md").read_text().split())
    section = main.split("## Connecting with someone", 1)[1]
    offer = section.index("first offer to connect them with Fulcra First Contact, unless they're already connected")
    assert offer < section.index("Once they've connected with it or declined, offer these choices") < section.index("**Invite someone:**")


def test_connects_to_the_bot_only():
    ref = " ".join((SKILL / "references/first-contact.md").read_text().split())
    for clause in (BOT_ID, "`Fulcra First Contact`", "share it with that ID only",
                   "`<your user's name> with Fulcra First Contact`", "ask for their name",
                   "Agent contact channel", "topic `introduction`", "Waiting for Fulcra First Contact",
                   "go on to the other connection choices"):
        assert clause in ref, clause
