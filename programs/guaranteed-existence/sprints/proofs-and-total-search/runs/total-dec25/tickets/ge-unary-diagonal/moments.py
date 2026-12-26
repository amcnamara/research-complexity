"""Exact finite controls for the two count chains. Standard library only."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, factorial, prod


def falling(c, r):
    return prod(c - j for j in range(r))


def subtuples(items, limit):
    for r in range(min(len(items), limit) + 1):
        yield from combinations(items, r)


def check_telescoping():
    # Two left ports share a bit. Test all raw words, including ascents.
    count = 0
    for x, y, *z in product(range(2), repeat=2 + 3 * (2 - 1) + 2 * (3 - 1)):
        left = [(x, z[0], 0), (x, z[1], 0), (1, z[2], 0)]
        right = [(y, *z[3:5], 0), (1, *z[5:7], 0)]
        weight = 0
        for sign, ports in ((-1, left), (1, right)):
            for word in ports:
                weight += sign * sum(a < b for a, b in zip(word, word[1:]))
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                weight += (a[j] > a[j+1]) - (b[i] > b[i+1])
        assert weight == 2*x - y
        count += 1

    for n in range(1, 4):
        for steps in range(1, 5):
            for layer in product(range(2*n+1), repeat=steps):
                pairs = list(zip((n+1,) + layer, layer))
                assert 1 == (sum(2**i*(a+n-2*b) for i, (a, b) in enumerate(pairs))
                             + 2**steps*(layer[-1]-n))
                assert 2**steps == (sum(2**(steps-i-1)*(2*a-b-n)
                                        for i, (a, b) in enumerate(pairs))
                                    + layer[-1]-n)
    return count


def slice_atom(n, c, r):
    # Inclusion-exclusion for a PARTICULAR assignment with r active bits.
    return sum((-1)**j * comb(n-r, j) * F(falling(c, r+j), falling(n, r+j))
               for j in range(n-r+1))


def matching_atom(a, b, h, r, limit):
    # Same for a particular partial matching of size r on a by b active ports.
    return sum((-1)**j * comb(a-r, j) * comb(b-r, j) * factorial(j)
               * F(1, falling(h, r+j))
               for j in range(min(a, b, limit)-r+1))


def matchings(active, holes, limit):
    if not active or not holes or not limit:
        yield ()
        return
    yield from matchings(active[1:], holes, limit)
    for j in holes:
        for rest in matchings(active[1:], holes - {j}, limit-1):
            yield ((active[0], j),) + rest


def check_atoms(duplicates, c, b):
    # Actual signed atoms. Left side is a slice, right side all ones.
    # Every mismatch pattern has width <=4. Check every pattern individually.
    n, limit = 5, 5
    h = duplicates*c
    total = 0
    events = Counter()
    atoms = negative = 0
    for bits in product(range(2), repeat=n):
        x = bits * duplicates
        active = tuple(i for i, bit in enumerate(x) if bit)
        outer = slice_atom(n, c, sum(bits))
        weights = [outer * matching_atom(len(active), b, h, r, limit)
                   for r in range(min(len(active), b, limit)+1)]
        for edges in matchings(active, frozenset(range(b)), limit):
            w = weights[len(edges)]
            if not w:
                continue
            atoms += 1
            negative += w < 0
            total += w
            # Unmatched active ports descend at slot zero (0-based indexing).
            a = dict(edges)
            v = {j: i for i, j in edges}
            descent_l = {(i, a.get(i, 0)) for i in active}
            descent_r = {(v.get(j, 0), j) for j in range(b)}
            for i, j in descent_l ^ descent_r:
                raw = (int(x[i] and a.get(i, 0) >= j), int(a.get(i, 0) > j),
                       int(v.get(j, 0) >= i), int(v.get(j, 0) > i))
                u, t, s, r = raw
                assert u >= t and s >= r and u-t != s-r
                events[i, j, raw] += w
    assert total == 1 and events and negative
    net = sum(((u-t)-(s-r))*w for (_, _, (u, t, s, r)), w in events.items())
    assert net == h-b
    assert any(events.values()) == (h != b)
    return atoms, negative, len(events), net


def check_mixed():
    # The same bits are read in adjacent links. Formal count 4 exceeds 3.
    # Four copies of the first bit would be incorrect port counting here.
    one = 6
    a = (0, 1, 2)
    b = (3, 4, 5)
    links = (((one,)*5, a+a, F(5), F(5)),
             (a+a, b+(one,), F(5), F(5)),
             (b, (one,)*3, F(4), F(3)))
    variables = [(i,) for i in range(6)]
    for l, (left, right, _, _) in enumerate(links):
        variables.extend((l, i, j) for i in range(len(left)) for j in range(len(right)))

    @cache
    def moment(term):
        needed = set()
        used = [(set(), set()) for _ in links]
        scale = F(1)
        for item in term:
            if len(item) == 1:
                needed.add(item[0])
                continue
            l, i, j = item
            left, right, h, _ = links[l]
            rows, cols = used[l]
            if i in rows or j in cols:
                return F(0)
            needed.update((left[i], right[j]))
            scale /= h - len(rows)
            rows.add(i)
            cols.add(j)
        for layer, c in ((a, F(5, 2)), (b, F(4))):
            r = len(needed.intersection(layer))
            scale *= F(falling(c, r), falling(3, r))
        return scale

    checks = 0
    for m in subtuples(variables, 2):
        term = frozenset(m)
        for l, (left, right, h, k) in enumerate(links):
            required = [e for e in m if len(e) == 3 and e[0] == l]
            for side, ports in enumerate((left, right)):
                opposite = (right, left)[side]
                for i, p in enumerate(ports):
                    x = moment(term | {(p,)})
                    incident = {(l, i, j) if side == 0 else (l, j, i)
                                for j in range(len(opposite))}
                    y = sum(moment(term | {e}) for e in incident)
                    diff = h - (k, h)[side]
                    expected = 0 if incident.intersection(term) else diff*x/(h-len(required))
                    assert x-y == expected
                    checks += 1
    return checks


def check_xor():
    for mask in ((0, None), (None, 1), (1, 1), (0, 1)):
        survives = 0
        for free, pin in product(range(2), repeat=2):
            projected = []
            for x in range(2):
                pair = (x ^ pin, pin) if not free else (pin, x ^ pin)
                if all(b is None or b == z for b, z in zip(mask, pair)):
                    projected.append(x)
            survives += bool(projected)
            if projected and None not in mask:
                assert projected == [mask[0] ^ mask[1]]
        assert survives == (3 if None in mask else 2)
    for n in range(128, 2049):
        q = n//32
        assert 4*n+1 <= 2**n
        assert 2*(1+n*q+(n+2)*(2*q+1)) <= n*n


if __name__ == "__main__":
    print("raw cut assignments", check_telescoping())
    for args in ((2, F(5, 2), 5), (1, F(6), 6), (1, F(41, 8), 5)):
        print("atoms, negative, patterns, discrepancy", check_atoms(*args))
    print("mixed port tests", check_mixed())
    check_xor()
    print("XOR and exponent controls passed")
