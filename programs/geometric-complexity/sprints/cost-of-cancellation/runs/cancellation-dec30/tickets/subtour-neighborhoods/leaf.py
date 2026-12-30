"""One-leaf projection on the affine basis of the degree image."""
from itertools import combinations

from replay import exposed, trees


def check(n):
    leaf = n - 1
    E = list(combinations(range(n), 2))
    I = list(combinations(range(leaf), 2))
    d = len(I)
    P = trees(n, E)
    core = trees(leaf, I)
    w = tuple(int(e in I) for e in E)
    face = exposed(P, w)[1]
    # Any fixed translation is removed before the rest of the map.
    translation = {e: 3*i - 5 for i, e in enumerate(E)}
    checks = 0
    for a in range(leaf):
        ref = tuple(int(e == (a, leaf)) for e in E)
        winners = exposed(face, ref)[1]
        assert winners == exposed(P, tuple(2*x+y for x, y in zip(w, ref)))[1]
        assert len(winners) == len(core)
        for h in range(-1, n):
            # h = -1 gives zero, and each other h gives a unit vector.
            degree = {e: int(h in e) for e in E}
            image = set()
            for tree in winners:
                shifted = {e: t + translation[e] + degree[e] for e, t in zip(E, tree)}
                z = {e: shifted[e] - translation[e] for e in E}
                raw = tuple(z[i, j] - z[i, leaf] - z[j, leaf] + int(a in (i, j))
                            for i, j in I)
                correction = leaf - 1 - sum(raw)
                assert correction == d * 2 * int(h == leaf)
                x = tuple(v + correction // d for v in raw)
                assert x == tuple(t for e, t in zip(E, tree) if e in I)
                image.add(x)
                checks += 1
            assert image == core
    print(n, "vertices, primary winners, core trees, basis checks",
          len(face), len(core), checks)


if __name__ == "__main__":
    for size in (4, 6):
        check(size)
