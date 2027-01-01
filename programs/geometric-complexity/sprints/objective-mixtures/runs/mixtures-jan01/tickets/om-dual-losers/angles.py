"""One pure anchor and two nontrivial tight laws, using only genuine mask data."""
from fractions import Fraction as F
from itertools import combinations
from volume import determinant


def check():
    edges = list(combinations(range(9), 2))
    d = len(edges)
    V = {0, 1}
    b = [2-3*((i in V)+(j in V))+6*(i in V and j in V) for i, j in edges]
    def pure(a):
        return [int(i in a and j in a) for i, j in edges]
    masks = [pure(A) for A in combinations(range(9), 3) if V & set(A)]
    anchors = [[(0, 1)], [(0, 2), (3, 1), (12, 1)], [(j, 1) for j in range(len(masks))]]
    laws = pivots = minors = 0
    for mixture in anchors:
        raw = [sum(weight*masks[j][i] for j, weight in mixture) for i in range(d)]
        D = max(raw)
        v = [F(x, D) for x in raw]
        for e in [i for i, val in enumerate(v) if val == 1]:
            for x in masks:
                if x[e] != max(a for a, y in zip(x, v) if y == 1):
                    continue
                t = F(1, 10**6)
                y = [a+t*u for a, u in zip(v, x)]
                assert max(y) == y[e]
                R = [D*a-y[e]*c for a, c in zip(y, raw)]
                angle = [u-x[e]*a for u, a in zip(x, v)]
                assert R == [D*t*w for w in angle]
                assert not angle[e] and max(map(abs, angle)) <= 1
                assert sum(a*c for a, c in zip(angle, b)) == 0
                laws += 1
            # Integral rows D times the shear except at e. A fixed signed
            # suffix pivot and arbitrary update entries test the Jacobian.
            for drop in [i for i in range(d) if i != e][:2]:
                keep = [i for i in range(d) if i != drop]
                rows = {i: [D*int(j == i)-raw[i]*int(j == e) for j in keep] for i in keep if i != e}
                head = [[int(j == e) for j in keep]]
                expected = D**(d-2)
                for h, q in enumerate([3, 5, 7], 1):
                    pivot = rows.pop(min(rows))
                    head.append([(-1)**h*v for v in pivot])
                    for j, row in rows.items():
                        rows[j] = [q*x-(j % q)*a for x, a in zip(row, head[-1])]
                    expected *= q**(d-2-h)
                    assert abs(determinant(head+list(rows.values()))) == expected
                    minors += 1
            pivots += 1
    print("anchor terms", laws, "tied pivots", pivots, "Jacobians", minors)


if __name__ == "__main__":
    check()
