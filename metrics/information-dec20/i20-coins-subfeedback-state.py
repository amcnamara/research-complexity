"""Rational tests on a singular observation using orthogonal projections."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product


def score(kind, n, y):
    s = 0
    for i in range(n):
        b = y >> i & 1
        if kind == 0:
            s ^= b
        elif kind == 1:
            s = (s + (i+1)*b) % 3
        else:
            s = ((s+1) % 3) if b else (s if i % 2 else 0)
    return Q(s+1, 4)


def posterior(records, key):
    moments = defaultdict(Q)
    mass = defaultdict(Q)
    for x, y, p, f in records:
        a = key(x, y)
        moments[a] += p*f
        mass[a] += p
    return {a: moments[a]/m for a, m in mass.items()}


def energy(records, key):
    cond = posterior(records, key)
    return sum(p*cond[key(x, y)]**2 for x, y, p, f in records)


def parts(records, active):
    energies = {}
    for mask in range(active+1):
        if mask & ~active:
            continue
        second = energy(records, lambda x, y: y & mask)
        energies[mask] = second - sum(v for sub, v in energies.items() if not sub & ~mask)
        assert energies[mask] >= 0
    return energies


def test(n, kind):
    # X fair. Y=0 at input zero and Y fair at input one. Squared
    # conditional expectation contraction on centered Y is 1/3.
    allbits = (1 << n)-1
    points = [(x, y, Q(1, 2**(n+x.bit_count())), score(kind, n, y))
              for x in range(1 << n) for y in range(1 << n) if not y & ~x]
    assert sum(p for x, y, p, f in points) == 1
    obs = [(0, y, Q(3**(n-y.bit_count()), 4**n), score(kind, n, y))
           for y in range(1 << n)]
    delta = Q(1, 4)
    rho = 1-delta*(1-Q(1, 3))
    v = parts(obs, allbits)
    lhs = 0
    for mask in range(1 << n):
        t = mask.bit_count()
        lhs += delta**t*(1-delta)**(n-t)*energy(points, lambda x, y: (x, y & ~mask))
        after = 0
        for w in range(1 << n):
            if w & ~mask:
                continue
            reduced = [row for row in obs if row[1] & mask == w]
            after += sum(val*rho**s.bit_count() for s, val in parts(reduced, allbits^mask).items())
        assert after == sum(val*rho**(s & ~mask).bit_count() for s, val in v.items())

    before = sum(val*rho**s.bit_count() for s, val in v.items())
    assert lhs == before
    assert lhs-energy(points, lambda x, y: x) <= before-v[0]

    # Two-copy absolute increments, with the scalar probability as the
    # coordinate of the binary output vector (Euclidean scaling cancels).
    last = None
    for i in range(n+1):
        table = posterior(obs, lambda x, y: y & ((1 << i)-1))
        assert len(set(table.values())) <= 3
        vals = [table[y & ((1 << i)-1)] for x, y, p, f in obs]
        if last is not None:
            weights = [p for x, y, p, f in obs]
            step = equal = Q(0)
            for a, b in product(range(len(vals)), repeat=2):
                pq = weights[a]*weights[b]
                step += pq*(abs(vals[a]-vals[b])-abs(last[a]-last[b]))
                if last[a] == last[b]:
                    equal += pq*abs(vals[a]-last[a])
            assert step >= equal
        last = vals


if __name__ == "__main__":
    for n, kind in product(range(1, 6), range(3)):
        test(n, kind)
    print("15 feedback laws, 186 pilot sets, 45 two-copy increments")
