"""Finite controls for the radius threshold, signed replay and center lists."""
from itertools import product
from math import isqrt


def paths(n, end):
    for moves in product((-1, 0, 1), repeat=n):
        pos = [0]
        for d in moves:
            pos.append(pos[-1]+d)
            if not 0 <= pos[-1] <= end:
                break
        else:
            yield pos


def test(path, width):
    block = [x//width for x in path]
    center = block[0]
    loc = []
    shift = []
    for t, (old, new) in enumerate(zip(block, block[1:]), 1):
        assert abs(old-center) <= 1
        loc.append(center)
        if t == len(block)-1:
            break
        if new > center+1:
            assert (old, new) == (center+1, center+2)
            center += 1
            shift.append(t)
        elif new < center-1:
            assert (old, new) == (center-1, center-2)
            center -= 1
            shift.append(t)
    # A shift passes through one of two particular physical cuts.
    for i in set(loc):
        found = [t for t in shift if i in {loc[t-1], loc[t]}]
        assert all(i-1 <= block[t-1] <= i+1 or i-1 <= block[t] <= i+1
                   for t in found)
        assert all(min(block[t-1], block[t]) >= i-2 and
                   max(block[t-1], block[t]) <= i+2 for t in found)
    pieces = []
    for l, r in zip([0]+shift, shift+[len(path)-1]):
        assert l < r and loc[l:r] == [loc[l]]*(r-l)
        pieces.append((loc[l], list(range(l, r))))
    count = moved = 0
    for sign in (1, -1):
        ext = sign*path[0]
        for p in path[1:]:
            ext = max(ext, sign*p)
            if ext-sign*p > width:
                break
        else:
            assert all(sign*(b-a) > 0 for a, b in zip(loc, loc[1:]) if a != b)
            tape = [j for _, ids in sorted(pieces) for j in ids[::sign]]
            assert tape[::sign] == list(range(len(path)-1))
            count += 1
            moved += int(len(pieces) > 1)
    return count, moved


def budget():
    seen = set()
    count = 0
    for m in (*range(128, 9000), *(2**i for i in range(14, 49))):
        ell = (m+1).bit_length()
        g = isqrt(isqrt((m+2)*ell-1))+1
        r = 1 << (ell.bit_length()-1)
        if g**3 >= m:
            continue
        for R in {0, 1, ell**3, ell**3+1, g**3-1, g**3, g**3+1, m+1}:
            if R > m+1:
                continue
            n = 1 << (max(1, min(R, g**3)).bit_length()-1)
            t = 1 << ((m//n).bit_length()-1)
            low, high = -1, g
            while high-low > 1:
                mid = (low+high)//2
                if mid**3 >= R:
                    high = mid
                else:
                    low = mid
            z = high
            assert z**3 <= 16*n and n-1 <= R
            assert m < 2*t*n <= 2*m and 4*n*t*r > m*ell
            assert 2*r+1 <= 3*ell
            h = max(ell, z)
            assert R > g**3 or max(1, R) <= h**3
            N = (1 << (3*h))+m
            assert N-(1 << (N.bit_length()-1)) == m
            seen.add((m, h))
            count += 1
    return count, len(seen)


if __name__ == "__main__":
    trials = ok = moved = 0
    for p in paths(8, 6):
        for w in (1, 2, 3):
            for a, b in ((0, 8), (1, 7), (3, 8), (0, 3), (5, 8)):
                # Late starts also exercise a reset inside a physical block.
                n, shifts = test(p[a:b+1], w)
                ok += n
                moved += shifts
                trials += 1
    assert ok > moved > 0
    print(trials, "pieces tested,", ok, "legal signs,", moved, "with shifts")
    print(*budget(), "scales and distinct typed lengths")
