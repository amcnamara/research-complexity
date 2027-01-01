"""Exact tests of active sets, equation rank and cycle counts."""
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial
from collections import Counter


def signed(t):
    for p in permutations(range(t)):
        for signs in product((1, -1), repeat=t):
            yield tuple(zip(p, signs))


def rank(rows):
    basis = {}
    for row in rows:
        row = {x: F(y) for x, y in row.items() if y}
        while row:
            k = min(row)
            z = row[k]
            if k not in basis:
                basis[k] = {x: v/z for x, v in row.items()}
                break
            for x, v in basis[k].items():
                row[x] = row.get(x, 0) - z*v
                if row[x] == 0:
                    del row[x]
    return len(basis)


def graph(t, s):
    pos = list(range(t))
    for i, j, sign in product(pos, pos, (-1, 1)):
        yield (i, j, sign, -1, 0), {('z', i, j): sign}, 1
        for k, a in product(range(s), (-1, 1)):
            yield (i, j, sign, k, a), {
                ('z', i, j): 2*sign, ('u', i, k): a, ('v', j, k): -a*sign}, 2


def test(t, s):
    normals = list(graph(t, s))
    sample = dict((tag, w) for tag, w, _ in normals)
    for q in signed(t):
        # U=V=0 and the prescribed signed entries in Z, zero off the matching.
        z = {('z', i, j): sign for i, (j, sign) in enumerate(q)}
        tight = set()
        for tag, w, bound in normals:
            slack = bound - sum(v*z.get(k, 0) for k, v in w.items())
            assert slack >= 0
            if slack == 0:
                tight.add(tag)
        assert tight == {tag for tag in sample if q[tag[0]] == tag[1:3]}
        # A moved pair gives one discrepancy per column, as a linear
        # combination of actual coupling normals. Factor 2 clears halves.
        defects = []
        for i, (j, sign) in enumerate(q):
            for k in range(s):
                row = Counter()
                # U_i - sign V_j = ((U_i-V_i)+(U_i+V_i)
                #                    +sign ((U_j-V_j)-(U_j+V_j)))/2.
                for x, y, e, factor in ((i, i, 1, 1), (i, i, -1, 1),
                                          (j, j, 1, sign), (j, j, -1, -sign),
                                          (i, j, sign, -2)):
                    for a in (1, -1):
                        row[x, y, e, k, a] += a*factor
                total = Counter()
                for tag, value in row.items():
                    for coord, entry in sample[tag].items():
                        total[coord] += value*entry
                assert not any(total.values())
                defects.append({key: v for key, v in row.items() if key not in tight})
        assert rank(defects) == s*sum(i != j for i, (j, _) in enumerate(q))
    return (2**t)*factorial(t)


def cycles(p):
    seen = set()
    out = 0
    for i in range(len(p)):
        if i not in seen:
            out += 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return out


def counts():
    total = 0
    poly = [1]
    for t in range(1, 9):
        new = [0]*(t+1)
        for i, a in enumerate(poly):
            new[i] += (t-1)*a
            new[i+1] += a
        poly = new
        tally = Counter(cycles(p) for p in permutations(range(t)))
        assert poly == [tally[i] for i in range(t+1)]
        total += sum(poly)
    return total


def shifted():
    cases = 0
    for t in (1, 2, 4, 8, 16):
        for i, j in permutations(range(t+1), 2):
            rows = []
            for k in range(t):
                r = Counter()
                r[(k+i) % t] += (-1)**((k+i)//t)
                r[(k+j) % t] -= (-1)**((k+j)//t)
                rows.append(r)
            assert rank(rows) == t
            cases += 1
    return cases


if __name__ == "__main__":
    print("three-face equations", {t: test(t, 3) for t in range(1, 6)})
    print("permutation cycle polynomial", counts())
    print("signed shift comparisons", shifted())
