from . import board, dashboard
from .test_board import Fixture


class Portfolio(Fixture):
    def test_earlier_work(self):
        path = "metrics/source file.md"
        (self.root / "metrics").mkdir()
        markdown = "# Earlier work\n\n$E=mc^2$\n\n```python\nprint('</script>')\n```"
        (self.root / path).write_text(markdown)
        spec = board.plan(self.root, "one", "test") / "sprint.json"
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
        self.assertIn("archiveIndex(archived)", page)
        self.assertIn("const archived=treeModel.entries;", page)
        self.assertIn("function proofPathsUI()", page)
        self.assertIn('id="research-program"', page)
        self.assertIn("graphObserver.observe(graph)", page)
        self.assertIn("new ResizeObserver(measureNavigation).observe(atlasNav)", page)
        self.assertIn("All programs", page)
        self.assertIn("Planned sprint", page)
        self.assertIn("Earlier research", page)
        self.assertIn("Interactive sensor example", page)
        self.assertIn("sensorHome()", page)
        self.assertIn("Late null result", page)
        self.assertEqual(page.count("<select"), 1)
