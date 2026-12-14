"""Offline checks for the Workspaces message formats.

New workspaces send each message as a v1 Event record whose message fields
sit at the top level (workspace-message-fields.json). Workspaces created
before that keep a MomentAnnotation channel whose `note` holds a stringified
envelope (legacy-note-envelope.schema.json); the skill still reads and writes
those, so both formats stay covered here.
"""

import copy
import json
from pathlib import Path
import unittest

try:
    import jsonschema
except ImportError:  # Optional in the repository's minimal test environment.
    jsonschema = None


ROOT = Path(__file__).parents[2]
REFERENCE = ROOT / "skills/fulcra-workspaces/references"
FIELDS = json.loads((REFERENCE / "workspace-message-fields.json").read_text())
EXAMPLE = json.loads((REFERENCE / "workspace-message.example.json").read_text())
LEGACY_SCHEMA = json.loads((REFERENCE / "legacy-note-envelope.schema.json").read_text())
LEGACY_RECORD = json.loads((REFERENCE / "legacy-note-record.example.json").read_text())

# Fields every v1 Event record already has (`fulcra-api data-type schema Event --api-version v1`).
BASE_EVENT_FIELDS = {"id", "tags", "sources", "start_time", "end_time"}
# Names input-service refuses in a user-defined type; mirrors
# tests/connect_our_agents/test_channel_schema.py.
RESERVED_FIELDS = {
    "id", "fulcra_userid", "start_time", "end_time", "value", "unit", "tags",
    "sources", "metadata",
}
EM_DASH = chr(0x2014)  # Spelled as a code point so this file has none.
REQUIRED = {"protocol", "workspace", "sender", "recipients", "kind", "topic", "body"}


def event_schema():
    """The custom fields merged onto the base Event fields, as input-service does."""
    schema = copy.deepcopy(FIELDS)
    schema["type"] = "object"
    for name in BASE_EVENT_FIELDS:
        schema["properties"][name] = {}
    schema["properties"]["id"] = {"type": "string", "format": "uuid"}
    schema["properties"]["start_time"] = {"type": "string", "format": "date-time"}
    schema["properties"]["end_time"] = {"type": "string", "format": "date-time"}
    return schema


def validator(schema):
    return jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())


class EventFieldsShapeTests(unittest.TestCase):
    def test_fields_do_not_redefine_base_or_reserved_names(self):
        self.assertFalse(set(FIELDS["properties"]) & RESERVED_FIELDS)
        self.assertEqual(set(FIELDS["required"]), REQUIRED)

    def test_example_is_a_flat_event_record(self):
        self.assertNotIn("note", EXAMPLE)
        self.assertNotIn("coord", EXAMPLE)
        self.assertEqual(EXAMPLE["start_time"], EXAMPLE["end_time"])
        self.assertEqual(EXAMPLE["protocol"], "fulcra.workspaces/2")
        self.assertEqual(EXAMPLE["recipients"], ["reviewer"])
        self.assertTrue(set(EXAMPLE) <= set(FIELDS["properties"]) | BASE_EVENT_FIELDS)

    def test_docs_point_at_the_v1_files(self):
        skill = (ROOT / "skills/fulcra-workspaces/SKILL.md").read_text()
        cli = (REFERENCE / "fulcra-workspaces-cli.md").read_text()
        mcp = (REFERENCE / "fulcra-workspaces-mcp.md").read_text()
        for doc in (skill, cli, mcp):
            self.assertIn("workspace-message", doc)
        self.assertIn("data-type create Event", cli)
        self.assertIn('base_type="event"', mcp)

    def test_every_const_and_enum_declares_a_type(self):
        # The ETL decides how to store a field from its type; mirrors the
        # check in tests/connect_our_agents/test_channel_schema.py.
        def walk(node):
            if isinstance(node, dict):
                yield node
                for value in node.values():
                    yield from walk(value)
            elif isinstance(node, list):
                for value in node:
                    yield from walk(value)
        for node in walk(FIELDS):
            if "const" in node or "enum" in node:
                self.assertIn("type", node)

    def test_no_em_dashes_in_skill_files(self):
        for path in [ROOT / "skills/fulcra-workspaces/SKILL.md", *REFERENCE.iterdir()]:
            with self.subTest(path=path.name):
                self.assertNotIn(EM_DASH, path.read_text())


@unittest.skipIf(jsonschema is None, "jsonschema is required for schema validation")
class EventFieldsTests(unittest.TestCase):
    def setUp(self):
        self.validator = validator(event_schema())

    def test_example_validates(self):
        jsonschema.Draft202012Validator.check_schema(event_schema())
        self.validator.validate(EXAMPLE)

    def test_required_fields_are_rejected_when_missing(self):
        for field in sorted(REQUIRED):
            with self.subTest(field=field):
                record = copy.deepcopy(EXAMPLE)
                del record[field]
                with self.assertRaises(jsonschema.ValidationError):
                    self.validator.validate(record)

    def test_wrong_protocol_kind_and_empty_recipients_are_rejected(self):
        for field, value in (("protocol", "fulcra.workspaces/1"), ("kind", "note"), ("recipients", [])):
            with self.subTest(field=field):
                record = dict(EXAMPLE, **{field: value})
                with self.assertRaises(jsonschema.ValidationError):
                    self.validator.validate(record)

    def test_reply_with_artifact_validates(self):
        record = dict(
            EXAMPLE,
            id="1d6f2c1e-1a43-4b8e-9a51-0e0b8f3f7c22",
            kind="reply",
            in_reply_to=EXAMPLE["id"],
            artifacts=[{"path": "workspace/research/artifact/draft.pdf", "version": "immutable-version-id"}],
        )
        self.validator.validate(record)
        record["artifacts"] = [{"path": "workspace/research/artifact/draft.pdf"}]
        with self.assertRaises(jsonschema.ValidationError):
            self.validator.validate(record)


class LegacyWireShapeTests(unittest.TestCase):
    def test_note_is_stringified_envelope(self):
        self.assertEqual(set(LEGACY_RECORD), {"note"})
        self.assertIsInstance(LEGACY_RECORD["note"], str)
        envelope = json.loads(LEGACY_RECORD["note"])
        self.assertEqual(envelope["coord"]["protocol"], "fulcra.workspaces/1")
        self.assertEqual(envelope["coord"]["recipients"], ["reviewer"])


@unittest.skipIf(jsonschema is None, "jsonschema is required for schema validation")
class LegacyEnvelopeTests(unittest.TestCase):
    def test_example_validates_and_required_fields_are_enforced(self):
        check = validator(LEGACY_SCHEMA)
        jsonschema.Draft202012Validator.check_schema(LEGACY_SCHEMA)
        check.validate(json.loads(LEGACY_RECORD["note"]))
        for field in (
            "protocol", "message_id", "workspace", "sender", "recipients",
            "kind", "sent_at", "topic", "body",
        ):
            with self.subTest(field=field):
                envelope = json.loads(LEGACY_RECORD["note"])
                del envelope["coord"][field]
                with self.assertRaises(jsonschema.ValidationError):
                    check.validate(envelope)


if __name__ == "__main__":
    unittest.main()
