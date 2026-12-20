"""Exact weighted sibling checks at a two-bit prefix cut."""
from fractions import Fraction as F
from itertools import product

a, b = F(3, 5), F(4, 5)
rows = ((a*a, a*b), (b*a, b*b), (-b, a), (0, 0))
length = (a, b, 1, 0)
idx = range(4)
assert all(sum(r[i]*r[j] for r in rows) == int(i == j)
           for i, j in product(range(2), repeat=2))


def check(m, B, direction):
    # Prefixes 00 and 10 end in the same bit but their reference futures differ.
    q = [1 - F(1, m**3) - F(1, 4), 0, F(1, m**3), F(1, 4)]
    p = [1 - F(1, m**2), 0, F(1, m**2), 0]
    delta = F(1, 3)
    cert = response = gram = reuse = trace = error = tail = 0
    for u in (0, 2, 3):
        small, large = F(2*m, m*m+1), F(m*m-1, m*m+1)
        root = [a*small, large, b*small, F(0)]
        if u == 2:
            root.reverse()
        # Conditional law given a true prefix, with at most a factor two tilt.
        tilt = [1, 2, 2, 1]
        norm = sum(t*w*w for t, w in zip(tilt, root))
        d = p[u] / q[u]
        act = [w*w*t/norm for w, t in zip(root, tilt)]
        cubic = sum(w*w*(d*t/norm)**3 for w, t in zip(root, tilt))
        cert += q[u]*cubic
        j = []
        direct = unclipped = material = 0
        for i, w in enumerate(root):
            if not w:
                j.append((0, 0))
                continue
            # s/sqrt(Q) takes negative, zero and positive values.
            floor = max(delta, F(i-1))
            clip = min(1, B*w/length[i]) if length[i] else 1
            j.append(tuple(c*clip/(w*floor) for c in rows[i]))
            assert sum(z*z for z in j[-1]) <= (B/delta)**2
            coef = d*act[i]/(w*floor)
            term = sum(c*y for c, y in zip(rows[i], direction))*coef
            direct += term*clip
            unclipped += term
            if clip < 1:
                material += coef**2
        scalar = [sum(c*y for c, y in zip(row, direction)) for row in j]
        pair = sum(act[i]*act[t]*scalar[i]*scalar[t]
                   for i, t in product(idx, repeat=2))
        assert d*d*pair == direct**2
        trace_row = sum(sum(act[i]*j[i][t] for i in idx)**2 for t in range(2))
        assert (d*trace_row)**3 * delta**6 <= B**2 * cubic
        response += q[u]*direct**2
        gram += p[u]*pair
        reuse += p[u]*sum(act[i]*scalar[i]**2 for i in idx)
        trace += p[u]*trace_row
        error += q[u]*(unclipped-direct)**2
        tail += q[u]*material
    assert cert <= 16 and trace**3 * delta**6 <= B**2*cert
    assert response**2*delta**2 <= gram*cert and gram < reuse
    assert error <= tail and tail**3*delta**6*B**2 <= 2*cert**2


for exponent, bound, axis in product((3, 12, 80, 512), (1, 8, 2**40),
                                     ((1, 0), (0, 1), (a, b), (-b, a))):
    check(2**exponent, F(bound), axis)
print("48 exact directional tests including common nulls and prefix ratio 2^512")
