"""Preflight the actual sprint templates without creating a board or a roster."""

import json
import unittest
from pathlib import Path

from . import dashboard


class PublishedPlans(unittest.TestCase):
    def test_plans(self):
        root = Path(__file__).resolve().parents[1]
        atlas = dashboard.collect(root)
        self.assertEqual(atlas["programs"][0]["id"], "representation-complexity")
        for program in atlas["programs"]:
            directory = root / "programs" / program["id"]
            with self.subTest(program=program["id"]):
                for path in program["history"]:
                    self.assertTrue((root / path).exists(), path)
                for row in program["claims"].values():
                    self.assertTrue((root / row["evidence"]).is_file(), row)
                for path in directory.glob("sprints/*/sprint.json"):
                    spec = json.loads(path.read_text())
                    roles = spec["roles"]
                    self.assertGreater(spec["review_hours"], spec["admission_hours"])
                    self.assertGreater(spec["admission_hours"], 0)
                    self.assertEqual(len(roles), len(set(roles)))
                    self.assertIn("CHECK", roles)
                    for field in ("directions", "starting_points", "obligations"):
                        self.assertCountEqual(spec[field], roles)
                    self.assertCountEqual(
                        [r for group in spec["groups"].values() for r in group], roles
                    )
                    for key in spec["obligations"].values():
                        self.assertIn(key, program["claims"])
                    for role, sources in spec["review_sources"].items():
                        self.assertIn(role, roles)
                        for source in sources:
                            self.assertTrue((root / source).is_file(), source)
                    for run in atlas["runs"]:
                        if run["brief"] != str(path.with_name("SPRINT.md").relative_to(root)):
                            continue
                        if not run["run"]:
                            self.assertCountEqual([t["family"] for t in run["tickets"]], roles)
                            for ticket in run["tickets"]:
                                self.assertNotEqual(ticket["question"], "See sprint brief")
                                self.assertTrue(ticket["basis"])
        dashboard.earlier_work(root, atlas["runs"])
