"""Exact spot checks for structural slack identities. No ranks are computed."""
from collections import Counter
from itertools import combinations, permutations, product


def subsets(n):
    for k in range(n+1):
        yield from map(frozenset, combinations(range(n), k))


def prefix():
    rows = gaps = swaps = 0
    n = 5
    words = list(subsets(n))
    for selectors in words[1:-1]:
        payload = sorted(set(range(n))-selectors)
        m, k = len(payload), len(selectors)
        P = m*m+1
        singles = [P if i in selectors else 1 for i in range(n)]
        masks = [n*v-sum(singles) for v in singles]
        assert {i for i in range(n) if masks[i] > 0} == selectors
        for orders in product(permutations(payload), repeat=k):
            rows += 1
            positions = {i: {j: 2*a+1 for a, j in enumerate(order)}
                         for i, order in zip(sorted(selectors), orders)}
            if m >= 2:
                c = [2*P*(k-1)+m*m if j in selectors else
                     sum(cost[j] for cost in positions.values())-2*(m-1)
                     for j in range(n)]
                for i in range(n):
                    margin = 2*c[i]-max(c)
                    assert margin >= 10 if i in selectors else margin <= -10
            for word in words:
                u = len(selectors & word)
                l = len(word)-u
                cross = sum(positions[i][j] for i in selectors & word
                            for j in word-selectors)
                gap = P*(u-1)**2 - l*l + cross
                gaps += 1
                assert gap >= 0
                if not u:
                    assert gap == P-l*l
                if u == 1:
                    assert gap <= 2*l*(m-l)
                for i, order in zip(sorted(selectors), orders):
                    for j, h in zip(order, order[1:]):
                        moved = dict(positions[i])
                        moved[j], moved[h] = moved[h], moved[j]
                        change = sum(moved[a]-positions[i][a] for a in word-selectors)
                        assert (i in word)*change == 2*(i in word)*((j in word)-(h in word))
                        swaps += 1
    for n in range(5, 201):
        for m in range(2, n):
            t = n-m
            c = 2*(t-1)*(m*m+1)+m*m
            assert c >= 10 and c-2*(t*(2*m-1)-2*(m-1)) >= 10
    print("prefix rows, gaps, swaps", rows, gaps, swaps)


def parity():
    # Cycle of length three. The two incidence tables use 3-bit edge labels.
    def gadget(x, gamma):
        return (x & 1) ^ (((x >> 1) & gamma).bit_count() & 1)

    def table(a, b, charge):
        return tuple(int(gadget(x, a) ^ gadget(y, b) == charge)
                     for x, y in product(range(8), repeat=2))

    masks = {(a, b, bit): table(a, b, bit)
             for a, b, bit in product(range(4), range(4), range(2))}
    assert len(set(masks.values())) == 32
    assert all(sum(w) == 32 for w in masks.values())
    nrows = changes = 0
    for gamma in product(range(4), repeat=3):
        for charge in product(range(2), repeat=3):
            if sum(charge) % 2 != 1:
                continue
            nrows += 1
            w = [masks[gamma[i-1], gamma[i], charge[i]] for i in range(3)]
            hist = Counter()
            for x in product(range(8), repeat=3):
                hits = [w[i][8*x[i-1]+x[i]] for i in range(3)]
                hist[sum(hits)] += 1
                if hits == [1, 1, 0]:
                    # Toggle the first two tables. The other mask is optimal at q.
                    new = [masks[gamma[i-1], gamma[i], charge[i] ^ (i < 2)]
                           for i in range(3)]
                    assert sum(new[i][8*x[i-1]+x[i]] for i in range(3)) == 0
                    dist = sum(a != b for wa, wb in zip(w, new) for a, b in zip(wa, wb))
                    assert 2 - 2*dist == -254
                    changes += 1
            assert set(hist) == {0, 2}
    print("parity masks, adjacent changes", nrows, changes)


