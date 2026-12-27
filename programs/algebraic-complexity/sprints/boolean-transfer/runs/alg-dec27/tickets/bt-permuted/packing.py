"""Path placement checks and direct controls for the failure in (17)."""
from itertools import product
from math import comb
from random import Random

from rows import odd, points, positions


def neighbors(v, h, w):
    i, j = divmod(v, w)
    return {r*w+c for r, c in ((i-1, j), (i+1, j), (i, j-1), (i, j+1))
            if 0 <= r < h and 0 <= c < w}


def layouts(h, w):
    def extend(seq):
        if len(seq) >= 3 and seq[0] < seq[-1]:
            yield seq
        for v in sorted(neighbors(seq[-1], h, w).difference(seq)):
            yield from extend(seq+(v,))

    paths = sorted(p for v in range(h*w) for p in extend((v,)))

    def pack(current, first, free):
        yield current
        for i in range(first, len(paths)):
            if free.issuperset(paths[i]):
                yield from pack(current+(paths[i],), i+1, free.difference(paths[i]))

    return pack((), 0, set(range(h*w)))


def signature(layout):
    return {v: frozenset((x, y)) for path in layout
            for x, v, y in zip(path, path[1:], path[2:])}


def place(layout, w):
    band = {v: v//w for path in layout for v in path}
    for p in layout:
        for v, u in ((p[0], p[1]), (p[-1], p[-2])):
            if v//w < u//w:
                band[v] += 1
    cuts = []
    for p in layout:
        for x, y in zip(p, p[1:]):
            if band[x] != band[y]:
                cuts.append(tuple(sorted((x, y))))
    return band, sorted(cuts)


def group(cuts, inside, k, a, d):
    """Map each marked vertex to its group. The first vertex is distinguished."""
    marked = {}
    if cuts:
        marked[cuts[0][0]] = [cuts[0]]
        tail = cuts[1:]
        while tail:
            x, y = tail[0]
            w = y-x
            take = [e for e in tail[:k-1] if e[0]//w == x//w]
            marked[x] = take
            tail = tail[len(take):]
    minimum = (a-1)*d//(k-1)+1
    for v in sorted(inside):
        if len(marked) >= minimum:
            break
        marked.setdefault(v, [])
    return marked


def geometry(layout, h, w, k, a):
    inside = signature(layout)
    band, cuts = place(layout, w)
    assert all(band[v]-v//w in (0, 1) for v in band)
    assert len({x for x, _ in cuts}) == len(cuts)
    assert all(y-x == w and x in inside and band[y] == band[x]+1 == y//w
               for x, y in cuts)
    d = h*w
    if len(inside)*(k-1) <= (a-1)*d:
        return 0, 0
    marked = group(cuts, inside, k, a, d)
    assert set(marked) <= set(inside)
    assert len(next(iter(marked.values()))) <= 1
    for v, block in marked.items():
        assert len(block) < k
        assert all(band[x] == v//w == band[v] == band[y]-1 for x, y in block)
    assert sorted(e for block in marked.values() for e in block) == cuts
    s = sum(bool(g) for g in marked.values())
    assert s*(k-1) <= len(inside)+(h+1)*(k-1)
    assert (a-1)*d < len(marked)*(k-1) <= a*d+(h+2)*(k-1)
    return 1, max(map(len, marked.values()))


def controls():
    checked = corrections = pairs = proper = 0
    largest = 0
    for h, w in [(3, 2), (3, 3)]:
        cases = list(layouts(h, w))
        print("layouts including empty:", h, w, len(cases))
        sigs = [signature(x) for x in cases]
        for i, j in product(range(len(cases)), repeat=2):
            if i == j:
                continue
            u, v = sigs[i], sigs[j]
            if all(v.get(x) == u[x] for x in u):
                # Extra internal vertex uses (14) after restriction.
                assert set(v)-set(u)
                proper += 1
            pairs += 1
        for layout, k, a in product(cases, range(2, 5), range(1, 4)):
            n, size = geometry(layout, h, w, k, a)
            checked += 1
            corrections += n
            largest = max(largest, size)
    for q in (4, 6, 9):
        for l in range(1, q+1):
            assert not odd((s ^ (s >> 1)) & 1 for s in points(q, l))
    rng = Random(122727)
    for r in range(4, 21):
        for _ in range(20):
            free = set(range(r*r))
            paths = []
            while free:
                start = rng.choice(sorted(free))
                free.remove(start)
                p = [start]
                while ns := sorted(neighbors(p[-1], r, r) & free):
                    p.append(rng.choice(ns))
                    free.remove(p[-1])
                    if len(p) >= 3 and not rng.randrange(6):
                        break
                if len(p) >= 3:
                    paths.append(p)
            for k in range(2, r+1):
                n, size = geometry(paths, r, r, k, rng.randint(1, min(4, k)))
                checked += 1
                corrections += n
                largest = max(largest, size)
    assert proper and largest >= 4
    print("distinct ordered layouts, extra-vertex cases:", pairs, proper)
    print("packings, correction cases, largest group:", checked, corrections, largest)


def failure(r, a, extra):
    rows = r if r % 2 else r-1
    path = [i*r+(j if i % 2 == 0 else r-1-j) for i in range(rows) for j in range(r)]
    d = r*r
    inside = signature([path])
    assert min(path[-1]//r, path[-1] % r) >= r-2
    budget = (a-1)*d+extra
    sets = [{0} for _ in range(d)]
    for v in inside:
        color = (v//r+v % r) % 2
        take = min(budget, a)
        sets[v].update(range(1+color*a, 1+color*a+take))
        budget -= take
    assert budget == 0 and sum(map(len, sets)) == a*d+extra
    assert all(sets[v] & sets[w] == {0} for v, w in zip(path, path[1:]))
    assert all(max(s) <= 2*a for s in sets)
    # Only default edge values can agree. Compute the actual position
    # selectors, including the default bit and the unary gate, then sum
    # mixed differences by total degree. No use of the binomial answer.
    poly = [1]
    for v, s in enumerate(sets):
        b = len(s)
        options = [(x, x) for x in s]
        f = [0]
        for j in range(1, b+2):
            vec = [list(positions(options, j, u)) for u in range(j)]
            f.append(odd(len(y) % 2 and ((0, 0) in y or v not in inside)
                         for y in vec))
        diffs = [0]+[x ^ y for x, y in zip(f, f[1:])]
        assert diffs[1:] == [comb(b, j) % 2 for j in range(1, b+2)]
        coeff = [0]*(len(poly)+b)
        for i, bit in enumerate(poly):
            if bit:
                for j in range(1, b+1):
                    coeff[i+j] ^= diffs[j]
        poly = coeff
    assert odd(poly) == 1
    assert odd(poly[:a*d+1]) == 1-extra


if __name__ == "__main__":
    controls()
    cases = [(r, a, extra) for r in range(5, 17) for a in range(1, 6)
             if a*(r+2) < r*r for extra in (0, 1)]
    for case in cases:
        failure(*case)
    print("snake cases at the threshold and one entry above:", len(cases))
