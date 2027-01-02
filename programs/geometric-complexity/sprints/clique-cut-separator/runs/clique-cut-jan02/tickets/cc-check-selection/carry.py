"""A common threshold realizes whole signed fields with at most 2*d words."""
from itertools import product


def realize(bits, scale, p, v):
    # All lengths below are integers in units of 1/scale.
    d = len(bits)
    ends = set(p) | {scale}
    equal_ones = []
    for i, bit in enumerate(bits):
        lo, hi = (0, p[i]) if bit else (p[i], scale)
        assert abs(v[i]) <= hi-lo
        assert (hi-lo + v[i]) % 2 == 0
        end = lo + (hi-lo + v[i])//2
        equal_ones.append((lo, end))
        ends.add(end)
    assert min(ends) == 0 and max(ends) == scale
    ends = sorted(ends)
    assert len(ends)-1 <= 2*d
    for u, stop in zip(ends, ends[1:]):
        c = [int(u < prob) for prob in p]
        pos, neg = c[d] << d, 0
        for i, bit in enumerate(bits):
            step = bit + c[i] - 2*c[i+1]
            lo, end = equal_ones[i]
            assert -1 <= step <= 1
            assert not lo <= u < end or step == 0
            if step > 0 or lo <= u < end:
                pos |= 1 << i
            if step < 0 or lo <= u < end:
                neg |= 1 << i
        yield stop-u, pos, neg


def check(n, d):
    bits = [(n >> i) & 1 for i in range(d)]
    scale = 8 << d
    base = [(scale >> i)*(n % (1 << i)) for i in range(d+1)]
    # Test the largest radius allowed by the stated fourfold margin.
    a = min(min(y, scale-y) for y in base[1:])//4
    assert 0 < a <= scale//8
    size = count = 0
    for moves in product((-a, a), repeat=2*d-1):
        t = (0,) + moves[:d]
        v = (0,) + moves[d:]
        p = [y + z for y, z in zip(base, t)]
        law = list(realize(bits, scale, p, v))
        assert sum(k for k, _, _ in law) == scale
        plus, minus = [0]*(d+1), [0]*(d+1)
        for k, pos, neg in law:
            assert 0 <= neg < 1 << d and pos - neg == n and pos < 2 << d
            for i in range(d+1):
                plus[i] += k*((pos >> i) & 1)
                minus[i] += k*((neg >> i) & 1)
        for i in range(d):
            assert plus[i] + minus[i] == scale + v[i]
            assert plus[i] - minus[i] == t[i] - 2*t[i+1]
        assert plus[d] == p[d] and minus[d] == 0
        # A single scalar that distinguishes all raw names.
        scalar = sum(k*((pos << (d+1)) + neg) for k, pos, neg in law)
        assert scalar == sum(((x << (d+1)) + y) << i
                             for i, (x, y) in enumerate(zip(plus, minus)))
        count += 1
        size = max(size, len(law))
    return count, size


if __name__ == "__main__":
    checks = [check(n, d) for d in range(1, 7) for n in range(1, 1 << d, 2)]
    print("signed field laws", sum(k for k, _ in checks),
          "max supporting intervals", max(s for _, s in checks))
