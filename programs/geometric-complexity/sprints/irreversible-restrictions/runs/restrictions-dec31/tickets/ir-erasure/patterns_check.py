"""Exact checks of the parity controls, price restoration and split count."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random

from rank_check import echelon


def run(A, Z):
    """All wires as dual numbers for variations in one price coordinate."""
    u = len(A)
    ell = (u+1).bit_length()-1
    K = 2**(ell-1)
    assert 2*K == u+1 == 2**ell
    log = []

    def add(x, y, scale=1):
        return (x[0]+scale*y[0], x[1]+scale*y[1])

    def scale(x, c):
        return (c*x[0], c*x[1])

    def hinge(x):
        log.append(x)
        return x if x[0] > 0 else (0, 0)

    def absolute(x):
        return add(scale(hinge(x), 2), x, -1)

    def minimum(x, y):
        return add(x, hinge(add(x, y, -1)), -1)

    def clip(x, t):
        return add(add(hinge(add(x, t)), hinge(add(x, t, -1)), -1), t, -1)

    A = [(x, 0) for x in A]
    Z = [(x, int(j == 0)) for j, x in enumerate(Z)]
    s = absolute(A[0])
    for x in A[1:]:
        s = minimum(s, absolute(x))
    alpha = [clip(x, s) for x in A]
    parity = []
    for j in range(ell):
        xs = [x for i, x in enumerate(alpha, 1) if i & (1 << j)]
        value = xs[0]
        for x in xs[1:]:
            value = add(absolute(add(value, x)), s, -1)
        parity.append(value)
    root = [clip(add(z, s, 2), scale(s, 3)) for z in Z]
    tree = [(s, root)]
    for bit in parity[:-1]:
        children = []
        for t, c in tree:
            plus = hinge(minimum(bit, t))
            left = [clip(x, scale(plus, 3)) for x in c]
            children.append((plus, left))
            children.append((add(t, plus, -1), [add(x, y, -1) for x, y in zip(c, left)]))
        tree = children
    gates = [clip(parity[-1], t) for t, c in tree]
    output = [add(z, x, -1) for z, x in zip(Z, root)]
    for (t, c), delta in zip(tree, gates):
        for j, x in enumerate(c):
            g = add(x, delta, 4)
            val = add(hinge(g), hinge(scale(g, -1)), -1)
            output[j] = add(output[j], add(val, delta, -4))
    assert [x[0] for x in output] == [x[0] for x in Z]
    assert len(log) == 6*u-1+ell*(K-1)+(2*u+2)*(K-1)+2*K+2*K*u
    if all(abs(x[0]) == 1 for x in A) and sum(abs(z[0]) for z in Z) < 1:
        assert all(x or not v for x, v in log)
        assert output == Z
        assert sum(x != 0 for x, v in log) <= (
            6*u-1+ell*(K-1)+2*(K-1)+2*u*(ell-1)+2*K+2*u)
    return tuple(x[0] for x in parity), log


def count(rows):
    basis = {}
    total = 0
    for row in rows:
        f = tuple(v for x, v in row)
        if any(f):
            echelon(basis, f)
            total += echelon(basis, tuple(v if x > 0 else 0 for x, v in row))[0]
    return total


def check():
    u, K = 7, 4
    rand = Random(4342)
    for _ in range(200):
        run([rand.randint(-7, 7) for i in range(u)],
            [Fraction(rand.randint(-100, 100), 7) for i in range(u)])
    signs = list(product((-1, 1), repeat=u))
    trials = {a: run(a, [Fraction(1, 16)]*u) for a in signs}
    cells = 0
    for size in range(u//2+1):
        for frozen in combinations(range(u), size):
            for y in product((-1, 1), repeat=size):
                data = [trials[a] for a in signs if tuple(a[i] for i in frozen) == y]
                freq = Counter(b for b, log in data)
                assert len(freq) == 2*K and len(set(freq.values())) == 1
                cells += 1
    # One copy per pattern, all possible deletions of two patterns. The
    # count uses only the first coordinate of variation. Check the block
    # of terminal pairs after supplying all unsplit leaf rows for free.
    per_pattern = {b: log for b, log in trials.values()}
    minimum = K
    for kept in combinations(per_pattern, 6):
        logs = [per_pattern[b] for b in kept]
        terminal = list(zip(*(log[-2*K*u:] for log in logs)))
        free = [tuple((1, int(c[:-1] == b)) for c in kept)
                for b in product((-1, 1), repeat=2)]
        q = count(free+terminal)
        assert q == sum((b+(-1,) in kept and b+(1,) in kept)
                        for b in product((-1, 1), repeat=2))
        minimum = min(minimum, q)
    assert minimum == 2
    print("arbitrary inputs, uniform cells, minimum surviving terminal splits:",
          200, cells, minimum)


if __name__ == "__main__":
    check()
