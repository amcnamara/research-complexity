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

    def test_ten_hour_admissions_then_review_until_twelve_across_midnight(self):
        start = audit.seconds("2026-12-20T17:49:40Z")
        closes = audit.utc_stamp(start + 10*3600)
        target = audit.utc_stamp(start + 12*3600)
        window = dict(id="reset", program="information", supervisor="lead",
                      opens_at=audit.utc_stamp(start), closes_at=closes,
                      status="accepting", outstanding=8)
        schedule = dict(run_id="reset", thread_id="lead", interval_seconds=900,
                        working_directory=".", cutoff_at=closes, target_at=target,
                        review_until_target=True)
        state, slots = {}, []

        def collect(slot, phase):
            slots.append((slot, phase, audit.build_prompt(schedule, slot, phase)))
            return "queued"

        first = audit.seconds("2026-12-20T18:00:00Z")
        with patch.object(audit, "save_state"):
            for i in range(49):
                if i == 40:
                    window.update(status="draining")
                if i == 41:
                    window.update(status="finished", outstanding=0)
                now = first + i*900
                for _ in range(2):
                    audit.tick(schedule, window, state, now, collect, lambda _: None)
        self.assertEqual(len(slots), 49)
        self.assertEqual([p for _, p, _ in slots],
                         ["accepting"]*40 + ["draining"]*8 + ["finished"])
        self.assertTrue(all(closes in s and target in s for _, _, s in slots))
        self.assertTrue(all("No new tickets" in s for _, _, s in slots[40:48]))
        self.assertIn("general representation theorem", slots[0][2])
        self.assertEqual(state["final_slot"], "2026-12-21T06:00:00+00:00")
        self.assertIn("publish-final", slots[-1][2])
