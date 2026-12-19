"""Small offline publication search tests. No network or full corpus needed."""

from contextlib import ExitStack
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from knowledge import paper_vectors, query, store, vectors


class LiteratureTests(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.root = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        for module in (store, query, paper_vectors, vectors):
            stack.enter_context(patch.object(module, "CACHE", self.root))

    def test_paper_vectors_cover_tail_and_expire_with_snapshot(self):
        try:
            import numpy as np
        except ImportError:
            self.skipTest("optional vector dependencies absent")

        def encode(texts):
            data = np.zeros((len(texts), 256), dtype=np.float32)
            for i, text in enumerate(texts):
                data[i, int("tail" in text or "synonym" in text)] = 1
            return data

        with store.building("papers") as g:
            g.node("arxiv:a", "paper", "A", "example " * 200 + "tail", locator="A")
            g.node("arxiv:b", "paper", "B", "other", locator="B")
        with patch.object(paper_vectors, "encode", encode):
            vectors.build_vectors("papers")
            result = query.search("synonym", sources=["papers"], semantic=True)
            self.assertEqual([r["id"] for r in result["hits"]], ["arxiv:a"])
            self.assertEqual(result["hits"][0]["rank"]["semantic"], 1)
            self.assertFalse(
                query.search("synonym", sources=["papers"], semantic=True, strict=True)[
                    "hits"
                ]
            )
            with store.building("papers") as g:
                g.node("arxiv:b", "paper", "B", "other", locator="B")
            self.assertFalse(
                query.search("synonym", sources=["papers"], semantic=True)["hits"]
            )
