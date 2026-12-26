"""One failed product, two alternatives per hit, and exact raw deletion depths."""

from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'cr-common-wire'))
from compiler import Positive
from choice import profile, decide


def make(w, r):
    """s is the main tag, c the shared raw input. Coordinates are zero-based."""
    k = w // 2
    n = 2*w*r + 2*w + 2
    s, c = n-2, n-1
    src = Positive(n)

    def labels(i):
        return tuple(range(r*i, r*(i+1)))

    def hit(i):
        a = labels(i)
        return src.fold('|', [j+2 for j in a[:-1]] +
                        [src.add('&', 2+a[-1], 2+c)])

    def side(start):
        prev = [1]
        for i in range(w):
            h = hit(i+start)
            cur = [1]
            for j in range(1, min(k, i+1)+1):
                take = h if j == 1 else src.add('&', prev[j-1], h)
                cur.append(src.add('|', prev[j], take) if j < len(prev) else take)
            prev = cur
        return prev[k]

    left, right = side(0), side(w)
    join = src.add('&', left, right)
    main = src.add('&', join, s+2)
    probes = [src.add('&', left if i < w else right, 2+2*w*r+i)
              for i in range(2*w)]
    D = src.fold('|', [main] + probes)

    def raw(group):
        return sum(1 << i for i in labels(group))

    def encode(x):
        def present(i):
            t = x if x & (1 << c) else x & ~(1 << labels(i)[-1])
            return bool(t & raw(i))
        return sum(1 << i for i in range(2*w) if present(i)) | (
            ((x >> (2*w*r)) & ((1 << (2*w+1))-1)) << (2*w))

    def terminal(y):
        X, Y, P, Q = ((y >> (w*i)) & ((1 << w)-1) for i in range(4))
        tag = (y >> (4*w)) & 1
        L, R = X.bit_count() >= k, Y.bit_count() >= k
        high = bool(tag and (X & Y).bit_count() >= k)
        for i in range(w):
            high |= bool((P >> i) & 1 and (X & ~(1 << i)).bit_count() >= k)
            high |= bool((Q >> i) & 1 and (Y & ~(1 << i)).bit_count() >= k)
        t0 = bool(tag and L and R)
        t1 = bool((P and L) or (Q and R))
        a = (t0 and y.bit_count() > 2*k+1) or (t1 and y.bit_count() > k+1)
        return t0 or t1, high, a

    def positive(y):
        X, Y, P, Q = ((y >> (w*i)) & ((1 << w)-1) for i in range(4))
        L, R = X.bit_count() >= k, Y.bit_count() >= k
        # Complement of a forced membership is a deletion on the corresponding side.
        flags = sum((X & ~(1 << i)).bit_count() >= k or
                    (Y & ~(1 << i)).bit_count() >= k for i in range(w))
        m = L and R and flags > w-k
        probe = bool((L and X & P) or (R and Y & Q))
        return bool(terminal(y)[2] or probe or (m and (y >> (4*w))))

    def check(x):
        y = encode(x)
        d, g, a = terminal(y)
        assert positive(y) == (a or (d and not g))

    def depth():
        y = (1 << c) | (1 << s) | sum(raw(i) | raw(i+w) for i in range(k))
        bits = [1 << i for i in range(n) if (y >> i) & 1]

        @lru_cache(None)
        def test(x):
            return terminal(encode(x))

        # Play the published deletion recurrence directly. Starting at y
        # every surviving D-proof is high and A stays zero.
        @lru_cache(None)
        def survives(x, rounds):
            if not test(x)[0]:
                return False
            if not rounds:
                return True
            if not survives(x, rounds-1):
                return False
            hit_bits = sum(i for i in bits if x & i and not survives(x ^ i, rounds-1))
            return not test(hit_bits)[1]

        assert test(y) == (True, True, False)
        forced = sum(i for i in bits if not test(y ^ i)[0])
        assert forced == 1 << s and not test(forced)[1]
        assert all(not test(y & ~raw(i))[0] for i in list(range(k))+list(range(w,w+k)))
        check(y)
        return next(j for j in range(len(bits)+1) if not survives(y, j))

    rng = Random(2031)
    for _ in range(500):
        check(rng.getrandbits(n))
    if w == 4 and r == 2:
        for word in range(1 << (4*w+1)):
            d, g, a = terminal(word)
            assert positive(word) == (a or (d and not g))
        print('logical words', 1 << (4*w+1))
    if r == 2:
        stats = profile(src, D, lambda p: not terminal(encode(p))[1])
        assert stats[left][:2] == stats[right][:2] == (comb(w, k), w)
        assert stats[join] == (1, 1, 1)
        assert sum(v[2] for v in stats.values()) == 1
        assert decide(src, stats, w)[0] == 1
        print('binary producer', len(src.gates), 'crucial product', stats[join],
              'child counts', stats[left][:2], stats[right][:2])
    if 2*k*r <= 14:
        observed = depth()
        assert observed == 2*k*(r-1)+1
        print('w', w, 'r', r, 'depth', observed)


if __name__ == '__main__':
    for params in [(4, 2), (4, 3), (6, 2)]:
        make(*params)
