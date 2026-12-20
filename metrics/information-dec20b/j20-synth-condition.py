"""Two-dimensional rational test of conditioning. No numerical tolerances."""
from fractions import Fraction as F
from math import lcm


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def adj(a):
    return list(zip(*a))


def scale(c, a):
    return [[c*x for x in row] for row in a]


def add(matrices):
    return [[sum(col) for col in zip(*rows)] for rows in zip(*matrices)]


def integers(a):
    d = lcm(*(x.denominator for row in a for x in row))
    return d, [[x.numerator*(d//x.denominator) for x in row] for row in a]


def mul(a, *args):
    d, x = integers(a)
    for b in args:
        e, y = integers(b)
        d *= e
        cols = adj(y)
        x = [[sum(u*v for u, v in zip(row, col, strict=True) if u and v)
              for col in cols] for row in x]
    return [[F(z, d) for z in row] for row in x]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def forward(x, ks):
    return add(mul(a, x, adj(a)) for a in ks)


def back(e, km):
    return add(mul(adj(a), e, a) for group in km for a in group)


def factor(e):
    r = e
    rows = []
    for i in range(2):
        p = r[i][i]
        if not p:
            assert not any(r[i])
            continue
        assert p > 0
        v = [x/p for x in r[i]]
        a, b = p.as_integer_ratio()
        for j in range((a*b).bit_length()):
            if (a*b >> j) & 1:
                rows += scale(F(1 << (j//2), b), [v]) * (1+j % 2)
        r = add([r, scale(-p, mul(adj([v]), [v]))])
    assert not any(map(any, r))
    return rows


def inverse(c, e):
    (a, b), (_, d) = e
    det = a*d-b*b
    if det:
        return scale(1/det, mul([[d, -b], [-b, a]], adj(c)))
    return scale(1/tr(e), adj(c))


def law(x, stages):
    if not stages:
        yield tr(x)
    else:
        for group in stages[0]:
            yield from law(forward(x, group), stages[1:])


I = eye(2)
Z = [[1, 0], [0, -1]]
X = [[0, 1], [1, 0]]
R = scale(F(1, 5), [[3, 4], [-4, 3]])
P = [[1, 0], [0, 0]]
D = [[0, 0], [0, 1]]
U = mul(P, R)
V = mul(D, R)
first = [[scale(F(3, 5), I)], [scale(F(4, 5), X)]]
mixed = [[scale(F(1, 2), a) for a in pair] for pair in [(I, R), (X, Z)]]
final = [[scale(F(3, 5), U)], [scale(F(4, 5), U)], [V]]
assert all(back(I, k) == I for k in [first, mixed, final, [[P], [D]]])


def run(rho, m, steps):
    # Fixed history of m rank-preserving outcomes with total weight 4^-m.
    assert back(I, [[scale(F(1, 2), I)]]*4) == I
    x = scale(F(1, 4**m), rho)
    hidden = [forward(x, group) for group in first]
    x = add(hidden)
    stages = steps + [final[:-1]]
    effects = [I]
    for stage in reversed(stages):
        effects.insert(0, back(effects[0], stage))
    p = tr(mul(x, effects[0]))
    raw = list(law(x, stages))
    assert sum(raw) == p
    assert raw == [sum(v) for v in zip(*(law(h, stages) for h in hidden))]
    if not p:
        return None
    frames = [factor(e) for e in effects]
    h = max(map(len, frames))
    for c, e in zip(frames, effects):
        c.extend([[0, 0]]*(h-len(c)))
        assert mul(adj(c), c) == e
    init = scale(1/p, forward(x, [frames[0]]))
    assert tr(init) == 1
    new = []
    for i, stage in enumerate(stages):
        c, w = frames[i:i+2]
        b = inverse(c, effects[i])
        proj = mul(c, b)
        extra = add([eye(h), scale(-1, proj)])
        assert not any(map(any, mul(extra, c)))
        labelled = []
        for group in stage:
            rows = []
            for a in group:
                f = mul(w, a, b)
                assert mul(f, c) == mul(w, a)
                rows.append(f)
            labelled.append(rows)
        labelled[0].append(extra)
        assert back(eye(h), labelled) == eye(h)
        new.append(labelled)
    assert list(law(init, new)) == [v/p for v in raw]
    return len(raw), h, p.denominator.bit_length(), raw.count(0)


if __name__ == "__main__":
    print("words, width, event denominator bits, impossible words")
    for length in range(2):
        print(run([[F(2, 3), F(1, 9)], [F(1, 9), F(1, 3)]], 256,
                  [mixed]*length + [[[P], [D]], first]))
    print(run(scale(F(1, 2), I), 0, [[[U], [V]], [[P], [D]]]))
    assert not factor(scale(0, I))
    # The skipped channel acts before the reset to the kernel of the filter.
    reset = [mul(adj(R), D), mul(adj(R), D, X)]
    assert back(I, [reset]) == I and run(scale(F(1, 2), I), 1, [[reset]]) is None
    print("zero event detected")
