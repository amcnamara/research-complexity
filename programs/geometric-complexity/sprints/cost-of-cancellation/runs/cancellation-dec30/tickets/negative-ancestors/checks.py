"""Finite controls for negative-ancestors. Run with plain Python 3, assertions on."""
from fractions import Fraction as F
from itertools import product


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def combine(scale, a, b):
    """a + scale*b for affine forms in a growing list of shared hinges."""
    return [x + scale * y for x, y in zip(
        a + [0] * max(0, len(b) - len(a)), b + [0] * max(0, len(a) - len(b)))]


def moment_graph(p, b):
    rows, out = [], []
    t, z = [1, 0], [0, 1]

    def pos(v):
        rows.append(v + [0] * (len(rows) + 2 - len(v)))
        return [0] * (len(rows) + 1) + [1]

    a = t
    bits = []
    for j in reversed(range(b)):
        d = combine(-1, pos(combine(1 - 2**j, a, z)), pos(combine(-2**j, a, z)))
        a = combine(-2**j, a, d)
        bits.append((j, d))
    v = t
    for k in range(1, p + 1):
        total = [0, 0]
        for j, d in bits:
            clipped = combine(-1, v, pos(combine(-(2**(b * k)), v, d)))
            total = combine(2**j, total, clipped)
        out.append(total)
        v = total
    assert len(rows) == b * (p + 2)
    return rows, [v + [0] * (len(rows) + 2 - len(v)) for v in out]


def evaluate(rows, y):
    vals = list(y)
    for row in rows:
        vals.append(max(0, dot(row, vals)))
    return vals


def moment_checks():
    hits = 0
    for b in range(1, 8):
        for p in range(1, 8):
            rows, out = moment_graph(p, b)
            for i in range(2**b):
                vals = evaluate(rows, (i, 1))
                assert [dot(v, vals) for v in out] == [i**k for k in range(2, p + 2)]
                hits += 1
    tests = 0
    for p in range(1, 6):
        for coeff in product((-1, 0, 1), repeat=p + 2):
            if not any(coeff):
                continue
            zeros = sum(dot(coeff, [-i**k for k in range(2, p + 2)] + [i, 1]) == 0
                        for i in range(16))
            assert zeros <= p + 1
            tests += 1
    return hits, tests


def padding_checks():
    # One step over a two-coordinate cube. Enumerate every endpoint of the
    # triangular system for each readout, keeping all ties.
    rows, out = moment_graph(2, 2)
    n = len(rows)
    q, bounds = [0] * n, [0] * n
    for i in reversed(range(n)):
        limit = sum(abs(o[i + 2]) for o in out)
        limit += sum(abs(rows[j][i + 2]) * bounds[j] for j in range(i + 1, n))
        q[i], bounds[i] = 1 + limit, 1 + 2 * limit
    slopes = {}
    for theta in product((0, 1), repeat=2):
        c = [dot(theta, col) for col in zip(*out)]
        ends = []
        for mask in product((0, 1), repeat=n):
            ts = [0] * n
            for i in reversed(range(n)):
                width = c[i + 2] + q[i] + sum(
                    rows[j][i + 2] * ts[j] for j in range(i + 1, n))
                assert 1 <= width <= bounds[i]
                ts[i] = mask[i] * width
            ends.append(tuple(c[k] + dot(ts, [row[k] for row in rows]) for k in range(2)))
        slopes[theta] = ends
    tests, ties = 0, 0
    for y in product(range(-5, 6), repeat=2):
        vals = evaluate(rows, y)
        translation = [dot(o, vals) for o in out]
        pad = dot(q, vals[2:])
        scores = {theta: max(dot(y, a) for a in ends) for theta, ends in slopes.items()}
        for theta in scores:
            assert scores[theta] == pad + dot(theta, translation)
        for v in product((-1, 0, 1), repeat=2):
            x = [a - u for a, u in zip(v, translation)]
            winners = {t for t in scores if dot(t, x) + scores[t] == pad + sum(max(0, a) for a in v)}
            expected = {t for t in scores if dot(t, v) == sum(max(0, a) for a in v)}
            assert winners == expected
            tests += 1
            ties += len(winners) > 1
    return sum(map(len, slopes.values())), tests, ties


def evaluate_graph(rows, c, price):
    z, r = [], []
    for v, edges in rows:
        z.append(dot(v, price) + dot(edges, r))
        r.append(max(0, z[-1]))
    return z, dot(c, r)


def influences(rows, c, mask):
    out = list(c)
    for j in reversed(range(len(c))):
        for i, a in enumerate(rows[j][1]):
            out[i] += a * mask[j] * out[j]
    return out


def tie_checks():
    # At (t,x,y)=(1,0,0), retain (0,x,y). Strict gates 0 and 3 go
    # away. Zero source 2 has an outgoing edge into retained gate 5.
    rows = [
        ((1, 0, 0), []),
        ((0, 2, 0), [0]),
        ((0, 0, 0), [0, 0]),
        ((0, 0, 0), [1, 1, 0]),
        ((-1, 0, 1), [0, 0, 0, 1]),
        ((0, 0, 0), [0, -1, 1, 0, 1]),
    ]
    c = (0, 2, 0, -1, 3, -2)
    retained = (1, 4, 5)
    reduced = [((2, 0), []), ((0, 1), [1]), ((0, 0), [-1, 1])]
    cr = (1, 3, -2)
    fractions = (F(0), F(1, 3), F(1, 2), F(1))
    _, initial = evaluate_graph(rows, c, (1, 0, 0))
    count = 0
    for x, y in product(range(-3, 4), repeat=2):
        dt = F(1, 19)
        old, val = evaluate_graph(rows, c, (1, dt*x, dt*y))
        new, derivative = evaluate_graph(reduced, cr, (x, y))
        assert val == initial + dt*derivative
        assert [old[i] for i in retained] == [dt*z for z in new]
        choices = [fractions if z == 0 else (F(int(z > 0)),) for z in old]
        for mask in product(*choices):
            before = influences(rows, c, mask)
            after = influences(reduced, cr, [mask[i] for i in retained])
            assert [before[i] for i in retained] == after
            count += 1
    # Two earlier influences can trade places at one tie. They have
    # lambda_a=s-2/3 and lambda_b=1/3-s. Their sum is always negative.
    a, b = [], []
    for i in range(61):
        s = F(i, 60)
        a.append(s - F(2, 3))
        b.append(F(1, 3) - s)
        assert 3 * (a[-1] + b[-1]) == -1
    assert max(a) > 0 and max(b) > 0
    return count, len(a)


if __name__ == "__main__":
    assert __debug__
    print("grid values, polynomial tests", moment_checks())
    print("endpoints, projected winner sets, ties", padding_checks())
    print("restriction masks, tradeoff samples", tie_checks())
