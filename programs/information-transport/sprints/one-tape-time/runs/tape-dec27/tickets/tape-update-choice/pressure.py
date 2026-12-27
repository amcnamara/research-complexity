"""Exact finite checks for intervals.md, density.md, floor.md and linear.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

directions = (-1, 1)
stats = Counter()


def kernel(hazard, x, direction):
    """Reflecting persistent walk. Silent returns can traverse the same cut forever."""
    n = len(hazard)
    position = x
    survival = F(1)
    out = [F(0)] * n
    crossings = {}
    for _ in range(2*n):
        p = hazard[position]
        out[position] += survival*p
        survival *= 1-p
        y = position + direction
        if not 0 <= y < n:
            direction = -direction
        else:
            crossings.setdefault((min(position, y), direction), survival)
            position = y
    assert position == x
    if survival < 1:
        out = [v/(1-survival) for v in out]
        assert sum(out) == 1
    return out, crossings


def intervals(hazard, eta, t):
    n = len(hazard)
    sites = range(n)
    mu, cross = {}, {}
    for x, q in product(sites, directions):
        mu[x, q], cross[x, q] = kernel(hazard, x, q)
    # Whole-measure domination and equality on the far side, using the
    # first-crossing coefficient rather than the expected crossing count.
    for (x, q), row in mu.items():
        for b in range(n-1):
            v, d = (b+1, 1) if x <= b else (b, -1)
            p = cross[x, q][b, d]
            scaled = [p*z for z in mu[v, d]]
            assert all(y >= z for y, z in zip(row, scaled))
            assert all(row[u] == scaled[u] for u in sites if (u <= b) != (x <= b))
            stats["cut comparisons"] += 1

    def mass(src, J):
        return sum(mu[src][u] for u in J)

    def active(b, J):
        return {(x, q) for x in (b, b+1) for q in directions if mass((x, q), J) > eta}

    def opt(I, ok):
        # For every target, maximize the chance of a visit per starting
        # cell by choosing a direction afresh with full state information.
        H = {(x, y): F(x == y) for x, y in product(I, I)}
        for _ in range(t):
            H = {(x, y): (F(1) if x == y else
                           max(sum(mu[x, q][z]*H[z, y] for z in I if (x, z) in ok)
                               for q in directions)) for x, y in product(I, I)}
        return H

    def rec(I, r):
        assert all(len(active(b, I)) <= r for b in I[:-1])
        if r == 0 or len(I) == 1:
            ok = {(x, x) for x in I}
        else:
            # For each possible left endpoint, retain the furthest witness.
            spans = {}
            for i, x in enumerate(I):
                for j, y in enumerate(I):
                    if i >= j:
                        continue
                    for src, tail in [((x, q), I[j:]) for q in directions] + [
                            ((y, q), I[:i+1]) for q in directions]:
                        if mass(src, tail) > 2*eta:
                            spans[x] = (y, src)
            which, pieces, kids = {}, [], {}
            a = I.start
            block = 0
            while a < I.stop:
                z, src = max([(a, (a, 1))] + [v for x, v in spans.items() if x <= a])
                which.update((u, block) for u in range(a, z+1))
                block += 1
                count = 0
                while a <= z:
                    end = a+1
                    while end <= z and mass(src, range(a, end+1)) <= eta**2:
                        end += 1
                    J = range(a, end)
                    for b in J[:-1]:
                        assert active(b, J) < active(b, I)
                        stats["strict active-set drops"] += 1
                    pieces.append(J)
                    kids[J] = rec(J, r-1)
                    a = end
                    count += 1
                assert count <= 2 + 2/eta**2
            assert sum(map(len, pieces)) == len(I)
            owner = {x: J for J in pieces for x in J}
            ok = set()
            for x in I:
                far = [y for y in I if abs(which[x]-which[y]) > 1]
                for q in directions:
                    assert mass((x, q), far) <= 4*eta
                for y in I:
                    J = owner[x]
                    if y not in far and (y not in J or (x, y) in kids[J][0]):
                        ok.add((x, y))
        for x, q in product(I, directions):
            loss = sum(mu[x, q][y] for y in I if (x, y) not in ok)
            assert loss <= (4*r+2)*eta
            stats["positive omitted tails"] += int(loss > 0)
        H = opt(I, ok)
        if r and len(I) > 1:
            for J in pieces:
                K = kids[J][1]
                for y in J:
                    rhs = t * sum(mu[v, q][z] * K[z, y]
                                  for v in {J.start, J.stop-1} for q in directions for z in J)
                    for x in I:
                        assert H[x, y] <= rhs + (K[x, y] if x in J else 0)
                        stats["last entrance inequalities"] += 1
        return ok, H
    rec(sites, 4)
    stats["walks"] += 1


def excursions():
    # Each visit to the old anchor picks a side with probabilities depending
    # on its current bit. A failed trip returns and toggles the bit. Sum the
    # geometric series before comparing the law of the last departure.
    for p, q in product([F(1, 2), F(1, 7), F(1, 997)], repeat=2):
        left = [p/3, 2*p/3, F(0), F(0)]
        right = [F(0), F(0), 3*q/4, q/4]
        a, b = F(2, 3), F(1, 5)
        fail0 = 1 - a*p - (1-a)*q
        fail1 = 1 - b*p - (1-b)*q
        scale = 1 - fail0*fail1
        actual = [(a*x+(1-a)*y+fail0*(b*x+(1-b)*y))/scale for x, y in zip(left, right)]
        lastL = (a+fail0*b)*p/scale
        lastR = (1-a+fail0*(1-b))*q/scale
        assert sum(actual) == lastL + lastR == 1
        assert actual == [lastL*x/p+lastR*y/q for x, y in zip(left, right)]
        stats["old-bit mixtures"] += 1


def ceil_log2(x):
    k = 0
    while 2**k < x:
        k += 1
    return k


def importance():
    # Two gaps, two possible sites each, two local lengths, one label.
    # A short split fixes an assignment affecting the next gap's true law.
    # Both orders use the SAME samples from each key.
    keys = tuple(product(range(2), repeat=2))
    pi = {k: (F(1, 5) if sum(k) % 2 else F(3, 4)) for k in keys}

    def outcomes(bit, gap, prev_location, draws):
        row = []
        for h in (0, 1):
            a = 1 + (bit + gap + h + 2*prev_location) % 4
            for y in (0, 1):
                key = (gap, h)
                if draws is not None and draws[key] != y:
                    continue
                rho = (pi[key] if y else 1-pi[key])
                r = F(a if y else 5-a, 10)
                b = 1 + 4*ceil_log2(h+2) + ceil_log2(r/rho)
                row.append((y, b, r if draws is None else r/rho))
        assert sum(w / 2**b for _, b, w in row) <= 1
        return row

    def score(word, cap, draws):
        ans = F(0)
        for first in (0, 1):
            second = 1-first
            for x, b, p in outcomes(word[0], first, 0, draws):
                for y, c, q in outcomes(word[1], second, x, draws):
                    if b+c <= cap and x+y == word[2]:
                        ans += p*q/2
        assert ans <= 2**cap
        return ans

    for word in product(range(2), repeat=3):
        for cap in range(9, 25):
            target = score(word, cap, None)
            mean = F(0)
            for values in product(range(2), repeat=4):
                draws = dict(zip(keys, values))
                prob = F(1)
                for key, y in draws.items():
                    prob *= pi[key] if y else 1-pi[key]
                mean += prob * score(word, cap, draws)
            assert mean == target
            stats["capped scores"] += 1
    # If a sample were also used for earlier failed attempts, the same
    # importance factor could occur twice. Its second moment is too large.
    p = F(1, 5)
    assert p*(1/p)**2 == 5 != 1


if __name__ == "__main__":
    rng = Random(7703)
    for n in (4, 7, 10, 13):
        for hazard in ([F(0)]*(n-1)+[F(1)], [F(1)]+[F(0)]*(n-1),
                       [F(1, 2**12)]*(n-1)+[F(1)], [F(1)]+[F(1, 2**12)]*(n-1)):
            intervals(hazard, F(1, 7), 3)
        for j in range(15):
            hazard = [F(0) if j == 0 else F(1, 2**rng.choice([0, 1, 2, 5, 8])) for _ in range(n)]
            intervals(hazard, F(1, rng.choice([5, 11, 17])), 3)
    excursions()
    importance()
    assert stats["strict active-set drops"] and stats["positive omitted tails"]
    for name in sorted(stats):
        print(name, stats[name])
