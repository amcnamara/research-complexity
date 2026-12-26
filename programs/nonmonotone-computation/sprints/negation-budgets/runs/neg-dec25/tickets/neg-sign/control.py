"""Finite controls for shared negation, proof exchange and the swap minor.

Run python3 -B control.py with assertions enabled. No packages required.
"""
from collections import defaultdict
from functools import cache, reduce
from itertools import combinations, product
from math import comb
from operator import and_, or_


def host(n, edges):
    """Permission bits are arcs, including one loop at each of m labels."""
    m = n + 2 * len(edges)
    arcs = [(i, i) for i in range(m)]
    cycles = []
    for k, (i, j) in enumerate(edges):
        u = n + 2 * k
        path = (i, u, j, u + 1)
        loops = sum(1 << v for v in path)
        swaps = 15 << len(arcs)
        cycles.append(loops | swaps)
        arcs.extend(zip(path, path[1:] + path[:1]))
    groups = tuple([[i for i, e in enumerate(arcs) if e[side] == v]
                    for v in range(m)] for side in (0, 1))
    return arcs, cycles, groups


def encode(n, groups, threshold):
    rows, cols = groups
    m, N = len(rows), sum(map(len, rows))
    gates = []

    def gate(op, *args):
        gates.append((op, args))
        return N + len(gates) - 1

    def fold(op, items):
        return reduce(lambda i, j: gate(op, i, j), items)

    def collision(parts):
        return fold('|', (gate('&', i, j) for part in parts
                          for i, j in combinations(part, 2)))

    @cache
    def at_least(i, j):
        if j == 0:
            return gate('1')
        if i < j:
            return gate('0')
        return gate('|', at_least(i - 1, j),
                    gate('&', i - 1, at_least(i - 1, j - 1)))

    g = collision(cols)
    b = gate('!', g)
    r = [fold('|', part) for part in rows]
    core, aux = fold('&', r[:n]), fold('&', r[n:])
    consumers = [gate('|', b, p) for p in rows[0][:2]]
    u, v = gate('&', core, consumers[0]), gate('&', aux, consumers[1])
    if threshold:
        high = at_least(N, m + 1)
        gate('&', gate('|', u, high), gate('|', v, high))
    else:
        extra = gate('&', gate('&', core, aux), collision(rows))
        gate('|', extra, gate('&', u, v))
    return gates, b, consumers