def trees():
    n = 6
    words = list(subsets(n))
    graph = [[(0, 1), (1, 2), (2, 3), (0, 4), (0, 5)],
             [(0, i) for i in range(1, n)]]
    count = 0
    for edges in graph:
        for Z in words:
            root = min(Z) if Z else 0
            seen = {root}
            directed = []
            while len(seen) < n:
                for i, j in edges:
                    if (i in seen) == (j in seen):
                        continue
                    directed.append((j, i) if i in seen else (i, j))
                    seen.update((i, j))
            slacks = {}
            for S in words:
                s = len(S)
                if not 2 <= s < n:
                    continue
                u, v = (s-1)*(2*n-s), s*(s-1)
                value = s-1-sum(i in S and j in S for i, j in edges)
                value += u*len(S-Z)+v*len(Z-S)
                terms = sum(i in S and j not in S for i, j in directed)
                if Z:
                    terms += u*len(S-Z)+(v-1)*len(Z-S)+len((Z-{root})-S)
                else:
                    terms += s*u-1+(0 in S)
                assert terms == value >= 0
                slacks[S] = value
                # The centered reading annihilates every constant edge-price shift.
                uc, vc = 2*(s-1)*(n-s), 2*s*(s-1)
                adjusted = value+(uc-u)*len(S-Z)+(vc-v)*len(Z-S)
                terms = sum(i in S and j not in S for i, j in directed)
                if Z:
                    terms += uc*len(S-Z)+(vc-1)*len(Z-S)+len((Z-{root})-S)
                else:
                    terms += s*uc-1+(0 in S)
                assert terms == adjusted >= 0
                count += 1
            if edges == graph[0] and Z == frozenset(range(5)):
                first = slacks[Z-{1}]
                second = slacks[Z-{2}]
                both = slacks[(Z-{1, 2}) | {5}]
                assert first+second-both == 1-24
    print("tree decompositions", count)


def caps():
    # Compare discrete threshold integration with the maximal prefix excess.
    n, k = 7, 3
    rows = sorted(combinations(range(n), k), key=lambda row: (sum(row), row))
    count = 0
    for B in subsets(n):
        coeff = [{0: 1, 1: -16}.get(len(B.intersection(A)), 0) for A in rows]
        best = max(sum(coeff[:j]) for j in range(len(rows)+1))
        for g in (0, 1, 2, 20, 10**40):
            weights = [min(100, (len(rows)-i)*g) for i in range(len(rows))]
            weighted = sum(x*y for x, y in zip(coeff, weights))
            assert weighted <= 100*best
            assert weighted == sum(sum(x for x, y in zip(coeff, weights) if y >= h)
                                   for h in range(1, 101))
            count += 1
    print("cap checks", count)



def edges():
    # Exhaust all retained orientation sets for t=4 on a fixed edge.
    t = 4
    profiles = list(product((0, 1), repeat=t))
    for mask in range(1 << len(profiles)):
        size = mask.bit_count()
        if size == 0:
            continue
        marks = 0
        for i in range(t):
            count = sum(b[i] for j, b in enumerate(profiles) if mask >> j & 1)
            marks += 8*max(count, size-count) > 5*size
        assert marks**2*size <= 3*16**2*len(profiles)

    # V and all initial segments, trying two different orders.
    m = 5
    rows = [(e, sig) for e in combinations(range(m), 2) for sig in profiles]
    totals = []
    for order in (rows, sorted(rows, key=lambda row: (sum(row[1]), row[0]))):
        total = 0
        for i in range(t):
            for S in subsets(m):
                hits = best = 0
                for length, (edge, sig) in enumerate(order, 1):
                    v = int(edge[sig[i]] in S) - int(set(edge) <= S)
                    assert v in (0, 1)
                    hits += v
                    best = max(best, 10*hits-9*length)
                total += best
        totals.append(total)
    assert len(rows) == 160
    print("orientation masks, scaled maximum sums", 1 << len(profiles), totals)


def balanced():
    for ell in range(1, 50):
        for m in range(3*ell-1, 301):
            gap = m*m+1-ell**2-4*(ell-1)*(m-ell+1)
            assert gap == (m-3*ell+1)*(m-ell+3)+2*ell+2 > 0
    print("balanced identity checked through ell=49, m=300")



def stars():
    # Four labeled leaves and three centers. None denotes an unused leaf.
    radix = 8
    total = 0
    for neighbors in product((None, 0, 1, 2), repeat=4):
        degrees = [neighbors.count(j) for j in range(3)]
        eligible = [i for i, j in enumerate(neighbors) if j is not None]
        for left in product((0, 1), repeat=len(eligible)):
            need = [0]*3
            for i, bit in zip(eligible, left):
                need[neighbors[i]] += 1-bit
            wanted = sum(radix**neighbors[i] for i, bit in zip(eligible, left) if not bit)
            for candidate in product(*(range(d+1) for d in degrees)):
                digit = sum(c*radix**j for j, c in enumerate(candidate))
                assert (digit == wanted) == (list(candidate) == need)
                total += 1
    assert radix - (radix+1)*radix + radix**2 == 0
    print("star certificates", total)


if __name__ == "__main__":
    prefix()
    parity()
    trees()
    caps()
    edges()
    balanced()
    stars()
