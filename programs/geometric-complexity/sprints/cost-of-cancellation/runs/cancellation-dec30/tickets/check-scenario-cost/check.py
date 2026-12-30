"""Exact checks of the scenario-cost review. Standard library only."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial
from random import Random


def subsets(items):
    items = tuple(items)
    for n in range(len(items) + 1):
        for sub in combinations(items, n):
            yield frozenset(sub)


def matchings(I, L):
    for entries in product((None, *L), repeat=len(I)):
        active = [a for a in entries if a is not None]
        if len(active) == len(set(active)):
            yield entries


def word(bits):
    return frozenset((u, v) for u in bits for v in bits if u <= v)


def dot(price, generator):
    return sum(price.get(key, 0) for key in generator)


def primary(I, L, R, mates, W):
    # All primary scores are in units of 1/1024.
    P = 4*len(I)**2 * 1024
    price = {(i, i): P for i in I}
    price.update({key: -2*P for key in combinations(I, 2)})
    price.update(W)
    for i, mate in enumerate(mates):
        for a in L:
            if a != mate:
                price[i, a] = -sum(W[a, j] for j in R)
        for j in R:
            price[i, j] = -W[mate, j] if mate is not None else 0
    return P, price


def loose(fixed, chosen):
    # Delete an arbitrary subset of the lit free-side pair products.
    full = word(fixed | chosen)
    for delete in subsets(combinations(sorted(chosen), 2)):
        yield full - delete


def generators(I, L, R, mates):
    for i, mate in enumerate(mates):
        forced = {mate} if mate is not None else set()
        yield word({i})
        for B in subsets(R):
            yield from loose({i} | forced, B)
        for B in subsets(L):
            if forced <= B:
                yield from loose({i} | set(R), B)


def right_words(R, mates):
    return {word({i} | B | ({a} if a is not None else set()))
            for i, a in enumerate(mates) for B in subsets(R)}


def check_orders(I, L, R, mates, face):
    orders = [[p for p in permutations(L) if a is None or p[0] == a] for a in mates]
    anchors = right_words(R, mates)
    assert anchors <= face
    seen = set()
    for choice in product(*orders):
        coeff = {key: 1 for key in combinations(L, 2)}
        for i, order in enumerate(choice):
            for rank, u in enumerate(order):
                coeff[i, u] = -rank
        assert all(dot(coeff, g) <= 0 for g in face)
        winners = frozenset(g for g in face if dot(coeff, g) == 0)
        assert anchors <= winners
        assert winners not in seen
        seen.add(winners)
    m = sum(a is not None for a in mates)
    b = len(I)
    assert len(seen) == factorial(b)**(b-m)*factorial(b-1)**m
    return len(seen)


def combined(I, L, R, mates, q):
    # One instance on 4b labels, padded with isolated nodes and repeated rows.
    # The only nonzero arc capacities lie within L or within R.
    edge = {e: max(0, q[e]) for side in (L, R) for e in combinations(side, 2)}
    b = len(I)
    rows = []

    def install(fixed, free, force=None):
        c = dot(q, word(fixed))
        s, t = [0]*(4*b), [0]*(4*b)
        for u in free:
            a = q[u, u] + sum(q[min(u, j), max(u, j)] for j in fixed)
            if u == force:
                c += a
                a = 0
            alpha = a + sum(w for (l, _), w in edge.items() if l == u)
            s[u] = max(0, alpha)
            t[u] = s[u] - alpha
            assert min(s[u], t[u]) >= 0
        rows.append((c+sum(s), s, t))

    for i, a in enumerate(mates):
        install({i}, ())
        install({i} if a is None else {i, a}, R)
        install({i} | set(R), L, a)
    rows.extend(rows[:b])
    assert len(rows) == 4*b
    # Remove the 2b isolated nodes only after checking they have no costs.
    active = set(L) | set(R)
    assert all(s[u] == t[u] == 0 for _, s, t in rows for u in set(range(4*b))-active)
    scores = []
    for B in subsets(active):
        inner = sum(w for (u, v), w in edge.items() if u in B and v not in B)
        for c, s, t in rows:
            scores.append(c - inner - sum(t[u] if u in B else s[u] for u in active))
    return max(scores)


def guard(q, p, P):
    # The price itself replaces selector single (0,0).
    tau = Fraction(q[0, 0], P)
    lo, hi = -sum(map(abs, p.values())), P-1024
    return max(lo*tau, hi*tau) + sum(max(0, w - tau*p.get(e, 0))
                                     for e, w in q.items() if e != (0, 0))


def geometric(b):
    rand = Random(78+b)
    I, L, R = (tuple(range(i*b, (i+1)*b)) for i in range(3))
    words = {word(bits) for bits in subsets(I+L+R)}
    coords = sorted(word(I+L+R))
    cases = tests = orders = count = 0
    for mates in matchings(I, L):
        count += 1
        F = set(generators(I, L, R, mates))
        orders += check_orders(I, L, R, mates, F)
        for g in F:
            assert len([i for i in I if (i, i) in g]) == 1
            assert all((i, i) in g for i in I for j in R if (i, j) in g)
            for side in (L, R):
                for u, v in combinations(side, 2):
                    assert (u, v) not in g or any((i, u) in g and (i, v) in g for i in I)
        for k in range(3):
            W = {(a, j): 1024 + (k if k < 2 else (a+j) % 2) for a in L for j in R}
            P, p = primary(I, L, R, mates, W)
            good = {g for g in words if dot(p, g) == P}
            bad = words - good
            assert good <= F and all(dot(p, g) == P for g in F)
            assert max(dot(p, g) for g in bad) <= P-1024
            assert min(dot(p, g) for g in bad) >= -sum(map(abs, p.values()))
            assert guard(p, p, P) == P - 1024
            cases += 1
            for sign in [-1, 0, 1]:
                q = {e: rand.randint(-12, 12) for e in coords}
                q[0, 0] = sign * rand.randint(1, 10)
                assert combined(I, L, R, mates, q) == max(dot(q, g) for g in F)
                assert guard(q, p, P) >= max(dot(q, g) for g in bad)
                tests += 1
    print(f"b={b}: {count} matchings, {orders} order tests, {cases} primary tests, "
          f"{tests} signed price tests")


def fractional(b, mass):
    # Integers represent grid points divided by mass. Every overlap is tight.
    # Offsets and capacities are sampled separately from the marginal data.
    I = range(b)
    R = range(2*b, 3*b)
    arcs = list(permutations(R, 2))
    rand = Random(532+b)
    readings = []
    for p in product(range(mass+1), repeat=b):
        if sum(p) != mass:
            continue
        for x in product(*(product(range(w+1), repeat=b) for w in p)):
            z = {(i, j): x[i][j-2*b] for i in I for j in R}
            pair = {e: sum(min(z[i, e[0]], z[i, e[1]]) for i in I) for e in arcs}
            readings.append((p, z, pair))
    for _ in range(16):
        c = [rand.randrange(-9, 10) for i in I]
        s = {(i, j): rand.randrange(11) for i in I for j in R}
        t = {(i, j): rand.randrange(11) for i in I for j in R}
        d = {e: rand.randrange(11) for e in arcs}
        exact = max(c[i] - sum(t[i, j] if j in B else s[i, j] for j in R)
                    - sum(w for (u, v), w in d.items() if u in B and v not in B)
                    for i in I for B in subsets(R))
        C = [c[i]-sum(s[i, j] for j in R) for i in I]
        a = {(i, u): s[i, u]-t[i, u]-sum(d[u, v] for v in R if u != v)
             for i in I for u in R}
        observed = max(sum(p[i]*C[i] for i in I)
                       + sum(w*z[e] for e, w in a.items())
                       + sum(w*pair[e] for e, w in d.items()) for p, z, pair in readings)
        assert observed == mass*exact
    print(f"b={b}: {len(readings)} right marginal arrays on grid 1/{mass}, 16 cut tests")


def unboxed():
    # Add a point outside the selector-pair-zero hyperplane of the primary
    # winners. This preserves those vertices in the enlarged primary face.
    I, L, R = (0, 1), (2, 3), (4, 5)
    W = {e: 1024 for e in product(L, R)}
    P, p = primary(I, L, R, (2, None), W)
    g = {e: 0 for e in word(I+L+R)}
    g[0, 0] = 1
    for a in L:
        g[0, a] = -7
        g[1, a] = 100
    g[2, 3] = sum(min(g[i, 2], g[i, 3]) for i in I)
    g[4, 5] = -11
    residual = P - sum(w*g[e] for e, w in p.items())
    g[0, 1] = Fraction(residual, p[0, 1])
    assert g[0, 1] and sum(w*g[e] for e, w in p.items()) == P
    assert all(0 <= g[i, j] <= g[i, i] for i in I for j in R)
    assert g[4, 5] <= sum(min(g[i, 4], g[i, 5]) for i in I)
    assert all(g[2, 3] == g[0, 3]+g[1, a] for a in L)
    print("unboxed left entries: extra point ties every permitted order")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for size in (2, 3):
        geometric(size)
        fractional(size, 4)
    unboxed()
