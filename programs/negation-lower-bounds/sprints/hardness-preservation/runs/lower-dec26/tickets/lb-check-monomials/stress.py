"""Exact finite checks for weighted monomial comparisons. No floating point."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def points(E):
    while E:
        x = E & -E
        E -= x
        yield x


def score(P, X):
    return sum((w for e, w in P.items() if e & X == e), F(0))


def merge(terms):
    out = Counter()
    for e, w in terms:
        assert w >= 0
        out[e] += F(w)
    return {e: w for e, w in out.items() if w}


def value(line, t):
    slope, intercept = line
    return slope*t + intercept


def segment(P, t, end):
    # Right-hand affine piece of the entire greedy sweep. A minimum
    # at a tie takes the smaller slope until the next crossing.
    remaining, z = {}, {}
    stop = end
    unit = (F(0), F(1))
    for e, w in P.items():
        opts = [(F(w), F(0))] + [remaining.get(x, unit) for x in points(e)]
        a, b = min(opts, key=lambda ab: (value(ab, t), ab[0]))
        for c, d in opts:
            if c < a:
                cross = (d-b)/(a-c)
                assert cross > t
                stop = min(stop, cross)
        z[e] = a, b
        for x in points(e):
            c, d = remaining.get(x, unit)
            remaining[x] = c-a, d-b
    return stop, z, remaining


def split(P, s):
    assert s >= 1 and 0 not in P and all(w > 0 for w in P.values())
    if not P:
        return {}, 0
    end = 1/min(P.values())
    _, last, caps = segment(P, end, end)
    if sum(value(z, end) for z in last.values()) < s:
        B = {}
        t = end
    else:
        t = F(0)
        while t < end:
            stop, z, caps = segment(P, t, end)
            assert stop > t
            total = tuple(map(sum, zip(*z.values())))
            if value(total, stop) >= s:
                assert value(total, t) < s and total[0] > 0
                t = (s-total[1])/total[0]
                assert 0 < t <= stop
                B = {e: value(ab, t)/t for e, ab in z.items() if value(ab, t)}
                break
            t = stop
        else:
            raise AssertionError("No crossing")
    A = sum(x for x, ab in caps.items() if value(ab, t) == 0)
    assert A.bit_count() <= s * max(e.bit_count() for e in P)
    assert all(0 <= B.get(e, 0) <= w and (B.get(e) == w or A & e) for e, w in P.items())
    assert all(s*sum(w for e, w in B.items() if e & x) <= sum(B.values()) for x in caps)
    return B, A


def pieces(P, s):
    B, A = split({e: w for e, w in P.items() if e}, s)
    left = {e: w-B.get(e, 0) for e, w in P.items() if e and w > B.get(e, 0)}
    return P.get(0, F(0)), B, A, left


class Tree:
    def __init__(self, P, s, tau, words):
        a, B, cover, left = pieces(P, s)
        self.v = [score(P, E) for E in words]
        self.level = a + tau*sum(B.values())
        base = [a + score(B, E) for E in words]
        self.sparse = [v <= self.level for v in base]
        self.dense = [v >= self.level for v in base]
        owners = {e: next(points(e & cover)) for e in left}
        self.root = {x: Tree(merge((e ^ x, w) for e, w in left.items()
                                   if owners[e] == x), s*s, tau, words)
                     for x in sorted(set(owners.values()))}
        self.order = sorted(self.root, key=lambda x: -self.root[x].level)
        self.Z = sum(self.root)
        for x, child in self.root.items():
            assert not child.Z & x
            self.Z |= child.Z
            for E in words:
                self.sparse[E] &= child.sparse[E]
                self.dense[E] &= child.dense[E]
                if E & x:
                    base[E] += child.v[E]
        assert base == self.v


def chain(P, s, D, r, words):
    # At rho=1/2 every background is equally likely. Check the
    # deterministic margin event as well as the increasing test.
    tau = F(1, 4 << r)
    level, J = F(0), set(words)
    fire, sparse = set(words), set(words)
    while any(P):
        a, B, A, left = pieces(P, s)
        residual = merge((e & ~A, w) for e, w in left.items())
        M = sum(B.values())
        level += a + tau*M
        C = sum(x for x in points(len(words)-1) if D*sum(w for e, w in B.items() if e & x) > M)
        on = 0
        for E in words:
            b = score(B, E)
            bound = a+b+score(residual, E)
            assert score(P, E) <= bound and (A & ~E or score(P, E) == bound)
            mu = sum(w / (1 << (e & ~C).bit_count()) for e, w in B.items() if not e & C & ~E)
            on += mu >= 2*tau*M
            if A & ~E or mu < 2*tau*M:
                J.discard(E)
            if b < mu-tau*M:
                fire.discard(E)
            if b > tau*M:
                sparse.discard(E)
        assert on >= len(words)*2*tau
        P = residual
    level += P.get(0, F(0))
    return level, J, J & fire, sparse


def sweep():
    # The greedy total can decrease. An endpoint cover can be used
    # even if the total crossed the requested value at an earlier time.
    P = merge([(7, 1), (1, 4), (2, 4), (4, 4)])
    totals = []
    for t in (F(0), F(1, 5), F(1)):
        _, z, _ = segment(P, t, F(1))
        totals.append(sum(value(ab, t) for ab in z.values()))
    assert totals == [0, F(13, 5), 1] and split(P, 2) == ({}, 7)
    print("path", *(str(x) for x in totals))

    # One residual pair with two cover points must be counted once.
    Q = merge([(3, 11), (1, 4), (2, 2)])
    _, B, cover, left = pieces(Q, 3)
    assert cover == 3 and not B
    assert sum(w*(e & cover).bit_count() for e, w in left.items()) == 28
    assert score(Q, 3) == 17
    # A non-root deletion breaks comparison if Z is replaced by the root set.
    H = 2**256
    T = Tree(merge([(3, H), (4, F(1, H))]), 3, F(1, 16), range(8))
    assert T.sparse[3] and T.dense[0] and T.Z == 7 and sum(T.root) == 5
    assert T.v[3] == H and T.v[1] == 0
    print("count once", 17, 28, "root mask", sum(T.root), "all labels", T.Z)

def grid():
    H = 2**256
    tiny = F(1, H)
    families = {
        'single': [(1, H), (2, 1), (4, tiny), (8, tiny**2), (16, 0)],
        'hub': [(1, 3), (2, H), (3, H**2), (5, H), (9, 1), (17, tiny), (33, tiny**2)],
        'pairs': [(3, H), (12, 1), (48, tiny), (2, tiny**2), (1, H)],
        'nested': [(1, H), (3, H), (7, H), (15, 1), (10, tiny), (8, 1), (5, tiny**2)],
        'ties': [(1, 1), (2, 1), (4, 1), (3, 2), (12, 2), (48, 2), (8, 1)],
        'dense': [(1 << i, 1) for i in range(6)] +
                 [(2**i + 2**j, 1) for i, j in combinations(range(6), 2)],
    }
    words = range(64)
    stats = Counter()
    for name, terms in families.items():
        P = merge(terms)
        rank = max(e.bit_count() for e in P)
        tau = F(1, 4 << rank)
        for D in (2, 3, 4):
            tree = Tree(P, D, tau, words)
            p = next(iter(tree.order), 0)
            Q = {e: w for e, w in P.items() if not e & p}
            records = [chain(Q, s, D, rank, words) for s in range(1, 5)]
            for l, J, fire, sparse in records:
                assert all(tree.v[E & ~p] <= l for E in sparse)
                assert all(tree.v[R & ~p] >= l for R in fire)
                assert all(R ^ p in J for R in J)
                assert all(R | x in J for x in points(63) for R in J)
            levels = {x: tree.level + tree.root[x].level for x in tree.order}
            levels[0] = tree.level
            checks = {l for l, *_ in records} | set(tree.v) | set(levels.values())
            quotas = sorted({z for c in checks for z in (c, c+tiny**3) if z > 0})
            for E in words:
                if not tree.sparse[E]:
                    continue
                for R in words:
                    if not tree.dense[R]:
                        continue
                    for x in points(E & ~R):
                        N = (E ^ x) | R
                        if not x & tree.Z:
                            assert tree.v[E] <= tree.v[N]
                        solo = not (x & tree.Z and E & tree.Z & ~x)
                        if x & tree.Z and solo:
                            assert tree.v[E] <= levels.get(x, tree.level)
                        earlier = x in levels and x != p and any(
                            R & y for y in tree.order[:tree.order.index(x)])
                        for b in quotas:
                            if b > tree.v[E]:
                                break
                            low = bool(p and b <= levels[p])
                            choice = next((i for i, (l, *_) in enumerate(records) if l >= b), None)
                            protected = low and choice is None
                            if protected and x != p and E in records[-1][3]:
                                stats['reserved'] += 1
                                assert tree.v[N] >= b
                            if x == p and low:
                                if protected or R not in records[choice][2]:
                                    continue
                                kind = 'force'
                                if solo and b == records[choice][0]:
                                    stats['level tie'] += 1
                            elif x in levels and x != p:
                                if not earlier:
                                    if solo and tree.v[N] < b:
                                        stats['need earlier'] += 1
                                    continue
                                kind = 'earlier'
                            else:
                                kind = 'other'
                            if solo:
                                stats[kind] += 1
                                assert tree.v[N] >= b
                            elif tree.v[N] < b:
                                stats['need second hit'] += 1
    assert all(stats[s] for s in ('reserved', 'force', 'level tie', 'earlier', 'other',
                                  'need earlier', 'need second hit'))
    print("quota checks", sorted(stats.items()))


def cube():
    # Full-cube control. Positive circuit g omits one minimal term of h.
    m, k = 17, 6
    terms = {sum(1 << ((a*i+b) % m) for i in range(k))
             for a in range(1, m) for b in range(m)}
    target = 63
    assert len(terms) == 136 and target in terms
    words = range(1 << m)

    def table(terms):
        t = bytearray(1 << m)
        for v in terms:
            t[v] = 1
        for j in range(m):
            x = 1 << j
            for v in words:
                if v & x:
                    t[v] |= t[v ^ x]
        return t

    h, g = table(terms), table(terms - {target})
    assert all(g[E] <= h[E] for E in words)
    P = [E for E in words if h[E] and not g[E]]
    N = [E for E in words if not h[E]]
    C = 2**1024
    for step in (0, 1):
        accepted = []
        for j in range(3):
            pair = 3 << (2*j)
            visible = 31 & ~pair

            def yes(E):
                # Multiply score and quota by C for exact integer comparison.
                value = C*C*(bool(E & 64) + (E & pair == pair)) + C*(E & 3 == 3) + bool(E & 32)
                return h[E & ~pair] or (E & visible == visible and value >= C*C + C + step)

            assert all(yes(E) for E in P)
            accepted.append({E for E in N if yes(E)})
        common = set.intersection(*accepted)
        print('cube', step, len(P), len(N), [len(a) for a in accepted], len(common))
        assert all(accepted) and len(common) == (111 if step == 0 else 0)
        assert all(E & 127 == 95 for E in common)

def adaptive():
    # Indexing by bits. In the two-term example of sweep(), vertex 1
    # (bit 2) occurs below the root. At the high quota it can be fatal.
    m = 11
    words = range(1 << m)
    Y = sum(1 << i for i in {0, 1, 4, 9})  # (i-3)^2 on 1 through 6
    terms = set()
    for a, b, c in product(range(m), repeat=3):
        image = {(a*i*i+b*i+c) % m for i in range(1, 7)}
        if len(image) >= 3:
            terms.add(sum(1 << i for i in image))
    assert Y in terms
    maps = []
    for a in range(1, m):
        for b in range(m):
            phi = [0]*(1 << m)
            for E in range(1, len(words)):
                bit = E & -E
                phi[E] = phi[E ^ bit] | 1 << ((a*(bit.bit_length()-1)+b) % m)
            assert phi[0] == 0 and len(set(phi)) == len(words)
            maps.append(phi)
    fixed = best = coupled = 0
    for R in words:
        if not Y & ~R:
            continue
        def risk(W):
            return (W & ~R).bit_count() * (W.bit_count()-1)
        W = max((M for M in terms if not M & ~(Y | R) and M & ~R),
                key=lambda v: (risk(v), -v))
        y = next(points(W & ~R))
        hit = via_y = 0
        for phi in maps:
            E, B = phi[W], phi[R]
            if E & 3 == 3 and not B & 2:
                hit += 1
                assert phi[Y] & 2 and ((E ^ 2) | B) & 3 != 3
                assert (E & 7).bit_count() >= 2
                via_y += phi[y] == 2
        assert hit == risk(W) >= risk(Y)
        assert via_y == W.bit_count()-1
        fixed += risk(Y)
        best += hit
        coupled += m*via_y
    # An independent uniform singleton selects the fatal point one time
    # per m draws. Taking phi(y) instead preserves its uniform marginal.
    assert coupled > best > fixed
    print("adaptive", len(terms), fixed, best, coupled, "denominator", len(words)*m*len(maps))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Use Python without optimization")
    sweep()
    grid()
    adaptive()
    cube()
