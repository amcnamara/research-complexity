"""Finite checks for nested.md. Standard library only, no asymptotic inference."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def cube(n):
    return product((0, 1), repeat=n)


def outer_terms():
    # Two inner roles with two possible locations. Add a term for nonconstant
    # count. Empty, one- and two-bit data scopes all occur.
    inner = [({0: a, 1: a}, {}) for a in range(2)]
    for a in range(2):
        for i, j in cube(2):
            inner.append(({0: a, 1: 1 - a}, {a: i, 1 - a: j}))
    inner.append(({0: 0}, {0: 1}))
    q = 4
    outer = [({}, {0: x, 1: x}, {}) for x in range(q)]
    for raw, data in inner:
        for xs in product(range(q), repeat=len(data)):
            if len(set(xs)) == len(xs):
                addr = dict(zip(data, xs))
                outer.append((raw, addr, {addr[i]: v for i, v in data.items()}))

    def holds(pattern, word):
        return all(word[i] == b for i, b in pattern.items())

    valid = invalid = 0
    values = set()
    for raw in cube(2):
        for addr in product(range(q), repeat=2):
            for data in cube(q):
                count = sum(holds(a, raw) and holds(b, addr) and holds(c, data)
                            for a, b, c in outer)
                assert count >= 1
                if addr[0] == addr[1]:
                    invalid += 1
                    continue
                selected = tuple(data[x] for x in addr)
                old = sum(holds(a, raw) and holds(b, selected) for a, b in inner)
                assert old == count
                values.add(old)
                valid += 1
    assert values == {1, 2}
    print("toy terms, valid words, collisions", len(outer), valid, invalid)


def repeats(part, live):
    return sum(max(len(live.intersection(group)) - 1, 0) for group in part)


def simultaneous():
    # Every pair belongs to precisely one of the 31 matchings. Each
    # matching admits a repeat-free triple, but no triple serves them all.
    q, d, s = 32, 3, 4096
    w = 2 * (2 * s - 1).bit_length()
    matchings = [tuple((x, x ^ a) for x in range(q) if x < (x ^ a))
                 for a in range(1, q)]
    partial = [((0, 1, 2), (3, 4)), ((1, 4, 5), (9, 10)), ()]
    parts = matchings + partial
    wide = set(range(w))
    # Explicit matching factors use two indicator terms per pair. The last
    # three occurrences use at most 200 leaves including their raw literals.
    assert 31 * 16 * 2 * 2 + 200 + w + 1 <= s and w > d
    best = [q] * len(parts)
    sums = [0] * len(parts)
    mass = good_cost = F(0)
    num = comb(q, d)
    for word in combinations(range(q), d):
        live = set(word)
        counts = [repeats(part, live) for part in parts]
        assert sum(counts[:31]) == comb(d, 2)
        best = list(map(min, best, counts))
        for j, c in enumerate(counts):
            sums[j] += 2 ** c
        # One further wide monomial fixes all data there to zero and
        # includes one raw literal. Ignore the latter even if inconsistent.
        good = 1 - F(1, 2 ** len(wide - live))
        mass += good
        good_cost += good * sum(2 ** c for c in counts)
    assert not any(best) and mass >= F(num, 2)
    cap = prod(1 + F(i * w, q - i) for i in range(d))
    assert max(sums) <= num * cap
    assert good_cost <= mass * 8 * s * s
    print("live sets, partitions, min aggregate matching repeats", num, len(parts), 3)
    print("good mass fraction, conditional mean cost", mass / num, good_cost / mass)


def local_slices():
    # Deliberately leave raw bits until *after* fixing the common data pin.
    # On each scope the table itself changes with the local raw word.
    q, d = 8, 3
    parts = [((0, 1, 2), (3, 4)), ((1, 4, 5), (2, 7)), ()]
    checked = 0
    for live in combinations(range(q), d):
        for part in parts:
            groups = [tuple(x for x in g if x in live) for g in part]
            fixed = [x for g in groups for x in g[:-1]]
            assert len(fixed) == repeats(part, set(live))
            for raw in cube(2):
                def value(data):
                    if not part:
                        return 1 + raw[1]
                    return prod(1 + (sum(data[x] for x in g) % 2 == raw[i])
                                for i, g in enumerate(part))

                # Compile a product of unary tables per slicing word.
                terms = []
                for bits in cube(len(fixed)):
                    pins = dict(zip(fixed, bits))
                    tables = {x: (int(y == 0), int(y == 1)) for x, y in pins.items()}
                    weight = 1 if part else 1 + raw[1]
                    for j, (group, remaining) in enumerate(zip(part, groups)):
                        # Outside the live set all unused data are pinned to 1.
                        offset = sum(pins.get(x, 1) for x in group if x not in remaining[-1:])
                        if remaining:
                            tables[remaining[-1]] = tuple(1 + ((offset + y) % 2 == raw[j])
                                                          for y in range(2))
                        else:
                            weight *= 1 + (offset % 2 == raw[j])
                    terms.append((weight, tables))
                assert len(terms) == 2 ** repeats(part, set(live))
                for ys in cube(d):
                    data = [1] * q
                    for x, y in zip(live, ys):
                        data[x] = y
                    assert value(data) == sum(a * prod(v[data[x]] for x, v in ts.items())
                                              for a, ts in terms)
                    checked += 1
    print("local raw/data checks including empty scope", checked)


def product_root():
    # K4 stars. A scope must be a union of whole stars, and the equation
    # of the sliced output forces all selected locations into one child.
    edges = tuple(combinations(range(4), 2))
    stars = [{i for i, e in enumerate(edges) if v in e} for v in range(4)]
    proper = 0
    for bits in cube(8):
        if len(set(bits)) == 1:
            continue
        proper += 1
        assert any(any(len({bits[choice[i]] for i in star}) > 1 for star in stars)
                   for choice in combinations(range(8), len(edges)))
    print("proper data splits ruled out", proper)


if __name__ == "__main__":
    outer_terms()
    simultaneous()
    local_slices()
    product_root()
