"""Historical ticket lookups must leave local state untouched."""

import sqlite3
import tempfile
import time
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from skills.researcher.scripts import tickets as archive

from . import tickets


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        temp = self.enterContext(tempfile.TemporaryDirectory())
        self.path = Path(temp) / "private" / "tickets.sqlite3"
        self.enterContext(patch.object(tickets, "board_path", return_value=self.path))

    def test_no_implicit_creation_or_claims(self):
        self.assertEqual(archive.main(["window"])["status"], "unconfigured")
        self.assertEqual(archive.main(["list"])["tickets"], [])
        with patch("sys.stderr"), self.assertRaises(SystemExit):
            archive.main(["claim", "old"])
        self.assertFalse(self.path.parent.exists())

    def test_expired_window_does_not_park_or_migrate(self):
        self.path.parent.mkdir()
        now = int(time.time())
        with closing(sqlite3.connect(self.path)) as db, db:
            db.executescript(tickets.SCHEMA)
            db.execute("INSERT INTO research_windows VALUES ('old', ?, ?)", (now, now + 60))
            db.execute("INSERT INTO focus_limits(id, supervisor, ends_at) VALUES ('old', 'lead', ?)", (now + 120,))
            db.execute("INSERT INTO tickets(id, question, family, test) VALUES ('a', 'q', 'A', 't')")
        self.enterContext(patch.object(archive.time, "time", return_value=now + 180))
        before = self.path.read_bytes()
        self.assertEqual(archive.main(["show", "a"])["state"], "open")
        self.assertEqual(archive.main(["window"])["outstanding"], 1)
        self.assertEqual(self.path.read_bytes(), before)
