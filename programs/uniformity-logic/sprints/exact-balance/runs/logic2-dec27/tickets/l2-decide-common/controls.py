"""Finite sets, integer lengths, register motions and syntax counts only."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import accumulate, chain, combinations, combinations_with_replacement, permutations, product
from math import ceil, comb, factorial, isqrt


def projected(mask, m):
    """Number of nonempty positions in a cell mask, with m cells per position."""
    block = (1 << m) - 1
    count = 0
    while mask:
        count += bool(mask & block)
        mask >>= m
    return count


def intervals():
    # Two labels. Enumerate the four values of each monotone truth table.
    monotone = [f for f in range(16) if all(
        (f >> a & 1) <= (f >> b & 1)
        for a in range(4) for b in range(4) if not a & ~b)]
    assert monotone == [0, 8, 10, 12, 14, 15]
    # Independent generation of possible observations. For each clean word
    # overwrite one whole position with any of the four possible patterns.
    balls = []
    for x in range(64):
        outputs = {(x & ~(3 << shift)) | (pattern << shift)
                   for shift in (0, 2, 4) for pattern in range(4)}
        balls.append(sum(1 << y for y in outputs))

    @cache
    def observed(lo, hi):
        possible = 0
        for clean in range(64):
            if not (lo & ~clean or clean & ~hi):
                possible |= balls[clean]
        direct = sum(1 << y for y in range(64)
                     if projected((lo & ~y) | (y & ~hi), 2) <= 1)
        assert direct == possible
        return possible

    cases = feasible = exact_only = 0
    for layout in combinations_with_replacement(product(monotone, repeat=2), 3):
        cells = list(chain.from_iterable(layout))
        f = [sum(((row >> labels) & 1) << j for j, row in enumerate(cells))
             for labels in range(4)]
        for d in (1, 2):
            cases += 1
            supports = [s for s in range(4) if s.bit_count() <= d]
            states = [(h, s, observed(f[h], f[s])) for s in supports
                      for h in range(4) if not h & ~s]
            # For each observation, mandatory labels must all be possible.
            # A pair forcing opposite decisions at one label witnesses failure.
            recover = all(not (a & b) for (h, s, a), (k, t, b) in combinations(states, 2)
                          if h & ~t or k & ~s)
            criterion = all(projected(f[i] & ~f[s], 2) >= 3
                            for i in (1, 2) for s in supports if not s & i)
            assert recover == criterion
            exact = all(not balls[f[s]] & balls[f[t]] for s, t in combinations(supports, 2))
            assert not recover or exact
            exact_only += exact and not recover
            if recover:
                feasible += 1
                for h, s, possible in states:
                    for y in range(64):
                        if possible >> y & 1:
                            keep = sum(i for i in (1, 2)
                                       if projected(f[i] & ~y, 2) <= 1)
                            assert not (h & ~keep or keep & ~s)
    assert cases == 2 * comb(38, 3) and feasible and exact_only
    # m=2, W=3, E=1. Six cells at two positions for m=3 would still
    # allow a split. Three cells at three positions resist a joint budget.
    assert projected(0b111, 3) == 1
    assert projected(0b111111, 3) == 2
    diagonal = (1 << 0) | (1 << 2) | (1 << 5)
    assert not balls[0] & balls[diagonal]
    y = 1 << 0
    for source in (0, diagonal):
        assert all(sum(((source ^ y) >> (2*z+c)) & 1 for z in range(3)) <= 1
                   for c in range(2))
    print("monotone layouts with caps, interval, additional exact", cases, feasible, exact_only)


def packing():
    tested = extra = 0
    for q, m, W in ((5, 2, 15), (5, 2, 32), (5, 5, 5), (7, 3, 21), (7, 4, 15)):
        b = (q + m - 1) // m
        R = W // (q*b)
        w = q*R
        E = ((q-2)*R - 1) // 2
        t = 2*E + 1
        assert R > 0 and 4*q*w >= m*W and q*q >= 2*(m*W // t)
        # d=2 interval recovery gives the exact d=3 charge of (3).
        assert 3*t + 3 <= m*W
        def slot(j, x, y):
            return (j*q+x)*b + y//m, y % m

        def inverse(z, c):
            j, x = divmod(z//b, q)
            y = z % b * m + c
            return (j, x, y) if j < R and y < q else None

        occupied = {slot(j, x, y) for j, x, y in product(range(R), range(q), range(q))}
        assert len(occupied) == R*q*q
        for z, c in product(range(W), range(m)):
            indices = inverse(z, c)
            assert (indices is not None) == ((z, c) in occupied)
            if indices:
                assert slot(*indices) == (z, c)
        cols = [{slot(j, x, (i % q + i//q * x) % q)
                 for j, x in product(range(R), range(q))} for i in range(q*q)]
        for i, col in enumerate(cols):
            assert len(col) == len({z for z, _ in col}) == w
            others = [other for j, other in enumerate(cols) if j != i]
            assert all(len(col & other) <= R for other in others)
            minimum = w
            for left, right in combinations(others, 2):
                good = {z for z, _ in col - left - right}
                assert len(good) >= t
                minimum = min(minimum, len(good))
                tested += 1
            assert minimum == (q-2)*R
            # Three rivals, each agreeing at one prescribed point.
            rivals = [cols[((i//q+1) % q)*q + (i-x) % q] for x in range(3)]
            assert len(col.difference(*rivals)) == (q-3)*R < t
            extra += 1
    print("two-rival tests, failing three-rival examples", tested, extra)


def prime_after(U):
    # Membership in the sorted product list, compared to trial division.
    composites = sorted(u*v for u in range(2, U+1) for v in range(2, 2*U//u+1))
    q = U+1
    for z in composites:
        if z == q:
            q += 1
        if z > q:
            break
    by_division = next(z for z in range(U+1, 2*U+1)
                       if all(z % a for a in range(2, isqrt(z)+1)))
    assert q == by_division
    return q


def scales():
    gamma = Q(1, 4)
    cases = []
    for sigma in (Q(1, 8), Q(1, 2), Q(5, 8)):
        kappa = min(gamma + sigma, (1+sigma)/2)
        D = ceil(1/kappa)
        c0 = 1
        while c0 < 2048*D**2 or (kappa == gamma+sigma and c0 < (512*D)**4):
            c0 *= 2
        for n in (4, 7, 8, 11, 12):
            N, m, W = 2**n, 2**ceil(sigma*n), c0 * 2**n
            U = 8*D*2**ceil(kappa*n)
            q = prime_after(U)
            assert U < q <= 2*U and q**D >= N and q >= m
            b = (q + m - 1) // m
            R, tail = divmod(W, q*b)
            w = q*R
            assert R > 0 and 4*q*w >= m*W
            # A=1, E=floor(W^(3/4)). Compute the exact largest cap as well.
            E = isqrt(isqrt(W**3))
            d = 2**ceil(kappa*n)
            while d**kappa.denominator > N**kappa.numerator:
                d -= 1
            assert d**kappa.denominator <= N**kappa.numerator < (d+1)**kappa.denominator
            assert 8*D*d*R <= w and 2*(D*d*R + w//4) < w
            if kappa == gamma+sigma:
                assert 4*E <= w
            for j, x, y in product((0, R-1), (0, q-1), (0, m-1, m, q-1)):
                z = (j*q + x)*b + y//m
                assert z < W-tail and divmod(z//b, q) == (j, x)
                assert (z % b)*m + y % m == y
            cases.append((gamma*2+sigma, n, q, R, 4*E <= w))
    # For the square-root regime verify a later shell with the same constant.
    assert sigma == Q(5, 8) and kappa == Q(13, 16)
    n = 112
    U = 8*D*2**ceil(kappa*n)
    W, m = c0*2**n, 2**ceil(sigma*n)
    # Worst endpoint of Bertrand's range suffices even with a single sweep.
    assert 2*(2*U)**2 <= m*W and 4*isqrt(isqrt(W**3)) * 4*(2*U) <= m*W
    assert sum(fits for *_, fits in cases) == 10
    print("scales, prime range, early w>=4E", len(cases), min(x[2] for x in cases),
          max(x[2] for x in cases), sum(fits for *_, fits in cases))


def motion():
    def displacement(word):
        return sum(accumulate(word))

    def test(actual, guess, s):
        p = s
        for a, g in zip(actual, guess, strict=True):
            p += 1
            p += a
            assert p >= 0
            for _ in range(1+g):
                if not p:
                    return False
                p -= 1
        assert p == s
        return True

    # Same displacement and cost alone allow a wrong guess.
    assert test((1, -1), (-1, 1), 0)
    assert displacement((1, -1)) != displacement((-1, 1))
    counts = Counter({0: 1})
    pairs = 0
    for r in range(1, 8):
        groups = defaultdict(list)
        for a in product((-1, 0, 1), repeat=r):
            h = 4*r + sum(a)
            groups[h, displacement(a)].append(a)
            counts[h] += 1
        for cls in groups.values():
            for actual, guess in product(cls, repeat=2):
                assert test(actual, guess, 0) == (actual == guess)
                assert test(actual, guess, 2*r)
                pairs += 1

        # Independently count triples of cost, current level and area.
        dp = Counter({(0, 0, 0): 1})
        for _ in range(r):
            extended = Counter()
            for (h, level, area), count in dp.items():
                for a in (-1, 0, 1):
                    extended[h+4+a, level+a, area+level+a] += count
            dp = extended
        assert {(h, area): n for (h, level, area), n in dp.items()} == {
            key: len(words) for key, words in groups.items()}
    for h in range(1, 24):
        assert counts[h] == counts[h-3] + counts[h-4] + counts[h-5]
    for width in range(1, 7):
        ids = list(product((0, 1), repeat=width))
        for wanted, actual in product(ids, repeat=2):
            flags = [[int(bit == left) for left in (0, 1)] for bit in wanted]
            for pair, bit in zip(flags, actual, strict=True):
                pair[bit] -= 1
            assert (min(map(min, flags)) >= 0) == (wanted == actual)
            if wanted == actual:
                assert not any(chain.from_iterable(flags))
    print("equal length, cost and area pairs", pairs)


def syntax():
    # Exact rational bracketing for the two syntax roots and the motion root.
    def U(x):
        return x / (1-x)

    def F(x):
        return U(x)**2 * (x + x*x + x**3)

    zl, zh = Q(51200848, 10**8), Q(51200849, 10**8)
    z1 = Q(53, 100)
    assert F(zl) < 1 < F(zh)
    assert z1*U(z1)**2 < 1 and F(z1)*(zh/z1)**16 < 1  # a=1/2
    za, zb = Q(50698039, 10**8), Q(50698040, 10**8)
    assert U(za)**2*F(za) < 1 < U(zb)**2*F(zb)
    # x = 2^(-nu). The upper bound on x gives nu > 2/5.
    x1, x2 = Q(754, 1000), Q(757, 1000)
    assert sum(x1**a for a in (3, 4, 5)) < 1 < sum(x2**a for a in (3, 4, 5))
    assert 4*x2**5 < 1

    @cache
    def assignments(unary, moves, extra):
        if extra < 0:
            return 0
        if moves == 0:
            return comb(unary + extra - 1, extra)
        return sum(assignments(unary, moves-1, extra-j) for j in range(3))

    def formula(k):
        # Two free header fields, two state fields per row and two
        # symbol fields per triple. Move extras are in {0,1,2}.
        return sum(assignments(2+2*s+2*t*s, t*s, k-4-t-3*s-3*t*s)
                   for t in range(1, k+1) for s in range(k+1))

    def relaxed(bits):
        if not bits or bits[-1] != "0":
            return False
        fields = [len(part) for part in bits[:-1].split("0")]
        if len(fields) < 4:
            return False
        t, s = fields[1], fields[3]
        if not t or len(fields) != 4+s*(2+3*t):
            return False
        return all(fields[4+j*(2+3*t)+2+3*i+2] <= 2
                   for j in range(s) for i in range(t))

    total = 0
    for k in range(1, 17):
        count = sum(relaxed(format(x, f"0{k}b")) for x in range(1 << k))
        assert count == formula(k)
        total += count
    # At the smaller root bracket, a partial sum is bounded by the
    # two geometric series from (16), including both fixed headers.
    mass = sum(formula(k)*zl**k for k in range(65))
    assert mass <= U(zl)**2 * zl**2 * U(zl) / (1-zl*U(zl)**2)
    print("relaxed listings through 16 bits, count of length 64", total, formula(64))


def symmetry():
    # Enumerate arrays of blank moves, with all other row fields common.
    orbits = stabilized = arrays = 0
    for s, t in ((2, 2), (2, 3), (3, 2), (3, 3)):
        row_orders = list(permutations(range(s)))
        col_orders = list(permutations(range(t)))
        seen = set()
        for table in product((-1, 0, 1), repeat=s*t):
            if table in seen:
                continue
            rows = [table[i*t:i*t+t] for i in range(s)]
            if len(set(rows)) < s or len(set(zip(*rows))) < t:
                continue
            copies = {tuple(rows[i][j] for i in a for j in b)
                      for a in row_orders for b in col_orders}
            assert len(copies) >= factorial(max(s, t))
            assert not copies & seen
            assert all(sum(c) == sum(table) for c in copies)
            stabilized += len(copies) < factorial(s)*factorial(t)
            arrays += len(copies)
            orbits += 1
            seen |= copies
    assert stabilized
    # Repeat payload bits on the residues of a dyadic shell. Change all
    # permitted lengths adversarially within one residue for a worst vote.
    for W, P, E in ((64, 7, 4), (128, 11, 5)):
        multiplicity = Counter(ell % P for ell in range(W, 2*W))
        assert min(multiplicity.values()) == W//P > 2*E
        for x in range(1 << P):
            for j in range(P):
                votes = multiplicity[j]
                ones = votes-E if (x >> j) & 1 else E
                assert (2*ones > votes) == bool((x >> j) & 1)
    print("distinct-row and column arrays, orbits, nontrivial stabilizers",
          arrays, orbits, stabilized)


def arithmetic():
    boundaries = 0
    for h, v in ((1, 8), (1, 2), (1, 1), (3, 2)):
        for r in range(4096):
            power = (r+1)**(h+v)
            deadline = 1 << ((power.bit_length()-1)//v)
            assert deadline**v <= power < (2*deadline)**v
            boundaries += deadline**v == power
    for c in (1, 3, 11):
        easy = {2*c*(t+1)**2 for t in range(256)}
        for n in range(65536):
            u, rem = divmod(n, 2*c)
            assert (n in easy) == (rem == 0 and u > 0 and isqrt(u)**2 == u)
    print("exact deadline power boundaries, square inputs", boundaries, 3*65536)


if __name__ == "__main__":
    intervals()
    packing()
    scales()
    motion()
    syntax()
    symmetry()
    arithmetic()
