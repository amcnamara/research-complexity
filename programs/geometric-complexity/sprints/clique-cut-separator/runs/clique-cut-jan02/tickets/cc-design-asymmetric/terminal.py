"""Tests of the terminal-only comparisons. Exact integer arithmetic."""

from collections import Counter
from itertools import combinations, product
from math import comb, gcd


def collinear_coefficients(Y, L, r, u):
    """Clear the tensor product before guarding.

    Once the guard size is fixed, every varying physical field is a
    constant linear combination of these entries. Include all distinct
    products needed for the independent ordered copy.
    """
    A, B = 2*sum(Y.values()), 2*sum(L.values())
    k, m = 3*r, 3*u
    a = [r*sum(t for e, t in Y.items() if i in e) for i in range(k)]
    b = [u*sum(t for e, t in L.items() if i in e) for i in range(m)]
    h = [v*B for v in a] + [w*A for w in b]
    z = {(i, j): r*(r-1)*v*B for (i, j), v in Y.items()}
    z.update({(k+i, k+j): u*(u-1)*v*A for (i, j), v in L.items()})
    z.update({(i, k+j): v*w for i, v in enumerate(a) for j, w in enumerate(b)})
    s = r+u
    H = s*(s-1)*A*B
    assert 2*sum(z.values()) == H
    assert all(sum(x for e, x in z.items() if i in e) == (s-1)*h[i]
               for i in range(k+m))
    for word in product((0, 1), repeat=k):
        S = [i for i, x in enumerate(word) if x]
        left = A*B-sum(h[i] for i in S)+sum(z[e] for e in combinations(S, 2))
        right = A-sum(a[i] for i in S)+r*(r-1)*sum(Y[e] for e in combinations(S, 2))
        assert left == right*B
    # Constant, mean, pair and pair-times-mean terms after clearing H^2.
    cells = []
    for (i, j), t in z.items():
        cells.extend([A*B-h[i]-h[j]+t, h[j]-t, h[i]-t, t])
    return [v*w for v in [H]+h+list(z.values())+cells for w in [H]+h]


def incidence(mask, edges):
    return [int(i in mask and j in mask) for i, j in edges]


def basis(vectors):
    pivots, old = {}, []
    for original in vectors:
        row = original[:]
        for i in range(len(row)):
            v = row[i]
            if not v:
                continue
            if i not in pivots:
                pivots[i] = row
                old.append(original)
                break
            p = pivots[i]
            row = [p[i]*x-v*y for x, y in zip(row, p)]
            div = gcd(*row)
            if div:
                row = [x//div for x in row]
    return old


def boxes():
    u = 4
    vertices = list(range(3*u))
    edges = list(combinations(vertices, 2))
    masks = list(map(set, combinations(vertices, u)))
    cuts = [S for S in masks if {0, 1, 2} <= S]
    assert len(cuts) == comb(3*u-3, u-3) == 9

    def loss(S, vector):
        return sum((2-u*(int(i in S)+int(j in S))+u*(u-1)*int(i in S and j in S))*x
                   for (i, j), x in zip(edges, vector))

    def polynomial(vector):
        return loss(cuts[0], vector)*loss(cuts[1], vector)

    laws = []
    for index, cut in enumerate(cuts):
        rows = basis(incidence(a, edges) for a in masks if len(cut & a) in (1, 2))
        assert len(rows) == len(edges)-1
        point = [sum((1+i % len(cuts))*x for i, x in enumerate(col)) for col in zip(*rows)]
        assert not loss(cut, point)
        assert (polynomial(point) == 0) == (index < 2)
        laws.append(point)
    assert polynomial(incidence(set([0, 1, 2, 3]), edges)) > 0
    Y = Counter({e: int(max(e) < 3)+2*int(3 <= min(e) and max(e) < 6)
                 for e in combinations(range(9), 2)})
    values = []
    for t in range(4):
        L = {e: x+t*y for e, x, y in zip(edges, laws[0], laws[-1])}
        values.append(collinear_coefficients(Y, L, 3, u))
    assert all(d-3*c+3*b-a == 0 for a, b, c, d in zip(*values))
    return len(cuts), len(rows), len(values[0])


def field_tests():
    # A test block of two groups per pool. All singleton masses and all
    # original/test cross pairs are independent of the hidden triangle.
    d = 2
    pools = [[6+4*(i+d*p) for i in range(d)] for p in range(3)]
    bits = list(product((0, 1), repeat=3*d+3))

    def sample(choice, flip):
        singles, pairs, hit = Counter(), Counter(), 0
        for row in bits:
            x, y, z = row[:3]
            special = ((x, y), (y, z), (z, x ^ flip))
            flags = [i ^ j for i, j in special]
            hit += int(not any(flags))
            mask = [2*i+w for i, w in enumerate(flags)]
            for p, pool in enumerate(pools):
                for j, base in enumerate(pool):
                    fresh = row[3+d*p+j]
                    a, b = special[p] if choice[p] == j else (fresh, fresh ^ flags[p])
                    mask.append(base+2*a+b)
            singles.update(mask)
            pairs.update(combinations(mask, 2))
        return singles, pairs, hit

    h, base, _ = sample([-1]*3, 0)
    touched = Counter()
    for choice in product(range(d), repeat=3):
        chosen = [pool[i] for pool, i in zip(pools, choice)]
        for flip in (0, 1):
            singles, law, hit = sample(choice, flip)
            assert singles == h and hit*4 == (1-flip)*len(bits)
            diff = {pair for pair in set(law) | set(base) if law[pair] != base[pair]}
            rectangles = {(6+4*((i-6)//4), 6+4*((j-6)//4)) for i, j in diff}
            assert rectangles == set(combinations(chosen, 2))
            # Only the guard and its alternative against one register,
            # or two different anchor positions, can see this old pair.
            for i, j in diff:
                for cell in range(4):
                    touched["guard", i, j, cell] += 1
                    touched["alternative", i, j, cell] += 1
                touched["ordered", i, j] += 1
    total = 2*d**3
    assert max(touched.values())*d*d <= total
    return total, len(touched)


if __name__ == "__main__":
    print("Cuts, basis size and cleared coefficients", boxes())
    print("Triangle settings and probe types", field_tests())
