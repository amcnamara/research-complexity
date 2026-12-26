"""Small exhaustive tests for the monotone controls. Uses integer counts only."""
from itertools import product
from math import comb


def at_least(n, cut):
    """Positive lex comparator, least significant bit processed first."""
    if cut <= 0 or cut >= 2**n:
        return (lambda x: int(cut <= 0)), 0
    bottom = (cut & -cut).bit_length() - 1

    def test(x):
        acc = (x >> bottom) & 1
        for i in range(bottom + 1, n):
            bit = (x >> i) & 1
            acc = bit & acc if (cut >> i) & 1 else bit | acc
        return acc

    return test, n-1-bottom


def pairs(k, x):
    hit = any((x >> (2*i)) & 3 == 3 for i in range(k // 2))
    return int(hit and (k % 2 == 0 or (x >> (k-1)) & 1))


def heavier(k, x, block):
    left = k % block
    if x & ((1 << left)-1) != (1 << left)-1:
        return 0
    return int(all(((x >> i) & ((1 << block)-1)).bit_count() >= block//2
                   for i in range(left, k, block)))


def switched(k, x, block=2):
    mask = (1 << (k-2))-1
    y, u, v = x & mask, x >> (k-2) & 1, x >> (k-1)
    return (u & (v | heavier(k-2, y, block))) | (v & (1-heavier(k-2, y ^ mask, block)))


def monotone_essential(n, values):
    for i in range(n):
        step = 1 << i
        diffs = {values[x | step] - values[x] for x in range(1 << n) if not x & step}
        assert 1 in diffs and diffs <= {0, 1}


def check_density(n, ell, core):
    k = n - 2*ell
    small = (1 << ell)-1
    tail = (1 << k)-1
    rows = []
    for x in range(1 << n):
        p = int(x >> (ell+k) == small)
        q = int((x >> k) & small != 0)
        rows.append((p, q, core(k, x & tail)))
    base = sum(p & (q | h) for p, q, h in rows)
    free = [i for i, (p, q, h) in enumerate(rows) if not p and q]
    floor = 1 << (n-ell)
    tested = 0
    for count in range(floor, (1 << n) - floor + 1):
        extra = count - base
        assert 0 <= extra <= len(free)
        cutoff = free[-extra] if extra else 1 << n
        lex, gates = at_least(n, cutoff)
        if core is pairs:
            assert 2*(ell-1) + gates + (k-1) + 4 <= 2*n
        values = [(p & (q | h)) | (q & lex(i))
                  for i, (p, q, h) in enumerate(rows)]
        assert sum(values) == count
        assert values[small << (ell+k): (small << (ell+k)) + (1 << k)] == [
            core(k, y) for y in range(1 << k)]
        monotone_essential(n, values)
        tested += 1
    return tested


def test_block(k, block):
    vals = [heavier(k, x, block) for x in range(1 << k)]
    monotone_essential(k, vals)
    alternating = sum(v * (-1)**x.bit_count() for x, v in enumerate(vals))
    mins = sum(v and all(not vals[x ^ (1 << i)] for i in range(k) if (x >> i) & 1)
               for x, v in enumerate(vals))
    assert abs(alternating) == comb(block-1, block//2-1)**(k//block)
    assert mins == comb(block, block//2)**(k//block)
    switched_vals = [switched(k+2, x, block) for x in range(1 << (k+2))]
    monotone_essential(k+2, switched_vals)
    assert switched_vals[1 << k:2 << k] == vals
    assert switched_vals[2 << k:3 << k] == [1-v for v in reversed(vals)]


def test_price(d):
    # Residual D on d pairs, fixing any number of paid AND outputs to zero.
    for p in range(d+1):
        atoms = set()
        for choices in product((0, 1), repeat=d-p):
            # For each unpriced pair require x=0, or x=1 and y=0.
            points = set()
            for x in range(1 << d):
                for y in range(1 << d):
                    if x & y & ((1 << p)-1):
                        continue
                    if all(((x >> i) & 1) == c and not (c and (y >> i) & 1)
                           for i, c in enumerate(choices, p)):
                        points.add((x, y))
            assert points and atoms.isdisjoint(points)
            atoms.update(points)
        assert atoms == {(x, y) for x in range(1 << d) for y in range(1 << d)
                         if not x & y}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in range(1, 10):
        for c in range((1 << n) + 1):
            lex, cost = at_least(n, c)
            assert cost <= n-1
            assert all(lex(x) == (x >= c) for x in range(1 << n))
    for core, minimum in [(pairs, 2), (switched, 4)]:
        total = sum(check_density(n, ell, core) for n in range(4, 10)
                    for ell in range(1, 4) if n-2*ell >= minimum)
        print(core.__name__, total, "density instances")
    for block in [2, 4, 6]:
        for k in range(block, 11):
            test_block(k, block)
    for d in range(1, 6):
        test_price(d)
    assert comb(127, 63) > 2**123
    print("all thresholds, block products and paid-pair partitions passed")
