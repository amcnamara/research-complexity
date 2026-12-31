"""Exhaustive small counter scores and separating aggregate lists."""
from itertools import permutations, product


def score(orders, switches, v, x, block):
    u = sum(switches)
    n = len(x)
    b = n // block
    z = [(i % block) for i in range(n)]
    for j, s in enumerate(switches):
        if s:
            for i, pos in enumerate(orders[j]):
                z[i] = pos
    val = -b * v*v
    for i, bit in enumerate(x):
        val += bit * (2*v - sum((2*orders[j][i]+1)*s
                              for j, s in enumerate(switches)))
    # Outside weight zero or one, the penalty is deliberately oversized.
    val -= (2*n*block+1) * (block*u*(u-1) + (1-u)*v)
    return val, u == v == 0 or u == 1 and all(
        bool(bit) == (z[i] < v) for i, bit in enumerate(x)
    )


def sweep(block, blocks, t, limit=None):
    n = block * blocks
    orders = [sum(p, ()) for p in product(permutations(range(block)), repeat=blocks)]
    winners = set()
    tests = 0
    for i, table in enumerate(product(orders, repeat=t)):
        if i == limit:
            break
        face = set()
        for s, v, x in product(product((0, 1), repeat=t), range(block),
                               product((0, 1), repeat=n)):
            val, win = score(table, s, v, x, block)
            assert val <= 0 and (val == 0) == win
            if win:
                face.add((s, v, x))
            tests += 1
        winners.add(frozenset(face))
    assert len(winners) == min(len(orders)**t, limit or len(orders)**t)
    return len(winners), tests


def orthogonal():
    tests = 0
    for n in range(1, 11):
        size = 2**n.bit_length()
        for x in range(2**n):
            rows = [[((index & mask).bit_count() ^ (x >> (mask-1))) & 1
                     for mask in range(1, n+1)] for index in range(size)]
            assert rows[0] == [(x >> i) & 1 for i in range(n)]
            assert all(sum(r[i] for r in rows)*2 == size for i in range(n))
            assert all(sum(r[i]*r[j] for r in rows)*4 == size
                       for i in range(n) for j in range(i))
            tests += 1
    return tests


if __name__ == "__main__":
    for args in [(2, 2, 3), (4, 1, 2), (4, 2, 1, 19)]:
        print(args, sweep(*args))
    print("translated designs", orthogonal())
