"""Finite adverse controls for the projected K3 subtree obstruction. Run without -O."""
from itertools import combinations, product


def rank(m, c, pairs):
    """Dimension of the span of the matching equations over a prime field."""
    basis = {}
    for x, y in pairs:
        row = [pow(x, j, m) for j in range(c)] + [-pow(y, j, m) for j in range(c)]
        for i in range(2 * c):
            if not row[i] % m:
                continue
            if i in basis:
                row = [(v - row[i] * b) % m for v, b in zip(row, basis[i])]
            else:
                inv = pow(row[i], -1, m)
                basis[i] = [v * inv % m for v in row]
                break
    return len(basis)


def rank_checks():
    m, c = 53, 6
    total = 0
    for slope in range(1, m):
        for shift in range(m):
            pairs = [(x, (slope * x + shift) % m) for x in range(1, m)]
            pairs = [(x, y) for x, y in pairs if y][:25]
            assert len(pairs) > 4 * c and rank(m, c, pairs) == c
            total += 1
    # A single anomalous pair need not be on the line. The polynomial
    # identities persist. In this example every solution has P = Q.
    noisy = [(x, x) for x in range(1, 25)] + [(25, 26)]
    assert rank(m, c, noisy) == 7
    assert all((x * (x - 51) - y * (y - 51)) % m == 0 for x, y in noisy)
    # P(X) = X^2, Q(X) = X. No fractional linear identity can account
    # for this solution, but the rank is above the cutoff.
    square = [(x, x * x % m) for x in range(1, 26)]
    assert len({y for _, y in square}) == len(square)
    assert rank(m, c, square) == 9
    print("affine matchings", total, "ranks (affine, noisy, square)", c, 7, 9)


def supports(u, m):
    """All qualifying supports inside u for k=6,c=3. Constant second differences."""
    out = set()
    for a, b, c in product(u, repeat=3):
        delta = (a - 2 * b + c) % m
        d = (delta + 2 * c - b) % m
        if d not in u:
            continue
        e = (delta + 2 * d - c) % m
        if e not in u:
            continue
        f = (delta + 2 * e - d) % m
        if f in u:
            v = frozenset((a, b, c, d, e, f))
            if len(v) >= 3:
                out.add(v)
    return out


def interference():
    m = 11
    a, b = frozenset([0, 5, 7]), frozenset([2, 3, 9])
    terms = supports(a | b, m)
    # Compare the recurrence with direct enumeration of the polynomials.
    images = {frozenset((x + y * i + z * i * i) % m for i in range(1, 7))
              for x, y, z in product(range(m), repeat=3)}
    assert terms == {s for s in images if len(s) >= 3 and s <= a | b}
    assert a in terms and b in terms and len(terms) == 25
    assert all(any(s <= (a | b) - {x, y} for s in terms) for x, y in product(a, b))
    print("two small rows, qualifying supports", len(terms), "spurious passes", 9)


def projected_pair():
    m = 211
    rows = [(146, 178, 194), (46, 76, 197), (102, 118, 150), (0, 22, 85)]
    u = set().union(*rows)
    terms = supports(u, m)
    assert len(u) == 12 and terms == set(map(frozenset, rows))

    # The first leaf requires the middle positions from rows {0,1} or {2,3}.
    # The second requires both outer positions from {0,2} or {1,3}.
    # The two pairs of rows always intersect.
    second = [(1, 94, 132, 191), (19, 88, 123, 194)]
    base = [{rows[i][0] for i in range(3)}, {39, 102, 164}]
    wires = [dict(zip(rows[0][1:] + rows[1][1:], [r[1] for r in rows])),
             dict(zip(second[0] + second[1],
                      [rows[i][j] for i in (0, 2, 1, 3) for j in (0, 2)]))]
    for fixed, slots in zip(base, wires):
        assert fixed.isdisjoint(slots) and set(slots.values()) <= u
        assert all(0 <= x < m for x in fixed | slots.keys())
        assert not supports(fixed, m)
    families = [supports(base[i] | wires[i].keys(), m) for i in range(2)]
    assert families[0] == set(map(frozenset, rows[:2]))
    assert families[1] == set(map(frozenset, second))
    assert all(len(s) == 3 for s in base)

    def answer(w):
        return any(s <= w for s in terms)

    def vector(w):
        data = [base[i] | {slot for slot, bit in wires[i].items() if bit in w}
                for i in range(2)]
        return tuple(any(s <= data[i] for s in families[i]) for i in range(2))

    checked = common = missed = 0
    above, below = set(), set()
    for size in range(13):
        for word in combinations(sorted(u), size):
            w = set(word)
            y = answer(w)
            result = vector(w)
            middle = [r[1] in w for r in rows]
            outer = [r[0] in w and r[2] in w for r in rows]
            assert result == ((middle[0] and middle[1]) or (middle[2] and middle[3]),
                              (outer[0] and outer[2]) or (outer[1] and outer[3]))
            assert not all(result) or y
            checked += 1
            common += all(result)
            missed += y and not all(result)
            above.update(i for i, v in enumerate(result) if v and not y)
            below.update(i for i, v in enumerate(result) if not v and y)
    assert above == below == {0, 1} and common > 0 and missed > 0
    print("projection inputs, conjunction passes, missed winners", checked, common, missed)

    # A line has fixed choices 0 or 1 and wildcard 2. For every
    # monochromatic line compare the center with a common endpoint.
    equal = 0
    for pattern in product(range(3), repeat=4):
        if 2 not in pattern:
            continue
        ends = [u - {r[j if a == 2 else a] for r, a in zip(rows, pattern)}
                for j in range(2)]
        center = u - {r[a] for r, a in zip(rows, pattern) if a != 2}
        assert answer(center) and all(not answer(w) for w in ends)
        assert all(vector(center)[i] == vector(w)[i] for i, w in enumerate(ends))
        if vector(ends[0]) == vector(ends[1]):
            equal += 1
            assert vector(center) == vector(ends[0])
            positive, negative = center, ends[0]
    assert equal > 0
    # Minimize and maximize with the full field as universe for the loser.
    small = next(s for s in terms if s <= positive)
    assert all(not answer(small - {x}) for x in small)
    big = set(negative)
    for x in range(m):
        if x not in big and not supports(big | {x}, m):
            big.add(x)
    assert not supports(big, m)
    assert all(supports(big | {x}, m) for x in set(range(m)) - big)
    assert all(not a or b for a, b in zip(vector(small), vector(big)))
    print("lines, monochromatic, extreme sizes", 3**4 - 2**4, equal, len(small), len(big))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    rank_checks()
    interference()
    projected_pair()
