"""Regression checks with small snapshots. No board, network or model required."""

from contextlib import closing
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from knowledge import annotations as ann, blind, query, store, transfer
from knowledge.local import infer


class TransferTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for module in (query, store):
            context = patch.object(module, "CACHE", self.root)
            context.start()
            self.addCleanup(context.stop)
        with store.building("local") as g:
            for uid, kind, state, scope in (
                ("goal:Z=W", "goal", "open", {}),
                ("route:r", "route", "candidate", {}),
                (
                    "claim:MAKE",
                    "claim",
                    "open",
                    dict(
                        uniformity=["uniform"],
                        access=["public"],
                        model=["classical"],
                        role="produces",
                        output="reader",
                    ),
                ),
                ("claim:USE", "claim", "reviewed", dict(role="consumes")),
                ("claim:EXT", "claim", "external", {}),
                (
                    "result:DIFF",
                    "result",
                    "restricted",
                    dict(
                        uniformity=["non-uniform"],
                        model=["quantum"],
                        access=["supplied-layout"],
                        output="reader",
                    ),
                ),
                (
                    "result:FIT",
                    "result",
                    "argued",
                    dict(
                        uniformity=["uniform"],
                        model=["classical"],
                        access=["public"],
                        role="produces",
                        output="reader",
                    ),
                ),
                ("result:PROBE", "result", "restricted", dict(access=["formal-readings"])),
            ):
                g.node(uid, kind, uid, "reader colour", locator="fixture", scope=scope, status=state)
            for src, rel, dst in (
                ("route:r", "alternative_for", "goal:Z=W"),
                ("route:r", "requires", "claim:USE"),
                ("route:r", "requires", "claim:EXT"),
                ("claim:USE", "needs_input", "claim:MAKE"),
                ("claim:MAKE", "compares", "result:PROBE"),
            ):
                g.link(src, rel, dst, "fixture", detail="domain comparison")

    def test_directional_scoring(self):
        result = query.search("color", receiver="MAKE", limit=20)
        hits = {r["id"]: r for r in result["hits"]}
        self.assertNotIn("claim:MAKE", hits)
        self.assertGreater(hits["result:FIT"]["score"], hits["result:DIFF"]["score"])
        fields = {x["field"] for x in hits["result:DIFF"]["assessment"]["issues"]}
        self.assertTrue({"access", "uniformity", "model"} <= fields)
        self.assertEqual(infer("non-uniform")["uniformity"], ["nonuniform"])
        self.assertFalse(query.search("absent", receiver="MAKE", strict=True)["hits"])
        self.assertFalse(query.search("coluor", receiver="MAKE")["hits"])
        self.assertTrue(query.search("coluor", receiver="MAKE", separate=True)["cautions"])
        self.assertFalse(query.search("color", receiver="MAKE", kinds=["lean"])["hits"])
        self.assertFalse(
            query.search("color", receiver="MAKE", requirements={"uniformity": "no such label"})["hits"]
        )

    def test_conjunction_and_comparison(self):
        t = transfer.trace("Z=W", limit=20)
        self.assertEqual(t["external"], ["claim:EXT"])
        self.assertEqual(t["open_operations"], ["claim:MAKE"])
        self.assertEqual(t["nodes"]["goal:Z=W"]["any_of"], ["route:r"])
        self.assertEqual(set(t["nodes"]["route:r"]["all_of"]), {"claim:USE", "claim:EXT"})
        self.assertNotIn("result:PROBE", t["nodes"])
        op = t["nodes"]["claim:MAKE"]
        self.assertEqual({r["id"] for r in op["cautions"]}, {"claim:USE", "result:PROBE"})
        self.assertIn("result:FIT", {r["id"] for r in op["candidates"]})
        self.assertNotIn("claim:USE", {r["id"] for r in op["candidates"]})

    def test_reviews_bound_both_endpoints(self):
        with (
            closing(store.open_readonly(store.snapshot("local"))) as db,
            patch.object(ann.cat, "blobs", return_value=iter(["test"] * 10)),
        ):
            form = ann.draft(db, "result:FIT", "result:DIFF")
            with self.assertRaises(ValueError):
                ann.validate(db, form)
            form.update(
                author="A",
                reviewer="B",
                verdict="mismatch",
                contribution="lemma",
                limit="wrong model",
                evidence="a" * 40 + ":proof.md#L1",
                scope=dict.fromkeys(ann.SCOPE, "test"),
            )
            ann.validate(db, form)
            for bad in (
                {"reviewer": "a "},
                {"source_digest": "changed"},
                {"receiver_digest": "changed"},
                {"evidence": "latest"},
                {"verdict": "unknown"},
                {"scope": {"model": "only"}},
            ):
                with self.assertRaises(ValueError):
                    ann.validate(db, {**form, **bad})
            path = self.root / "checks.jsonl"
            path.write_text((json.dumps(form) + "\n") * 2)
            with self.assertRaisesRegex(ValueError, "duplicate"):
                list(ann.checked(db, path))

    def test_historical_pairs_have_only_public_pins(self):
        pairs = list(map(json.loads, ann.PAIRS.read_text().splitlines()))
        self.assertGreaterEqual(len({r["source"] for r in pairs}), 200)
        for r in pairs:
            self.assertEqual(set(r), {"source", "comparison"})
            self.assertTrue(all(ann.PIN.fullmatch(s) for s in r.values()))
            self.assertNotEqual(r["source"], r["comparison"])

    def test_blind_pool_and_independent_votes(self):
        key = blind.issue([dict(query="colour", receiver="MAKE", targets=["result:PROBE"])], limit=1)
        sheet = blind.packet(key)
        self.assertFalse(sheet["practice"])
        for case in sheet["cases"]:
            self.assertEqual(set(case), {"token", "question", "statement", "requirements"})
        for field in ("reference", "ranks", "source_digest", "location"):
            self.assertNotIn(field, json.dumps(sheet))
        self.assertEqual(len({r["source"] for r in key["rows"]}), len(sheet["cases"]))
        sheet.update(reviewer="first", independent=True)
        # Synthetic votes exercise counts only.
        for r in sheet["responses"]:
            r.update(verdict="direct", reason="test vote")
        out = blind.score(key, [sheet])
        self.assertEqual(len(out["receiver"]["missed_direct"]), len(sheet["cases"]) - 1)
        self.assertEqual(out["receiver"]["direct_precision"], 1)
        self.assertEqual(out["marked_direct"]["false_endorsements"], 0)
        second = json.loads(json.dumps(sheet))
        second["reviewer"] = "second"
        second["responses"][0]["verdict"] = "near_miss"
        self.assertEqual(blind.score(key, [sheet, second])["judgments"]["disagreement"], 1)
        for bad in (
            {"independent": False},
            {"batch": "wrong"},
            {"responses": []},
            {"responses": sheet["responses"] * 2},
        ):
            with self.assertRaises(ValueError):
                blind.score(key, [{**sheet, **bad}])
        with self.assertRaises(ValueError):
            blind.score(key, [sheet, sheet])
        with self.assertRaises(ValueError):
            blind.packet({**key, "limit": 500})

    def test_practice_misses_and_leakage(self):
        controls = [
            dict(query="old", targets=["result:PROBE"], reference="direct"),
            dict(query="new", targets=["result:PROBE"], reference="near_miss"),
        ]
        with patch.object(blind, "controls", return_value=controls):
            key = blind.issue()
        sheet = blind.packet(key)
        self.assertTrue(sheet["practice"])
        self.assertNotIn("reference", json.dumps(sheet))
        sheet.update(reviewer="demonstration", independent=True)
        for vote in sheet["responses"]:
            vote.update(verdict="direct", reason="synthetic")
        out = blind.score(key, [sheet])
        self.assertEqual(out["practice_only"]["false_direct"], 1)
        self.assertNotIn("receiver", out)
        text = blind.excerpt(dict(kind="lean", body="theorem secret (n : Nat) : n = n\nAuthor answer"))
        self.assertNotIn("secret", text)
        self.assertNotIn("Author", text)
