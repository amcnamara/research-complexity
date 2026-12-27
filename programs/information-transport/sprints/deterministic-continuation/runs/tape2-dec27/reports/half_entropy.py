"""Small checks for old-span motion on the two halves of a repeated block."""

from collections import Counter
from math import log2
from pathlib import Path
from runpy import run_path


def labels():
    # H,D,x,z.  The two cores z and NOT z have different exact sizes.
    # Use both, each with its own threshold. Test every second half, including
    # ones not arising from either core. Address 0 is the low bit of a word.
    tables = run_path(str(Path(__file__).resolve().parents[3] / "control.py"))["tables"]
    cases = yes = 0
    for core, cost in [(0b10, 0), (0b01, 1)]:
        f = core << 2
        low = f | f << 4
        assert low in tables(3, cost+1) - tables(3, cost)
        legal = tables(4, cost+2)
        for first in (f, f | core):
            assert first & 3 == 0 or first & 3 == core
            for second in range(16):
                word = low | first << 8 | second << 12
                assert (word in legal) == (first == second)
                cases += 1
                yes += int(word in legal)
    return cases, yes


def blocks():
    # Use artificial joint records, including classes smaller than a block.
    checked = mixed = 0
    for m in range(2, 10):
        for h in (1, 3, 11, 32):
            key = lambda u: (u*u + 17*u + 7) % h
            order = sorted(range(1 << m), key=key)
            for t in range(1, m):
                k = 1 << (m-t)
                incoming = Counter()
                bad = 0
                for start in range(0, 1 << m, k):
                    chunk = order[start:start+k]
                    if len({key(u) for u in chunk}) > 1:
                        bad += k
                    for u in chunk:
                        for v in chunk:
                            if v != u:
                                incoming[v] += 1
                                checked += 1
                assert len(incoming) == 1 << m
                assert set(incoming.values()) == {k-1}
                assert bad <= (h-1)*k
                assert t <= m-log2(k-1) <= t+1
                mixed += bad
    return checked, mixed


def compare(u, v, header):
    # Depth 0 is the edge of the old span.  A stage skips prior marked
    # boundaries and returns to depth 0, updating its index on the fresh side.
    m = len(u)
    ends = {min(1 << i, m) for i in range(m.bit_length()+1)}
    seen, saved = set(), []
    edges = stage = 0
    for end in sorted(ends):
        len_saved = len(saved)
        hit = False
        for pos in range(1, end+1):
            if pos > len_saved:
                saved.append(v[pos-1])
                hit |= u[pos-1] != saved[-1]
            if pos in ends and pos not in seen:
                assert pos == end
                seen.add(pos)
                break
        edges += 2*(header+end)
        assert len(saved) == min(1 << stage, m)
        if hit:
            j = next(i for i in range(m) if u[i] != v[i])
            assert end <= 2*(j+1)
            assert edges <= 2*header*(m.bit_length()+1) + 12*(j+1)
            assert saved + list(v[end:]) == list(v)
            return j
        stage += 1
    assert u == v


def stages():
    pairs = 0
    for m in range(1, 10):
        moment = 0
        for u in range(1 << m):
            for v in range(1 << m):
                j = compare(f"{u:0{m}b}", f"{v:0{m}b}", m.bit_length())
                moment += 2**((j if j is not None else m)/2)
                pairs += 1
        assert moment/(1 << (2*m)) < 2
    for m in range(10, 130):
        for j in range(m):
            assert compare("0"*m, "0"*j+"1"*(m-j), 19) == j
    return pairs


if __name__ == "__main__":
    print("labels, YES", labels())
    print("ordered pairs, mixed rows", blocks())
    print("stage comparisons", stages())
