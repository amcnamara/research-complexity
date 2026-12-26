def cube():
    # Actual polynomial seed on all 17 bits. Constants have too few values.
    m, k, t = 17, 6, 3
    masks = {sum(1 << ((a+i*d) % m) for i in range(k))
             for a in range(m) for d in range(1, m)}
    special = (1 << k)-1
    assert special in masks and len(masks) == 136
    cube = range(1 << m)
    def table(terms):
        T = bytearray(1 << m)
        for term in terms:
            T[term] = 1
        for bit in range(m):
            x = 1 << bit
            for E in cube:
                if E & x:
                    T[E] |= T[E ^ x]
        return T
    h, g = table(masks), table(masks - {special})
    assert all(g[E] <= h[E] for E in cube)
    P = [E for E in cube if h[E] and not g[E]]
    N = [E for E in cube if not h[E]]
    ans = {b: [] for b in (6, 7)}
    for j in range(t):
        x, y = 2*j, 2*j+1
        omit = (1 << x) | (1 << y)
        # A full star of quota one tests a visible point on any set of size >= 2.
        visible = special & ~omit & ~(1 << 5)
        # Two unequal sets of leaves, three shared leaves, and a matching.
        left = [i for i in range(k) if i not in (x, y)]
        G = [(x, z) for z in left] + [(y, z) for z in left[:3]]
        G += [(6+2*r, 7+2*r) for r in range(5)]
        edge = [(1 << v) | (1 << w) for v, w in G]
        assert sum(special & e == e for e in edge) == 7
        def accepts(E, b):
            raw = E & ~omit if E.bit_count() >= 2 else 0
            return h[raw] or (raw & visible == visible and sum(E & e == e for e in edge) >= b)
        for b in ans:
            assert all(accepts(E, b) for E in P)
            ans[b].append({E for E in N if accepts(E, b)})
    assert all(E & special == special for E in P)
    assert all(g[E] == 0 for E in N)
    assert (len(P), len(N)) == (140, 69582)
    for b, lists in ans.items():
        common = set.intersection(*lists)
        assert all(E & special == 31 for E in common)
        assert len(common) == (15 if b == 6 else 0)
        print('cube', b, len(P), len(N), [len(a) for a in lists], len(common))


def adaptive():
    # A row is a four-term progression inside the sample plus background.
    # Maximize over the row before, never after, the common affine map.
    m = 11
    U = 1 << m
    Y = 15
    rows = {sum(1 << ((a+i*d) % m) for i in range(4))
            for a in range(m) for d in range(1, m)}
    maps = []
    for a in range(1, m):
        for b in range(m):
            phi = [0]*U
            for E in range(1, U):
                x = E & -E
                phi[E] = phi[E ^ x] | 1 << ((a*(x.bit_length()-1)+b) % m)
            maps.append(phi)
    assert len(rows) == 55 and len(maps) == 110
    graphs = {
        'shared': [(0, i) for i in range(2, 7)] + [(1, i) for i in range(2, 5)],
        'matching': [(0, i) for i in range(1, 6)] + [(6, 7), (8, 9)],
        'pairs': [(0, 1), (2, 3), (4, 5), (6, 7)],
    }
    for name, G in graphs.items():
        active = sum(1 << v for v in set().union(*G))
        edges = [(1 << x) | (1 << y) for x, y in G]
        star = sum(1 << y for x, y in G if x == 0)
        q = len(G) - star.bit_count()
        counts = [sum(E & e == e for e in edges) for E in range(U)]
        best = fixed = trials = 0
        for bg in range(U):
            worst = 0
            for W in rows:
                if W & ~(Y | bg) or not W & (Y & ~bg):
                    continue
                score = 0
                holes = W & Y & ~bg
                for phi in maps:
                    E, R = phi[W], phi[bg]
                    residual = counts[E & ~1]
                    candidates = phi[holes] & ~1
                    while candidates:
                        x = candidates & -candidates
                        candidates ^= x
                        H = R | (E ^ x)
                        # Count all b where an off-center deletion causes
                        # a fall and the witness away from the center fails.
                        low = 1 + max(residual, counts[H])
                        trials += 1
                        if low <= counts[E]:
                            assert E & 1 and x & active
                            assert (R & star).bit_count() <= counts[H]
                            assert (R & active).bit_count() < low + 1 + 2*q
                            score += counts[E] + 1 - low
                worst = max(worst, score)
                if W == Y:
                    fixed += score
            best += worst
        assert best >= fixed > 0
        print('adaptive', name, trials, fixed, best)


def timing():
    # Give the list the correct uniform marginal but couple it to a
    # particular point of W. Then repeat with the independent list.
    m, k = 29, 4
    pairs = correlated = independent = 0
    for a in range(1, m):
        for b in range(m):
            W = {(i*a+b) % m for i in range(k)}
            if {0, 1} <= W:
                pairs += 1
                correlated += b in (0, 1)
                independent += sum(x in (0, 1) for x in range(m))
    assert pairs == k*(k-1)
    assert independent == 2*pairs
    assert independent <= 8*pairs < correlated*m
    print('one edge', pairs, independent, correlated*m, 'denominator', m*m*(m-1))


if __name__ == '__main__':
    cube()
    adaptive()
    timing()
