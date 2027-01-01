"""Exact tests of masks, both signs of the correction and the pyramid.

Run with python3 -B check.py. Only the subset tests from MODEL.md are used.
Small fixtures check identities, not the quantitative selection threshold.
"""
from fractions import Fraction as Q
from itertools import combinations, product


def masks(n):
    for size in range(n + 1):
        yield from combinations(range(n), size)


def g(hits):
    return (hits - 1) * (hits - 2) // 2


def direct():
    count = 0
    for s, t, j in product(range(2), range(2), range(25)):
        assert t * (1-s) + (s-t) * j + j*(j-1)//2 == g(s+1-t+j) >= 0
        count += 1
    return count


def pyramid():
    # Base coefficients at all vertices of the four-label cube.
    d = 4
    slots = [(i,) for i in range(d)] + list(combinations(range(d), 2))
    corners = list(product((-1, 1), repeat=len(slots)))
    full = len(corners) - 1
    apex = len(corners)
    rows = {}
    for mask in masks(d):
        use = [i for i, pair in enumerate(slots) if set(pair) <= set(mask)]
        base = [-1 + sum(z[i] for i in use) for z in corners]
        assert max(base) == -1 + len(mask) * (len(mask)+1)//2
        rows[mask] = base + [0]
    # The pin alone ties all vertices. Mix it with each row by eps1.
    eps1, eps2 = Q(1, 7), Q(1, 5)
    first = {a: [eps1 * v for v in row] for a, row in rows.items()}
    assert first[()][apex] > first[()][full]
    assert first[(0,)][apex] == first[(0,)][full]
    assert first[(0, 1)][apex] < first[(0, 1)][full]
    checked = 0
    for A, Y in product(list(masks(2)), repeat=2):
        a = tuple(i+2 for i in A)
        second = [(1-eps2)*u + eps2*v
                  for u, v in zip(first[(0, 1)], first[a], strict=True)]
        assert second[full] == max(second) > second[apex]
        # Old words retain the pin, both chosen bits and the free trace.
        y = {0, 1} | {i+2 for i in Y}
        loss = (1-eps2)*eps1*g(len({0, 1} & y)) + eps2*eps1*g(len(set(a) & y))
        assert loss == eps1*eps2*g(len(set(A) & set(Y)))
        checked += len(second)
    return checked


def indicators(word):
    # Pins, three bits with complements, three products with complements.
    bits = [int(i in word) for i in range(3)]
    values = bits + [bits[i]*bits[j] for i, j in combinations(range(3), 2)]
    return (1, 1) + tuple(x for b in values for x in (b, 1-b))


def entry(mask, word):
    bits = indicators(word)
    return g(sum(bits[i] for i in mask))


def signed_fixture():
    logical = list(masks(3))
    m = len(indicators(()))
    pin = (0,)
    tags = (2, 4, 6)
    pair = (2, 12)  # x_1, x_2 x_3. The pair reads the third moment.
    tight = [a for a in masks(m) if all(entry(a, y) == 0 for y in logical)]
    assert pin in tight and (2, 4, 9) in tight

    # Two signed moment arrays. First has mass 1 and single x_3 equal to 3.
    # Second has mass zero, singles 1/16, -1/8, 0 and third moment 1.
    constant = {y: 3*int(y == (2,)) - 2*int(y == ()) for y in logical}
    hidden = {y: (-1)**(3-len(y)) + Q(int(y == (0,))-int(y == ()), 16)
              - Q(int(y == (1,))-int(y == ()), 8) for y in logical}

    def moment(weights, labels):
        return sum(w for y, w in weights.items() if all(indicators(y)[i] for i in labels))

    assert moment(hidden, ()) == 0 and moment(hidden, pair) == 1
    assert moment(constant, ()) == 1 and moment(constant, pair) == 0
    d = [moment(hidden, (i,)) for i in range(m)]
    assert d[2::2] == [Q(1, 16), Q(-1, 8), 0, 0, 0, 0]

    # (8)-(10) locally, with positive reference signs and V=Id.
    # The only nonzero column of U is d/2. Assign the edges touching 0
    # to keep each full incident sum equal to its prescribed unit vector.
    for weights in (constant, hidden):
        c = moment(weights, ())
        singles = [moment(weights, (i,)) for i in range(m)]
        f = moment(weights, pair)
        signed_pair = c - 2*sum(singles[i] for i in pair) + 4*f
        for i in range(m):
            u = d[i]/2
            lhs = (c-2*singles[i]) + u*(signed_pair - sum(c-2*singles[j] for j in pair))
            assert lhs == (1-u)*c - 2*singles[i] + 4*u*f
            if weights is hidden:
                assert lhs == 0

    def raw(mask):
        a, b = [sum(w * entry(mask, y) for y, w in coeff.items())
                for coeff in (constant, hidden)]
        # Fifth column loses at every tight mask but can win away from the face.
        return (a, -a, 100*b, -100*b, 1-200*entry(mask, ()))

    assert all(raw(a) == (0, 0, 0, 0, 1) for a in tight)
    eps = Q(1, 1000)
    signs, extremes = set(), set()
    count = changes = 0
    for A in logical:
        main = tuple(tags[i] for i in A)
        beta = -sum(d[i] for i in main)
        signs.add((beta > 0) - (beta < 0))
        terms = [(Q(1), main)]
        if beta < 0:
            terms.append((-beta, (0, *pair)))
        if beta > 0:
            terms.extend([(beta, (2,)), (beta, (0, 2, 13))])
        total = Q(3, 2)
        terms.append((total-sum(w for w, a in terms), pin))
        assert all(w >= 0 for w, a in terms) and abs(beta) <= Q(1, 4)
        corrected = [sum(w * raw(a)[i] for w, a in terms) for i in range(5)]
        assert corrected[2] == corrected[3] == 0
        target_c = 1 - 3*int(2 in A) + max(0, beta)
        assert corrected[:2] == [target_c, -target_c]
        chosen = 1 if target_c >= 0 else 0
        extremes.add(chosen)
        changes += int(corrected[4] < corrected[chosen])
        cost = [(1-eps)*v + eps*w/total for v, w in zip(raw(pin), corrected, strict=True)]
        assert cost[chosen] == min(cost) < cost[4]
        for Y in logical:
            # Every old column, including losing ones, has its actual loss.
            target = eps*sum(w * entry(a, Y) for w, a in terms)/total
            losses = [(target + v - min(cost)) * total / eps for v in cost]
            assert all(v >= losses[chosen] for v in losses)
            F = int(len(Y) == 3)
            completion = max(0, beta)*F + max(0, -beta)*(1-F)
            budget = Q(1, 4) - abs(beta)
            assert losses[chosen] + completion + budget == g(len(set(A) & set(Y))) + Q(1, 4)
            count += len(losses)
    assert extremes == {0, 1} and signs == {-1, 0, 1} and changes > 0
    return len(tight), count, changes


if __name__ == "__main__":
    print("direct modes", direct())
    print("pyramid entries", pyramid())
    print("tight masks, corrected entries, unguarded switches", signed_fixture())
