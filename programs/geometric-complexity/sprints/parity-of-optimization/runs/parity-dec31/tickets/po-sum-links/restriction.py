"""Check the all-dimension incidence pullbacks as integer linear maps."""
from collections import Counter
from itertools import combinations, product


def coords(k):
    return [()] + [(i,) for i in range(1, k+1)] + list(combinations(range(1, k+1), 2))


def price(k, j, a, w):
    z = dict.fromkeys(coords(k), 0)
    z[()] = w[()] - w[j,] - a*(w[1,]+w[1, j])
    for l in range(j+1, k+1):
        z[l,] = w[l,]+w[j, l]+a*w[1, l]
    for e in combinations(range(j+1, k+1), 2):
        z[e] = w[e]
    return z


def wall(w, x):
    return w[()] - sum(v for q, v in w.items() if q and set(q) <= x)


def basis(k, q):
    return {p: int(p == q) for p in coords(k)}


def check(k, counts):
    coordinates = coords(k)
    extra = [p for p in coordinates if p not in [(), (1,), (1, 2)]]
    w0 = {p: -(256**(i+1)) if p in extra else 0 for i, p in enumerate(coordinates)}
    seen = set()
    for j, a in product(range(2, k+1), (0, 1)):
        counts["maps"] += 1
        for q in coordinates:
            if q and min(q) <= j:
                continue
            # A preimage supported entirely in the free coordinates.
            p = q if q else (j,)
            assert p in extra
            w = basis(k, p)
            if not q:
                w[p] = -1
            assert price(k, j, a, w) == basis(k, q)
            counts["basis lifts"] += 1
        for size in range(k-j+1):
            for tail in combinations(range(j+1, k+1), size):
                x = frozenset(tail) | {j} | ({1} if a else set())
                assert x not in seen
                seen.add(x)
                assert wall(w0, x) > 0
                for q in coordinates:
                    w = basis(k, q)
                    assert wall(w, x) == wall(price(k, j, a, w), set(tail))
                    counts["coefficient identities"] += 1
                for s, h in product((-1, 1), repeat=2):
                    w = w0.copy()
                    w[()], w[1,], w[1, 2] = 5, s, h
                    assert wall(w, x) > 0
                    counts["positive extra walls"] += 1
    assert len(seen) == 2**k-2
    assert wall(w0, set()) == wall(w0, {1}) == 0


if __name__ == "__main__":
    counts = Counter()
    for k in range(2, 9):
        check(k, counts)
    print("Sizes 2 to 8", dict(counts))
