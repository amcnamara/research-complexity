"""Fixed small cases for order-span. Standard library, exact arithmetic only."""

from fractions import Fraction
from itertools import permutations, product

I = range(2)


def bits(n):
    return product(I, repeat=n)


def orders():
    # Labels 0,1 are left, 2,3 right. Keep multiplicity for the uniform law.
    def row(order):
        return tuple(int(order.index(a) < order.index(2+j)) for a in I for j in I)

    all_rows = [row(o) for o in permutations(range(4))]
    assert len(set(all_rows)) == 14
    right_fixed = {row(o) for o in permutations(range(4)) if o.index(2) < o.index(3)}
    assert right_fixed == {tuple(int(j >= gaps[a]) for a in I for j in I)
                           for gaps in product(range(3), repeat=2)}
    for i, a, j in product(I, repeat=3):
        first = (1-a,) + tuple(range(2, 2+j))
        end = tuple(range(3+j, 4))
        x, y = (row(first + pair + end) for pair in ((a, 2+j), (2+j, a)))
        assert x in right_fixed and y in right_fixed
        changes = [(x[k]-y[k]) * int(i == h) for h in I for k in range(4)]
        assert changes == [int(l == i*4+a*2+j) for l in range(8)]
    for a, j, b, k in product(I, repeat=4):
        ctr = sum((2*x[2*a+j]-1)*(2*x[2*b+k]-1) for x in all_rows)
        assert Fraction(ctr, 4*len(all_rows)) == Fraction((a == b)+(j == k), 12) + \
            Fraction(int((a, j) == (b, k)), 12)
    print("Orders: 196 arrays, 81 fixed-right, 8 swaps, 16 covariance entries")


def secondary():
    # Two outer selectors, two inner selectors, two data and two right labels.
    # Compare ten times the anchor price plus a secondary direction to all words.
    universe = list(bits(8))
    nrows = pairs = crossings = 0
    for i, rights in product(I, [(0,), (1,), (0, 1)]):
        coords = list(product(I, rights))
        if len(rights) == 1:
            data = list(bits(2))
            by_row = [dict(zip(coords, d)) for d in data]
        else:
            by_row = [{(a, j): int(a < pos[j]) for a, j in coords}
                      for pos in product(range(3), repeat=2)]
        arrays = list(product(by_row, repeat=2))
        endpoints = []
        for B in arrays:
            for h, j in product(I, rights):
                # Tie-break by label on insertion in the same gap.
                def key(k):
                    return sum(B[h][a, k] for a in I), k

                x = tuple(B[h][a, j] for a in I)
                z = tuple(int(k in rights and key(k) < key(j)) for k in I)
                prefix = (1-i, i, 1-h, h) + x
                before = prefix + z
                after = prefix + tuple(int(k == j or z[k]) for k in I)
                assert sum(a != b for a, b in zip(before, after)) == 1
                assert len(rights) > 1 or z == (0, 0)
                endpoints.append((B, h, j, before, after))
        pairs += len(endpoints)
        for A in arrays:
            nrows += 1

            def score(v, W):
                y, e, x, z = (v[k:k+2] for k in range(0, 8, 2))
                base = 100*(1-(sum(y)-1)**2) + y[i] + 10*(1-(sum(e)-1)**2)
                base -= sum(z[k] for k in I if k not in rights)
                return base + sum(W[a, j] * (x[a]*z[j] - sum(
                    e[h] * (z[j] if A[h][a, j] else x[a]) for h in I))
                    for a, j in coords)

            weights = {c: 1 for c in coords}
            values = {v: score(v, weights) for v in universe}
            winners = {v for v in universe if values[v] == 111}
            assert max(values.values()) == 111
            expected = set()
            for h, x, z in product(I, bits(2), bits(2)):
                if any(z[j] for j in I if j not in rights):
                    continue
                if all((z[j] <= x[a] if A[h][a, j] else x[a] <= z[j])
                       for a, j in coords):
                    expected.add((1-i, i, 1-h, h) + x + z)
            assert winners == expected
            for B, h, j, before, after in endpoints:
                if B is A:
                    assert {before, after} <= winners
                delta = values[before]-values[after]
                for a, k in coords:
                    w = {**weights, (a, k): 2}
                    diff = score(before, w) - score(after, w) - delta
                    assert diff == int(j == k) * (A[h][a, k]-B[h][a, k])
                    crossings += 1
    print(f"Secondary: {nrows} prices x 256 words, {pairs} edges, {crossings} slopes")


