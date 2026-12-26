"""Finite checks for the affine design and the direct-input upper bound."""

from itertools import combinations, permutations, product


def bisect(b, i, j):
    """Return the end of a step from b[i] to b[j] in an arbitrary binary word."""
    assert b[i] != b[j] and i < j
    while j - i > 1:
        k = (i + j) // 2
        if b[k] == b[i]:
            i = k
        else:
            j = k
    return j


def bisections():
    total = conflicts = 0
    for d in range(2, 8):
        for internal in product((0, 1), repeat=2 * d - 2):
            a = (0, *internal[: d - 1], 0)
            b = (0, *internal[d - 1 :], 1)
            j = bisect(b, 0, d)
            for x in product((0, 1), repeat=d):
                total += 1
                if a[j]:
                    assert a[j] + b[j] != 1
                elif not x[j - 1]:
                    assert b[j - 1] + a[j] + x[j - 1] != 1
                for lo, hi in combinations([i + 1 for i in range(d) if x[i]], 2):
                    conflicts += 1
                    if b[lo] == 0:
                        k = lo
                    elif b[hi - 1] == 1:
                        assert b[hi - 1] + a[hi] + x[hi - 1] != 1
                        continue
                    else:
                        k = bisect(b, lo, hi - 1)
                    assert b[k] == 0
                    if a[k]:
                        assert b[k - 1] + a[k] + x[k - 1] != 1
                    else:
                        assert a[k] + b[k] != 1
    return total, conflicts


def split(x):
    """An old exactly-one star. Each tuple is a split vertex's incident word."""
    prefix = [0]
    for bit in x:
        prefix.append(prefix[-1] + bit)
    for i, bit in enumerate(x, start=1):
        port = [bit]
        if i > 1:
            port.append(prefix[i - 1])
        if i < len(x):
            port.append(1 - prefix[i])
        yield tuple(port)
        if i < len(x):
            yield (1 - prefix[i], prefix[i])


def split_check():
    orders = 0
    for d in range(2, 22):
        for chosen in range(d):
            x = tuple(int(i == chosen) for i in range(d))
            sites = list(split(x))
            assert len(sites) == 2 * d - 1
            for site in sites:
                for edges in permutations(site):
                    orders += 1
                    prev = 0
                    for edge in edges:
                        cur = prev + edge
                        assert edge in (0, 1) and cur == (prev | edge)
                        assert edge * prev == 0
                        prev = cur
                    assert prev == 1
    return orders


def moments(p):
    """All matching monomials up to degree p-2 times each old vertex sum."""
    left = range(p - 1)
    right = range(2 * p - 1)
    c = [1]
    for i in range(p - 1):
        c.append(c[-1] * pow(-1 - i, -1, p) % p)
    checks = 0
    for j in range(p - 1):
        for rows in combinations(left, j):
            for cols in permutations(right, j):
                for side, other, used, occupied in (
                    (left, right, rows, cols),
                    (right, left, cols, rows),
                ):
                    for i in side:
                        total = 0
                        for k in other:
                            if i in used:
                                if occupied[used.index(i)] == k:
                                    total += c[j]
                            elif k not in occupied:
                                total += c[j + 1]
                        assert (total - c[j]) % p == 0
                        checks += 1
    return checks


def counts():
    """Check the size, odd order and side imbalance formulas."""
    for p in (3, 5, 7, 11):
        e, u = (p - 1) * (2 * p - 1), 3 * p - 2
        vertices, edges = 4 * e - u, 5 * e - 2 * u
        assert vertices % 2 == 1
        assert (2 * e - (p - 1)) - (2 * e - (2 * p - 1)) == p
        assert 8 * edges - vertices == 36 * e - 15 * u
        assert 3 * edges < 30 * p**2


if __name__ == "__main__":
    counts()
    print("Words and collisions", bisections())
    print("Local singleton orders", split_check())
    print("Star moment equalities", [(p, moments(p)) for p in (3, 5)])
