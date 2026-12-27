"""Exact finite checks of gated prefixes. No floating point rank decisions."""
from functools import lru_cache
from itertools import combinations
from math import gcd


def edges(n):
    return [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]


def bits(word):
    while word:
        low = word & -word
        yield low
        word -= low


def parity(word):
    return word.bit_count() % 2


def span(columns):
    values = {0}
    for a in columns:
        if a not in values:
            values |= {x ^ a for x in values}
    return values


def canon(a, e, v):
    other = v ^ e
    return min(a & other, (~a) & other)


def odd_signs(n, red, e, blue):
    """Compute possible prefix incidence vectors in the active row block."""
    v = (1 << n) - 1
    left, right = span(red), span(blue)
    out = left & {a ^ (v ^ e) for a in right}
    changes = left & right
    assert out and (0 in out or (v ^ e) in out)
    project = lambda family: {canon(a, e, v) for a in family}
    assert project(out) == project(changes)
    # Compare with the unrestricted incidence connectivity.
    full = left & span(blue + [e])
    assert len(full) <= 8 * len(project(out)) <= 8 * len(full)
    return out


def expected(n, e, masks, unit):
    v = (1 << n) - 1
    classes = {canon(a, e, v) for a in masks}
    constant = {parity((e & -e) & a) for a in masks if not canon(a, e, v)}
    return len(classes) - int(unit and constant == {0})


def exact_rank(rows):
    """Integer row reduction by cross products with content removed."""
    pivots = {}
    for row in rows:
        while any(row):
            k = next(i for i, a in enumerate(row) if a)
            if k not in pivots:
                pivots[k] = row
                break
            p = pivots[k]
            row = [a*p[k] - b*row[k] for a, b in zip(row, p)]
            scale = gcd(*row)
            if scale:
                row = [a // scale for a in row]
    return len(pivots)


@lru_cache(maxsize=None)
def verify_distinct(n, masks, unit):
    """Gate 01 forced. Use actual odd shores and both real rank formulas."""
    e = 3
    denom = 1 if unit else 2**101
    shores = [s for s in range(1 << n) if s & e == 1 and parity(s)]
    rows = [[denom - (-1)**parity(s & a) for s in shores] for a in masks]
    assert exact_rank(rows) == expected(n, e, masks, unit)
    # For matching rows or for all odd rows, grouping by one side suffices.
    nonzero = [tuple(r) for r in rows if any(r)]
    assert min(len(set(nonzero)), len(set(zip(*nonzero)))) == expected(n, e, masks, unit)


def matchings(word):
    if not word:
        yield ()
        return
    a = word & -word
    for b in bits(word ^ a):
        for m in matchings(word ^ a ^ b):
            yield (a | b,) + m


def check_matching(n):
    e = 3
    rest = ((1 << n) - 1) ^ e
    others = [x for x in edges(n) if not x & e]
    pairs = list(matchings(rest))
    classes, mixed_constant = set(), 0
    for c in range(1 << len(others)):
        red = {x for i, x in enumerate(others) if c >> i & 1}
        masks = frozenset(sum(a for a in m if a in red) for m in pairs)
        if 0 < len(red) < len(others) and masks <= {0, rest}:
            mixed_constant += 1
        for unit in (False, True):
            # No signs besides the positive ones. Check a spanning family of all
            # distinct characters once, and their precise labels on each coloring.
            q = {canon(a, e, rest | e) for a in masks}
            assert expected(n, e, masks, unit) == len(q) - int(unit and 0 in q)
            classes.update(q)
            if n <= 6:
                verify_distinct(n, masks, unit)
    for unit in (False, True):
        verify_distinct(n, frozenset(classes), unit)
    print("matching n, colorings, mixed with only constant sign", n, 1 << len(others), mixed_constant)
    assert mixed_constant == (6 if n == 6 else 0)


def check_odd(n):
    e = 3
    rest = ((1 << n) - 1) ^ e
    others = edges(n)[1:]
    # Directly list every odd-degree graph containing e, without the span test.
    incidence = [0]
    for x in others:
        incidence += [a ^ x for a in incidence]
    active = [i for i, a in enumerate(incidence) if a == rest]
    for c in range(len(incidence)):
        red = [x for j, x in enumerate(others) if c >> j & 1]
        blue = [x for x in others if x not in red]
        masks = frozenset(incidence[m & c] for m in active)
        assert masks == odd_signs(n, red, e, blue)
        for unit in (False, True):
            verify_distinct(n, masks, unit)
    print("odd n, active rows, colorings", n, len(active), len(incidence))


def order(n):
    u, v, x, y = 1, 2, 4, 8
    all_edges = edges(n)
    start = [a for a in all_edges if a & (v | y) and not a & (u | x)]
    middle = [x | y, u | v, v | x, u | y]
    return start + middle + [a for a in all_edges if a not in start + middle]


def extrema(n):
    seq = order(n)
    assert sorted(seq) == sorted(edges(n))
    counts = [[], []]
    for j, e in enumerate(seq):
        masks = odd_signs(n, seq[:j], e, seq[j+1:])
        for unit in (False, True):
            counts[unit].append(expected(n, e, masks, unit))
    assert [max(c) for c in counts] == [2**(n-3), 2**(n-3)-1]
    print("optimal order n, two peaks", n, *map(max, counts))


def direct():
    # Test the raw edge entries, including zero gates, against the telescope.
    n = 6
    v = (1 << n) - 1
    seq = order(n)
    counts = [0]
    for e in seq:
        counts += [a ^ e for a in counts]
    total = 0
    for m, a in enumerate(counts):
        if a != v:
            continue
        for s in range(1, v, 2):
            if not parity(s):
                continue
            cross = sign_sum = prefix = 0
            for j, e in enumerate(seq):
                b = ((m >> j) & 1) * parity(e & s)
                assert (-1)**parity(prefix & s) == (-1)**(cross % 2)
                sign_sum += b * (-1)**(cross % 2)
                cross += b
                if m >> j & 1:
                    prefix ^= e
            assert cross % 2 and sign_sum == 1
            total += 1
    print("all odd row and cut pairs at six vertices", total)


def ladder(cols):
    seq = []
    for i in range(cols):
        seq.append(3 << (2 * i))
        if i + 1 < cols:
            seq.extend([5 << (2 * i), 10 << (2 * i)])
    v = (1 << (2 * cols)) - 1
    for j, e in enumerate(seq):
        # At most two sign rows, even before identifying identical signs.
        both = span(seq[:j]) & {a ^ (v ^ e) for a in span(seq[j+1:])}
        assert 1 <= len(both) <= 2
    print("ladder columns, gates", cols, len(seq))


if __name__ == "__main__":
    for size in (4, 6, 8):
        check_matching(size)
    for size in (4, 6):
        check_odd(size)
    for size in (4, 6, 8, 10, 12):
        extrema(size)
    direct()
    ladder(7)
