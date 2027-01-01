"""Integer checks of the fixed-winner transport identities, with two swaps."""

from itertools import combinations, product

r = 4
k = 3 * r
pairs = tuple(combinations(range(k), 2))
tags = tuple(product((0, 1), repeat=2))
touch = {e: frozenset(u // 2 for u in e if u < 4) for e in pairs}
# Work with prices times r(r-1), and quarter units for fractional tags.
d, B = len(pairs), 32
L = 160 * 2 * B * d


def swap(z, u):
    return u ^ z[u // 2] if u < 4 else u


def moved(z, e):
    return tuple(sorted(swap(z, u) for u in e))


perm = {(z, e): moved(z, e) for z in tags for e in pairs}


def tag(z, row):
    return tuple((w, frozenset(swap(z, u) for u in a)) for w, a in row)


# The two triples are (0,1,4) and (2,3,5). Pins are 6,7.
parent = [(1, (6, 7, 8, 9))]
child = [(12, (0, 2, 6, 7)), (1, (1, 4, 8, 9)), (1, (1, 4, 6, 8)),
         (1, (3, 5, 8, 9)), (1, (3, 5, 6, 8))]
for z in tags:
    for bits in product((0, 1), repeat=6):
        x = {6, 7} | {u for u, a in enumerate(bits) if a}
        tight = all(len(x & a) in (1, 2) for _, a in tag(z, parent + child))
        pattern = all(bits[2*i + z[i]] == 0 and
                      bits[2*i + 1-z[i]] + bits[4+i] == 1 for i in range(2))
        assert tight == pattern

# A segment of price readings with a tie and both strict orientations.
def point(s):
    return {e: s * 8 * ((e == (0, 6)) - (e == (2, 6))) for e in pairs}


ends = (point(-1), point(1))


def score(y, a):
    return sum(y[e] * a[e] for e in pairs)


def bpair(s, t, a, b):
    return 2*t*(1-s) + r*(s-t)*(a+b) + r*(r-1)*a*b


def direct(s, t, x, a):
    j = sum(x[u] for u in a) + s + 1 - t
    return r*(r-1)*(j-1)*(j-2)//2


def fixture():
    yield parent
    yield [(1, (0, 1, 6, 7))]  # both signs tied
    yield [(1, (0, 6, 7, 8))]  # one inactive tag
    for z in tags:
        yield tag(z, parent + child)
        yield tag(z, [(1, (0, 2, 6, 7))])
        yield tag(z, [(2*L, (0, 1, 2, 6)), (1, (0, 2, 6, 7))])
    # A transition tie between the two branches. The two individual
    # frequencies of tag 0 differ by a fraction 1/10 of alpha.
    # L = 320 B d, so that 32 B d alpha = L min(delta).
    yield [(12, (0, 2, 6, 7)), (8, (1, 2, 6, 7))]


def test():
    counts = dict(rows=0, tied=0, small=0, strict=0, columns=0, fractional=0, loss=0)
    # Exercise all four modes and all bits of the six triple positions.
    words = [(s, t, x + (1, 1, 0, 0, 0, 0))
             for x in product((0, 1), repeat=6) for s, t in tags]
    for row in fixture():
        counts['rows'] += 1
        y = {e: sum(w for w, a in row if set(e).issubset(a)) for e in pairs}
        p = [sum(w for w, a in row if u in a) for u in range(4)]
        z = tuple(int(p[i] < p[i+1]) for i in (0, 2))
        delta = [abs(p[i] - p[i+1]) for i in (0, 2)]
        alpha = sum(p)
        U = B*d*alpha
        canon = {e: y[perm[z, e]] for e in pairs}
        A = L * sum(delta)
        hr = max(score(canon, v) for v in ends)
        base = A + hr
        guard = max(score(y, v) for v in ends) + A + 32*U - L * min(delta)
        H = max(guard, base)
        counts['tied'] += guard == base
        counts['small'] += guard > base
        counts['strict'] += guard < base
        e_i = [7*B*sum(y[e] for e in pairs if i in touch[e]) for i in range(2)]
        net = [2*L*delta[i] - e_i[i] for i in range(2)]
        hold = H - base - sum(max(-a, 0) for a in net)
        assert hold >= 0
        fees = {}
        for u in tags:
            fees[u] = []
            for s, t, x in words:
                b = {e: bpair(s, t, x[e[0]], x[e[1]]) for e in pairs}
                g = sum(w*direct(s, t, x, a) for w, a in row)
                g0 = sum(canon[e] * b[perm[u, e]] for e in pairs)
                assert score(y, b) == g
                # Each entry of the difference is local to the two labels.
                adj = {e: b[e] - b[perm[u, perm[z, e]]] for e in pairs}
                assert score(y, adj) == g - g0
                assert all(abs(adj[e]) <= 2*B*sum(u[i] != z[i] for i in touch[e])
                           for e in pairs)
                fees[u].append((g, g0))
                counts['loss'] += 1
        for T in product(range(5), repeat=2):
            u = tuple(int(t > 2) for t in T)
            D = [abs(T[i]-4*z[i]) for i in range(2)]
            pay = sum(max(a, 0)*n + max(-a, 0)*(4-n) for a, n in zip(net, D))
            assert pay >= 0
            for q in (*ends, point(0)):
                for perturb in (-8, 0, 8):
                    w = {e: q[perm[u, e]] + perturb *
                         any(T[i] not in (0, 4) for i in touch[e]) for e in pairs}
                    assert all(4*abs(w[e] - q[perm[v, e]]) <=
                               3*B*sum(abs(T[i]-4*v[i]) for i in touch[e])
                               for v in tags for e in pairs)
                    ps = 4*A - sum(2*L*a*n for a, n in zip(delta, D)) + 4*score(y, w)
                    assert ps <= 4*H
                    if alpha and ps == 4*H:
                        assert not any(D)
                    extra = 4*(score(canon, q) - score(y, w)) + sum(
                        a*n for a, n in zip(e_i, D))
                    for g, g0 in fees[u]:
                        local = g0 + hr - score(canon, q)
                        diff = extra + 4*(g-g0)
                        assert min(local, diff) >= 0
                        assert 4*(local + hold) + diff + pay == 4*(H + g) - ps
                        if not any(D) and guard <= base:
                            assert diff == pay == hold == 0
                        counts['columns'] += 1
                    counts['fractional'] += any(t not in (0, 4) for t in T)
    assert counts['tied'] >= 2 and min(counts['small'], counts['strict']) > 0
    return counts


if __name__ == "__main__":
    print(test())
