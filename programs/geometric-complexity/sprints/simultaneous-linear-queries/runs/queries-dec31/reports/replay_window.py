"""Replay the adaptive sampling test and its pinned inputs from source.

Use python3 -B with Lean 4.19.0, Mathlib and the Git objects listed below.
"""
from pathlib import Path
from tempfile import TemporaryDirectory

import replay_lift as lift
import replay_query as replay
import replay_sample as sample
import replay_signed as signed


SAMPLE = "8f125d4e2d92100ef1482b8d1a8a285f7bd304d7"
INFORMATION = "6d6c5111c788ef75d30b127954a869a76b61ddce"
NEW = ["SlqWindow", "SlqPatch", "SlqReadout"]
THEOREMS = {
    "SlqWindow.honest", "SlqWindow.countLocal", "SlqWindow.bound",
    "SlqWindow.lower", "SlqWindow.asymptotic", "SampleRegion.cross",
    "SampleRegion.restrict_min", "SlqPatch.margin", "SlqPatch.select",
    "SlqPatch.outside", "SlqPatch.hits", "SlqPatch.same", "SlqReadout.collective",
}


if __name__ == "__main__":
    replay.INPUTS = replay.INPUTS + [
        (name, lift.QUERY, f"reports/{name}.lean") for name in replay.LOCAL
    ] + lift.EXTRA + [
        (name, signed.LIFT, f"reports/{name}.lean") for name in lift.NEW
    ] + [
        (name, sample.SIGNED, f"reports/{name}.lean") for name in signed.GATES
    ] + [
        (name, SAMPLE, f"reports/{name}.lean") for name in sample.NEW
    ] + [
        ("SlqLocal", INFORMATION, "tickets/slq-information/Local.lean")
    ]
    replay.LOCAL = NEW
    replay.EXPECTED = (replay.EXPECTED | lift.THEOREMS | signed.THEOREMS
                       | sample.THEOREMS | THEOREMS)
    scratch = replay.ROOT / ".tasks"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch, prefix="slq-window-") as directory:
        replay.compile_sources(Path(directory))
