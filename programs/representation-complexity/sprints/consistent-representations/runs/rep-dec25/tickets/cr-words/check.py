"""Exact rational tests of words.md. Standard library only."""
from fractions import Fraction as F
from itertools import product
from random import Random

ONE = (F(1),)


def transpose(a):
    return tuple(zip(*a))


def dot(v, w):
    assert len(v) == len(w)
    return sum(x * y for x, y in zip(v, w))


def mv(a, v):
    return tuple(dot(row, v) for row in a)


def up(s, n):
    if not s:
        return F(0)
    assert s > 0
    k = s.numerator.bit_length() - s.denominator.bit_length()
    if s < F(2)**k:
        k -= 1
    unit = F(2)**k / (2*n)
    rounded = -(-s // unit) * unit
    assert s <= rounded and 2*n*(rounded - s) <= s
    return rounded


def step(a, v, n):
    return tuple(up(x, n) for x in mv(a, v))


def normalized(layers):
    out, scales = [], []
    for pair in layers:
        tables, row = [], []
        for a in pair:
            scale = F(max(map(max, a)) or 1)
            tables.append(tuple(tuple(F(x) / scale for x in r) for r in a))
            row.append(scale)
        out.append(tables)
        scales.append(row)
    return out, scales


def shears(n):
    assert n >= 2
    return [(((2,), (1,)), ((1,), (2,)))] + [
        (((1, 1), (0, 1)), ((1, 0), (1, 1)))
    ] * (n-2) + [(((1, 2),), ((2, 1),))]


def answer(layers, word):
    v = ONE
    for pair, x in zip(layers, word, strict=True):
        v = mv(pair[x], v)
    return v[0]


def linear_forms(t, n, a, before, after):
    """Each pair (h,c) means sqrt(h/2) times c dot (1, old exact vector)."""
    f, b, q = before
    g, u, q1 = after
    assert q == q1 and step(a, f, n) == g and step(transpose(a), u, n) == b
    rows, cols = range(len(g)), range(len(f))
    w = [[u[i]*a[i][j]*f[j] for j in cols] for i in rows]
    d = [g[i]*u[i]-sum(w[i]) for i in rows]
    c = [f[j]*b[j]-sum(w[i][j] for i in rows) for j in cols]
    x = [(F(0), *(F(k == j)/f[j] if f[j] else F(0) for k in cols)) for j in cols]
    y = [(F(0), *(v/g[i] if g[i] else F(0) for v in a[i])) for i in rows]
    const = (F(1), *(F(0) for _ in cols))

    def sub(v, z):
        return tuple(p-r for p, r in zip(v, z, strict=True))

    # Set impossible slacks to zero before checking the final boundary.
    yield max(F(0), q/n-sum(d)), const
    for i in rows:
        yield d[i], y[i]
        for j in cols:
            yield w[i][j], sub(x[j], y[i])
    for j in cols:
        yield c[j], sub(const, x[j])
    if t == n-1:
        yield q, y[0]


def squares(forms, v):
    total = F(0)
    for weight, coefficients in forms:
        assert weight >= 0
        total += weight * dot(coefficients, ONE + v)**2
    return total / 2


def space(layers):
    """Precompute one labeled train for all inputs, without visiting full words."""
    n = len(layers)
    forwards = [{ONE}]
    backwards = [None]*n + [{ONE}]
    for pair in layers:
        forwards.append({step(a, v, n) for a in pair for v in forwards[-1]})
    for t in reversed(range(n)):
        backwards[t] = {step(transpose(a), v, n)
                        for a in layers[t] for v in backwards[t+1]}
    totals = {v[0] for v in forwards[n]}
    starts = set(product([ONE], backwards[0], totals))
    levels = []
    for t, pair in enumerate(layers):
        links = {}
        for x, a in enumerate(pair):
            for f, b1, q in product(forwards[t], backwards[t+1], totals):
                f1 = step(a, f, n)
                if t == n-1 and f1 != (q,):
                    continue
                before = f, step(transpose(a), b1, n), q
                after = f1, b1, q
                forms = tuple(linear_forms(t, n, a, before, after))
                links.setdefault((x, before), []).append((after, a, forms))
        levels.append(links)
    return starts, levels


def evaluate(train, scales, word):
    starts, levels = train
    active = {key: (ONE, F(0)) for key in starts}
    scale = F(1)
    for x, links, factors in zip(word, levels, scales, strict=True):
        out = {}
        for key, (v, total) in active.items():
            for final, a, forms in links.get((x, key), ()):
                # For this prefix f is forced. Given the next b, the previous
                # b is forced too. No distinct annotation paths interfere.
                assert final not in out
                out[final] = mv(a, v), total + squares(forms, v)
        active = out
        scale *= factors[x]
    assert len(active) == 1
    (f, b, q), (_, value) = active.popitem()
    assert b == ONE and f == (q,)
    return scale * value


def whole(layers):
    normalized_layers, scales = normalized(layers)
    train = space(normalized_layers)
    links = sum(len(v) for d in train[1] for v in d.values())
    for word in product(range(2), repeat=len(layers)):
        assert evaluate(train, scales, word) == answer(layers, word)
    return links


def stress(layers, word, coarse=False):
    """Use only the accepting labels for this word. Validate the slack separately."""
    n = len(word)
    size = 1 if coarse else n
    tables, factors = normalized(layers)
    seq = [pair[x] for pair, x in zip(tables, word, strict=True)]
    f, b = [ONE], [None]*n + [ONE]
    for a in seq:
        f.append(step(a, f[-1], size))
    for t in reversed(range(n)):
        b[t] = step(transpose(seq[t]), b[t+1], size)
    q = f[-1][0]
    z, value, scale = ONE, F(0), F(1)
    losses = 0
    for t, a in enumerate(seq):
        deficit = dot(b[t+1], f[t+1])-dot(b[t+1], mv(a, f[t]))
        losses += int(deficit > 0)
        if coarse:
            if deficit > q/n:
                return t+1, deficit, q/n
            continue
        assert 0 <= deficit <= q/n
        assert dot(b[t+1], f[t+1]) <= 2*q
        forms = linear_forms(t, n, a, (f[t], b[t], q), (f[t+1], b[t+1], q))
        value += squares(forms, z)
        z = mv(a, z)
        scale *= factors[t][word[t]]
    if coarse:
        return None
    assert scale * value == answer(layers, word)
    assert z[0] == value
    return losses


def main():
    # Fixed sparse transfers. Includes a dead prefix, a dead suffix, a zero
    # matrix and a word with a positive entry below 2^-499.
    tiny = F(1, 2**500)
    sparse = [
        (((1,), (0,)), ((tiny,), (1,))),
        (((0, 1), (tiny, 0)), ((0, 0), (0, 0))),
        (((0, 1), (1, 0)), ((1, 1), (2, 3))),
        (((0, 1),), ((1, 0),))
    ]
    print("fixed label transitions and all-word equality")
    print("sparse", len(sparse), whole(sparse))
    for n in range(2, 8):
        print("shears", n, whole(shears(n)))

    rng = Random(258)
    for _ in range(250):
        dims = [1] + [rng.randrange(1, 5) for _ in range(rng.randrange(11))] + [1]
        layers = []
        for i, j in zip(dims[1:], dims):
            layers.append(tuple(
                tuple(tuple(rng.choice((F(0), F(0), tiny, F(2, 7), F(1), F(11)))
                            for _ in range(j)) for _ in range(i)) for _ in range(2)))
        stress(layers, [rng.randrange(2) for _ in layers])
    print("250 rational trials, widths 1 to 4")

    n = 1024
    for name, word in [("alternating", [0, 1]*(n//2)),
                       ("constant", [0]*n),
                       ("random", [rng.randrange(2) for _ in range(n)])]:
        result = answer(shears(n), word)
        print(name, n, "bits", result.numerator.bit_length(),
              "positive deficits", stress(shears(n), word))
        if name == "alternating":
            a = b = 1
            for x in word:
                a, b = (a+b, b) if not x else (a, a+b)
            assert result == a + b

    # Necessity of a slack bound for this particular allocation.
    bad = stress(shears(16), [0, 1]*8, coarse=True)
    assert bad is not None
    print("coarse grid, first deficit above budget", *bad)


if __name__ == "__main__":
    main()
