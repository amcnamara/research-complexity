import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from . import board


class Fixture(unittest.TestCase):
    def setUp(self):
        self.verify_sessions = self.enterContext(
            patch("research.sessions.verify", autospec=True)
        )
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.start = 1_800_000_000
        for run in ["one", "two"]:
            self.make(run)

    def make(self, run):
        path = board.settings(self.root, run, "test")
        board.save(path.parents[1] / "program.json", {"title": run, "history": []})
        board.save(
            path / "sprint.json",
            {
                "roles": ["A", "CHECK"],
                "admission_hours": 1,
                "review_hours": 2,
                "title": "test",
            },
        )
        brief = board.plan(self.root, run, "test")
        brief.mkdir(parents=True, exist_ok=True)
        (brief / "SPRINT.md").write_text("Experiment")
        roster = {"supervisor": run + "lead", "A": run + "a", "CHECK": run + "check"}
        board.launch(self.root, run, "test", run, roster, self.start)

    def op(self, run, owner, *args, offset=0):
        return board.operate(self.root, run, owner, args, self.start + offset)

    def issue(self, run, name="same", seen=0):
        return self.op(
            run,
            run + "lead",
            "add",
            name,
            "--family",
            "A",
            "--seen",
            str(seen),
            "--question",
            name + " question",
            "--test",
            "test",
        )


class BoardTests(Fixture):
    def test_scopes(self):
        for run in ["one", "two"]:
            self.issue(run)
            self.op(run, run + "a", "claim", "same")
        with self.assertRaises(ValueError):
            self.op("one", "twoa", "checkpoint", "same", "1", "mistake")
        with self.assertRaises(ValueError):
            self.op("one", "onea", "close", "same", "1", "skip push")
        with self.assertRaises(ValueError):
            self.op(
                "one",
                "twolead",
                "add",
                "x",
                "--family",
                "A",
                "--seen",
                "1",
                "--question",
                "q",
                "--test",
                "t",
            )
        with self.assertRaises(ValueError):
            self.op("one", "onea", "--owner", "twoa", "claim", "same")
        self.assertEqual(self.op("two", "twoa", "resume")["run"], "two")
        self.op(
            "one",
            "onelead",
            "add",
            "review",
            "--family",
            "CHECK",
            "--seen",
            "1",
            "--question",
            "review",
            "--test",
            "falsify",
            "--verifies",
            "same",
        )
        self.op("one", "onecheck", "claim", "review")
        self.assertEqual(
            board.status(self.root, "two", self.start)["catalog_revision"], 1
        )
        self.assertNotIn("twoa", str(board.status(self.root, "two", self.start)))

    def test_time(self):
        self.issue("one")
        self.issue("one", "second", 1)
        self.op("one", "onea", "claim", "same")
        with self.assertRaises(ValueError):
            self.op("one", "onea", "claim", "second", offset=3600)
        self.assertEqual(
            self.op("one", "onea", "claim", "same", offset=7300)["epoch"], 2
        )
        self.op("one", "onea", "checkpoint", "same", "2", "late", offset=7301)
        self.assertEqual(
            self.op("one", "onea", "release", "same", "2", "late", offset=7302)[
                "state"
            ],
            "parked",
        )
        self.assertEqual(
            board.status(self.root, "one", self.start + 7500)["status"], "ended"
        )

    def test_same_brief_and_recovery(self):
        roster = {"supervisor": "third", "A": "thirda", "CHECK": "thirdcheck"}
        board.launch(self.root, "one", "test", "three", roster, self.start)
        self.issue("one")
        self.op("one", "onea", "claim", "same")
        self.op(
            "three",
            "third",
            "add",
            "same",
            "--family",
            "A",
            "--seen",
            "0",
            "--question",
            "same",
            "--test",
            "distinct",
        )
        self.op("three", "thirda", "claim", "same")
        self.op("three", "thirda", "checkpoint", "same", "1", "saved")
        recovered = self.op("three", "thirda", "resume", offset=3601)
        self.assertEqual(recovered["window"]["program"], "one")
        self.assertEqual(recovered["window"]["run"], "three")
        self.assertEqual(recovered["window"]["roles"], ["A", "CHECK"])
        self.assertEqual(recovered["window"]["status"], "draining")
        self.assertEqual(recovered["state"], "expired")
        self.assertIsNone(
            board.status(self.root, "one", self.start)["tickets"][0]["checkpoint_at"]
        )
        self.assertIsNotNone(
            board.status(self.root, "three", self.start)["tickets"][0]["checkpoint_at"]
        )
        with self.assertRaises(ValueError):
            board.launch(
                self.root,
                "one",
                "test",
                "four",
                dict(roster, supervisor="onelead", A="four", CHECK="fourcheck"),
                self.start + 7201,
            )

    def test_registry(self):
        with self.assertRaises(ValueError):
            self.make("one")
        with self.assertRaises(ValueError):
            board.launch(
                self.root,
                "two",
                "test",
                "three",
                {"supervisor": "onelead", "A": "x", "CHECK": "y"},
                self.start,
            )
        with self.assertRaises(ValueError):
            board.status(self.root, "../one")
        with self.assertRaises(ValueError):
            board.stop(self.root, "two", "onelead", "stop")
        board.stop(self.root, "one", "onelead", "stop")
        with self.assertRaises(ValueError):
            self.issue("one")
        self.issue("two")
