"""Expand the signed block construction in original cell literals."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import comb
from random import Random
from profiles import expand


def prefixes(block):
    """Disjoint first-loss expansion of 1 minus a product of win literals."""
    prefix = 0
    while block:
        first = block & -block
        yield prefix, first, 1
        prefix |= first
        block ^= first


def exclusions(masks):
    items = [(0, 0, 1)]
    for mask in masks:
        if not mask:
            return []
        items += [(p | mask, q, -s) for p, q, s in items]
    return items


@cache
def residual(rows):
    """Signed no-full-row event on one block, with local violations."""
    a = len(rows)
    ans = []
    # i has latest first zero, ties won by the smallest index.
    for i, row in enumerate(rows):
        for left, bit, _ in prefixes(row):
            col = [(1 << (bit.bit_length()-row.bit_length()+r.bit_length()-1))
                   for r in rows]
            earlier = [r & (j-1) for r, j in zip(rows, col)]
            assert col[i] == bit and earlier[i] == left
            for v in range(a+1):
                # v=a for an all-zero column, otherwise first one in it.
                if v == i:
                    continue
                forced = col[v] if v < a else 0
                fail = bit | sum(col[:v])
                loose = [earlier[u] | (col[u] if u > i else 0)
                         for u in range(a) if u not in (v, i)]
                tail = exclusions(loose)
                cases = prefixes(earlier[v]) if v < a else [(0, 0, 1)]
                for x, y, _ in cases:
                    for e, _, s in tail:
                        p, q = left | forced | x | e, fail | y
                        if not p & q:
                            ans.append((p, q, s))
    t = rows[0].bit_count()
    assert len(ans) <= a*t*(a+1)*t*2**(a-1)
    return ans


def violations(a, b):
    rows = [((1 << b)-1) << (i*b) for i in range(a)]
    columns = [sum(1 << (i*b+j) for i in range(a)) for j in range(b)]

    def legal(p, q):
        if any(p & r == r for r in rows) or any(q & c == c for c in columns):
            return True
        pairs = [(p & row, q & row) for row in rows]
        for i, j in combinations(range(a), 2):
            u, v = pairs[i]
            x, y = pairs[j]
            if u & (y >> ((j-i)*b)) and v & (x >> ((j-i)*b)):
                return True
        return False

    return rows, legal


def verify_residual(a, t):
    rows, legal = violations(a, t)
    table = residual(tuple(rows))
    assert all(legal(p, q) for p, q, _ in table)
    truth(table, a*t, lambda x: int(all(x & r != r for r in rows)))
    print("residual", a, t, "occurrences", len(table), "assignments", 1 << (a*t))


def witness(p, q, a, r):
    for i, j in combinations(range(a), 2):
        ip, jp = (p >> (i*r)) & (q >> (j*r)), (p >> (j*r)) & (q >> (i*r))
        ip &= (1 << r)-1
        jp &= (1 << r)-1
        if ip and jp:
            c, d = (ip & -ip).bit_length()-1, (jp & -jp).bit_length()-1
            return j*r+c, i*r+d
    raise AssertionError("missing abstract rectangle")


def construction(a, b, t):
    assert 2 <= a <= b and 1 <= t and (a-1)*t < b
    blocks = [((1 << min(t, b-j))-1) << j for j in range(0, b, t)]
    r = len(blocks)
    cells = [block << (i*b) for i in range(a) for block in blocks]
    for p, q, label in expand(a, r):
        fixed = sum(mask for k, mask in enumerate(cells) if p >> k & 1)
        losses = {k for k in range(a*r) if q >> k & 1}
        if label == "rectangle":
            k, l = witness(p, q, a, r)
            losses.remove(k)
            losses.remove(l)
            special = [(u | v, x | y, 1)
                       for u, x, _ in prefixes(cells[k])
                       for v, y, _ in prefixes(cells[l])]
        elif label >= a:
            ids = [i*r + label-a for i in range(a)]
            assert set(ids) <= losses
            losses.difference_update(ids)
            special = residual(tuple(cells[k] for k in ids))
        else:
            special = [(0, 0, 1)]
        for extra, _, s in exclusions([cells[k] for k in sorted(losses)]):
            for yes, no, c in special:
                assert not no & (fixed | extra | yes)
                yield fixed | extra | yes, no, s*c


def truth(terms, n, expected):
    table = [0]*(1 << n)
    for p, q, s in terms:
        free = ((1 << n)-1) ^ (p | q)
        sub = free
        while True:
            table[p | sub] += s
            if not sub:
                break
            sub = (sub-1) & free
    assert all(y == expected(x) for x, y in enumerate(table))


def check(a, b, t):
    cap = 2*b-1+(a-1)*t
    r = (b+t-1)//t
    rows, legal = violations(a, b)
    weights = Counter()
    count = 0
    for p, q, s in construction(a, b, t):
        assert (p | q).bit_count() <= cap
        assert legal(p, q)
        count += 1
        weights[p, q] += s
    terms = [(p, q, w) for (p, q), w in weights.items() if w]
    mass = sum(abs(w) for _, _, w in terms)
    assert len(terms) <= mass <= count <= 2*a*comb(a+r, a)*a*(a+1)*t*t*4**a
    maximum = max(abs(w) for _, _, w in terms)
    degree = max((p | q).bit_count() for p, q, _ in terms)
    signed = sum(w < 0 for _, _, w in terms)
    assert degree <= cap
    if a*b <= 18:
        truth(terms, a*b, lambda _: 1)
        mode = f"all {2**(a*b)}"
    else:
        gen = Random(12345)
        tests = [0, sum(rows)] + rows
        if a >= 3:
            tests.append((rows[0]-2) | (rows[1]-(1 << b)) | rows[2])
        for _ in range(24):
            x = gen.getrandbits(a*b)
            tests.extend([x, x | gen.choice(rows)])
        for x in tests:
            assert sum(w for p, q, w in terms if x & p == p and not x & q) == 1
        mode = f"sample {len(tests)}"
    print(a, b, t, count, len(terms), mass, maximum, signed, degree, cap, mode)


if __name__ == "__main__":
    for n, m in [(2, 3), (3, 2), (3, 4), (4, 3), (4, 5)]:
        verify_residual(n, m)
    print("a b t generated support mass maxabs negative degree cap tests")
    for args in [(2, 5, 3), (3, 5, 2), (3, 6, 2), (3, 9, 3),
                 (3, 9, 4), (4, 16, 4), (4, 16, 5)]:
        check(*args)

    # The width choice for each integral amount of useful extra degree.
    for b in range(2, 101):
        for a in range(2, b+1):
            for s in range(b-a+1):
                t = 1+s//(a-1)
                r = (b+t-1)//t
                assert r >= a and (a-1)*t < b
                assert b+(2*a-2)*t <= 2*b-1+(a-1)*t <= 2*b+a-2+s
                assert (a+r)*(a+s) <= 6*a*b
    a = 24
    b = a*a
    low = comb(b+a-3, a-2)
    high = 2*a*comb(2*a, a)*a*(a+1)*a*a*4**a
    assert 2**132 <= low and high < 2**117
    print("24 by 576", "floor log2 at minimum", low.bit_length()-1,
          "block upper bits", high.bit_length())
