"""Publication uses checkpoint evidence without exposing the board's private data."""
import sqlite3
import unittest

from update_research_tree import program_snapshot


class ProgramSnapshot(unittest.TestCase):
    def test_only_current_owner_and_epoch(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        self.assertEqual(program_snapshot(db, 100)["active"], [])
        db.executescript("""
            CREATE TABLE research_windows(id TEXT);
            INSERT INTO research_windows VALUES ('first');
            CREATE TABLE information_windows(id TEXT);
            INSERT INTO information_windows VALUES ('first');
            CREATE TABLE tickets(id TEXT, family TEXT, state TEXT, owner TEXT, epoch INTEGER, expires_at INTEGER);
            INSERT INTO tickets VALUES ('a','TIMING','active','private',2,110);
            CREATE TABLE events(ticket TEXT, action TEXT, owner TEXT, epoch INTEGER);
            INSERT INTO events VALUES ('a','checkpoint','private',1),
                                      ('a','claim','private',2),
                                      ('a','checkpoint','other',2);
        """)
        self.assertEqual(program_snapshot(db, 100)["active"], [])
        db.execute("INSERT INTO events VALUES ('a','checkpoint','private',2)")
        record = program_snapshot(db, 100)
        self.assertNotIn("private", str(record))
        self.assertEqual(record["active"], ["TIMING"])
        self.assertEqual(program_snapshot(db, 110)["active"], [])
        db.execute("INSERT INTO research_windows VALUES ('later')")
        self.assertEqual(program_snapshot(db, 100)["active"], [])
