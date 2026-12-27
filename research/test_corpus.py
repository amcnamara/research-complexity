import hashlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import call, patch

from . import corpus
from .test_board import Fixture


class SharedCorpus(Fixture):
    def test_review_digest_uses_only_published_bytes(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "graph"))
        self.addCleanup(sys.path.pop, 0)
        from knowledge import programs

        files = {"one/p.lean": "∀ x\r\n", "one/empty.md": ""}
        with patch.object(programs.cat, "git") as git:
            for name, text in files.items():
                self.assertEqual(
                    programs._source_digest("rev", files, "programs/" + name),
                    hashlib.sha256(text.encode()).hexdigest(),
                )
            git.assert_not_called()
            for path in ("metrics/one/p.lean", "programs/one/run.sh"):
                git.reset_mock()
                git.side_effect = [b"entry", b"other bytes"]
                self.assertEqual(
                    programs._source_digest("rev", files, path),
                    hashlib.sha256(b"other bytes").hexdigest(),
                )
                self.assertEqual(
                    git.call_args_list,
                    [call("ls-tree", "rev", "--", path), call("show", "rev:" + path)],
                )
            git.side_effect = [b""]
            self.assertIsNone(programs._source_digest("rev", files, "programs/gone.md"))

    def test_queue(self):
        def add(run):
            return corpus.request(
                self.root, run, run + "a", "openalex", "arXiv:1234.56789v2"
            )

        with ThreadPoolExecutor(2) as pool:
            self.assertEqual(list(pool.map(add, ["one", "two"])), [1, 1])
        self.assertEqual(
            set(corpus.jobs(self.root)[0]["requested_by"].split(",")),
            {"one/A", "two/A"},
        )

        def fail(*args):
            raise ValueError("429")

        corpus.drain(self.root, worker=fail)
        self.assertEqual(corpus.jobs(self.root)[0]["status"], "failed")
        calls = []
        corpus.request(self.root, "two", "twoa", "openalex", "arxiv:1234.56789", True)
        with ThreadPoolExecutor(2) as pool:
            list(
                pool.map(
                    lambda _: corpus.drain(
                        self.root, worker=lambda r, j: calls.append(j["uid"])
                    ),
                    [1, 2],
                )
            )
        self.assertEqual(calls, ["arxiv:1234.56789"])
        self.assertEqual(corpus.jobs(self.root)[0]["status"], "done")

    def test_leads(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "graph"))
        self.addCleanup(sys.path.pop, 0)
        from knowledge import programs, store

        self.issue("one")
        prefix = "two/sprints/test/runs/two/"
        files = {
            "two/OBLIGATIONS.md": (
                "| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |\n"
                "|---|---|---|---|---|---|---|\n"
                "| cut | One cut? | Local | — | Exact | Compose | [Note](STATE.md) |\n"
                "| all | All cuts? | Open | cut | Fixed tree | Redesign | [Note](STATE.md) |\n"
            ),
            prefix + "status.json": json.dumps(
                {
                    "status": "accepting",
                    "tickets": [
                        {
                            "id": "same",
                            "question": "similar question",
                            "test": "test",
                            "state": "done",
                            "family": "A",
                            "verifies": None,
                        }
                    ],
                }
            ),
            prefix + "results/same.json": json.dumps(
                {
                    "program": "two",
                    "sprint": "test",
                    "run": "two",
                    "id": "same",
                    "outcome": "confirmed",
                    "obligation": "all",
                    "review": {"pin": {"files": {"proof.md": "outdated"}}},
                    "evidence": ["proof.md"],
                    "links": ["uses=one/other"],
                }
            ),
        }
        with store.building(
            "programs", self.root / ".research-cache/programs.sqlite"
        ) as graph:
            programs.index(graph, files)
            self.assertEqual(
                graph.db.execute(
                    "SELECT status FROM nodes WHERE id='sprint:two:same'"
                ).fetchone()[0],
                "stale",
            )
            edges = graph.db.execute(
                "SELECT rel,dst FROM edges WHERE rel IN ('addresses','needs_input','discharges')"
            ).fetchall()
            self.assertEqual(
                set(map(tuple, edges)),
                {
                    ("addresses", "program:two:claim:all"),
                    ("needs_input", "program:two:claim:cut"),
                },
            )
            self.assertEqual(
                graph.db.execute("SELECT dst FROM edges WHERE rel='uses'").fetchone()[
                    0
                ],
                "sprint:one:other",
            )
        self.assertEqual(
            corpus.leads(self.root, "one")[0]["candidate"], "sprint:two:same"
        )
