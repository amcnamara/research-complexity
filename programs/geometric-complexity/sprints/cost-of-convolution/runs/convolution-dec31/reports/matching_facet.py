"""Check the fixed small odd-component facet test and odd-cut slack identity."""
from facet_control import affine_rank
from itertools import combinations, product


def pairings(xs):
    if not xs:
        yield ()
        return
    for i in range(1, len(xs)):
        for rest in pairings(xs[1:i]+xs[i+1:]):
            yield ((xs[0], xs[i]), *rest)


def test(r):
    edges = tuple(combinations(range(r), 2))
    pairs = tuple(pairings(tuple(range(r))))
    for matching in pairs:
        # The tight examples have just the matching minus one edge,
        # possibly with one other edge. At least one endpoint stays isolated.
        tight = set()
        for lost in matching:
            for extra in (None, *(e for e in edges if e not in matching)):
                hits = (set(matching)-{lost}) | ({extra} if extra else set())
                assert any(all(i not in e for e in hits) for i in lost)
                assert len(hits.intersection(matching)) == r//2-1
                tight.add(tuple(int(e in hits) for e in edges))
        assert affine_rank(tight) == len(edges)
        for x in product((0, 1), repeat=r):
            if sum(x) % 2:
                inside = sum(x[i] == x[j] for i, j in matching)
                crossing = sum(x[i] != x[j] for i, j in matching)
                assert r//2-1-inside == crossing-1 >= 0
    print(r, len(pairs), "facet checks,", len(pairs)*2**(r-1), "slack comparisons")


if __name__ == "__main__":
    for size in (4, 6, 8):
        test(size)
