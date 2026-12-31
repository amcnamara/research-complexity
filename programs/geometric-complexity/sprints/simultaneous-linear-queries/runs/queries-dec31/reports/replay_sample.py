"""Rebuild the query, both transfers and the partial-capture audit.

Run with python3 -B using Lean 4.19.0 and the checkout's Mathlib build.
The eighteen earlier Lean sources are read from the recorded Git objects.
"""
from pathlib import Path
from tempfile import TemporaryDirectory

import replay_lift as lift
import replay_query as replay
import replay_signed as signed


SIGNED = "708d591150f80ec9d92c00cbd24b0b7136b909b3"
NEW = ["SlqCapture", "SlqSample", "SlqLimit", "SlqLinear"]
THEOREMS = {
    "SlqCapture.grid", "SlqCapture.joint", "SlqCapture.captured",
    "SlqSample.many", "SlqSample.count", "SlqSample.finiteBound",
    "SlqLimit.unionCost", "SlqLimit.frequency", "SlqLimit.sparse",
    "SlqLimit.emptySample", "SlqLinear.exponent", "SlqLinear.parameters",
    "SlqLinear.lower", "SlqLinear.asymptotic", "SlqLinear.one",
    "SlqLinear.length", "SlqLinear.prices", "SlqLinear.sampledPrices",
}


if __name__ == "__main__":
    replay.INPUTS = replay.INPUTS + [
        (name, lift.QUERY, f"reports/{name}.lean") for name in replay.LOCAL
    ] + lift.EXTRA + [
        (name, signed.LIFT, f"reports/{name}.lean") for name in lift.NEW
    ] + [
        (name, SIGNED, f"reports/{name}.lean") for name in signed.GATES
    ]
    replay.LOCAL = NEW
    replay.EXPECTED = replay.EXPECTED | lift.THEOREMS | signed.THEOREMS | THEOREMS
    scratch = replay.ROOT / ".tasks"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch, prefix="slq-sample-") as directory:
        replay.compile_sources(Path(directory))
