import base64
import gzip
import json
import unittest
from pathlib import Path

from . import board, dashboard, dashboard_history
from .test_board import Fixture


class Archive(unittest.TestCase):
    def test_program_lifecycle_uses_the_actual_run_phase(self):
        for status, expected in [("accepting", "active"), ("draining", "active"),
                                 ("stopped", "paused"), ("blocked", "paused"), ("ended", "paused")]:
            runs = [{"status": status, "run": "trial"}]
            self.assertEqual(dashboard.program_status({}, runs), expected)
        self.assertEqual(dashboard.program_status({}, [{"status": "planned", "run": ""}]), "planned")
        for label in ("archived", "stopped"):
            program = {"status": label}
            for phase in ("ended", "blocked", "stopped"):
                history = [{"status": phase, "run": "trial"}]
                self.assertEqual(dashboard.program_status(program, history), label)
                for live in ("accepting", "draining"):
                    self.assertEqual(dashboard.program_status(program, history + [{"status": live}]), "active")

    def test_all_legacy_evidence_has_a_program_and_sprint(self):
        root = Path(dashboard.__file__).resolve().parents[1]
        packed = (root / "graph/research-tree.html").read_bytes().split(b'id="metapack">', 1)[1]
        notes = [(str(f.relative_to(root)), "") for f in (root / "metrics").rglob("*.md")]
        families = dashboard.catalogue(root)
        history = dashboard_history.load_history(packed, families, notes)
        sprints = {s["id"]: s for p in history for s in p["sprints"]}
        meta = json.loads(gzip.decompress(base64.b64decode(packed.split(b"</script>", 1)[0])))
        self.assertCountEqual([i for s in sprints.values() for i in s["cases"]],
                              [case["id"] for case in meta["entries"]])
        self.assertEqual({int(i.split(".")[0][1:]) for i in sprints["iterations"]["cases"]},
                         set(range(1, 38)))
        decisions = [i for s in sprints.values() for i in s["decisions"]]
        self.assertEqual(len(decisions), len(set(decisions)))
        self.assertEqual(len(decisions), 3543)
        sampling = sprints["dec19-rp-sampling"]
        self.assertEqual((sampling["status"], sampling["blocker"]), ("blocked", "model-guardrails"))
        for field in ("cases", "decisions", "notes", "families"):
            self.assertFalse(sampling[field])
        self.assertIn("physical-notebooks", sprints["physical-models"]["decisions"])
        self.assertEqual({i for s in sprints.values() for i in s["families"]}, set(range(len(families))))
        reports = [i for s in sprints.values() for i in s["notes"]]
        self.assertEqual(len(reports), len(set(reports)))
        self.assertTrue({p for p, _ in notes}.issubset(reports))
        for sprint in sprints.values():
            for path in sprint.get("reports", []):
                self.assertIn(path, sprint["notes"])
                self.assertTrue((root / path).is_file(), path)
            for path in sprint.get("links", {}).values():
                if path.startswith("#decision/"):
                    self.assertIn(path.split("/")[1], decisions)
                elif not path.startswith("#"):
                    self.assertTrue((root / path).is_file(), path)


