"""Finite tests for the cutoff proof. No graph-size search for a sentence."""
from itertools import combinations, product
from math import comb, factorial, gcd
from operator import ge, gt

from stars import lengths


def cutoffs():
    count = near = odd = ties = 0
    for den in range(2, 55):
        for num in range(1, den//2+1):
            if gcd(num, den) != 1:
                continue
            for rel in (ge, gt):
                if rel is gt and den == 2*num:
                    continue
                def qualifies(b, n):
                    return rel(2*b*(n-b)*den, num*n*n)
                for goal in range(1, 27):
                    end = 2*goal*den//num
                    n = max(i for i in range(2*goal, end+1) if qualifies(goal, i))
                    assert not qualifies(goal, n+1)
                    assert all(not qualifies(b, n) for b in range(goal))
                    assert qualifies(n-goal, n)
                    assert (den != 2*num or n == 2*goal)
                    # One step earlier also works when above the lower limit,
                    # since n+1 > 2*goal. Two steps earlier need not work.
                    if n > 2*goal:
                        assert not qualifies(goal-1, n-1)
                    near += n >= 2*goal+2 and qualifies(goal-1, n-2)
                    ties += 2*goal*(n-goal)*den == num*n*n
                    odd += n % 2
                    count += 1
    assert near and odd and ties
    print("cutoffs", count, "odd", odd, "ties", ties,
          "two sizes earlier accept fewer", near)


def subsets(universe):
    return [s for i in range(len(universe)+1) for s in combinations(universe, i)]


def matrices():
    # Only selected rows must pass. Compare full sets, cut to prefixes of
    # the column lists in label order (arbitrary by permutation symmetry).
    n, h = 3, 2
    rows = range(n)
    blocks = list(product(subsets(range(h)), repeat=n))
    masks = [(tuple(map(set, block)), block) for block in blocks]
    choices = subsets(rows)
    bins = {}
    ties = partial = tests = 0
    for (x, sx), (y, sy) in product(masks, repeat=2):
        feasible = {i for i in rows if x[i] and y[i] and
                    all(i == j or ((x[i] < x[j] or x[i] > x[j]) and
                                   (y[i] < y[j] or y[i] > y[j])) for j in rows)}
        for side in product((0, 1), repeat=n):
            passing = {i for i in feasible if all(side[i] != side[j] or
                       (x[i] < x[j]) == (y[i] < y[j]) for j in rows)}
            for sel in choices:
                if not set(sel) <= passing:
                    continue
                a = len(sel)
                partial += 0 < a < n
                bits = tuple(side[i] for i in sel)
                first = sorted(sel, key=lambda i: len(x[i]))
                second = sorted(sel, key=lambda i: len(y[i]))
                for k in (0, 1):
                    assert [i for i in first if side[i] == k] == [
                        i for i in second if side[i] == k]
                for b, c in product(range(h+1), repeat=2):
                    blocks = []
                    for mat, order, size in [(sx, first, b), (sy, second, c)]:
                        for j in range(size):
                            col = [j in mat[i] for i in order]
                            assert col == sorted(col)
                            blocks.append(tuple(j in mat[i] for i in sel))
                    if b and c and a >= 2:
                        ties += len(set(zip(*blocks))) < a
                    key = (bits, b, c)
                    bins.setdefault(key, set()).add(tuple(blocks))
                    tests += 1
    for (bits, b, c), possible in bins.items():
        a = len(bits)
        assert len(possible) <= factorial(a)*2**a*(a+1)**(b+c)
    assert partial and ties
    print("selections with column restrictions", tests, "restricted ties", ties,
          "partial selections before restriction", partial)


def tail():
    tests = large = 0
    for r, v in [(1, 6), (2, 9), (5, 12)]:
        q = 32*(r+8)
        for a in range(v+1):
            for b in range(v-a+1):
                c = v-a-b
                assert (a+1)**(b+c) <= 2**(2*v)*factorial(b)*factorial(c)
        # Test all error indices for the abstract numerical hypotheses.
        # No claim that these small v can accommodate the full layout.
        for k in (q*v//2, q*v//2+1):
            for t in range(1, k+1):
                power = (r+5)*v + r*t + v*t + t*t//4 + comb(k-t, 2) + 2*t
                factor = comb(k, t)*(3*q)**t
                assert factor.bit_length() + power <= comb(k, 2)
                tests += 1
        # Actual structural offset. Test both endpoints and the middle
        # using the proved k^2 <= 2^(k/8), without building a huge binomial.
        s = 1 + sum(lengths(q, r, True))
        v = 3*(2*s//(3*q)+1)
        for k in (q*v-s, 2*q*v-s, 19*q*v-s):
            assert q*v >= 2*s and k >= q*v//2 and k*k <= 1 << (k//8)
            for t in (1, 2, 3, k//2, k-1, k):
                power = (r+5)*v + r*t + v*t + t*t//4 + comb(k-t, 2) + 2*t
                assert (k//8)*t + power <= comb(k, 2)
                large += 1
    print("tail parts", tests, "full offset controls", large)


if __name__ == "__main__":
    cutoffs()
    matrices()
    tail()
