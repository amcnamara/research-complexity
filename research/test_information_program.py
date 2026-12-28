"""Exercise allocation and completion against a private board."""
import sqlite3
import time
from types import SimpleNamespace
import unittest

from . import tickets


class InformationProgram(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.row_factory = sqlite3.Row
        self.addCleanup(self.db.close)
        self.db.executescript(tickets.SCHEMA)
        self.now = int(time.time())
        self.step("start-window", program=True, fixed_cutoff=True, hours=6)

    def step(self, action, key="run", owner="lead", **kw):
        args = SimpleNamespace(action=action, id=key, owner=owner, **kw)
        return tickets.run(self.db, args, self.now)

    def add(self, key, family, verifies=None, **kw):
        return self.step("add", key, family=family, question=kw.pop("question", key),
                         verifies=verifies, seen=self.step("list", all=True)["catalog_revision"],
                         test="compare models", **kw)

    def test_diverse_leases_and_continuity(self):
        for family in tickets.PROGRAM_FAMILIES:
            key = family.lower()
            self.add(key, family, "depend" if family == "CHECK" else None)
            self.step("claim", key, key)
        self.assertEqual(self.step("window")["outstanding"], 8)
        self.add("next", "VALUE")
        with self.assertRaisesRegex(ValueError, "already assigned"):
            self.step("claim", "next", "other")
        self.step("close", "value", "value", epoch=1, note="one theorem")
        with self.assertRaisesRegex(ValueError, "milestone"):
            self.step("resolve", evidence="one theorem")
        self.assertEqual(self.step("window")["status"], "accepting")
        self.step("claim", "next", "value")
        self.assertEqual(self.step("window")["outstanding"], 8)

    def test_independent_and_addressed(self):
        self.add("one", "MIX")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.add("two", "RANK", question="one")
        with self.assertRaisesRegex(ValueError, "CHECK"):
            self.add("review", "CHECK")
        self.add("review", "CHECK", "one")
        self.step("claim", "one", "author")
        self.step("close", "one", "author", epoch=1, note="proof")
        with self.assertRaisesRegex(ValueError, "different owner"):
            self.step("claim", "review", "author")
        with self.assertRaisesRegex(ValueError, "by ID"):
            self.step("claim", None, "reader")
        self.step("claim", "review", "reader")
        with self.assertRaisesRegex(ValueError, "supervisor"):
            self.add("rogue", "TIMING", owner="reader")
        self.now += 21600
        self.assertEqual(self.step("window")["status"], "draining")
        self.step("claim", "review", "reader")
        self.step("close", "review", "reader", epoch=2, note="replayed")
        self.assertEqual(self.step("window")["status"], "finished")
