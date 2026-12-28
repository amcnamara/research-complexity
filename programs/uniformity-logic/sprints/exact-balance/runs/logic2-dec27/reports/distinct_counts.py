"""Exact tests for distinct-counts.md. Uses only Python's standard library."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod


def weight(row, x):
    return (prod(v*(v-x) for v in row)
            * prod((v-w)**2 for v, w in combinations(row, 2)))


def direct(u, k, degree, x):
    return sum(k**j * weight(row, x) for j in range(degree+1)
               for row in product(u, repeat=j))


@lru_cache(maxsize=None)
def series(hist, k, degree, x):
    # Any tuple with a repeated value or zero contributes zero.
    return sum(k**j * weight([y for y, _ in seq], x) * prod(h for _, h in seq)
               for j in range(degree+1) for seq in permutations(hist, j))


def table(u, k, degree):
    hist = tuple(sorted(Counter(t for t in u if t).items()))
    return {x: series(hist, k, degree, x) for x in set(u) | {0}}


def signed_fields(row, x):
    # Choose a term of each difference separately, even the two copies
    # of the same factor. An integer below is the number of trial histories.
    fixed = prod(row)
    pairs = [(v, x) for v in row] + list(combinations(row, 2))*2
    factors = [(v, -w) for v, w in pairs]
    return fixed * sum(prod(term) for term in product(*factors))


def interpolation():
    checked = expanded = repeated = 0
    for u in product(range(4), repeat=4):
        d = len(set(u) - {0})
        for bound in (d, d+1):
            f = table(u, 8, bound)
            for x, z in f.items():
                assert z == direct(u, 8, bound, x)
                assert z == f[0] if x == 0 else 1 + 8*abs(z) <= f[0]
                checked += 1
                repeated += int(u.count(x) > 1)
    for j in range(4):
        for row in product((0, 1, 3), repeat=j):
            for x in (0, 1, 3, 7):
                assert signed_fields(row, x) == weight(row, x)
                expanded += 1
    print(checked, "interpolation checks,", repeated,
          "with repeated target,", expanded, "signed expansions")


def parameters(rows, cap=None):
    n = len(rows[0])
    pair = [sum(a*b for i, a in enumerate(t) for j, b in enumerate(t) if i != j)
            for t in rows]
    u = tuple(x for t in rows for x in t) + tuple(pair)
    f = table(u, 8*n*n, len(set(u)-{0}) if cap is None else cap)
    z = f[0]
    approx = [sum((z-f[t[i]])*f[p] for t, p in zip(rows, pair)) for i in range(n)]
    ideal = [sum(int(t[i] > 0 and sum(1 for v in t if v) == 1) for t in rows)
             for i in range(n)]
    return ideal, approx, z*z


def route(counts):
    left, width = 0, len(counts)
    while width > 1:
        width //= 2
        if sum(counts[left:left+width]) >= width:
            left += width
    return left


def selected(counts, scale):
    size = len(counts)
    n = size.bit_length()-1
    assert 1 << n == size and scale > 0

    def p(x):
        return prod(x + (scale << q) for q in range(n+3))**(2*(n+1))

    winners = []
    for i in range(size):
        left, width, good, reflected = 0, size, [], []
        while width > 1:
            width //= 2
            c = sum(counts[left:left+width])
            x = 2*((2*width-1)*scale - 2*c)
            if i >= left+width:
                left += width
                x = -x
            good.append(p(x))
            reflected.append(p(-x))
        if prod(good) > sum(r*prod(good[:j]+good[j+1:])
                            for j, r in enumerate(reflected)):
            winners.append(i)
    return winners


def slots():
    total = crowded = empty = under = negative = 0
    for vals in product(range(3), repeat=8):
        rows = (vals[:4], vals[4:])
        ideal, approx, scale = parameters(rows)
        assert 4*sum(abs(a-scale*i) for a,i in zip(approx, ideal)) <= scale
        target = route(ideal)
        assert ideal[target] == 0
        assert selected(approx, scale) == [target]
        total += 1
        crowded += any(sum(x > 0 for x in t) > 1 for t in rows)
        empty += any(not any(t) for t in rows)
        # Deliberately ignore the actual number of distinct counts.
        _, bad, ref = parameters(rows, cap=1)
        hits = selected(bad, ref)
        assert len(hits) <= 1
        negative += min(bad) < 0
        under += hits != [target]
    assert under > 0
    print(total, "two-slot arrays,", crowded, "with crowding,", empty,
          "with an empty slot,", negative, "negative estimates and", under,
          "changed outcomes using a cap of one")
    for j in (20, 80, 400):
        u = ((1,0,0,0), (0,2**j,0,0))
        exact, approx, scale = parameters(u)
        assert 4*sum(abs(a-scale*i) for a, i in zip(approx, exact)) <= scale
        assert selected(approx, scale) == [route(exact)]
    print("Extreme unequal counts passed")


if __name__ == "__main__":
    interpolation()
    slots()
