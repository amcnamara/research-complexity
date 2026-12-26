"""Finite tests of the signed extensions. No size lower bounds by computation."""
from functools import cache
from itertools import permutations, product


def submasks(lo, hi):
    assert lo & hi == lo
    v = hi ^ lo
    u = v
    while True:
        yield lo | u
        if not u:
            return
        u = (u-1) & v


def bits(n):
    return range(1 << n)


def boxes(n):
    return [(lo, hi) for hi in bits(n) for lo in submasks(0, hi)]


def matches(m):
    return [sum(1 << (m*i+j) for i, j in enumerate(p))
            for p in permutations(range(m))]


# Color classes are nonempty bit masks. Include noninjective maps, which
# must not certify an impossible universal claim by themselves.
@cache
def partitions(n, k):
    out = set()
    for colors in product(range(k), repeat=n):
        masks = tuple(sum(1 << i for i, col in enumerate(colors) if col == c)
                      for c in range(k))
        if all(masks):
            out.add(tuple(sorted(masks)))
    return out


@cache
def parity(mask, a, z):
    if not mask:
        return (True, False)
    i = mask & -mask
    e, o = parity(mask ^ i, a, z)
    return (bool((z & i and e) or (a & i and o)),
            bool((z & i and o) or (a & i and e)))


@cache
def fills(n, k, a, z):
    """Pairs of positive masks after the omission parity additions."""
    out = []
    for partition in partitions(n, k):
        if any((c & ~(a | z)).bit_count() > 1 for c in partition):
            continue
        tests = []
        for votes in product(range(2), repeat=k):
            aa, zz = a, z
            for c, vote in zip(partition, votes):
                for i in range(n):
                    b = 1 << i
                    if not c & b:
                        continue
                    p = parity(c ^ b, a, z)
                    if p[vote]:
                        zz |= b
                    if p[1-vote]:
                        aa |= b
            tests.append((aa, zz))
        out.append(tests)
    return out


def coverage():
    count = collisions = 0
    for n in range(1, 6):
        full = (1 << n)-1
        for lo, hi in boxes(n):
            words = list(submasks(lo, hi))
            for k in range(1, min(3, n)+1):
                rows = fills(n, k, lo, full ^ hi)
                assert bool(rows) == ((lo ^ hi).bit_count() <= k)
                for tests in rows:
                    for w in words:
                        assert (w, full ^ w) in tests
                    for a, z in tests:
                        assert a | z == full and lo & a == lo and not (full ^ hi) & ~z
                        collisions += bool(a & z)
                        count += 1
    return count, collisions


# All switch boxes for m = u = 2. A mask value in 0..15 represents four
# edge positions or the two rows followed by the two columns of Z.
N = 15
PERMS = matches(2)


@cache
def upper(x, z):
    q = z.bit_count() >= 3
    rows = (z & 3).bit_count()
    columns = (z >> 2).bit_count()
    bad = any(z >> i & 1 and x >> (2*i+j) & 1
              and (z & ~(4 << j)).bit_count() >= 3
              for i, j in product(range(2), repeat=2))
    s = z.bit_count() >= 4 or (q and (rows > 2 or columns >= 2 or bad))
    return q, s


@cache
def phase(x, y, z):
    if y.bit_count() < 3:
        return 1 if (x & y) in PERMS else 0
    q, s = upper(x, z)
    return 4 if s else (3 if q else 2)


@cache
def choices(i):
    return tuple(submasks(*i))


def possible(x, y, z):
    return frozenset(phase(a, b, c) for a in choices(x) for b in choices(y)
                     for c in choices(z))


# Positive test for failure of a permutation certificate on dual rails.
# On a collision outside the code, the added OR can only help acceptance.
def no_perm(a, z, forbidden):
    return bool(a & z) or a not in PERMS or bool(a & forbidden)


def no_hall(a, z, forced):
    q, s = upper(forced, a)
    return bool(a & z) or not q or s


@cache
def block(test, a, z, data, k):
    return any(all(test(v, w, data) for v, w in row)
               for row in fills(4, k, a, z))


@cache
def subset_dp(y1, y0, x0):
    free = {0}
    for i in range(2):
        nxt = set()
        for j in range(2):
            if (x0 | y0) & (1 << (2*i+j)) or y1 & (1 << (2*i+1-j)):
                continue
            nxt.update(w | (1 << j) for w in free if not w & (1 << j))
        free = nxt
    return 3 not in free


