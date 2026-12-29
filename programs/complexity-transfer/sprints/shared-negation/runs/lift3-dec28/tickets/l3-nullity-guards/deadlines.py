"""Integer controls for the deadline circuit and residue sharing."""
from itertools import product


def forced(bit, nullity, h, w, b):
    if h < 0:
        return 0
    if bit and h-w <= nullity <= min(h, h-w+b):
        return 1
    if not bit and nullity <= h:
        return 0
    return None


def grid_tests():
    checks = leaks = off = 0
    for g in (16, 17, 19, 20, 31, 32, 33, 63, 64, 127):
        a = 2*g
        for b in {4, g//4, max(4, g//8)}:
            delta = (g-b)//2
            w = g-1-delta
            grid = list(range(0, a+g+w+b, b))
            for cap in (a-g, a, a+g, 2*a):
                for inc in {0, 1, (g-1)//2, g-2, g-1}:
                    y = a+inc
                    for r in range(min(y, cap)+1):
                        for f in (0, 1):
                            if f and not r or not f and r == cap:
                                continue
                            d, u = y-r, cap-r-1+f
                            assert u >= 0
                            # Use the worst value of every unforced output.
                            and_suffix = True
                            actual = False
                            weak = False
                            for i in reversed(grid):
                                x = forced(f, d, i+delta, w, b)
                                z = forced(1-f, u, i+cap-a, w, b)
                                off += (x is None) + (z is None)
                                x = (1-f) if x is None else x
                                z = f if z is None else z
                                and_suffix = and_suffix and not z
                                actual |= bool(x and and_suffix)
                                weak |= bool(x and not z)
                            assert actual == f
                            checks += 1
                            leaks += weak != f
    assert leaks > 0
    print("worst completions", checks, off, leaks)


def tails():
    count = 0
    for g in range(16, 161):
        for b in {4, g//4, max(4, g//8)}:
            w = g-1-(g-b)//2
            for c in {4, g//4, max(4, g//8)}:
                for z in range(w+2*c+1):
                    neg, pos = w+2*c-z, max(0, b+2*c-z)
                    assert 0 <= pos <= neg
                    assert w+2*c <= g+g//2-1
                    for h in (0, 1, w, w+c-z, w+c-z+1, w+c-1, w+c, w+c+1, 2*g):
                        if h < 0:
                            continue
                        low = max(0, h-w-c)
                        last = max(0, h-w-c+z)
                        assert 0 <= last-low <= z
                        assert last + neg >= h+c
                        assert last + pos >= h-w+b+c
                        assert low == 0 or low+c <= h-w
                        assert (g-1)+z+1+2*c <= 3*g
                        count += 1
    print("suffix tradeoff", count)


def residues():
    checks = wrap = 0
    for g in range(2, 8):
        n = 2*g+1
        for y in range(g, 2*g):
            for a, before, bit in product(range(g, 2*g), range(y+1), (0, 1)):
                if before+bit > y:
                    continue

                def live(s):
                    return {w for w in range(a+1) if w <= s and a-w <= y-s}

                old, new = live(before), live(before+bit)
                for rem in range(g):
                    src = [w for w in old if w % g == (rem-1) % g]
                    dst = [w for w in new if w % g == rem]
                    assert len(dst) <= 1 and len(src) <= 1
                    take = bit and any(w and w-1 in old for w in dst)
                    skip = any(w in old for w in dst)
                    if take:
                        assert src == [dst[0]-1]
                        wrap += rem == 0
                    if skip:
                        assert dst == [w for w in old if w % g == rem]
                    assert not dst or take or skip
                    checks += 1
                assert y < n
    assert wrap
    print("residue transitions", checks, wrap)


if __name__ == "__main__":
    grid_tests()
    tails()
    residues()
