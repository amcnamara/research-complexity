"""Exact finite checks of the combinatorics in the ordered coverage argument."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial
from fractions import Fraction


def prescriptions():
    # Two disjoint walks. Each visits two levels twice. The last
    # destination is never prescribed. Physical labels include level.
    b = 5
    paths = [[(1, c), (0, c), (1, c+1), (0, c+1)] for c in (0, 2)]
    sites = {p for row in paths for p in row}
    assert len(sites) == 8
    schedule = [(1, 1), (0, 2), (1, 4), (0, 3), (0, 4), (1, 2),
                (1, 1), (0, 0), (1, 3), (0, 2), (0, 1)]
    for r in [2, 3, 4]:
        fixed = Counter()
        for ii in combinations(range(4), r):
            for times in combinations(range(len(schedule)), r):
                for seq in [times, times[::-1]]:
                    forced = tuple((j, schedule[t]) for j, t in zip(ii, seq, strict=True))
                    if all(paths[0][j][0] == y[0] for j, y in forced):
                        fixed[forced] += 1
        expected = 0
        for (a, x), (c, y) in product(fixed.items(), repeat=2):
            prescribed = [p for _, p in a+c]
            if len(set(prescribed)) == 2*r:
                count = Counter(i for i, _ in prescribed)
                expected += x*y*factorial(b-count[0])*factorial(b-count[1])
        ways = hits = 0
        for labels in product(permutations(range(b)), repeat=2):
            multiplicity = 1
            for row in paths:
                realized = [(i, labels[i][j]) for i, j in row]
                multiplicity *= sum(n for forced, n in fixed.items()
                                    if all(realized[j] == p for j, p in forced))
            ways += multiplicity
            hits += bool(multiplicity)
        assert ways == expected and hits <= ways
        assert ways <= (2*comb(4, r)*comb(len(schedule), r))**2 * factorial(b)**2
        print("selected sites per walk, fitted layouts, embeddings", r, hits, ways)


def exact_names():
    # For each direction prescribe labels 0,1 in two adjacent physical
    # levels. A P wire may step past the randomized columns.
    b = 4
    f = factorial(b)
    answer = [Counter(), Counter()]
    for levels in product(permutations(range(b)), repeat=3):
        for direction in [0, 1]:
            claims = []
            for i in ([2, 1] if direction == 0 else [0, 1]):
                for x in [0, 1]:
                    col = levels[i].index(x)+direction
                    if col < b:
                        claims.append(levels[i+2*direction-1][col])
            if len(claims) == 4:
                answer[direction][tuple(claims)] += 1
    bound = f*factorial(b-2)**2
    assert sum(answer[0].values()) == f**3
    assert max(answer[0].values()) == bound
    assert 0 < max(answer[1].values()) <= bound
    print("exact claims, max S, max P, bound", 4, *[max(c.values()) for c in answer], bound)


def walks():
    total = 0
    for R in range(2, 15, 2):
        for word in product([0, 1], repeat=R):
            i = j = 0
            largest = 0
            visited = set()
            for t, letter in enumerate(word):
                assert 2*j-i == t and (i, j) not in visited
                visited.add((i, j))
                largest = max(largest, abs(i))
                i += 2*letter-1
                j += letter
            assert 2*j-i == R and 0 <= j <= R and largest <= R
            total += 1
    print("walks", total)


def exclusions():
    for R in range(2, 65, 2):
        for w in range(1, R+1):
            # Exact integer fractions after the discards.
            rest = Fraction(1, 2)-Fraction(2, 16)-Fraction(1, 8)
            rest -= Fraction((2*w+1)*(R+1), 128*w*R)
            assert rest >= Fraction(1, 8)
            degree = (4*w+1)*(2*R+1)
            assert rest/degree >= Fraction(1, 128*w*R)
    for b in range(1, 97):
        for u in range(b+1):
            # Compare the mean of the u largest factors with the total mean.
            assert (factorial(b)//factorial(b-u))**b >= factorial(b)**u
    print("overlap bounds through 64 and factorial ratios through 96")


def residue_check():
    # Check all starts, including early exits and incomplete top groups.
    b, d = 37, 8
    trials = exits = 0
    for R in range(2, 25, 2):
        for w in range(1, R+1):
            v = min(w, R//2)
            chosen = {i-t for i in range(1, 2*d+1, v) for t in (0, 1)}
            order = sorted(((i, j) for i in chosen for j in range(b)),
                           key=lambda x: ((2*x[1]-x[0]) % R, x))
            index = {p: t for t, p in enumerate(order)}
            for i in range(2, 2*d+1, 2):
                a = 1+v*((i-1)//v)
                for j in range(b):
                    x, y = i, j
                    last = -1
                    seen = 0
                    trials += 1
                    for step in range(R):
                        assert 0 <= i-x <= w
                        if step >= i-a:
                            assert x in [a, a-1]
                            pos = index[x, y]
                            if pos <= last:
                                pos += len(order)
                            assert last < pos < 2*len(order)
                            last = pos
                            seen += 1
                        if x >= a:
                            x -= 1
                        else:
                            x, y = x+1, y+1
                        if y == b:
                            exits += 1
                            break
                    else:
                        assert seen >= R//2
    print("ordered starts, early exits", trials, exits)


if __name__ == "__main__":
    residue_check()
    walks()
    exclusions()
    exact_names()
    prescriptions()