class Portfolio(Fixture):
    def test_refresh_preserves_published_dates_and_counts_new_activity(self):
        self.issue("one")
        self.op("one", "onea", "claim", "same")
        for name in ("one", "two"):
            folder = board.plan(self.root, name, "test") / "runs" / name
            board.save(folder / "status.json", board.status(self.root, name, self.start + 5))
        self.op("one", "onea", "checkpoint", "same", "1", "progress", offset=10)
        live = {name: board.status(self.root, name, self.start + 60) for name in ("one", "two")}
        runs = {r["run"]: r for r in dashboard.collect(self.root, live)["runs"]}
        self.assertEqual(runs["one"]["updated"], live["one"]["tickets"][0]["checkpoint_at"])
        self.assertEqual(runs["two"]["updated"], board.status(self.root, "two", self.start + 5)["as_of"])
        self.assertNotEqual(runs["two"]["updated"], live["two"]["as_of"])

    def test_published_runs_cannot_disappear_with_missing_settings(self):
        for run in ("one", "two"):
            folder = board.plan(self.root, run, "test") / "runs" / run
            board.save(folder / "status.json", board.status(self.root, run))
        self.assertEqual(len(dashboard.collect(self.root)["runs"]), 2)
        board.settings(self.root, "one", "test").joinpath("sprint.json").unlink()
        settings = board.settings(self.root, "two", "test")
        (settings.parents[1] / "program.json").unlink()
        with self.assertRaisesRegex(ValueError, "programs/one/sprints/test, programs/two/sprints/test"):
            dashboard.collect(self.root)

    def test_description_is_distinct_from_the_review_statement(self):
        self.issue("one")
        statement = "For every input, " + "check the full bound. " * 20
        description = r"Can $P(x)=\sum_j f_j(x)^2$ hold exactly?"

        def assign(text):
            return self.op(
                "one", "onelead", "add", "review", "--family", "CHECK",
                "--verifies", "same", "--seen", "1", "--description", text,
                "--question", statement, "--test", "private test",
            )

        for invalid in ("a" * 221, "first line\nsecond line"):
            with self.assertRaisesRegex(ValueError, "description"):
                assign(invalid)
        assign(description)
        for action in ("show", "claim"):
            review = self.op("one", "onecheck", action, "review")
            self.assertEqual(review["question"], statement.strip())
            self.assertNotIn("description", review)
            self.assertNotIn(description, str(review))
        live = board.status(self.root, "one", self.start)
        self.assertEqual(live["tickets"][-1]["description"], description)
        folder = board.plan(self.root, "one", "test") / "runs/one"
        board.save(folder / "status.json", live)
        for source in (None, {"one": live}):
            data = dashboard.collect(self.root, source)
            row = next(r for r in data["runs"] if r["run"] == "one")["tickets"][-1]
            self.assertEqual(row["question"], statement.strip())
            self.assertEqual(row["description"], description)
        self.assertNotIn("description", live["tickets"][0])
        self.assertNotIn("basis", live["tickets"][-1])

    def test_tree_backfill(self):
        root = Path(dashboard.__file__).resolve().parents[1]
        overrides = dashboard.read(root / "research/dashboard.descriptions.json")
        rows = {
            t["key"]: t for run in dashboard.collect(root)["runs"]
            for t in run["tickets"]
        }
        for field, group in (("description", "descriptions"), ("label", "labels")):
            for key, text in overrides[group].items():
                with self.subTest(ticket=key):
                    self.assertEqual(rows[key][field], text)
                    self.assertTrue(0 < len(text) <= 220)
                    self.assertEqual(len(text.splitlines()), 1)
        by_run = {r["run"]: r for r in dashboard.collect(root)["runs"]}
        for key, text in overrides["progress"].items():
            self.assertEqual(by_run[key]["progress"], text)
            self.assertTrue(any(p.endswith("-closeout.md") for p in by_run[key]["reports"]))
            self.assertLessEqual(len(text), 220)
        example = rows["rep-dec25/cr-contrast-review"]
        self.assertIn(r"$P(x)=\sum_j f_j(x)^2$", example["description"])
        self.assertIn("$1+2^{-32}$", example["description"])
        self.assertIn("P(x)=sum_j f_j(x)^2", example["question"])
        self.assertIn("1+2^(-32)", example["question"])
        self.assertIn(r"$P(x)=\sum_j f_j(x)^2$", example["displayQuestion"])
        self.assertIn("$(1+2^{-32})$", example["displayQuestion"])

        for key, formulas in overrides["assignmentMath"].items():
            with self.subTest(ticket=key):
                row = rows[key]
                for original, replacement in formulas.items():
                    self.assertIn(original, row["question"])
                    self.assertIn(replacement, row["displayQuestion"])
                    self.assertGreaterEqual(replacement.count("$"), 2)
                    self.assertEqual(replacement.count("$") % 2, 0)
        timing = rows["rep-dec25/cr-paired-chain"]
        self.assertIn("M=((1,1),(1,2))", timing["question"])
        self.assertIn(r"$M=\begin{pmatrix}1&1\\1&2\end{pmatrix}$", timing["displayQuestion"])
        self.assertIn("$u_{ia}^2+v_{ia}^2$", timing["displayQuestion"])
        self.assertIn("state $a$. Sum", timing["displayQuestion"])
        self.assertIn("as a sum", timing["displayQuestion"])

    def test_assignment_math_preserves_existing_markup_and_word_boundaries(self):
        formulas = {"n": "$n$", "n^2": "$n^{2}$"}
        self.assertEqual(
            dashboard.assignment_text("In n^2 steps on n bits.", formulas),
            "In $n^{2}$ steps on $n$ bits.",
        )
        for text in (r"Use $n^2$.", r"Use \(n^2\).", r"Use \[n^2\]."):
            self.assertEqual(dashboard.assignment_text(text, formulas), text)

    def test_published_highlights(self):
        from graph.update_research_tree import read_model

        root = Path(dashboard.__file__).resolve().parents[1]
        notes = {}
        rows = dashboard.highlights(root, notes)
        self.assertEqual([i for i, row in enumerate(rows) if row.get("featured")], [0, 1, 2, 3, 4])
        self.assertTrue(any(row.get("starred") for row in rows[5:]))
        model = read_model((root / "graph/research-tree.html").read_text())
        decisions = {e["id"] for e in model["entries"]}
        for row in rows:
            with self.subTest(result=row["id"]):
                if "decision" in row:
                    self.assertIn(row["decision"], decisions)
                for path in row["files"].values():
                    if path.endswith(".md"):
                        self.assertTrue(notes[path].strip())
                if "paper" in row:
                    with (root / row["paper"]).open("rb") as paper:
                        self.assertEqual(paper.read(5), b"%PDF-")

    def test_highlight_validation(self):
        path = self.root / "research/dashboard.highlights.json"
        path.parent.mkdir(exist_ok=True)
        template = Path(dashboard.__file__).with_name(path.name)
        row = next(r for r in json.loads(template.read_text()) if r.get("decision"))
        for key in ("paper", "draft"):
            row.pop(key, None)
        row["files"] = {"Proof": "note.md"}
        (self.root / "note.md").write_text("# Proof")
        path.write_text(json.dumps([row]))
        notes = {}
        self.assertEqual(dashboard.highlights(self.root, notes), [row])
        self.assertEqual(notes, {"note.md": "# Proof"})
        for rows in (
            [row, row],
            [{**row, "files": {"Proof": "missing.md"}}],
            [{**row, "paper": "preprints/local.tex"}],
            [{**row, "draft": "provisional"}],
            [{**row, "ticket": "test/unknown"}],
            [{**row, "featured": "true"}],
            [{**row, "starred": "true"}],
            [{**row, "question": ["Source", "javascript:void(0)"]}],
        ):
            path.write_text(json.dumps(rows))
            with self.assertRaises(ValueError):
                dashboard.highlights(self.root, {})

    def test_review_ticket_and_manuscript_status_are_independent(self):
        manifest = self.root / "research/dashboard.highlights.json"
        manifest.parent.mkdir(exist_ok=True)
        row = json.loads(Path(dashboard.__file__).with_name(manifest.name).read_text())[0]
        row.pop("decision", None)
        row.update(ticket="trial/checked", files={"Proof": "proof.md"},
                   paper="preprints/draft.pdf", featured=True)
        (self.root / "proof.md").write_text("# Evidence")
        pdf = self.root / row["paper"]
        pdf.parent.mkdir()
        pdf.write_bytes(b"%PDF-")

        def load():
            manifest.write_text(json.dumps([row]))
            return dashboard.highlights(self.root, {}, ticket_keys={"trial/checked"})

        with self.assertRaisesRegex(ValueError, "attribution review"):
            load()
        for stage in ("provisional", "attribution"):
            row["draft"] = stage
            self.assertEqual(load(), [row])
        row.pop("draft")
        row["files"]["Attribution review"] = "proof.md"
        self.assertEqual(load(), [row])
        row["ticket"] = "trial/absent"
        with self.assertRaisesRegex(ValueError, "Unknown ticket"):
            load()

    def test_earlier_work(self):
        path = "metrics/source file.md"
        (self.root / "metrics").mkdir()
        markdown = "# Earlier work\n\n$E=mc^2$\n\n```python\nprint('</script>')\n```"
        (self.root / path).write_text(markdown)
        spec = board.settings(self.root, "one", "test") / "sprint.json"
        board.save(
            spec,
            {
                **board.read(spec),
                "starting_points": {
                    "A": {"Source": path},
                    "CHECK": {"Same": path, "PDF": "test.pdf"},
                },
            },
        )
        data = dashboard.collect(self.root)
        self.assertEqual(
            dashboard.earlier_work(self.root, data["runs"]), {path: markdown}
        )
        page = self.root / "site.html"
        dashboard.render(
            self.root, page, repo="https://github.com/example/project/blob/abc123"
        )
        script = page.read_bytes().rsplit(b'<script>\n"use strict";', 1)[-1].decode()
        self.assertIn('"revision":"abc123"', script)
        self.assertIn("markdownUI(library.earlier[path]", script)
        self.assertIn("View on GitHub", script)
        self.assertEqual(script.count("</script>"), 1)
        self.assertEqual(script.count("$E=mc^2$"), 1)
        with self.assertRaises(ValueError):
            dashboard.earlier_work(
                self.root, [{"tickets": [{"basis": {"Unsafe": "../outside.md"}}]}]
            )

    def test_claim_paths_and_review_changes(self):
        from hashlib import sha256

        program = self.root / "programs/one"
        (program / "OBLIGATIONS.md").write_text(
            "| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |\n"
            "|---|---|---|---|---|---|---|\n"
            "| cut | One cut? | Local | — | Exact | Compose | [Note](STATE.md) |\n"
        )
        source = program / "STATE.md"
        source.write_text("Original statement")
        self.issue("one")
        status = board.status(self.root, "one", self.start)
        status["tickets"][0]["state"] = "done"
        folder = program / "sprints/test/runs/one"
        board.save(folder / "status.json", status)
        record = {
            "obligation": "cut",
            "outcome": "confirmed",
            "review": {
                "freeze": {"exposure": "none", "test": "contrast"},
                "pin": {
                    "revision": "a" * 40,
                    "files": {
                        "programs/one/STATE.md": sha256(source.read_bytes()).hexdigest()
                    },
                },
            },
        }
        board.save(folder / "results/same.json", record)

        def ticket():
            data = dashboard.collect(self.root)
            self.assertEqual(data["programs"][0]["claims"]["cut"]["gap"], "Compose")
            return data["runs"][0]["tickets"][0]

        self.assertIsNone(ticket()["warning"])
        source.write_text("Changed assumptions")
        self.assertEqual(ticket()["warning"], "stale")
        self.assertEqual(ticket()["outcome"], "confirmed")
        source.unlink()
        self.assertEqual(ticket()["warning"], "stale")

    def test_scope_and_privacy(self):
        metrics = self.root / "metrics"
        metrics.mkdir()
        (metrics / "late.md").write_text("# Late null result\n")
        self.issue("one")
        self.op("one", "onea", "claim", "same")
        self.op("one", "onea", "checkpoint", "same", "1", "private-notes")
        live = board.status(self.root, "one", self.start)
        path = self.root / "site" / "dashboard.html"
        dashboard.render(self.root, path, live={"one": live})
        content = (
            path.read_bytes()
            .rsplit(b"const library=", 1)[-1]
            .split(b";\n", 1)[0]
            .decode()
        )
        with path.open("rb") as source:
            head = bytearray()
            for line in source:
                if line.startswith(b"<nav"):
                    nav = line
                    break
                head.extend(line)
            else:
                self.fail("missing atlas navigation")
        self.assertIn(b"scroll-padding-top:calc(var(--atlas-nav-height", head)
        self.assertIn(b'nav[aria-label="Atlas navigation"]{position:sticky;top:0', head)
        self.assertIn(b'href="#tree"', nav)
        self.assertIn(b'href="#highlights"', nav)
        self.assertNotIn(b'href="#sensor"', nav)
        self.assertIn("one/same", content)
        self.assertNotIn("onelead", content)
        self.assertNotIn("private-notes", content)
        self.assertNotIn("onea", content)
        self.assertNotIn("one/same", str(dashboard.collect(self.root)))
        folder = board.plan(self.root, "one", "test") / "runs/one"
        board.save(folder / "status.json", live)
        board.save(
            folder / "results/same.json",
            {"summary": "</script>", "links": ["uses=two/original"]},
        )
        self.assertNotIn("uses=two/original", str(dashboard.collect(self.root)))
        live["tickets"][0]["state"] = "done"
        board.save(folder / "status.json", live)
        dashboard.render(self.root, path, repo="https://example.org/repo/blob/hash")
        page = path.read_bytes().rsplit(b'<script>\n"use strict";', 1)[-1].decode()
        self.assertIn("uses=two/original", page)
        self.assertIn("repo/blob/hash/", page)
        self.assertEqual(page.count("</script>"), 1)
        self.assertIn("archiveIndex(p,sprint,reports)", page)
        self.assertIn("archiveOwners.get('decision/'+e.id)", page)
        self.assertIn("function proofPathsUI(id)", page)
        self.assertIn('id="research-program"', page)
        self.assertNotIn("graphObserver", page)
        self.assertNotIn("connectionsHome", page)
        self.assertNotIn("In focus", page)
        self.assertIn("new ResizeObserver(measureNavigation).observe(atlasNav)", page)
        self.assertIn("All programs", page)
        self.assertIn("Planned sprint", page)
        self.assertIn("Historical directions and sources", page)
        self.assertIn("Interactive sensor example", page)
        self.assertIn("sensorHome()", page)
        self.assertIn("Late null result", page)
        self.assertNotIn('id="branch-picker"', page)
