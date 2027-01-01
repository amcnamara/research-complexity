"""Integer checks of the direct r=2 polygon, sign cancellation and rectangles."""
from collections import Counter
from itertools import combinations, product

stats = Counter()


def direct():
    edges = list(combinations(range(6), 2))
    anchor = (0, 1)
    b = {e: int(set(e).isdisjoint({0, 2, 4})) for e in edges}
    assert b[anchor] == 0 and sum(b.values()) == 3
    for s, t in product((0, 1), repeat=2):
        for word in product((0, 1), repeat=6):
            for i, j in edges:
                u = word[i]+word[j]
                loss = t*(1-s)+(s-t)*u+u*(u-1)//2
                assert 0 <= loss <= 3
                stats["box_losses"] += 1
    return edges, b


def features(l, x):
    # Digit and sign coordinates of the preimage at the winning vertex.
    bits = [(x >> i) & 1 for i in range(l)] + [0]
    out = []
    z = sq = 0
    for j in range(1, l+1):
        n = (1 << j) - 1
        old = z
        a, b = bits[j-1:j+1]
        e = a ^ b
        z = sum((bits[i] ^ b) << i for i in range(j))
        assert z == (n-old if e else old)
        sq += n*(z-old)
        assert sq == z*z
        out.extend([z-old, n-z-old, e, 1-e, a, 1-a,
                    2*(z-old)-e, 2*(n-z-old)-(1-e),
                    e-a+b, e+a-b, a+b-e, 2-a-b-e,
                    0, 0, a, a, 1-a, 1-a])
    assert z == x and min(out) == 0
    signs = [int(v > 0) for v in out]
    return out + signs


def degree(l, vals):
    # Coefficients of the multilinear polynomial on binary digits.
    c = list(vals)
    for i in range(l):
        for x in range(2**l):
            if (x >> i) & 1:
                c[x] -= c[x ^ (1 << i)]
    return max((i.bit_count() for i, v in enumerate(c) if v), default=0)


def polygon(l, edges, b):
    n = 1 << l
    cols = [features(l, x) for x in range(n)]
    for f in zip(*cols):
        assert degree(l, f) <= 2
        stats["low_degree_columns"] += 1
    for x in range(n):
        # Positive multiples of actual tight prices. L(w)=(4x,-2).
        w = {e: (1-b[e])*10*n for e in edges}
        w[0, 2] += 2*x
        w[0, 3] -= 2*x
        w[0, 4] -= 1
        w[0, 5] += 1
        assert min(w.values()) == 0 and sum(w.values()) == 120*n
        assert sum(w[e]*b[e] for e in edges) == 0
        assert w[0, 2]-w[0, 3] == 4*x and w[0, 4]-w[0, 5] == -2
        stats["actual_prices"] += 1
        for t in range(n):
            gap = 4*x*(x-t)-2*(x*x-t*t)
            assert gap == 2*(x-t)**2
            # Multiply a and all tracking variables by five at the unit step.
            # a=1/5 at (t,t^2) minus b in the direct slots.
            p, y, change, selected = 1, 0, 0, 0
            for i in range(l):
                xbit, tbit = (x >> i) & 1, (t >> i) & 1
                yp = 1-y if tbit else y
                p *= 1-2*xbit
                delta = yp + y - 1 if xbit else yp - y
                slack = 5*(xbit ^ tbit)-p*delta
                assert slack >= 0
                selected += 2*slack
                change += 5*(xbit ^ tbit)
                y = yp
            assert y == t.bit_count() % 2
            assert 5*l*gap >= 2*change
            witness = 5*l*gap-2*change+selected-p*(1-2*y)
            assert witness == 5*l*gap-1
            stats["witness_pairs"] += 1
    for s in range(n-1):
        if s.bit_count() > 2*((l-3)//2)+2:
            continue
        assert sum((-1)**x.bit_count() for x in range(n) if x & s == s) == 0
        stats["parity_monomials"] += 1


def rectangles():
    # Last-bit local count behind the induction on every disjoint base pair.
    for a0, a1, b0, b1 in product((0, 1), repeat=4):
        if a1*b1:
            continue
        assert a0*b0+a1*b0+a0*b1 <= max(a0,a1)*b0+a0*max(b0,b1)
        stats["rectangle_cases"] += 1


if __name__ == "__main__":
    edges, b = direct()
    for l in range(3, 10):
        polygon(l, edges, b)
    rectangles()
    print(dict(stats))
