"""Exact checks for the one-call obstruction. Standard library only."""

from itertools import combinations, product


def sign(v):
    assert v
    return 1 if v > 0 else -1


def complete(x, bad):
    return x + tuple(sign(sum(x[5*j:5*j+5])) for j in range(bad))


def products(x, edges):
    return tuple(x[i] * x[j] for i, j in edges)


def rank_mod(rows):
    """Rank modulo 101 is a lower bound for the rank over the reals."""
    basis = {}
    for v in rows:
        for i, x in enumerate(v):
            if not x % 101:
                continue
            if i not in basis:
                inv = pow(x, -1, 101)
                basis[i] = [(a * inv) % 101 for a in v]
                break
            v = [(a - x*b) % 101 for a, b in zip(v, basis[i])]
    return len(basis)


def two_blocks():
    edges = list(combinations(range(18), 2))
    rows = []
    for changes in range(3):
        for active in combinations(range(3), changes):
            for sets in product(range(1, 32), repeat=changes):
                mask = sum(a << (5*b) for a, b in zip(sets, active))
                x = tuple(1 - 2*((mask >> i) & 1) for i in range(15))
                rows.append((1,) + products(complete(x, 3), edges))
    assert rank_mod(rows) == 1 + len(edges)
    print("three majority blocks:", len(rows), "tests, augmented rank", len(edges)+1)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def price_check(good, bad):
    # In the gauge of the reference spin, its gradient is all ones.
    n = good + bad
    edges = list(combinations(range(n), 2))
    size = len(edges)
    # An oblique outside reading. A single coefficient dominates, and
    # the projection of most signed cuts is not zero.
    u = [(-1 if (i+j) % 3 else 2) for i, j in edges]
    u[-1] = 10**6
    denom = size*dot(u, u) - sum(u)**2
    assert denom > 0
    w = [20 if j < good else (n if 5*(j-good) <= i < 5*(j-good+1) else 0)
         for i, j in edges]
    level = sum(w) + 200*n  # all base prices scaled by 20
    rows = []
    moved = exhaustive = 0
    # Quotient global reversal by setting the last spin to +1.
    compare = [products(x+(1,), edges) for x in product((-1, 1), repeat=n-1)]
    for x in product((-1, 1), repeat=good):
        z = complete(x, bad)
        winner = products(z, edges)
        flips = {i for i in range(good) if x[i] < 0}
        if len(flips) > 10:
            continue
        # In the smaller example omit the full swap of all good spins.
        if len(flips) == good:
            continue
        rows.append((1,) + winner)
        if flips:
            d = [-int(j < good and x[i] != x[j]) for i, j in edges]
        else:
            d = [int(i == 0 and j < good) for i, j in edges]
        # q is denom times the corrected projection in the proof.
        du = dot(d, u)
        q = [denom*a - du*(size*b-sum(u)) for a, b in zip(d, u)]
        assert dot(q, u) == 0 and sum(q) == denom*sum(d)
        moved += int(du != 0)
        star = [0]*n
        for (i, j), a, b in zip(edges, d, q):
            err = abs(b - denom*a)
            star[i] += err
            star[j] += err
        # A comparison with fixed bad spins, then with fixed good spins.
        assert 40*40*max(star) + 2*n*denom < 20*good*denom
        assert 20*40*max(star) < n*denom
        num = (level-dot(w, winner))*denom
        div = 20*dot(q, winner)
        assert 0 < 2*div < num < 40*div
        prices = [a*div*denom + 20*num*b for a, b in zip(w, q)]
        assert dot(u, prices) == dot(u, w)*div*denom
        value = level*div*denom
        assert dot(prices, winner) == value
        if n == 7 or (flips == set(range(len(flips))) and len(flips) <= 10):
            assert all(dot(prices, y) < value for y in compare if y != winner)
            exhaustive += 1
    assert rank_mod(rows) == size+1
    print(n, "spins:", len(rows), "words,", moved, "nonzero corrections,",
          exhaustive, "full winner checks against", len(compare), "gradients")


if __name__ == "__main__":
    two_blocks()
    price_check(6, 1)
    price_check(12, 2)
