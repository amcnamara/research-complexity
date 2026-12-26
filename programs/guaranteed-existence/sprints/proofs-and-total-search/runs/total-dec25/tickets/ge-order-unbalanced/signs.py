"""Pair tests on nonnegative expansions. No external packages."""
from collections import Counter
from itertools import combinations, permutations
from math import comb
from profiles import expand


def moment(p, rows, width):
    # Column-major packing in the test matrix of selected columns only.
    return int(not any(all(p & 1 << (i + j*rows) for j, i in enumerate(perm))
                       for perm in permutations(range(rows), width)))


def mixed(p, q, rows, width):
    s = 0
    sub = q
    while True:
        s += (-1)**sub.bit_count() * moment(p | sub, rows, width)
        if not sub:
            return s
        sub = (sub-1) & q


def pairs(m):
    n = 2*m
    full = (1 << n)-1
    first = (1 << m)-1
    tally = Counter()
    atoms = {}
    for p in range(1 << n):
        q = full ^ p
        while True:
            value = mixed(p, q, m, 2)
            assert value >= -1
            hit = q & first != 0 and q >> m != 0
            assert hit or value >= 0
            tally[hit, value] += 1
            if p | q == full and value:
                a, b = p & first, p >> m
                assert a & b in (a, b)
                atoms[p] = value
            if not q:
                break
            q = (q-1) & (full ^ p)
    assert sum(tally.values()) == 3**n and sum(atoms.values()) == 1
    print("residual rows", m, "mixed tests", 3**n, "negative", tally[True, -1],
          "nonzero atoms", len(atoms))


def payments(a, b):
    full = (1 << b)-1
    allrows = [full << (i*b) for i in range(a)]
    cols = [sum(1 << (i*b+j) for i in range(a)) for j in range(b)]
    terms = []
    for p, q, _ in expand(a, b):
        i = next((i for i, r in enumerate(allrows) if p & r == r), None)
        if i is not None:
            terms.append((i, p, q))
    def pack(mask, sel, other):
        return sum(((mask >> (r*b+j)) & 1) << (k*(a-1)+l)
                   for k, j in enumerate(sel) for l, r in enumerate(other))
    paid = Counter()
    for c, d in combinations(range(b), 2):
        s = 0
        loss = 0
        for i, p, q in terms:
            if q & ~(cols[c] | cols[d]):
                continue
            res = [r for r in range(a) if r != i]
            u, v = [pack(mask, (c, d), res) for mask in (p, q)]
            w = mixed(u, v, a-1, 2)
            s += w
            loss += (w < 0)
        assert s == a-comb(a, 2)
        assert loss >= comb(a, 2)-a
        paid[loss] += 1
    assert sum(k*v for k, v in paid.items()) <= len(terms)
    print(a, b, "row terms", len(terms), "payments", dict(paid))


def signed(a, b, t):
    from blocks import construction, truth, violations
    rows, legal = violations(a, b)
    terms = Counter()
    ordinary = 0
    generated = 0
    for p, q, s in construction(a, b, t):
        ordinary += 1
        fixed = [r for r in rows if r & p == r]
        first = [r & -r for r in fixed] if q else []
        base = p ^ sum(first)
        family = [(q, s)]
        for e in first:
            family += [(v | e, -w) for v, w in family]
        for v, w in family:
            generated += 1
            assert legal(base, v) and not base & v
            assert (base | v) & ~(p | q) == 0
            terms[base, v] += w
    table = [(p, q, s) for (p, q), s in terms.items() if s]
    assert all(not q or all(r & p != r for r in rows) for p, q, _ in table)
    assert sum(abs(s) for _, _, s in table) <= generated <= ordinary * 2**a
    truth(table, a*b, lambda _: 1)
    print(a, b, t, "signed units before", ordinary, "after", generated,
          "support", len(table), "mass", sum(abs(s) for _, _, s in table),
          "degree", max((p | q).bit_count() for p, q, _ in table),
          "assignments", 2**(a*b))


if __name__ == "__main__":
    for m in range(1, 6):
        pairs(m)
    for a, b in [(3, 6), (4, 16), (5, 7), (6, 6)]:
        payments(a, b)
    # A rank-three analogue can be negative on only two negative columns.
    p = (1 << 0) | (1 << 8)
    q = (1 << 1) | (1 << 3)
    assert mixed(p, q, 3, 3) == -1
    print("three columns, two negative columns, response", mixed(p, q, 3, 3))
    for dims in [(3, 5, 2), (3, 6, 2), (4, 5, 1)]:
        signed(*dims)
