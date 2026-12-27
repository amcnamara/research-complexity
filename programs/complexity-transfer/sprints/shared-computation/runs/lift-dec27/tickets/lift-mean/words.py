"""Rational word-level replay for (4), squared-error transfer and the wire convention."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

signs = (-1, 1)
p, q = F(1, 8), F(1, 4)
n, h = 8, 3
inputs = list(product(signs, repeat=n))


def subwords(x, stars=None):
    ids = [i for i, b in enumerate(x) if b]
    add = [stars - x.count(0)] if stars is not None else range(len(ids) + 1)
    for k in add:
        if 0 <= k <= len(ids):
            for chosen in combinations(ids, k):
                yield tuple(0 if i in chosen else b for i, b in enumerate(x))


def typ(z):
    return z.count(-1), z.count(1)


def erasures(z, rate):
    for y in subwords(z):
        k = y.count(0) - z.count(0)
        yield y, rate**k * (1-rate)**(len(y) - y.count(0))


def block():
    # At four sites use a larger compatible interior to exercise changes
    # that would be absent with the asymptotic tolerance of (2).
    step, interior = Counter(), Counter()
    u0, v0 = Counter(), Counter()
    for z in product((-1, 0, 1), repeat=4):
        u = typ(z)
        m = p**z.count(0) * ((1-p)/2)**(4-z.count(0))
        for y, w in erasures(z, (q-p)/(1-p)):
            v = typ(y)
            step[u, v] += m*w
            if min(u) >= 1 and max(v) <= 1:
                interior[u, v] += m*w
                u0[u] += m*w
                v0[v] += m*w
    core = sum(interior.values())
    assert 0 < core < 1 and sum(step.values()) == 1
    changed = step.copy()
    for u, v in product(u0, v0):
        assert all(i >= j for i, j in zip(u, v))
        changed[u, v] += u0[u] * v0[v]/core - interior[u, v]
    assert changed != step
    by_input = Counter()
    for (u, _), w in step.items():
        by_input[u] += w
    out = {}
    for x in product(signs, repeat=4):
        out[x] = Counter()
        for z, w in erasures(x, p):
            u = typ(z)
            for y in subwords(z):
                v = typ(y)
                num = prod(comb(i, j) for i, j in zip(u, v))
                out[x][y] += w * changed[u, v] / (by_input[u]*num)
        assert sum(out[x].values()) == 1
    for y in product((-1, 0, 1), repeat=4):
        actual = sum(out[x][y] for x in out) / 16
        assert actual == q**y.count(0) * ((1-q)/2)**(4-y.count(0))
    return out


def full():
    b = block()
    W, marg = {}, Counter()
    for x in inputs:
        W[x] = Counter()
        for (z, a), (w, c) in product(b[x[:4]].items(), b[x[4:]].items()):
            k = (z+w).count(0)
            if k > h:
                continue
            prob = a*c / comb(n-k, h-k)
            for y in subwords(z+w, h):
                W[x][y] += prob
                marg[y] += prob / len(inputs)
        assert all(all(not d or s == d for s, d in zip(x, y)) for y in W[x])
    r = sum(comb(n, k)*q**k*(1-q)**(n-k) for k in range(h+1))
    assert len(marg) == comb(n, h)*2**(n-h)
    assert set(marg.values()) == {r/len(marg)}
    return W, list(marg), r


def row_laws():
    # Balanced on the first block. A dependence of degree five destroys
    # invariance of the support, while all moments through four are unchanged.
    sym = {x: F(1, 96) for x in inputs if sum(x[:4]) == 0}
    nu = {x: 2*a for x, a in sym.items() if x[0] == prod(x[4:])}
    assert len(nu) == 48 and sum(nu.values()) == 1
    assert any(x[1::-1]+x[2:] not in nu for x in nu)
    cap = F()
    for k in range(5):
        for S in combinations(range(n), k):
            def projection(law):
                s = Counter()
                for x, w in law.items():
                    s[tuple(x[i] for i in S)] += w
                return s
            a = projection(nu)
            assert a == projection(sym)
            cap = max(cap, 2**k * max(a.values()))
    assert cap == F(8, 3)
    return sym, nu


def transfer(W, Y, r, sym, nu):
    def square(law, f):
        return sum(w*f[x]**2 for x, w in law.items())

    def project(cols):
        val = {x: sum((w for y, w in W[x].items() if y in cols), F()) for x in inputs}
        a = sum(val.values()) / len(inputs)
        b = [sum(val[x]*x[i] for x in inputs) / len(inputs) for i in range(n)]
        low = {x: a + sum(b[i]*x[i] for i in range(n)) for x in inputs}
        tail = sum((low[x] - val[x])**2 for x in inputs) / len(inputs)
        assert tail <= (1-p)**2 * F(len(cols), len(Y))
        return val, low, tail

    F0 = {y for y in Y if not (y[0] == y[4] == 1 and y[6] == -1)}
    high, low, _ = project(F0)
    err = {x: 1 - low[x] for x in inputs}
    assert square(nu, err) == square(sym, err)
    A = {x for x in nu if x[0:2] != (1, -1)}
    alpha = sum(nu[x] for x in A)
    T = sum(nu[x]*low[x] for x in A)
    assert (alpha-T)**2 <= alpha*square(nu, err)
    # The trimmed row set itself is asymmetric.
    assert 0 < alpha < 1 and 0 < T and any(x[0] != x[1] for x in A)
    for j, d in product(range(n), signs):
        cols = {y for y in Y if y[j] == -d and y[(j+1) % n] != 1}
        high, low, tail = project(cols)
        assert all(not high[x] for x in inputs if x[j] == d)
        z = {x: low[x] if x[j] == d else F() for x in inputs}
        assert square(nu, z) == square(sym, z)
        assert sum(u*u for u in z.values()) / len(inputs) <= tail
    print(f"support={len(nu)} sym={len(sym)} columns={len(Y)} retained={r} "
          f"row mass={alpha} column mass={F(len(F0),len(Y))} signed integral={T}; 16 rail tests")


def matches(Y, nu):
    # Three distinct copies per label, with different row and column
    # guards.  This checks rectangle accounting without assuming a circuit.
    B = [y for y in Y if all(any(t and s != t for s, t in zip(x, y)) for x in nu)]
    assert B
    pairs = len(nu)*len(B)
    all_matches = set()
    marks = Counter()
    hit, copies, raw = 0, 0, 0
    for j, d in product(range(n), signs):
        Xj = {x for x in nu if x[j] == d}
        Yj = {y for y in B if y[j] == -d}
        split_x = (j+1) % n
        split_y = (j+2) % n
        # The union of all three copies is the raw rectangle.
        rects = [(Xj, {y for y in Yj if y[split_y] != -1}),
                 ({x for x in Xj if x[split_x] == 1}, Yj),
                 ({x for x in Xj if x[split_x] == -1}, {y for y in Yj if y[split_y] == -1})]
        a, b, left, active = set(), set(), set(), set()
        for X, V in rects:
            copies += len(X)*len(V)
            active.update(product(X, V))
            A, F1 = X-a, V-b
            P1 = set(product(A, F1))
            assert P1.isdisjoint(left)
            left |= P1
            if len(A)*len(B) <= len(F1)*len(nu):
                a |= A
            else:
                b |= F1
        price = F(len(a),len(nu)) + F(len(b),len(B))
        assert left <= active and price**2 <= len(rects)*F(len(active),pairs)
        assert all(x in a or y in b for x, y in active)
        for x in a:
            marks[x, j] = 1
        for y in b:
            marks[y, j] = 1
        all_matches |= active
        hit += len(active)
        raw += len(Xj)*len(Yj)
    assert len(all_matches) == pairs and raw == hit < copies
    for x, y in all_matches:
        assert any((marks[x, i] or marks[y, i]) and y[i] == -x[i] for i in range(n))
    print(f"cover pairs={pairs} labels={F(hit,pairs)} copies={F(copies,pairs)}")


def circuit(Y, nu):
    # OR of six four-rail ANDs for balance on the first four positions.
    # Binary bracketing in increasing order gives 23 gates.
    terms = sorted({x[:4] for x in nu})

    def disagree(u, y):
        return [i for i in range(4) if u[i] == -y[i]]

    cols = [y for y in Y if all(disagree(u, y) for u in terms)]
    assert len(terms) == 6 and cols
    pairs = common = identified = 0
    for y in cols:
        Q = {(u, disagree(u, y)[0]) for u in terms}
        for x in nu:
            P = {(x[:4], i) for i in range(4)}
            labels = lambda proof: {(i, u[i]) for u, i in proof}
            used = labels(P & Q)
            merged = labels(P) & labels(Q)
            assert len(used) == 1 and used <= merged
            assert all(x[i] == d == -y[i] for i, d in merged)
            pairs += 1
            common += len(used)
            identified += len(merged)
    assert common < identified
    print(f"circuit pairs={pairs} common-wire labels={F(common,pairs)} "
          f"common-vertex labels={F(identified,pairs)}")


if __name__ == "__main__":
    symlaw, law = row_laws()
    W, columns, retained = full()
    transfer(W, columns, retained, symlaw, law)
    matches(columns, law)
    circuit(columns, law)
