"""Finite controls for the structural bounds. Run with assertions enabled."""
from itertools import combinations, product
from math import comb
from random import Random


def span(rows):
    space = {0}
    for row in rows:
        space |= {x ^ row for x in space}
    return frozenset(space)


def subspaces(n, rank):
    current = {frozenset({0})}
    for _ in range(rank):
        yield from current
        current = {s | frozenset(a ^ x for a in s)
                   for s in current for x in range(1 << n) if x not in s}
    yield from current


def geometry(b, slots, r, space):
    word = (1 << b) - 1
    masks = [word << (b * i) for i in range(slots)]
    rank = len(space).bit_length() - 1

    def loss(rows, mask):
        return sum(x & ~mask == 0 for x in rows).bit_length() - 1

    def price(sel):
        mask = sum(masks[i] for i in range(slots) if sel >> i & 1)
        return loss(space, mask) - r * sel.bit_count(), sel.bit_count(), mask

    _, size, fixed = max(price(sel) for sel in range(1 << slots))
    residual = {x & ~fixed for x in space}
    v = len(residual).bit_length() - 1
    assert v + size * r <= rank
    rest = [i for i in range(slots) if not fixed & masks[i]]
    for n in range(1, len(rest) + 1):
        for subset in combinations(rest, n):
            assert loss(residual, sum(masks[i] for i in subset)) < r * n
    pairs = list(combinations(range(slots), 2))

    def hits(rows, i, j):
        return any(((x << (b*i)) | (x << (b*j))) in rows for x in range(1, 1 << b))

    assert sum(hits(residual, i, j) for i, j in combinations(rest, 2)) <= comb(v+1, 2)
    hit = {p for p in pairs if hits(space, *p)}
    internal = {p for p in pairs if all(masks[i] & fixed for i in p)}
    if r == 1:
        assert all((i in rest) == (j in rest) for i, j in hit)
        assert len(hit | internal) <= comb(rank+1, 2)
    return hit, internal


def pruning():
    total = 0
    for rows in subspaces(6, 3):
        geometry(2, 3, 1, rows)
        total += 1
    rng = Random(31)
    # Three 5-bit words with zero forbidden. Even the crude bound with
    # singles losing one bit and differences three gives (6+24)/32 < 1.
    good = []
    pair = {}
    for i, j in combinations(range(3), 2):
        pair[i, j] = []
    for x in range(1 << 15):
        z = tuple((x >> (5*i)) & 31 for i in range(3))
        if 0 not in z:
            if len(set(z)) == 3:
                good.append(x)
            elif len(set(z)) == 2:
                for i, j in pair:
                    if z[i] == z[j]:
                        pair[i, j].append(x)
    cases = 0
    for j in range(60):
        rows = [rng.randrange(1 << 15) for _ in range(j % 9)]
        if j % 3 == 0:
            rows.extend((33, 66, 132, 264, 528))  # first two words equal on zero replies
        _, internal = geometry(5, 3, 2, span(rows))

        def transcript(x):
            return sum(((x & a).bit_count() & 1) << i for i, a in enumerate(rows))

        yes = {transcript(x) for x in good}
        for p in pair:
            if p not in internal:
                assert all(transcript(x) in yes for x in pair[p])
                cases += len(pair[p])
    print("rank spaces, singleton completion checks", total, cases)


def adaptive():
    rng = Random(17)
    b, n = 3, 9
    pairs = list(combinations(range(3), 2))
    universe = list(range(1 << n))
    planted = {p: set() for p in pairs}
    isolated = {p: set() for p in pairs}
    distinct = set()
    for x in universe:
        z = [(x >> (b*i)) & 7 for i in range(3)]
        if len(set(z)) == 3:
            distinct.add(x)
        for i, j in pairs:
            if z[i] == z[j]:
                planted[i, j].add(x)
                if len(set(z)) == 2:
                    isolated[i, j].add(x)

    def leaves(points, rows, depth, first):
        if len(rows) == depth or (first and len(rows) == 1 and points[0] & 1 != points[0] >> b & 1):
            yield set(points), rows
            return
        if first:
            row = 9 << len(rows)
        elif rng.randrange(2):
            i, j = rng.choice(pairs)
            row = rng.randrange(1, 8) * ((1 << (3*i)) + (1 << (3*j)))
        else:
            row = rng.randrange(1, 512)
        for ans in (0, 1):
            side = [x for x in points if (x & row).bit_count() % 2 == ans]
            if side:
                yield from leaves(side, rows + [row], depth, first)

    count = changed = 0
    for index in range(101):
        d = 3 + index % 5
        mass = dict.fromkeys(pairs, 0)
        ordinary = dict.fromkeys(pairs, 0)
        events = dict.fromkeys(pairs, 0)
        selected = 0
        for cell, rows in leaves(universe, [], d, index == 0):
            count += 1
            hits, internal = geometry(b, 3, 1, span(rows))
            if (0, 1) in internal:
                selected += len(cell)
            for p in pairs:
                mu, nu = len(cell), 8 * len(cell & planted[p])
                changed += mu != nu
                if p not in hits:
                    assert mu == nu
                if p in hits | internal:
                    mass[p] += nu
                    ordinary[p] += mu
                if not cell & distinct and cell & isolated[p]:
                    assert p in internal
                    events[p] += 8 * len(cell & isolated[p])
        assert mass == ordinary and sum(mass.values()) <= 512 * comb(d+1, 2)
        assert all(events[p] <= mass[p] for p in pairs)
        if index == 0:
            assert selected == 256 and events[0, 1] == 448
            print("internal mass alone vs planted deviation, units 1/512", selected, events[0, 1])
    assert changed > 0
    print("adaptive cells, cell-pair masses changed", count, changed)


