"""Check the signed transfer together with the lift and query proofs.

Run with python3 -B in a checkout containing the recorded Git objects
and the repository's built Lean 4.19.0 and Mathlib dependencies.
"""
from pathlib import Path
from tempfile import TemporaryDirectory

import replay_lift as lift
import replay_query as replay


LIFT = "9d710c960f9afe4fc45693e4ddd6042a29921233"
GATES = ["SlqGates", "SlqColumns", "SlqSupport", "SlqSigned"]
THEOREMS = {
    "SlqGates.Hinges.pre", "SlqGates.Hinges.binary", "SlqGates.Graph.slope",
    "SlqGates.append", "SlqGates.strict", "SlqGates.tied",
    "SlqColumns.factor", "SlqColumns.split", "SlqColumns.recover",
    "SlqColumns.prepend", "SlqColumns.dictionary",
    "SlqSupport.removeError", "SlqSupport.kills", "SlqSupport.smaller",
    "SlqSupport.drop", "SlqSupport.iterate", "SlqSupport.charge",
    "SlqSigned.compress", "SlqSigned.implement", "SlqSigned.sameCost",
    "SlqSigned.hullSupport", "SlqSigned.uniform", "SlqSigned.scan",
    "SlqSigned.feasible", "SlqSigned.attained", "SlqSigned.transfer",
}


if __name__ == "__main__":
    replay.INPUTS = replay.INPUTS + [
        (name, lift.QUERY, f"reports/{name}.lean") for name in replay.LOCAL
    ] + lift.EXTRA + [
        (name, LIFT, f"reports/{name}.lean") for name in lift.NEW
    ]
    replay.LOCAL = GATES
    replay.EXPECTED = replay.EXPECTED | lift.THEOREMS | THEOREMS
    scratch = replay.ROOT / ".tasks"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch, prefix="slq-signed-") as directory:
        replay.compile_sources(Path(directory))
