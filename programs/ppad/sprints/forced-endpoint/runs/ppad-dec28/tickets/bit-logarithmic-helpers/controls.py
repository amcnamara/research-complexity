"""Finite tests of normalization, repeated sites, affine slices and sweep boundaries."""
from collections import defaultdict
from itertools import product
from operator import xor
from functools import reduce
from replay import coefficients


def two_batches():
    # Two adjacent slabs on directions (0,1) and (2,3). Their position sets
    # {0,1,2,3} and {0,4,8,12} meet at label zero on the intermediate word.
    def weight(x):
        return x.bit_count()

    def changes(a, mid, b):
        return [weight(a & t)-weight(mid & t) for t in (3, 12)] + [
            weight(mid & t)-weight(b & t) for t in (5, 10)]

    c, den = coefficients(2)
    counts = defaultdict(int)
    for left, out, rest, right in product(range(16), range(16), range(8), range(16)):
        # There are 15 free boundary bits. The shared bit occurs with opposite signs.
        incoming = (rest << 1) | (out & 1)
        first = weight(left)-weight(out)
        second = weight(incoming)-weight(right)
        if (first+second) % 2 == 0:
            continue
        trace1 = changes(left, rest, out)
        trace2 = changes(incoming, 15 ^ rest, right)
        assert sum(trace1) == first and sum(trace2) == second
        path = first % 2
        picked = first if path else second
        frozen = []
        for s, bit in product((1, -1), (0, 1)):
            ans = sum(p*s*e*w for p, trace in ((path, trace1), (1-path, trace2))
                      for e in trace for u, w in enumerate(c) if not (u & bit))
            frozen.append(ans)
            assert ans*(2*bit+1) == den*s*picked
        idx = 2*int(picked < 0)+abs(picked)//2
        assert frozen[idx] == den and frozen.count(den) == 1
        counts[picked] += 1
    assert sum(counts.values()) == 1 << 14 and len(counts) == 4
    # Specific trace with two count changes of two and one of opposite sign.
    assert changes(15, 0, 1) == [2, 2, -1, 0]
    assert 4*c[0]-sum(c) != den  # A different reading for the negative term breaks it.
    print("signed changes on the single shared wire", dict(sorted(counts.items())))


def repeated():
    # Lifted switch with constant inputs 11 and two raw outputs fixed to zero
    # by four zero bits. On an exterior population both raw outputs are one.
    # Its Walsh moment has a sign -1 for each full active pair.
    def moment(w):
        if w & 3 not in (0, 3) or w >> 2 not in (0, 3):
            return 0
        return (-1)**(w.bit_count()//2)

    # Four further bits inside. A projection onto {0^8,1^8} by unique
    # weighted nearest word, with the exterior bits heavier, passes all
    # exterior masks except 1111 when all four inside bits are zero.
    def cost(w):
        return sum(256+(128 >> i) for i in range(8) if w >> i & 1)

    g = [int(cost(w) < cost(255 ^ w)) for w in range(16)]
    assert g == [1]*15 + [0]
    for s in range(1, 5):
        kept = 0
        sums = [0]*(1 << s)
        for masks in product(range(16), repeat=s):
            w = reduce(xor, masks)
            sign = moment(w)
            if not sign:
                continue
            kept += 1
            for q in range(1 << s):
                remaining = reduce(xor, (e for i, e in enumerate(masks) if not (q >> i & 1)), 0)
                sums[q] += g[remaining]*sign
        assert 4*kept == 16**s and sums[0] == -16**(s-1)
        assert all(v == 0 for v in sums[1:])
        print("copies, full-pair masks, unscaled main term", s, kept, sums[0])


def spaces(n):
    todo = [frozenset([0])]
    seen = set(todo)
    while todo:
        u = todo.pop()
        yield u
        for x in range(1 << n):
            v = u.union(y ^ x for y in u)
            if v not in seen:
                seen.add(v)
                todo.append(v)


def affine():
    # For every 5-bit space check a far coset, the pivot deletion,
    # the strict inequalities for its subsets, and actual numbers of levels.
    n = 5
    seen = tests = 0
    for u in spaces(n):
        seen += 1
        r = len(u).bit_length()-1
        words = range(1 << n)
        dist = lambda x: min((x ^ z).bit_count() for z in u)
        chosen = max(words, key=dist)
        base = min((chosen ^ z for z in u), key=int.bit_count)
        t = base
        projections = {z & base for z in u}
        while len(projections) > 1:
            p = max(projections)
            p &= -p
            t ^= p
            projections = {z for z in projections if not (z & p)}
        assert t.bit_count() >= dist(chosen)-r
        for y in words:
            if y & ~t == 0:
                assert all(y.bit_count() < (y ^ z).bit_count() for z in u if z)
        fibers = defaultdict(list)
        for x in words:
            fibers[tuple((x & z).bit_count() % 2 for z in u)].append(x)
        assert len(fibers) == len(u)
        for weights in product((-1, 2), repeat=n):
            levels = [sum(a for i, a in enumerate(weights) if x >> i & 1) for x in words]
            for fiber in fibers.values():
                assert len({levels[x] for x in fiber}) > t.bit_count()
                tests += 1
    assert seen == 374
    print("affine spaces before shifts, weighted fibers", seen, tests)


def sweep():
    # Exhaust all subsets of the 12 switches in a three-direction sweep.
    positions = range(8)
    steps = [(d, x) for d in range(3) for x in positions if not (x >> d & 1)]
    sharp = 0
    for mask in range(1, 1 << len(steps)):
        live = set()
        for i, (d, x) in enumerate(steps):
            if mask >> i & 1:
                live.update(((d, x), (d, x ^ (1 << d))))
        entry = sum((d-1, x) not in live for d, x in live)
        assert 1 << len(live) <= entry**entry
        sharp += (1 << len(live)) == entry**entry
    assert sharp
    print("sweep subsets and equality cases", (1 << len(steps))-1, sharp)


if __name__ == "__main__":
    two_batches()
    repeated()
    affine()
    sweep()
