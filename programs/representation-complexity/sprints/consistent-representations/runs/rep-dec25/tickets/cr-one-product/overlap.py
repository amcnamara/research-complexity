"""Default table profiles and certificates in overlap.md. No external packages."""

from itertools import product
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'cr-common-wire'))
from compiler import Positive, supports
from choice import profile, decide
from joins import layer


def example(w, r, tables):
    k, K, n = w//2, 2*w+3*r+1, 6*w+5*r
    src = Positive(n)
    a, b, c, p, q = (list(range(2+i*w, 2+(i+1)*w)) for i in range(5))
    s = 2+5*w
    boards = [[s+1+4*j+i for i in range(4)] for j in range(r)]
    fill = list(range(s+1+4*r, 2+n))
    assert len(fill) == w+r-1

    def bits(labels):
        return sum(1 << (i-2) for i in labels)

    def bit(i):
        return 1 << (i-2)

    def side(zero, one, vertical):
        prev = {0: 1}
        for i in range(w):
            nxt = {}
            for j in range(max(0, k-w+i+1), min(k, i+1)+1):
                terms = []
                for d, label in enumerate((zero[i], one[i])):
                    if j-d in prev:
                        terms.append(src.add('&', prev[j-d], label) if i else label)
                nxt[j] = src.fold('|', terms)
            prev = nxt
        pairs = ((0, 2), (1, 3)) if vertical else ((0, 1), (2, 3))
        return src.fold('&', [prev[k]] + [src.fold('|', (
            src.add('&', grid[i], grid[j]) for i, j in pairs)) for grid in boards])

    L, R = side(b, a, False), side(a, c, True)
    V = src.add('&', L, R)
    block = src.fold('&', fill)
    root = src.fold('|', [src.add('&', V, s)] + [
        src.add('&', gate, src.fold('&', (block, tag, mark)))
        for gate, tags, marks in ((L, p, a), (R, q, c)) for tag, mark in zip(tags, marks)])

    def positive(x):
        return bool((bit(s) & x and any(x & bit(i) and x & bit(j)
                                        for i, j in zip(b, c))) or
                    any(x & bit(tag) and (x & bits(skip) & ~bit(skip[i])).bit_count() >= k
                        for tags, skip in ((p, b), (q, a)) for i, tag in enumerate(tags)))

    if tables:
        counts = profile(src, root, lambda x: x.bit_count() < K)
        assert counts[L] == counts[R] == (comb(w, k), w, 0)
        assert all(cn <= w and misses == int(v == V)
                   for v, (_, cn, misses) in counts.items())
        assert decide(src, counts, w)[0] == 1
        inside = supports(src, root)[0]
        for x in inside[root]:
            assert positive(x) == (x.bit_count() < K)
        for left, right in product(inside[L], inside[R]):
            hit = (left & right).bit_count()
            assert hit >= r and ((hit > r) == ((left | right | bit(s)).bit_count() < K))
        print('profile', (w, r), 'child primes', counts[L][:2], 'one miss',
              'supports', len(inside[root]))

    if r != 2*w-2:
        return
    assert 2*K == n
    S, T = layer(w)[:2]
    assert (S & ~T).bit_count() == 1
    fixed_l = bits([a[i] if (S >> i) & 1 else b[i] for i in range(w)])
    fixed_r = bits([c[i] if (T >> i) & 1 else a[i] for i in range(w)])
    words = []
    for choices in product((0, 1), repeat=r):
        left = fixed_l | bits([grid[j] for grid, z in zip(boards, choices)
                                for j in (2*z, 2*z+1)])
        right = fixed_r | bits([grid[j] for grid, z in zip(boards, choices)
                                 for j in (z, z+2)])
        x, repeated = bit(s) | left | right, left & right
        assert repeated.bit_count() == r+1 and x.bit_count() == K-1 and positive(x)
        words.append((x, repeated))
    for (x, u), (y, v) in product(words, repeat=2):
        if x != y:
            assert u & ~y and v & ~x
    assert len(set(words)) == 1 << r
    print('majority', n, 'threshold', K, 'incompatible witnesses', len(words))


if __name__ == '__main__':
    for w, r in ((4, 1), (4, 2), (6, 1), (4, 6), (6, 10)):
        example(w, r, r <= 2)
