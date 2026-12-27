"""Finite checks of the record and offset invariants. No machine-time simulation."""
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path

tables = run_path(str(Path(__file__).resolve().parents[4] / "control.py"))["tables"]


def bits(value, k):
    return tuple((value >> i) & 1 for i in range(k))


def read_offset(path):
    pos = 0
    for i, b in enumerate(path):
        pos += b << (len(path) - 1 - i)
    return pos


def unpack(pos, h):
    return bits(pos, h)[::-1]


class Row:
    """Use finite truth tables as canonical representatives, first bit at address 0."""

    def __init__(self, n, size, h):
        self.length = 1 << n
        self.h = h
        self.cut = self.length - h
        self.yes = set(map(lambda x: bits(x, self.length), tables(n, size)))
        self.reps = {}
        for y in sorted(self.yes):
            for k in range(self.length + 1):
                self.reps.setdefault(y[:k], y)

    def advance(self, rep, k, b):
        return None if rep is None else self.reps.get(rep[:k] + (b,))

    @lru_cache(maxsize=None)
    def compile(self, rep):
        def answer(tail):
            r = rep
            for i, b in enumerate(tail, self.cut):
                r = self.advance(r, i, b)
            return r is not None
        return tuple(map(answer, product(range(2), repeat=self.h)))


def run(word, rows):
    raw = ()
    offset = 0
    marker = None
    stale = 0
    for i, b in enumerate(word):
        if i < 2:
            raw += (b,)
            marker = (raw in rows[1].yes) if i == 1 else False
            continue
        if i & (i-1) == 0:
            if i > 2:
                raw += unpack(offset, row.h)
            assert raw == word[:i]
            row = rows[i.bit_length()]
            r = row.reps[()]
            for j, old in enumerate(raw):
                r = row.advance(r, j, old)
            stale += int(not marker and r is not None)
            offset = 0
        if i < row.cut:
            raw += (b,)
            r = row.advance(r, i, b)
            assert r == row.reps.get(word[:i+1])
            if i + 1 == row.cut:
                lookup = row.compile(r)
        else:
            offset += b << (row.length-i-1)
            left = row.length-i-1
            assert offset == read_offset(word[row.cut:i+1]) << left
            assert 0 <= offset <= len(lookup) - (1 << left)
        marker = (i+1 == row.length) and lookup[offset]
    return bool(marker), stale


def rational_floor(n, a, b):
    lo = 1 << (a*n//b)
    hi = 2 * lo
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if mid**b <= 1 << (a*n):
            lo = mid
        else:
            hi = mid
    assert lo**b <= 1 << (a*n) < (lo+1)**b
    return lo


def check():
    # Small rows test exact labels including threshold changes, not asymptotic ranges.
    rows = {n: Row(n, n, h) for n, h in enumerate((0, 0, 1, 1, 2)) if n}
    count = stale = 0
    for k in range(17):
        yes = rows[k.bit_length()-1].yes if k in (2, 4, 8, 16) else set()
        for word in product(range(2), repeat=k):
            result, revived = run(word, rows)
            assert result == (word in yes)
            count += 1
            stale += revived
    assert stale > 0
    print("Marker checks", count, "replays reviving a rejected row", stale)
    print("YES counts", [len(row.yes) for row in rows.values()])
    paths = 0
    for h in range(15):
        for pos, path in enumerate(product(range(2), repeat=h)):
            assert pos == read_offset(path) and unpack(pos, h) == path
            paths += 1
        assert sum(j*((1 << (j-1)) + 1) for j in range(1, h+1)) <= 2*h*(1 << h)
    print("Tail offsets", paths)
    cases = 0
    for a, b in ((1, 9), (1, 257), (3, 29), (4, 5)):
        for n in (3, b, 2*b, 4*b+1, 257, 4096):
            s = rational_floor(n, a, b)
            assert (1 << (a*n//b)) <= s < (2 << (a*n//b))
            if a*n % b == 0:
                assert s == 1 << (a*n//b)
            cases += 1
    assert rational_floor(3, 4, 5) == 5
    print("Exact integer threshold checks", cases)


if __name__ == "__main__":
    check()
