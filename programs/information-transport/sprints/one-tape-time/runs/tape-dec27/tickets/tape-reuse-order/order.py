"""Finite checks for order.md. Uses only Python's standard library."""

from itertools import product
from math import isqrt


def target(k, v, j):
    """Where the middle block puts port j of vertex v."""
    a, b = divmod(v, k)
    if j in (1, 2):
        a = (a + 2 * b + j - 1) % k
    if j in (3, 4):
        b = (b + 2 * a + j - 3) % k
    return k * a + b


def middle(m):
    """List source coordinates in order of reading the middle copy."""
    k = isqrt(m // 5)
    out = list(range(m))
    for j in range(5):
        destinations = [target(k, v, j) for v in range(k*k)]
        assert sorted(destinations) == list(range(k*k))
        for v, u in enumerate(destinations):
            out[5*u+j] = 5*v+j
    assert sorted(out) == list(range(m))
    return out


def rotate(m):
    """A separate implementation moving entries by cyclic sweeps."""
    k = isqrt(m // 5)
    out = list(range(m))
    cycles = 0
    for v in range(k):
        for j in (1, 2, 3, 4):
            line = [5*(k*t+v if j <= 2 else k*v+t)+j for t in range(k)]
            for _ in range(2*v + int(j in (2, 4))):
                carry = out[line[-1]]
                for i in line:
                    out[i], carry = carry, out[i]
                cycles += 1
    assert cycles == 4*k*k - 2*k
    return out


def cut_check(m, order):
    """Prefix and suffix equality relations on seeds, at every cut."""
    seq = [*range(m), *order, *range(m)]
    left = [0] * m
    right = [0] * m
    for i in seq:
        right[i] += 1
    assert right == [3] * m
    # The first occurrence of i enters the prefix at i+1. Its last
    # occurrence leaves the suffix at 2m+i+1, independently of order.
    for t, i in enumerate(seq):
        assert (left[i] == 0) == (t == i)
        assert (right[i] == 1) == (t == 2*m+i)
        left[i] += 1
        right[i] -= 1
    assert right == [0] * m


def partitions(n):
    """One restricted growth word for each arbitrary partition of n slots."""
    def extend(a, next_unused):
        if len(a) == n:
            yield a
        else:
            for i in range(next_unused+1):
                yield from extend(a + (i,), max(next_unused, i+1))
    yield from extend((), 0)


def changes(a):
    return sum(x != y for x, y in zip(a, a[1:]))


def local_check():
    # First source bundle, middle destination bundle, first destination
    # anchor. Even allow the three groups to vary independently.
    count = 0
    for row in partitions(11):
        a, b, z = row[:5], row[5:10], row[10]
        cost = changes(a) + changes(b) + (b[0] != z)
        for j in range(1, 5):
            assert (a[0] != z) <= cost + (a[j] != b[j])
        count += 1
    assert count == 678570
    return count


def free_check(p, d):
    """All pairs of binary runs on small port systems T_j(v)=v+j mod p."""
    n = p*d
    middle_order = [((u-j) % p)*d+j for u in range(p) for j in range(d)]
    rows = [(a, sum(changes(a[i:i+d]) for i in range(0, n, d)))
            for a in product(range(2), repeat=n)]
    best = n
    for a, x in rows:
        e = sum(a[v*d] != a[((v+j) % p)*d]
                for v in range(p) for j in range(1, d))
        for b, y in rows:
            f = sum(a[i] != b[t] for t, i in enumerate(middle_order))
            assert e <= (d-1)*(x+y+f)
            if p <= 4*sum(a[::d]) <= 3*p:
                best = min(best, x+y+f)
    assert best == 2
    return len(rows)**2, best


def expansion_check(k):
    """All nonempty subsets of size at most half, with multiplicities."""
    p = k*k
    arcs = [(v, target(k, v, j)) for v in range(p) for j in range(1, 5)]
    smallest, count = 4*p, 0
    for mask in range(1, 1 << p):
        size = mask.bit_count()
        if 2*size > p:
            continue
        # Each distinct-endpoint forward edge contributes a crossing in
        # exactly one direction out of this set in the symmetrized graph.
        cross = sum(((mask >> u) ^ (mask >> v)) & 1 for u, v in arcs)
        assert 5*cross >= 2*size
        if 4*size >= p:
            smallest = min(smallest, cross)
        count += 1
    return count, smallest


if __name__ == "__main__":
    for m in range(1, 501):
        order = middle(m)
        assert rotate(m) == order
        for pi in (order, list(range(m)), list(reversed(range(m)))):
            cut_check(m, pi)
    print("cuts and rotations through m=500 passed")
    for p, d in [(3, 3), (4, 2)]:
        print("free binary", p, d, "pairs and balanced minimum", free_check(p, d))
    print("local partitions", local_check())
    for k in range(2, 5):
        print("torus", k, "sets and balanced minimum", expansion_check(k))
