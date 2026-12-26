"""Independent finite controls for the mixed rule, height test and cube cap."""
from itertools import product
from functools import cache
from math import comb, prod


def tables(n):
    # All increasing truth tables at the indicated small arity.
    ans = [(0,), (1,)]
    for _ in range(n):
        ans = [x + y for x in ans for y in ans if all(i <= j for i, j in zip(x, y))]
    return ans


def increasing(f):
    return all(f[x] <= f[x ^ b] for x in range(len(f)) for b in bits(len(f)-1)
               if not x & b)


@cache
def bits(mask):
    return tuple(1 << i for i in range(mask.bit_length()) if mask & (1 << i))


@cache
def minima(f):
    return tuple(x for x, v in enumerate(f) if v and not any(f[x ^ b] for b in bits(x)))


def maxima(f):
    return tuple(len(f)-1-x for x in minima(tuple(1-y for y in reversed(f))))


def mixed():
    n = 3
    fs = tables(n)
    assert len(fs) == 20
    ordered = [(a, b) for a in fs for b in fs if all(x <= y for x, y in zip(a, b))]
    good = bad = 0
    for c, j in product(fs, repeat=2):
        neg, pos = maxima(c), minima(j)
        for a, b in ordered:
            f = tuple(a[i] if c[i] and j[i] else b[i] for i in range(1 << n))
            rewritten = tuple((b[i] and all(a[i | u] for u in pos))
                              or any(b[i & v] for v in neg) for i in range(1 << n))
            if increasing(f):
                assert f == rewritten
                good += 1
            else:
                assert f != rewritten and increasing(rewritten)
                bad += 1
    print("Three-bit C,J,A,B trials, compatible and dropped monotonicity", good, bad)


def height(g, h):
    # A directed disagreement contains the whole interval between comparable
    # endpoints, so paths along cube edges suffice.
    size = len(g)
    lengths = [0] * size
    for x in range(size):
        if g[x] and not h[x]:
            lengths[x] = 1 + max((lengths[x ^ b] for b in bits(x)), default=0)
    return max(lengths)


def levels():
    n = 4
    fs = tables(n)
    assert len(fs) == 168
    valid = decisive = 0
    for g, h in product(fs, repeat=2):
        t = max(height(g, h), height(h, g))
        xs = minima(g)
        if not xs:
            continue
        sizes = {x.bit_count() for x in xs}
        if len(sizes) != 1:
            continue
        a = sizes.pop()
        if a+t > n or any(z.bit_count() < a+t-1 for z in maxima(g)):
            continue
        valid += 1
        assert len(minima(h)) * comb(a+t, t) >= len(xs)
        assert all(z.bit_count() >= a for z in minima(h))
        for y in range(1 << n):
            if y.bit_count() == a+t and g[y]:
                assert h[y]
        decisive += t > 0
    print("Four-bit level tests, including positive heights", valid, decisive)


def arithmetic():
    # Compute both sides directly, allowing all t, even on several smaller
    # examples outside the asymptotic range.
    for ks in ((3, 3), (3, 5, 3), (5, 5, 5), (3,)*26, (5,)*42, (7,)*58,
               (7, 9)*40, (11,)*100):
        width = max(ks)//2
        d = sum(k//2 for k in ks)
        a = sum(ks) - d
        ms = [comb(k, k//2) for k in ks]
        m, target = prod(ms), 1 + prod(ms) + sum(ms)
        for n in (sum(ks)+1, 2*sum(ks)):
            w = 1
            for t in range(1, n+2):
                w += comb(n, t)
                if t <= d-width:
                    coef = comb(a+t, t)
                    minimum = (m+coef-1)//coef
                else:
                    minimum = 0
                assert (1+minimum)*w > target, (ks, n, t)
        print("Price check, blocks, data bits, price bit length", len(ks), sum(ks),
              target.bit_length())


def cubes():
    # All subcubes meeting the orientation layer at block lengths (3,3)
    # on each bank. Code the right bank in complemented variables.
    bank = []
    for state in product((-1, 0, 1), repeat=6):
        f = tuple(group.count(-1) for group in (state[:3], state[3:]))
        q = tuple(2 - group.count(1) for group in (state[:3], state[3:]))
        if any(not 0 <= cost <= size for size, cost in zip(f, q)):
            continue
        choices = prod(comb(size, cost) for size, cost in zip(f, q))
        matches = sum(all(bit == -1 or bit == val for bit, val in zip(state, word))
                      for word in product((0, 1), repeat=6)
                      if sum(word[:3]) == sum(word[3:]) == 2)
        assert choices == matches
        a = sum(q)
        e = [size - cost for size, cost in zip(f, q)]
        bank.append((sum(f), choices, a, sum(e)-max(e)))
    checks = 0
    for left, right in product(bank, repeat=2):
        n = left[0] + right[0]
        l, r = left[1], right[1]
        w = 0
        for t in range(n+2):
            w += comb(n, t)
            lower = [0, 0]
            if min(l, r) > 1:
                for i, (_, count, a, cutoff) in enumerate((left, right)):
                    if t <= cutoff:
                        b = comb(a+t, t)
                        lower[i] = (count + b - 1) // b
                    else:
                        assert count <= w * 8
            # M=9 and the largest block has 3 bits.
            assert l*r <= 8*9*(1+min(lower))*w
            checks += 1
    print("Twelve-bit cubes meeting the layer, and all tested heights", len(bank)**2,
          checks)


if __name__ == "__main__":
    assert __debug__
    mixed()
    levels()
    arithmetic()
    cubes()
