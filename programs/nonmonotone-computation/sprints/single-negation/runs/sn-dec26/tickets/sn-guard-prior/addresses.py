"""Small controls for the selection and interpolation estimates."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from math import sqrt, log


def agreement():
    tries = 0
    for h in range(1, 6):
        strings = range(1 << h)
        for r in range(1, min(3, len(strings)) + 1):
            for predictions in combinations(strings, r):
                correct = sum(h - min((x ^ y).bit_count() for y in predictions)
                              for x in strings)
                assert correct / (h * len(strings)) <= .5 + sqrt(log(r) / (2*h))
                tries += 1
    return tries


def hidden():
    # One star per block would allow a tie on one side. Two stars and one
    # fixed bit of each type put both sides strictly away from that cutoff.
    letters = range(4)
    pairs = list(permutations(letters, 2))  # fixed one, fixed zero
    count = 0
    for b in (0, 1):
        def fill(pair, bit):
            x, hole = pair
            return frozenset(i for i in letters if i == x or (bit and i != hole))
        # Two addresses. The same b fills the two restrictions.
        lo, hi = defaultdict(Counter), defaultdict(Counter)
        for p, q in product(pairs, repeat=2):
            x, y = (p[0], q[0]), (p[1], q[1])
            z = (fill(p, b), fill(q, b))
            lo[x, z][y] += 1
            hi[y, z][x] += 1
        for (_, z), c in lo.items():
            assert set(c) == set(product(*(set(letters)-s for s in z)))
            assert len(set(c.values())) == 1
            count += 1
        for (_, z), c in hi.items():
            assert set(c) == set(product(*z))
            assert len(set(c.values())) == 1
            count += 1
    return count


def interpolate():
    # Two address blocks, one marked position per block, arbitrary lower
    # port values, independent of any upper answers. Original mass throughout.
    m = 32
    points = list(product(range(m), repeat=2))
    total = len(points)
    beta, eta, lam = 1/8, 1/8, 1/64
    retained = {x for x in points if sum(x) % 7 != 1}  # initial validity filter
    terms = checks = removed = 0
    for bit in [lambda x: x[0] < 5, lambda x: sum(x) % 3 == 0,
                lambda x: x[1] < 6, lambda x: max(x) < 18,
                lambda x: x[0] == x[1]]:
        unc = {x for x in retained if bit(x)}
        while len(unc) >= eta*total:
            part = set(unc)
            fixed = set()
            while True:
                counts = Counter((i, x[i]) for x in part for i in (0, 1)
                                 if (i, x[i]) not in fixed)
                if not counts:
                    break
                j, cnt = max(counts.items(), key=lambda pair: (pair[1], pair[0]))
                if cnt <= beta*len(part):
                    break
                fixed.add(j)
                part = {x for x in part if x[j[0]] == j[1]}
            assert len(part) >= lam*total
            terms += 1
            for holes in points:
                if any(holes[i] == v for i, v in fixed):
                    continue
                witnesses = sum(all(x[i] != holes[i] for i in range(2)) for x in part)
                assert witnesses >= 3*lam*total/4
                checks += 1
            unc = {x for x in unc if not all(x[i] == v for i, v in fixed)}
        removed += len(unc)
        retained -= unc
        assert len(unc) < eta*total
    return terms, checks, removed


def scales():
    # Verify conservative integer exponents, including the product over
    # addresses and the final comparison with the selection probability.
    cases = 0
    for d in (1 << i for i in range(16, 101)):
        h = d//256
        ell, m = 16*d*d, (1 << 14)*d**7
        assert 2*d*h*ell**2 * (32*d) <= m
        assert 16*h*d**3 * 2 < m
        assert 128*d**4 * 8*d * ell == m
        assert 128*d**4 <= (8*d)**4
        assert h.bit_length() + h//128 + 4 <= h
        # exp(-4d) <= 2^(-5d), so the exceptional mass is <= 2^(-d)
        assert d//32 + 2 + h.bit_length() - 2*d <= -d
        assert max(-d//32, 1-d+5*d//16, -d) + 2 < -3*h
        cases += 1
    return cases


if __name__ == "__main__":
    print("Sign prediction lists", agreement())
    print("Conditional laws on two addresses", hidden())
    print("Terms, witness tests, discarded lower endpoints", *interpolate())
    print("Parameter checks", scales())
