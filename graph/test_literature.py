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

    def test_exact_spelling_groups_without_fuzzy_matching(self):
        from knowledge.spelling import normalize
        from knowledge.literature import scope
        import search_archive

        self.assertEqual(normalize("derandomised colouring neighbour fibres"),
                         "derandomized coloring neighbor fibers")
        self.assertEqual(normalize("x-y non-abelian"),"x-y non-abelian")
        self.assertEqual(scope("non‑uniform non-constructive"),scope("nonuniform nonconstructive"))
        self.assertEqual(search_archive.query_expression("colour non-uniform"),
                         search_archive.query_expression("color nonuniform"))
        self.assertTrue(query.match_scope({"scope":{"uniformity":["nonuniform"]}},{"uniformity":"non-uniform"}))
        self.assertFalse(query.match_scope({"scope":{"uniformity":["non-uniform"]}},{"uniformity":"uniform"}))
        with store.building("papers") as g:
            for i,title in enumerate(["Nonuniform coloring","Non-uniform colouring","Uniform coloring",
                                      "Colouring non adjacent uniform"]):
                g.node("arxiv:"+str(i),"paper",title,locator=title)
        def ids(q,**kw):
            return [r["id"] for r in query.search(q,sources=["papers"],**kw)["hits"]]
        self.assertEqual(ids("nonuniform coloring"),ids("non-uniform colouring"))
        self.assertEqual(set(ids("non‑uniform colouring")),{"arxiv:0","arxiv:1"})
        self.assertEqual(ids("nonuniform coloring",strict=True),["arxiv:0"])
        self.assertFalse(ids("coluor"))
        self.assertFalse(ids("nonuniformityy"))
        with store.building("reading") as g:
            g.node("page:P:1","page","Paper","a colour argument",locator="P",paper="arxiv:1")
        hit=query.search("color",sources=["reading"])["hits"][0]
        self.assertIn("colour",hit["passage"])

    def test_lean_diversity_and_unchanged_types(self):
        with store.building("local") as g:
            for name in ("A:1","A:2","B:1"):
                g.node("lean:"+name,"lean","Colour","∀ x, Colour x",locator=name.replace(":","#L"))
        results=query.search("color",kinds=["lean"])["hits"]
        self.assertEqual([r["id"] for r in results],["lean:A:1","lean:B:1"])
        self.assertEqual(results[0]["related_hits"][0]["id"],"lean:A:2")
        self.assertEqual(len(query.search("color",kinds=["lean"],grouped=False)["hits"]),3)
        self.assertFalse(query.search("color",type_text="Color x")["hits"])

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

    def test_query_variants_and_strict_mode(self):
        with store.building("papers") as g:
            g.node("arxiv:a", "paper", "Low degree proof", locator="A")
            g.node("arxiv:b", "paper", "Unique neighbor expansion", locator="B")
            g.node("arxiv:c", "paper", "Boundary expansion", locator="C")
        question = "Low degree proof using boundary expansion"
        hits = query.search(question, sources=["papers"])
        self.assertEqual(
            {r["id"] for r in hits["hits"]}, {"arxiv:a", "arxiv:b", "arxiv:c"}
        )
        self.assertTrue(all("alternate" in r["rank"] for r in hits["hits"]))
        self.assertLessEqual(len(hits["attempts"]["papers"]), 10)
        self.assertFalse(
            query.search(question, sources=["papers"], strict=True)["hits"]
        )
        self.assertFalse(
            query.search(question, sources=["papers"], status="withdrawn")["hits"]
        )
        self.assertFalse(
            query.search(question, sources=["papers"], kinds=["page"])["hits"]
        )
        results = query.search("boundary expansion", sources=["papers"])["hits"]
        self.assertEqual([row["id"] for row in results], ["arxiv:c", "arxiv:b"])
        self.assertEqual(results[1]["rank"]["alternate"]["kind"], "related terminology")

    def test_interior_qualifier_and_nonpublication_search(self):
        with store.building("papers") as g:
            g.node("arxiv:one", "paper", "Matching selectors", locator="X")
        self.assertEqual(
            len(
                query.search("matching deterministic selectors", sources=["papers"])[
                    "hits"
                ]
            ),
            1,
        )
        with store.building("local") as g:
            g.node("note", "note", "Matching selectors", locator="X")
        self.assertEqual(
            query.search("matching deterministic selectors")["attempts"], {}
        )
        self.assertFalse(
            query.search("matching deterministic selectors", strict=True)["hits"]
        )

    def test_group_by_paper_and_doi_before_cutoff(self):
        with store.building("papers") as g:
            g.node(
                "arxiv:one",
                "paper",
                "Matching",
                locator="S",
                doi="10.1234/demo",
                status="disputed",
            )
            g.node("arxiv:two", "paper", "Matching", locator="T")
        with store.building("reading") as g:
            for i in range(3):
                g.node(
                    f"page:{i}", "page", "Matching", paper="arxiv:one", locator=str(i)
                )
        with store.building("doi") as g:
            g.node("doi:10.1234/demo", "paper", "Matching", locator="D")
        results = query.search("matching", sources=["public"], limit=2)["hits"]
        self.assertEqual(len(results), 2)
        grouped = next(row for row in results if row.get("related_hits"))
        self.assertEqual(len(grouped["related_hits"]), 4)
        self.assertIn("disputed", grouped["scope_warnings"])
        self.assertEqual(
            len(query.search("matching", sources=["public"], grouped=False)["hits"]), 6
        )
        self.assertEqual(
            len(query.search("matching", sources=["public"], strict=True)["hits"]), 6
        )

    def test_snippet_cautions_are_soft_and_name_the_conflict(self):
        with store.building("papers") as g:
            g.node(
                "arxiv:one",
                "paper",
                "Matching algorithms",
                "A nonuniform randomized algorithm over characteristic other than two",
                locator="A",
            )
            g.node(
                "arxiv:two",
                "paper",
                "Matching algorithms",
                "A uniform deterministic algorithm over characteristic two",
                locator="B",
            )
        rows = query.search(
            "uniform deterministic matching algorithms", sources=["papers"]
        )["hits"]
        self.assertEqual(rows[0]["id"], "arxiv:two")
        self.assertNotIn("scope_warnings", rows[0])
        self.assertIn("nonuniform", " ".join(rows[1]["scope_warnings"]))
        self.assertIn("randomized", " ".join(rows[1]["scope_warnings"]))
        rows = query.search(
            "matching algorithms over characteristic two", sources=["papers"]
        )["hits"]
        self.assertIn("field", " ".join(rows[1]["scope_warnings"]))

    def test_fulltext_is_explicit_versioned_and_atomic(self):
        from knowledge import papers, sources, scholar_cache
        from subprocess import CompletedProcess
        from unittest.mock import Mock

        with store.building("papers") as g:
            for uid in ("1810.08668", "2609.05122", "1112.0790"):
                g.node("arxiv:" + uid, "paper", "Example", locator="ignored", version=2)

        def fetch(url, path, **kwargs):
            self.assertTrue(url.startswith("https://arxiv.org/pdf/"))
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"%PDF-stub")

        download = Mock(side_effect=fetch)
        body = (
            b"preface\f"
            + b"filler " * 300
            + b" Lemma 5. Secret attribution arXiv:1204.4619"
        )
        with (
            patch.object(papers, "SOURCES", self.root),
            patch.object(scholar_cache, "BASE", self.root / "scholar"),
            patch.object(sources, "download", download),
            patch("time.sleep"),
            patch(
                "subprocess.run", return_value=CompletedProcess([], 0, stdout=body)
            ) as convert,
        ):
            with self.assertRaises(ValueError):
                papers.cache_papers(["arxiv:../../x"])
            self.assertFalse(download.called)
            first = "arxiv:1810.08668"
            data = papers.cache_papers([first])
            self.assertEqual(data[first]["url"], "https://arxiv.org/pdf/1810.08668v2")
            self.assertEqual(data, papers.cache_papers([first]))
            self.assertEqual(download.call_count, 1)
            self.assertEqual(convert.call_count, 1)
            papers.cache_papers(["arxiv:2609.05122"])
            found = query.search("secret attribution", sources=["fulltext"])
            self.assertEqual(len(found["hits"]), 2)
            for hit in found["hits"]:
                self.assertIn("Secret attribution", hit["passage"])
                self.assertEqual(query.record(hit["id"])["meta"]["page"], 2)
            self.assertEqual(
                list(query.neighbors(first, relations=["references"]))[0]["grade"],
                "inferred",
            )
            convert.return_value = CompletedProcess([], 0, stdout=b"")
            with self.assertRaises(ValueError):
                papers.cache_papers(["arxiv:1112.0790"])
            self.assertEqual(
                len(query.search("secret attribution", sources=["fulltext"])["hits"]), 2
            )
