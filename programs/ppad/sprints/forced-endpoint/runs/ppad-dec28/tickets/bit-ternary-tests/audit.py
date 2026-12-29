"""Finite checks for the ternary transcript proof. Only Boolean examples."""
from itertools import combinations, product
from math import comb
from random import Random


def rank2(rows):
    basis = {}
    for r in rows:
        while r:
            i = r.bit_length()-1
            if i not in basis:
                basis[i] = r
                break
            r ^= basis[i]
    return len(basis)


def rank3(rows):
    basis = {}
    for r in rows:
        r = [w % 3 for w in r]
        for i in range(len(r)):
            if r[i]:
                if i not in basis:
                    basis[i] = [(w*r[i]) % 3 for w in r]
                    break
                r = [(a-r[i]*b) % 3 for a, b in zip(r, basis[i])]
    return len(basis)


def table_rank(words, test):
    return rank2(sum(test(u, v) << v for v in words) for u in words)


def dense(k):
    assert k % 6 == 0
    a = [1 if i % 2 == 0 else -1 for i in range(k)]
    mat = [[a[i]*(1+int(i == j)) for j in range(k)] for i in range(k)]
    assert rank3(mat) == k and all(w % 3 for r in mat for w in r)
    alt = sum(1 << i for i in range(0, k, 2))

    def wt(x):
        return ((x & alt).bit_count() - (x & ~alt).bit_count()) % 3

    def bilinear(x, y):
        return (wt(x & y) + wt(x)*y.bit_count()) % 3

    def mask(x, y):
        return int(bilinear(x, y) == bilinear(x, x))

    words = range(1 << k)
    assert all(mask(x, x) for x in words)
    dup = [sum(3 << (2*i) for i in range(k//2) if w >> i & 1) for w in range(1 << (k//2))]
    assert all(mask(x, y) and bilinear(x, y) == 0 for x, y in product(dup, repeat=2))
    short = range(1 << (k-2))
    tail = [0, 1 << (k-1), 1 << (k-2)]
    balanced = [x | tail[wt(x)] for x in short]
    assert all(wt(x) == 0 for x in balanced)
    # The distinguished minor of the binary mask is the weighted dot-product test.
    minor = table_rank(short, lambda x, y: mask(balanced[x], y))
    coeff = [int(wt(x) == 0) for x in short]
    for i in range(k-2):
        for x in short:
            if x >> i & 1:
                coeff[x] ^= coeff[x ^ (1 << i)]
    assert coeff == [int(x == 0 or wt(x) != 0) for x in short]
    assert minor == sum(coeff) >= 1 << (k-3)
    if k == 6:
        raw = table_rank(words, lambda x, y: int(bilinear(x, y) == 0))
        bin_rank = table_rank(words, mask)
        ter_rank = rank3([[mask(x, y) for y in words] for x in words])
        assert raw >= minor and bin_rank >= minor
        print("six sites, raw F2, shifted F2, shifted F3 ranks", raw, bin_rank, ter_rank)
    print("dense k, restricted F2 rank, duplicate square order", k, minor, len(dup))


def q_from_pairs(rng, n):
    """All unary and pair terms with independent coefficients in F3."""
    return [(i, j, rng.randrange(3)) for i in range(n) for j in range(i, n)]


def score(q, w):
    return sum(a*((w >> i) & 1)*((w >> j) & 1) for i, j, a in q) % 3


def heavy(k, rng):
    q = q_from_pairs(rng, 3*k)
    words = range(1 << k)

    def on(z, x):
        return score(q, (z << (2*k)) | (x << k) | x) == 0

    z, w = next((z, w) for z in sorted(words, key=int.bit_count, reverse=True)
                for w in words if on(z, w))
    survivors = [y for y in words if on(z | y, w ^ (y & z))]
    assert all(y & ~z == 0 and on(z, w ^ y) for y in survivors)
    assert len(survivors) >= 1 << (k-4)
    assert z.bit_count() >= k-4


def lift(n, qs):
    """Verify all four moves for every compatible ordered pair on this cube."""
    words = range(1 << n)
    valid = [[all(score(q, x | (y << n)) == 0 for q in qs) for y in words] for x in words]
    candidates = [x for x in words if valid[x][x]]
    assert len(candidates) << (4*len(qs)) >= len(words)
    both = [[int(valid[x][y] and valid[y][x]) for y in candidates] for x in candidates]
    assert rank3(both) <= sum(comb(n+1, i) for i in range(4*len(qs)+1))
    moves = lifts = mixed = 0
    failures = set()
    for x, y in product(candidates, repeat=2):
        if x == y or not valid[x][y] or not valid[y][x]:
            continue
        moves += 1
        fixed = x ^ y
        mixed += int(bool((x & fixed) and (y & fixed)))

        def violations(w):
            # Polar form on the two words. A direction is one of row or column.
            s = set()
            for side, part, q in product(range(2), range(2), qs):
                d = ((y & fixed) << (side*n))
                e = ((x & fixed) << (side*n))
                u = w << (part*n)
                v = x << (part*n)

                def delta(a, b, i):
                    return (a >> i & 1) - (b >> i & 1)

                value = sum(c*(delta(d, e, i)*delta(u, v, j) + delta(d, e, j)*delta(u, v, i))
                            for i, j, c in q)
                if value % 3:
                    s.add(2*side+part)
            return s

        free = [w for w in words if not ((w ^ x) & fixed)]
        miss = {w: violations(w) for w in free}
        assert not miss[x]
        for u, v in product(free, repeat=2):
            if not valid[u][v]:
                continue
            rejects = miss[u] | miss[v]
            good = all(valid[i][j] for i, j in product([u, u ^ fixed], [v, v ^ fixed]))
            if not rejects:
                assert good
                lifts += 1
            elif len(rejects) == 1 and not good:
                failures.update(rejects)
    return moves, lifts, mixed, failures


def disjoint(k, t, forced, rng):
    """All records are paired once, split among t trits. Start at a planted diagonal."""
    pairs = [(i, k+i) for i in range(forced)]
    free = [i for i in range(2*k) if i % k >= forced]
    rng.shuffle(free)
    pairs.extend(zip(free[::2], free[1::2]))
    assert len(set(sum(pairs, ()))) == 2*k
    tests = [[] for _ in range(t)]
    signs = [[[], [], []] for _ in range(t)]
    adjacent = {i: set() for i in range(k)}
    for i, j in pairs:
        a, b, c, q = [rng.randrange(3) for _ in range(3)] + [rng.randrange(t)]
        tests[q].extend([(i, i, a), (j, j, b), (i, j, c)])
        u, v = i % k, j % k
        if u == v:
            signs[q][c].append(u)
            del adjacent[u]
        else:
            adjacent[u].add(v)
            adjacent[v].add(u)
    groups = []
    for zero, pos, neg in signs:
        groups.extend([i] for i in zero)
        while pos and neg:
            groups.append([pos.pop(), neg.pop()])
        rem = pos + neg
        while len(rem) >= 3:
            groups.append([rem.pop() for _ in range(3)])
    pool = set(adjacent)
    while pool:
        i = min(pool)
        groups.append([i])
        assert len(adjacent[i]) <= 2
        pool -= adjacent[i] | {i}
    h = len(groups)
    assert 3*h >= k-2*t
    moves = [sum(1 << i for i in group) for group in groups]
    base = rng.randrange(1 << k)
    origin = [score(q, base | (base << k)) for q in tests]

    def on(x, y):
        return all(score(q, x | (y << k)) == a for q, a in zip(tests, origin))

    accepted = []
    for mask in range(1 << h):
        x = base ^ sum(move for i, move in enumerate(moves) if mask >> i & 1)
        if on(x, base) and on(base, x):
            accepted.append(x)
    assert len(accepted) << (4*t) >= 1 << h
    assert len(accepted) == len(set(accepted))
    assert all(on(x, y) for x, y in product(accepted, repeat=2))
    return len(accepted)


def run():
    rng = Random(31)
    for k in (6, 12):
        dense(k)
    for k in range(5, 10):
        for _ in range(8):
            heavy(k, rng)
    # One query on two bits per side. Sweep every pure cross matrix.
    single = [[[(i, 2+j, a[2*i+j]) for i, j in product(range(2), repeat=2)]]
              for a in product(range(3), repeat=4)]
    # Either singleton-polarization term on each of the four side combinations.
    controls = [[[(i*2, j*2+1, 1)]] for i, j in product(range(2), repeat=2)]
    tests = [lift(2, qs) for qs in controls]
    assert set.union(*(r[3] for r in tests)) == set(range(4))
    tests.extend(lift(2, qs) for qs in single)
    tests.extend(lift(n, [q_from_pairs(rng, 2*n) for _ in range(t)])
                 for n, t in [(3, 1), (4, 1), (4, 2), (5, 1)] for _ in range(10))
    totals = [sum(r[i] for r in tests) for i in range(3)]
    assert all(totals)
    print("40 heavy masks, lift systems, ordered moves, lifted pairs, mixed signs",
          len(tests), *totals)
    sizes = [disjoint(12, t, s, rng)
             for t, s, _ in product(range(1, 4), (0, 3, 6, 9, 12), range(8))]
    print("globally disjoint tests", len(sizes), "largest verified square", max(sizes))


if __name__ == "__main__":
    run()
