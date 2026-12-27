"""Exact finite checks of the paired obstruction in barrier.md (standard library)."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb


# Bit i (lowest first) stores position i. Table codes 0,1 are mixed, 2,3 constant.
def odd(word, n):
    """Mask of pairs with unequal bits, using their even positions."""
    return (word ^ (word >> 1)) & ((1 << n) - 1) // 3


def bits(tables):
    return (sum((a % 2) << i for i, a in enumerate(tables)),
            sum((a // 2) << i for i, a in enumerate(tables)))


def columns(n, j, exact=False):
    for tables in product(range(4), repeat=n):
        b, c = bits(tables)
        double = c & (c >> 1) & ((1 << n) - 1) // 3
        if double & ~odd(b, n):
            continue
        single = odd(c, n)
        bad = double | single | odd(b, n)
        if bad.bit_count() == j or (not exact and bad.bit_count() < j):
            yield b, c, bad, single


def parent(ell, k, j, denominator):
    """Full images and actual prefix sections with p = 1/denominator."""
    n = 2 * (ell + 1)
    d = denominator
    rows = [x for x in range(1 << n) if odd(x, n).bit_count() <= k]
    cols = list(columns(n, j))
    image = {b ^ (x & ~c) for b, c, _, _ in cols for x in rows}
    assert image == {z for z in range(1 << n) if odd(z, n).bit_count() <= k + j}

    # For every coordinate, one flexible tail mass and two equal rigid masses.
    ar = [sum(comb(ell, i) for i in range(k)), comb(ell, k)]
    good, bad = 2 * (d - 1)**2, 2 * (d - 1)**2 + 8 * (d - 1) + 2
    bc = [comb(ell, i) * good**(ell-i) * bad**i for i in range(j + 1)]
    f, r = 2 * d * sum(bc[:-1]), (d - 1) * bc[-1]
    for i in range(n):
        # Removing i is implemented by setting its bits to zero.
        bit = 1 << i
        rowtails, coltails = {}, {}
        for x in rows:
            rowtails.setdefault(x & ~bit, set()).add(int(bool(x & bit)))
        for b, c, _, _ in cols:
            t = int(bool(b & bit)) + 2 * int(bool(c & bit))
            coltails.setdefault((b & ~bit, c & ~bit), set()).add(t)
        rc = Counter(tuple(sorted(v)) for v in rowtails.values())
        assert rc == {(0, 1): ar[0] << (ell + 1), (0,): ar[1] << ell,
                      (1,): ar[1] << ell}
        cc = Counter()
        for (_, c), prefixes in coltails.items():
            cc[tuple(sorted(prefixes))] += (d-1)**(n-1-c.bit_count())
        assert cc[(0,)] == cc[(1,)] == r
        assert sum(cc.values()) == f + 2*r
        for t in range(4):
            mass = sum(v for key, v in cc.items() if t in key)
            assert mass == (f+r if t < 2 else Q((2*d-1)*f, 2*d))
    # When both budgets are one, two matching odd blocks cancel on the tail.
    # The two prefix sections of that tail are singletons, yet either output
    # prefix is present if one may change the representing inputs.
    if k == j == 1:
        assert {x & 1 for x in rows if x >> 1 == 2} == {0}
        assert {(b & 1, c & 1) for b, c, _, _ in cols if b >> 1 == 2 and not c >> 1} == {(0, 0)}
        assert {0, 1} <= image
    return image


def psd(a):
    """Positive semidefiniteness by exact symmetric elimination."""
    n = len(a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(i))
    for i in range(n):
        pivot = a[i][i]
        assert pivot >= 0
        if not pivot:
            assert not any(a[i][i:])
            continue
        for j in range(i+1, n):
            ratio = a[j][i] / pivot
            for k in range(i+1, n):
                a[j][k] -= ratio * a[i][k]


def coupling(ell, k, j, denominator, image=None):
    n = 2 * ell
    p = Q(1, denominator)
    rows = [x for x in range(1 << n) if odd(x, n).bit_count() == k]
    m = len(rows)
    gram = [[0] * m for _ in rows]
    row_weights = [0] * m
    total, support = 0, 0
    for b, c, bad, singles in columns(n, j, exact=True):
        weight = (denominator-1)**(n-c.bit_count())
        factor = 1 << singles.bit_count()
        indices = []
        for i, x in enumerate(rows):
            s = odd(x, n)
            if s & bad:
                continue
            if ((odd(b, n) ^ ~x) & singles):
                continue
            # On a singly masked block the row repeats its even-position bit.
            z = b ^ (x & ~c)
            assert odd(z, n) == s | bad
            if image is not None:
                for u, v in product((0, 1), repeat=2):
                    tail = (z << 2) | ((u ^ v) << 1)
                    assert tail | (u ^ v) in image
                    assert tail | (u ^ v ^ 1) not in image
            indices.append(i)
            row_weights[i] += weight * factor
        # The sum of factors is constant, leaving Bob's original conditional law.
        assert factor * len(indices) == comb(ell-j, k) * (1 << ell)
        total += weight
        support += len(indices)
        for i in indices:
            for h in indices:
                gram[i][h] += weight * factor**2
    assert len(set(row_weights)) == 1 and row_weights[0] > 0
    assert sum(row_weights) == total * comb(ell-j, k) * (1 << ell)

    # gram / scale is the row-to-column-to-row conditional walk. Uniform row
    # weights imply its top projection is the all-ones matrix divided by m.
    scale = sum(gram[0])
    assert scale > 0 and all(sum(line) == scale for line in gram)
    rho2 = max(Q(k*j, (ell-k)*(ell-j)), 2*p*(1-p)/(Q(1, 2)+p-p*p))
    psd([[(rho2 if i == h else 0) + (1-rho2)/m - Q(gram[i][h], scale)
          for h in range(m)] for i in range(m)])
    return support, rho2


def leading_term():
    """Check both regimes of the free cap with exact small rational biases."""
    cases = 0
    for den in (1000, 10000, 100000):
        p = Q(1, den)
        eta = (1+2*p-2*p*p)/(2-p*p)
        for c in (Q(3, 2), Q(17, 10), Q(19, 10), Q(5, 2)):
            r = c*p
            a = (1-r)/2
            b = eta*(1-r)*(1-p)/((1-r)*(1-p)+2*r*(1-eta))
            assert a+b < 1
            assert b*(1-eta)/((eta-b)*(1-p)) == (1-r)/(2*r)
            d = (1-a-b)/(a*b)
            cap = 1-r*r+max(0, r*r-r*(1-r)*d/2)
            loss = (1-cap)/(p*p)
            assert abs(loss - min(c*c, 2*c*(c-1))) <= 80*p
            assert (loss > c+(1-r)/2) == (2*c*(c-1) > c+Q(1, 2))
            cases += 1
    print("parameter checks", cases)


if __name__ == "__main__":
    for ell, k, j in [(2, 1, 1), (3, 1, 1), (3, 1, 2), (4, 1, 1), (4, 1, 2), (4, 2, 1)]:
        for den in [16, 41]:
            image = parent(ell, k, j, den) if ell <= 3 else None
            pairs, bound = coupling(ell, k, j, den, image)
            print((ell, k, j), Q(1, den), "pairs", pairs, "rho²", bound,
                  "image size", len(image) if image else "not enumerated")
    leading_term()
