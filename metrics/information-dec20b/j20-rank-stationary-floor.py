"""Exact controls for relative buffers and a thin visible direction."""
from fractions import Fraction as F
from itertools import product

SIGNS = (-1, 1)
STATES = tuple(product(SIGNS, repeat=2))
LETTERS = STATES + (None,)
VERTICES = (-F(1, 4), F(1, 4))
RATE = F(1, 100)


def physical(t):
    """The input stores (h,d). d persists except at refresh to emitted z."""
    out = {}
    for i, (h, d) in enumerate(STATES):
        for j, (hh, dd) in enumerate(STATES):
            for y, z in STATES:
                out[(y, z), i, j] = ((1+t*h*y)/4 * F(2+h*hh, 4)
                                      * ((1-t)*(d == dd) + t*(z == dd)))
            out[None, i, j] = F(0)
    for i, (h, d) in enumerate(STATES):
        row = [sum(out[a, i, j] for a in LETTERS) for j in range(4)]
        assert sum(row) == 1
        assert sum(m*k for m, (k, _) in zip(row, STATES)) == F(h, 2)
        assert sum(m*k for m, (_, k) in zip(row, STATES)) == (1-t)*d
    for j in range(4):
        assert sum(out[a, i, j] for i in range(4) for a in LETTERS) == 1
    return out


def polytope(t):
    """Interpolate exact weighted rows, allowing nonphysical endpoints."""
    out = {}
    for i, s in enumerate(VERTICES):
        for y, z in STATES:
            p, m = (1+s*y)/4, (s+t*t*y)/8
            assert -p/4 < m < p/4
            out[(y, z), i, 0] = p/2-2*m
            out[(y, z), i, 1] = p/2+2*m
        out[None, i, 0] = out[None, i, 1] = F(0)
        assert sum(out[a, i, j] for a in LETTERS for j in range(2)) == 1
    assert min(out.values()) == 0
    return out


def observe(table, size, rate):
    return {(a, i, j): (1-rate)*p + rate/5*sum(table[b, i, j] for b in LETTERS)
            for (a, i, j), p in table.items()}


def run(table, size, rate, n):
    tab = observe(table, size, rate)
    layer = {(): (F(1, size),)*size}
    rows = dict(layer)
    for _ in range(n):
        layer = {u+(a,): tuple(sum(vals[i]*tab[a, i, j] for i in range(size))
                              for j in range(size))
                 for u, vals in layer.items() for a in LETTERS}
        assert sum(map(sum, layer.values())) == 1
        rows.update(layer)
    return rows


def test_bias(t, rate):
    raw = run(physical(t), 4, rate, 3)
    sim = run(polytope(t), 2, rate, 3)
    assert raw[((1, 1),)] != raw[((1, -1),)]  # d is reachable
    assert sim[((1, 1),)] == sim[((1, -1),)]  # absent in the quotient
    for u, row in raw.items():
        mass = sum(row)
        assert mass == sum(sim[u])
        assert t*sum(w*h for w, (h, _) in zip(row, STATES)) == sum(
            w*s for w, s in zip(sim[u], VERTICES))
        assert (mass == 0) == (rate == 0 and None in u)
    # Nonzero determinant of the empty/sign minor, after aggregating z.
    first = sum(sum(raw[((1, z),)]) for z in SIGNS)
    pair = sum(sum(raw[((1, z), (1, zz))]) for z, zz in STATES)
    assert pair-first**2 == (1-rate)**2*t**2/8
    ratios = 0
    for uv, row in raw.items():
        for k in range(1, len(uv)):
            prod = sum(raw[uv[:k]])*sum(raw[uv[k:]])
            assert sum(row) <= 4*prod
            if rate:
                assert sum(row) >= F(1, 1000)*prod
            ratios += 1
    return len(raw), ratios


def powers():
    count = 0
    for s in range(10):
        for j in range(0, 201, 5):
            c = 2**j
            g, scale = 0, F(9*c*6**s)
            while scale > F(1, 4):
                g += 1
                scale *= F(3, 4)
            assert 1 <= g <= 4*(6+3*s+j)
            assert scale <= F(1, 4) < scale*F(4, 3)
            assert (scale+F(1, 4)) <= F(1, 2)
            count += 1
    return count


def main():
    words = splits = 0
    for bits in (4, 40, 128, 512):
        for rate in (F(0), RATE):
            n, k = test_bias(F(1, 2**bits), rate)
            words += n
            splits += k
    print(f"{words} weighted rows, {splits} word splits, {powers()} block lengths")


if __name__ == "__main__":
    main()
