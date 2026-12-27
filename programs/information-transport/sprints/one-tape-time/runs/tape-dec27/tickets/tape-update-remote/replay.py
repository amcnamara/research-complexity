"""Exact finite checks for the exterior-edit argument. No third-party packages."""

from fractions import Fraction as Q
from itertools import product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions for this replay")


def bits(n):
    return product((0, 1), repeat=n)


def clog(x):
    """Ceiling binary logarithm of a positive rational."""
    x = Q(x)
    j = x.numerator.bit_length() - x.denominator.bit_length()
    return j + (Q(2)**j < x)


# One gap. A denotes a productive entry and 0,1 denote resumed positions.
# There are two potential sites. All pieces start with held letter zero.
# The following bit determines the site law, independently of the core.
# h=1 splits, h=2 pauses. Only paths up to three pauses can accept.
A = -1
N = 4
PI = (Q(1, 5), Q(4, 5))
KEYS = ((A, 1), (0, 2), (1, 2), (0, 3), (1, 3), (A, 0), (0, 0), (1, 0))


def tables():
    for sites in bits(len(KEYS)):
        yield dict(zip(KEYS, sites)), prod(PI[i] for i in sites)


def site_law(start, letter, h, y):
    favored = int(start == 1) ^ letter ^ (h == 2)
    return Q(3, 8) * (Q(7, 8) if y == favored else Q(1, 8))


def cost(h, y, p):
    return 1 + 3 * clog(h + 2) + max(0, clog(p / PI[y]))


def split_payoff(core, site, letter):
    # First change, restore, then change again. The same site stays live.
    live = set()
    symbol = 0
    for new in (1, 0, 1):
        if new != symbol:
            live.add(site)
            core ^= symbol
            symbol = new
    assert len(live) == 1
    return Q(1 + (core ^ letter) + (site == symbol), 4)


def core_law(power):
    # On a silent return toggle the central bit and retry. No truncation.
    p = Q(1, 2**power)
    q = 1 - p
    a, b = p / (1 - q*q), q*p / (1 - q*q)
    assert a == p + q*b and b == q*a and a + b == 1
    return (a, b)


def evaluate(word, cap, table=None, scaled=False):
    """Return one value per initial core. A missing table uses the true rows."""
    def visit(start, j, spent):
        def accept(k):
            return Q(2)**(j + 1 + k - N - cap) if scaled else Q(1)

        # Nonreport returns have their own fixed mass. They can accept early.
        v = [Q(1, 4) * accept(spent), Q(0)]
        disc = Q(0)
        for h in (1, 2):
            if h == 2 and j == 3:
                continue
            key = (start, 0 if h == 1 else j+1)
            choices = (0, 1) if table is None else (table[key],)
            for y in choices:
                p = site_law(start, word[j], h, y)
                weight = p if table is None else p / PI[y]
                b = cost(h, y, p)
                disc += weight / 2**b
                if spent + b > cap:
                    continue
                if scaled:
                    weight /= 2**b
                if h == 1:
                    pay = [split_payoff(c, y, word[j]) * accept(spent + b)
                           for c in (0, 1)]
                else:
                    pay = visit(y, j+1, spent+b)
                for c in (0, 1):
                    v[c] += weight * pay[c]
        assert disc <= 1 and (disc + Q(1, 4)) / 2 <= 1
        return [x / 2 if scaled else x for x in v]

    return visit(A, 0, 0)


def check_scores():
    cases = 0
    draws = list(tables())
    assert sum(p for _, p in draws) == 1
    laws = [core_law(r) for r in (1, 13, 71)]
    for word in bits(4):
        for cap in (0, 8, 15, 23, 32):
            real = evaluate(word, cap)
            mean = [Q(0), Q(0)]
            bound = 2**cap * sum(comb(N, i) for i in range(5))
            for table, prob in draws:
                weight = evaluate(word, cap, table)
                chain = evaluate(word, cap, table, scaled=True)
                for c in (0, 1):
                    assert 0 <= chain[c] <= 1
                    assert weight[c] == chain[c] * 2**(N + cap)
                    assert weight[c] <= bound
                    mean[c] += prob * weight[c]
                cases += 1
            assert mean == real
            for law in laws:
                assert sum(a*b for a, b in zip(law, mean)) == sum(
                    a*b for a, b in zip(law, real))
    # A specific adverse path with two identical pause specifications.
    # Resuming from zero twice at zero needs independent indicators.
    r = site_law(0, 1, 2, 0)
    fresh = sum(p * (t[0, 2] == 0) * (t[0, 3] == 0) * (r / PI[0])**2
                for t, p in draws)
    reused = sum(p * (t[0, 2] == 0) * (r / PI[0])**2 for t, p in draws)
    assert fresh == r*r and reused == 5*fresh
    assert core_law(71)[0] > Q(1, 2)
    print(f"score comparisons {cases}, reused pause factor {reused/fresh}")

def check_dividers():
    # For one fixed type, the sweep at depth h sees j full children before
    # the intended divider and q-j full children after it.
    checked = 0
    for b in range(1, 5):
        q = 2**b
        for u in range(1, 5):
            fail = Q(1)
            total = Q(0)
            for h in range(u, 0, -1):
                p = Q(1, 2**((b+5)*h))
                assert q * total <= p / 31
                empty = fail**q * (1-p)
                assert 1-empty >= p
                for j in range(1, q):
                    hit = fail**j * p / (1-empty)
                    assert Q(30, 31) <= hit <= 1
                    checked += 1
                total = q * total + p
                fail = empty
        for u in range(1, 65):
            s = u+8
            pairs = comb(2*s, s) * Q(2, 31)**s
            votes = 4*s * comb(2*s, s) * Q(1, 31)**s
            timeout = 4*s*(2*s+1) * Q(2)**((b+5)*u - (b+12)*s)
            assert pairs + votes + timeout <= 3 * Q(2)**(-s)
            assert 4*s + 2 + u + 1 == 5*u + 35
    print(f"divider positions {checked}, attempt budgets {4*64}")


def check_colors():
    count = 0
    for d in (1, 2):
        m = 2**d
        colors = list(product(range(4), repeat=m))
        for array in product(range(m), repeat=m):
            hits = [[0] * m for _ in range(m)]
            for c in colors:
                tape = [(c[x], c[array[x]]) for x in range(m)]
                for i, (_, value) in enumerate(tape):
                    for z, (key, _) in enumerate(tape):
                        hits[i][z] += value == key
            for i in range(m):
                for z in range(m):
                    expected = 1 if z == array[i] else Q(1, 4)
                    assert Q(hits[i][z], len(colors)) == expected
                    count += 1
    print(f"colored queries {count}")


def check_blocks():
    count = 0
    for size in range(1, 10):
        trials = 2**(4*size+8)
        for data in bits(size):
            # Read with a fresh fair comparison. Process each field from
            # right to left here to compute the exact success probability.
            p = Q(0)
            for x in reversed(data):
                for digit in (0, x):
                    p = (digit + p) / 2
            J = sum(2*x*4**(size-i-1) for i, x in enumerate(data))
            assert p == Q(J, 4**size)
            assert p*(1-p) / trials * (2*4**size)**2 <= Q(1, 256)
            for sign in (-1, 1):
                estimate = p + Q(sign, 3*4**size)
                value = round(4**size * estimate)
                assert tuple((value // 4**k) % 4 for k in reversed(range(size))) == tuple(
                    2*x for x in data)
            count += 1
    print(f"recovered blocks {count}")


if __name__ == "__main__":
    check_scores()
    check_dividers()
    check_colors()
    check_blocks()
