"""Literal expansion of adjacent-layer corrections with exact rational weights."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, lcm, prod

GRID = 512
UNIT = {(0, 0): Q(1)}


def slots(n, k):
    return GRID if 2*k <= n else GRID*n//(2*k)


def combine(*summands):
    out = Counter()
    for scale, f in summands:
        for mask, a in f.items():
            out[mask] += scale*a
    return {mask: w for mask, w in out.items() if w}


def multiply(*terms):
    out = Counter()
    for choice in product(*(f.items() for f in terms)):
        pos = neg = 0
        w = Q(1)
        for (p, q), c in choice:
            pos |= p
            neg |= q
            w *= c
        if not pos & neg:
            out[pos, neg] += w
    return {mask: w for mask, w in out.items() if w}


def excess(cells):
    return {(x | y, sum(cells[:a])): Q(1)
            for a, x in enumerate(cells) for y in cells[a+1:]}


def literal_proof(n):
    m = 2*n
    rows = [tuple(1 << (i*n+j) for j in range(n)) for i in range(m)]
    holes = list(zip(*rows))
    base = combine(*[(1, excess(line)) for line in holes],
                   *[(-1, excess(line)) for line in rows],
                   *[(1, {(0, sum(line)): Q(1)}) for line in rows])

    @cache
    def proxy(k, j):
        a = slots(n, k)
        line = holes[j]
        empty = {(0, sum(line)): Q(1)}
        if a == GRID:
            return empty, {}
        windows = Counter(tuple(line[l % m] for l in range(u*m//GRID, (u+a)*m//GRID))
                          for u in range(GRID))
        assert all(sum(w for win, w in windows.items() if x in win) == a for x in line)
        assert all(len(win)*k <= n*n+k for win in windows)
        f = combine((1-Q(GRID, a), UNIT),
                    *((Q(w, a), {(0, sum(win)): Q(1)}) for win, w in windows.items()))
        r = combine((1, excess(line)), *((-Q(w, a), excess(win))
                                         for win, w in windows.items()))
        # Check the correction on every line including multiple marks.
        for mask in range(1 << m):
            board = sum(x for i, x in enumerate(line) if mask >> i & 1)
            value = sum(c for poly in (f, r) for (p, q), c in poly.items()
                        if p & board == p and not q & board)
            assert value == (mask == 0)
        return f, r

    def f(k, j):
        return proxy(k, j)[0]

    def delta(k, j):
        return proxy(k, j)[1]

    proof = Counter()
    raw = 0
    for k in range(n+1):
        weight = Q((-1)**k, n*comb(n+k, k))
        for s in combinations(range(n), k):
            def pay(factor, *terms):
                nonlocal raw
                if factor:
                    block = multiply(factor, *terms)
                    raw += sum(abs(a*weight) for a in block.values())
                    for mask, v in block.items():
                        proof[mask] += weight*v

            pay(base, *(f(k, i) for i in s))
            # Subtract the discrepancies. A new hole changes the sampling
            # scale on the old holes one at a time.
            for j in range(n):
                if j in s:
                    pay(combine((-1, delta(k, j))), *(f(k, i) for i in s if i != j))
                else:
                    pay(combine((-1, delta(k+1, j))), *(f(k, i) for i in s))
                    for t, i in enumerate(s):
                        pay(combine((1, delta(k, i)), (-1, delta(k+1, i))), f(k+1, j),
                            *(f(k+1, h) for h in s[:t]), *(f(k, h) for h in s[t+1:]))
    proof = {mask: w for mask, w in proof.items() if w}
    masks = list(map(sum, rows+holes))
    den = lcm(*(v.denominator for v in proof.values()))
    total = [0]*(1 << (m*n))
    width = 0
    for (p, q), c in proof.items():
        assert not p & q
        assert (any(q & line == line for line in masks[:m]) or
                any((p & line).bit_count() >= 2 for line in masks))
        width = max(width, (p | q).bit_count())
        allowed = (len(total)-1) ^ (p | q)
        subset = allowed
        a = int(den*c)
        while True:
            total[p | subset] += a
            if not subset:
                break
            subset = (subset-1) & allowed
    assert max(total) == min(total) == den
    assert width <= n*n+3*n
    cost = sum(map(abs, proof.values()))
    assert cost <= raw
    print(f"n={n} boards={len(total)} support={len(proof)} degree={width} "
          f"mass={cost} peak={max(map(abs, proof.values()))} common denominator={den}")


def layer_check(n):
    worst = Q(0)
    degree = 0
    for k in range(n//2, n+1):
        kp = min(k+1, n)
        a = slots(n, k)
        an = slots(n, kp)
        assert GRID//2 <= an <= a <= GRID
        x = Q(k, n)
        charge = 2*Q(GRID, an)-1
        assert charge <= max(1, 4*x-1)+Q(4, n)+Q(8, GRID-2)
        worst = max(worst, Q(comb(n, k), comb(n+k, k))*charge**k)
        degree = max(degree, k*((2*n*a+GRID-1)//GRID)+2*n)
    assert degree <= n*n+3*n
    print(f"n={n} width bound={degree} max weighted tail factor={float(worst):.6g}")


if __name__ == "__main__":
    for n in range(1, 4):
        literal_proof(n)
    for n in (4, 5, 10, 20, 40, 81, 160, 320, 640):
        layer_check(n)
