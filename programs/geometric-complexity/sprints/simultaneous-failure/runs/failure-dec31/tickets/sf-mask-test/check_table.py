"""Exact checks of the structural obstruction. No optimization or geometric lift.

One rectangle, two controls, two selectors, two payload bits, four digit values.
The tiny test uses the whole digit grid even though it exceeds the asymptotic
choice of grid size. All signed entries are stored times one common denominator.
"""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import lcm, prod

BITS = tuple(product(range(2), repeat=2))
LABELS = range(2)
EVENTS = tuple(product(LABELS, BITS))
E = range(len(EVENTS))
WORDS = tuple(product(LABELS, BITS, BITS))
RADIX = 4
SIZE = RADIX ** len(E)
DIM = 6
HISTORIES = tuple(product(BITS, repeat=2))
POWERS = [RADIX**e for e in E]
BOUND = 1 + RADIX * len(E) * SIZE ** (DIM - 1)


def digit(i, e):
    return i // POWERS[e] % RADIX


def shift(i, e, k):
    old = digit(i, e)
    return i + ((old+k) % RADIX - old)*POWERS[e]


def indices(beta):
    chosen = [EVENTS.index((h, tuple(x[h] for x in beta))) for h in LABELS]
    return tuple(i for i in range(SIZE) if all(digit(i, e) for e in chosen))[:DIM]


def denominator(i, support):
    return prod(i-j for j in support if j != i)


SUPPORTS = {b: indices(b) for b in HISTORIES}
SCALE = lcm(*(denominator(i, s) for s in SUPPORTS.values() for i in s))


