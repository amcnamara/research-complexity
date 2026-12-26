"""Exact, finite controls for the signed observation lower bound."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial, perm, prod


def span(vectors):
    result = {0}
    for v in vectors:
        result |= {x ^ v for x in result}
    return frozenset(result)


def subsets(d):
    for j in range(1 + (1 << d)):
        for s in combinations(range(1 << d), j):
            yield frozenset(s)


@cache
def spaces(d):
    return tuple(s for s in subsets(d) if span(s) == s)


@cache
def maps(d, j):
    """All binary linear maps by images of the coordinate vectors."""
    result = []
    for columns in product(range(1 << j), repeat=d):
        values = [0]
        for col in columns:
            values += [x ^ col for x in values]
        result.append(tuple(values))
    return result


def image(p, s):
    return frozenset(p[x] for x in s)


def level(d, s, c, j):
    family = [p for p in maps(d, j) if all(p[x] == 0 for x in c)]
    terms = Counter(image(p, s) for p in family)
    return sum((count * test(j, z) for z, count in terms.items()), Q(0)) / len(family)


def rho(j):
    return prod(1 - Q(1, 2**b) for b in range(1, j+1))


@cache
def test(j, z):
    if 0 in z or len(span(z)) != 2**j:
        return Q(0)
    return (1 - sum(level(j, z, {0}, i) for i in range(1, j))) / rho(j)


def masks():
    for d in range(1, 4):
        gl = [p for p in maps(d, d) if len(set(p)) == 2**d]
        assert rho(d) == Q(len(gl), len(maps(d, d))) >= Q(1, 4)
        count = 0
        for y in subsets(d):
            value = test(d, y)
            assert not value or (0 not in y and len(span(y)) == 2**d)
            assert abs(value) <= 4 * 5**(d-1)
            assert all(test(d, image(g, y)) == value for g in gl)
            if y:
                for c in spaces(d):
                    assert sum(level(d, y, c, j) for j in range(1, d+1)) == int(y.isdisjoint(c))
                    count += 1
        print("dimension", d, "invertible maps", len(gl), "mask identities", count)
    y, c = {1, 2, 4}, {0, 7}
    values = [level(3, y, c, j) for j in range(1, 4)]
    assert values == [0, 1, 0]
    print("three generators modulo their sum", *values)


def punctures():
    """One leading bit and three one-bit sites. Keep the leading bit."""
    bad = differences = 0
    for s, w in product(spaces(4), repeat=2):
        total = span(s | w)
        exceptions = 0
        for i in range(3):
            p = [x & ~(1 << i) for x in range(16)]
            loss = len(image(p, total)) < len(total)
            exceptions += loss
            if image(p, s) & image(p, w) != image(p, s & w):
                assert loss
                differences += 1
        assert 2**exceptions <= len(total)
        bad += exceptions
    assert differences > 0
    print("puncture checks", 3 * len(spaces(4))**2, "losses", bad, "strict inclusions", differences)


def replies():
    """Full two-bit replies, conditional on observing the kernel."""
    count = 0
    for c in spaces(3):
        cells = defaultdict(list)
        for p in maps(3, 2):
            cells[tuple(p[x] for x in sorted(c))].append(p)
        for j in range(1, 4):
            for z in permutations(range(1, 8), j):
                if len(span(c.union(z))) != len(c) * 2**j:
                    continue
                for cell in cells.values():
                    hist = Counter(tuple(p[x] for x in z) for p in cell)
                    assert len(hist) == 4**j and len(set(hist.values())) == 1
                    count += 1
    print("independent reply histograms", count)


def component():
    """Condition on the two proposals passing, then count partial injections."""
    for a in range(4):
        directions = [3 << (2*i) for i in range(2*a + 1)]
        m = 2**(2*a+1)
        assert len(span(directions)) == m
        for i in range(2*len(directions)):
            assert len(span(v & ~(1 << i) for v in directions)) == m
        # Zero versus nonzero residual flags in the two disjoint logs.
        flags = product([False, True], repeat=2*a+2)
        signs = Counter()
        for zero in flags:
            outgoing = all(zero[:a+1])
            incoming = all(zero[a+1:])
            edge = int(outgoing and incoming)
            signs[-edge, edge] += 1
            if edge:
                assert all(zero)
        assert signs == {(-1, 1): 1, (0, 0): 2**(2*a+2)-1}
        moments = []
        for j in range(1, m+1):
            # i occupied groups in the original, undeleted signed expansion.
            weight = sum(comb(j, i)*perm(m, i)*(-1)**(j-i)*factorial(j-i)
                         for i in range(j+1))
            assert weight == perm(m-1, j)
            assert (weight > 0) == (j < m)
            moments.append(weight)
        print("per pointer", a, "positive through", m-1, "first zero", m)
        if a == 1:
            print("conditional sink moments", *moments)


if __name__ == "__main__":
    masks()
    punctures()
    replies()
    component()
    assert 102400 * Q(33, 32)**64 * Q(3, 4)**61 < Q(1, 32)
