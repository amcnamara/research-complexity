"""Finite checks of the physical affine branches. All adjacency and point
sets in the controls are small. The direct oracle enumerates edge assignments.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
from random import Random


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x -= low


def parity(x):
    return x.bit_count() % 2


@cache
def space(row):
    """Nonempty subset of a four-bit star, encoded as a mask of words."""
    points = tuple(bits(row))
    a = points[0]
    diffs = {0}
    for b in points[1:]:
        diffs |= {a ^ b ^ x for x in diffs}
    hull = frozenset(a ^ x for x in diffs)
    # Legal equations use the raw list, without choosing a basis of it.
    equations = {z: parity(z & a) for z in range(16)
                 if all(parity(z & (a ^ b)) == 0 for b in points)}
    return hull, diffs, equations


@cache
def hyperplanes(moves):
    return tuple(s for s in range(1, 16) if
                 all(parity(s & z) or z in moves for z in range(16)))


def mask(values):
    return sum(1 << a for a in values)


def geometry(stars, rows, low, count):
    """Reconstruct both component tests, with labelled paths in the line case."""
    n = len(rows)
    m = 2*n
    ground = m
    nodes = range(m)
    graph = [1 << i for i in range(2*(m+1))]
    options = [[] for _ in nodes]
    excess = []
    exceptional = set()
    touched = 0
    unary = []
    hulls = []
    for v, (star, row) in enumerate(zip(stars, rows)):
        hull, directions, eqs = space(row)
        hulls.append(hull)
        moves = frozenset(eqs if low else directions)
        dim = len(moves).bit_length()-1
        excess.append(max(0, 3-dim))
        unary.extend(dim >= k for k in (1, 2, 3))
        if dim < 3:
            exceptional.add(v)
            touched |= mask(star)
        masks = [mask(star[j] for j in bits(s)) for s in hyperplanes(moves)]
        for i in star:
            options[i].append([s for s in masks if s >> i & 1])
        for z in moves:
            if z.bit_count() not in (1, 2):
                continue
            a = [star[j] for j in bits(z)] + [ground]
            p = eqs[z] if low else 0
            for b in (0, 1):
                i, j = 2*a[0]+b, 2*a[1]+(b ^ p)
                graph[i] |= 1 << j
                graph[j] |= 1 << i

    for k, paths in enumerate(graph):
        for i in range(len(graph)):
            if graph[i] >> k & 1:
                graph[i] |= paths
    reach = [mask(j for j in range(m+1) if (graph[2*i] >> (2*j)) & 3) for i in nodes]
    all_bits = (1 << m)-1
    keep = all_bits
    avoid = [all_bits ^ (1 << i) for i in nodes]
    for _ in nodes:
        after = 0
        next_avoid = avoid.copy()
        for i, ends in enumerate(options):
            if (reach[i] >> m) or all(any(s & keep == s for s in end) for end in ends):
                after |= 1 << i
            if low:
                continue
            for end in ends:
                allowed = 0
                for s in end:
                    part = all_bits
                    for j in bits(s):
                        part &= avoid[j]
                    allowed |= part
                next_avoid[i] &= allowed
        keep, avoid = after, next_avoid

    assert keep == mask(i for i in nodes if reach[i] >> m or not (reach[i] & touched))
    marked = [bool(keep >> i & 1 or reach[i] & ((1 << i)-1)) for i in nodes]
    reps = [i for i in nodes if not marked[i]]
    unary.extend(marked)
    e = sum(excess)
    loss = len(unary) - sum(unary)
    assert loss == e + len(reps) <= 5*e
    assert all((keep >> i & 1) + sum(reach[i] >> j & 1 for j in reps) == 1 for i in nodes)

    if low:
        if any(paths >> (i ^ 1) & 1 for i, paths in enumerate(graph)):
            count['odd'] += 1
            return False, e, loss, unary
        # Choose one bit per free terminal. A path gives the actual
        # incidence bit relative to its terminal. Only exceptions remain.
        info = {}
        for i in bits(touched):
            ends = [j for j in [ground, *reps] if reach[i] >> j & 1]
            assert len(ends) == 1
            j = ends[0]
            sign = graph[2*i] >> (2*j) & 3
            assert sign in (1, 2)
            info[i] = (0 if j == ground else 1 << reps.index(j), sign-1)

        def feasible(use_sign):
            for word in range(1 << len(reps)):
                values = {i: bool(word & b) ^ (p if use_sign else 0)
                          for i, (b, p) in info.items()}
                if all(sum(values[i] << j for j, i in enumerate(stars[v])) in hulls[v]
                       for v in exceptional):
                    return True
            return False
        ans = feasible(True)
        count['sign matters'] += int(ans != feasible(False))
        return ans, e, loss, unary

    # For the dense case sum projected choices, one whole point per site.
    clean = [i for i in bits(keep) if not reach[i] >> m]
    count['mixed'] += int(bool(clean and reps))
    for i in clean:
        assert avoid[i] == (all_bits ^ reach[i])
    charges = {0}
    independent = 0
    for v, star in enumerate(stars):
        checks = [mask(j for j, k in enumerate(star) if reach[i] >> k & 1)
                  for i in clean + reps]
        opts = {mask(j for j, a in enumerate(checks) if parity(x & a)) for x in hulls[v]}
        assert v in exceptional or len(opts) == 1
        independent |= mask(j for j in range(len(checks))
                            if len({z >> j & 1 for z in opts}) > 1)
        charges = {a ^ b for a in charges for b in opts}
    count['joint matters'] += int(0 not in charges and any(z & ~independent == 0 for z in charges))
    return 0 in charges, e, loss, unary


def check_family(edges, words, expected=None):
    n = len(edges)//2
    stars = [tuple(i for i, e in enumerate(edges) if v in e) for v in range(n)]
    assert all(len(star) == 4 for star in stars)
    # All possible assignments are represented by a bitset for each local tuple.
    total = 1 << len(edges)
    witnesses = [[0]*16 for _ in stars]
    for a in range(total):
        for v, star in enumerate(stars):
            x = sum((a >> e & 1) << j for j, e in enumerate(star))
            witnesses[v][x] |= 1 << a
    count = Counter()
    for rows in words:
        count['cases'] += 1
        possible = (1 << total)-1
        for a, row in zip(witnesses, rows):
            if not row:
                possible = 0
                break
            possible &= sum(a[x] for x in space(row)[0])
        exact = bool(possible)
        if expected is not None:
            assert exact == expected
        if not all(rows):
            count['empty'] += 1
            assert not exact
            continue
        count['feasible'] += int(exact)
        dense, p, hp, up = geometry(stars, rows, False, count)
        sparse, q, hq, down = geometry(stars, rows, True, count)
        assert dense == sparse == exact, rows
        dims = [len(space(row)[0]).bit_length()-1 for row in rows]
        assert p == sum(max(0, 3-j) for j in dims)
        assert q == sum(max(0, j-1) for j in dims)
        for cutoff in {0, min(p, q), max(0, min(p, q)-1), p, q}:
            top = 5*cutoff+1
            pos = max(0, top-hp)
            rev = min(top, hq)
            for flags, r in ((up, pos), (down, top-rev)):
                if r:
                    target = len(flags) - top + r
                    assert target == sum(flags)
                    assert all((sum(flags)-b >= target) == (not b) for b in flags)
            actual = (not pos or dense) and (rev == top or sparse)
            if min(p, q) <= cutoff or exact:
                assert actual == exact
    return count


def selection():
    # Two nodes of a sum tree and one binary selector on the total.
    def split(a, b, total):
        pairs = [(i, total-i) for i in range(total+1) if a >= i and b >= total-i]
        assert len(pairs) == 1
        return pairs[0]
    seen = 0
    for limit in (1, 6, 11, 16):
        for p, q, bin_id in product(range(limit+1), range(limit+1), range(10)):
            z = p + q + bin_id
            size = (2*limit+9).bit_length()
            flags = [True]
            for depth in range(size):
                bit = any(active and z >= ((2*i+1) << (size-1-depth))
                          for i, active in enumerate(flags))
                opposite = not bit
                flags = [active and b for active in flags for b in (opposite, bit)]
            assert [i for i, active in enumerate(flags) if active] == [z]
            child, raw = split(p+q, bin_id, z)
            assert (*split(p, q, child), raw) == (p, q, bin_id)
            seen += 1
    print(seen, 'selector triples')


def complete_cases():
    rng = Random(18118)
    zero = 1
    # On K5, star 0 has incident edges 01,02,03,04 in that order.
    def pin(k, bit):
        return mask(x for x in range(16) if (x >> k & 1) == bit)

    line = mask([0, 15])
    even = mask(x for x in range(16) if not parity(x))
    # One line against four individually possible but incompatible values.
    yield (line, pin(0, 0), pin(0, 0), pin(0, 0), pin(0, 1))
    # A clean component with odd sum next to two unresolved components.
    yield (line, pin(1, 0), pin(1, 1), pin(0, 0), pin(0, 0))
    # No odd short walk, yet the signed residual constraint is inconsistent.
    yield (even, zero, zero, zero, 1 << 1)
    # An odd short walk and an empty site.
    yield (line, line, line, line, mask([1, 14]))
    yield (line, line, 0, line, line)
    # All possible dimension profiles, using affine bases as raw lists.
    for profile in product(range(5), repeat=5):
        rows = []
        for j in profile:
            a = rng.randrange(16)
            point = {a}
            while len(point) <= j:
                point.add(rng.choice(sorted(set(range(16)) - space(mask(point))[0])))
            rows.append(mask(point))
        yield tuple(rows)


def closure_cases(edges, positive):
    rng = Random(314159)
    stars = [tuple(i for i, e in enumerate(edges) if v in e) for v in range(5)]
    for _ in range(500):
        if positive:
            row = rng.randrange(1 << len(edges))
            yield tuple((1 << sum(((row >> e) & 1) << j for j, e in enumerate(star))) |
                        rng.randrange(1 << 16) for star in stars)
        else:
            tables = [rng.randrange(4) for _ in edges]
            subword = []
            for v, star in enumerate(stars):
                def passes(x):
                    return (sum((tables[e] >> (x >> j & 1)) & 1 for j, e in enumerate(star))
                            % 2 == int(v == 0))
                allowed = mask(x for x in range(16) if passes(x))
                subword.append(allowed & rng.randrange(1 << 16))
            yield tuple(subword)


def main():
    selection()
    edges = list(combinations(range(5), 2))
    stats = check_family(edges, complete_cases())
    assert all(stats[k] for k in ('sign matters', 'joint matters', 'mixed', 'odd', 'empty'))
    print('K5', dict(stats))
    for positive in (True, False):
        cases = closure_cases(edges, positive)
        print('U' if positive else 'V', dict(check_family(edges, cases, positive)))
    # Four labelled parallel edges. Test all pairs of affine hulls.
    hulls = {1 << i for i in range(16)}
    for _ in range(4):
        hulls |= {mask(space(s | (1 << i))[0]) for s in hulls for i in range(16)}
    assert len(hulls) == 307
    print('parallel', dict(check_family([(0, 1)]*4, product(sorted(hulls), repeat=2))))


if __name__ == '__main__':
    main()
