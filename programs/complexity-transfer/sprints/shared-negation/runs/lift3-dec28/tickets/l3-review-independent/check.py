"""Adverse finite controls for the promised calls and the physical count."""
from collections import Counter
from itertools import combinations
from random import Random


def closures():
    # K5 has the same four incidences and 16 ports per vertex.
    edges = list(combinations(range(5), 2))
    incident = [[k for k, e in enumerate(edges) if i in e] for i in range(5)]

    def col(i, star):
        return int(i == 0) | sum(1 << (1 + 2*k + ((star >> b) & 1))
                                 for b, k in enumerate(incident[i]))

    for row in range(1 << len(edges)):
        total = 0
        for i, at in enumerate(incident):
            star = sum(((row >> k) & 1) << b for b, k in enumerate(at))
            total ^= col(i, star)
        assert total == 1

    # Exhaust the restriction of a common table to each local star.
    allowed = 0
    for i, at in enumerate(incident):
        for pattern in range(256):
            witness = 1 | sum(((pattern >> (2*b)) & 3) << (1 + 2*k)
                              for b, k in enumerate(at))
            for star in range(16):
                parity = sum((pattern >> (2*b + ((star >> b) & 1))) & 1
                             for b in range(4)) % 2
                ok = parity == (i == 0)
                assert ((col(i, star) & witness).bit_count() % 2 == 0) == ok
                allowed += ok
    print('coherent rows, allowed local table entries', 1 << len(edges), allowed)


def tables():
    # Two copies of the target, a redundant triple and five zero columns.
    cols = (1, 1, 2, 4, 8, 6, 2, 0, 0, 0, 0, 0)
    n = len(cols)
    values = [0]
    for z in cols:
        values += [v ^ z for v in values]
    dual = {sum((((col & u).bit_count() % 2) << j) for j, col in enumerate(cols))
            for u in range(16)}
    rank = len(dual).bit_length()-1
    assert rank == 4

    for mask in range(1 << n):
        supported = [0]
        for bit in range(n):
            if mask >> bit & 1:
                supported += [x + (1 << bit) for x in supported]
        kernel = [x for x in supported if values[x] == 0]
        solutions = [x for x in supported if values[x] == 1]
        aux = [x for x in dual if not x & mask]
        w = mask.bit_count()
        d = len(kernel).bit_length()-1
        r = len({values[x] for x in supported}).bit_length()-1
        e = len(aux).bit_length()-1
        assert d+r == w and e+r == rank
        assert not solutions or len(solutions) == 1 << d
        yield w, d, r, e, kernel, solutions, aux


def images(rows):
    # Truth table of the linear tests, with earlier digits less significant.
    v = [0]
    for i in range(12):
        bit = sum(((row >> i) & 1) << k for k, row in enumerate(rows))
        v += [x ^ bit for x in v]
    return v


def low(x, m):
    return x & ((1 << m)-1)


def check_windows():
    # Small widths stress the implications without assuming majority succeeds.
    rng = Random(3641)
    n, rank = 12, 4
    draws = [images([rng.randrange(1 << n) for _ in range(24)]) for _ in range(6)]
    draws += [images([0]*24), images([1 << (i % n) for i in range(24)])]
    # On the mask of the five zero columns, the first four rows
    # distinguish the complementary space and see four of five free bits.
    paired = [(1 << x) | (1 << (7+k)) for k, x in enumerate((0, 2, 3, 4))]
    draws.append(images(paired + [1 << 11] + [0]*19))
    stats = Counter()
    for w, d, r, e, kernel, sols, aux in tables():
        for g in (1, 2, 3):
            a = w // g * g
            assert n-min(n, a+g-1) <= n-w <= n-a
            for img in draws:
                stats['tested'] += 1
                if any(x and not low(img[x], d+g) for x in kernel):
                    continue
                if any(x and not low(img[x], e+g-1) for x in aux):
                    continue
                if len({low(img[x], max(0, d-g)) for x in kernel}) != 1 << max(0, d-g):
                    continue
                stats['good'] += 1
                stats['both kernels'] += d > 0 and e > 0
                stats['short prefix'] += d > g

                # Evaluate extremal outputs as though unpromised answers
                # were unconstrained even by monotonicity. Dualization
                # reverses min and max. Include a mistaken zero-suffix test.
                result_lo = result_hi = zero_bug = unguarded = False
                for q in range(0, a+1, g):
                    T = rank-a+q+2*g
                    guard_lo = guard_hi = T > 0
                    if 0 < T <= n:
                        for j in range(T, n+1, g):
                            words = [low(img[x], j+2*g) for x in aux]
                            if words.count(0) != 1:
                                stats['untrusted auxiliary'] += 1
                                guard_lo = False
                            elif any(z and not low(z, j-1) for z in words):
                                guard_lo = guard_hi = False
                    assert guard_lo <= guard_hi
                    assert guard_lo or r+q+g < a
                    assert not guard_hi or r+q+2*g > a

                    m = q+4*g
                    assert m <= n+4*g and m-max(0, q-g) <= 5*g
                    if any(x and not low(img[x], m) for x in kernel):
                        stats['untrusted target'] += 1
                        assert not guard_hi
                        target_lo, target_hi = False, True
                    else:
                        target_lo = target_hi = any(not low(img[x], max(0, q-g))
                                                    for x in sols)
                    result_lo |= guard_lo and target_lo
                    result_hi |= guard_hi and target_hi
                    unguarded |= target_hi
                    # If zero is allowed then the auxiliary zero word always
                    # fires on a trusted call and may fire on every other call.
                    zero_bug |= T > n and target_lo
                assert result_lo == result_hi == bool(sols)
                stats['missing guard false positives'] += unguarded and not sols
                stats['zero suffix false negatives'] += bool(sols) and not zero_bug
    assert all(stats.values()) and len(stats) == 8
    print('window controls', dict(stats))


def route(n, g, weight):
    D = 1 + n//g
    h = (D-1).bit_length()
    flags = [True]
    charged = 0
    for depth in range(h):
        half = 1 << (h-depth-1)
        tests = [(2*i+1)*half*g <= weight for i in range(len(flags))]
        branch = any(live and cut for live, cut in zip(flags, tests))
        complement = not branch
        charged += 1
        flags = [live and direction for live in flags for direction in (complement, branch)]
        assert sum(flags) == 1
    assert charged == h and flags.index(True) == weight//g < D


def selector():
    tested = 0
    for n in range(1, 65):
        for g in range(1, n+1):
            for w in range(n+1):
                route(n, g, w)
                tested += 1
    for n, g in ((65536, 16), (131072, 17), (131088, 16)):
        assert n % 16 == 0 and 16 <= g <= n.bit_length()-1
        for w in sorted({0, g-1, g, g+1, n//2, n//g*g-1, n//g*g, n-1, n}):
            route(n, g, w)
            tested += 1
    print('selector checks', tested)


if __name__ == '__main__':
    closures()
    check_windows()
    selector()
