"""A small full-grid backup test, independent of the asymptotic block sizes."""
from itertools import combinations, product
from random import Random

from checks import rank


def target(c):
    return [tuple(ci * (l == j) for ci in c for l in range(3)) for j in range(3)]


def main():
    # Three outputs, 3 by 3 data, 12 sign labels. The sign store is just
    # one table per output. Its anchored requests each use three labels.
    words = [(1, *z) for z in product((0, 1), repeat=2)]
    old = [w for c in words for w in target(c)]
    for x in product((-1, 1), repeat=3):
        c = (1, (1+x[0]*x[1])//2, (1+x[0]*x[2])//2)
        assert c in words
        assert tuple(x[0]*v for v in (c[0], 2*c[1]-c[0], 2*c[2]-c[0])) == x
    base = [tuple(int(i == j) for i in range(9)) for j in range(9)] + [(0,)*9]*3
    rng = Random(19057)
    A = [[rng.randrange(-10000, 10001) for _ in range(9)] for _ in range(3)]
    added = [tuple(v+sum(i**k*A[k][j] for k in range(3)) for j, v in enumerate(row))
             for i, row in enumerate(base)]
    assert len(old) + len(added) <= 3**3
    count = 0
    for c in words:
        sub = target(c)
        for i in range(4):
            for labels in combinations(old, i):
                joint = sub + list(labels)
                before = rank(joint)
                if before == rank(labels):
                    assert i == 3 and set(labels) == set(sub)
                for j in range(1, 4-i):
                    for extra in combinations(added, j):
                        assert rank(joint + list(extra)) == before + j
                        count += 1
    # The shared last three labels interpolate the masks of every grid label.
    # Testing each stored matrix identity suffices for all grid words.
    for i in range(9):
        for j in range(9):
            twice = ((i-10)*(i-11)*added[9][j]
                     - 2*(i-9)*(i-11)*added[10][j]
                     + (i-9)*(i-10)*added[11][j])
            assert 2*added[i][j]-twice == 2*base[i][j]
    print("grid test, mixed subsets", count, "entry identities", 9**2,
          "grid size", (3**4)**3, "storage", len(old)+len(added))


if __name__ == "__main__":
    main()
