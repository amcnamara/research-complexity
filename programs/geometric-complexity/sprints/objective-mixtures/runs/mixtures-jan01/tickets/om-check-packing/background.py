"""A tight single-copy test can give the wrong slack column.
All prices and readings here are exact. No optimization is required.
"""
from collections import Counter
from itertools import combinations, product


def flat(i):
    return (i, i, i)


def edges(t):
    return tuple(combinations(enumerate(t), 2))


def price(law):
    return Counter(e for t in law for e in edges(t))


def height(t):
    # Disjoint spikes including one on the old banks.
    i, j, k = t
    return 4 * int(t == flat(1) or (i >= 4 and i % 2 == 0 and j == k == i+1))


def cube(a, b):
    return list(product(*zip(a, b)))


def path(length):
    for i in range(3, 3 + 2*length):
        u = flat(0 if i == 3 else i)
        v = flat(i+1)
        even, odd = [], []
        for t in cube(u, v):
            (odd if t.count(i+1) % 2 else even).append(t)
        assert even[0] == u and odd[-1] == v
        assert price(even) == price(odd)
        gain = sum(map(height, even)) - sum(map(height, odd))
        assert gain == 4 * int(i % 2 == 0)
        yield u, v, even, odd, gain


def readings(length, colors):
    """Construct a second winner that pays nothing on the fixed background."""
    q = {}
    for i, j in combinations(range(3), 2):
        for a, b in product(range(4), repeat=2):
            q[(i, a), (j, b)] = -length * (
                colors[i, a]*colors[j, b] + int((i, j) == (0, 1)))

    def value(t):
        return sum(q[e] for e in edges(t))

    remaining = 4*length
    for u, v, even, odd, gain in path(length):
        target = {t: height(t) for t in even + odd}
        target[u] -= remaining
        remaining -= gain
        target[v] -= remaining
        assert value(u) == target[u]
        # First set the two free edges at each one-fresh corner,
        # then the sole free edge at each two-fresh corner.
        for t in odd[:-1] + even[1:]:
            new = [e for e in edges(t) if e not in q]
            assert len(new) == (2 if t in odd else 1)
            for e in new:
                q[e] = 0
            q[new[-1]] = target[t]-value(t)
        assert all(value(t) == target[t] for t in target)
    assert remaining == 0
    return q


def comparison(colors):
    def mono(t):
        return len({colors[i, a] for i, a in enumerate(t)}) == 1

    law = []
    rows = list(product((2, 3), repeat=3))
    for t in rows:
        if not mono(t):
            row = [t]
        elif colors[0, t[0]] == 1:
            row = cube(t, flat(0))[1:-1]
        else:
            row = cube(t, flat(1))[1:-1] + cube(flat(1), flat(0))[1:-1]
        law += row + [(0, 0, 1)]*(12-len(row))
    assert len(law) == 12*len(rows)
    assert all(not mono(t) and height(t) == 0 for t in law)
    return law, rows, mono


def check(length):
    J, converted = [], []
    for u, v, even, odd, _ in path(length):
        J.extend(even[1:])
        converted.extend(odd[:-1])
    converted.append(v)
    assert price(J + [flat(0)]) == price(converted)
    assert not any(map(height, converted))
    M = 4
    D = M*length
    assert sum(map(height, J)) == D
    assert D > 4*M
    size = 4 + 2*length
    labels = list(product(range(3), range(size)))
    physical = []
    for tri in combinations(labels, 3):
        bound = height(tuple(a for _, a in tri)) if len({i for i, _ in tri}) == 3 else 0
        physical.append((tuple(combinations(tri, 2)), bound))
    errors = fixed = 0
    for bits in product((-1, 1), repeat=6):
        colors = {(i, a): (-1 if a == 0 else 1 if a == 1 else bits[2*i+a-2])
                  for i, a in product(range(3), range(4))}
        mixed, rows, mono = comparison(colors)
        q = readings(length, colors)
        limit = 1 + 2*max(map(abs, q.values()))
        assert all(sum(q.get(e, -limit) for e in es) <= h for es, h in physical)

        def payment(law):
            return sum(q[e] for t in law for e in edges(t))

        assert payment(J) == D and payment(mixed) == 0
        assert payment([flat(0)]) == -D
        for copies in (1, 2):
            # The converted representation gives an upper certificate.
            # q attains it, and the zero array also attains it for one copy.
            before = copies*J + [flat(0)]
            after = (copies-1)*J + converted
            assert price(before) == price(after)
            upper = sum(map(height, after))
            assert payment(before) == upper == (copies-1)*D
        # At zero the two residuals are both -D. At q they are -D and 0.
        assert -D-D < -2*M-D <= -D+0
        assert -D < -3*M
        for t in rows:
            r = payment([t])
            assert r == -D*int(mono(t))
            errors += int(not mono(t))  # the zero winner predicts >1 everywhere
            assert abs(M-r-D*int(mono(t))) == M
            fixed += 1
    print("length, physical triples, mixed errors at zero, repaired rows",
          length, len(physical), errors, fixed)


if __name__ == "__main__":
    check(6)
    # The full stated length also has zero connector drops and the
    # prescribed positive box drops. Check it without materializing a lift.
    length = 131072
    assert sum(g for *_, g in path(length)) == 4*length
    print("full prefix gain", 4*length)
