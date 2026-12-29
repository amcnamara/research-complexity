"""Exact finite controls for the joint-settings proof. Run with Python 3.12+."""

from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from itertools import product
from math import prod
from operator import xor


def bits(x):
    while x:
        b = x & -x
        yield b
        x ^= b


def adjacent():
    """Six lifted sites, then an independent spare bit. Assume the baseline B = 1."""
    rows = Counter()
    source = [set(), set(), set()]
    for sites in product(range(4), repeat=6):
        a, b, c, d, e, f = (x.bit_count() % 2 for x in sites)
        z = int(c + d - a - b == 2)
        v = int(c + d - e - f == 2)
        assert z == ((c & d) & (1 ^ (a | b)))
        assert v == ((c & d) & (1 ^ (e | f)))
        for i, (flag, cube) in enumerate(((z, sites[:4]), (v, sites[2:]), (z*v, sites))):
            if flag:
                source[i].add(cube)
        for k in (3, 4):
            low = v if k == 4 else v & (1 ^ z)
            value = 2*z + low
            rows[k, value] += 1
            indicator = [1-z-v+z*v, v-z*v] + ([z-z*v, z*v] if k == 4 else [z])
            for w in range(2):
                sums = [1+(1-i)*(1-2*w) for i in indicator]
                assert sums == [1 if j == value else 2-2*w for j in range(k)]
                assert prod(1-y for y in sums) == 0
                assert prod(1-y for j, y in enumerate(sums) if j != value) != 0
                # A constant combination forced by w=1 would have all weights one.
                if w == 0:
                    assert sum(sums) == 2*k-1 > 1
    assert list(map(len, source)) == [16, 16, 64]
    assert [rows[3, j] for j in range(3)] == [3648, 192, 256]
    assert [rows[4, j] for j in range(4)] == [3648, 192, 192, 64]
    print("adjacent switches before spare bit", dict(sorted(rows.items())))


def clipping():
    for k in (3, 4):
        for j in range(4, 21):
            e = Q(1, 2**j)
            steps = [-Q(1, 2), e, -e, e][:k]
            total = 0
            for mask in range(1 << k):
                x = 1 + sum(steps[i] for i in range(k) if mask >> i & 1)
                total += (-1)**(k-mask.bit_count()) * min(1, max(0, x+Q(1, 2)))
            assert total == (e if k == 3 else -e)
    print("clipped mixed changes of order 3 and 4 at 17 scales")


def geometry():
    """Exact coset weights at exp(-beta/2)=4/5, outside the small-field regime."""
    n = 4
    words = range(1 << n)
    places = list(bits((1 << n)-1))
    start = frozenset([0])
    spaces = {start}
    todo = [start]
    while todo:
        l = todo.pop()
        for a in words:
            bigger = l.union(x ^ a for x in l)
            if bigger not in spaces:
                spaces.add(bigger)
                todo.append(bigger)
    assert len(spaces) == 67

    # All distinct subset costs, scaled by 16.
    cost = [sum(16+b for b in bits(x)) for x in words]
    assert len(set(cost)) == len(words)
    hit = jumps = added = triples = 0
    for space in spaces:
        near = [min(space, key=lambda x: cost[u ^ x]) for u in words]
        minimal = [x for x in space if x and not any(
            y and y != x and y & x == y for y in space)]
        for a, b in product(words, repeat=2):
            diff = near[a] ^ near[b]
            if diff:
                jumps += 1
            cover = 0
            for t in minimal:
                if t & diff == t:
                    assert t & (a ^ b)
                    cover |= t
                    hit += 1
            assert cover == diff

        def weights(beta):
            return {x: Q(4, 5)**(4*beta*x.bit_count()) for x in words}

        def ratios(l, weight):
            z = sum(weight[x] for x in l)
            return [sum(weight[x ^ a] for x in l)/z for a in words]

        w = weights(1)
        r = ratios(space, w)
        assert all(y <= x for x, y in zip(r, ratios(space, weights(2))))
        l = space
        while True:
            a = next((v for v in words if v not in l and r[v] > Q(4, 5)), None)
            if a is None:
                break
            l = l.union(x ^ a for x in l)
            added += 1
            r = ratios(l, w)
        assert all(y <= (1 if a in l else Q(4, 5))
                   for a, y in enumerate(ratios(l, weights(2))))
        if space == frozenset(x for x in words if x.bit_count() % 2 == 0):
            assert len(l) == len(words)

        z = sum(w[x] for x in space)

        def mean(mask):
            return sum((-1)**((mask & x).bit_count())*w[x] for x in space) / z

        cov = {(i, j): mean(i ^ j)-mean(i)*mean(j)
               for i, j in product(places, repeat=2)}
        for i, j, p in product(places, repeat=3):
            # 1/4 < beta = -2 log(4/5) < 1. Use the stronger scale 1/128.
            assert 0 <= cov[i, p]*cov[p, j] <= 128*cov[i, j]
            triples += 1
    assert added > 0
    print("spaces, changed pairs, included minimal supports, adjunctions, triples",
          len(spaces), jumps, hit, added, triples)


