"""Small exact tests for clauses with a single negative literal outside."""
from collections import Counter
from itertools import combinations
from math import factorial
from random import Random


def subs(x):
    start = x
    while True:
        yield x
        if x == 0:
            return
        x = (x - 1) & start


def bits(x):
    return [1 << i for i in range(x.bit_length()) if (x >> i) & 1]


def bad(g, x):
    return {v for v, p in g if v & x and not p & x}


def missed(g, x):
    return {v: p for v, p in g if not v & x and not p & x}


def small():
    counts = Counter()
    rnd = Random(811)
    for n in (4, 5, 6):
        all_bits = (1 << n)-1
        pool = [(i, p) for i in bits(all_bits) for p in subs(all_bits ^ i)
                if p.bit_count() <= 3]
        for _ in range(35):
            g = rnd.sample(pool, 1+rnd.randrange(12))
            inverse = {}
            for x in range(1 << n):
                if bad(g, x):
                    continue
                witnesses = missed(g, x)
                assert set(witnesses) == {i for i in bits(all_bits ^ x) if bad(g, x | i)}
                for d in subs(all_bits ^ x):
                    hits = bad(g, x | d)
                    assert all(i & d and i in witnesses for i in hits)
                    counts["extensions"] += 1
                    if all(i in witnesses and not d & witnesses[i] for i in bits(d)):
                        assert sum(hits) == d
                        key = x | d
                        assert key not in inverse
                        inverse[key] = x, d
                        counts["encodings"] += 1
            # Test the subset assertion on all passing completions.
            for x in range(1 << n):
                for d in subs(all_bits ^ x):
                    if bad(g, x | d):
                        continue
                    current = x
                    while bad(g, current):
                        _, support = next((i, p) for i, p in g if current & i and not current & p)
                        choice = bits(d & support)[0]
                        assert not current & choice
                        current |= choice
                        counts["steps"] += 1
                    assert current & (x | d) == current
                    assert set(missed(g, x | d)) <= set(missed(g, current))
                    counts["completions"] += 1
    return dict(counts)


def independent_counts():
    rnd = Random(8112)
    out = Counter()
    for u in (2, 3, 4):
        for s in (1, 2, 3):
            r = 10*u*s
            for _ in range(3):
                arcs = [set(rnd.sample(range(r), u-1))-{i} for i in range(r)]
                count = sum(all(j not in arcs[i] and i not in arcs[j]
                                for i, j in combinations(choice, 2))
                            for choice in combinations(range(r), s))
                assert count * (4**s)*factorial(s) >= r**s
                out[s] += count
    return dict(out)


def colors():
    counts = Counter()
    for u in range(2, 10):
        domain = (1 << u)-1
        for x in range(domain+1):
            w = x.bit_count()
            color = sum(i for i in range(u) if (x >> i) & 1) % u
            g = []
            for a in combinations(range(u), w+1):
                omit = [i for i in a if (sum(a)-i) % u == color]
                assert len(omit) <= 1
                i = (omit or a)[0]
                g.append((1 << i, domain ^ sum(1 << j for j in a)))
            assert not bad(g, x)
            assert set(missed(g, x)) == set(bits(domain ^ x))
            counts["words"] += 1
            counts["clauses"] += len(g)
            for y in subs(x):
                if not bad(g, y):
                    assert set(missed(g, x)) <= set(missed(g, y))
                    counts["smaller"] += 1
    return dict(counts)


if __name__ == "__main__":
    print(small(), independent_counts(), colors())