@lru_cache(None)
def right_inverse_row(i, support):
    """Coefficients of the ith Lagrange polynomial, multiplied by SCALE."""
    coeff = [SCALE // denominator(i, support)]
    for j in support:
        if i != j:
            coeff = [a - (j+1)*b for a, b in zip([0]+coeff, coeff+[0])]
    assert len(coeff) == DIM
    return tuple(coeff)


def add_at(array, index, value):
    if value:
        array[index] += value


def vector(word):
    j, x, y = word
    return (1-j, j) + x + y


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def signed_table(beta, constituents):
    """Nonzero entries only. Array slots are Z0, Z1, U0, U1, then R0 ... R3."""
    entries = Counter()
    for i in SUPPORTS[beta]:
        row = right_inverse_row(i, SUPPORTS[beta])
        for w in constituents:
            a = dot(row, vector(w))
            add_at(entries, (w[0], i), a)
            for h in LABELS:
                add_at(entries, (2+h, i), w[1][h]*a)
        for f, (h, gamma) in enumerate(EVENTS):
            val = entries[2+h, i] - sum(gamma[j]*entries[j, i] for j in LABELS)
            for k in range(RADIX):
                add_at(entries, (4+k, shift(i, f, -k)), val)
    return tuple((slot, n, v) for (slot, n), v in entries.items() if v)


@lru_cache(None)
def coefficients(e, slot, n):
    """Fixed coefficients from (2) and A. They see no translation or word."""
    assert not digit(n, e)
    result = [0]*DIM
    if slot >= 4:
        dest = shift(n, e, slot-4)
        return tuple((dest+1)**a for a in range(DIM))
    for f, (h, gamma) in enumerate(EVENTS):
        if e == f:
            continue
        sign = gamma[slot] if slot < 2 else -int(h == slot-2)
        for k in range(RADIX):
            src = shift(n, f, -k)
            assert not digit(src, e)
            dest = shift(src, e, k)
            for a in range(DIM):
                result[a] += sign * (dest+1)**a
    return tuple(result)


def expected(e, words):
    h, gamma = EVENTS[e]
    differences = [w[1][h]-gamma[w[0]] for w in words]
    return (sum(map(abs, differences)),) + tuple(
        sum(z*vector(w)[a] for z, w in zip(differences, words, strict=True))
        for a in range(DIM)
    )


def check_event(table, e, target, den):
    mismatch, *visible = target
    paid = 0
    change = [0]*DIM
    for slot, n, v in table:
        if digit(n, e):
            continue
        paid += abs(v)
        for a, c in enumerate(coefficients(e, slot, n)):
            assert abs(c) < BOUND
            change[a] += c*v
    assert change == [SCALE*v for v in visible]
    residual = den*mismatch-paid
    assert residual >= 0 and (residual == 0) == (mismatch == 0)
    if mismatch == 0:
        assert paid == 0
    for z, v in zip(change, visible, strict=True):
        for sign in (-1, 1):
            # On the two parts the coefficients are 2*BOUND +/- sign*c.
            got = 2*BOUND*residual + (2*BOUND*paid + sign*z)
            assert got == 2*BOUND*den*mismatch + sign*SCALE*v
            assert (got == 0) == (mismatch == 0)


def diagnostics():
    totals = Counter()
    for beta in HISTORIES:
        support = SUPPORTS[beta]
        assert len(support) == DIM
        for a, b in product(range(DIM), repeat=2):
            z = sum((i+1)**a * right_inverse_row(i, support)[b] for i in support)
            assert z == SCALE*(a == b)
        for payloads in HISTORIES:
            negative = tuple((j, beta[j], payloads[j]) for j in LABELS)*2
            for w in (None,) + WORDS:
                words = negative if w is None else negative + (w,)
                table = signed_table(beta, words)
                totals["max"] = max(totals["max"], sum(abs(v) for _, _, v in table))
                yield table, words, w, totals


def test_records():
    # The common weight is fixed using the complete two lists before checking.
    for _, _, _, totals in diagnostics():
        pass
    den = 1 + totals["max"]
    counts = Counter()
    for table, words, w, _ in diagnostics():
        if w is None:
            negative = [expected(e, words) for e in E]
        counts["negative columns" if w is None else "translated columns"] += 1
        for e in E:
            target = expected(e, words)
            check_event(table, e, target, den)
            if w is not None:
                added = expected(e, (w,))
                assert tuple(a-b for a,b in zip(target, negative[e], strict=True)) == added
                if negative[e][0]:
                    counts["off-winner positive margins"] += 1
            counts["event equations"] += 1
            counts["signed perturbations"] += 2*DIM
            counts["winning slices"] += (target[0] == 0)
    return counts


def boundary(w, h, k, mask):
    j, x, y = w
    return (x[h]-mask[j])*(y[k]-mask[j])


def test_boundary():
    common = tuple((j, (0, 0), (1, 1)) for j in LABELS)*2
    rows = []
    s = len(LABELS)**3
    strict_checks = 0
    for h,k,mask in product(LABELS, LABELS, BITS):
        assert not any(boundary(w, h, k, mask) for w in common)
        rows.append(sum(boundary(w, h, k, mask) << c for c,w in enumerate(WORDS)))
        for q in (common, common + common + (common[0],)):
            # Strict prices measured in units of epsilon. Check both multiplicities.
            scale = 16 * (len(q) + 1) * s**2
            cap = len(q) + 1
            assert cap * (scale + cap) * (2*s)**2 < scale**2
            for w in WORDS:
                old = boundary(w, h, k, mask)
                entry = scale * old + sum(x[h] != mask[j] for j,x,_ in q + (w,))
                assert 0 <= entry - scale*old <= cap
                assert (entry >= scale) == bool(old)
                strict_checks += 1
    assert all(r.bit_count() == len(WORDS)//4 for r in rows)
    areas = []
    intersections = [(1 << len(WORDS))-1]
    for mask in range(1, 1 << len(rows)):
        bit = mask & -mask
        cols = intersections[mask-bit] & rows[bit.bit_length()-1]
        intersections.append(cols)
        areas.append(mask.bit_count() * cols.bit_count())
    assert max(areas)*8 == 2**DIM
    assert sum(r.bit_count() for r in rows) == 16*max(areas)
    return len(areas), max(areas), strict_checks


if __name__ == "__main__":
    print("Events, columns, perturbations", dict(test_records()))
    print("Boundary row sets, maximum area, strict entries", test_boundary())
