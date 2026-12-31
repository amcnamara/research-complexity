"""Rebuild the two-sided regional estimate and the pinned run evidence.

Use python3 -B with Lean 4.19.0 and the repository Mathlib dependencies.
"""
from pathlib import Path
from tempfile import TemporaryDirectory

import replay_lift as lift
import replay_query as replay
import replay_sample as sample
import replay_signed as signed
import replay_window as window


WINDOW = "148e3a08151cb42a21e503c4eead6f4f95912670"
NEW = ["SlqCollision", "SlqSpread", "SlqMatching", "SlqSharp"]
THEOREMS = {
    "SlqCollision.pointers", "SlqCollision.mark", "SlqCollision.compress",
    "SlqSpread.arithmetic", "SlqSpread.batch", "SlqSpread.area",
    "SlqSpread.obtainLists", "SlqMatching.assign", "SlqMatching.simultaneous",
    "SlqMatching.regional", "SlqSharp.least", "SlqSharp.compare",
    "SlqSharp.slack", "SlqSharp.support", "SlqSharp.upper", "SlqSharp.sharp",
}


if __name__ == "__main__":
    replay.INPUTS = replay.INPUTS + [
        (name, lift.QUERY, f"reports/{name}.lean") for name in replay.LOCAL
    ] + lift.EXTRA + [
        (name, signed.LIFT, f"reports/{name}.lean") for name in lift.NEW
    ] + [
        (name, sample.SIGNED, f"reports/{name}.lean") for name in signed.GATES
    ] + [
        (name, window.SAMPLE, f"reports/{name}.lean") for name in sample.NEW
    ] + [
        ("SlqLocal", window.INFORMATION, "tickets/slq-information/Local.lean")
    ] + [
        (name, WINDOW, f"reports/{name}.lean") for name in window.NEW
    ]
    replay.LOCAL = NEW
    replay.EXPECTED = (replay.EXPECTED | lift.THEOREMS | signed.THEOREMS
                       | sample.THEOREMS | window.THEOREMS | THEOREMS)
    scratch = replay.ROOT / ".tasks"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch, prefix="slq-sharp-") as directory:
        replay.compile_sources(Path(directory))
