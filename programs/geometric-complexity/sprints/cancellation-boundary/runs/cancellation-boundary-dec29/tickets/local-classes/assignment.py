"""Concrete assignment faces for the matching depth control (fixed sizes)."""

from collections import Counter
from itertools import permutations, product
from math import factorial

from stretch import layouts


def chart(t, k, sigma, shifts):
    # Left/right labels each start with t endpoints. Every remaining
    # left row is a private spare. The right columns are the shifted pools.
    h = t*t
    paths, selector = [], {}
    for e in range(h):
        a, b = divmod(e, t)
        labels = [a]
        for j, layer in enumerate(sigma):
            center = t+layer*h+(e+shifts[layer]) % h
            spare = t+e*k+j
            labels.extend((center, spare))
        labels.append(b)
        edges = [(i, j) if r % 2 == 0 else (j, i)
                 for r, (i, j) in enumerate(zip(labels, labels[1:]))]
        selector[edges[-1]] = a, b
        paths.append(edges)
    return paths, selector


def images(t, k, paths, selector):
    n = t+k*t*t
    points = []
    for matching in permutations(range(t)):
        s = set()
        for e, edges in enumerate(paths):
            a, b = divmod(e, t)
            s.update(edges[int(matching[a] != b)::2])
        assert len(s) == n
        assert {a for a, b in s} == {b for a, b in s} == set(range(n))
        assert {selector[q] for q in s if q in selector} == set(enumerate(matching))
        points.append(frozenset(s))
    return points


def check_read(t, k, key):
    sigma, shifts = key
    h = t*t
    paths, selector = chart(t, k, *key)
    points = images(t, k, paths, selector)
    # Sum the private rows back from the b end. The sole nonzero
    # center in the sum is in the next pool, with signed coefficient.
    for x, y in zip(points, points[1:]):
        change = Counter(x)
        change.subtract(y)
        for (last, b), (a, _) in selector.items():
            amplitude = change[last, b]
            e = a*t+b
            z = Counter()
            for j in reversed(range(k)):
                row = t+e*k+j
                for c in range(t, t+k*h):
                    z[c] += change[row, c]
                expected = t+sigma[j]*h+(e+shifts[sigma[j]]) % h
                assert z == Counter({expected: -amplitude})
    return points


def values(vector, p):
    return sum(vector.get(a, 0) for a in p)


def transverse():
    # At t=2,k=1 the four section spaces are lines. Avoid three comparison
    # vectors and verify all optimizers on the complete 6 by 6 assignment.
    chords = []
    for key in layouts(1, 4, True):
        paths, selector = chart(2, 1, *key)
        first, second = images(2, 1, paths, selector)
        d = Counter(first)
        d.subtract(second)
        chords.append(d)
    allowed = {edge for edges in paths for edge in edges}
    # Give one private coordinate of each of the first three placements
    # nonzero price, outside the last face. Distinct powers prevent ties.
    w = Counter({edge: -1 for edge in product(range(6), repeat=2) if edge not in allowed})
    for j, d in enumerate(chords[:-1]):
        e = next(q for q in sorted(d) if d[q] and q not in allowed)
        w[e] -= 3**(j+1)
    for j, d in enumerate(chords):
        assert (sum(w[q]*a for q, a in d.items()) == 0) == (j == 3)
    universe = [frozenset(enumerate(p)) for p in permutations(range(6))]
    winners = {p for p in universe if values(w, p) == 0}
    assert winners == {first, second}
    for probe in product((-1, 0, 1), repeat=4):
        v = {q: probe[2*i+j] for q, (i, j) in selector.items()}
        scores = {p: 10*values(w, p)+values(v, p) for p in universe}
        top = max(scores.values())
        assert top == max(probe[0]+probe[3], probe[1]+probe[2])
        assert {p for p in universe if scores[p] == top} == {
            p for p in winners if values(v, p) == top}
    print("transverse", len(universe), "assignments", len(winners), "tied", 3**4, "probes")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    transverse()
    for t, k in ((2, 3), (3, 2)):
        count = 0
        for key in layouts(k, t*t, True):
            check_read(t, k, key)
            count += 1
        assert count == factorial(k)*(t*t)**k
        print("assignment", t, k, "placements", count)
