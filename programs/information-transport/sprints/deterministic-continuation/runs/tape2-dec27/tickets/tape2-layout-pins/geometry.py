"""Finite distribution and scan accounting for the probe geometry."""
from itertools import combinations

# Columns are low consecutive x. The highest full w group is constant.
def mul(x, y, f, mod):
    v = 0
    for _ in range(f):
        if y & 1:
            v ^= x
        x <<= 1
        if x >> f:
            x ^= mod
        y >>= 1
    return v


def blocks():
    checked = 0
    for f, mod in [(1, 3), (2, 7), (3, 11), (4, 19)]:
        q = 1 << f
        for tail in range(f):
            # Vary the next-to-last full coefficient in a list of
            # three full coefficients and one possible partial one.
            for const in range(q):
                counts = [0]*(q*q)
                for a in range(q):
                    for b in range(1 << tail):
                        for x in range(q):
                            y = (b << (f-tail)) if tail else 0
                            for part in [a, const ^ 1, const]:
                                y = mul(x, y, f, mod) ^ part
                            counts[x*q+y] += 1
                assert all(c == 1 << tail for c in counts[q:])
                assert counts[const] == q << tail
                assert sum(counts[:q]) == q << tail
                checked += 1
    print("balanced full blocks", checked)


def unions():
    # Alternating halves of a period need not have the same
    # distribution. Charge an edge block at both ends of each interval.
    period = [0, 2, 0, 3]
    full = period*5
    tests = 0
    for u in range(1, 4):
        for splits in combinations(range(len(full)+1), 2*u):
            chosen = []
            for a, b in zip(splits[::2], splits[1::2]):
                chosen.extend(full[a:b])
            for missing in [(2,), (3,), (2, 3)]:
                bad = sum(x in missing for x in chosen)
                assert bad*4 >= (len(chosen)-2*u*len(period))*len(missing)
                tests += 1
    print("interval and mask choices", tests)


def movement():
    # Threshold scale checks, including rounding to a power of two.
    margins = 0
    for l in (512, 1024, 2048):
        for numerator in (2, 3):
            s = numerator << (l-1)
            z = s*l
            q = 1 << ((z.bit_length()-1-4)//2)
            assert q*q*64 > z >= 16*q*q
            for n in (9*l, 15*l, 33*l):
                m = 1 << (n-4)
                assert q**3*1024 < m
                assert 2*(16384*z+q*q+1) < m
                # Deduplicated schedules are strictly sublinear in the word.
                t = 4*(16384*z+q*q+1+8*z+1)
                assert t*n < m and t*t*n < m
                margins += 1
    print("integral margins", margins)


if __name__ == "__main__":
    blocks()
    unions()
    movement()
