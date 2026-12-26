"""Test normalized messages and local allocation. Arithmetic uses rationals."""
from fractions import Fraction as F
from itertools import product
from random import Random

from check import ONE, answer, dot, mv, transpose, up


def direction(a, p, n):
    raw = mv(a, p)
    scale = max(raw) or F(1)
    unit = tuple(up(x/scale, n) for x in raw)
    assert max(unit) in (0, 1)
    return scale, unit


def ratio(v, p):
    return tuple(x/y if y else F(0) for x, y in zip(v, p, strict=True))


def arc(a, p, q, t, n):
    """p is the incoming forward label, q the outgoing backward label."""
    u, p1 = direction(a, p, n)
    v, q0 = direction(transpose(a), q, n)
    rows, cols = range(len(q)), range(len(p))
    w = tuple(tuple(q[i]*a[i][j]*p[j] for j in cols) for i in rows)
    d = tuple(u*p1[i]*q[i]-sum(w[i]) for i in rows)
    c = tuple(v*p[j]*q0[j]-sum(w[i][j] for i in rows) for j in cols)
    mass = sum(map(sum, w))
    slack = (mass - (n-t-1)*sum(d) - t*sum(c))/n
    assert slack == F(t+1, n)*u*dot(p1, q) - F(t, n)*v*dot(p, q0)-sum(d)
    assert min(*d, *c, slack) >= 0
    assert 2*n*max(sum(d), sum(c)) <= mass
    return (p, q0), (p1, q), (a, u, v, w, d, c, slack)


def update(state, before, after, data):
    g, forward, total = state
    p, _ = before
    p1, _ = after
    a, u, v, w, d, c, slack = data
    g1 = tuple(z/u for z in mv(a, g))
    old, new = ratio(g, p), ratio(g1, p1)
    local = slack
    for i, y in enumerate(new):
        local += d[i]*y*y
        for j, x in enumerate(old):
            local += w[i][j]*(x-y)**2
    for j, x in enumerate(old):
        local += c[j]*(1-x)**2
    # Squaring prefix and suffix singleton factors charges u and v.
    return g1, forward*u, total*v+forward*local


def end(state, after):
    g, f, total = state
    p, q = after
    assert q == ONE and len(p) == 1
    return (total+f*p[0]*ratio(g, p)[0]**2)/2


def tables(layers):
    """Generate the labeled tables, independent of the input."""
    n = len(layers)
    fw = [{ONE}]
    bw = [None]*n+[{ONE}]
    for pair in layers:
        fw.append({direction(a, p, n)[1] for a in pair for p in fw[-1]})
    for t in reversed(range(n)):
        bw[t] = {direction(transpose(a), q, n)[1]
                 for a in layers[t] for q in bw[t+1]}
    edges = []
    for t, pair in enumerate(layers):
        level = {}
        for (x, a), p, q in product(enumerate(pair), fw[t], bw[t+1]):
            before, after, data = arc(a, p, q, t, n)
            level.setdefault((x, before), []).append((after, data))
        edges.append(level)
    return bw[0], edges, max(map(len, fw)), max(map(len, bw))


def all_words(layers):
    starts, edges, nf, nb = tables(layers)
    for word in product(range(2), repeat=len(layers)):
        live = {(ONE, q): (ONE, F(1), F(0)) for q in starts}
        for x, level in zip(word, edges):
            next_live = {}
            for before, state in live.items():
                for after, data in level.get((x, before), ()):
                    assert after not in next_live
                    next_live[after] = update(state, before, after, data)
            live = next_live
        assert len(live) == 1
        after, state = live.popitem()
        assert end(state, after) == answer(layers, word)
    return nf, nb


def one_word(layers, word):
    n = len(word)
    path = [pair[x] for pair, x in zip(layers, word, strict=True)]
    b = [None]*n + [ONE]
    for t in reversed(range(n)):
        b[t] = direction(transpose(path[t]), b[t+1], n)[1]
    state = ONE, F(1), F(0)
    after = ONE, b[0]
    for t, a in enumerate(path):
        before, dest, data = arc(a, after[0], b[t+1], t, n)
        assert before == after
        state = update(state, before, dest, data)
        after = dest
    assert end(state, after) == answer(layers, word)


def weighted(n):
    # The first and last transitions absorb all-ones boundaries.
    def entries(t):
        a = F(2)**((1 if t % 3 else -1)*(17*t+19))
        b = F(3)**((1 if t % 3 != 1 else -1)*(11*t+1))
        if t % 7 == 0:
            b = F(0)
        return (((F(1), a), (F(0), F(1))), ((F(1), F(0)), (b, F(1))))
    layers = [entries(t) for t in range(n)]
    layers[0] = tuple(tuple((sum(row),) for row in a) for a in layers[0])
    layers[-1] = tuple((tuple(map(sum, transpose(a))),) for a in layers[-1])
    return layers


def positive_control(k):
    """Strictly positive matrices with only two observable product terms."""
    base = F(16)**(-2**k)
    n = k+2
    eps = base
    for t in reversed(range(k)):
        eps *= F(16)**(-2**t)/2
    layers = [(((1+eps,), (1+eps,)),)*2]
    for t in range(k):
        low = F(16)**(-2**t)
        following = 2*eps/low
        tables = []
        for u in (F(1), low):
            a = ((1-eps*following*u, following*u-eps),
                 (following-eps*u, u-eps*following))
            assert min(map(min, a)) > 0
            tables.append(tuple(tuple(x/(1-eps*eps) for x in row) for row in a))
        layers.append(tables)
        eps = following
    assert eps == base
    layers.append((((1/(1+eps), 1/(1+eps)),),)*2)
    choices = {ONE}
    for pair in layers[:-1]:
        choices = {direction(a, p, n)[1] for a in pair for p in choices}
    assert len(choices) == 2**k
    for word in product(range(2), repeat=k):
        number = sum(bit * 2**t for t, bit in enumerate(word))
        assert answer(layers, (0,)+word+(0,)) == 1+F(16)**(-number)
    print("full support", k, "bits", len(choices), "forward directions")


def main():
    for n in (4, 7, 9):
        print("weighted shears", n, "max labels each way", all_words(weighted(n)))
    rng = Random(140)
    for _ in range(24):
        dims = [1]+[rng.randrange(1, 4) for _ in range(4)]+[1]
        layers = []
        for i, j in zip(dims[1:], dims):
            layers.append(tuple(tuple(tuple(
                rng.choice([F(0), F(0), F(1), F(3, 7), F(2)**-89])
                for _ in range(j)) for _ in range(i)) for _ in range(2)))
        all_words(layers)
    print("all words on 24 sparse rational trains")
    for n in (48, 96):
        one_word(weighted(n), [0, 1]*(n//2))
        print("alternating independent strengths", n)
    positive_control(6)
    p = {(F(1), F(1))}
    k = 10
    for t in range(k):
        a = ((F(1), F(0)), (F(0), F(2)**-(2**t)))
        p |= {direction(a, v, k+2)[1] for v in p}
    assert len(p) == 2**k
    print("diagonal control", k, "bits", len(p), "forward directions")


if __name__ == "__main__":
    main()
