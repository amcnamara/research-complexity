import json
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from . import board, dispatch, reviews
from .test_board import Fixture


class Scheduling(Fixture):
    def reserve(self, key, seen):
        return self.op(
            "one",
            "onelead",
            "add",
            key,
            "--family",
            "CHECK",
            "--seen",
            str(seen),
            "--question",
            key,
            "--test",
            "withheld tactic",
            "--verifies",
            "same",
        )

    def test_early_closeout_keeps_only_selected_reviews_and_current_work(self):
        self.issue("one")
        self.op("one", "onea", "claim", "same")
        for i, key in enumerate(("keep", "omit", "late"), start=1):
            self.reserve(key, i)
        with board.board(self.root, "one", True) as (db, c):
            c["notify"] = "initiator"
            db.execute("UPDATE manifest SET config=?", (json.dumps(c),))
        cutoff, end = self.start + 1800, self.start + 2700
        run = board.wind_down(
            self.root, "one", "initiator", cutoff, end, ["keep", "late"], now=self.start
        )
        self.assertEqual(run["status"], "draining")
        self.assertEqual(
            [t["state"] for t in run["tickets"]], ["active", "open", "parked", "open"]
        )
        self.assertEqual(
            run["wind_down"]["original_review"], board.tickets.utc(self.start + 7200)
        )
        self.assertNotIn("initiator", str(run))
        self.assertEqual(board.status(self.root, "two", self.start)["status"], "accepting")
        with self.assertRaisesRegex(ValueError, "admissions closed"):
            self.issue("one", "unwanted", 4)
        with self.assertRaises(ValueError):
            self.op("one", "onecheck", "claim", "omit")
        with patch("research.dispatch.time.time", return_value=self.start + 60):
            with self.assertRaises(ValueError):
                dispatch.assign(self.root, "one", "onelead", "omit", send=lambda *_: None)
            prompt = dispatch.assign(
                self.root, "one", "onelead", "keep", send=lambda _, __, p: p
            )
            self.assertIn(board.tickets.utc(cutoff), prompt)
            self.assertNotIn("withheld tactic", prompt)
        self.assertEqual(self.op("one", "onecheck", "show", "keep")["state"], "open")
        claimed = self.op("one", "onecheck", "claim", "keep", offset=120)
        self.assertNotIn("verifies", claimed)
        released = self.op("one", "onecheck", "release", "keep", "1", "handoff", offset=300)
        self.assertEqual(released["state"], "parked")
        with self.assertRaises(ValueError):
            self.op("one", "onecheck", "claim", "late", offset=1800)
        self.assertEqual(
            board.status(self.root, "one", cutoff)["tickets"][-1]["state"], "parked"
        )
        self.op("one", "onea", "checkpoint", "same", "1", "existing work", offset=2000)
        with board.board(self.root, "one") as (db, c):
            self.assertEqual(dispatch.due(db, c, cutoff), (cutoff, "cutoff"))
            self.assertEqual(dispatch.due(db, c, end), (end, "closeout"))
            self.assertIsNone(dispatch.due(db, c, end + board.CLOSEOUT_GRACE))
            self.assertEqual(
                db.execute("SELECT closes_at FROM research_windows").fetchone()[0],
                self.start + 3600,
            )
        self.assertEqual(board.status(self.root, "one", end)["status"], "ended")

    def test_wind_down_keeps_the_active_review_and_blocks_a_second_claim(self):
        self.issue("one")
        self.reserve("current", 1)
        self.reserve("next", 2)
        self.op("one", "onecheck", "claim", "current")
        args = (self.root, "one", "onecheck", "current", 1)
        with patch("time.time", return_value=self.start + 60):
            reviews.checkpoint(*args, "freeze", exposure="none", test="try a boundary case")
            with patch("research.reviews.sources", return_value={"proof.md": "digest"}):
                reviews.checkpoint(*args, "pin", revision="1" * 40)
        before = self.op("one", "onecheck", "show", "current", offset=100)
        board.wind_down(
            self.root,
            "one",
            "onelead",
            self.start + 900,
            self.start + 1800,
            ["next"],
            now=self.start + 100,
        )
        self.assertEqual(self.op("one", "onecheck", "show", "current", offset=100), before)
        with self.assertRaisesRegex(ValueError, "already own"):
            self.op("one", "onecheck", "claim", "next", offset=200)
        self.op("one", "onecheck", "checkpoint", "current", "1", "progress", offset=1000)

    def test_wind_down_rejects_wrong_owner_later_deadlines_and_non_reviews(self):
        self.issue("one")
        before = board.status(self.root, "one", self.start)
        for owner, cutoff, end, keep in [
            ("twolead", 900, 1800, []),
            ("onelead", 901, 1800, []),
            ("onelead", 900, 1801, []),
            ("onelead", 4500, 5400, []),
            ("onelead", 900, 7200, []),
            ("onelead", 1800, 900, []),
            ("onelead", 900, 1800, ["same"]),
            ("onelead", 900, 1800, ["unknown"]),
        ]:
            with self.subTest(owner=owner, cutoff=cutoff, end=end, keep=keep):
                with self.assertRaises(ValueError):
                    board.wind_down(
                        self.root,
                        "one",
                        owner,
                        self.start + cutoff,
                        self.start + end,
                        keep,
                        now=self.start,
                    )
                self.assertEqual(board.status(self.root, "one", self.start), before)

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
