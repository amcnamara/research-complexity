"""Exact checks of the mask split, balanced signings and complete graph example."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, log2
from random import Random


@cache
def spaces(n):
    if not n:
        return (frozenset({0}),)
    # The intersection with last coordinate zero, and optionally one coset.
    m = 1 << (n-1)
    ans = set()
    for c in spaces(n-1):
        ans.add(c)
        for y in range(m):
            ans.add(c.union(m | (x ^ y) for x in c))
    return tuple(ans)


def split(n, c, s):
    # Return the shortened spaces and the list of matched cosets.
    a = (2**n - 1) ^ s
    left = frozenset(x for x in c if x & s == 0)
    right = frozenset(x for x in c if x & a == 0)
    pairs = {(frozenset((x & a) ^ v for v in left),
              frozenset((x & s) ^ w for w in right)) for x in c}
    assert len(set(l for l, r in pairs)) == len(pairs)
    assert len(set(r for l, r in pairs)) == len(pairs)
    assert {v | w for l, r in pairs for v in l for w in r} == c
    return left, right, pairs


def dense(n, rng):
    t = [1 << i for i in range(n)]
    terms = t + [x | y for x, y in combinations(t, 2)]
    co = [rng.choice([-3, -1, 1, 2]) for _ in terms]
    h = [sum(k for k, j in zip(co, terms) if x & j == j) for x in range(2**n)]
    lo = min(h)
    return [1 << (v-lo) for v in h]


def check(n, c, w):
    z = sum(a*a for a in w)
    h = p = count = 0
    for s in c:
        _, _, pairs = split(n, c, s)
        pair = [v * w[x ^ s] for x, v in enumerate(w)]
        for x, v in enumerate(pair):
            assert pair[0]*v == pair[x & ~s]*pair[x & s]
        local = sum(pair[x] for x in c)
        assert local * pair[0] == sum(sum(pair[x] for x in l) *
                                      sum(pair[y] for y in r) for l, r in pairs)
        h += local
        p += sum(v*v for v in pair)
        count += len(pairs)
    assert h == sum(w[x] for x in c)**2 and p <= z*z
    assert (p == z*z) == (len(c) == 2**n)
    return count


def entropy(p):
    return -sum(t*log2(t) for t in p.values() if t)


def divergence(p, q):
    return sum(t*log2(t/q[x]) for x, t in p.items() if t)


def norm(p):
    total = sum(p.values())
    return {x: t/total for x, t in p.items()}


def child_check(n, c, w):
    # Floating-point stress, distinct from the integer checks. Nonuniform
    # legal words and positive proposals with mass outside the support.
    p = norm({x: 1 + (7*x*x+3*x) % 11 for x in c})
    q = norm(dict(enumerate(w)))
    total = 0
    entropy_sum = 0
    mask = {s: sum(p[x]*p[x ^ s] for x in c) for s in c}
    for s in c:
        _, _, pairs = split(n, c, s)
        r = norm({x: p[x]*p[x ^ s] for x in c})
        ref = norm({x: q[x]*q[x ^ s] for x in q})
        entropy_sum += mask[s]*entropy(r)
        child = 0
        prob = {}
        for l, t in pairs:
            prob[l] = sum(r[x | y] for x in l for y in t)
            for a, b, sector in ((l, t, (2**n-1)^s), (t, l, s)):
                proposal = Counter()
                for z, mass in ref.items():
                    proposal[z & sector] += mass
                cond = norm({x: sum(r[x | y] for y in b) for x in a})
                child += prob[l]*divergence(cond, proposal)
        charge = divergence(r, ref)
        assert entropy(prob) <= charge + 1e-9
        assert child <= 2*charge + 1e-9
        total += mask[s]*charge
    assert total <= 2*divergence(p, q) + 1e-9
    assert abs(entropy(mask)+entropy_sum-2*entropy(p)) < 1e-9


def graph(edges):
    return tuple(tuple(int(i == b)-int(i == a) for a, b in edges)
                 for i in sorted({v for edge in edges for v in edge}))


def balance(rows, boundary):
    n = len(rows[0])
    assert len(rows) == len(boundary)

    @cache
    def central(t, pinned):
        # Bits encode minus signs on free coordinates.
        return frozenset(x for x in range(1 << n) if not x & ~t and all(
            sum(a * (-1 if x >> i & 1 else 1) for i, a in enumerate(row)
                if t >> i & 1) + pinned*b == 0 for row, b in zip(rows, boundary)))

    c = frozenset(x for x in range(1 << n) if all(
        sum(a for i, a in enumerate(row) if x >> i & 1) % 2 == 0 for row in rows))
    full = (1 << n) - 1
    checks = 0
    for t in c:
        for mask, pinned in ((t, False), (full ^ t, True)):
            face = central(mask, pinned)
            assert face
            counts = Counter(x ^ y for x, y in product(face, repeat=2))
            assert set(counts) == {s for s in c if not s & ~mask}
            for s, k in counts.items():
                assert k == len(central(s, False))*len(central(mask ^ s, pinned))
                checks += 1
    return len(c), len(central(full, True)), checks


def complete_four():
    # Triangle edges 12, 13, 23, followed by spokes to vertex 0.
    c = {x for x in range(64) if all(
        sum(a for i, a in enumerate(row) if x >> i & 1) % 2 == 0
        for row in graph([(1, 2), (1, 3), (2, 3), (0, 1), (0, 2), (0, 3)]))}
    assert len(c) == 8
    for s in c - {0}:
        left, right, pairs = split(6, c, s)
        assert left == {0} and right == {0, s} and len(pairs) == 4
    face = set()
    for x in range(64):
        a, b, d, u, v, w = [(x >> i) & 1 for i in range(6)]
        if (u, v, w) == (a+b, a+d, b+d):
            face.add(x)
    assert len(face) == 4 and face < c
    # The four corners of every rectangle and both diagonals have one
    # prescribed nonzero difference per coordinate.
    double = frozenset(x | y << 6 for x in c for y in c)
    rect = 0
    for s, t in product(c - {0}, repeat=2):
        mask = s | t << 6
        left, right, pairs = split(12, double, mask)
        assert left == {0} and len(right) == 4
        for l, r in pairs:
            box = {u | v for u in l for v in r}
            assert len(box) == 4
            assert len({x & 63 for x in box}) == len({x >> 6 for x in box}) == 2
            assert sum(x ^ y == mask for x, y in combinations(box, 2)) == 2
            rect += 1
    counts = [sum(comb(i, 2) for i in parts)
              for parts in product(range(5), repeat=8) if sum(parts) == 17]
    assert max(counts) == 24 and 2*24+49+3*24//2 < comb(17, 2)
    return rect, len(counts)


def main():
    rng = Random(802441)
    ns = masks = pairs = 0
    for n in range(6):
        assert len(spaces(n)) == (1, 2, 5, 16, 67, 374)[n]
        w = dense(n, rng)
        for c in spaces(n):
            ns += 1
            masks += len(c)
            pairs += check(n, c, w)
            child_check(n, c, w)
    print(ns, "spaces,", masks, "masks,", pairs, "matched classes")
    checks = 0
    for n in range(1, 11):
        size, f, k = balance(((1,)*n,), (n % 2,))
        assert (size, f) == (2**(n-1), comb(n, n//2))
        checks += k
    assert size**2 == (1 << 10)*256 and f == 252
    for edges in ([(0, 1), (1, 2), (2, 0)]*2,
                  [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)],
                  list(combinations(range(5), 2))):
        rows = graph(edges)
        odd = [i for i, r in enumerate(rows) if sum(r) % 2]
        assert len(odd) in (0, 2)
        boundary = [0]*len(rows)
        if odd:
            boundary[odd[0]], boundary[odd[1]] = 1, -1
        size, f, k = balance(rows, boundary)
        print("graph edges, support, face:", len(edges), size, f)
        checks += k
    print(checks, "balanced pair counts")
    print("complete four rectangles, degree sequences:", complete_four())


if __name__ == "__main__":
    main()
