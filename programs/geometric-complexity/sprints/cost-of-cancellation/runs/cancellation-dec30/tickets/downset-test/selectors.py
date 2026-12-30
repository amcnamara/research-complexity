"""Exhaustive finite checks for selectors.md. No external dependencies."""
from itertools import combinations, product, permutations
from math import factorial


def subsets(original):
    mask = original
    while True:
        yield mask
        if mask == 0:
            return
        mask = (mask - 1) & original


def positions(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def shattered(rows, active):
    return {s for s in subsets(active) if len({x & s for x in rows}) == 1 << s.bit_count()}


def bases(rows, s):
    return {x for x in rows if not x & s and all(x | y in rows for y in subsets(s))}


def triangular(good, active):
    # Walk in the graph of complete fibers. Record each first new direction.
    root = min(good)
    todo, seen = [root], {root}
    labels, witnesses = [], []
    while todo:
        x = todo.pop()
        for bit in positions(active):
            y = x ^ bit
            if y in good and y not in seen:
                if bit not in labels:
                    labels.append(bit)
                    witnesses.append(y ^ root)
                todo.append(y)
                seen.add(y)
    assert set(labels) == set(positions(active))
    assert seen == good
    for i, (bit, w) in enumerate(zip(labels, witnesses)):
        assert bit & w and not (sum(labels[i+1:]) & w)

    def coefficients(word):
        x = word ^ root
        coeff = [0] * len(labels)
        for i in reversed(range(len(labels))):
            coeff[i] = int(bool(x & labels[i])) - sum(
                c for c, w in zip(coeff, witnesses) if w & labels[i])
        return [1 - sum(coeff)] + coeff

    cells = [root] + [root ^ w for w in witnesses]
    for x in subsets(active):
        c = coefficients(x)
        p = sum(v*(v-1) for v in c)
        assert sum(c) == 1 and p >= 0 and (p == 0) == (x in cells)
        if p == 0:
            assert cells[c.index(1)] == x
    return cells, coefficients


def test_small():
    total = majority = ample = splits = outside = 0
    for mask in range(1, 1 << 16):
        total += 1
        rows = {b.bit_length()-1 for b in positions(mask)}
        sh = shattered(rows, 15)
        closed = all(((x & y) | (x & z) | (y & z)) in rows
                     for x, y, z in combinations(rows, 3))
        pair_hull = set(range(16))
        for a, b in combinations((1, 2, 4, 8), 2):
            seen = {x & (a | b) for x in rows}
            pair_hull = {x for x in pair_hull if x & (a | b) in seen}
        assert closed == (rows == pair_hull)
        if closed:
            majority += 1
            # Collapse constants and repeated cuts after orienting at one row.
            origin = min(rows)
            columns = {frozenset(x for x in rows if (x ^ origin) & bit): bit
                       for bit in (1, 2, 4, 8)}
            columns.pop(frozenset(), None)
            assert len(shattered(rows, sum(columns.values()))) == len(rows)
        if len(sh) != len(rows):
            continue
        ample += 1
        for s in sh:
            splits += 1
            b = sum(bit for bit in positions(15 ^ s) if s | bit in sh)
            good = {x & b for x in bases(rows, s)}
            cells, _ = triangular(good, b)
            assert all(y | x in {w & (s | b) for w in rows}
                       for y in cells for x in subsets(s))
            if any(w & b not in good for w in rows):
                outside += 1
    return total, majority, ample, splits, outside


def orders_test():
    # Four selector words of a path and all four remaining selector words.
    b, s = 7, 7
    cells, coeff = triangular({0, 1, 3, 7}, b)
    payload = set(subsets(s))
    perms = list(permutations(positions(s)))
    faces = set()
    for orders in product(perms, repeat=len(cells)):
        weights = [[2*order.index(bit)+1 for bit in positions(s)] for order in orders]
        ties = set()
        for y in subsets(b):
            c = coeff(y)
            pen = sum(t*(t-1) for t in c)
            for x in payload:
                value = x.bit_count()**2 - sum(
                    c[i]*w for i, costs in enumerate(weights)
                    for bit, w in zip(positions(s), costs) if x & bit)
                assert value - 1000*pen <= 0
                if value == 1000*pen:
                    ties.add((y, x))
        expected = {(y, sum(order[:j])) for y, order in zip(cells, orders)
                    for j in range(4)}
        assert ties == expected
        faces.add(frozenset(ties))
    assert len(faces) == factorial(3)**4
    return len(faces)


def parity_control(d):
    w = {(y, x, h, a) for y, x, h, a in product(range(8), range(1 << d), range(2), range(2))
         if -(y.bit_count()-2*h-a)**2 - a*x.bit_count() == 0}
    assert len(w) == 4*(1 << d) + 4
    fibers = {y: {x for v, x, _, _ in w if v == y} for y in range(8)}
    assert {y for y in fibers if len(fibers[y]) == 1 << d} == {0, 3, 5, 6}
    assert all(0 in fiber for fiber in fibers.values())
    for m in range(7):
        assert sum((-1)**y.bit_count() for y in fibers if y & m == m) == 0
    return len(w)


if __name__ == "__main__":
    print("families, majority, ample, splits, with outside patterns", test_small())
    print("ordered faces with competing selectors", orders_test())
    print("parity control sizes", [parity_control(d) for d in range(1, 5)])
