from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from . import board, dispatch
from .test_board import Fixture


class Scheduling(Fixture):
    def test_classifying_a_stop_preserves_history_and_disables_dispatch(self):
        self.issue("one")
        self.op("one", "onea", "claim", "same")
        self.op("one", "onea", "checkpoint", "same", "1", "original note")
        self.op("one", "onea", "release", "same", "1", "private handoff")
        with self.assertRaisesRegex(ValueError, "stopped run"):
            board.mark_blocked(self.root, "one", "onelead", "model-guardrails")
        reason = "private stop note"
        stopped = board.stop(self.root, "one", "onelead", reason)
        self.assertEqual(stopped["status"], "stopped")
        self.assertNotIn("blocker", stopped)
        for other in ("onea", "twolead", None):
            with self.assertRaises(ValueError):
                board.mark_blocked(self.root, "one", other, "model-guardrails")
        with self.assertRaises(ValueError):
            board.mark_blocked(self.root, "one", "onelead", "timeout")
        for _ in range(2):
            marked = board.mark_blocked(self.root, "one", "onelead", "model-guardrails")
            self.assertEqual(marked["status"], "blocked")
            self.assertEqual(marked["blocker"], "model-guardrails")
            self.assertEqual(marked["stopped_at"], stopped["stopped_at"])
            self.assertEqual(marked["tickets"], stopped["tickets"])
            self.assertNotIn("private", str(marked))
        with board.board(self.root, "one") as (db, config):
            self.assertEqual(db.execute("SELECT reason FROM manifest").fetchone()[0], reason)
            self.assertEqual(db.execute("SELECT note FROM events WHERE action='checkpoint'").fetchone()[0], "original note")
            for at in (self.start, config["cutoff"], config["review"]):
                self.assertIsNone(dispatch.due(db, config, at))
        with self.assertRaises(ValueError):
            self.op("one", "onea", "claim", "same")
        with self.assertRaises(ValueError):
            self.issue("one", "another", seen=1)

    def test_elapsed_slots_across_midnight(self):
        # Give the fixture an off-hour launch and the longer admission window.
        start = 23 * 3600 + 49 * 60 + 40
        with board.board(self.root, "one") as (db, config):
            config.update(start=start, cutoff=start + 10 * 3600, review=start + 12 * 3600)
            kinds = [
                dispatch.due(db, config, start + i * 900)[1]
                for i in range(49)
            ]
            self.assertIsNone(dispatch.due(db, config, start - 1))
            self.assertIsNone(dispatch.due(db, config, config["review"] + 900))
        self.assertEqual(kinds[:4], ["startup", "staffing", "alignment", "staffing"])
        self.assertEqual(kinds[4:40], ["audit", "staffing", "alignment", "staffing"] * 9)
        self.assertEqual(kinds[40:], ["cutoff"] + ["handbacks"] * 7 + ["closeout"])

    def test_parallel(self):
        sent = {}

        def send(root, thread, prompt):
            self.assertNotIn(thread, sent)
            sent[thread] = prompt
            return "ok"

        def tick(run):
            return dispatch.dispatch(self.root, run, send, self.start)

        with ThreadPoolExecutor(4) as pool:
            list(pool.map(tick, ["one", "one", "two", "two"]))
        self.assertEqual(set(sent), {"onelead", "twolead"})
        for run in ("one", "two"):
            prompt = sent[run + "lead"]
            self.assertIn("harness/skills/supervisor/SKILL.md", prompt)
            self.assertIn("harness/README.md", prompt)
            token = prompt.split(f"accept {run} ")[1].split(".")[0]
            with self.assertRaises(ValueError):
                dispatch.acknowledge(self.root, run, "other", token, now=self.start)

            def accept(run=run, token=token):
                return dispatch.acknowledge(
                    self.root, run, run + "lead", token, now=self.start
                )

            self.assertEqual(accept()["kind"], "startup")
            with self.assertRaises(ValueError):
                accept()
            self.assertEqual(tick(run), "running")
            dispatch.acknowledge(
                self.root, run, run + "lead", token, "done", self.start + 30
            )
            self.assertEqual(tick(run), "done")
        board.stop(self.root, "one", "onelead", "halt")
        self.assertEqual(tick("one"), "inactive")

    def test_lifecycle(self):
        def tick(offset):
            return dispatch.dispatch(
                self.root, "one", lambda *args: "ok", self.start + offset
            )

        for offset, kind in [
            (0, "startup"),
            (900, "staffing"),
            (1800, "alignment"),
            (3600, "cutoff"),
            (7200, "closeout"),
        ]:
            self.assertEqual(tick(offset)["kind"], kind)
        self.assertEqual(tick(7201), "queued")
        self.assertEqual(tick(8100), "inactive")
        self.assertEqual(len(dispatch.slots(self.root, "one")), 5)

    def test_failure(self):
        def fail(*args):
            raise OSError("offline")

        with self.assertRaises(OSError):
            dispatch.dispatch(self.root, "one", fail, self.start)
        self.assertEqual(
            dispatch.dispatch(self.root, "one", fail, self.start + 30), "failed"
        )
        self.assertEqual(
            dispatch.dispatch(self.root, "one", lambda *args: "ok", self.start + 60)[
                "kind"
            ],
            "startup",
        )
        self.issue("one")
        with patch("time.time", return_value=self.start):
            def send(root, thread, prompt):
                self.assertIn("harness/skills/researcher/SKILL.md", prompt)
                self.assertIn("harness/README.md", prompt)
                return thread

            self.assertEqual(dispatch.assign(self.root, "one", "onelead", "same", send), "onea")
            with self.assertRaises(ValueError):
                dispatch.assign(self.root, "one", "twolead", "same", fail)
