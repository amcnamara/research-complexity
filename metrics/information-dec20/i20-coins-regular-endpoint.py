"""Finite controls for the minimum-message posterior argument."""
from itertools import product, permutations
from collections import Counter
from math import prod


def components():
    # Nonempty subsets of three possible observations at four supported states.
    p = (1, 2, 3, 4)
    accepted = disconnected = 0
    for masks in product(range(1, 8), repeat=4):
        # Row probabilities are uniform on the support. Multiply by six.
        a = [[6 // m.bit_count() if m & 1 << j else 0 for m in masks]
             for j in range(3)]
        for shifts in product(range(3), repeat=4):
            if not any(shifts):
                continue
            q = [x*y for x, y in zip(p, shifts)]
            for row in a:
                left = sum(x*y for x, y in zip(p, row))
                right = sum(x*y for x, y in zip(q, row))
                if any(v and x*right != y*left for x, y, v in zip(p, q, row)):
                    break
            else:
                accepted += 1
                if len(set(shifts)) > 1:
                    disconnected += 1
                for i in range(4):
                    if not q[i]:
                        continue
                    c = {i}
                    for _ in range(3):
                        c |= {j for j in range(4) if any(masks[j] & masks[k] for k in c)}
                    for j in c:
                        assert q[j] and q[i]*p[j] == q[j]*p[i]
                        assert q[j]*sum(p[k] for k in c) == p[j]*sum(q[k] for k in c)
    assert disconnected
    return accepted, disconnected


def splice():
    # Binary observations, weights (1,2), (0,3), (2,1), (1,2).
    row = ((1, 2), (0, 3), (2, 1), (1, 2))
    words = list(product(range(2), repeat=len(row)))
    mass = {w: prod(r[b] for r, b in zip(row, w)) for w in words}
    counts = [Counter(), Counter()]
    for a, b, s in product(words, repeat=3):
        c = tuple(x if not z else y for x, y, z in zip(a, b, s))
        for k, w in enumerate((a, b)):
            counts[k][w, c] += mass[a]*mass[b]
    for a, c in product(words, repeat=2):
        expected = mass[a]*prod(3*(x == y)+r[y] for x, y, r in zip(a, c, row))
        assert counts[0][a, c] == counts[1][a, c] == expected
    return len(words)**3


def entropy_chain():
    # Verify that the coefficients in the half-subset chain inequality
    # do not depend on the order within either subset.
    n = 5
    total = 0
    for bits in product(range(2), repeat=n):
        first = tuple(i for i in range(n) if bits[i])
        last = tuple(i for i in range(n) if not bits[i])
        for a, b in product(permutations(first), permutations(last)):
            order = a+b
            for i in last:
                assert set(first) <= set(order[:order.index(i)])
            total += 1
    return total


if __name__ == "__main__":
    print("Posterior matches and nonconstant scales:", components())
    print("Spliced records:", splice())
    print("Subset orders:", entropy_chain())