def exterior():
    """Two lifted zero sites. Each cube fixes 01 on the first, an impossible event."""
    # First site exterior. Some factors also require bit 2 on the second site.
    # Weighted projection onto {0000,1111}. Only the zero word passes G.
    cost = [sum(16+8//b for b in bits(x)) for x in range(16)]
    g = [int(cost[x] < cost[15 ^ x]) for x in range(16)]
    nonzero = checks = repeated = 0
    for s in range(1, 5):
        for h in range(1, s+1):
            choices = [range(4)] * h + [range(8)] * (s-h)
            for u, cutoff in product((0, 15), range(2)):
                sums = [0] * (1 << h)
                full = 0
                for masks in product(*choices):
                    w = reduce(xor, masks, u)
                    if w & 3 not in (0, 3) or w >> 2 not in (0, 3):
                        continue
                    full += 1
                    if cutoff == 0 and w >> 2:
                        continue
                    sign = (-1)**sum(e & 1 for e in masks)
                    terms = []
                    for q in range(1 << h):
                        arg = w ^ reduce(xor, (masks[i] for i in range(h) if q >> i & 1), 0)
                        terms.append(g[arg])
                        sums[q] += sign*g[arg]
                    mixed = sum((-1)**q.bit_count()*v for q, v in enumerate(terms))
                    if mixed:
                        nonzero += 1
                        for i in range(h):
                            assert any(terms[q] != terms[q ^ (1 << i)] for q in range(1 << h))
                assert full * (2 if h == s else 4) == prod(map(len, choices))
                assert not any(sums[1:])  # Each nonempty subtraction is separately zero.
                assert sum((-1)**q.bit_count()*v for q, v in enumerate(sums)) == sums[0]
                if h == s:
                    assert sums[0] or (cutoff == 0 and u == 15)
                    repeated += int(bool(sums[0]))
                checks += 1
    assert repeated and nonzero
    print("exterior sums, nonzero mixed differences, nonzero repeated totals",
          checks, nonzero, repeated)


def grouped():
    """Use abstract step discrepancies, with both singleton and ragged batches."""
    tests = negatives = 0
    for n in range(1, 12):
        for width in (1, 2, 3):
            batches = [((1 << min(width, n-i))-1) << i for i in range(0, n, width)]
            for k in range(1, len(batches)+2):
                groups = [batches[i:i+k] for i in range(0, len(batches), k)]
                paths = {}
                readings = []

                def build(lo, hi, path):
                    if hi == lo+1:
                        paths[lo] = path
                        return
                    mid = (lo+hi)//2
                    mask = sum(sum(group) for group in groups[lo:mid])
                    readings.append(mask)
                    build(lo, mid, path+[(mask, 1)])
                    build(mid, hi, path+[(mask, 0)])

                build(0, len(groups), [])
                # Modulo the odd-total relation, all the left masks stay independent.
                span = {0, (1 << n)-1}
                for mask in readings:
                    assert mask not in span
                    span |= {mask ^ y for y in span}
                assert len(readings) == len(groups)-1
                for x in range(1 << n):
                    if x.bit_count() % 2 == 0:
                        continue

                    def odd(mask):
                        return (mask & x).bit_count() % 2

                    active = [i for i, p in paths.items() if all(odd(m) == b for m, b in p)]
                    assert len(active) == 1
                    group = groups[active[0]]
                    assert odd(sum(group))
                    offset = next(j for j, mask in enumerate(group) if odd(mask))
                    value = 0
                    for i, row in enumerate(groups):
                        for j, batch in enumerate(row):
                            prev = 1
                            for step in bits(batch):
                                new = prev ^ odd(step)
                                term = prev - new
                                assert not term or odd(step)
                                if i in active and j == offset:
                                    value += term
                                    negatives += int(term < 0)
                                prev = new
                    assert value == 1
                    tests += 1
    assert negatives
    print("grouped inputs, selected negative units", tests, negatives)


def constants():
    for k in range(1, 65):
        ell = k.bit_length()
        eps = Q(1, 128*k)
        delta = Q(1, (1 << 80)*(k*ell)**2)
        assert 96*2*delta <= eps
        assert 1/delta <= 2**(84*ell)
        assert (2*delta/eps)**2 * (4*(96*84*ell)**2 + 512*48**2) < delta
        assert 12*eps*k <= Q(1, 2)/4  # log(2) > 1/2
        # Include both sides of the switch in the short-word bound.
        for t in [*range(8*k, 8*k+62), int(1/delta), int(2/delta)]:
            cap = min(Q(1), t*delta)/64
            assert 4*cap*max(1/delta, 12*t) <= Q(3*t, 4)
            N = 1 << (24+(t-1).bit_length())
            q = N // (64*4097*8)
            assert q >= 7*t
            assert Q(1, 8)+Q(3*t, 4) <= Q(q-t, 2)
            h = N.bit_length()-1+14
            for n in (4096*N, 4096*N+1, N**3):
                m = (8*n-1).bit_length()
                M = 1 << m
                S = 512*(2*m-1)*M//2
                W = (m//h)*(M//(16384*N))
                assert W * (1 << 49)*t*h >= S
    print("4096 scales, three physical sizes each")


if __name__ == "__main__":
    adjacent()
    clipping()
    geometry()
    exterior()
    grouped()
    constants()
