"""Replay a lone edge using the pinned, earlier two-probe observation rule."""

from pathlib import Path
import subprocess

REV = "53725c917e1a92ac9a344f85af5c8b6d57e42ac1"
SOURCE = "programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-triple-consistency/check.py"


def check():
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"],
                                       cwd=Path(__file__).parent, text=True).strip())
    old = subprocess.check_output(["git", "show", REV + ":" + SOURCE], cwd=root)
    ns = {"__name__": "earlier"}
    exec(compile(old, SOURCE, "exec"), ns)
    x, y, z = 1, 2, 4

    class Directed(ns["Table"]):
        def pick(self, a, own, copies, code):
            anchor = frozenset(2*a+i for i in range(own))
            block = anchor.union(2*v+i for v in self.words - {a} for i in range(copies(v)))
            if len(block) == 3:
                # The single word wins when it is y or when x faces a doubled z.
                # Otherwise pick the doubled word's zero copy.
                if block == {2*x, 2*y, 2*z}:
                    w = 2*y
                else:
                    doubled, = (v for v in self.words if 2*v+1 in block)
                    single, = (v for v in self.words if v != doubled and 2*v in block)
                    w = 2*(single if single == y or (single, doubled) == (x, z)
                           else doubled)
                assert w in block and self.replies.setdefault(block, w) == w
                result = int(w in anchor)
            else:
                result = int(a == y or (a == x and copies(z) == 3-own))
            self.cost += own
            return result

    test = Directed(3, frozenset((x, y, z)), 0)
    edges = [test.discover(v) for v in (x, y, z)]
    scores = [test.score(v) for v in (x, y, z)]
    assert edges == [{z}, set(), set()]
    assert scores == [-1, 1, 1]
    assert sum(max(s, 0) for s in scores) == 2
    return scores


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are required")
    print("old scores on 001, 010, 100", check())
