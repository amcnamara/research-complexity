"""All labelled graphs that can change when six-step returns are suppressed."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import factorial


def completions(n):
    g = [{(v-1) % 6, (v+1) % 6} for v in range(6)] + [set() for _ in range(n-6)]
    pairs = [(x, y) for x, y in combinations(range(n), 2) if y not in g[x]]

    def visit(j):
        yield g
        for i in range(j, len(pairs)):
            x, y = pairs[i]
            if max(len(g[x]), len(g[y])) == 3:
                continue
            g[x].add(y)
            g[y].add(x)
            yield from visit(i+1)
            g[x].remove(y)
            g[y].remove(x)
    yield from visit(0)


def number(g):
    def grow(path):
        if len(path) == 6:
            return int(path[0] in g[path[-1]] and path[1] < path[-1])
        return sum(grow(path+(v,)) for v in g[path[-1]] if v > path[0] and v not in path)
    return sum(grow((i,)) for i in range(len(g)))


def score(g, r):
    a = g[r]
    if not a:
        return True, True
    b = set().union(*(g[x] for x in a)) - a - {r}
    c = set().union(*(g[x] for x in b)) - a - b - {r}
    ok = [x for x in c if g[x] <= b]
    return bool(ok), any(g[x] <= g[y] for x in ok for y in a)


def test(n):
    counts = Counter()
    labels = factorial(n)//(12*factorial(n-6))
    for g in completions(n):
        full, short = map(sum, zip(*(score(g, r) for r in range(n))))
        change = int(2*full == n)-int(2*short == n)
        counts[change, number(g)] += 1
    total = Counter()
    for (delta, cycles), size in sorted(counts.items()):
        total[delta] += Fraction(labels * size, cycles)
    print(n, "labelled cycles", labels, "completions", sum(counts.values()),
          "nonzero bins", {k: c for k, c in sorted(counts.items()) if k[0]})
    assert all(t.denominator == 1 for t in total.values())
    print("gain", total[1], "loss", total[-1], "difference", total[1]-total[-1])
    return total[1]-total[-1]


if __name__ == "__main__":
    assert test(6) == 0
    assert test(8) == 187320
