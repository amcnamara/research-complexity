"""Finite checks for the list-counting and transfer arguments. Python 3.10+."""
from itertools import product
from math import exp


def lists():
    # d=2. One bit of a mask per (address, proposed row) pair.
    plants = [sum(1 << (4*i+v) for i, v in enumerate(a))
              for a in product(range(4), repeat=4)]
    masks = range(1 << 16)
    partial = 0
    for mask in masks:
        size = mask.bit_count()
        if all(((mask >> (4*i)) & 15).bit_count() <= 1 for i in range(4)):
            partial += 1
            assert sum((p & mask) == mask for p in plants) == 4 ** (4-size)
        # Every proposed decoded list, including many conflicting replies.
        # Tail above mean at every possible positive deviation.
        hist = [0] * 5
        for p in plants:
            hist[(p & mask).bit_count()] += 1
        assert sum(i * h for i, h in enumerate(hist)) * 4 == len(plants) * size
        for r in range(1, 5):
            excess = r/4 - size/16
            if excess > 0:
                assert sum(hist[r:]) <= len(plants) * exp(-8*excess**2)
    assert partial == 625
    print("masks, plants, partial functions:", len(masks), len(plants), partial)


def shattering():
    # All set families on four points. A mask over 16 possible four-bit labels.
    count, largest = 0, 0
    for code in range(1, 1 << 16):
        family = [a for a in range(16) if code & (1 << a)]
        shattered = [u for u in range(16)
                     if len({a & u for a in family}) == 1 << u.bit_count()]
        v = max(u.bit_count() for u in shattered)
        assert len(family) <= len(shattered) <= 1 << (3*v)
        largest = max(largest, v)
        count += 1
    print("nonempty families, largest dimension:", count, largest)


def patch():
    # Count gates with explicit illustrative constants for asymptotic overhead.
    # As in ../tape-update-edits/samples.py, never materialize 2^n.
    count = 0
    for H in range(16, 21):
        for L in (2**H, 2**H - 7):
            S = 1 << L
            w, u = 1 << (3*H), L - 6*H
            D = w * (S*(L-10*H)//w)
            R = 1 << ((1024*S*H-1).bit_length())
            b = D//R
            assert R % w == D % w == 0 and b >= 1
            for n in (L+2*H+2, 2*L, 8*L, 1 << (L//2)):
                assert n*n <= S and (D-1).bit_length() <= n-1
                room = n - R.bit_length()
                lim = S*H//(64*L)
                k = lim if lim.bit_length() <= room else 1 << room
                assert k >= 1 and (2*k*R-1).bit_length() <= n
                groups = (w+u-1)//u
                core = (D+u-1)//u + groups*(1 << u) + 6*(b+k+1)
                old = core + 100*(n+w+R//w+D//w+1)
                for length in (1, w-1, w, w+1, 3*S*H-1, 3*S*H):
                    words = (length+w-1)//w
                    assert 0 <= words*w-length < w and words*w <= R
                    assert old + words*groups + 100*(n+words+1) <= S
                    count += 1
    print("patch inequalities:", count)


if __name__ == "__main__":
    lists()
    shattering()
    patch()
