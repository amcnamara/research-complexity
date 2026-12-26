"""Finite controls for the pinned join claim. Uses only the standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, prod


def edge(i, j):
    assert i != j
    lo, hi = sorted((i, j))
    return 1 << (comb(hi, 2) + lo)


def pairs(vertices):
    return sum(edge(i, j) for i, j in combinations(vertices, 2))


def contains(x, want):
    return x & want == want


def deposit(word, flags):
    return sum(b for j, b in enumerate(flags) if word >> j & 1)


def instance(h, v, length):
    # The two controls use complete hosts of orders 1 and 3 per shore.
    m, n, k = h*h, comb(v, 2), (v+1)//2
    b, a, t = k-h-2, v//4, v//(4*(m+1))
    assert 8*(m+1) <= v and 1 <= length <= a*t and a*t*32*(m+1) >= n
    match = [sum(1 << (r*h+c) for r, c in enumerate(p)) for p in permutations(range(h))]
    assert all(any(x >> i & 1 for x in match) for i in range(m))
    boundary = a+t*(m+1)
    assert b >= 0 and boundary+b <= v
    labels = list(range(1, v, 2)) + list(range(0, v, 2))
    corners = labels[:boundary]
    fill = labels[boundary:boundary+b]
    assert pairs(labels) == (1 << n)-1
    fixed = pairs(fill) | sum(edge(i, j) for i in fill for j in corners)
    slots = []
    for i in range(t):
        start = a+i*(m+1)
        u, *leaves = corners[start:start+m+1]
        fixed |= sum(edge(u, z) for z in leaves)
        for j, l in combinations(range(m), 2):
            if j//h != l//h and j % h != l % h:
                fixed |= edge(leaves[j], leaves[l])
        for selector in (corners[:a] if i % 2 == 0 else corners[:a][::-1]):
            slots.append((edge(selector, u), [edge(selector, z) for z in leaves]))
    c = 2 * comb(h, 2)**2
    assert fixed.bit_count() == comb(b, 2)+b*boundary+t*(c+m)
    # Start at the turn of two consecutive panels for a short list.
    slots = slots[a-2:] + slots[:a-2]
    variable = sum(ctrl+sum(flags) for ctrl, flags in slots)
    assert variable.bit_count() == (m+1)*len(slots) and not fixed & variable
    maximum = fixed | variable
    assert maximum.bit_length() <= n
    # Inspect every possible residual vertex set in the maximal graph.
    # A threshold clique needs at least k-b of these vertices. Every such
    # residual clique can be completed by adding the same fillers.
    adjacent = {e: bool(maximum & e) for e in (edge(i, j) for i, j in combinations(corners, 2))}
    demands = Counter()
    for subset in combinations(corners, k-b):
        if all(adjacent[edge(i, j)] for i, j in combinations(subset, 2)):
            demands[pairs(subset) & variable] += 1
    expected = Counter(ctrl | deposit(x, flags) for ctrl, flags in slots for x in match)
    assert demands == expected and all(count == 1 for count in demands.values())
    assert comb(boundary, k-b) >= len(demands)
    return n, fixed, slots[:length], match, demands


def gaps(yes, no, width):
    """Exhaust the distinct test columns at prices zero and one."""
    assert sum(yes.values()) == sum(no.values())
    words = sorted(set(yes) | set(no))
    diff = [yes.get(w, 0)-no.get(w, 0) for w in words]
    columns = {0, (1 << len(words))-1}
    for j in range(width):
        columns.add(sum(((w >> j) & 1) << i for i, w in enumerate(words)))

    def optimum(choices):
        score = max(sum(d for i, d in enumerate(diff) if c >> i & 1) for c in choices)
        return Fraction(score, sum(yes.values()))

    extra = {r for a, b in combinations(columns, 2) for r in (a & b, a | b)}
    return optimum(columns), optimum(columns | extra)


def mean(law):
    return Fraction(sum(w.bit_count()*p for w, p in law.items()), sum(law.values()))


def check(h, v, length, yes, no):
    n, fixed, slots, match, demands = instance(h, v, length)

    def g(x):
        return any(contains(x, a) for a in match)

    def target(graph):
        assert contains(graph, fixed) and graph.bit_length() <= n
        return any(contains(graph, a) for a in demands)

    assert all(map(g, yes)) and not any(map(g, no))
    m = h*h
    scale = sum(yes.values())*sum(no.values())
    source = gaps({x: mass*sum(no.values()) for x, mass in yes.items()},
                  {z: mass*sum(yes.values()) for z, mass in no.items()}, m)
    # Each pair records both interior graphs in the very same draw.
    mass = [Counter() for _ in slots]
    forwards = [(Counter(), Counter()) for _ in slots]
    links = 0
    for draw in product(product(yes, no), repeat=length):
        weight = prod(yes[y]*no[z] for y, z in draw)
        prev = None
        for i, (ctrl, flags) in enumerate(slots):
            exterior = fixed
            for j, (c, positions) in enumerate(slots):
                if j <= i:
                    exterior |= c
                if j != i:
                    past_or_future = draw[j][1] if j < i else draw[j][0]
                    exterior |= deposit(past_or_future, positions)
            y, z = draw[i]
            p = exterior | deposit(y, flags)
            q = exterior | deposit(z, flags)
            assert target(p) and not target(q)
            assert p & ~sum(flags) == q & ~sum(flags) == exterior
            if prev is not None:
                assert contains(p, prev) and p ^ prev == ctrl
                links += 1
            prev = q
            mass[i][exterior, y, z] += weight
            forwards[i][0][p] += weight
            forwards[i][1][q] += weight

    components = 0
    for i, table in enumerate(mass):
        assert sum(table.values()) == scale**length
        flags = slots[i][1]
        for exterior in {key[0] for key in table}:
            components += 1
            subtotal = sum(table[exterior, y, z] for y, z in product(yes, no))
            for y, z in product(yes, no):
                assert scale*table[exterior, y, z] == subtotal*yes[y]*no[z]
            for x in range(1 << m):
                assert target(exterior | deposit(x, flags)) == g(x)
        p_law, q_law = forwards[i]
        assert sum(p_law.values()) == sum(q_law.values()) == scale**length
        assert gaps(p_law, q_law, n) == source

    drift = mean(forwards[-1][1])-mean(forwards[0][0])
    assert drift == length*(mean(no)-mean(yes)) + length-1
    print("v K demands components joins drift gaps", v, length, len(demands),
          components, links, drift, *(str(q) for q in source))
    return fixed, slots


if __name__ == "__main__":
    assert __debug__
    # All flags essential. The row deletion retains a maximum-size loser.
    diag, full = 0b100010001, 0b111111111
    row, hall = 0b111111000, 0b111001001
    assert diag.bit_count() == 3 and row.bit_count() == 6 and (diag ^ row).bit_count() == 5
    check(1, 16, 8, {1: 1}, {0: 1})
    check(3, 80, 40, {diag: 1}, {row: 1})
    check(3, 81, 1, {diag: 1, full: 4}, {row: 2, hall: 5})
    fixed, slots = check(3, 81, 3, {diag: 1, full: 4}, {row: 2, hall: 5})

    # Negative controls. Zeroing future data or redrawing them independently
    # can break the required relation even with correct source signs.
    (c0, f0), (c1, f1), (_, f2) = slots
    common = fixed | c0 | deposit(row, f0) | deposit(diag, f2)
    before = common | deposit(full, f1)
    after = common | c1 | deposit(diag, f1)
    assert not contains(after, before) and (after ^ before).bit_count() == 7
    assert (after ^ common).bit_count() == 4
    print("redraw and blank costs", (after ^ before).bit_count(), (after ^ common).bit_count())
