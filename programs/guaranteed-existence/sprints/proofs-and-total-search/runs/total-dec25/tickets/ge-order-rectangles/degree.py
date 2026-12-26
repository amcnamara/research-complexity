"""Expand the three reductions of (19) and check the resulting lists pointwise."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import comb


def subsets(mask):
    v = mask
    while True:
        yield v
        if v == 0:
            return
        v = (v-1) & mask


def parity(k):
    return (-1)**k


def full_difference(n):
    # Evaluate (20) by grouping identical assignments. The term with
    # the arbitrary row all ones is the only change at that row.
    v = sum(comb(n-2, j)*parity(n-2-j)*(Fraction(1, j+2)-Fraction(1, j+1))
            for j in range(n-1))
    assert v == Fraction(parity(n-1), n)


def construct(n):
    cells = n*n
    full = (1 << cells)-1
    bound = 3*n-2
    rows = range(n)
    cols = range(n, 2*n)
    rowstar = [((1 << n)-1) << (i*n) for i in rows]
    colstar = [sum(1 << (i*n+j-n) for i in rows) for j in cols]
    issued = Counter()
    counts = Counter()

    def bit(x, y):
        i, j = sorted((x, y))
        assert i < n <= j
        return 1 << (i*n+j-n)

    def literals(order):
        pos = neg = 0
        for a, b in zip(order, order[1:]+order[:1]):
            if a < n:
                pos |= bit(a,b)
            else:
                neg |= bit(a,b)
        return pos, neg

    cycles = {}
    for k in range(2, n+1):
        for r in permutations(rows, k):
            for c in permutations(cols, k):
                order = tuple(z for p in zip(r, c) for z in p)
                pos, neg = literals(order)
                cycles[pos | neg] = order
    rectangles = [(pos, neg) for order in cycles.values() if len(order) == 4
                  for pos, neg in (literals(order), literals(order[::-1]))]
    assert len(rectangles) == 2*comb(n, 2)**2

    def emit(p, q, scale):
        if p & q or not scale:
            return
        assert (p | q).bit_count() <= bound
        valid = (any(p & s == s for s in rowstar)
                 or any(q & s == s for s in colstar)
                 or any(p & a == a and q & b == b for a, b in rectangles))
        assert valid
        issued[p,q] += scale
        counts["issued"] += abs(scale)

    def split(order, p, q, scale, pivot):
        if pivot is not None:
            j = order.index(pivot)
            order = order[j:] + order[:j]
        a, b = literals(order)
        assert a & p == a and b & q == b
        if p & q:
            return
        if len(order) == 4:
            emit(p, q, scale)
            return
        counts["splits"] += 1
        # The short subcycle and the long one use opposite chord directions.
        for sub in (order[:4], (order[0],)+order[3:]):
            x, y = literals(sub)
            split(sub, p | x, q | y, scale, pivot)

    @cache
    def reduction(mask, final):
        # Return smaller monomials and oriented cycle corrections.
        for c, w in cycles.items():
            if c & mask == c:
                parts = [(w, 1)]
                lead = c
                break
        else:
            if not final:
                return None
            for c, w in cycles.items():
                lead = c ^ (c & -c)
                if lead & mask == lead:
                    parts = [(w, 1), (w[::-1], -1)]
                    break
            else:
                return None
        outside = mask ^ lead
        assert not outside & c
        poly = Counter()
        for seq, sign in parts:
            p, q = literals(seq)
            for y in subsets(q):
                poly[outside | p | y] += sign * parity(y.bit_count())
        coeff = poly.pop(mask)
        assert abs(coeff) == 1
        smaller = [(x, -coeff*t) for x, t in poly.items() if t]
        assert all((x.bit_count(), x) < (mask.bit_count(), mask) for x, _ in smaller)
        return smaller, [(seq, outside, coeff*sign) for seq, sign in parts]

    @cache
    def forests(mask):
        # This first reduction only needs to hold on the ordered inputs.
        step = reduction(mask, False)
        if step is None:
            return {mask: 1}
        result = Counter()
        for x, sign in step[0]:
            for y, v in forests(x).items():
                result[y] += sign*v
        return {m:c for m,c in result.items() if c}

    def expand(poly, pivot=None):
        # Charge every use of a cycle, including the signed correction
        # when a broken circuit rather than a circuit was eliminated.
        terminal = Counter()
        while poly:
            mask = max(poly, key=lambda x: (x.bit_count(), x))
            scale = poly.pop(mask)
            if not scale:
                continue
            step = reduction(mask, pivot is None)
            if step is None:
                terminal[mask] += scale
                continue
            terms, corr = step
            for x, s in terms:
                poly[x] += s*scale
            for seq, rest, s in corr:
                p, q = literals(seq)
                split(seq, p | rest, q, s*scale, pivot)
            counts["broken" if len(corr) == 2 else "cycle"] += 1
        return terminal

    discrepancy = Counter({0:1})
    for is_col, stars in enumerate((rowstar, colstar)):
        for j, star in enumerate(stars):
            reduced = Counter()
            for selected in subsets((1 << j)-1):
                old = sum(s for k, s in enumerate(stars[:j]) if selected >> k & 1)
                for edges, v in forests(old).items():
                    reduced[edges] += parity(selected.bit_count())*v
            temp = Counter()
            for edges, scale in reduced.items():
                if not scale:
                    continue
                assert edges.bit_count() <= 2*n-2
                query = edges | star
                if is_col:
                    emit(0, query, scale)
                    for x in subsets(query):
                        temp[x] -= scale*parity(x.bit_count())
                else:
                    emit(query, 0, scale)
                    temp[query] -= scale
            discrepancy.update(expand(temp, j+is_col*n))
    assert all(v == 0 for v in expand(discrepancy).values())

    proof = {key:v for key,v in issued.items() if v}
    values = [0] * (1 << cells)
    for (p, q), v in proof.items():
        for free in subsets(full ^ (p|q)):
            values[p | free] += v
    assert set(values) == {1}
    degree = max((p | q).bit_count() for p, q in proof)
    assert degree == bound
    print("n, inputs, degree, support, mass, max, counts", n, len(values), degree,
          len(proof), sum(map(abs, proof.values())), max(map(abs, proof.values())),
          dict(counts))
    forests.cache_clear()
    reduction.cache_clear()


if __name__ == "__main__":
    for size in range(2, 65):
        full_difference(size)
    for size in range(1, 5):
        construct(size)
