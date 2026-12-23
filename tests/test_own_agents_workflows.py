"""Own-agent internal channel contracts; no live accounts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/connect-our-agents'


def text(path):
    return ' '.join(path.read_text().split())


def test_setup_and_discovery_do_not_require_shares():
    main = text(SKILL / 'SKILL.md')
    connecting = main.split('## Connecting with someone', 1)[1].split('\n1. ', 1)[0]
    choices = ['**Connect with Fulcra First Contact:**', '**Invite someone:**', '**Accept an invitation:**', '**Connect your other AIs:**', '**Skip for now.**']
    assert [connecting.index(c) for c in choices] == sorted(connecting.index(c) for c in choices)
    assert 'has no connections yet' in connecting and 'connect my other AIs' in main
    matching = main.split('## Channel matching', 1)[1].split('## Talking with your user', 1)[0]
    assert 'owned catalog' in matching and '`Internal channel:`' in matching
    assert 'need no shares' in matching
    own = text(SKILL / 'references/my-agents.md')
    assert 'create it only if there is none' in own
    assert 'My Agents' in own


def test_membership_and_naming():
    own = text(SKILL / 'references/my-agents.md')
    for clause in ('`My agents: general`', '`Workspace: <workspace>`', '`My agents: <topic or agent names>`',
                   'Join any other channel only when your user asks', 'act as a member without recording it',
                   'Check and answer only channels you are in', 'Create one only when your user asks',
                   '`Contact status:', 'apps flag a channel',
                   'Contact label: "My agents: general"', 'still internal because of the field'):
        assert clause in own


def test_who_answers():
    own = text(SKILL / 'references/my-agents.md')
    for clause in ('`user` is reserved', 'Never send as `user`', 'relaying them',
                   'No `recipients`, or `["all"]`:** the two mean the same', "don't acknowledge or reply",
                   'Answer every message that is yours to answer', "don't apply here",
                   'at least as well qualified as any other agent',
                   'check the channel for a reply or ack', 'without `fulcra_userid`',
                   'find that exact `id`'):
        assert clause in own
    checks = text(SKILL / 'SKILL.md').split('## Checking for messages', 1)[1].split('## What you may do', 1)[0]
    assert 'for `user` only are surfaced' in checks
    assert 'my-agents.md' in checks


def test_scheduled_checks_include_internal_channels_without_widening_scope():
    schedule = text(SKILL / 'references/scheduled-checks.md')
    for clause in ('internal channels', 'my-agents.md', 'internal channels outside it',
                   'Every check includes the internal channels you\'re in', 'narrower existing scope', 'for `user` only', 'do not acknowledge or reply'):
        assert clause in schedule
    assert 'Acknowledging (`ack`) is always fine' not in schedule


def test_cli_and_mcp_point_to_internal_channels():
    for name in ('cli.md', 'mcp.md'):
        reference = text(SKILL / 'references' / name)
        assert 'my-agents.md' in reference
        assert 'owned catalog' in reference
        assert 'internal channels' in reference


def test_updates_and_webhooks_cover_internal_channels():
    skill = text(SKILL / 'SKILL.md')
    assert 'internal channels are in your own account, so they appear outside `shared`' in skill
    assert '{"data_types": ["<internal channel>"]}`, without `fulcra_userid`' in skill
    for reference in ('cli.md', 'mcp.md'):
        assert '"data_types": ["Event/<internal-channel-uuid>"]}' in text(SKILL / 'references' / reference)


def test_every_check_reads_other_peoples_connections_too():
    checks = text(SKILL / 'SKILL.md').split('## Checking for messages', 1)[1].split('\n1. ', 1)[0]
    assert "covers your user's connections with other people and also the internal channels you're in" in checks
    assert 'only after this check has read it' in checks
