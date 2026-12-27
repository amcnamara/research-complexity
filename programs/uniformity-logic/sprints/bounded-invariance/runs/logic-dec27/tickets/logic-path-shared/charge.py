"""Exact controls for the lower bound, including unequal part sizes."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-adaptive"))
from coupling import orbits, reference


def g(x):
    return 2*x*(1-x)


def deficit(values):
    p, m = sum(values), max(values)
    assert 0 <= m <= p <= 1
    cross = sum(map(g, values))-g(p)
    assert cross >= 2*p*(p-m)
    assert (1-2*m)**2 <= 2*(1-2*p)**2 + 4*cross
    return cross


def tree(r, read):
    """The reference rank pins two orbits. Complement the common output.
    Other ranks may read one matrix, repeat it, or change their second query.
    """
    if r == 0:
        read(0, 0)
        read(1, 0)
        return 1
    i = 2 + r % 5
    j = (r//5) % 6
    first = read(i, j)
    if r % 11 == 0:
        return 1
    if r % 7 == 0:
        read((i+1) % 7, first)
        return 1
    k = j if not r % 13 else (j+1+2*first) % 6
    return int(first == read(i, k))


def compare():
    f0 = reference(3)
    groups = [a for a in orbits(3) if len(a) == 6 and sum(f0[x] for x in a) == 3][:7]
    assert len(groups) == 7
    sizes = (1, 2, 5, 17, 35)
    n = sum(sizes)
    assert factorial(9) % n == 0
    ranks = range(n)
    for bits in product((0, 1), repeat=7):
        assert all(tree(r, lambda i, j: bits[i]) == 1 for r in ranks)

    values = {}
    for mask in range(32):
        def read(i, j):
            return int(i >= 2 and (mask >> (i-2)) & 1 and f0[groups[i][j]])

        actual = [1-tree(r, read) for r in ranks]
        singles = [1 << i for i in range(5) if mask & (1 << i)]
        if len(singles) > 1:
            assert actual == [sum(values[a][r] for a in singles) for r in ranks]
        values[mask] = actual

    def mean(mask, offset, k):
        return Q(sum(values[mask][offset:offset+k]), k)

    offset, winner = 0, {}
    full = sep = direct = cross = Q(0)
    for k in sizes:
        w = Q(k, n)
        a = [mean(1 << i, offset, k) for i in range(5)]
        p = mean(31, offset, k)
        assert sum(a) == p
        j = a.index(max(a))
        winner[j] = winner.get(j, 0)+2*w*g(a[j])
        full += w*g(p)
        sep += w*sum(map(g, a))
        cross += w*deficit(a)
        part = values[31][offset:offset+k]
        direct += Q(sum(x != y for x in part for y in part), k*n)
        offset += k
    assert direct == full and sep-full == cross > 0
    assert 1-sum(winner.values()) <= 2*(1-2*full)+4*cross
    print(f"unequal sizes {sizes}, D={full}, separate={sep}, cross={cross}")


if __name__ == "__main__":
    count = 0
    for size in range(1, 16):
        for xs in product(range(size+1), repeat=4):
            if sum(xs) <= size:
                deficit([Q(x, size) for x in xs])
                count += 1
    print(f"{count} four-orbit arrays")
    compare()
