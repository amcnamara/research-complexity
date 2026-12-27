"""Exact controls for the noisy parity check. Run with Python 3, no flags."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def parity(x, mask):
    return (x & mask).bit_count() % 2


def trees(depth):
    # Stop, or query either site and use arbitrary smaller children.
    if not depth:
        return [None]
    children = trees(depth - 1)
    return [None] + list(product(range(2), children, children))


def check_tree(tree, delta):
    correct = (1 + delta) / 2
    a, den = correct.numerator, correct.denominator
    b = den - a
    counts = [0, 0]
    charge = [0, 0]  # in units of log(a/b)
    mass = 0
    leaves = 0

    def visit(node, weights, steps, balance):
        # weights[x] is the path likelihood numerator given x.
        nonlocal mass, leaves
        total = sum(weights)
        w = Q(total, 4 * den**steps)
        if node is not None:
            i, left, right = node
            counts[i] += w
            for y, child in enumerate((left, right)):
                nxt = [u * (a if parity(x, 1 << i) == y else b)
                       for x, u in enumerate(weights)]
                diff = list(balance)
                diff[i] += 2 * y - 1
                visit(child, nxt, steps + 1, diff)
            return

        leaves += 1
        mass += w
        assert weights[0] * weights[3] == weights[1] * weights[2]
        bias = []
        for mask in (1, 2, 3):
            odd = sum(u for x, u in enumerate(weights) if parity(x, mask))
            bias.append(Q(2 * odd - total, total))
            if mask <= 2:
                i = mask - 1
                assert Q(odd, total - odd) == Q(a, b)**balance[i]
                charge[i] += w * abs(bias[i]) * abs(balance[i])
            else:
                assert Q(min(odd, total - odd), total) == (
                    1 - abs(bias[0] * bias[1])) / 2

    visit(tree, [1] * 4, 0, [0, 0])
    assert mass == 1 and charge == [delta * n for n in counts]
    return leaves


# Three disjoint groups, a mixed basis and all its nonempty combinations.
# Bit seven never appears. Bits are numbered from zero.
A, B, C = 1, 14, 112
BASIS = (A ^ B, A ^ B ^ C, B ^ C)
FAMILY = {A, B, C, A ^ B, A ^ C, B ^ C, A ^ B ^ C}


def report(x):
    return sum(parity(x, s) << i for i, s in enumerate(BASIS))


def check_reports():
    # Find the decoder's three-bit mask by XOR, independent of the word.
    dec = {}
    for u in range(1, 8):
        s = 0
        for i, v in enumerate(BASIS):
            if u >> i & 1:
                s ^= v
        dec[s] = u
    assert len(dec) == 7 and set(dec) == set(FAMILY)
    assert {report(x) for x in range(256)} == set(range(8))
    for x in range(256):
        for z in range(128):
            msg = report(x ^ z)
            for s, u in dec.items():
                assert parity(msg, u) ^ parity(x, s) == parity(z, s)
    # Check the averaging step for every fixed prediction vector.
    for pred in range(8):
        moment = sum(2**(3 - (pred ^ report(x)).bit_count()) for x in range(256))
        assert Q(moment, 256) == Q(3, 2)**3
    print("Mixed basis: 256 words x 128 error patterns x 7 questions")


def tail(n, delta):
    """Count a tie as a failure, so this works for either value of a bit."""
    correct = (1 + delta) / 2
    a, den = correct.numerator, correct.denominator
    b = den - a
    return Q(sum(comb(n, k) * a**k * b**(n-k) for k in range(n//2 + 1)), den**n)


def check_skip():
    skip = Q(1, 8)
    good = [tail(n, Q(1, 2)) for n in [31] + [13] * 6]
    # Read A on every path. On a public skip use fresh independent fair
    # estimates on all the other bits. Odd repetition makes errors symmetric.
    dist = [0] * 128
    for prob, risks in ((skip, good[:1] + [Q(1, 2)] * 6), (1 - skip, good)):
        for z in range(128):
            dist[z] += prob * prod(r if z >> i & 1 else 1 - r
                                   for i, r in enumerate(risks))
    assert sum(dist) == 1

    def error(s):
        return sum(w for z, w in enumerate(dist) if parity(z, s))

    assert max(map(error, FAMILY)) < Q(1, 3)
    assert error(A) * 50 < error(A ^ B ^ C)
    assert sum(error(1 << i) for i in range(1, 7)) >= 6 * skip / 2 > Q(1, 3)
    print("Shared skip: strong singleton", error(A), "full parity", error(A ^ B ^ C))


def check_schedule(delta):
    # Each disjoint group has a tight sum constraint with equal tolerances
    # within the group. AM-GM proves optimality even before the other rows.
    powers = [12, 5, 5, 5, 4, 4, 4]
    tol = [Q(1, 2**k) for k in powers]

    def subtotal(s, vec):
        return sum(v for i, v in enumerate(vec) if s >> i & 1)

    eps = {s: subtotal(s, tol) for s in FAMILY}
    eps[A ^ B ^ C] = Q(1, 3)
    assert all(subtotal(s, tol) <= e <= Q(1, 3) for s, e in eps.items())

    # Bound log(2) by summing 2 atanh(1/3) and enclosing its tail.
    nterms = 16
    t = Q(1, 3)
    lower = sum(2 * t**(2*i+1) / (2*i+1) for i in range(nterms))
    upper = lower + 2 * t**(2*nterms+1) / (2*nterms+1) / (1 - t*t)
    counts, risks = [], []
    for k, e in zip(powers, tol):
        scale = 2 * k / delta**2
        n = int(lower * scale) + 1
        assert n - 1 < lower * scale < upper * scale < n
        counts.append(n)
        risks.append(tail(n, delta))
        assert risks[-1] <= e
    assert all(subtotal(s, risks) <= e for s, e in eps.items())
    assert sum(counts) * delta**2 <= 3 * lower * sum(powers)
    print("Rounded schedule", delta, counts, "total", sum(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    small = trees(3)
    assert len(small) == 723
    check_reports()
    check_skip()
    for noise in (Q(1, 2), Q(1, 3), Q(1, 9)):
        paths = sum(check_tree(t, noise) for t in small)
        print("Bias", noise, "trees", len(small), "paths", paths)
        check_schedule(noise)
