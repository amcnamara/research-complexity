"""Deterministic fixtures for source separation, coverage and offline discovery."""

import importlib.util
import json
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import ontology
from knowledge import scholar, store
from knowledge import scholar_cache as cache
from knowledge import scholar_delta as delta


class RefreshTests(unittest.TestCase):
    def test_paginated_refresh_never_publishes_partial_results(self):
        paper = {"title": "External", "paperId": "a" * 40}
        start = {"offset": 0, "data": [{"citingPaper": paper}], "next": 1}
        end = {"offset": 1, "data": [{"citingPaper": paper}]}
        ident = "arxiv:2408.11778"
        pages = iter([start, end])
        rows = delta.collect(ident, "citations", lambda _: next(pages), lambda _: None)
        self.assertEqual(rows, [paper, paper])
        with self.assertRaises(ValueError):
            delta.collect(ident, "citations", lambda _: start, lambda _: None)
        with tempfile.TemporaryDirectory() as work, patch.object(delta, "HOME", Path(work)):
            with patch.object(delta, "collect", return_value=rows):
                delta.refresh([ident], ["citations"])
            with (
                patch.object(delta, "collect", side_effect=HTTPError("test", 429, "", {}, None)),
                self.assertRaisesRegex(ValueError, "Throttled"),
            ):
                delta.refresh([ident], ["citations"])
            self.assertEqual(next(iter(delta.updates()))["rows"], rows)

    def test_openalex_requires_exact_identifier_or_location(self):
        seed = {"id": "https://openalex.org/W1", "doi": "https://doi.org/10.1000/final"}
        uid = "arxiv:2408.11778"
        with self.assertRaises(ValueError):
            delta.openalex(uid, "citations", lambda _: seed)
        seed["locations"] = [{"landing_page_url": "http://arxiv.org/abs/2408.11778"}]
        page = {
            "meta": {"count": 1},
            "results": [
                {
                    "id": "W2",
                    "doi": "https://doi.org/10.48550/arxiv.2409.11000",
                    "title": "Second",
                    "publication_year": 2024,
                }
            ],
        }
        data = iter([seed, page])
        rows = delta.openalex(uid, "citations", lambda _: next(data), lambda _: None)
        self.assertEqual(rows[0]["externalIds"]["ArXiv"], "2409.11000")
        page["meta"]["count"] = 3
        data = iter([seed, page])
        with self.assertRaises(ValueError):
            delta.openalex(uid, "citations", lambda _: next(data), lambda _: None)

    def test_literal_fulltext(self):
        with tempfile.TemporaryDirectory() as work, patch.object(store, "CACHE", Path(work)):
            with store.building("fulltext") as graph:
                graph.node("page:x:1", "page", "X", "squares that are compatible", locator="x1")
                graph.node("page:x:2", "page", "Y", "compatible squares", locator="x2")
            result = list(scholar.local_matches("compatible squares", 1))
            self.assertEqual(result[0][1], 2)
            self.assertEqual(result[0][2][0]["locator"], "x2")

    def test_explicit_commands(self):
        args = ontology.parser().parse_args(["scholar", "find", "Born machine"])
        self.assertFalse(args.titles)
        self.assertEqual(delta.normalize("arxiv:2408.11778v3"), ("arxiv", "2408.11778"))
        with self.assertRaises(ValueError):
            delta.normalize("arxiv:../test")


