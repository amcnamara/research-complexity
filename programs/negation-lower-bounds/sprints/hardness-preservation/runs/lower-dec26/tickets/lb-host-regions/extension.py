"""Nonmonotone failures, disjoint masks and the weighted guessing tree."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random


# Enumerate all subsets by the original mask, including zero.
def sub(x):
    y = x
    while True:
        yield y
        if not y:
            return
        y = (y-1) & x


def minimal(xs):
    return sorted(x for x in xs if not any(y != x and x & y == y for y in xs))


def danger(f, a, full):
    assert f[a]
    return minimal([s for s in sub(full ^ a) if not f[s | a]])


def tree(funcs, stop, rate):
    # At the small rate below, the minimal failures themselves
    # give a cheap cover. A subedge may be used instead.
    full = len(funcs[0])-1
    nodes = {}
    def visit(a):
        chosen = next((i for i, f in enumerate(funcs) if f[a]), None)
        edges = []
        if chosen is not None and a.bit_count() < stop:
            edges = danger(funcs[chosen], a, full)
            if len(edges) > 1:
                common = full
                for b in edges:
                    common &= b
                if common:
                    edges = [common & -common]
            assert sum(rate**e.bit_count() for e in edges) <= F(1, 2)
        nodes[a] = (chosen, edges)
        for e in edges:
            assert e and not e & a
            visit(a | e)
    visit(0)
    return nodes


def checks():
    rng = Random(418)
    full = 63
    calls = Counter()
    high = F(1, 64)
    low = high / 7
    for _ in range(90):
        funcs = [[rng.random() < 0.6 for _ in range(full+1)] for _ in range(5)]
        # The last function is the true column throughout. Varying
        # the others arbitrarily permits restorations after a failure.
        funcs.append([True]*(full+1))
        for stop in (2, 3, 5):
            nodes = tree(funcs, stop, high)
            def weight(a):
                total = low**a.bit_count()
                tail = total if a.bit_count() >= stop else 0
                for child in nodes[a][1]:
                    s, t = weight(a | child)
                    total += s
                    tail += t
                return total, tail
            total, tail = weight(0)
            assert total <= 2 and 7**stop * tail <= 2
            calls["trees"] += 1
            for hidden in range(1, full+1):
                if any(f[hidden] for f in funcs[:-1]):
                    continue
                todo = [0]
                while todo:
                    a = todo.pop()
                    chosen, edges = nodes[a]
                    assert not a & ~hidden
                    if a.bit_count() >= stop:
                        calls["budget"] += 1
                    elif chosen == len(funcs)-1:
                        calls["recovered"] += 1
                    else:
                        moves = [a | e for e in edges if not e & ~hidden]
                        assert moves
                        calls["branch"] += 1
                        calls["large"] += min((b ^ a).bit_count() for b in moves) > 1
                        todo.extend(moves)
    return dict(calls)


def colors():
    # Three disjoint masks of marginal 1/4. Verify the hit lower
    # bound against every passing word of several predicates.
    rng = Random(321)
    tested = high = 0
    for _ in range(8):
        f = [rng.randrange(2) for _ in range(16)]
        for a in range(16):
            if not f[a]:
                continue
            bad = danger(f, a, 15)
            if not bad:
                continue
            probs = Counter()
            for color in product(range(4), repeat=4):
                masks = [sum(1 << i for i, c in enumerate(color) if c == j)
                         for j in range(3)]
                hits = sum(any(m & b == b for b in bad) for m in masks)
                all_free = sum(masks)
                needed = [b for b in bad if b & all_free == b]
                least = min(path.bit_count() for path in sub(all_free)
                            if all(path & b for b in needed))
                assert least >= hits
                probs[hits] += 1
                tested += 1
            mean = sum(a*b for a, b in probs.items())/256
            if mean >= 1.5:
                assert 3*(256-probs[0]) >= 256
                high += 1
    return tested, high


if __name__ == "__main__":
    print(checks(), colors())
