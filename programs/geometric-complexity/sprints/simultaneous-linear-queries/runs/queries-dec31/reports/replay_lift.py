"""Rebuild the exact query model and the lift transfer from source.

Use python3 -B with the repository's Lean and Mathlib dependencies.
"""
from pathlib import Path
from tempfile import TemporaryDirectory

import replay_query as replay


QUERY = "009486c3fcd50b7d779f8bcbc55baa76b5d256d7"
CHECK = "bdbe4b7ebf9e985aafd91182e8954164729638d0"
TRANSFER = "fd22a0dc285161cc5b7536322fb54bbb0212f3d4"
EXTRA = [
    ("SlqSelection", CHECK, "tickets/slq-check/Selection.lean"),
    ("SlqPrices", TRANSFER, "tickets/slq-transfer/Prices.lean"),
]
NEW = ["SlqStep", "SlqExposure", "SlqLift", "SlqNative"]
THEOREMS = {
    "SlqCheck.decisive", "PriceColumns.tightSpan", "SlqStep.exactBound",
    "SlqStep.exactStep", "SlqStep.force", "SlqStep.sharp", "SlqStep.ceiling",
    "SlqExposure.winners", "SlqExposure.extendWord", "SlqExposure.mixed",
    "SlqExposure.restrict", "SlqLift.directions", "SlqLift.simultaneous",
    "SlqLift.cut", "SlqLift.paid", "SlqLift.drop", "SlqLift.iterate",
    "SlqNative.eliminate", "SlqNative.positive", "SlqNative.pair",
    "SlqNative.feasible", "SlqNative.transfer",
}


if __name__ == "__main__":
    replay.INPUTS = replay.INPUTS + [
        (name, QUERY, f"reports/{name}.lean") for name in replay.LOCAL
    ] + EXTRA
    replay.LOCAL = NEW
    replay.EXPECTED = replay.EXPECTED | THEOREMS
    scratch = replay.ROOT / ".tasks"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch, prefix="slq-lift-") as directory:
        replay.compile_sources(Path(directory))
