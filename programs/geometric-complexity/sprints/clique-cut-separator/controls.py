"""Exact finite controls for the Clique–Cut Separator. Standard library only."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, lcm


def moments(law, k):
    """Each key is an unordered mask. Return singleton and distinct pair means."""
    assert sum(law.values()) == 1 and all(w > 0 for w in law.values())
    h = [sum((w for mask, w in law.items() if i in mask), Q()) for i in range(k)]
    z = {(i, j): sum((w for a, w in law.items() if i in a and j in a), Q())
         for i, j in combinations(range(k), 2)}
    return h, z


def loss(h, z, test):
    return 1 - sum(h[i] for i in test) + internal(z, test)


def internal(z, test):
    return sum(z[i, j] for i, j in combinations(sorted(test), 2))


def g(j):
    return (j - 1) * (j - 2) // 2


def conditional_check(law, k, s):
    h, z = moments(law, k)
    assert sum(h) == s and sum(z.values()) == comb(s, 2)
    children = {}
    for i in range(k):
        if h[i] == 0:
            continue
        cond = {a - {i}: w / h[i] for a, w in law.items() if i in a}
        child_h, child_z = moments(cond, k)
        assert child_h[i] == 0
        for j in range(k):
            if j != i:
                assert h[i] * child_h[j] == z[tuple(sorted((i, j)))]
        children[i] = (child_h, child_z)
    for e in z:
        assert sum(h[i] * child[1][e] for i, child in children.items()) == (s - 2) * z[e]
    for b in range(1 << k):
        test = {i for i in range(k) if b & (1 << i)}
        direct = sum(w * g(len(a & test)) for a, w in law.items())
        assert direct == loss(h, z, test)
        cross = sum(w for (i, j), w in z.items() if (i in test) != (j in test))
        mean = sum(h[i] for i in test)
        var = sum(w * (len(a & test) - mean)**2 for a, w in law.items())
        assert 2 * direct == 2 + (s - 3) * mean - cross
        assert 2 * direct == (mean - 1) * (mean - 2) + var
        assert direct == sum(h[i] / s * (internal(cz, test - {i}) if i in test
                                        else loss(ch, cz, test))
                             for i, (ch, cz) in children.items())
    return (h, z), children


def parity_check():
    laws = [{frozenset(2*i + v for i, v in enumerate(word)): Q(1, 4)
             for word in product((0, 1), repeat=3) if sum(word) % 2 == p}
            for p in (0, 1)]
    first, cond1 = conditional_check(laws[0], 9, 3)
    second, cond2 = conditional_check(laws[1], 9, 3)
    assert first == second and cond1[0] != cond2[0]
    rare = Q(1, 2**257)
    conditional_check({frozenset(range(4)): 1 - rare,
                       frozenset((0, 2, 5, 9)): rare}, 12, 4)
    return 2 * (1 << 9) + (1 << 12)


def block_pairs(t):
    # Averages of formal block sizes t and u, with group sizes 5 and 10.
    u = 5 - t
    return t * (t - 1) / 20, t * u / 50, u * (u - 1) / 90


def table(weights):
    x, y, z = weights
    h1, h2 = (4*x + 10*y) / 4, (5*y + 9*z) / 4
    assert min(weights) >= 0 and 5*h1 + 10*h2 == 5
    return {(i, j): 1-i*h1-j*h2+comb(i, 2)*x+i*j*y+comb(j, 2)*z
            for i in range(6) for j in range(11)}


def field_size(r):
    k = 3 * r
    d = comb(k, 2)
    h0 = factorial(d) * 2**(k * (d-1))
    # d(d+1)/4 has denominator dividing four. Use integers for the ceiling.
    log_u = (((8*h0)**(4*d) << (d*(d+1))) - 1).bit_length()
    u = 1 << ((log_u + 3) // 4)
    return d * (4*h0*u + 1).bit_length()


def boundary_checks():
    free = block_pairs(Q(5, 2))
    assert min(table(free).values()) == Q(1, 16)
    assert 5*Q(1, 2) + 20*free[0] == Q(5, 2)**2  # zero block variance
    tie = block_pairs(Q(2))
    bad = block_pairs(Q(3, 2))
    assert min(table(tie).values()) == 0 and min(table(bad).values()) == Q(-1, 8)
    for t in (Q(3, 2), Q(5, 2), Q(2)):
        x, y, z = block_pairs(t)
        a, b = t/5, (5-t)/10
        assert y == a*b and a + 4*x == 5*a*a and b + 9*z == 10*b*b
        assert a-x >= 0 and b-z >= 0
    width = field_size(5)
    for bits in (0, 1, 37, 257, 2048):
        eps = Q(1, 2**bits)
        mixed = tuple((1-eps)*a + eps*b for a, b in zip(tie, bad))
        assert table(mixed)[5, 0] == -eps/8
        scale = lcm(*(q.denominator for q in mixed))
        for q in mixed:
            v = scale*q
            assert v.denominator == 1 and v.numerator.bit_length() < width
            assert (v+1)-1 == v
    return 8 * 66


def concentrated_excess():
    # A four-edge change with zero row sums in the uniform law on 5-subsets.
    law = {frozenset(a): Q(1, comb(15, 5)) for a in combinations(range(15), 5)}
    amount = Q(1, 100 * comb(11, 3))
    for core in combinations(range(4, 15), 3):
        for a, b, sign in ((0, 1, 1), (2, 3, 1), (0, 2, -1), (1, 3, -1)):
            law[frozenset((*core, a, b))] += sign * amount
    h, z = moments(law, 15)
    assert set(h) == {Q(1, 3)}
    excess = [Q()] * 15
    for (i, j), v in z.items():
        gap = max(Q(), v/20 - Q(9, 8) * h[i] * h[j] / 25)
        excess[i] += gap
        excess[j] += gap
    assert 0 < max(excess) <= Q(1, 15*16*5)
    return sum(x > 0 for x in excess)


def cap_checks():
    for s in range(3, 101):
        k = 3*s
        harmonic = sum((Q(1, i) for i in range(1, s+1)), Q())
        kurz = min(Q(9*s, 2)-5, 4*s-5+2*harmonic)
        delta = Q(1, 2*(s-1))
        assert 1 + 1/kurz < Q(k, k-1) <= 1 + delta
        assert (Q(5*s, 4) + Q(s-1, 32))**2 < s*(2*s-1)
        for j in range(s+1):
            assert (1 + comb(j, 2))*g(j) == g(j)**2 + 3*comb(j, 3)
    return 98


def reflect(word):
    f, tails = 0, []
    for i, bit in enumerate(reversed(word)):
        a = 2**i + f
        tails.append(2*a)
        f = (2*bit-1)*a
    return f, tails[::-1]


def reflection_checks(n):
    values = {x: reflect(x) for x in product((0, 1), repeat=n)}
    assert sorted(f for f, _ in values.values()) == list(range(1-2**n, 2**n, 2))
    bound = 2**(n+1)
    for x, (fx, left) in values.items():
        for y, (fy, right) in values.items():
            h = high = low = 0
            for i, (a, b) in enumerate(zip(left, right)):
                assert 2 <= a <= bound and 2 <= b <= bound
                if x[i] != y[i]:
                    h += 1
                    low += (a-1)*b + (b-1)
                    high += (bound-a)*b + bound*(bound-b)
            assert low == (fx-fy)**2 - h
            assert high == bound**2*h - (fx-fy)**2
    return len(values)**2


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Conditional and cut identities on words", parity_check())
    print("Block loss entries, counting repeated cases", boundary_checks())
    print("Rows with positive excess passing the terminal test", concentrated_excess())
    print("Density and discriminant checks at distinct sizes", cap_checks())
    print("Ordered reflection pairs", sum(reflection_checks(n) for n in range(1, 9)))