def tables(N, gates, consumers, fixed=(None, None)):
    """One truth table per named wire. Override the NOT edge at either use."""
    limit = (1 << (1 << N)) - 1
    vals = [limit // ((1 << (1 << i)) + 1) << (1 << i) for i in range(N)]
    sizes = [0] * N
    leaves = [1] * N
    uses = dict(zip(consumers, fixed))
    for op, args in gates:
        bits = [vals[j] for j in args]
        if (p := uses.get(len(vals))) is not None:
            bits[0] = limit * p
        if op == '!':
            value = limit ^ bits[0]
        elif op in '01':
            value = limit * int(op)
        else:
            value = (and_ if op == '&' else or_)(*bits)
        vals.append(value)
        sizes.append(int(bool(args)) + sum(sizes[j] for j in args))
        leaves.append(sum(leaves[j] for j in args) if args else 1)
    return vals, sizes[-1], leaves[-1]


def proof_cuts(x, n, arcs, gates, vals):
    """Select one true signed proof. Visit occurrences, not just labels."""
    N = len(arcs)
    core = (1 << n) - 1

    @cache
    def pieces(i):
        if i < N:
            return ()
        op, args = gates[i - N]
        if len(args) == 2 and (bit(i) == (op == '|')):
            return (next(j for j in args if bit(j) == bit(i)),)
        return args

    def bit(i):
        return (vals[i] >> x) & 1

    @cache
    def touched(i):
        if i < N:
            row = 1 << arcs[i][0]
            return row, row if bit(i) else 0, 0 if bit(i) else row
        sub = [touched(j) for j in pieces(i)]
        return tuple(reduce(or_, (v[k] for v in sub), 0) for k in (0, 1, 2))

    def walk(i, outside):
        inside, positive, _ = touched(i)
        if n <= 3 * (positive & core).bit_count() <= 2 * n:
            shared = (outside & inside) | touched(len(vals) - 1)[2]
            keep = sum(1 << j for j, (r, _) in enumerate(arcs) if shared >> r & 1)
            yield (i, bit(i), shared, x & keep), inside & ~shared
        children = pieces(i)
        for k, j in enumerate(children):
            other = touched(children[1-k])[0] if len(children) == 2 else 0
            yield from walk(j, outside | other)

    return set(walk(len(vals) - 1, 0))


def check(n, edges):
    arcs, cycles, groups = host(n, edges)
    rows, cols = groups
    m, N = len(rows), len(arcs)
    pairs = sum(comb(len(c), 2) for c in cols)
    # Independent enumeration by row and column degrees.
    masks = [sum(1 << j for j in part) for part in rows + cols]
    perm, full, high, covered = set(), 0, 0, 0
    for x in range(1 << N):
        if all(x & mask for mask in masks[:m]):
            covered |= 1 << x
            if all(x & mask for mask in masks[m:]):
                full |= 1 << x
                if x.bit_count() == m:
                    perm.add(x)
        if x.bit_count() > m:
            high |= 1 << x
    pm = sum(1 << x for x in perm)
    for large in (False, True):
        gates, b, uses = encode(n, groups, large)
        assert [i for i, (_, args) in enumerate(gates, N) if b in args] == uses
        assert sum(op == '!' for op, _ in gates) == 1
        count = sum(bool(args) for _, args in gates)
        vals, unfolded, leaves = tables(N, gates, uses)
        relief = high if large else high & covered
        assert vals[-1] == relief | pm == relief | full
        assert tables(N, gates, uses, (0, 0))[0][-1] == relief
        assert tables(N, gates, uses, (1, 1))[0][-1] == relief | covered
        for f in ((0, None), (1, None), (None, 0), (None, 1)):
            assert tables(N, gates, uses, f)[0][-1] != vals[-1]
        if large:
            assert count <= N + 2*pairs + 5 + 2*N*(m+1)
            assert leaves >= 2 * comb(N, m+1)
        else:
            assert count == N + 4*pairs + 5
        records = defaultdict(dict)
        for x in perm:
            occurrences = proof_cuts(x, n, arcs, gates, vals)
            assert occurrences
            for rec, part in occurrences:
                records[rec][x] = part
        for words in records.values():
            assert len(set(words.values())) == 1
            inside = next(iter(words.values()))
            keep = sum(1 << i for i, (r, _) in enumerate(arcs) if inside >> r & 1)
            for x, y in product(words, repeat=2):
                assert (x & keep | y & ~keep) in perm
        print(f'N={N} high={large} gates={count} unfolded={unfolded} '
              f'permutations={len(perm)} records={len(records)}')

    # All arc cuts and all crossing switches of this fixed matching.
    if n == 4:
        comparisons = 0
        for left in range(1 << N):
            free = [c for (i, j), c in zip(edges, cycles)
                    if ((left >> i) ^ (left >> j)) & 1]
            words = [(1 << m) - 1]
            for c in free:
                words += [x ^ c for x in words]
            assert set(words) <= perm
            for x, y in product(words, repeat=2):
                if x != y and (x & left).bit_count() <= (y & left).bit_count():
                    hybrid = x & left | y & ~left
                    assert hybrid.bit_count() <= m and hybrid not in perm
                    comparisons += 1
        print(f'cuts={1 << N} forced_zeros={comparisons}')


def law(n, edges):
    """Average the rank-one coverage factor exactly for a nontrivial core."""
    profiles = []
    for marks in product((0, 1), repeat=len(edges)):
        degree = [0] * n
        for mark, (i, j) in zip(marks, edges):
            degree[i] += mark
            degree[j] += mark
        profiles.append([ij for mark, ij in zip(marks, edges)
                         if mark and all(degree[i] == 1 for i in ij)])
    worst = 0
    for cut in range(1 << n):
        if n <= 3 * cut.bit_count() <= 2 * n:
            def crosses(i, j):
                return ((cut >> i) ^ (cut >> j)) & 1
            counts = [sum(crosses(*e) for e in matching) for matching in profiles]
            # Multiply by 2^(n/2) before summing.
            worst = max(worst, sum(1 << (n//2 - k) for k in counts))
    denominator = len(profiles) << (n//2)
    assert 0 < worst < denominator
    print(f'markings={len(profiles)} largest mean discount={worst}/{denominator}')


def clash():
    """A single complemented test can prevent both incompatible exchanges."""
    loops = (1, 0) * 4
    swaps = (0, 1) * 4

    def evaluate(bits):
        a, b, c, d, e, f, g, h = bits
        z = not ((b and e) or (c and f))
        inside = (a and e and z) or (d and f and z)
        outside = (c and g) or (b and h)
        return sum(bits) > 4 or (inside and outside)

    for word in product((0, 1), repeat=8):
        assert evaluate(word) == (sum(word) > 4 or word in (loops, swaps))
    for mix in ((1, 1, 0, 0, 1, 0, 0, 1), (0, 0, 1, 1, 0, 1, 1, 0)):
        assert not evaluate(mix)
    print('one-sided clash: 256 words, both exchanges rejected')


if __name__ == '__main__':
    clash()
    check(2, [(0, 1)])
    check(3, [(0, 1), (1, 2)])
    check(4, [(0, 1), (2, 3)])
    law(6, list(product(range(3), range(3, 6))))
