"""Local edge choices and common-law budgets. No membership computations."""
from itertools import product
from math import isqrt


def local():
    w, b, r = 11, 4, 2
    # Edge e joins e-1 to e. Exterior also includes the two endpoint cells.
    bands = [set(range(1, b + 1)), set(range(w - b, w))]
    eligible = [s for mask in range(1 << b)
                if len(s := {1 + x for x in range(b) if mask >> x & 1}) <= b // 2]
    right = [{w - e for e in s} for s in eligible]
    windows = fringe = sharp = 0
    for mask in range(1 << (w - 1)):
        late = {x for x in range(1, w) if mask >> (x - 1) & 1}
        if len(late) < b // 2:
            for left_read, right_read in product(eligible, right):
                unavailable = late | left_read | right_read
                x, y = [min(s - unavailable) for s in bands]
                assert x <= b < w - b <= y
                windows += 1
        # This tests only internal low edges, so the two endpoints are free.
        low = sorted(set(range(1, w)) - late)
        middle = set(range(low[0], low[-1])) if len(low) >= 2 else set()
        charged = {x for x in range(1, w - 1) if {x, x + 1} <= late}
        exterior = set(range(w)) - middle
        for marks in range(1 << w):
            changed = {x for x in range(w) if marks >> x & 1}
            if len(changed & charged) < r:
                count = len(exterior & changed)
                assert count <= r + 3
                sharp += count == r + 3
                fringe += 1
    assert sharp
    print("joint bands, sparse exteriors, tight", windows, fringe, sharp)


def budgets():
    cases = entries = 0
    for n, degree in [(2048, 9), (6144, 12), (12288, 20)]:
        # Form exactly floor(N^(1/degree)) even off integral powers.
        lo = 1 << (n // degree)
        hi = 2 * lo
        while hi > lo + 1:
            mid = (hi + lo) // 2
            if mid ** degree <= 1 << n:
                lo = mid
            else:
                hi = mid
        z = lo * (lo - 1).bit_length()
        q = 1 << ((z.bit_length() - 1) // 2 - 8)
        B = 1 << (n - 1)
        C = 256
        maximum = isqrt(q * q // n)
        for t in sorted({maximum, maximum - 1, maximum // 2, C**13,
                         (2*C)**13 - 1, (2*C)**13, (3*C)**13}):
            if t > maximum:
                continue
            H = q * (q // t)
            assert n * t <= 2 * H
            logt = (2*t - 1).bit_length()
            loss = side = count = 0
            for i in range(1, n + 1):
                j = C * i
                if j**13 > t:
                    break
                W = q * q // j**8
                V = j**3 * W
                R = B*t // j**12
                a = H // (n*j**3)
                b = W // j**2
                u = 32 * H // j**3
                r = H // (j**3 * logt)
                goal = (B + j*j - 1) // (j*j)
                assert 1 < min(a, b, u, r) and H <= V
                assert (b//2)*(u-1)*goal >= V*(B*H//j**10)
                assert r <= W and (W//r + 1).bit_length() <= 5*logt
                assert i * u <= 32*H//(C*C*i*i)
                side += 3*4*degree*V
                # Upper estimates with ceiling slack for nonuniform grids.
                crossing = 4*R//W + 1
                loss += (4*(2*b*B + R*H + 2*B)//W + 1 + 2*H
                         + 2*V + goal + 2*V + (crossing+1)*V//a
                         + 2*V*R//(b*a) + 128*(z+q*(crossing+1+B//V)))
                count += 1
            assert side*8 < q*q and 4*loss < B
            entries += count
            cases += 1
    assert cases and entries
    print("schedules, included indices", cases, entries)


if __name__ == "__main__":
    local()
    budgets()