def partitions(mask):
    if mask == 0:
        yield ()
        return
    sub = mask
    while sub:
        if sub & (mask & -mask):
            for rest in partitions(mask ^ sub):
                yield (sub,) + rest
        sub = (sub - 1) & mask


def components():
    # The coarsest local message distinguishes unequal functions of
    # the complement. Compute the exact number of yes images it needs.
    yes = [x for x in range(512) if len({x & 7, x >> 3 & 7, x >> 6}) == 3]
    sig = {}
    for mask in range(1, 512):
        table = {}
        for x in yes:
            key = x & mask
            table[key] = table.get(key, 0) | (1 << (x & ~mask))
        sig[mask] = [table[x & mask] for x in yes]
    count = 0
    for blocks in partitions(511):
        num = len(set(zip(*(sig[mask] for mask in blocks))))
        assert len(blocks) <= 1 + (num-1).bit_length()
        count += 1
    print("component partitions of 9 inputs", count)


def flags(values, k, t):
    group = [v // k for v in range(len(values))]
    runs = sorted(zip(values, group))
    own = {i for (a, i), (b, j) in zip(runs, runs[1:]) if (a, i) == (b, j)}
    light, heavy = set(), {}
    for j, (x, a) in enumerate(runs):
        for y, c in runs[j+1:j+t]:
            if x == y and a != c:
                light.add((a, c))
        if j == 0 or x != runs[j-1][0]:
            big = j+t < len(runs) and runs[j+t][0] == x
        if big:
            heavy.setdefault(a, set()).add(x)
    cols = set(heavy)
    cross = light | {(i, j) for i in cols for j in cols if i < j and heavy[i] & heavy[j]}
    return own, cross


def grouped():
    count = 0
    for xs in product(range(3), repeat=8):
        pairs = {(i//2, j//2) for i, j in combinations(range(8), 2) if xs[i] == xs[j]}
        ref = ({i for i, j in pairs if i == j}, {(i, j) for i, j in pairs if i < j})
        for t in (1, 2, 3, 8):
            assert flags(xs, 2, t) == ref
            count += 1
    for bits in product(range(2), repeat=8):
        a, b, c, d, e, f, h, i = bits
        p, q, r = (a+d)*(e+i), (c+d)*e, a*(f-i)
        s, u, v, z = d*(h-e), (a+b)*i, (c-a)*(e+f), (b-d)*(h+i)
        result = [p+s-u+z, r+u, q+s, p-q+r+v]
        assert result == [a*e+b*h, a*f+b*i, c*e+d*h, c*f+d*i]
        labels = [j % 2 if bit else j+2
                  for j, bit in enumerate([a, b, c, d, e, h, f, i])]
        own, cross = flags(labels, 2, 1)
        assert not own
        assert [(row, col+2) in cross for row in range(2) for col in range(2)] == list(map(bool, result))
    print("group comparisons, two by two products", count, 2**8)


def projection():
    count = 0
    for mask in range(1, 1 << 16):
        yes = {z for z in range(16) if mask >> z & 1}
        keep, fixed = yes, 0
        while len(keep) > 1:
            v = min(keep) ^ max(keep)
            bit = v & -v
            fixed |= bit
            side = {z for z in keep if z & bit}
            keep = min((side, keep-side), key=len)
        y, = keep
        assert (1 << fixed.bit_count()) <= len(yes)
        for f in range(16):
            if not f & fixed:
                assert ((f ^ y) in yes) == (f == 0)
                count += 1
    print("projection patterns for all 65535 nonempty table sets", count)


def parameters():
    count = caps = 0
    for w in range(64, 257):
        m, b = 1 << w, 2*w
        balls = (w**4+1)*sum(comb(b, j) for j in range(5))
        assert balls + m < m*m
        limit = m // w**5
        for d in {b, 3*w, limit, 2*b-1, 2*b} | {1 << a for a in range(w) if b <= 1 << a <= limit}:
            r = ((m // d).bit_length()-1)//2
            size = 2*d*w**4
            assert r >= 1 and size*w <= 2*m and d*w**4 < m
            loss = d*(size+d)*(1 << r) + comb(d+1, 2)*(1 << (2*r))
            assert 2*m*size + 2*loss < m*m
            if d >= 1024*w:
                a, t = d//16, (w-1).bit_length()
                reads = a + sum(4*a//(1 << j) for j in range(1, t))
                reads += (b-t)*(4*a//(1 << t))
                assert reads <= 13*a <= d
                assert 2*(1 << t) <= a
                assert 16*sum(1 << j for j in range(1, t+1)) <= a
                caps += 1
            count += 1
    print("parameter cases, prefix caps", count, caps)


if __name__ == "__main__":
    pruning()
    adaptive()
    components()
    grouped()
    projection()
    parameters()
