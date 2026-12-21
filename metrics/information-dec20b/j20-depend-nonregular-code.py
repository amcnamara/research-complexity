"""Rational scalar upper bound for the eight-letter mask problem."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

# Fixed-point enclosure operations in the earlier proof. No optimization.
source = Path(__file__).with_name("j20-depend-parity-interior.py")
spec = spec_from_file_location("intervals", source)
base = module_from_spec(spec)
spec.loader.exec_module(base)
I, C, S = base.I, base.C, base.S
h, log, num, rat = base.h, base.log, base.num, base.rat

c = rat(28, 100)
a = rat(21, 100)
b = rat(85, 1000)
g = (1-a-b)/6
kappa = log(g/(2*a))
mu = 2*log(g/b)
target = (2-c)*C*rat(25, 12)


def variance_coefficient(t):
    if not t.l:
        return num(0)
    p = I(t.l)
    return C/(3-log(p)+2*log((1+2*p.sqrt())/3))


def term(t, lam):
    coefficient = I(min(c.l, (t+variance_coefficient(t)).l))
    return kappa*t*t+(t-coefficient)*(h(t) if t.l or t.r <= S//4 else I(0, S))-lam*t


def verify():
    visited = 0
    # Split by the fifth largest mass in intervals of length .02.
    for i, d in enumerate([357, 342, 327, 310, 302, 302, 283, 259, 241, 227]):
        lam = rat(-d, 1000)
        stack = [(I(i*S//50, S), I(0, (i+1)*S//50))]
        while stack:
            x, y = stack.pop()
            visited += 1
            if x.r < y.l or x.l+y.l > S:
                continue
            cost = log(2/g)+lam+4*(term(x, lam)+term(y, lam)+mu*x*y)
            if cost.r < target.l:
                continue
            assert max(x.r-x.l, y.r-y.l) > S//10**10, (i, x, y)
            if x.r-x.l > y.r-y.l:
                stack.extend((v, y) for v in x.halves())
            else:
                stack.extend((x, v) for v in y.halves())
    print("scalar boxes", visited)


def witness():
    # Rim bits identify the eight legal subsets. The four-letter affine
    # normal form contains 0 and the three independent units.
    from itertools import combinations

    C8 = tuple(range(8))
    face = (0, 1, 2, 4)
    assert {a ^ b for a, b in combinations(face, 2)} == set(range(1, 7))
    assert set(face).isdisjoint({x ^ 7 for x in face})
    for top in combinations(C8, 4):
        unused = set(range(1, 8)) - {x ^ y for x, y in combinations(top, 2)}
        assert unused
        for d in unused:
            assert {x ^ d for x in top} == set(C8) - set(top)

    eps = rat(1, 2**40)
    rare = eps + (1-eps)*eps/8
    small = eps/8
    # Lower bound W by mask plus order on matching histories and
    # common-label entropy using the common face only.
    p = [(1-rare)/4 if x in face else rare if x == 7 else num(0) for x in C8]
    s = [sum(p[x]*p[x ^ mask] for x in C8) for mask in C8]
    same_history = (1-eps)*(1-eps)
    cost = sum(h(cell) for cell in s)
    cost += C*(1-s[0]-2*eps*(1-eps))
    cost += 2*C*same_history*(1-small)*(1-small)/4
    conditional = (1-eps)*(base.hb(small)+2*C*(1-small))
    assert conditional.l > 2*C.r and cost.l > 2*conditional.r
    print("70 top sets and local obstruction at 2^-40")


def reduce_indicator():
    from itertools import combinations, product

    # Dense 2-copy affine predictors. One real input varies with the word.
    n = 6
    words = list(product((-1, 1), repeat=n))
    pair = [p for off in [0, 3] for p in combinations(range(off, off+3), 2)]

    def evaluate(x, z, edge):
        i, j = edge
        return 1 + i - j + sum((z*(k-i)+j)*x[k] for k in range(n))

    # Symbolically reduce all free monomials at fixed z, then check
    # on the entire free cube using exact integer residuals.
    from functools import lru_cache
    count = 0
    for x in words:
        z = sum((i+1)*x[i] for i in range(n))
        r = {p: x[p[0]]*x[p[1]]-evaluate(x, z, p) for p in pair}

        @lru_cache(maxsize=None)
        def reduce(mask):
            for i, j in pair:
                t = (1 << i) + (1 << j)
                if mask & t == t:
                    rest = mask ^ t
                    return ((1+i-j+r[i,j])*reduce(rest)
                            + sum((z*(k-i)+j)*reduce(rest ^ (1 << k))
                                  for k in range(n)))
            value = 1
            for k in range(n):
                if mask & (1 << k):
                    value *= x[k]
            return value

        for y in words:
            total = 0
            for mask in range(1 << n):
                value = reduce(mask)
                for k in range(n):
                    if mask & (1 << k):
                        value *= y[k]
                total += value
            assert total == (1 << n)*(x == y)
            count += 1
    print("dense reductions", count)


def coupled():
    from itertools import combinations, product

    def letter(i):
        a, b, c = [i >> k & 1 for k in range(3)]
        return i + 8*(a ^ b) + 16*(b ^ c) + 32*(a ^ c)

    legal = set(map(letter, range(8)))
    bits = [1 << k for k in range(6)]
    free = [sum(t) for t in combinations(bits, 3)
            if len({x & sum(t) for x in legal}) == 8]
    assert len(free) == 16
    checks = 0
    for f in free:
        decode = {x & f: x for x in legal}
        assert sum((s & f).bit_count() == 1 for s in legal) == 3
        for x, x1, s in product(legal, repeat=3):
            if (x ^ x1) & f & s:
                continue
            z = (x & ~s) | (x1 & s)
            assert decode[z & f] == x
            if s:
                assert z & s == x1 & s
                assert {w for w in legal if w & s == z & s} == {x1}
            # Integral identity on every cross or internal score.
            for i, j in combinations([0] + bits, 2):
                def term(w):
                    return (1-2*bool(w & i))*(1-2*bool(w & j))
                old = x1 if (i & s) and (j & s) else x
                assert term(z) + term(z ^ s) == term(old) + term(old ^ s)
            checks += 1
    for s in legal - {0}:
        for b in bits:
            if s & b:
                assert any(f & s == b for f in free)

    for b in bits:
        for u, v in product([0, b], repeat=2):
            masks = {x ^ y for x, y in product(legal, repeat=2)
                     if x & b == u and y & b == v}
            assert len(masks) == 4
            assert (0 in masks) == (u == v)
            for s in masks - {0}:
                assert len({x & s for x in legal if x & b == u}) == 4
    for box in combinations(legal, 5):
        out = legal - set(box)
        a, b, c = out
        plane = legal - (out | {a ^ b ^ c})
        assert plane <= set(box) and len(plane) == 4
        assert any({x for x in legal if ((x & w).bit_count() & 1) == k} == plane
                   for i, j in combinations([0] + bits, 2)
                   for w in [i | j] for k in range(2))
    print(checks, "switches, 16 free sets, 24 report pairs and 56 boxes")


def barrier():
    from collections import Counter
    from fractions import Fraction as Q
    from itertools import product

    core = (0, 1, 2, 4)
    tags = (3, 5)
    assert all([v ^ z for v in core].count(7) == 1 for z in tags)
    assert all(a ^ b != 7 for a, b in product(tags, repeat=2))

    # All-ordinary candidate first letters given relative differences.
    ordinary = 0
    for k in range(2, 7):
        for sample in product(core, repeat=k):
            shifts = {v for v in range(8) if all(x ^ v in core for x in sample)}
            values = set(sample)
            if len(values) == 1:
                assert {sample[0] ^ v for v in shifts} == set(core)
            elif len(values) == 2:
                x, y = values
                assert shifts == {0, x ^ y}
            else:
                assert shifts == {0}
            ordinary += 1

    # Two arbitrary outside inner-product offsets. Larger offsets cannot
    # cancel a sum of four signs.
    anchors = 0
    for v, w in product(range(-5, 6), repeat=2):
        good = False
        for a, b in [(4, 4), (1, 4), (1, 1)]:
            assert len({0, 2, a, b}) >= 3
            s = 2 - 2*((a & 1)+(b & 1))
            if v+s+2 and w+s-2:
                good = True
        assert good
        anchors += 1

    def report(a, b):
        return -1 if a == b else (a & 1)

    base = Counter()
    for a, b in product(core, repeat=2):
        if a >> 1 == b >> 1:
            base[report(a, b)] += Q(1, 4*sum(z >> 1 == a >> 1 for z in core))
    assert base == {-1: Q(3, 4), 0: Q(1, 8), 1: Q(1, 8)}

    # A finite layout analogue on three sites, with one mark per word.
    # For arbitrary rational reweightings, verify the density identity
    # before projecting to the report in (14), including the diagonal.
    laws = {}
    for i, tag in enumerate([3, 5, 3]):
        for x, y in product(core, repeat=2):
            vals = [x, y]
            vals.insert(i, tag)
            laws[tuple(vals)] = (i, Q(1, 48))
    total = sum(range(1, len(laws)+1))
    tilted = {x: Q(j, total) for j, x in enumerate(laws, 1)}

    def view(x):
        return tuple(a >> 1 for a in x)

    marg = Counter()
    for x, mass in tilted.items():
        marg[view(x)] += mass

    pairs = 0
    diag = Q(0)
    for x, y in product(laws, repeat=2):
        u = view(x)
        if view(y) != u:
            continue
        px, py = tilted[x], tilted[y]
        i, rx = laws[x]
        j, ry = laws[y]
        union = {i, j}
        pib = Q(1, 2**(3+sum(bool(a) for a in u)))
        pair = px*py/marg[u]
        baseline = pib * 4**len(union) / 9 / 4**u.count(0)
        assert pair/baseline == (px/rx)*(py/ry)*(pib/marg[u])*4**(2-len(union))
        observed = tuple(report(a, b) for a, b in zip(x, y))
        for k in union:
            assert observed[k] == (-1 if i == j else int(k == i))
        diag += pair*(i == j)
        pairs += 1
    assert diag <= sum(max(sum(tilted[x] for x in tilted
                               if view(x) == u and laws[x][0] == i)
                           for i in range(3)) for u in marg)

    # The claimed packing and tail exponents at one unit of sixteen groups.
    assert (2**128) >= 2**16 * 2**(6*16)
    assert 2**2 * Q(7, 8)**15 < 1  # E 2^(-hits), threshold 2 of 15
    print("ordinary tuples", ordinary, "anchor offsets", anchors,
          "tilted pairs", pairs)


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    verify()
    witness()
    reduce_indicator()
    coupled()
    barrier()
