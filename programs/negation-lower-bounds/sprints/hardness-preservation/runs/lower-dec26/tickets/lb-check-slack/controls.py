"""Independent checks for lb-check-slack. Use Python 3.10+ without -O."""

from functools import reduce
from itertools import combinations, permutations, product
from operator import xor
from random import Random

# Four rows with columns i, i+1, i+2 modulo four. All 12 flags are essential.
ROWS = tuple(range(4))
SUBSETS = tuple(range(1, 8))
WITNESSES = tuple(tuple(1 << ((v-i) % 4) for i, v in enumerate(cols))
                  for cols in permutations(ROWS)
                  if all((v-i) % 4 < 3 for i, v in enumerate(cols)))


def matching(word):
    return any(all(w & u for w, u in zip(word, pattern)) for pattern in WITNESSES)


def family(d):
    """A linear checksum on whole words, independent of row colors."""
    rng = Random(307 + d)
    # Random columns in 3d+1 dimensions. Test each space supported on
    # d rows. Injectivity there covers every smaller exception set.
    def codes():
        return [[rng.randrange(1 << (3*d+1)) for _ in range(3)] for _ in ROWS]

    def separates(a, rows):
        space = {0}
        for i in rows:
            for v in a[i]:
                space |= {w ^ v for w in space}
        return len(space) == 1 << (3*d)

    for _ in range(100):
        pool = [codes() for _ in range(len(ROWS) + 1)]
        cover = {S: next((a for a in pool if separates(a, S)), None)
                 for S in combinations(ROWS, d)}
        if all(a is not None for a in cover.values()):
            return cover
    raise AssertionError("no tested family covered the exceptions")


def tag(a, y):
    return reduce(xor, (a[i][j] for i in ROWS for j in range(3) if y[i] >> j & 1), 0)


def row_cases():
    pools = {d: family(d) for d in range(1, 5)}
    cases = unique = simultaneous = clashes = rejects = 0
    for x in product(SUBSETS, repeat=4):
        yes = matching(x)
        for p in product(*(range(1, u.bit_count()+1) for u in x)):
            cases += 1
            opts = [[q for q in SUBSETS if q & u == q and q.bit_count() == n]
                    for u, n in zip(x, p)]
            tuples = list(product(*opts))
            loss = sum(u.bit_count() - n for u, n in zip(x, p))
            S = tuple(i for i in ROWS if len(opts[i]) > 1)
            assert len(S) <= loss
            simultaneous += any(u.bit_count() - n == 2 for u, n in zip(x, p))
            if not S:
                assert tuples == [x]
            else:
                # No knowledge of S is needed by the circuit. This is one
                # certifying map among the AND of the whole fixed family.
                a = pools[len(S)][S]
                assert len({tag(a, y) for y in tuples}) == len(tuples)
                unique += 1
                if not yes and len({reduce(xor, y) for y in tuples}) < len(tuples):
                    # A constant row color lets two different tuples share a
                    # sum. An honest evaluator OR-ed with a rail clash then
                    # accepts a no word at that sum if this is the only map.
                    clashes += 1
            if not yes:
                assert not any(matching(y) for y in tuples)
                rejects += 1
    assert cases == 12**4 and clashes > 0
    print("count cases, ambiguous, two omissions in one row, no, bad-color clashes",
          cases, unique, simultaneous, rejects, clashes)


def symbolic_weights():
    """Check the linear combination for arbitrary probabilities in a toy
    marginal system. No matching or clique projection is assumed here."""
    K, N, mass = 4, 15, (1, 2, 98)
    count = strict = 0
    # Vary the placement, the size and the number of repetitions per pair.
    for L, e in product((0, 2, 8), (2, 4, 9)):
        errors = 0
        for pair in range(K):
            for j, numerator in enumerate(mass):
                h, m = ((2, 4), (3, 6), (3, 9))[(pair+j) % 3]
                B = h + L
                hot = (pair+2*j) % m
                ones = j
                extra = N - m - 2*j
                placement = list(range(m)) + [hot]*extra + [-1]*ones + [-2]*j
                placement = placement[pair:] + placement[:pair]
                assert len(placement) == N
                # m+e shifted/ordinary thresholds and one charge for each
                # repeated native position. Add bridge wires just once.
                errors += numerator * (m + e + extra)
                for word, yes in product(range(1 << m), (False, True)):
                    w = word.bit_count()
                    if yes and w < h:
                        continue
                    x = [(word >> a) & 1 for a in range(m)] + [0, 1]
                    native = sum(x[a] for a in placement)
                    # Component constants may be inserted on both signs
                    # because the mixture index has the same mass on each.
                    repeats = sum(x[a] for a in placement) - ones - w
                    assert repeats == extra * x[hot]
                    forward = ones + repeats
                    for t in range(1, m+e+1):
                        level = t
                        if yes and t <= B + e:
                            level = max(h, t-e)
                        forward += (w >= level)
                    # Coefficient of the formal probability of this word
                    # after adding all actual intervening marginals.
                    if yes:
                        lhs = forward - (native if pair else 0)
                        rhs = e * (w <= B) + (native if pair == 0 else 0)
                    else:
                        lhs = -forward + (native if pair < K-1 else 0)
                        rhs = -native if pair == K-1 else 0
                    assert numerator * lhs >= numerator * rhs
                    assert lhs - rhs == (max(0, B+e-w) if yes and w > B else 0)
                    count += 1
                    strict += lhs > rhs
        errors += (K-1)*N*sum(mass)
        assert errors <= (K*(2*N+e)-N)*sum(mass)
    assert strict
    print("signed word coefficients, strict heavy-tail surpluses", count, strict)


def price():
    # Exact integer checks of the multiplier bound using R = log_2 N.
    # The v-independent size estimate can be checked at arbitrary R.
    cases = 0
    for C in (0, 1, 2, 4, 25, 2**20, 2**100, 2**500):
        q = (1+C).bit_length()  # ceiling of log2(C+2)
        step = 4096 * q
        for R in (step, 2*step-1, 2*step, 9*step-1, 32*step+17):
            d = R // step
            L = C * R
            assert d >= 1 and 2*step*d >= R
            # Bound log_2(2+L/d) by 15q using integers, then bound the
            # exponent after (6) by R/16 and the error (d+1)/N by one.
            assert 2*d + L <= d * 2**(15*q)
            assert 16 * 16 * d * (15*q) <= R
            assert (d+1).bit_length() <= R
            cases += 1
    print("price and floor cases", cases)


if __name__ == "__main__":
    row_cases()
    symbolic_weights()
    price()
