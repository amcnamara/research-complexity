"""Finite controls for the two-stream translation. Run python3 -B streams.py."""
from itertools import permutations, product
from pathlib import Path
from runpy import run_path

# The verifier, generator and fixtures in logic-check-heads at 891693dccf1a.
ref = run_path(str(Path(__file__).resolve().parents[1] / "logic-check-heads" / "trace.py"))
B, END, STOP, TEST, INK, OUT = (ref[x] for x in ("B", "DELIM", "STOP", "TEST", "INK", "OUT"))
zero, blank = ref["ZERO"], ref["BLANK"]
code, history = ref["encode"], ref["history"]
require, Invalid = ref["require"], ref["Invalid"]


def side(t):
    return "FF" + "".join("F" + "FR" * (2*i + 2) + "F" for i in range(t)) + "R" * (2*t + 2)


def events(word, t):
    symbols = [int(word[i:i+B], 2) for i in range(0, len(word), B)]
    assert len(symbols) == (t+1)*(t+2) and len(word) == B*len(symbols)
    cursors = {c: iter(symbols) for c in "FR"}
    trace = [(c, next(cursors[c])) for c in side(t)]
    assert all(next(it, None) is None for it in cursors.values())
    return trace


class Trace:
    """Event driver. Only the control in the pinned verifier checks row legality."""
    def __init__(self, data):
        self.it = iter(data)

    def read(self, expected):
        tag, value = next(self.it, ("end", None))
        require(tag == expected)
        return value

    def block(self, joint=False):
        front = self.read("F")
        return (self.read("R") if joint else 0), front

    def end(self):
        # Only the final front end test calls this. Consume the rear tail.
        return all(tag == "R" for tag, value in self.it)


def regular(trace, target, **kwargs):
    try:
        ref["verify"](Trace(trace), target, **kwargs)
        return True
    except Invalid:
        return False


def positions(trace, tag):
    return [i for i, event in enumerate(trace) if event[0] == tag]


def paired(front, rear):
    return [i for pair in zip(front, rear) for i in pair]


def matches(trace, order, g=4):
    """Evaluate edges of the supplied second traversal, including the two-step test."""
    if not order or sorted(order) != list(range(len(trace))):
        return False
    if trace[order[0]][0] != "F" or trace[order[-1]][0] != "R":
        return False
    for i, j in zip(order, order[1:]):
        c, a = trace[i]
        d, b = trace[j]
        if c == d or (c == "F" and a != b):
            return False
    return all(1 <= j-i <= g for i, j in zip(order, order[2:]))


def canonical(trace):
    return paired(positions(trace, "F"), positions(trace, "R"))


def check_traces():
    total = edits = splices = 0

    def test(word, t, target, **kwargs):
        nonlocal total, edits
        data = events(word, t)
        assert len(data) == 2*(t+1)*(t+2)
        assert ref["run"](word, target, **kwargs)
        assert regular(data, target, **kwargs)
        order = canonical(data)
        assert matches(data, order)
        if t == 2:
            assert [i+1 for i in positions(data, "R")[:3]] == [5, 7, 11]
            assert not matches(data, order, 3)
        total += 1
        for broken in (data[:-1], data+[data[-1]], data[:-1]+[("R", 0)]):
            assert regular(broken, target, **kwargs)
            assert not matches(broken, canonical(broken))
            edits += 1
        # A longer common projection after STOP fails the regular control.
        extra = data + [("F", END), ("R", END)]
        assert not regular(extra, target, **kwargs)

    binary = ref["binary"]
    test(binary([code(STOP, zero, (1, 1)), END]), 0, zero, start=(STOP,))
    test(binary([code(TEST, zero, (1, 1)), END, code(STOP, zero, (0, 1)),
                 code(STOP, *blank), code(STOP, zero, (1, 0)), END]), 1, zero, start=(TEST,))
    for k in (0, 1, 2, 4, 8, 32):
        for act, target in ((INK, (1, 1)), (OUT, zero)):
            test(history(k, (act, act), lambda x: act), k+2, target)
        for label in (lambda x: INK, lambda x: OUT, lambda x: INK if x <= 0 else OUT):
            data = events(history(k, (INK, OUT), label), k+2)
            assert matches(data, canonical(data))
            assert not regular(data, (1, 0))
            splices += 1
    print(total, "accepted histories,", edits, "rejected drain edits,", splices, "rejected splices")


def check_pairings():
    tested = passing = 0
    assert not matches([], [])
    # Endpoint and alternation clauses already force equal counts.
    for n in (1, 2, 3):
        for data in product(product("FR", range(2)), repeat=2*n):
            f, r = (positions(data, c) for c in "FR")
            if len(f) != n:
                continue
            equal = [data[i][1] for i in f] == [data[i][1] for i in r]
            short = all(j-i <= 4 for p in (f, r) for i, j in zip(p, p[1:]))
            for a, b in product(permutations(f), permutations(r)):
                ok = matches(data, paired(a, b))
                assert ok == (equal and short and list(a) == f and list(b) == r)
                tested += 1
                passing += ok
    # A nontrivial long gap, with order-preserving projections.
    remote = [(c, 0) for c in "FRRRRFFFFFRR"]
    assert not matches(remote, canonical(remote))
    assert matches(remote, canonical(remote), 6)
    print(tested, "paired traversals,", passing, "accepted")


if __name__ == "__main__":
    check_traces()
    check_pairings()
