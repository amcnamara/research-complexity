"""Exact checks for the grouped partial product. Run with Python 3."""
from fractions import Fraction
from itertools import product


def coefficient(x, degree, nodes):
    """Lagrange weight for [X^degree] at x."""
    coeff = [Fraction(1)]
    for y in nodes:
        if x == y:
            continue
        coeff = [(a - y * b) / (x - y)
                 for a, b in zip([0] + coeff, coeff + [0])]
    return coeff[degree]


def forms(x):
    # Each index ij is written as the integer 10*i+j.
    return [
        ({11: 1, 12: x*x}, {21: 1, 11: x*x}, {11: 1}),
        ({11: 1, 13: x*x}, {31: 1}, {11: 1, 21: -x}),
        ({11: 1, 22: x*x}, {21: 1, 12: -x}, {12: 1}),
        ({11: 1, 23: x*x}, {31: 1, 12: x}, {12: 1, 21: x}),
        ({11: -1}, {21: 1, 31: 1}, {11: 1, 12: 1}),
    ]


def base():
    nodes = range(5)
    entries = []
    for i, j, k in product((11, 12, 13, 22, 23), (11, 12, 21, 31),
                           (11, 12, 21, 22)):
        values = [sum(a.get(i, 0)*b.get(j, 0)*c.get(k, 0)
                      for a, b, c in forms(x)) for x in nodes]
        expected = (i % 10 == j // 10 and j % 10 == k // 10
                    and k % 10 == i // 10)
        tags = (int(j//10 == 1) - int(i % 10 == 1),
                int(k//10 == 2) - int(j % 10 == 2))
        power = 2 + 2*tags[0] + tags[1]
        assert all(values[x] == values[1]*x**power for x in nodes)
        entries.append((tags, values[1], expected))
        for degree in range(3):
            assert sum(coefficient(x, degree, nodes)*values[x] for x in nodes
                       ) == (expected if degree == 2 else 0)


    for (a, s, t), (b, v, w) in product(entries, repeat=2):
        if a[0]+b[0] == a[1]+b[1] == 0:
            assert s*v == t*w


def evaluate(pair, matrix):
    f, g = pair
    return sum(f.get(10*i+j, 0)*g.get(10*k+l, 0)*v
               for ((i, k), (j, l)), v in matrix.items())


def grouped():
    # Both outputs need two different columns to span the row labels.
    # Each pair of columns has one row in common.
    basis = {(1, 1): (1, 1), (1, 2): (1, 0), (2, 1): (0, 1), (2, 2): (0, 0)}
    q = {(1, 1): (1, 0), (1, 2): (0, 1), (2, 1): (0, 1), (2, 2): (0, 0)}
    nodes = range(9)
    weights = {x: coefficient(x, 4, nodes) for x in nodes}
    terms = [(weights[x], *zip(left, right)) for x in nodes
             for left, right in product(forms(x), repeat=2)]

    def digit(a):
        return {(k, i): sum(q[k][h]*((a[r] >> h) & 1)*basis[i][r]
                            for h in range(2) for r in range(2))
                for k in q for i in basis}

    def data(u):
        return {((1, 2), (1, j)): u[0, j-2] for j in (2, 3)} | {
            ((2, 1), (j, 1)): u[1, j-2] for j in (2, 3)}

    def output(z, omit=False):
        b = {}
        for j in (2, 3):
            b[(1, j), (1, 1)] = z[j-2]
            b[(1, j), (2, 1)] = 2*z[j-2]
            if not omit:
                b[(j, 1), (1, 1)] = z[j-2]
                b[(j, 1), (1, 2)] = 2*z[j-2]
        return b

    # Test every input matrix unit on both slices and both output units.
    inputs = []
    for row, col in product(range(4), range(2)):
        slices = [data({(i, j): int((2*r+i, j) == (row, col))
                        for i, j in product(range(2), repeat=2)}) for r in range(2)]
        inputs.append((row, col, [[evaluate(f, u) for u in slices]
                                  for _, f, _, _ in terms]))
    decoders = [[w*evaluate(b, output(z, omit)) for w, _, b, _ in terms]
                for omit in (False, True) for z in [(1, 0), (0, 1)]]
    digit_forms = {a: [evaluate(c, digit(a)) for _, _, _, c in terms]
                   for a in product(range(4), repeat=2)}
    failures = cases = 0
    for a in product(range(4), repeat=4):
        selected = list(zip(digit_forms[a[:2]], digit_forms[a[2:]]))
        assert all(abs(y) <= 4*9**2 for v in selected for y in v)
        for row, col, fs in inputs:
            readings = [v[0]*f[0] + v[1]*f[1] for v, f in zip(selected, fs)]
            for h, decoder in enumerate(decoders):
                answer = sum(v*w for w, v in zip(decoder, readings) if v and w)
                target = a[row] if h % 2 == col else 0
                if h < 2:
                    cases += 1
                    assert answer == target
                else:
                    failures += answer != target
    assert failures > 0
    print(f"80 base triples, {cases} full scalar tests, {failures} failures "
          "when omitting a repeated output encoding")


if __name__ == "__main__":
    base()
    grouped()
