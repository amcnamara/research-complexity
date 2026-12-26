"""Compare two exact evaluations of the mixed measure. No numerical integration."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, perm, prod
from random import Random

from blocks import table


def block(R, rows):
    """Return the ordinary and occupancy-weighted sums, scaled by R^2.
    Row entries give the fallback and the left, right and double test values.
    """
    total = weighted = 0
    for i, j in product(range(R+1), repeat=2):
        val = table(R, i, j)
        for r, row in enumerate(rows, 1):
            val *= row[(r == i)+2*(r == j)]
        total += val
        weighted += val * len({i, j}-{0})
    return total, weighted


def passes(pins, denied, bits):
    return int(bits & pins == pins and not bits & denied)


def vertex_test(R):
    # Simultaneously permuting the R labels preserves both sums.
    traces = sorted({tuple(passes(p, q, x) for x in range(4))
                     for p, q in product(range(4), repeat=2)})
    # A positive literal in an unpaired hole can give a positive fallback
    # with all three local marks denied. The trace (1,0,0,0) covers this.
    # Negative literals may deny every unpaired hole without touching this pair.
    traces = sorted(set(traces) | {(0, *row[1:]) for row in traces})
    assert len(traces) == 11
    seen = [0]*(R+1)
    for rows in combinations_with_replacement(traces, R):
        forced = sum(not row[0] for row in rows)
        value, weighted = block(R, rows)
        assert abs(value)*R**forced <= R**2*8**forced
        assert abs(weighted)*R**forced <= 40*R**2*8**forced
        seen[forced] += 1
    print(f"R={R} vertex classes by forced count {seen}")


def parameters(n, b):
    m, s, d = 2*n, n-2*b, n+2*b
    R = (d-2)//b if b else 4
    assert s >= 1 and R >= 4
    return m, s, d, R


def adjust(n, b, p):
    m, s, d, R = parameters(n, b)
    ell = m-p
    survival = F(ell*(ell-1), m*(m-1))
    beta = F(comb(ell-2, s-1), s*s*2**(ell-2))
    return F(d, n)**p/(survival*beta)


@cache
def polarized(n, b, masks):
    """Expand the map integral in subsets of distinct holes.
    Each row gets either the upper limit or an unused hole in the subset.
    """
    m, s, d, R = parameters(n, b)
    ell = len(masks)
    scale = 2*n*s
    sums = {0: 1}
    for mask in masks:
        out = {}
        for used, w in sums.items():
            out[used] = out.get(used, 0)+w*d*mask.bit_count()
            avail = mask & ~used
            while avail:
                bit = avail & -avail
                out[used|bit] = out.get(used|bit, 0)+w*scale
                avail ^= bit
        sums = out
    signed = sum((-1)**(s-u.bit_count())*w*factorial(ell-u.bit_count()-1)
                 for u, w in sums.items())
    return F((ell-s)*comb(ell, s)*signed, factorial(ell)*scale**ell)


def direct(n, b, masks):
    """Use only occupied labels, summing possible row placements on the board."""
    m, s, d, R = parameters(n, b)
    options = [((), R), ((1,), -2*R), ((2,), -2*R), ((3,), 8-4*R), ((1, 2), 8*(R-1))]
    total = 0
    for choices in product(options, repeat=b):
        pins = [mark << (s+2*j) for j, (marks, _) in enumerate(choices) for mark in marks]
        p = len(pins)
        subtotal = 0
        for pos in permutations(range(m), p):
            if all(passes(*masks[i], mark) for i, mark in zip(pos, pins)):
                sets = tuple(sorted(sum(1 << c for c in range(s)
                                        if passes(*row, 1 << c))
                                    for i, row in enumerate(masks) if i not in pos))
                subtotal += polarized(n, b, sets)
        total += F(prod(w for _, w in choices), R**b*perm(m, p))*adjust(n, b, p)*subtotal
    return total


def integrated(n, b):
    m, s, d, R = parameters(n, b)
    lam = F(8*(R-1), R)
    A = F(d, n)
    r = A/2
    out = 0
    for terms in product(range(3), repeat=b):
        p = sum(terms)
        coef = prod((1, -lam, lam)[i] for i in terms)
        val = sum(F(comb(s, i)*(-1)**i, d-p+i)*r**(d-p+i) for i in range(s+1))
        out += coef*(A/2)**p * val
    return s*m*(m-1)*2**(m-2)*out


def slots(n, b, masks):
    """Evaluate a collision in hole zero via reserved slots, using integer
    numerators until the average over arrangements.
    """
    m, s, d, R = parameters(n, b)
    N, scale = m-2, n*s
    assert len(masks) == N
    V, H, pairs = [], [], []
    for mask in masks:
        allowed = [passes(*mask, 1 << c) for c in range(s)]
        v = d*sum(allowed)
        V.append(v)
        H.append([2*scale*x-v for x in allowed])
        pairs.append([(v, *(d*s*passes(*mask, x << (s+2*j)) for x in (1, 2, 3)))
                      for j in range(b)])

    @cache
    def part(j, rows):
        return block(R, [pairs[i][j] for i in rows])

    count = 0
    Bs, D = [0]*s, 0

    def allocate(j, available, value, weighted):
        nonlocal count, D
        if j < b:
            for rows in combinations(available, R):
                v, w = part(j, rows)
                allocate(j+1, tuple(i for i in available if i not in rows),
                         value*v, weighted*v+value*w)
            return
        for rows in permutations(available):
            count += 1
            D += ((d-1)*value-weighted)*prod(H[i][c] for c, i in enumerate(rows[:s]))*prod(
                V[i] for i in rows[s:])
            for omit in range(s):
                active = prod(H[i][c+(c >= omit)] for c, i in enumerate(rows[:s-1]))
                Bs[omit] += value*active*prod(V[i] for i in rows[s-1:])

    allocate(0, tuple(range(N)), 1, 0)
    assert count == factorial(N)//factorial(R)**b
    r = F(d, 2*n)
    return (2*r*Bs[0]+r*r*(D-sum(Bs))/s)/(count*scale**N*R**(2*b))


def cases(n, b):
    m, s, d, R = parameters(n, b)
    full = (1 << n)-1
    only_pairs = (1 << s)-1
    zero = [(0, 0)]*(m-2)
    yield zero
    yield [(0, only_pairs)] + zero[1:]
    yield [(1 << s, 0)] + zero[1:] if b else [(1, 0)] + zero[1:]
    yield [(0, 1)]*(m-2)
    yield [(1, full)] + zero[1:]
    if b:
        yield [(3 << s, 0)] + zero[1:]
        yield [(1 << s, 0), (2 << s, 0)] + zero[2:]
        yield [(1 << s, 0)]*2 + zero[2:]
        yield [(0, only_pairs)]*(2*b+1) + zero[2*b+1:]
    if b == 2:
        yield [(3 << s, 0), (0, only_pairs), (0, only_pairs)] + zero[3:]
    rand = Random(11*n+b)
    for _ in range(20 if b < 2 else 8):
        yield [(rand.choice([0, 0, 0, 0, 1 << rand.randrange(n)]),
                rand.randrange(1 << n) & rand.randrange(1 << n)) for _ in zero]


def compare(n, b):
    m, s, d, R = parameters(n, b)
    mass = direct(n, b, [(0, 0)]*m)
    assert mass == integrated(n, b) and mass > 0
    matched = nonzero = 0
    for masks in cases(n, b):
        raw = direct(n, b, [(1, 0), (1, 0)] + masks)
        grouped = slots(n, b, masks)
        assert raw == grouped, (n, b, masks, raw, grouped)
        matched += 1
        nonzero += bool(raw)
    print(f"n={n} b={b} mass={mass} collisions={matched} nonzero={nonzero}")


if __name__ == "__main__":
    for R in range(4, 9):
        vertex_test(R)
    for n, b in ((2, 0), (4, 0), (4, 1), (6, 2)):
        compare(n, b)
