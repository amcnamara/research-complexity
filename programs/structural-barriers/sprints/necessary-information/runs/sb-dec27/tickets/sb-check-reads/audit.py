"""Exact finite controls for noisy adaptive singleton and pair observations."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod

M = 3
WORDS = range(1 << M)
BITS = tuple(1 << i for i in range(M))
READS = tuple(a for a in WORDS if a.bit_count() in (1, 2))
STEPS = tuple(product(READS, (0, 1)))


def sign(a, answer, x):
    return 1 if (a & x).bit_count() % 2 == answer else -1


def weight(path, x):
    return 3**sum(sign(a, y, x) > 0 for a, y in path)


def score(path, x, bit):
    return sum(sign(a, y, x) for a, y in path if a & bit)


def site(p, r):
    # Lower bound the log gap by rational arithmetic. For p=n/d,
    # d times the gap equals ln(t), which is at least 1-1/t.
    assert p*(1-p) == r/(1+r)**2
    n, d = p.numerator, p.denominator
    t = (1-p/2)**d * 2**n
    assert (1-1/t)/d >= r/64


def leaves():
    # Every path of up to three reads, hence every possible adaptive leaf.
    # The outside word is revealed AFTER fixing the path's graph.
    count = groups = comparisons = 0
    probabilities = set()
    for depth in range(4):
        for path in product(STEPS, repeat=depth):
            count += 1
            weights = [weight(path, x) for x in WORDS]
            total = sum(weights)
            for x, bit in product(WORDS, BITS):
                v = score(path, x, bit)
                assert Q(weights[x], weights[x ^ bit]) == Q(3)**v
                p = Q(weights[x], weights[x]+weights[x ^ bit])
                probabilities.add((p, Q(1, 3**abs(v))))
            for chosen in range(1, 1 << M):
                if any((a & chosen).bit_count() > 1 for a, _ in path):
                    continue
                coords = [bit for bit in BITS if chosen & bit]
                fibers = []
                for outside in WORDS:
                    if outside & chosen:
                        continue
                    xs = [x for x in WORDS if x & ~chosen == outside]
                    mass = sum(weights[x] for x in xs)
                    ones = [sum(weights[x] for x in xs if x & bit) for bit in coords]
                    for x in xs:
                        assert weights[x]*mass**(len(coords)-1) == prod(
                            t if x & bit else mass-t for bit, t in zip(coords, ones))
                    fibers.append((xs, mass, ones))
                    groups += 1
                for center in WORDS:
                    # Use 2^(M-distance) for integer arithmetic. Check the
                    # product moment, then exponentiate the log comparison.
                    all_weight = left = 0
                    numerator = denominator = 1
                    for xs, mass, ones in fibers:
                        h = sum(weights[x] << (M-(x ^ center).bit_count()) for x in xs)
                        off = ((xs[0] ^ center) & ~chosen).bit_count()
                        terms = [mass + (t if center & bit else mass-t)
                                 for bit, t in zip(coords, ones)]
                        assert h*mass**(len(coords)-1) == (
                            prod(terms) << (M-len(coords)-off))
                        numerator *= h**mass
                        denominator *= mass**mass
                        all_weight += h
                        left += mass
                    assert left == total
                    assert numerator * total**total <= denominator * all_weight**total
                    comparisons += 1
    for p, r in probabilities:
        site(p, r)
    print("Paths, outside fibers, center comparisons, site laws",
          count, groups, comparisons, len(probabilities))


def adaptive():
    # A single prefix tree with early stops, crossing edges and repeats.
    def paths(prefix=()):
        y = tuple(a for _, a in prefix)
        if y in ((0, 0), (1, 1, 0)) or len(y) == 4:
            yield prefix
            return
        query = [3, 3 if y and y[0] else 2, 6, 1 if sum(y) >= 2 else 5][len(y)]
        for answer in (0, 1):
            yield from paths(prefix + ((query, answer),))

    centers = (0, 7)
    neg_moment = [0]*M
    signed = expected = moment = mass = 0
    widths = set()
    for path in paths():
        widths.add(len(path))
        weights = [weight(path, x) for x in WORDS]
        center = min(centers, key=lambda y: sum(weights[x]*(x ^ y).bit_count() for x in WORDS))
        for x in WORDS:
            p = Q(weights[x], len(WORDS)*4**len(path))
            mass += p
            moment += p / 2**(x ^ center).bit_count()
            expected += p * sum(a.bit_count() for a, _ in path)/2
            for i, bit in enumerate(BITS):
                v = score(path, x, bit)
                neg_moment[i] += p*Q(3)**(-v)
                signed += p*v
    assert widths == {2, 3, 4} and mass == 1
    assert signed == expected and neg_moment == [1]*M
    assert moment <= len(centers)*Q(3, 4)**M
    print("Stopped tree, signed evidence, distance moment", signed, moment)


def cycle():
    # Test odd and even margins. A positive signed reply favors the pilot.
    checks = 0
    for d, rounds in ((5, 9), (6, 10), (9, 15)):
        high = [k for k in range(rounds+1) if 2*(2*k-rounds) >= d]
        agree = sum(Q(comb(rounds, k)*3**k, 4**rounds) for k in high)
        disagree = sum(Q(comb(rounds, k)*3**(rounds-k), 4**rounds) for k in high)
        assert disagree**2 * 3**d <= agree**2
        for b in range(2, 10):
            for errors in range(1, 1 << b):
                v = [0] + [(errors >> j) & 1 for j in range(b)] + [0]
                changed = sum(a != a1 for a, a1 in zip(v, v[1:]))
                assert changed >= 2 and changed % 2 == 0
                chance = disagree**changed * agree**(b+1-changed)
                assert chance <= Q(1, 3**d)
                if errors == (1 << b)-1:
                    # Without the anchor this entire flip is invisible.
                    assert len(set(v[1:-1])) == 1 and changed == 2
                checks += 1
    print("Nonzero pilot errors tested on anchored cycles", checks)


def small_length():
    # 1-H_2(1/3)+1/20 = 103/60 - log_2(3).
    n = 8
    assert 2**(n*103-120) < 3**(60*n) <= 2**(n*103-60)
    # Even observing the exact word cannot beat its nearest center.
    # Translate one center to zero and range over every second center.
    cube = range(1 << n)
    loss = [sum(min(x.bit_count(), (x ^ c).bit_count()) for x in cube) for c in cube]
    distortion = Q(min(loss), n*len(cube))
    assert distortion == Q(93, 256) > Q(1, 3)
    print("Eight bits at slack 1/20, one report bit, noiseless minimum", distortion)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    leaves()
    adaptive()
    cycle()
    small_length()
