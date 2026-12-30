"""Integer replay of the adverse example. Values use eighths, prices are integral."""
from itertools import permutations, product

N, ETA = 8, 1
HALF = N//2
B = (0, 1)
E = tuple(product(B, repeat=2))
I = range(4)
LAMBDA = 8*len(E)*N//ETA
WORDS = tuple(product((0, N), repeat=2))
FRACTIONAL = tuple(x for x in product((0, HALF, N), repeat=2) if HALF in x)


def prices():
    choices = {}
    ties = tests = 0
    for order in permutations(I):
        rank = {e: i for i, e in enumerate(order)}
        for k in I:
            t = tuple(LAMBDA**(k-rank[i]) if rank[i] <= k else 0 for i in I)
            choices[t] = order[0]
            assert t[order[0]] == max(t) == LAMBDA**k
            for i, j in product(I, repeat=2):
                chosen = t[i] if rank[i] >= rank[j] else LAMBDA*t[j]
                assert chosen == min(t[i], LAMBDA*t[j])
                ties += t[i] == LAMBDA*t[j] > 0
                tests += 1
            assert 2*ETA*t[order[0]] >= 5*N*(sum(t)-t[order[0]])
            # The first test forces at least 3/4 weight on each opposite
            # endpoint. Test the sharp 1/4-loss boundary in the next test.
            for j in order[1:]:
                assert 3*(LAMBDA*t[j]-t[order[0]]) <= 1
                assert LAMBDA*t[j] <= 2*t[order[0]]
    print(f"directions={len(choices)} endpoint tests={tests} positive ties={ties}")
    return choices


def cells(x, y, v):
    return tuple((v[e]-x[a]-y[b]+N, v[e]) for e, (a, b) in enumerate(E))


def defect(x, y):
    for v in (tuple(x[a] for a, b in E),
              tuple(y[b] for a, b in E),
              tuple(abs(x[a]-HALF)+abs(y[b]-HALF) for a, b in E)):
        f = cells(x, y, [z-ETA for z in v])
        assert all(-ETA <= w <= 2*N for pair in f for w in pair)
        yield f


def penalty(x, y, px, py):
    return sum(abs(z-w) for z, w in zip(x+y, px+py) if w != HALF)


def restrictions(choices):
    # One label remains. Take every compatible fixing with free bits on
    # both sides. A large penalty enforces the target cube faces.
    tests = supported = nonconstant = 0
    samples = tuple((x, y, f) for x, y in product(FRACTIONAL, repeat=2)
                    for f in defect(x, y))
    for px, py in product(FRACTIONAL, repeat=2):
        for mask in product(B, repeat=4):
            rows = [(penalty(x, y, px, py), tuple(f[e][mask[e]] for e in I))
                    for x, y, f in samples]
            central = tuple(q for pen, q in rows if pen == 0)
            pivot = [tuple(f[e][mask[e]] for e in I) for f in defect(px, py)]
            for t, i in choices.items():
                a, b = E[i]
                if (px[a], py[b]) != (HALF, HALF) and N*(1-mask[i]) not in (px[a], py[b]):
                    continue
                assert min(q[i] for q in pivot) == -ETA
                gap = lambda q: -sum(t[e]*q[e] for e in I)
                delta = max(map(gap, central))
                assert delta == max(gap(q)-10*sum(t)*pen for pen, q in rows)
                assert ETA*sum(t) >= delta >= ETA*t[i]-2*N*(sum(t)-t[i])
                assert 2*delta >= N*(sum(t)-t[i]) and delta > 0
                tests += 1
                supported += sum(t) > 1
                nonconstant += delta != ETA*sum(t)
    print(f"penalized restrictions={tests} with tail={supported} "
          f"shift below full={nonconstant}")


def regular():
    for label in B:
        for x, y in product(WORDS, repeat=2):
            yield label, x, y, tuple(x[a]*y[b]//N for a, b in E)
        yield label, (HALF,)*2, (HALF,)*2, (HALF, HALF, HALF, 0)


def reading(z, r):
    label, x, y, v = z
    c, d = E[r]
    q = {"unit": 1, ("marker", r): N}
    # Column features, computed without the prices or masks.
    for e, (a, b) in enumerate(E):
        q["agree", e] = N-x[a]-y[b]+2*v[e]
        q["V", e] = N*(e != r)+v[e]-v[r]
    for word, name, h in [(x, "X", c), (y, "Y", d)]:
        for a, bit in product(B, repeat=2):
            q[name, label, a, bit] = word[a] if bit else N-word[a]
            q["corr"+name, label, a, bit] = (N*(a != h)
                                              - (bit == 0)*(word[a]-word[h]))
    for bit in B:
        q["read", label, bit] = cells(x, y, v)[r][bit]
    assert min(q.values()) >= 0
    return {key: v for key, v in q.items() if v}


def paying(t, i, u, delta):
    # Row multipliers in twice their usual units. The only unscaled
    # column is the constant, so give it its own scale below.
    a, b = E[i]
    q = {("V", i): 2*t[i]}
    q["unit"] = 2*delta-N*(sum(t)-t[i])
    for j in B:
        bit = u[i][j]
        q["read", j, bit] = 2*t[i]
        q["corrX", j, a, bit] = 2*t[i]
        q["corrY", j, b, bit] = 2*t[i]
    for r, (c, d) in enumerate(E):
        errors = (i != r)+(a != c)+(b != d)
        q["marker", r] = 2*(6*(t[i]-t[r])-t[i]*errors)
        if r == i:
            continue
        q["agree", r] = t[r]
        for j in B:
            for axis, k in (("X", c), ("Y", d)):
                key = (axis, j, k, u[r][j])
                q[key] = q.get(key, 0)+t[r]
    assert min(q.values()) >= 0
    return q


def replay(choices):
    columns = []
    for z, r in product(regular(), I):
        features = reading(z, r)
        columns.append((z[0], cells(*z[1:]), r, tuple(features.items())))
    rows = checks = opposed = 0
    for t, i in choices.items():
        for u in product(tuple(product(B, repeat=2)), repeat=4):
            delta = ETA*sum(t)
            q = paying(t, i, u, delta)
            rows += 1
            for j, f, r, features in columns:
                gap = delta+sum(t[e]*f[e][u[e][j]] for e in I)+6*N*(t[i]-t[r])
                assert gap > 0
                assert sum(q.get(key, 0)*v for key, v in features) == 2*gap
                checks += 1
                opposed += r != i
    print(f"rows={rows} regular payments={checks} different markers={opposed}")


if __name__ == "__main__":
    directions = prices()
    restrictions(directions)
    replay(directions)
