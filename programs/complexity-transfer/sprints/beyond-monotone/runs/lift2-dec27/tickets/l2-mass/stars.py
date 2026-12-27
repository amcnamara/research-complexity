"""Small exact checks of the law, local comparisons, and group bounds."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def parity(a):
    return a.bit_count() % 2


def subsets(a):
    s = a
    while True:
        yield s
        if not s:
            return
        s = (s - 1) & a


def local_codes():
    # Four singleton inputs, four output ports, arbitrary singleton images.
    # OR extension gives the smallest monotone image on every hyperplane.
    rigid = 0
    for code in product(range(16), repeat=4):
        for a, b in combinations(range(4), 2):
            outside = [x for x in range(4) if x not in (a, b)]
            if any(not code[x] & ~(code[a] | code[b]) for x in outside):
                break
        else:
            rigid += 1
            assert sorted(code) == [1, 2, 4, 8]
    assert rigid == 24
    print("two-bit local maps", 16**4, "rigid", rigid)


def k4():
    edges = tuple(combinations(range(4), 2))
    stars = [sum(1 << j for j, e in enumerate(edges) if w in e) for w in range(4)]
    full = (1 << 6) - 1
    # All R-balls are the full graph. At most one star can be selected.
    support = Counter()
    events = Counter()
    rows = list(range(full + 1))
    odd = [r for r in range(16) if parity(r)]
    extensions = 0
    for marks in range(16):
        w = marks.bit_length() - 1 if marks.bit_count() == 1 else None
        options = [a for a in subsets(stars[w]) if a] if w is not None else [0]
        for a in options:
            d = full ^ stars[w] ^ a if w is not None else full
            support[d] += Fraction(1, 16 * len(options))
            for r in odd:
                if w is None:
                    continue
                events[w, a, (r >> w) & 1] += Fraction(1, 16 * len(options) * 8)
                for x in subsets(stars[w]):
                    if parity(x & d) == (r >> w) & 1:
                        continue
                    assert any((y & stars[w]) == x and all(
                        parity(y & d & star) == (r >> v) & 1
                        for v, star in enumerate(stars) if v != w) for y in rows)
                    extensions += 1
    assert sum(support.values()) == 1 and len(events) == 56
    assert set(events.values()) == {Fraction(1, 224)}
    assert min((a & b).bit_count() for a in support for b in support) >= 2

    # Collapse the all-zero singleton at vertex zero onto a different tuple.
    # For this substitution the minimal receiver accepting all rows is the
    # union of their upper sets. Measure exact rejection, including demands.
    def code(w, x):
        return 1 if w == 0 and x == 0 else x

    images = {tuple(code(w, x & s) for w, s in enumerate(stars)) for x in rows}
    mass = Fraction()
    missing = set()
    for d, prob in support.items():
        for r in odd:
            seen = [{code(w, x) for x in subsets(s)
                     if parity(x & d) == (r >> w) & 1} for w, s in enumerate(stars)]
            accepted = any(all(z[w] in seen[w] for w in range(4)) for z in images)
            if not accepted:
                mass += prob / 8
            elif d & ~stars[0] == full & ~stars[0]:
                missing.add((d & stars[0], r & 1))
    assert 0 < mass < 1
    assert all((a, bit) in missing for a in subsets(stars[0])
               if a & 1 for bit in (0, 1))
    print("K4 support masks", len(support), "local events", len(events),
          "extensions", extensions, "collapsed rejection mass", mass)


def twins():
    # Twin lift of K4. Count each cut once and all packet partitions.
    vertices = set(range(8))
    edges = [(i, j) for i, j in combinations(sorted(vertices), 2) if i // 2 != j // 2]

    def cut(W):
        return {i for i, (u, v) in enumerate(edges) if (u in W) != (v in W)}

    counter = Counter(len(cut({i for i in vertices if a >> i & 1})) for a in range(1, 128))
    assert counter[6] == 8 and sum(counter.values()) == 127
    assert min(k for k in counter if k != 6) > 6

    def partitions(n):
        if not n:
            yield ()
            return
        for part in partitions(n - 1):
            yield part + ({n - 1},)
            for i, w in enumerate(part):
                yield part[:i] + (w | {n - 1},) + part[i + 1:]

    # Test full rank and 24 different one-coordinate losses. A lost edge
    # contributes at most once at each endpoint to the total local deficit.
    checked = 0
    for part in partitions(8):
        cuts = [cut(w) for w in part]
        for omitted in [set()] + [{e} for e in range(len(edges))]:
            ranks = [len(c - omitted) for c in cuts]
            assert sum(map(len, cuts)) - sum(ranks) <= 2 * len(omitted)
            if not omitted and max(ranks) <= 6 and max(map(len, part)) <= 4:
                assert len(part) == 8
            checked += 1
    print("twin cut counts", dict(counter), "group cases", checked)


if __name__ == "__main__":
    local_codes()
    k4()
    twins()
