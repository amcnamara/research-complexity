"""Exact adverse tests for the lower-bound argument, with no search for lifts."""

from fractions import Fraction as F
from itertools import product


def check_isolation(rows):
    # One column for every possible contact set. Include ties and zero caps.
    sets = [tuple(i for i, mark in enumerate(bits) if mark)
            for bits in product((0, 1), repeat=rows)]
    cap = [[(2*i + 3*j + i*j) % 7 for j in range(len(sets))] for i in range(rows)]
    weight = [[(13*i - 7*j + 1) % 11 - 3 for j in range(len(sets))]
              for i in range(rows)]
    d = max(map(len, sets))
    p = F(1, 2*d)
    positive = sum(max(0, weight[i][j])*cap[i][j]
                   for j, cells in enumerate(sets) for i in cells)
    expected = F()
    best = 0
    for mark in product((0, 1), repeat=rows):
        probability = p**sum(mark) * (1-p)**(rows - sum(mark))
        score = 0
        for j, cells in enumerate(sets):
            chosen = [i for i in cells if mark[i]]
            v = 0
            if len(chosen) == 1 and weight[chosen[0]][j] > 0:
                v = cap[chosen[0]][j]
            for i in cells:
                x = mark[i]*v
                assert 0 <= x <= cap[i][j]
                assert x*weight[i][j] >= 0
                score += x*weight[i][j]
        best = max(best, score)
        expected += probability*score
    assert best >= expected >= F(positive, 4*d)
    return len(sets)**2


def check_crosses():
    # Three contact caps. Saturating the diagonal can force an arbitrarily
    # large missing cross. The product becomes legal only at the indicated scale.
    for power in (1, 3, 40, 256, 1024):
        t = 2**power
        eps = F(1, t)
        u, v = (1, t), (1, eps)
        cells = [l*r for l in u for r in v]
        assert cells == [1, eps, t, 1]
        assert cells[0]*cells[3] == cells[1]*cells[2]
        assert cells[2] > t-1
        # Normalized signed scores of total zero can approach the negative cap.
        z = (1, 1, -3, 1)
        assert sum(z) == 0 and max(z) == 1
        weights = [F(y)/x for x, y in zip(cells, z)]
        assert weights[2] == -3*eps
        assert sum(w*x for w, x in zip(weights, cells)) == 0
        # This tests the compactness estimate only, not full test validity.


def check_mixed_rows():
    # Pull a contact test back across a convex column combination and
    # a conic row combination. Zero expanded losses force zero source losses.
    cases = 0
    for bits in product((0, 1), repeat=4):
        for u in ((1, 0), (0, 3), (2, 5)):
            for v in ((0, 1), (1, 0), (F(2, 3), F(1, 3))):
                coeffs = [l*r for l in u for r in v]
                loss = sum(x*y for x, y in zip(coeffs, bits))
                assert (loss == 0) == all(x == 0 or y == 0 for x, y in zip(coeffs, bits))
                cases += 1
    return cases


if __name__ == "__main__":
    check_crosses()
    print("Row marks and contact sets checked", sum(check_isolation(i) for i in range(1, 8)))
    print("Cross-entry scales checked", 5)
    print("Mixtures checked", check_mixed_rows())