def block(k):
    # One of the independent blocks in (11), with either one or two groups.
    b = 2 // k
    p = 2*b

    def option(i, mark, data):
        x = tuple(int(a//2 == i//k) * data[a % 2] for a in range(p))
        e = (1-i, i)
        return x + tuple(mark*x for x in e) + e

    zero = (0,)*(p+4)
    words = {zero}
    for i in I:
        words.add(option(i, 0, (0, 0)))
        words.update(option(i, 1, d) for d in bits(2))
    assert len(words) == 11
    cases = tied = 0
    for price in product((-1, 0, 1), repeat=p+4):
        values = {v: sum(a*x for a, x in zip(v, price)) for v in words}
        top = max(values.values())
        predicted = {zero} if top == 0 else set()
        scores = [0]
        for i in I:
            start = 2*(i//k)
            x = price[start:start+2]
            gap = price[p+i] + sum(max(0, a) for a in x)
            score = price[p+2+i] + max(0, gap)
            scores.append(score)
            if score == top:
                if gap <= 0:
                    predicted.add(option(i, 0, (0, 0)))
                if gap >= 0:
                    predicted.update(option(i, 1, d) for d in bits(2)
                                     if all(a == 0 or c == (a > 0) for a, c in zip(x, d)))
        assert max(scores) == top
        assert predicted == {v for v in words if values[v] == top}
        tied += len(predicted) > 1
        cases += 1

    # Twice the half-integer prices in the two banks and the tied readout.
    responses = [set() for _ in range(p)]
    maps = set()
    for alpha, beta in product(bits(p), ((0, 0), (1, 0), (0, 1))):
        x = tuple(8*c-3 for c in alpha)
        u = tuple(14*(2*c-1) for c in beta)
        z = tuple(-max(0, u[i]+sum(max(0, x[a]) for a in range(p) if a//2 == i//k))
                  for i in I)
        price = x + u + z
        ends = [option(i, beta[i], tuple(beta[i]*alpha[a+2*(i//k)] for a in I))
                for i in I]
        for chosen in (-1, 0, 1):
            perturbed = price[:-2] + tuple(z[i]+(1 if i == chosen else -1) for i in I)
            values = {v: sum(a*x for a, x in zip(v, perturbed)) for v in words}
            assert {v for v in words if values[v] == max(values.values())} == \
                {zero if chosen == -1 else ends[chosen]}
        for a in range(p):
            q = tuple(v[a] for v in ends)
            r = tuple(beta[i] * int(i//k == a//2) for i in I)
            assert q == tuple(alpha[a]*v for v in r)
            responses[a].add((tuple(m-n for m, n in zip(r, q)), q))
        maps.add(tuple(sum(v[a:p:2]) for v in ends for a in I))
    assert {tuple(int(a == h) for a in range(4)) for h in range(4)} <= maps
    assert {len(s) for s in responses} == {2*k + 1}
    print(f"Group size {k}: {cases} prices, {tied} ties, {2*k+1} data responses")


def square():
    for x, y in product(range(-3, 4), repeat=2):
        assert max(max(0, x), y) + max(0, min(x, y)) == max(x, 0) + max(y, 0)
    assert [int(x > 0 and x > y) for x, y in ((2, -1), (2, 1), (1, 2))] == [1, 1, 0]
    print("Square: 49 prices and three strict continuations")


if __name__ == "__main__":
    orders()
    secondary()
    block(1)
    block(2)
    square()
