"""Independent matrix-unit tests for the fixed-count construction.

The small forced product is an algebra test, not a space-efficient dictionary.
The schedule checks below use the proposed asymptotic parameters.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb

# For each individual variable give its signed occurrences in the five
# products. Expand only the supports of the words used in this test.
OCCURS = dict(a=(1, 2, 3, 4, -5), b=(1,), c=(2,), d=(3,), e=(4,),
              f=(1,), g=(-3, 4), h=(1, 3, 5), i=(2, 4, 5),
              j=(1, 2, 5), k=(3, 4, 5), l=(-2, 4), o=())


def add(table, word, position, coeff):
    for choice in product(*(OCCURS[s] for s in word)):
        path = tuple(map(abs, choice))
        if path == (5,)*7:
            continue
        table[path][position] += coeff*(-1)**sum(x < 0 for x in choice)


def columns():
    # Each of four j words has just one non-one, at position 0 or 1.
    # A row words are the empty subset and either of the singletons.
    left = defaultdict(Counter)
    right = defaultdict(Counter)
    digit = defaultdict(Counter)
    p = {(): (1, 1), (0,): (1, 0), (1,): (0, 1)}

    # Ten k words simultaneously available on every selected j. On four
    # coordinates use the complement of the identity (determinant -3).
    # Elsewhere use the identity. beta gives THREE times the decoder.
    positions = list(combinations(range(2, 7), 3))
    group = (0, 1, 2, 4)
    q = [tuple(int(h != r and r in group) if h in group else int(h == r)
               for r in range(10)) for h in range(10)]
    beta = [23-3*(1 << h) if h in group else 3*(1 << h) for h in range(10)]
    assert sum(beta[h] % 3 != 0 for h in range(10)) == 4
    assert all(sum(c*v[r] for c, v in zip(beta, q)) == 3*(1 << r)
               for r in range(10))

    for j, (s, sym) in enumerate(product((0, 1), (2, 3))):
        # U = U[1-s] p_empty + (U[s] - U[1-s]) p_{s}.
        for row in ((), (s,)):
            a = ['a']*7
            a[s] = ('de' if row else 'bc')[sym-2]
            for i in range(2):
                c = (1 if i == s else -1) if row else int(i != s)
                if c:
                    add(left, a, (i, j), c)
        for k, coeff in zip(positions, beta):
            b = ['g' if h in k else 'f' for h in range(7)]
            b[s] = 'hi'[sym-2]
            add(right, b, j, coeff)
    for k, vector in zip(positions, q):
        for row, direction in p.items():
            c = ['l' if h in k else 'k' if h in row else 'j' for h in range(7)]
            for r, i in product(range(10), range(2)):
                if vector[r] and direction[i]:
                    add(digit, c, (i, r), 1)
    # All 5^7-1 retained paths are charged. Zero factors may be skipped only
    # in evaluating the polynomial identities, never in counting the list.
    return [(l, left[l], right[l], digit[l])
            for l in sorted(left.keys() & right.keys() & digit.keys())]


def units(forms):
    tensor = Counter()
    leakage = None
    for l, f, g, z in forms:
        assert sum(map(abs, z.values())) <= 10*2*2**7
        for (i, j), e, (h, k) in product(f, g, z):
            val = f[i, j]*g[e]*z[h, k]
            tensor[i, j, e, h, k] += val
            if j != e and val:
                leakage = l, (i, j, e, h, k), val
    for i, j, e, h, k in product(range(2), range(4), range(4), range(2), range(10)):
        assert tensor[i, j, e, h, k] == (3 << k if i == h and j == e else 0)
    assert leakage is not None
    l, where, val = leakage
    assert tensor[where]-val != 0
    print("640 digit coefficients. Omitting", l, "leaves", -val, "/ 3 at", where)


def matrix_units(forms):
    # Prime u=5 needs ten digits and two tiles on each axis. Use two slices.
    top = 5**4-1
    queries = [(top,)*5, (0, top, 0, top, 0), (top, 0, top, 0, top),
               (513, 258, 132, 72, 33), (0, 0, 0, 0, top), (0,)*5]
    queries += [(0, 0, 0, 0, 1 << r) for r in range(10)]
    for a in queries:
        result = Counter()
        for row, col in product((0, 4), repeat=2):
            for _, f, g, z in forms:
                # Slice keys depend on a only. Measure their weighted sum
                # once, then distribute using the same decoder on both slices.
                y = [sum(c*((a[t] >> r) & 1) for (h, r), c in z.items()
                         if (t := row+2*b+h) < 5) for b in range(2)]
                assert max(map(abs, y)) <= 10*2*2**7
                for b, (i, j), e in product(range(2), f, g):
                    h = row+2*b+i
                    if h < 5 and col+j < 5 and col+e < 5:
                        result[h, col+j, col+e] += y[b]*f[i, j]*g[e]
        for h, j, e in product(range(5), repeat=3):
            assert result[h, j, e] == (3*a[h] if j == e else 0)
    print(len(queries)*5**3, "input/output coefficients including the final singleton tile")


def schedule(u):
    t = (u**4-1).bit_length()
    d = (2*t-1).bit_length()
    assert 2**(t-1) < u**4 <= 2**t and 2**(d-1) < 2*t <= 2**d
    m, n = 10*d, 12*d
    r, j = 1 << (m-1), comb(n, 2*d) << m
    # Complementary count by the number of occurrences of term five.
    weights = [comb(n, v) << (2*(n-v)) for v in range(2*d+1)]
    terms = sum(weights)
    assert weights[-1] == 2*r*j and terms < 10*r*j
    base = 1 + (t << (22*d))
    b, power = 0, 1
    while power*base <= u:
        b, power = b+1, power*base
    assert power <= u < power*base
    slots = (-(-u//(r*b)))*(-(-u//j))*terms if b else u**2
    assert t <= r and comb(2*d, d) >= 2*t
    spans = 2*j < (1 << t)
    if d >= 20:
        assert t > 4*1840*d and r*b < u and j < u and spans
        assert slots < u**2 and slots*t <= 4*1840*d*u**2
    readings, cells = ((slots, slots*power) if spans and slots < u**2
                       else (u**2, u**2))
    assert readings <= u**2 and cells <= u**3
    return t, d, b, readings*10000//(u**2)


if __name__ == "__main__":
    assert __debug__
    data = columns()
    units(data)
    matrix_units(data)
    for u in range(2, 129):
        schedule(u)
    for power in (128, 1024, 4096, 65536, 131072):
        print("neighbors at exponent", power, [schedule(2**power+k) for k in (-1, 0, 1)])
