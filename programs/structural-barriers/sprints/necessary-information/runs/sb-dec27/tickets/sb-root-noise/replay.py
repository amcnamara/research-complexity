"""Run from the ticket directory with python3 -B replay.py. Standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product


def test_pruning():
    # Each of six edges is absent, bad or good. The last two cases have
    # weights 1 or 2. Use all row pairs as overlapping events in both columns.
    rows = [3 << (2*i) for i in range(3)]
    cols = [21, 42]
    pairs = [rows[i] | rows[j] for i, j in combinations(range(3), 2)]
    cases = states = cascades = 0
    for digits in product(range(-2, 3), repeat=6):
        weight = [abs(x) for x in digits]
        good = sum(1 << i for i, x in enumerate(digits) if x > 0)
        full = sum(weight)

        @lru_cache(None)
        def mass(mask):
            return sum(a for i, a in enumerate(weight) if mask >> i & 1)

        if any(mass(mask) == 0 for mask in rows + cols):
            continue
        bad = full - mass(good)
        # All masses and caps are scaled by 20.
        for scale in (1, 5, 10):
            groups = [(r, 10*mass(r)) for r in rows] + [
                (pair & col, scale*mass(col)) for pair in pairs for col in cols
            ]

            @lru_cache(None)
            def terminals(mask):
                nonlocal states, cascades
                states += 1
                loss = sum(t for g, t in groups if g & good and not g & mask)
                assert 20*(mass(good) - mass(mask)) <= loss
                active = {g for g, t in groups if 0 < 20*mass(mask & g) < t}
                if not active:
                    lost = sum(mass(r) for r in rows if not r & mask)
                    assert 20*lost <= 2*(20*bad + len(pairs)*scale*full)
                    return {mask}
                ans = set()
                for g in active:
                    new = mask & ~g
                    for h, t in groups:
                        if h not in active and 0 < 20*mass(new & h) < t:
                            cascades += 1
                    ans |= terminals(new)
                return ans

            assert len(terminals(good)) == 1
            cases += 1
    assert cascades
    print("pruning cases, visited states, newly deficient incidences", cases, states, cascades)


def test_tails():
    k, tau, beta = 10**10, F(1, 10**14), F(1, 10**60)
    gain_root = F(1, 10**50)
    removed = beta + 4*(gain_root + 2*beta)/tau
    assert removed < F(5, 10**36)
    assert 2*k*removed < F(1, 10**24)
    for n in (1, 2, 17, 10**30):
        forward = F(1, 10**10*n*n)
        lam = 4*forward
        reverse = F(1, 8)
        assert 2*(2*k*removed + n*n*lam) < F(1, 10**9)
        assert F(1, 2)-2*reverse == F(1, 4)
        assert lam-2*forward == 2*forward > 0
        assert 2*k*reverse > 1 > lam
        # Uniform basis vectors on a star with one observer. All forecasts
        # after the first mean are constant. The first directional variance
        # is at most 1/m for every unit vector. No common endpoint can
        # satisfy the claim with the order of quantifiers reversed.
        m = 10**38*n*n
        assert F(1, m)/tau**2 <= forward
        assert (m*lam).denominator == 1
        assert 1 - F(1, m) > 2*k*tau
    margin = F(13, 40)
    assert F(1, 3)-4*k*tau > margin
    assert margin-F(1, 1000) > F(8, 25)
    assert 1 - F(3, 40)/F(3, 10)**2 == F(1, 6)
    assert F(1, 2*k+1)/F(5, 1000)**2 < F(2, 10**6)
    accuracy = 6*(F(1, 10**5)+F(4, 10**94))
    a = F(318, 1000)
    contribution = (1+a)/2 - 4*(1-a)/6
    assert contribution == F(613, 3000)
    assert (F(5, 6)-accuracy)*contribution-F(4, 3)*accuracy > F(1, 6)
    assert F(1, 72)-F(1, 10**4) > F(1, 100)
    print("return, endpoint, selection, distance and advantage constants passed")


def test_feedback():
    # Enumerate all nonempty restrictions of masks to one interval of
    # length m=2. Far cells never meet a legal supplier in this interval.
    m = 2
    positions = list(product(range(m), repeat=2))
    tests = 0
    for k in (1, 2):
        tables = set()
        for word in product(range(m), repeat=m):
            h = m//k
            table = tuple(word[j*h:(j+1)*h] for j in range(k))
            tables.add(table)
            for filling in product((-1, 0, 1), repeat=m*m):
                cells = {p: v for p, v in zip(positions, filling, strict=True) if v >= 0}
                if any(p[0] != q[0] and cells[p] != cells[q]
                       for p, q in combinations(cells, 2)):
                    continue
                hit = [cells[u, i] for u, i in enumerate(word) if (u, i) in cells]
                if not hit:
                    continue
                active = {u for u, _ in cells}
                if len(active) == 1:
                    u, = active
                    request, offset = divmod(u, h)
                    bit = cells[u, table[request][offset]]
                else:
                    bit = next(iter(cells.values()))
                assert all(bit == v for v in hit)
                tests += 1
        assert len(tables) == m**m
    # A larger example exercises all intermediate request lengths.
    m = 4
    for k in (1, 2, 4):
        h = m//k
        tables = {tuple(x[j*h:(j+1)*h] for j in range(k))
                  for x in product(range(m), repeat=m)}
        assert len(tables) == m**m
        for table in tables:
            for u in range(m):
                j, i = divmod(u, h)
                assert table[j][i] == sum(table, ())[u]
                tests += 1
    print("feedback tests", tests)



def test_graph():
    # Weights in hundredths. These are all threshold patterns, in order
    # of the observer anchor test, supplier, observer degree, opposite.
    cases = [(0, 0), (17, 18), (20, 19), (23, 24), (29, 30)]
    n = 4
    tiles = set(range(n))
    masks = [set(c) for i in range(1, n+1) for c in combinations(tiles, i)]
    tested = named = extra_deletions = 0
    for assignment in product(cases, repeat=6):
        supplier, anchor, degree, opposite = [
            [set() for _ in tiles] for _ in range(4)
        ]
        for (i, j), (h, g) in zip(combinations(range(n), 2), assignment, strict=True):
            for graph, edge in ((supplier, h >= 20), (anchor, g >= 18),
                                (degree, g >= 24), (opposite, g >= 30)):
                if edge:
                    graph[i].add(j)
                    graph[j].add(i)
        for true in masks:
            if any(anchor[i] & true for i in true):
                continue
            for t in (1, 2, 3):
                left, right = tiles.copy(), tiles.copy()
                count = 0
                for i in sorted(true):
                    if len(supplier[i] & left) > t:
                        count += 1
                        left -= supplier[i]
                        right -= anchor[i]
                assert count*t <= n and true <= right <= left
                right -= {i for i in right if len(degree[i] & right) > t}
                assert true <= right
                assert all(len(opposite[i] & right) <= t for i in right)
                named += count
                extra_deletions += len(left - right)
                tested += 1
    assert named and extra_deletions
    print("graph cases, named anchors, extra deletions", tested, named, extra_deletions)

    # Normalize the common true label to 1. Compare every distinct pair
    # meeting at z. Allow every result on pairs of false tiles.
    questions = 0
    for labels in product((0, 1), repeat=n):
        for true in masks:
            if any(not labels[i] for i in true):
                continue
            for covering in masks:
                if not covering & true:
                    continue
                pairs = list(combinations(covering, 2))
                for answers in product((0, 1), repeat=len(pairs)):
                    if any((i in true or j in true) and not a
                           for (i, j), a in zip(pairs, answers, strict=True)):
                        continue
                    alive = tiles.copy()
                    for pair, a in zip(pairs, answers, strict=True):
                        alive -= {i for i in pair if labels[i] != a}
                    assert true <= alive
                    for default in (0, 1):
                        sent = {i for i in alive if labels[i] != default}
                        assert default ^ bool(sent & covering) == 1
                    questions += 1
    print("overlap tests", questions)


if __name__ == "__main__":
    test_pruning()
    test_tails()
    test_feedback()
    test_graph()
