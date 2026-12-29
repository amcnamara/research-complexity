"""Exhaust all double-transposition tables with fixed joining meridian."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "short-witness"))
from blocks import cycles, data, mul, pairs, perm, power, reverse, trace
from witness import joined, transitive


def replay():
    ops = data["ops"]
    a, one = ops["A"], perm(5)
    colors = [g for g in permutations(range(5)) if sorted(map(len, cycles(g))) == [1, 2, 2]]
    assert len(colors) == 15
    comb = [2, 3, 4, 5, 3, 4]
    cap = comb + [1, 2] * 5 + reverse(comb)
    caps = []
    for u, v in product(colors, repeat=2):
        left = pairs(u, v, a)
        t = trace(left, cap, first=4)
        if t:
            caps.append((left, t[3]))
    assert Counter(lam for _, lam in caps) == {one: 1, a: 8}

    source = None
    for p in range(0, 61, 2):
        knot = ops["expand"](ops["six"](60+p, 15, 15))
        _, diagram = joined([(pairs(a, a, a), cap), (pairs(a, a, a), knot)])
        pos = 2 + len(cap) + len(comb) + 1
        if source is None:
            source = diagram
            assert len(source) == 128 and source[pos-1:pos+61] == [-7]+[8]*60+[7]
        assert diagram == source[:pos] + [8]*p + source[pos:]
        unit = diagram[:pos+59] + [10] + [8]*(1+p) + [-10] + diagram[pos+60+p:]
        assert len(unit) == 130+p
        assert unit == source[:pos+59] + [10] + [8]*(1+p) + [-10] + source[pos+60:]
        counts, filled = Counter(), 0
        for c, b in product(colors, repeat=2):
            right = pairs(a, c, b)
            t = trace(right, knot)
            assert bool(t) == (power(mul(a, b), p) == power(mul(a, c), 15)
                               == power(mul(c, b), 15) == one)
            if not t:
                continue
            assert t[4] == 90+p
            counts[t[3]] += 1
            for left, lam in caps:
                top, word = joined([(left, cap), (right, knot)])
                assert word == diagram
                full = trace(top, word, first=4)
                assert full and full[3] == mul(lam, t[3])
                assert trace(top, unit, first=4) == full
                if mul(a, power(full[3], 15)) == one:
                    assert transitive(top)
                    filled += 1
        assert filled == 8*counts[one] + counts[a] and filled % 8 == 0
        classes = filled // 8
        assert sum(counts.values()) == 37 + 44*(p % 3 == 0) + 88*(p % 5 == 0)
        assert counts[a] == 24*(p % 4 != 0)
        assert classes == sum(counts.values()) - 21*(p % 4 != 0)
        assert (classes == 169) == (p % 60 == 0) and classes <= 169
        if p == 30:
            assert classes == 148
        print(p, sum(counts.values()), counts[one], counts[a], classes, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    print("increment, closing, identity, involution, joined classes")
    replay()
