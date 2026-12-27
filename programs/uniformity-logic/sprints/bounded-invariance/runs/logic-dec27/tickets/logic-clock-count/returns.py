"""Finite checks for the inverse maps. Use python3 -B returns.py."""
from collections import Counter
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import isqrt
from pathlib import Path
from random import Random
import sys

HERE = Path(__file__).resolve()
TICKETS = HERE.parents[1]


def load(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"expected the pinned {path.name}")
    spec = spec_from_file_location(path.stem, path)
    module = module_from_spec(spec)
    sys.modules[path.stem] = module
    spec.loader.exec_module(module)
    return module


heads = load(HERE.parents[6]/"heads.py",
             "4c7988d7ad071e1fd7d2b332496004b5c2efb1a8ce10edcd2bd69b8f8599c55f")
examples = load(TICKETS/"logic-syntax"/"windows.py",
                "20eb98ad22360120903518164f9815d14760dac6e7bae5bcc83d87805a4477a9")
timer = load(TICKETS/"logic-clock-square"/"sweeps.py",
             "e19c15e9c9c35e5855a10c76547607c94595ce3b5919993ebcbe447ac063fee9")


def strings(n):
    for bits in product("01", repeat=n):
        yield "".join(bits)


def transcripts(A, m, g):
    """Keep multiplicity. Only the observer stores the sequence of branch labels.
    Produce accepted transcript prefixes, including new bits on terminal moves.
    """
    stack = [(0, 0, 0, "<", 0, "")]
    while stack:
        state, i, j, view, used, prefix = stack.pop()
        lo, hi = min(i, j), max(i, j)
        assert len(view) == hi-lo+1 <= g+1 and len(prefix) == min(m, hi)
        assert view == ("<"+prefix+">")[lo:hi+1]  # observer only
        if state == 4:
            yield prefix, used
            continue
        if state == 5 or used == 6*(m+2)**2:
            continue
        q, a, b = A[state, view[i-lo], view[j-lo]]
        x = i+int(a and i <= m)
        y = j+int(b and j <= m)
        if abs(x-y) > g:
            continue
        begin, end = min(x, y), max(x, y)
        assert lo <= begin <= lo+1 and hi <= end <= hi+1
        extra = ("",) if end == hi else ((">",) if end > m else ("0", "1"))
        for new in extra:
            buf = view[begin-lo:]+new
            stack.append((q, x, y, buf, used+1, prefix+(new if new in ("0", "1") else "")))


def families():
    for name, table, _ in examples.cases():
        yield name, table
    yield "first halt", examples.table((0, "<", "<", 4, 0, 0))
    yield "terminal move", examples.table((0, "<", "<", 4, 1, 0))
    yield "stop after bit", examples.table((0, "<", "<", 1, 1, 1), (1, "1", "1", 4, 0, 0))
    yield "discard all", examples.table((0, "<", "<", 1, 1, 1), (1, "01", "01", 1, 1, 1),
                                        (1, ">", ">", 4, 0, 0))
    rng = Random(127)
    for k in range(16):
        yield f"table {k}", {key: (rng.randrange(6), rng.randrange(2), rng.randrange(2))
                             for key in product(range(4), "<01>", "<01>")}


def compare():
    checks = count = 0
    for name, A in families():
        for m in range(8):
            caps = {0, 1, isqrt(m), (m+1).bit_length()**2, m+1}
            for cap in sorted(caps):
                expected = Counter(w for w in strings(m) if heads.direct(w, A, cap))
                leaves = list(transcripts(A, m, cap))
                complete = Counter(p+s for p, _ in leaves for s in strings(m-len(p)))
                assert expected == complete, (name, m, cap, expected, complete)
                assert sum(1 << (m-len(p)) for p, _ in leaves) == len(expected)
                if name == "first halt":
                    assert leaves == [("", 1)] and len(expected) == 2**m
                if name == "terminal move" and cap == 0:
                    assert leaves == []
                if name == "discard all":
                    assert len(leaves) == len(expected) == 2**m
                if name == "stop after bit" and m:
                    assert leaves == [("1", 2)] and len(expected) == 2**(m-1)
                checks += 1
                count += len(expected)
    print("machine/length/cap comparisons", checks, "accepted words", count)


def times():
    # These sweep tests use abstract latch times. Every noncanonical
    # numeral must fail, regardless of any hypothetical earlier accept.
    known = {}
    failed = 0
    for width in range(7):
        for seed in product(range(2), repeat=width):
            if not seed or seed[-1] == 0:
                assert timer.run(seed, 1, 1) is None
                failed += 1
                continue
            m = sum(bit << i for i, bit in enumerate(seed))-1
            assert m not in known and width == (m+1).bit_length()
            known[m] = seed
    assert sorted(known) == list(range(63))
    cases = 0
    for d, last in [(1, 62), (2, 30), (3, 14)]:
        prev = 0
        for m in range(last+1):
            h = (m+1).bit_length()
            step = (2*h+2)*2**(d*h)
            T = timer.length_map(m, d)
            assert T > prev
            prev = T
            for signal, ok in ((1, True), (step, True), (step+1, False), (None, False)):
                assert timer.run(known[m], d, signal) == (T, ok, h+2)
                cases += 1
    print("length seeds", len(known), "rejected", failed, "sweep tests", cases)

    # Small end-to-end composition on branch indices. The abstract
    # simulator here charges one tick per step and per suffix bit.
    visited = Counter()
    for name, A in list(families())[:13]:
        for m in range(7):
            h = (m+1).bit_length()
            for cap in (isqrt(m), h*h):
                target = timer.length_map(m, 3)
                expected = Counter((target, w) for w in strings(m) if heads.direct(w, A, cap))
                actual = Counter()
                for p, work in transcripts(A, m, cap):
                    for s in strings(m-len(p)):
                        when = work + len(s) + 1
                        at, accepted, cells = timer.run(known[m], 3, when)
                        assert accepted and cells <= (at+1).bit_length()**2
                        actual[at, p+s] += 1
                assert actual == expected
                visited[name] += sum(actual.values())
    print("timed branches", sum(visited.values()), "first halt", visited["first halt"])


if __name__ == "__main__":
    assert __debug__
    compare()
    times()
