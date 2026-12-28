"""Whole-factor certificates on finite positive products, including incomparable values."""

from itertools import combinations, product


def subsets(s):
    for k in range(len(s) + 1):
        for t in combinations(sorted(s), k):
            yield frozenset(t)


def tables(m, q):
    # 2 is the top, 0 and 1 are incomparable. Enumerate in descending order.
    words = sorted(product(range(3), repeat=m), key=lambda w: -w.count(2))
    up = {w: [w[:i] + (2,) + w[i + 1:] for i in range(m) if w[i] != 2]
          for w in words}
    p = {}

    def visit(i):
        if i == len(words):
            yield p
            return
        w = words[i]
        hi = min((p[u] for u in up[w]), default=q - 1)
        for a in range(hi + 1):
            p[w] = a
            yield from visit(i + 1)

    yield from visit(0)


def compare(m, q):
    full = frozenset(range(m))
    sets = list(subsets(full))
    words = list(product(range(3), repeat=m))
    supp = {x: frozenset(i for i in full if x[i] != 2) for x in words}
    faces = {}
    for pin in sets:
        for x in words:
            faces.setdefault((pin, tuple(x[i] for i in pin)), []).append(x)
    lower = {x: [(y, supp[y] - supp[x]) for y in words
                 if all(y[i] == x[i] for i in supp[x])] for x in words}
    count = tight = 0
    for p in tables(m, q):
        count += 1
        best = [m + 1] * (q + 1)
        for (pin, _), face in faces.items():
            span = max(map(p.get, face)) - min(map(p.get, face)) + 1
            for width in range(span, q + 1):
                best[width] = min(best[width], len(pin))
        for width in range(1, q + 1):
            via_hits = m + 1
            for x in words:
                edges = [e for y, e in lower[x] if p[y] + width <= p[x]]
                cost = next(len(t) for t in subsets(full - supp[x])
                            if all(t & e for e in edges))
                via_hits = min(via_hits, len(supp[x]) + cost)
            assert via_hits == best[width]
            assert m - via_hits >= m // ((q + width - 1) // width)
        r = m - best[1] + 1
        tight += r * q == m + 1
        for s in sets:
            a = min(p[x] for x in words if supp[x] <= s)
            assert (m - len(s)) // r <= a <= q - 1 - len(s) // r
    print("factors, colours, ordered tables, saturated", m, q, count, tight)


def counters():
    cases = 0
    for m in range(1, 55):
        for q in range(1, 24):
            for width in range(1, q + 1):
                cells = (q + width - 1) // width
                p = [width * (cells * a // (m + 1)) for a in range(m + 1)]
                assert p[-1] < q
                # On a count the attainable values form a consecutive run of levels.
                best = max(sum(start <= val < start + width for val in p)
                           for start in range(q))
                assert best == m // cells + 1
                cases += 1
    print("spaced counter cases", cases)


if __name__ == "__main__":
    compare(2, 2)
    compare(2, 3)
    compare(2, 4)
    compare(3, 2)
    counters()
