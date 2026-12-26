"""Finite controls for signed calls, count decoding and permitted words. No circuit search."""

from functools import cache
from itertools import combinations, product
from math import comb


def subset(x, y):
    return x & y == x


def guarded_pairs(n):
    """All ordered rail pairs for the middle-threshold targets at this n."""
    full = (1 << n) - 1
    words = range(1 << n)
    rails = list(product(words, repeat=2))
    pairs = [(x, y) for x in words for y in words if subset(x, y)]
    ordered = [((p, r), (q, s)) for p, q in pairs for r, s in pairs]

    def outputs(f, p, r):
        def positive(a, b):
            return bool(a & b) or (a | b == full and f(a))

        # Compute the negative sign using swapped complement, not the case table.
        return positive(p, r), not positive(full ^ r, full ^ p)

    a = n // 2
    total = mixed = 0
    for x, y in pairs:
        if x.bit_count() != a or y.bit_count() <= a:
            continue
        for m in range(a + 1, y.bit_count() + 1):
            left = {u: outputs(lambda z: z.bit_count() >= m or subset(x, z), *u)
                    for u in rails}
            right = {v: outputs(lambda z: z.bit_count() >= m and not subset(z, y), *v)
                     for v in rails}
            for p, r in rails:
                if p & r and p | r != full:
                    mixed += 1
                    assert left[p, r] == right[p, r] == (True, False)
            for u, v in ordered:
                total += 1
                assert left[u][1] <= right[v][1]
                if left[u][0] > right[v][0]:
                    z = u[0]
                    assert u == v and u[1] == full ^ z
                    assert subset(x, z) if z.bit_count() < m else subset(z, y)
    return total, mixed


def incidence(n):
    """Verify endpoint capacities, including queries outside the incidence interval."""
    a = n // 2
    words = range(1 << n)
    for b in range(a + 1, n + 1):
        low = [x for x in words if x.bit_count() == a]
        high = [y for y in words if y.bit_count() == b]
        for m in range(a + 1, b + 1):
            for z in words:
                if z.bit_count() < m:
                    assert sum(subset(x, z) for x in low) <= comb(m - 1, a)
                else:
                    assert sum(subset(z, y) for y in high) <= comb(n - m, b - m)


# Three partitions of eight coordinates into the edges of the binary cube,
# one per axis. A proper nonempty vertex set has a boundary edge.
N, A, D = 8, 4, 3
CELLS = [[(i, i ^ bit) for i in range(N) if not i & bit] for bit in (1, 2, 4)]
MASKS = [[(1 << i) | (1 << j) for i, j in row] for row in CELLS]


def signature(x):
    # The toy instance can afford exact base-three digits in a seven-bit residue.
    return tuple(sum(3**j * (x & mask).bit_count() for j, mask in enumerate(row)) % 128
                 for row in MASKS)


@cache
def feasible(row, y, residue, fixed=-1, bit=0):
    states = {(0, 0)}
    for j, mask in enumerate(MASKS[row]):
        states = {(s + k, (r + k * 3**j) % 128)
                  for s, r in states for k in range((mask & y).bit_count() + 1)
                  if s + k <= A and (j != fixed or k % 2 == bit)}
    return (A, residue) in states


def predict(y, advice):
    if not all(feasible(h, y, v) for h, v in enumerate(advice)):
        return None, []
    possible = [{u for u in (0, 1)
                 if (bool(y >> i & 1) if u else
                     all(feasible(h, y & ~(1 << i), v) for h, v in enumerate(advice)))}
                for i in range(N)]
    trace = []
    for _ in range(2 * D):
        clashes = sum(len(p) == 2 for p in possible)
        assert clashes < 2 * D and (not trace or not clashes or clashes < trace[-1])
        trace.append(clashes)
        new = [p.copy() for p in possible]
        for h, row in enumerate(CELLS):
            for j, (i, k) in enumerate(row):
                bits = [b for b in (0, 1) if feasible(h, y, advice[h], j, b)]
                for l, r in ((i, k), (k, i)):
                    new[l] &= {v ^ w for v in bits for w in possible[r]}
        possible = new
    assert all(len(p) <= 1 for p in possible)
    if not all(possible):
        return None, trace
    z = sum(1 << i for i, p in enumerate(possible) if 1 in p)
    assert subset(z, y)
    return z, trace


def buckets():
    words = range(1 << N)
    for x in words:
        if 1 <= x.bit_count() <= 2 * D:
            assert any(2 * sum(bool(x & m) for m in row) > x.bit_count() for row in MASKS)
    classes = {}
    for x in words:
        if x.bit_count() == A:
            classes.setdefault(signature(x), []).append(x)
    longest = []
    count = 0
    for advice, members in classes.items():
        for y in words:
            if y.bit_count() > A + D:
                continue
            z, trace = predict(y, advice)
            longest = max(trace, longest)
            assert sum(subset(x, y) for x in members) <= 1
            for x in members:
                count += 1
                assert (z is not None and subset(x, z)) == subset(x, y)
                if subset(x, y):
                    assert z == x
    assert max(map(len, classes.values())) == 2 and longest[1] > 0
    print("bucket tests", count, "classes", len(classes), "clashes by round", longest)


def permissions():
    # A [4,2] evaluation code over F_5. Every pair is an information set.
    n, q, k = 4, 5, 2
    field = range(q)
    code = {tuple((a + b * i) % q for i in range(n)) for a, b in product(field, repeat=2)}
    pairs = list(combinations(range(n), k))

    @cache
    def predictions(i, j, x, y):
        # Linear interpolation, independent of the enumerated codebook.
        inv = pow(j - i, -1, q)
        return tuple({((j - r) * a + (r - i) * b) * inv % q
                      for a in x for b in y} for r in range(n))

    def recover(allowed):
        lists = [set(row) for row in allowed]
        for i, j in pairs:
            values = predictions(i, j, allowed[i], allowed[j])
            for a, v in zip(lists, values):
                a.intersection_update(v)
        if not all(lists):
            return set()
        assert all(len(row) == 1 for row in lists)
        return {tuple(next(iter(row)) for row in lists)}

    count = yes = 0
    # Empty positions are rejected by the guard. Exhaust all remaining active inputs.
    for sizes in product(range(1, n - k + 2), repeat=n):
        if sum(sizes) > n + n - k:
            continue
        for allowed in product(*(combinations(field, s) for s in sizes)):
            actual = {w for w in code if all(c in row for c, row in zip(w, allowed))}
            assert recover(allowed) == actual
            yes += bool(actual)
            count += 1
    print("permission inputs", count, "with word", yes)


if __name__ == "__main__":
    print("ordered comparisons and mixed guards", guarded_pairs(4))
    for size in range(2, 10):
        incidence(size)
    buckets()
    permissions()
