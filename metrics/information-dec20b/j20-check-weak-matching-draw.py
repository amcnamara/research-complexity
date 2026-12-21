"""A path-dependent restart test. Exact arithmetic throughout."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

A = (0, 0, 0)
B = (1, 1, 1)
C = (0, 1, 2)  # incompatible with both A and B
D = (2, 2, 2)
bias = F(1, 2)
weight = F(3, 7)


def schedule(t, path):
    if t < 6:
        return (A, B, C)[t//2]
    if t == 6:
        return A if path[4] == path[5] else D
    if t == 7:
        return B if path[6] == 1 else C
    if t == 8:
        return D if path[7] != path[2] else A
    if t == 9:
        return C if sum(path[:9]) > 0 else B
    if t == 10:
        return D if path[9] == path[6] else C
    return A if path[10] == path[3] else B


def replay(path):
    stopped = {}
    post = {}
    entered = {}
    delayed = False
    for t, y in enumerate(path):
        cell = schedule(t, path)
        if cell in post:
            delayed |= t - entered[cell] > 1
            u, v = post[cell]
            post[cell] = (u*(1+bias*y), v*(1-bias*y))
        else:
            stopped[cell] = stopped.get(cell, 0) + y
            if abs(stopped[cell]) == 2:  # 1 < 2 atanh(1/2) < 2
                post[cell] = (F(1), F(1))
                entered[cell] = t
    factors = [weight*(u+v)/2 for u, v in post.values()]
    straight = prod(1+s for s in factors)
    assert straight == sum(prod(s for s, inc in zip(factors, subset) if inc)
                           for subset in product((0, 1), repeat=len(factors)))
    fair = straight / (1+weight)**len(post)
    hindsight = prod((1+weight*max(u, v))/(1+weight) for u, v in post.values())
    return fair, hindsight, delayed, len(post), stopped


def residual(stopped):
    # Delete an actual crossed cell if one exists. Use integer weights based on
    # a path-dependent output vector, with artificial positive crossed entries.
    remove = next((c for c, s in stopped.items() if abs(s) == 2), (-1,)*3)
    rows, cols, pages = [[i for i in range(3) if i != k] for k in remove]
    r = len(rows)
    def val(i, j, k):
        sign = -1 if ((stopped.get(A, 0) + i+j+k) % 2) else 1
        return 3 + sign*stopped.get((i, j, k), 0)
    total = count = 0
    for pi in permutations(cols):
        for sigma in permutations(pages):
            total += prod(val(i, j, k) for i, j, k in zip(rows, pi, sigma))
            count += 1
    rhs2 = prod(sum(val(i, j, k)**2 for j in cols for k in pages) for i in rows)
    assert total**2 * r**(2*r) <= count**2 * rhs2


if __name__ == "__main__":
    exact = incorrect = F()
    late = 0
    counts = set()
    for path in product((-1, 1), repeat=12):
        good, bad, delayed, h, table = replay(path)
        exact += good
        incorrect += bad
        late += delayed
        counts.add(h)
        residual(table)
    assert exact == 4096 < incorrect
    print("fair and hindsight means", exact/4096, incorrect/4096)
    print("late paths and realized crossing counts", late, sorted(counts))
