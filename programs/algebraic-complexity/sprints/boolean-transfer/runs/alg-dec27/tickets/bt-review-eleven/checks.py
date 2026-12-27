"""Structural tests of the grid restriction, mask moments and degree cutoff."""
from itertools import combinations, product
from math import comb
from random import Random


def paths(r, width):
    b = width + 1
    return [[(i, j + t) for t in range(b)] + [(i + t, j + b) for t in range(b + 1)]
            for i in range(0, r - 2*b + 1, 2*b)
            for j in range(0, r - 2*b + 1, 2*b)]


def geometry():
    cases = 0
    for width in range(1, 7):
        for r in range(1, 45):
            ps = paths(r, width)
            assert len(ps) == (r // (2*width + 2))**2
            assert len({v for p in ps for v in p}) == sum(map(len, ps))
            for p in ps:
                assert all(0 <= x < r for v in p for x in v)
                assert all(abs(a-c) + abs(b-d) == 1
                           for (a, b), (c, d) in zip(p, p[1:]))
            for axis in range(2):
                for lo in range(r):
                    sees = [any(lo <= p[end][axis] <= lo + width for p in ps)
                            for end in (0, -1)]
                    assert not all(sees)
            cases += 1
    return cases


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            j = row.bit_length()
            if j not in basis:
                basis[j] = row
                break
            row ^= basis[j]
    return len(basis)


def one_path(q, width):
    """Enumerate every labeling of path edges with off-path edges forced to 0."""
    r = 2*(width+1)
    p, = paths(r, width)
    steps = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    neighbors = {v: [(v[0]+i, v[1]+j) for i, j in steps
                     if 0 <= v[0]+i < r and 0 <= v[1]+j < r]
                 for v in product(range(r), repeat=2)}
    edges = {frozenset(e): j for j, e in enumerate(zip(p, p[1:]))}
    incident = {v: [edges.get(frozenset([v, w]), -1) for w in ws]
                for v, ws in neighbors.items()}
    # Each canonical incident tuple includes ALL incident edges.
    assert all(max(incident[v]) == -1 for v in neighbors if v not in p)
    count = 0
    for mask in range(1 << q):
        enabled = {v: {tuple(a if e >= 0 else 0 for e in incident[v])
                       for a in range(q) if mask >> a & 1}
                   for v in p[1:-1]}
        rows = [0]*q
        for selected in product(range(q), repeat=len(edges)):
            labeling = selected + (0,)
            if all(tuple(labeling[e] for e in incident[v]) in table
                   for v, table in enabled.items()):
                rows[selected[0]] ^= 1 << selected[-1]
            count += 1
        assert rows == [mask & (1 << a) for a in range(q)]
        assert rank(rows) == mask.bit_count()
    return count


def bits(x):
    while x:
        b = x & -x
        yield b
        x ^= b


def subsets(x, t):
    for i in range(min(x.bit_count(), t)+1):
        for parts in combinations(bits(x), i):
            yield sum(parts)


def toggle(s, x):
    s.symmetric_difference_update((x,))


def refine(mask, b, t):
    buckets = [0]*b
    for j, bit in enumerate(bits(mask)):
        buckets[j % b] |= bit
    # Combine equal evaluations before computing parity. Empty buckets
    # may be omitted because the low moments depend on occupied names only.
    active = [v for v in buckets if v]
    evaluations = set()
    for j in range(min(t, len(active))+1):
        repetitions = sum(comb(len(active)-j, i) for i in range(t-j+1))
        if repetitions % 2:
            for chosen in combinations(active, j):
                toggle(evaluations, sum(chosen))
    return evaluations


def moment(family, support):
    return sum(mask & support == support for mask in family) % 2


def hierarchy(q, k):
    depth = k.bit_length()-1
    a = 2
    while a**depth < q:
        a += 1
    full = (1 << q)-1
    last = {full}
    levels = [last]
    for i in range(depth):
        t = 1 << i
        new = set()
        for mask in last:
            reps = refine(mask, a*t, t)
            assert all(v & mask == v and a*v.bit_count() <= mask.bit_count()+a*t
                       for v in reps)
            assert len(reps) <= (3*a)**t
            for s in subsets(mask, t):
                assert moment(reps, s)
            new ^= reps
        levels.append(last ^ new)
        last = new
    assert all(v.bit_count() <= k for v in last)
    assert all(moment(last, u) for u in [0, *bits(full)])
    return levels

def joint_samples(levels, m, budget):
    weights = [0] + [1 << i for i in range(len(levels)-1)]
    retained = set()
    for profile in product(range(len(levels)), repeat=m):
        if sum(weights[i] for i in profile) <= budget:
            for masks in product(*(levels[i] for i in profile)):
                toggle(retained, masks)
    return retained


def joint_moment(samples, degrees):
    return sum(all(x & y == y for x, y in zip(s, degrees)) for s in samples) % 2


def diagonal(q, masks):
    # One bit for each position on the diagonal of the Cartesian product.
    word = 1
    for mask in masks:
        word = sum(mask << (q * (i.bit_length()-1)) for i in bits(word))
    return word


def off_promise():
    q, k, m, budget = 21, 4, 3, 5
    levels = hierarchy(q, k)
    samples = joint_samples(levels, m, budget)
    assert any(max(v.bit_count() for v in s) > k for s in samples)
    total = 0
    for s in samples:
        total ^= diagonal(q, s)
    assert total == (1 << (q**m))-1
    # At degree <= 5 every monomial vanishing by overflowing a mask
    # consists of five distinct bits from one path. Check every such term.
    errors = 0
    for i in range(m):
        marg = set()
        for s in samples:
            toggle(marg, s[i])
        for chosen in combinations(range(q), 5):
            assert not moment(marg, sum(1 << j for j in chosen))
            errors += 1
    # A cross-path correction beyond the budget need not vanish.
    first_five = sum(1 << j for j in range(0, 21, 5))
    first_three = first_five & ((1 << 11)-1)
    assert joint_moment(samples, (first_five, first_three, first_three)) == 1
    return len(samples), errors


def run():
    print('grid geometries', geometry())
    print('path assignments', sum(one_path(q, w) for q, w in [(2, 1), (3, 1), (4, 1),
                                                              (2, 2), (3, 2), (2, 3)]))
    checked = 0
    for q in range(3, 18):
        for k in range(2, q):
            hierarchy(q, k)
            checked += 1
    print('mask hierarchies', checked)
    print('samples and overfull supports', *off_promise())
    # Cross-group tests of retained profiles on mixed monomials.
    rng = Random(7231)
    q, k = 29, 8
    levels = hierarchy(q, k)
    direct = set()
    for delta in levels:
        direct ^= delta
    weights = [0, 1, 2, 4]
    cases = 0
    for _ in range(150):
        supports = [sum(1 << j for j in rng.sample(range(q), rng.randrange(6)))
                    for _ in range(4)]
        degree = sum(s.bit_count() for s in supports)
        target = all(moment(direct, s) for s in supports)
        value = 0
        for profile in product(range(4), repeat=4):
            if sum(weights[i] for i in profile) <= degree:
                value ^= all(moment(levels[i], s) for i, s in zip(profile, supports))
        assert value == target
        cases += 1
    print('mixed tests', cases)


if __name__ == '__main__':
    run()