@unittest.skipUnless(importlib.util.find_spec("duckdb"), "optional scholar dependency")
class SnapshotTests(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.base = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        stack.enter_context(patch.object(cache, "BASE", self.base))
        stack.enter_context(patch.object(delta, "HOME", self.base))
        self.db = cache.connect()
        self.addCleanup(self.db.close)
        self.db.execute("""
            CREATE TABLE papers(cid INTEGER, paperid VARCHAR, title VARCHAR, year INTEGER,
                                arxiv VARCHAR, doi VARCHAR, authors VARCHAR);
            INSERT INTO papers VALUES
              (1, repeat('a',40), 'Trees', 2021, '2101.01234', '10.1234/seed', 'Lee'),
              (2, repeat('b',40), 'Sensors', 2018, NULL, '10.1234/sensors', 'Gu'),
              (3, repeat('c',40), 'Trees', 2022, NULL, '10.1234/distinct', 'Li');
            CREATE TABLE arxiv AS SELECT '2101.01234' arxiv, 'Trees' title, 'Lee' authors,
                                  '10.1234/seed' doi, 'polynomial cost' abstract;
            CREATE TABLE citations AS SELECT * FROM (VALUES
                (2,1,true,'background',2), (1,3,false,NULL,1), (99,1,false,NULL,1)
                ) t(citing,cited,influential,intents,copies);
            CREATE TABLE abstracts AS SELECT 1 cid, 'polynomial cost' abstract;
            CREATE TABLE crossref AS SELECT '2101.01234' arxiv, '10.1234/biology' doi,
                                      ['mined'] provenance;
        """)

    def test_exact_aliases_and_unknown_endpoints(self):
        ids, rows = scholar.resolve(self.db, "doi:10.1234/SEED", True)
        self.assertEqual(len(rows), 2)
        self.assertIn(("cid", "1"), ids)
        self.assertNotIn(("cid", "3"), ids)
        incoming = dict(scholar.links(self.db, ids, "citations"))
        self.assertEqual([r["cid"] for r in incoming["S2AG"]], [2, 99])
        self.assertEqual(incoming["Crossref"][0]["provenance"], ["mined"])
        outgoing = dict(scholar.links(self.db, ids, "references"))
        self.assertEqual(outgoing["S2AG"][0]["cid"], 3)
        self.assertEqual(outgoing["Crossref"], [])

    def test_repeated_edges_across_partitions_keep_multiplicity(self):
        parts = []
        for name in ("one.parquet", "two.parquet"):
            dst = self.base / name
            self.db.execute(
                """COPY (SELECT 1 AS citing, i AS cited, false AS influential,
                             'background' AS intents FROM range(64) t(i)) TO ? (FORMAT PARQUET)""",
                [str(dst)],
            )
            parts.append({"file": name})
        with patch.object(cache, "SOURCE_EDGES", 128), patch.object(cache, "reserve"):
            packed = cache.pack_citations(self.db, self.base, parts)
        self.assertEqual(sum(p["rows"] for p in packed), 64)
        self.assertTrue(all(p["source_rows"] == 2 for p in packed))

    def test_terms_span_subject_title_and_abstract(self):
        counts = {k: n for k, n, _ in scholar.text_matches(self.db, "trees polynomial", True)}
        self.assertEqual([counts[k] for k in ("arxiv.abstract", "abstracts.abstract")], [1, 1])
        hits = list(scholar.text_matches(self.db, "trees", limit=1))
        self.assertEqual(hits[1][1], 2)
        self.assertEqual(len(hits[1][2]), 1)
        hits = list(scholar.text_matches(self.db, "trees", author="lee"))
        self.assertEqual(hits[1][1], 1)

    def test_missing_or_corrupt_snapshot_is_never_accepted(self):
        root = self.base / "citations"
        root.mkdir()
        src, dst = self.base / "a.parquet", root / "b.parquet"
        self.db.execute("COPY citations TO ? (FORMAT PARQUET)", [str(src)])
        part = cache.compact(self.db, "citations", src, dst)
        cache.atomic_json(root / "manifest.json", [part])
        with self.assertRaises(ValueError):
            cache.inspect("citations")
        with patch.dict(cache.COUNTS, citations=3):
            self.assertEqual(cache.inspect("citations", True), [str(dst)])
            dst.write_bytes(b"x" * part["bytes"])
            with self.assertRaises(ValueError):
                cache.inspect("citations", True)

    def test_arxiv_overlay_is_versioned_atomic_and_repeatable(self):
        from knowledge import scholar_arxiv as feed

        root = self.base / "arxiv"
        root.mkdir()
        raw = self.base / "raw.jsonl"
        row = {
            "id": "2101.01234",
            "title": "Old title",
            "authors": "Lee",
            "update_date": "2026-01-01",
            "versions": [{"version": "v1"}],
        }
        raw.write_text(json.dumps(row) + "\n")
        part = cache.compact(self.db, "arxiv", raw, root / "a.parquet")
        cache.atomic_json(root / "manifest.json", [part])
        row.update(title="New", versions=[{"version": "v2"}], update_date="2026-12-12")
        with (
            patch.dict(cache.COUNTS, arxiv=1),
            patch.object(cache, "reserve"),
            patch.object(feed, "harvest", return_value=[row]),
            patch.object(feed, "BASE_DATE", "2001-01-01"),
        ):
            feed.update("2002-01-01")
            feed.update("2002-01-01")
            self.assertEqual(feed.overlay()["rows"], 1)
            self.assertEqual(feed.version("2101.01234"), 2)
            self.assertEqual(feed.version("2101.01234", 4), 4)
            with (
                patch.object(feed, "harvest", side_effect=ValueError("bad page")),
                self.assertRaises(ValueError),
            ):
                feed.update("2002-01-02")
            self.assertEqual(feed.overlay()["through"], "2002-01-01")

    def test_archive_rejects_repeated_resumption_token(self):
        import xml.etree.ElementTree as ET

        from knowledge import scholar_arxiv as feed

        page = ET.fromstring("""<OAI-PMH><ListRecords><record>
            <header><identifier>oai:arXiv.org:2101.01234</identifier>
            <datestamp>2026-12-12</datestamp></header>
            <metadata><arXivRaw><id>2101.01234</id><title>Paper</title>
            <version version="v1"/></arXivRaw></metadata></record>
            <resumptionToken>next</resumptionToken></ListRecords></OAI-PMH>""")
        with self.assertRaisesRegex(ValueError, "Repeated"):
            list(feed.harvest("2026-12-11", "2026-12-13", lambda _: page, lambda _: None))
