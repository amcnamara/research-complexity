import shutil
import subprocess
import time
import unittest
from concurrent.futures import ThreadPoolExecutor

from . import board, publish
from .test_board import Fixture


class Publication(Fixture):
    def setUp(self):
        super().setUp()
        self.start = int(time.time())
        self.remote = self.root / ".bare"

        def git(*args):
            return publish.git(self.root, *args)

        self.git = git
        git("init", "-q", "-b", "main")
        git("init", "-q", "--bare", "-b", "main", str(self.remote))
        for k, v in [
            ("user.email", "test@example.org"),
            ("user.name", "Test"),
            ("commit.gpgsign", "false"),
            ("core.hooksPath", str(self.remote / "hooks")),
        ]:
            git("config", "--local", k, v)
        git("add", "programs", "harness")
        git("commit", "-qm", "Initial.")
        git("remote", "add", "origin", str(self.remote))
        git("push", "-qu", "origin", "main")
        (self.root / "outsider").write_text("staged")
        git("add", "outsider")
        for run in ["one", "two"]:
            self.issue(run)
            self.op(run, run + "a", "claim", "same")
            folder = self.path(run) / "tickets/same"
            folder.mkdir(parents=True)
            (folder / "proof.md").write_text(run + " proof\n")

    def path(self, run):
        return board.plan(self.root, run, "test") / "runs" / run

    def finish(self, run, **kwargs):
        return publish.publish(
            self.root,
            run,
            run + "a",
            "Test " + run,
            key="same",
            epoch=1,
            finish=True,
            files=["proof.md"],
            **kwargs,
        )

    def test_owner_can_finish_during_pause(self):
        board.pause(self.root, "one", "onelead")
        self.assertTrue(self.finish("one")["closed"])
        data = board.status(self.root, "one")
        self.assertEqual(data["status"], "paused")
        self.assertEqual(data["tickets"][0]["state"], "done")
        self.assertEqual(self.git("rev-parse", "HEAD"), publish.remote(self.root))

    def test_parallel(self):
        with ThreadPoolExecutor(2) as pool:
            results = list(pool.map(self.finish, ["one", "two"]))
        self.assertEqual(len({x["commit"] for x in results}), 2)
        self.assertEqual(self.git("rev-parse", "HEAD"), publish.remote(self.root))
        self.assertEqual(self.git("diff", "--cached", "--name-only"), "outsider")
        for result in results:
            run = result["run"]
            self.assertTrue(result["closed"])
            history = self.op(run, run + "a", "show", "same")["history"]
            self.assertIn(result["commit"], history[-1]["note"])
            changed = self.git(
                "diff-tree", "--no-commit-id", "-r", "--name-only", result["commit"]
            ).splitlines()
            self.assertEqual(len(changed), 3)
            self.assertTrue(all(f"/runs/{run}/" in p for p in changed))

    @unittest.skipUnless(shutil.which("ssh-keygen"), "needs SSH signing support")
    def test_signed_delivery_with_signature_display(self):
        key = self.root / "test-signing-key"
        subprocess.run(
            ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", key], check=True
        )
        for setting, value in (
            ("gpg.format", "ssh"),
            ("user.signingkey", str(key)),
            ("commit.gpgsign", "true"),
            ("log.showSignature", "true"),
        ):
            self.git("config", "--local", setting, value)
        result = self.finish("one")
        self.assertTrue(result["closed"])
        self.assertIn(
            "gpgsig -----BEGIN SSH SIGNATURE",
            self.git("cat-file", "commit", result["commit"]),
        )
        self.assertEqual(self.git("config", "--local", "log.showSignature"), "true")

    def test_retry(self):
        hook = self.remote / "hooks/pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        with self.assertRaises(subprocess.CalledProcessError):
            self.finish("one")
        self.assertEqual(self.op("one", "onea", "show", "same")["state"], "active")
        with self.assertRaises(ValueError):
            self.op("one", "onea", "release", "same", "1", "oops")
        hook.unlink()
        self.assertTrue(publish.recover(self.root)["closed"])
        self.assertIsNone(publish.recover(self.root))
        self.assertEqual(self.op("one", "onea", "show", "same")["state"], "done")

    def test_boundaries(self):
        for path in ("../../elsewhere", "/tmp", "missing", "link"):
            if path == "link":
                (self.path("one") / "tickets/same/link").symlink_to(
                    self.root / "outsider"
                )
            with self.assertRaises(ValueError):
                publish.publish(
                    self.root, "one", "onea", "Try", key="same", epoch=1, files=[path]
                )
        with self.assertRaises(ValueError):
            publish.publish(
                self.root, "two", "onea", "Try", key="same", epoch=1, files=["proof.md"]
            )
        publish.publish(
            self.root, "one", "onea", "First", key="same", epoch=1, files=["proof.md"]
        )
        self.assertEqual(self.op("one", "onea", "show", "same")["state"], "active")
        self.finish("one")
        self.finish("two", links=["uses=one/same"])
        reports = self.path("two") / "reports"
        reports.mkdir()
        (reports / "audit.md").write_text("summary\n")
        publish.publish(self.root, "two", "twolead", "Report", files=["audit.md"])

    def test_review(self):
        from . import dispatch, reviews

        pin = self.finish("one")["commit"]
        self.op(
            "one",
            "onelead",
            "add",
            "check",
            "--family",
            "CHECK",
            "--seen",
            "1",
            "--question",
            "Exact claim",
            "--test",
            "suggested method",
            "--verifies",
            "same",
        )
        prompt = dispatch.assign(
            self.root, "one", "onelead", "check", lambda r, t, p: p
        )
        self.assertIn("Statement-only CHECK", prompt)
        args = (self.root, "one", "onecheck", "check", 1)
        for command in ("show", "claim"):
            brief = self.op("one", "onecheck", command, "check")
            self.assertEqual(brief["question"], "Exact claim")
            self.assertNotIn("test", brief)
            self.assertNotIn("verifies", brief)
            self.assertNotIn("history", brief)
        with self.assertRaisesRegex(ValueError, "freeze"):
            reviews.checkpoint(*args, "pin", revision=pin)
        with self.assertRaisesRegex(ValueError, "freeze"):
            self.op("one", "onecheck", "checkpoint", "check", "1", "skip")
        reviews.checkpoint(*args, "freeze", exposure="none", test="opposite instance")
        with self.assertRaisesRegex(ValueError, "already"):
            reviews.checkpoint(*args, "freeze", exposure="none", test="overwrite")
        self.assertEqual(
            self.op("one", "onecheck", "show", "check")["verifies"], "same"
        )
        folder = self.path("one") / "tickets/check"
        folder.mkdir()
        (folder / "check.md").write_text("counter-test")

        def verdict():
            return publish.publish(
                self.root,
                "one",
                "onecheck",
                "Checked",
                key="check",
                epoch=1,
                finish=True,
                outcome="confirmed",
                files=["check.md"],
            )

        with self.assertRaisesRegex(ValueError, "pin"):
            verdict()
        with self.assertRaisesRegex(ValueError, "historical source"):
            reviews.checkpoint(*args, "pin", revision=pin, source="unrelated.md")
        reviews.checkpoint(*args, "pin", revision=pin)
        with self.assertRaisesRegex(ValueError, "already"):
            reviews.checkpoint(*args, "pin", revision=pin)
        self.assertTrue(verdict()["closed"])
        record = board.read(self.path("one") / "results/check.json")
        self.assertEqual(record["review"]["freeze"]["test"], "opposite instance")
        self.assertEqual(len(record["review"]["pin"]["files"]), 2)
        self.assertEqual(record["review"]["pin"]["revision"], pin)
        self.assertNotIn("onecheck", str(record))

    def test_registered_handback(self):
        from . import register

        brief = board.plan(self.root, "one", "test")
        path = brief.parents[1] / "OBLIGATIONS.md"
        path.write_text(
            "| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |\n"
            "|---|---|---|---|---|---|---|\n"
            "| cut | One cut? | Local | — | Exact | Compose | [Note](STATE.md) |\n"
            "| all | All cuts? | Open | cut | Fixed tree | Redesign | [Note](STATE.md) |\n"
        )
        spec = board.settings(self.root, "one", "test") / "sprint.json"
        board.save(
            spec, {**board.read(spec), "obligations": {"A": "cut", "CHECK": "all"}}
        )
        with self.assertRaisesRegex(ValueError, "premises"):
            self.finish("one")
        with self.assertRaisesRegex(ValueError, "registered"):
            self.finish("one", obligation="missing", premises="x", gap="y")
        self.finish("one", obligation="all", premises="Exact", gap="Only one tree")
        result = board.read(self.path("one") / "results/same.json")
        self.assertEqual(result["obligation"], "all")
        self.assertEqual(result["gap"], "Only one tree")
        text = path.read_text()
        for bad in ("all", "missing"):
            with self.assertRaises(ValueError):
                register.parse("one", text.replace("| — |", f"| {bad} |"))

    def test_rotating_historical_review(self):
        from . import dashboard, reviews

        brief = board.plan(self.root, "one", "test")
        source = str((brief / "SPRINT.md").relative_to(self.root))
        spec = board.settings(self.root, "one", "test") / "sprint.json"
        board.save(
            spec,
            {
                **board.read(spec),
                "obligations": {"A": "robust", "CHECK": "partition"},
                "review_sources": {"A": [source]},
            },
        )
        (brief.parents[1] / "OBLIGATIONS.md").write_text(
            "| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |\n"
            "|---|---|---|---|---|---|---|\n"
            "| partition | Which partition? | Open | — | TV | Cost | [Note](STATE.md) |\n"
            "| robust | All trees? | Open | — | Fixed width | Growth | [Note](STATE.md) |\n"
        )
        self.op(
            "one",
            "onelead",
            "add",
            "followup",
            "--family",
            "CHECK",
            "--seen",
            "1",
            "--question",
            "All trees?",
            "--test",
            "adverse",
            "--verifies",
            "same",
        )
        self.op("one", "onecheck", "claim", "followup")
        args = (self.root, "one", "onecheck", "followup", 1)
        reviews.checkpoint(*args, "freeze", exposure="none", test="redesign")
        reviews.checkpoint(
            *args, "pin", revision=self.git("rev-parse", "HEAD"), source=source
        )
        data = dashboard.collect(self.root, {"one": board.status(self.root, "one")})
        self.assertEqual(data["runs"][0]["tickets"][1]["obligation"], "robust")
        path = self.path("one") / "tickets/followup"
        path.mkdir()
        (path / "review.md").write_text("one condition remains")
        publish.publish(
            self.root,
            "one",
            "onecheck",
            "Scoped result",
            key="followup",
            epoch=1,
            finish=True,
            outcome="conditional",
            files=["review.md"],
            premises="fixed width",
            gap="growing width",
        )
        record = board.read(self.path("one") / "results/followup.json")
        self.assertEqual(record["obligation"], "robust")
        self.assertEqual(list(record["review"]["pin"]["files"]), [source])
