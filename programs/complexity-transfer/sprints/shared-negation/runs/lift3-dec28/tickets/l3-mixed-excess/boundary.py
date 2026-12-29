"""Finite checks of the two interfaces by direct boundary enumeration."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random

rng = Random(283129)
count = Counter()


def parity(n):
    return n.bit_count() % 2


def ones(x):
    return tuple(i for i in range(x.bit_length()) if x >> i & 1)


def xor_sum(sets):
    total = {0}
    for s in sets:
        total = {a ^ b for a in total for b in s}
    return total


def span(gens):
    return frozenset(xor_sum((0, g) for g in gens))


@lru_cache(None)
def flats(n):
    masks = range(1 << n)
    spaces = {span(t) for r in range(n+1) for t in combinations(masks, r)}
    return sorted({tuple(sorted(x ^ y for x in s)) for s in spaces for y in masks})


def lift(x, site):
    return sum(1 << site[i] for i in ones(x))


def relations(sites, boundary, rows, dual):
    total = max(max(s) for s in sites)+1
    ground = total
    vertices = range(total+1)
    adj = [[] for _ in vertices]
    special = set(boundary)
    options = []
    loss = 0
    for site, row in zip(sites, rows):
        points = [lift(x, site) for x in row]
        if dual:
            legal = []
            for y in range(1 << len(site)):
                z = lift(y, site)
                charges = {parity(z & x) for x in points}
                if len(charges) == 1:
                    legal.append((z, next(iter(charges))))
        else:
            legal = [(x ^ points[0], 0) for x in points]
        extra = max(0, len(site) - len(legal).bit_length())
        loss += extra
        if extra:
            special.update(site)
        for z, val in legal:
            if 1 <= z.bit_count() <= 2:
                i, j = ones(z) if z.bit_count() == 2 else (ones(z)[0], ground)
                adj[i].append((j, val))
                adj[j].append((i, val))
        if dual:
            options.append([z + (p << total) for z, p in legal] if extra else [0])
        else:
            options.append(points if extra else points[:1])

    # Use paths and one representative per component. Inspect all
    # components for odd closed walks, including internal ones.
    rep, label = {}, {}
    t = 0
    for root in [ground] + list(range(total)):
        if root in rep:
            continue
        stack = [root]
        label[root], rep[root] = 0, root
        hit = False
        while stack:
            i = stack.pop()
            hit |= i in special
            for j, p in adj[i]:
                if j in rep:
                    if label[j] != label[i] ^ p:
                        assert dual
                        count["odd"] += 1
                        return set()
                else:
                    stack.append(j)
                    label[j], rep[j] = label[i] ^ p, root
        t += int(hit and root != ground)
    count["low cost"] += loss+t <= 2

    def reduce(x):
        flags, phase = 0, x >> total
        for i in ones(x & ((1 << total)-1)):
            if rep[i] != ground:
                flags ^= 1 << rep[i]
            phase ^= label[i]
        return flags, phase

    # Primal clean components are tested directly here by the
    # residual parity entries for the roots missing all marked nodes.
    choices = {reduce(x) for x in xor_sum(options)}
    masks = range(1 << len(boundary))
    if not dual:
        return {y for y in masks if reduce(lift(y, boundary)) in choices}
    tests = set()
    for lam in masks:
        b, val = reduce(lift(lam, boundary))
        for flags, p in choices:
            if b == flags:
                tests.add((lam, p ^ val))
    assert all((x ^ y, a ^ b) in tests for x, a in tests for y, b in tests)
    return {y for y in masks if all(parity(x & y) == a for x, a in tests)}


def run(sites, boundary, rows):
    points = [{lift(x, site) for x in row} for site, row in zip(sites, rows)]
    original = xor_sum(points)
    direct = {y for y in range(1 << len(boundary)) if lift(y, boundary) in original}
    plus = relations(sites, boundary, rows, False)
    minus = relations(sites, boundary, rows, True)
    assert direct == plus == minus, (sites, rows, direct, plus, minus)
    count["pieces"] += 1
    count["empty boundary relation"] += not direct
    count["proper nonempty"] += 0 < len(direct) < 1 << len(boundary)
    return direct


def main():
    for n in range(1, 5):
        for row in flats(n):
            run([tuple(range(n))], tuple(range(n)), [row])
    for sites, boundary in [
            ([(0, 1, 2), (0, 1, 3)], (2, 3)),
            ([(0, 1, 2), (0, 3, 4)], (1, 2, 3, 4))]:
        for rows in product(flats(3), repeat=2):
            run(sites, boundary, rows)
    for _ in range(2400):
        sites = [(0, 2, 3, 4), (0, 1, 5), (1, 2, 6)]
        rows = [rng.choice(flats(len(s))) for s in sites]
        run(sites, (3, 4, 5, 6), rows)
    # All one-dimensional lines against all affine hyperplanes.
    # A common tuple must exist, not just separate witnesses per bit.
    lines = [a for a in flats(4) if len(a) == 2]
    planes = [a for a in flats(4) if len(a) == 8]
    all_bits = (0, 1, 2, 3)
    for line, plane in product(lines, planes):
        low = relations([all_bits], all_bits, [line], True)
        high = relations([all_bits], all_bits, [plane], False)
        assert low & high == set(line) & set(plane)
        count["joins"] += 1
        count["unary misses"] += not (low & high) and all(
            {x >> i & 1 for x in low} & {x >> i & 1 for x in high}
            for i in all_bits)
    print(dict(count))


if __name__ == "__main__":
    main()
