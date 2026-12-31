"""Exact small checks for the slope count and the two displacement probes."""
from itertools import combinations, product

from weighted import hats


def check_moments():
    cases = 0
    for q in (3, 5, 7, 11):
        grid = list(product(range(q), repeat=2))

        def sets():
            if q == 3:
                for k in range(1, q*q+1):
                    yield from combinations(grid, k)
            else:
                for i in range(1, q+1):
                    for j in range(1, q+1):
                        yield list(product(range(i), range(j)))
                        yield [(x, (x*i+y) % q) for x in range(q) for y in range(j)]

        for points in sets():
            n = len(points)
            bad, collisions = 0, 0
            for slope in range(q):
                occ = [0]*q
                for x, y in points:
                    occ[(x+slope*y) % q] += 1
                c = sum(v*v for v in occ)
                assert c*q >= n*n
                if 2*sum(v > 0 for v in occ) <= q:
                    assert c*q >= 2*n*n
                    bad += 1
                collisions += c
            assert collisions <= q*n + n*(n-1)
            assert bad*n <= q*q
            cases += 1
    return cases


def fold(q, size, scale, raw):
    length = q*size*scale
    u = min(max(raw, 0), length)
    while size:
        u = min(u, length-u)
        length //= 2
        size //= 2
    return u


def signed_hats(n, scale, x, arm):
    u = min(max(x, 0), n*scale)
    h = [n*scale-u, u]
    active = set()
    while len(h) <= n:
        row = [a-b for a, b in zip(h, h[1:])]
        active.update((arm, len(row), j, v > 0) for j, v in enumerate(row) if v)
        t = [a-max(v, 0) for a, v in zip(h, row)]
        h = [z for a, b, c in zip(h, [0]+t, t+[0]) for z in (a-b-c, 2*c)][:-1]
    assert h == hats(n, scale, x)
    return h, active


def probe(q, scale, price, gamma):
    n = 1 << (q-1).bit_length()
    u = fold(q, 64, scale, price)
    triggers = [max(0, arm*gamma-scale) for arm in (1, -1)]
    assert min(triggers) == 0
    base, signs = signed_hats(n, scale, u, 0)
    shifts = []
    for arm, c in zip((1, -1), triggers):
        values, more = signed_hats(n, scale, u+c, arm)
        signs |= more
        moves = [y-x for x, y in zip(base, values)]
        assert all(abs(d) <= n*c for d in moves)
        shifts.append(moves)
    assert len(signs) <= 9*(n.bit_length()-1)
    return shifts, signs


def check_probes():
    coverage = folds = 0
    for q in (3, 5, 11, 17, 31):
        n = 1 << (q-1).bit_length()
        for scale in range(1, 4):
            length = scale*q
            for price in range(-1, 64*length+2):
                x = min(max(price, 0), 64*length) % length
                assert fold(q, 64, scale, price) == min(x, length-x)
                folds += 1
        seen = {}
        for x in range(q):
            moves, signs = probe(q, 1, x, 0)
            assert all(not any(row) for row in moves)
            seen[min(x, q-x)] = signs
        for j0, j in combinations(seen, 2):
            for arm in (1, -1):
                moves, signs = probe(q, 1, j0, arm*(j-j0+1))
                assert signs <= seen[j0] | seen[j]
                if arm < 0:
                    moves.reverse()
                assert moves[0] == [n*((i == j)-(i == j0)) for i in range(n+1)]
                assert not any(moves[1])
                # Other scales are zero despite the shared nonzero trigger.
                zero, inactive = probe(q, 0, 0, arm*(j-j0+1))
                assert not inactive and not any(any(row) for row in zero)
                coverage += 1
    return folds, coverage


if __name__ == "__main__":
    print("slope sets", check_moments())
    print("folds, isolated signs", check_probes())
