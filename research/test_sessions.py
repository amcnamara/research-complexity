import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from . import board, dispatch, sessions
from .test_board import Fixture


class FakeServer:
    def __init__(self):
        self.threads = {}
        self.calls = []
        self.ignore_update = False

    def add(self, uid, status="idle", effort="high"):
        self.threads[uid] = dict(
            id=uid,
            status={"type": status},
            model=sessions.MODEL,
            reasoningEffort=effort,
        )

    def read(self, root, uid):
        return self.threads[uid].copy()

    def call(self, method, **kwargs):
        self.calls.append((method, kwargs))
        if method == "thread/start":
            uid = f"session{len(self.threads)}"
            self.add(uid, effort=kwargs["config"]["model_reasoning_effort"])
            return {"thread": self.threads[uid]}
        item = self.threads[kwargs["threadId"]]
        if method == "thread/resume":
            item["status"] = {"type": "idle"}
        elif method == "thread/settings/update" and not self.ignore_update:
            item.update(model=kwargs["model"], reasoningEffort=kwargs["effort"])


class SessionSettings(unittest.TestCase):
    def test_creation_starts_no_turns_and_preserves_ids(self):
        server = FakeServer()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "team.json"
            for _ in range(2):
                sessions.create(server, root, path, ["supervisor", "CHECK"], "Program")
            self.assertEqual(
                board.read(path), {"supervisor": "session0", "CHECK": "session1"}
            )
        self.assertEqual(
            [op for op, _ in server.calls], ["thread/start", "thread/name/set"] * 2
        )
        self.assertTrue(all(sessions.matches(t) for t in server.threads.values()))

    def test_every_role_including_supervisor(self):
        server = FakeServer()
        roles = {"supervisor": "lead", "A": "alice", "CHECK": "bob"}
        for uid in roles.values():
            server.add(uid)
        server.threads["bob"]["model"] = "other"
        server.threads["alice"]["status"]["type"] = "notLoaded"
        sessions.configure(server, Path.cwd(), roles, launch=True)
        self.assertTrue(all(sessions.matches(t) for t in server.threads.values()))
        self.assertEqual(len(server.calls), 4)
        sessions.configure(server, Path.cwd(), roles, launch=True)
        self.assertEqual(len(server.calls), 4)

    def test_readback_and_busy_session(self):
        server = FakeServer()
        server.add("worker")
        server.ignore_update = True
        with self.assertRaisesRegex(ValueError, "cannot verify"):
            sessions.configure(server, Path.cwd(), {"A": "worker"}, launch=True)
        server.add("worker", "active")
        with self.assertRaisesRegex(ValueError, "active"):
            sessions.configure(server, Path.cwd(), {"A": "worker"}, launch=False)
        server.add("worker", "active", "max")
        sessions.configure(server, Path.cwd(), {"A": "worker"}, launch=False)
        with self.assertRaisesRegex(ValueError, "active"):
            sessions.configure(server, Path.cwd(), {"A": "worker"}, launch=True)

    def test_never_change_initiator(self):
        server = FakeServer()
        server.add("caller")
        with patch.dict(os.environ, CODEX_THREAD_ID="caller"):
            with self.assertRaisesRegex(ValueError, "calling conversation"):
                sessions.configure(server, Path.cwd(), {"A": "caller"}, launch=True)
        self.assertEqual(server.calls, [])


class DispatchSettings(Fixture):
    def test_supervisor_updates_are_scoped_and_private(self):
        status = board.launch(
            self.root,
            "one",
            "test",
            "third",
            {"supervisor": "lead", "A": "a", "CHECK": "b"},
            self.start,
            notify="channel",
        )
        self.assertNotIn("channel", str(status))
        for offset in (0, 900, 1800, 3600, 7200):
            now = self.start + offset
            delivery = dispatch.dispatch(
                self.root, "third", lambda _, to, prompt: (to, prompt), now
            )
            to, prompt = delivery["delivery"]
            self.assertEqual(to, "lead")
            self.assertIn("prefix [one]", prompt)
            self.assertIn("initiating thread channel", prompt)
            self.assertNotIn("Report staffing", prompt)
            token = prompt.split("accept third ")[1].split(".")[0]
            accepted = dispatch.acknowledge(self.root, "third", "lead", token, now=now)
            rule = accepted["coordinator_notifications"]
            self.assertIn(rule, prompt)
            self.assertIn("unexpected or novel", rule)
            self.assertIn("important progress toward the primary goal", rule)
            self.assertIn("why it matters", rule)
            self.assertIn("stay silent", rule)
            self.assertNotIn("channel", str(accepted))
            dispatch.acknowledge(self.root, "third", "lead", token, "done", now)

    def test_no_coordinator_route_without_notify(self):
        prompt = dispatch.dispatch(
            self.root, "one", lambda _, to, prompt: prompt, self.start
        )["delivery"]
        self.assertNotIn("initiating thread", prompt)
        token = prompt.split("accept one ")[1].split(".")[0]
        accepted = dispatch.acknowledge(
            self.root, "one", "onelead", token, now=self.start
        )
        self.assertNotIn("coordinator_notifications", accepted)

    def test_failed_verification_leaves_no_clock(self):
        self.verify_sessions.side_effect = OSError("unverified")
        with self.assertRaisesRegex(OSError, "unverified"):
            board.launch(
                self.root,
                "one",
                "test",
                "new",
                {"supervisor": "lead", "A": "a", "CHECK": "b"},
            )
        self.assertNotIn("new", board.runs(self.root))

    def test_delivery_checks_each_recipient_before_queue(self):
        self.verify_sessions.side_effect = OSError("unverified")
        with patch("research.dispatch.subprocess.run") as send:
            with self.assertRaisesRegex(OSError, "unverified"):
                dispatch.queue(self.root, "onelead", "start")
            send.assert_not_called()
            self.verify_sessions.assert_called_with(
                self.root, {"recipient": "onelead"}, launch=False
            )
