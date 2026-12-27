"""Degree certificates on selector layers and on the disjoint quadratic control."""
from itertools import product
from random import Random


def mul(a, b):
    result = set()
    for u in a:
        for v in b:
            result.symmetric_difference_update([u | v])
    return result


def derivative(support, mask):
    return {u ^ mask for u in support if u & mask == mask}


def degree(support):
    return max((u.bit_count() for u in support), default=0)


def high(m, split):
    """Data a,b,c,d in successive nibbles, followed by the selector bits."""
    cuts = [0] + [i for i in range(1, m) if split >> (i - 1) & 1] + [m]
    p, want, mask, rem = {0}, 0, 0, 0
    for j, (u, v) in enumerate(zip(cuts, cuts[1:])):
        first = sum(3 << (4*i) for i in range(u, v))
        second = first << 2
        selector = 1 << (4*m+j)
        remove = 4 << (4*u)
        p = mul(p, {selector | first, selector | second})
        want |= first | selector
        mask |= remove | selector
        rem |= second ^ remove
    return p, mask, rem, want


def check(m, split, rng):
    p, mask, rem, want = high(m, split)
    b = split.bit_count() + 1
    d = 2*m + b
    assert len(p) == 1 << b and degree(p) == d and mask.bit_count() == 2*b
    assert derivative(p, mask) == {rem}
    assert [a for a in p if not a & rem] == [want]
    assert (want | rem).bit_count() == 4*m
    assert degree(mul(p, {rem})) == 4*m
    # Repeated lower-layer perturbations. Check the complete product,
    # not only the two leading terms.
    for _ in range(4):
        f = p.copy()
        for _ in range(50):
            u = rng.getrandbits(4*m + b)
            if u.bit_count() < d:
                f.symmetric_difference_update([u])
        result = mul(f, derivative(f, mask))
        assert {u for u in result if u.bit_count() >= 4*m} == {want | rem}


def quadratic(m):
    q = {0}
    mask = 0
    for i in range(m):
        q = mul(q, {3 << (4*i), 12 << (4*i)})
        mask |= 1 << (4*i)
    assert degree(mul(q, derivative(q, mask))) == 3*m


def triple(m):
    def evaluate(x):
        return int(all(((x >> (4*i) & 3) == 3) ^ ((x >> (4*i) & 12) == 12)
                       for i in range(m)))
    u = sum(1 << (4*i) for i in range(m))
    v = u << 1
    assert [x for x in range(1 << (4*m)) if evaluate(x) and evaluate(x ^ u)
            and evaluate(x ^ v)] == [u * 12]


if __name__ == "__main__":
    rng = Random(276)
    tests = 0
    for m in range(1, 11):
        for split in range(1 << (m - 1)):
            check(m, split, rng)
            tests += 1
        quadratic(m)
        if m <= 4:
            triple(m)
    print(tests, "compositions,", 4*tests, "perturbations, 10 quadratic and 4 triple tests passed")
