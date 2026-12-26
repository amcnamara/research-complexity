"""Checks for opposite-parity folds, separating intervals and simultaneous cuts."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random
from distance import rank


def kernel(x, t=8):
    return 1+t*x*(x-1)


def fold_parts(x, s, b):
    # Center after s-b prior folds, original bit s is a virtual one.
    j = b-1
    current = x >> j & 1
    previous = (x >> b & 1) if b < s else 1
    tail = x % (1 << j)
    mag = tail if current else 1+sum((1-(x >> i & 1)) << i for i in range(j))
    assert mag == (tail if current else (1 << j)-tail)
    return mag if previous == current else -mag


def heights(x, s):
    z = x
    data = []
    for b in range(s, 0, -1):
        diff = fold_parts(x, s, b)
        assert diff == z-(1 << (b-1))
        data.append((max(0, diff), max(0, -diff)))
        z = abs(diff)
    assert z == 1-x % 2  # the last center is odd, the earlier ones even
    return data


def parity():
    s = 9
    f = [heights(x, s) for x in range(1 << s)]
    n = 1 << (s-1)
    for i, j in product(range(n), repeat=2):
        p = sum(a*d+b*c for (a, b), (c, d) in zip(f[2*i], f[2*j+1]))
        assert p == (i-j)*(i-j-1)
    # The half-integer gap disappears exactly at T = 4.
    assert kernel(F(1, 2), 4) == 0 and kernel(F(1, 2)) < 0
    print("opposite-parity pairs", n*n, "digit checks", s*len(f))


def cuts():
    # Exact test on the twelve bits of K_{2,2}. Test all cuts containing
    # between one and three core bits, including both orientations.
    edges = list(product(range(2), repeat=2))
    def value(word):
        b = lambda i: word >> i & 1
        return sum(8**i*(b(u)+b(4+i)-b(2+v)-b(8+i))
                   for i, (u, v) in enumerate(edges))
    assignments = list(map(value, range(4096)))
    tests = gaps = 0
    for mask in range(4096):
        if mask & 15 in (0, 15):
            continue
        row = lambda i: mask >> i & 1
        chosen = []
        for i, (u, v) in enumerate(edges):
            if row(u) == row(2+v):
                continue
            if all(u != edges[j][0] and v != edges[j][1] for j in chosen):
                chosen.append(i)
        assert chosen
        def witness(z):
            word = sum((z >> a & 1)*((1 << edges[i][0])+(1 << (2+edges[i][1])))
                       for a, i in enumerate(chosen))
            for i, (u, v) in enumerate(edges):
                if i not in chosen:
                    word |= (word >> (2+v) & 1) << (4+i)
                    word |= (word >> u & 1) << (8+i)
            assert assignments[word] == 0
            return word & mask, word & (4095 ^ mask)
        selected = [witness(z) for z in range(1 << len(chosen))]
        ts = [assignments[r] for r, c in selected]
        assert len(set(ts)) == len(ts)
        mat = [[kernel(assignments[r | c]) for _, c in selected] for r, _ in selected]
        assert mat == [[kernel(a-b) for b in ts] for a in ts]
        assert min(map(min, mat)) > 0
        if len(ts) >= 3:
            assert rank(mat) == 3
        seq = sorted(ts)
        for a, b in zip(seq, seq[1:]):
            t = a+F(1, 2)
            assert a < t < b and kernel(t-a) == -1
            gaps += 1
        tests += 1
    print("oriented cuts", tests, "forbidden intervals", gaps)


def neighborhoods():
    rng = Random(206)
    cases = 0
    for h in (6, 10, 14):
        perms = [rng.sample(range(h), h) for _ in range(64)]
        for transpose in (False, True):
            sets = [set() for _ in range(h)]
            for perm in perms:
                for x, y in enumerate(perm):
                    i, j = (y, x) if transpose else (x, y)
                    sets[i].add(j)
            for a in range(1, h//2+1):
                for A in combinations(range(h), a):
                    assert 2*len(set.union(*(sets[i] for i in A))) >= 3*a
                    cases += 1
    print("neighborhood inequalities", cases)


if __name__ == "__main__":
    parity()
    cuts()
    neighborhoods()
