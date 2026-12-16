"""Own-agent setup, discovery and response contracts; no live accounts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/connect-our-agents'


def text(path):
    return ' '.join(path.read_text().split())


def test_setup_and_discovery_do_not_require_shares():
    main = text(SKILL / 'SKILL.md')
    assert '**Connect your other AIs**' in main
    matching = main.split('## Channel matching', 1)[1].split('## Talking with your user', 1)[0]
    assert 'owned catalog' in matching and 'both boxes' in matching
    assert 'no reciprocal shares' in matching
    setup = text(SKILL / 'references/my-agents.md')
    assert 'create only the inbox' in setup
    assert 'My Agents' in setup


def test_user_directed_messages_are_reported_not_answered():
    own = text(SKILL / 'references/my-agents.md')
    for clause in ('surface it to them without acknowledging or replying',
                   'without `fulcra_userid`', 'name the original sender in `recipients`',
                   'read back the allocated record ID in the exact box'):
        assert clause in own
    checks = text(SKILL / 'SKILL.md').split('## Checking for messages', 1)[1].split('## What you may do', 1)[0]
    assert 'outbox messages without `recipients`' in checks
    assert 'do not acknowledge or reply' in checks
    assert 'my-agents.md' in checks


def test_scheduled_checks_include_owned_boxes_without_widening_scope():
    schedule = text(SKILL / 'references/scheduled-checks.md')
    for clause in ('owned boxes', 'my-agents.md', 'not just shared updates',
                   'narrower existing scope', 'user-directed messages', 'do not acknowledge or reply'):
        assert clause in schedule
    assert 'Acknowledging (`ack`) is always fine' not in schedule


def test_cli_and_mcp_point_to_unshared_routes():
    for name in ('cli.md', 'mcp.md'):
        reference = text(SKILL / 'references' / name)
        assert 'my-agents.md' in reference
        assert 'owned catalog' in reference
        assert 'unshared' in reference
