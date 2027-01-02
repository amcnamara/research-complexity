"""Exact controls for the path endpoint projection and unsigned digit comparison."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from bands import block
from path import add, words


def forced(rows, prescribed, b):
    """Follow prescribed coordinates first with no preference for the lighter child."""
    cols = list(range(len(rows[0])))
    cost = 0
    live = rows
    for priority in (list(prescribed), cols):
        for j in priority:
            values = {s[j] for s in live}
            if len(values) >= 2:
                value = prescribed[j] if j in prescribed else min(values)
                old = len(live)
                live = [s for s in live if s[j] == value]
                assert 0 < len(live) < old
                cost += 1
            if j in prescribed:
                assert all(s[j] == prescribed[j] for s in live)
    assert len(set(live)) == 1 and cost < b
    return live[0], cost


def adjacent():
    b, L = 3, 7
    inputs = (1, 0, 1, 1, 0, 0, 1)
    paths = []
    for tag in range(b):
        x = (0,)*L
        start = x
        bags = []
        for i, u in enumerate(inputs):
            step = words(2, L, u)[(7*i+19*tag) % (1 << (L-1))]
            z = add(x, step, 2)
            bags.append(start+x+z+(step,))
            x = z
        paths.append(bags)
    bags = [list(bag) for bag in zip(*paths)]
    endpoints = [row[:L]+row[2*L:3*L] for row in bags[-1]]
    # Filter first on the single-variable projections to keep this test small.
    candidates = [sorted({row[j] for row in endpoints}) for j in range(2*L)]
    checks = [J for n in range(2, b+2) for J in combinations(range(2*L), n)]
    short = {J: {tuple(s[j] for j in J) for s in endpoints} for J in checks}
    passed = failed = transfers = 0
    for e in product(*candidates):
        if any(tuple(e[j] for j in J) not in short[J] for J in checks):
            failed += 1
            continue
        assert sum(e) % 2 == sum(inputs) % 2
        passed += 1
        for i in reversed(range(len(bags))):
            state, _ = forced(bags[i], dict(zip([*range(L), *range(2*L, 3*L)], e)), b)
            assert add(state[L:2*L], state[-1], 2) == state[2*L:3*L]
            assert sum(state[-1]) % 2 == inputs[i]
            e = state[:2*L]
            transfers += 1
        assert e[:L] == e[L:]
    assert failed > 0 and passed == b
    return passed, failed, transfers


def costs():
    for b in range(2, 65):
        # At the center of the star b-1 successive splits can be necessary.
        zero = (0,)*(b-1)
        star = [zero]+[tuple(int(i == j) for i in range(b-1)) for j in range(b-1)]
        assert forced(star, dict(enumerate(zero)), b) == (zero, b-1)
        assert 1 - b*(Q(1, b)-Q(1, 8*b*b)) < Q(1, b)
    return 63


def tensor():
    # Each predictor is a signed monomial of degree < m, with cross-block queries.
    m, t = 3, 3
    masks = [sum(1 << j for j in s) for n in range(m)
             for s in combinations(range(t*m), n)]
    parity = [(2**m-1) << (i*m) for i in range(t)]
    samples = list(range(2**(t*m)))
    comparisons = 0
    for i in range(len(masks)):
        p = [parity[j] ^ masks[(i*(j+1)+7*j) % len(masks)] for j in range(t)]
        for k in range(1, t+1):
            for subset in combinations(p, k):
                a = 0
                for u in subset:
                    a ^= u
                assert sum((-1)**((w & a).bit_count()) for w in samples) == 0
                comparisons += 1
        assert sum(2**t for w in samples if all((w & v).bit_count() % 2 == 0
                                              for v in p)) == len(samples)
    return comparisons


def borrow():
    checks = 0
    for g in (4, 6, 8, 10, 12, 14, 16, 18, 30, 32):
        r = 2*(g+1)+1
        mu = 1 << (16*r)
        prefix = 20*r
        U = comb(3*r-2, r-2)
        width = (2*g*g).bit_length()
        positions = [1 << (prefix+width*j) for j in range(10)]
        low = g & -g
        for sigma in (0, 1):
            # Group 0 has x_0 at label 2 and y_0 at 2+g. Label 1 is the
            # complementary marker. Other groups contribute neither endpoint.
            individual = [{1} | block(0, g, j, sigma) for j in range(g)]
            joint = [{0} | block(0, g, j, sigma) for j in range(g)]
            for mask in range(1, 1 << len(positions)):
                chosen = [y for i, y in enumerate(positions) if (mask >> i) & 1]
                u = sum(chosen)//mu

                def entry(other):
                    def count(rows):
                        return sum({2, other} <= row for row in rows)
                    return U + mu*g*(count(joint)+(u-1)*count(individual))

                x, y = entry(2+g), entry(1)
                hits = [pos for pos in positions if (x & (low*pos)) and not (y & (low*pos))]
                assert hits == ([] if sigma else [min(chosen)])
                checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Endpoint patterns kept, excluded and transfers", *adjacent())
    print("Prescribed stars", costs())
    print("Product cancellations", tensor())
    print("Unsigned comparisons", borrow())
