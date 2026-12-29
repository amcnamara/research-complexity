"""Exhaustive small controls for the two directions of the sound-pair test."""
from functools import lru_cache
from itertools import product


def fold_checks():
    cases = 0
    for k in range(6):
        for guess, read in product(product((0, 1), repeat=k), repeat=2):
            for bit in (0, 1):
                a, b = bit, 0
                for i, u in reversed(list(zip(guess, read))):
                    a = (u & a) if i else (u | a)
                    b = (u & b) if i else (u | b)
                # The supplied tail and later reads can be arbitrary after divergence.
                assert b == (read > guess)
                assert a - b == (bit and read == guess)
                cases += 1
    return cases


def add_cut(x, y, j):
    return any(x(i) and y(j-i) for i in range(j+1))


def merge_checks():
    cases = 0
    for d in range(1, 5):
        for a in range(5*d+1):
            for b in range(a+1):
                r = b // d
                g = a >= (r+1)*d
                if a == b or a >= b+d:
                    assert g == (a > b)

                def residual(i):
                    j = i // 2
                    if i % 2:
                        return r >= j+1 or (r >= j and a >= (j+1)*d)
                    return r >= j

                for t, lo, hi in product(range(4), (0, 1), (0, 1)):
                    for j in range(2*(t+r)+3):
                        def shifted(bit):
                            return add_cut(lambda i: 2*t+bit >= i,
                                           lambda i: 2*r >= i, j)
                        val = shifted(lo) or (shifted(hi) and
                                add_cut(residual, lambda i: 2*t >= i, j))
                        assert val == (2*(r+t)+(lo or (hi and g)) >= j)
                        cases += 1
    return cases


def clipping_checks():
    # All monotone predicates on four bits. Use a signed exact-word DNF
    # with all negative literals present, even for the constant-one map.
    n, cases = 4, 0
    words = range(1 << n)
    for mask in range(1 << (1 << n)):
        good = {x for x in words if (mask >> x) & 1}
        if any((x | (1 << i)) not in good for x in good for i in range(n)):
            continue
        for x, w in product(words, range(1, n+2)):
            for j in range(n+w+2):
                @lru_cache(None)
                def cleared(c):
                    y = x & ~c
                    if y.bit_count() < j-w:
                        return False
                    if y.bit_count() >= j-c.bit_count():
                        return True
                    signs = c
                    for i in range(n):
                        bit = 1 << i
                        if not c & bit and cleared(c | bit):
                            signs |= bit
                    return any((z & y) == z and (z | signs) == (1 << n)-1
                               for z in good)

                assert cleared(0) == (x.bit_count() + w*(x in good) >= j)
                cases += 1
    return cases


if __name__ == "__main__":
    print("fold", fold_checks(), "fusion", merge_checks(), "clipping", clipping_checks())