def tests(x, y, z, k):
    x1, x0 = x
    y1, y0 = y
    z1, z0 = z
    no_l = block(no_perm, y1, y0, x0, k)
    no_r = (N ^ y0).bit_count() < 3 or block(no_hall, z1, z0, x1, k)
    q, s = upper(x1, z1)
    p = (N ^ y0).bit_count() >= 3 or (N & ~(x0 | y0)) in PERMS
    bottom = []
    for l0, r1 in product(range(2), repeat=2):
        t = (N ^ y0).bit_count() >= 3 or (p and not l0)
        bottom.append(not t or ((s or (q and r1)) and (no_l or l0)))
    return no_l, no_r, tuple(map(bool, bottom))


def base(phases, l, r):
    return {((0, a, 1, 1+b, 2)[p])
            for p in phases for a in submasks(*l) for b in submasks(*r)}


def endpoint(x, hi):
    return (x[hi], N ^ x[1-hi])


def local():
    count = sides = 0
    states, stages = set(), set()
    for x, y, z in product(boxes(4), repeat=3):
        ph = possible(x, y, z)
        stages.add(ph)
        # For the greatest extension use the lower representation.
        # For the other test evaluate the same positive formula above the code.
        k = max(1, (y[0] ^ y[1]).bit_count(), (z[0] ^ z[1]).bit_count())
        a, b, c = (endpoint(i, 0) for i in (x, y, z))
        lower = tests(a, b, c, k)
        assert lower[:2] == (1 not in ph, 3 not in ph)
        assert subset_dp(*b, a[1]) == (1 not in ph)
        higher = tests(*(endpoint(i, 1) for i in (x, y, z)), k)
        if ph == {1}:
            assert not higher[0]
        if ph == {3}:
            assert not higher[1]
        states.add((tuple(sorted(ph)), lower, higher))
        count += 1
    for pp, lower, higher in states:
        for l, r in product(boxes(1), repeat=2):
            vals = base(pp, l, r)
            assert lower[2][2*(1-l[1])+r[0]] == (1 not in vals)
            # Higher must be true if some even word is possible.
            assert higher[2][2*(1-l[0])+r[1]] == (vals != {1})
            sides += 1
    return (count, len(states), sides), stages


def nested(stages):
    # Work with the actual sets of lengths, including missing intermediate
    # lengths. Deduplicate by endpoints and whether any odd/even occurs.
    def summary(seq):
        return min(seq), max(seq), any(t % 2 == 0 for t in seq), any(t % 2 for t in seq)
    states = {summary(base(p, l, r)) for p in stages for l, r in product(boxes(1), repeat=2)}
    counts = []
    for d in (2, 4, 8, 16):
        nxt = set()
        for ph, a, b in product(stages, states, states):
            mn = min((0, a[0], d, d+b[0], 2*d)[p] for p in ph)
            mx = max((0, a[1], d, d+b[1], 2*d)[p] for p in ph)
            even = (not ph.issubset({1, 3}) or (1 in ph and a[2]) or (3 in ph and b[2]))
            odd = (1 in ph and a[3]) or (3 in ph and b[3])
            assert even == (mn < mx or mn % 2 == 0)
            assert not (mn % 2 and mx % 2 and mn != mx)
            if not even:
                assert (ph == {1} and not a[2]) or (ph == {3} and not b[2])
            nxt.add((mn, mx, even, odd))
        states = nxt
        counts.append(len(states))
    return counts


def packing():
    # Two diagonal squares of side two in a side-five bottom switch.
    # Directly enumerate Y completions and compare with the two small factors.
    ms = matches(5)
    def diag(v, i):
        return sum(1 << (5*(i+a)+i+b) for a, b in product(range(2), repeat=2)
                   if v & (1 << (2*a+b)))
    spare = 1 << 24
    box = list(submasks(spare, diag(15, 0) | diag(15, 2) | spare))
    def fail(a):
        return all(w & a for w in PERMS)
    values = []
    for a, b in product(bits(4), repeat=2):
        absent = diag(a, 0) | diag(b, 2)
        ok = not any(y in ms and not y & absent for y in box)
        assert ok == bool(fail(a) or fail(b))
        values.append(ok)
    # Verify the ancestor exposure toggle with one hole and fixed Z.
    for v, w in product(values, repeat=2):
        a = PERMS[0]
        phases = possible((0, N), (a, a | 2), (7, 7))
        assert 1 in phases and 3 in phases
        assert all((True, v, True, w, True)[p] for p in phases) == (v and w)
    return len(values), len(values)**2


if __name__ == "__main__":
    print("parity trials, extras", coverage())
    results, switches = local()
    print("switch boxes, states, base tests", results)
    print("nested summaries", nested(switches))
    print("packing tests", packing())
