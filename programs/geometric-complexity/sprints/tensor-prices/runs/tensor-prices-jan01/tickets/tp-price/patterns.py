"""Two-label and loss checks for the fixed frequency construction."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def check(r):
    m = r-1
    pins = (2*m, 2*m+1)

    def law(a, t):
        for pin in pins:
            yield {pin}, (F(1, 4)+(len(a)-2)*t)/2
            for i in range(2*m):
                yield {pin, i}, (F(1, 8*m)-int(i in a)*t)/2
        yield set(pins), F(1, 4)+t
        for i, j in product(range(m), range(2*m)):
            if j not in (i, i+m):
                yield {i, i+m, j}, F(1, 4*m*(2*m-2))
        if t:
            yield a, t

    center = list(law(set(), F(0)))
    # The last r labels are uniform fillers. Sum over ordered patterns.
    for i, j in combinations(range(3*r), 2):
        cases = [F(0)]*4
        for mask, prob in center:
            y = r-len(mask)
            if i >= 2*r:
                for a, b in product(range(2), repeat=2):
                    if y >= a+b:
                        cases[2*a+b] += prob*F(comb(r-2, y-a-b), comb(r, y))
            elif j >= 2*r:
                cases[2*int(i in mask)] += prob*(r-y)/r
                cases[2*int(i in mask)+1] += prob*y/r
            else:
                cases[2*int(i in mask)+int(j in mask)] += prob
        assert sum(cases) == 1 and min(cases) >= F(1, 16*r*r)
    sets = [{i for i in range(m) if v >> i & 1} for v in range(2**m)]
    for b in sets:
        word = b | set(pins) | {i+m for i in range(m) if i not in b}
        assert all(len(word & mask) in (1, 2) for mask, _ in center)
        assert all(len(word & a) == len(b & a) for a in sets)
    for a in sets:
        current = list(law(a, F(1, 16*m)))
        assert sum(v for _, v in current) == 1
        assert all(f == g and v >= u/2 for (f, u), (g, v) in zip(center, current))
        freq = [sum(v for mask, v in current if i in mask) for i in range(2*r)]
        assert freq == [F(1, 2*m)]*(2*m) + [F(1, 2)]*2
        assert sum((r-len(mask))*v for mask, v in current) == r-2
    return 4*comb(3*r, 2), len(sets)**2


if __name__ == "__main__":
    print("patterns and word comparisons",
          tuple(map(sum, zip(*(check(r) for r in range(4, 10))))))
