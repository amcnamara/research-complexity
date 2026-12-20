"""Exact checks on cubic log weights, without constructing irrational probabilities."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


def main():
    rng = Random(2312)
    sites = range(6)
    words = list(product((0, 1), repeat=6))
    H = {e: rng.randrange(-17, 18) for d in (1, 2, 3)
         for e in combinations(sites, d)}
    # Include one dominant third coordinate and both coefficient signs.
    H[0, 1, 5] = 10**30
    H[2, 3, 5] = -(10**27)

    def diff(x, *t):
        return sum(a * prod(x[i] for i in e if i not in t)
                   for e, a in H.items() if set(t) <= set(e))

    height = {x: diff(x) for x in words}
    cap = max(height.values())
    grad = {x: [diff(x, i) for i in sites] for x in words}
    mids = set()
    for x, y in product(words, repeat=2):
        z = tuple(F(i+j, 2) for i, j in zip(x, y))
        mids.add(z)
        chord = sum((grad[x][i]-grad[y][i])*(y[i]-x[i]) for i in sites)
        assert 8*diff(z) == 4*(height[x]+height[y])+chord

    directions = 0
    for z in sorted(mids):
        pairs = [(i, i+1) for i in (0, 2) if z[i] == z[i+1] == F(1, 2)]
        rest = [i for i in sites if z[i] == F(1, 2)
                and all(i not in pair for pair in pairs)]
        if not pairs:
            continue
        total = 0
        linear = [0]*len(pairs)
        for v in product((-1, 1), repeat=len(rest)):
            slopes = [sum(diff(z, i, j, k)*s for k, s in zip(rest, v))
                      for i, j in pairs]
            base = [diff(z, i, j) for i, j in pairs]
            weights = [a/4+F(b, 8) for a, b in zip(base, slopes)]
            for h, b in enumerate(slopes):
                linear[h] += abs(b)
            w = list(z)
            for k, s in zip(rest, v):
                w[k] += F(s, 2)
            prediction = diff(w) + sum(map(abs, weights))
            exact = 0
            for u in product((-1, 1), repeat=len(pairs)):
                for (i, j), s, a in zip(pairs, u, weights):
                    w[i], w[j] = int(s > 0), int(s*(1 if a >= 0 else -1) > 0)
                exact += height[tuple(w)]
            assert exact == prediction * 2**len(pairs)
            total += prediction
            directions += 1
        denom = 2**len(rest)
        assert total <= cap*denom
        assert sum(linear) <= 8*(total-diff(z)*denom)
        for (i, j), value in zip(pairs, linear):
            assert 3*value**2 >= denom**2*sum(diff(z, i, j, k)**2 for k in rest)

    masks = 0
    for size in range(2, 9):
        values = [rng.randrange(-123, 124) for _ in range(size)]
        for pins in range(1, size):
            err = []
            for t in combinations(range(size), pins):
                err.append(F(size, pins)*sum(values[i] for i in t)-sum(values))
                masks += 1
            assert sum(err) == 0
            assert sum(e*e for e in err) / len(err) <= (
                2*F(size-pins, pins)*sum(x*x for x in values))
    print(f"{len(words)**2} chords, {len(mids)} midpoints, "
          f"{directions} optimized directions, {masks} pin masks")


if __name__ == "__main__":
    main()
