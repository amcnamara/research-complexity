"""Finite tests of the common-list obstruction in the displayed quotient.

All images are prescribed hyperplanes. Tests use only truth tables for
character membership, occurrence of terms and sizes of explicit small sets.
"""
from itertools import combinations, product
from math import isqrt


def hit(a, x):
    return (a & x).bit_count() % 2


def hyperplanes(k):
    return range(1, 1 << k)


def chosen_terms(k, a, total):
    # A star basis of ker(a), then one replacement to prescribe its sum.
    pivot = a & -a
    terms = [e ^ (pivot if a & e else 0)
             for e in (1 << j for j in range(k)) if e != pivot]
    other = total & ~pivot
    assert other
    first = other & -other
    target = total
    for i, x in enumerate(terms):
        if first & x:
            pos = i
        else:
            target ^= x
    terms[pos] = target
    return terms


def last_two(k):
    u, v = 1, 2
    checks = transitions = exhaustive = 0
    for dest in hyperplanes(k):
        checks += 1
        if not hit(dest, v):
            # Extra row is 1 on both names and 0 on all available columns.
            continue
        inside, outside = sorted((u, u ^ v), key=lambda x: hit(dest, x))
        assert not hit(dest, inside) and hit(dest, outside)
        assert outside ^ v == inside
        terms = chosen_terms(k, dest, inside)
        assert len(terms) == k - 1 and all(not hit(dest, x) for x in terms)
        values = {0}
        for x in terms:
            increment = {z ^ x for z in values}
            assert values.isdisjoint(increment)
            values |= increment
        assert len(values) == 2**(k - 1)
        acc = 0
        for x in terms:
            acc ^= x
        assert acc == inside
        for src in hyperplanes(k):
            # Every candidate source list loses a term.
            assert any(hit(src, x) for x in [outside, v] + terms)
            transitions += 1
        if k <= 7:
            # Exhaust subsets and auxiliary zeros, permitting the two
            # repetitions appended here (one basis name and a zero).
            extras = terms + [0, terms[0]]
            for lam in (0, 1):
                for flags in product((0, 1), repeat=len(extras)):
                    acc = outside ^ (lam * v)
                    active = [outside] + [v] * lam
                    for flag, term in zip(flags, extras):
                        if flag:
                            acc ^= term
                            active.append(term)
                    if acc == 0:
                        assert lam == 1 and set(terms) <= set(active)
                        exhaustive += 1
    return checks, transitions, exhaustive


def common():
    cases = 0
    for k in range(2, 6):
        for xs in combinations(range(1 << k), k - 1):
            assert any(all(not hit(a, x) for x in xs) for a in hyperplanes(k))
            cases += 1
    return cases


def counts(k):
    normals = hyperplanes(k)
    for y in normals:
        eligible = sum(hit(a, 2) and hit(a, y) for a in normals)
        assert eligible * 4 >= len(normals)
    for t in range(k):
        assert 2 * sum(a >= 1 << t for a in normals) >= len(normals)
    return len(normals) + k


def scales():
    for u in range(22, 5121):
        p = 16 * u + 1
        k = (p + 1).bit_length() - 1
        r = isqrt(20 * u - 1) + 1
        assert k + 1 <= r // 2
        assert p * 16 < 2**(r - k + 4)
        assert 2 * u + 2 - (r - k - 1)**2 < -16
        assert p // (2**k - 1) * 2**(k - 2) * 8 >= p
    return 5121 - 22


if __name__ == "__main__":
    print("destinations, ordered transitions, successful sums before routing",
          tuple(map(sum, zip(*(last_two(k) for k in range(2, 11))))))
    print("small common sets", common())
    print("projection counts", sum(counts(k) for k in range(2, 11)))
    print("logarithmic scales", scales())
