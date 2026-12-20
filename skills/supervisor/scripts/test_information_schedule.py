"""Information windows must ignore legacy single-result prompts."""
import unittest
from unittest.mock import patch

import audit


class InformationSchedule(unittest.TestCase):
    def test_quarter_hours_and_closeout(self):
        start = audit.seconds("2026-12-20T06:00:00Z")
        window = dict(id="run", program="information", supervisor="lead", opens_at=audit.utc_stamp(start),
                      closes_at=audit.utc_stamp(start + 21600), status="accepting", outstanding=8)
        schedule = dict(run_id="run", thread_id="lead", interval_seconds=900, working_directory=".",
                        cutoff_at=window["closes_at"], target_at=audit.utc_stamp(start + 28800))
        state, prompts = {}, []
        def collect(slot, phase):
            prompts.append(audit.build_prompt(schedule, slot, phase))
            return "queued"
        with patch.object(audit, "save_state"):
            for i in range(34):
                if i == 24:
                    window.update(status="draining")
                if i == 33:
                    window.update(status="finished", outstanding=0)
                audit.tick(schedule, window, state, start + 900*i, collect, lambda _: None)
        self.assertEqual(len(prompts), 34)
        self.assertTrue(all("PROGRAM.md" in p and "NP vs RP" not in p for p in prompts))
        self.assertEqual(sum("Review reserve" in p for p in prompts), 12)
        self.assertEqual(sum("Audit all three" in p for p in prompts), 6)
        self.assertEqual(sum("Route only" in p for p in prompts), 6)
        self.assertTrue(all("No new tickets" in p for p in prompts[24:-1]))
        self.assertIn("publish-final", prompts[-1])
