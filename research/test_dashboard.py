from . import board, dashboard
from .test_board import Fixture


class Portfolio(Fixture):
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
        self.assertIn("All programs", page)
        self.assertIn("Late null result", page)
        self.assertEqual(page.count("<select"), 1)
