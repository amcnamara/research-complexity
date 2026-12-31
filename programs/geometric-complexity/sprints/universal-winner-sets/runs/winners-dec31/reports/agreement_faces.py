"""Exact tests for the fractional anchor and the product presentation."""
from fractions import Fraction as F
from itertools import combinations, product


def display(x, pairs):
    return x + tuple(x[i]*x[j] for i, j in pairs)


def interval_loss(x, c, t, w):
    # Coefficients x and x+ct. The interval positions in halves are
    # (1+w,w) for c=1 and (1-w,2-w) for c=-2.
    a, b = (1+w, w) if c == 1 else (1-w, 2-w)
    y = x+c*t
    return 2*(max(0, x)+max(0, y))-x*a-y*b


local = anchors = rows = changes = fractional = 0
for t, x, c, i in product(range(-3, 4), range(-7, 8), (1, -2), range(9)):
    w = F(i, 8)
    loss = interval_loss(x, c, t, w)
    assert loss >= 0
    if not loss:
        assert x == -c*t*w
        assert t == 0 or w in (0, 1)
    local += 1

for d in range(2, 8):
    pairs = list(combinations(range(d), 2))
    words = [display(x, pairs) for x in product((0, 1), repeat=d)]
    for a in words[1:]:
        # A binary anchor has exactly one tied generator per tail
        # coordinate. Its coefficient matrix there is the identity.
        r = sum(a[:d])
        c = (1,)*d + (-2,)*len(pairs)
        z = tuple(u*v for u, v in zip(a, c))
        assert all((x == 0) != (x-v == 0) for x, v in zip(z, c))
        assert sum(interval_loss(x, v, -1, w) for x, v, w in zip(z, c, a)) == 0
        assert all(((d+1)*i-r > 0) == bool(i) for i in a[:d])
        anchors += 1
        for word in words:
            t = sum(x*y for x, y in zip(a[:d], word[:d]))
            gap = 1-sum(x*y for x, y in zip(z, word))
            assert gap == (1-t)**2
            rows += 1
            # At a singleton contact the simplex rows pay on exactly
            # one word, independently of the chosen fixed summand.
            if not t and any(word):
                for hit in words[1:]:
                    if sum(x*y for x, y in zip(hit[:d], word[:d])) == 1:
                        assert sum(x*y for x, y in zip(hit[d:], word[d:])) == 0
                        assert gap == 1
                        changes += 1

# All feasible half-grid anchors and every tested price, including
# fractional pair coordinates even with both singles fractional.
for d in (2, 3, 4):
    pairs = list(combinations(range(d), 2))
    for x in product(range(3), repeat=d):
        if sum(x) < 2:
            continue
        bounds = [range(max(0, x[i]+x[j]-2), min(x[i], x[j])+1)
                  for i, j in pairs]
        for y in product(*bounds):
            w = tuple(F(v, 2) for v in x+y)
            c = (1,)*d+(-2,)*len(pairs)
            for bits in product((0, 1), repeat=d):
                a = display(bits, pairs)
                loss = sum(interval_loss(v*u, v, -1, b)
                           for u, v, b in zip(a, c, w))
                assert (loss == 0) == (w == a)
                fractional += 1

# Scalar convex correction and strictness on every averaged row.
mix = 0
for x, y, p, q in product(range(-5, 6), range(-5, 6), range(1, 8), range(4)):
    t = F(1, 16*p*(1+abs(y-x)))
    z = x+t*(x-y)
    assert abs(z-x) < F(1, 16)
    assert (t*y+z)/(1+t) == x and (t*p+q)/(1+t) > 0
    mix += 1
print("local", local, "anchors", anchors, "gaps", rows,
      "contacts", changes, "grid", fractional, "mix", mix)
