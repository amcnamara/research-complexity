"""Offline coverage of optional pinned artifact retrieval."""

from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import ontology
from knowledge import artifacts, query, store


class ArtifactTests(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        root = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        for module in store, query:
            stack.enter_context(patch.object(module, "CACHE", root))
        stack.enter_context(patch.object(artifacts, "SOURCES", root))
        stack.enter_context(patch.object(artifacts, "PINS", root / "pins.jsonl"))
        self.raw = ("raise AssertionError()\n" * 60 + "hiddenpartitions\n").encode()
        self.item = dict(repo="org/tool", rev="a"*40, title="Fixture", topics="test",
                         related=["arxiv:1234.56789"],
                         files={"case 1.py": hashlib.sha256(self.raw).hexdigest()})
        artifacts.PINS.write_text(json.dumps(self.item))
        self.cache = next(artifacts.sources())[-1]
        self.cache.parent.mkdir()
        self.cache.write_bytes(self.raw)

    def test_offline_retrieval_and_related_paper(self):
        ontology.build(["artifacts"])
        self.assertEqual(ontology.check(["artifacts"], verify=True)["artifacts"]["files"], 1)
        hit = query.search("hiddenpartitions", sources=["public"])["hits"][0]
        self.assertTrue(query.record(hit["id"])["locator"].endswith("/case%201.py#L61-L61"))
        links = list(query.neighbors(self.item["related"][0], "in"))
        self.assertEqual([r["rel"] for r in links], ["related"])
        self.assertTrue(links[0]["src"].endswith(":1"))

    def test_failure_preserves_last_snapshot(self):
        artifacts.build()
        self.cache.write_text("changed")
        with self.assertRaises(ValueError):
            artifacts.build()
        self.assertTrue(query.search("hiddenpartitions", sources=["artifacts"])["hits"])
        self.item["rev"] = "main"
        artifacts.PINS.write_text(json.dumps(self.item))
        with self.assertRaises(ValueError):
            list(artifacts.sources())
        with self.assertRaises(ValueError):
            ontology.check(["artifacts"], verify=True)
