"""Exact endpoint, grid, and unrestricted mask checks. No floating
arithmetic is used in assertions. The mask example tests the last
conversion with a small signed distribution on legal local words.
"""
from fractions import Fraction as F
from math import comb, prod

A = 4096


def grid(h, t):
    # Upper enclosure for the sum, rounding each term UP in units of
    # 2^-96. The extrapolation point in grid coordinates is -1/t.
    x = [j+(A*j*j)//h for j in range(h+1)]
    scale = 1 << 96
    common = prod(t*v+1 for v in x)
    total = 0
    for i, xi in enumerate(x):
        bottom = t**h * (t*xi+1) * prod(abs(v-xi) for v in x if v != xi)
        total += (scale*common+bottom-1)//bottom
        if i:
            assert h*xi >= A*i*i
            assert h*(xi-x[i-1]) >= A*(2*i-1)
    assert total**128 <= scale**128 << h
    for j in range(12):
        first = ((1 << j)*h)//A+1
        last = ((2 << j)*h)//A
        assert last-first+1 <= first
    print("grid degree", h, "shift", F(1,t), "ceil to millionths",
          (total*10**6+scale-1)//scale)


def terminal(n):
    # Signed atom masses grouped by the actual population.
    d = F(1, 2**n)
    u = n+d
    rows = []
    for s in range(2*n+1):
        rows.append(prod((u-j)/(s-j) for j in range(2*n+1) if j != s))
    assert sum(rows) == 1
    assert all(sum(v*comb(s,k) for s,v in enumerate(rows))
               == prod((u-j)/(j+1) for j in range(k)) for k in range(2*n+1))
    assert sum(abs(v-int(s==n)) for s,v in enumerate(rows)) <= 8*n*d


def floors():
    for n in (2**24, 2**24+1, 64*64*4097-1, 64*64*4097, 2**25, 2**40+111):
        M = 1 << (8*n-1).bit_length()
        D = n//(64*(A+1))
        q = D//8
        assert D >= 63 and q >= 7 and D+q <= n-1
        assert 20*D*(A+1) <= n//2
        assert 2*n <= M//4 and 2*n+1 < M//2
        assert 64*3*M < D*(1 << 32)
        assert (8*n).bit_length()+566*D < n
        assert 249*D*2 >= q
        print("n,D,q,first above quarter", n, D, q, 2*n+1 > M//4)


def masks():
    # a,b enter a switch. c,d are its outputs, y is the target for c
    # and the last observation is a copy. Use signed mass 9/8,-1/8.
    q, r = 4, 6
    raw = [0]*(1 << r)
    raw[0], raw[-1] = 9, -1
    chars = [sum(v*(-1)**((x & k).bit_count()) for x,v in enumerate(raw))
             if k.bit_count() <= q else 0 for k in range(1 << r)]
    assert all(c*c <= 64 << k.bit_count() for k,c in enumerate(chars))
    done = [sum(v*(-1)**((x & k).bit_count()) for k,v in enumerate(chars))
            for x in range(1 << r)]
    assert sum(done) == 8 << r
    # Lift directly to all 4096 atoms before asking for any mask.
    def xor_pairs(w):
        return sum((((w >> j) ^ (w >> (j+1))) & 1) << (j//2)
                   for j in range(0, 2*r, 2))

    law = [done[xor_pairs(w)] for w in range(1 << (2*r))]
    denominator = 8 << (2*r)
    assert sum(law) == denominator
    group = {}
    legal = peak = 0

    def check(i, used, ones, values):
        nonlocal legal, peak
        if i < 2*r:
            lo, hi = values[::2], values[1::2]
            check(i+1, used | (1 << i), ones, lo)
            check(i+1, used | (1 << i), ones | (1 << i), hi)
            check(i+1, used, ones, [a+b for a,b in zip(lo, hi)])
            return
        both = sum((used >> (2*j) & 3 == 3) << j for j in range(r))
        s = both.bit_count()
        p = used.bit_count()-2*s
        target = xor_pairs(ones) & both
        key = both, target
        if key not in group:
            group[key] = sum(v for x,v in enumerate(done) if x & both == target)
            if s <= q:
                assert group[key] == sum(v for x,v in enumerate(raw) if x & both == target) << r
        assert (values[0] << (s+p)) == group[key] << r
        if ((both & 15 == 15 and (target & 3).bit_count() != (target & 12).bit_count())
                or (both & 20 == 20 and target & 20 in (4, 16))):
            legal += 1
            assert (abs(values[0]) << (q//2+p)) <= denominator
            if s <= q:
                assert not values[0]
            peak = max(peak, abs(values[0]))

    check(0, 0, 0, law)
    assert len(group) == 3**r and peak
    print("lifted masks", 3**(2*r), "legal", legal, "peak", F(peak, denominator))


if __name__ == "__main__":
    floors()
    for h in (10, 80, 560, 630, 640):
        grid(h, 2)
    for n in range(1, 18):
        terminal(n)
    print("terminal weights checked to 17")
    masks()
