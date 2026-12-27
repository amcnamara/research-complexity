"""Three probes. Exact comparison of coupled single and simultaneous switches."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-adaptive"))
from coupling import orbits

groups = list(orbits(3))
i, j, s = [g for g in groups if len(g) == 6][:3]
B = factorial(9)//2
assert B % 2 == 0 and len(groups) == 104
idx = {x: (k, r) for k, g in enumerate(groups) for r, x in enumerate(g)}
I, J, S = (idx[g[0]][0] for g in (i, j, s))


def leaf(which, read):
    """The two equally frequent rank types in the first part."""
    if read(s[3*which]):
        return read(j[0]) ^ read(j[1])
    return read(i[0]) ^ read(i[3])


def split(read):
    """Here the selector itself lies in one comparison orbit."""
    a = read(i[3])
    if a:
        return read(j[0]) ^ read(j[3])
    return a ^ read(i[0])


def g(p):
    return 2*p*(1-p)


def main():
    a = list(range(len(groups)))
    k = [len(z)//2 for z in groups]
    # The second part has a rank for each matrix, all other ranks returning 0.
    # Its comparison of each input to the first element in its orbit must
    # detect every defect.  For size-three orbits, use the final floor(t/2)
    # positions as the flipped set so that the first position stays put.
    assert all(len(z) in (1, 2, 3, 6) for z in groups)
    assert sum(map(len, groups)) == 512 < B
    for z in groups:
        for table in product((0, 1), repeat=len(z)):
            hits = sum(y ^ table[0] for y in table)
            assert bool(hits) == (len(set(table)) > 1)
    means = [Q(0)]*6
    self_counts = []
    for h in product((0, 1), repeat=3):
        # Other background bits cancel from all comparisons.
        bg = dict(zip((I, J, S), h))

        def evaluate(active, tree):
            calls = []

            def read(x):
                calls.append(x)
                z, r = idx[x]
                return bg.get(z, 0) ^ (z in active and r >= len(groups[z])-k[z])

            out = tree(read)
            assert out in (0, 1) and len(calls) <= 3
            return out

        def fraction(active):
            return Q(sum(evaluate(active, lambda read: leaf(r, read))
                         for r in (0, 1)), 2)

        assert fraction(set()) == evaluate(set(), split) == 0
        p = fraction(set(a))
        isolated = [fraction({x}) for x in a]
        assert p == Q(1, 2) and all(x in (0, 1) for x in isolated)
        assert isolated[I] == 1-bg[S] and sum(isolated) == isolated[I]
        for n, val in enumerate((p, sum(isolated), p*p,
                                 sum(x*x for x in isolated), g(p), sum(map(g, isolated)))):
            means[n] += val/8
        self_counts.append((evaluate({I, J}, split),
                            evaluate({I}, split)+evaluate({J}, split)))
    assert means == [Q(1, 2), Q(1, 2), Q(1, 4), Q(1, 2), Q(1, 2), 0]
    assert set(self_counts) == {(1, 2), (1, 0)}
    assert sum(y-x for x, y in self_counts) == 0
    print("shared selector, full vs sum of isolated")
    for pos, label in enumerate(("mean", "second moment", "disagreement")):
        print(label, *means[2*pos:2*pos+2])
    print("selector inside comparison orbit", sorted(set(self_counts)))
    Dall = (means[4]+g(Q(sum(k), B)))/2
    Dsep = (means[5]+sum(g(Q(x, B)) for x in k))/2
    assert Dsep < Dall and Dall-Dsep > Q(249, 1000)
    print("two equal parts, simultaneous", Dall, "separate", Dsep)


if __name__ == "__main__":
    main()
