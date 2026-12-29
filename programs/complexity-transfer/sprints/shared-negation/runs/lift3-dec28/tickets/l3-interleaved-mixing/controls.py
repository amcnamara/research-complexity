"""Finite tests for bins, shifted ranks, typed constraints and local obstructions."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product


def neighbors(n):
    for x in range(1 << n):
        for i in range(n):
            y = x | (1 << i)
            if x != y:
                yield x, y


def bin_controls():
    # Bisection of a monotone four-valued label gives the clamped
    # thresholds. On a slab, mixed cuts must depend on the free axis only.
    pts = list(product(range(3), repeat=2))
    edges = [(x, y) for x in pts for y in pts if sum(abs(a-b) for a, b in zip(x, y)) == 1]
    rows = list(combinations_with_replacement(range(4), 3))
    cases = uncharged = 0
    for mat in product(rows, repeat=3):
        if any(mat[i][j] > mat[i + 1][j] for i in range(2) for j in range(3)):
            continue
        p = {(i, j): mat[i][j] for i, j in pts}
        for cuts in range(8):
            levels = [0] + [i + 1 for i in range(3) if cuts >> i & 1] + [4]
            blocks = list(zip(levels, levels[1:]))
            label = {x: next(a for a, b in blocks if a <= p[x] < b) for x in pts}
            good = {x for x in pts if all(label[x] != label[y] for u, y in edges if u == x)}
            bound = 0
            for lo, stop in blocks:
                hi = stop - 1
                values = [2] if lo < 2 <= hi else [2, 1 if hi < 2 else 3]
                split = (lo ^ hi).bit_length()
                valid = [x for x in good if label[x] == lo]
                breaks = [set(), set()]
                for q in values:
                    switches = [
                        {y[i] for x, y in edges if y[i] > x[i] and p[x] < q <= p[y]}
                        for i in range(2)
                    ]
                    if all(switches):
                        for a, b in zip(breaks, switches):
                            a.update(b)
                for i in range(2):
                    def key(x):
                        side = (p[x] >> (split - 1)) & 1 if split else 0
                        return side, sum(x[i] >= b for b in breaks[i])

                    assert len({key(x) for x in valid}) == len(valid)
                bound += 2 * (1 + min(map(len, breaks)))
            assert len(good) <= bound
            uncharged += len(good) > 2 * len(blocks)
            cases += 1
    # On a 4 by 4 grid the label i+j changes at every edge.
    # Singleton bins alone would give only fourteen points without mixing.
    witness = {(i, j): i + j for i, j in product(range(4), repeat=2)}
    assert all(abs(witness[x] - witness[y]) == 1 for x in witness for y in witness
               if sum(abs(a-b) for a, b in zip(x, y)) == 1)
    assert len(witness) > 2 * len(set(witness.values()))
    print("Three-level grids with partitions, failures without mixed charge", cases, uncharged)
    print("Four-level sum grid, good points and uncharged limit", len(witness),
          2 * len(set(witness.values())))


def forest_controls():
    # Colors of the vertices induce uniform crossing bits for all labelled trees.
    n = 5
    trees = 0
    for edges in combinations(combinations(range(n), 2), n - 1):
        seen = {0}
        for _ in range(n):
            for a, b in edges:
                if a in seen or b in seen:
                    seen.update((a, b))
        if len(seen) != n:
            continue
        trees += 1
        counts = Counter()
        balanced = []
        for bits in product((0, 1), repeat=n):
            cross = tuple(bits[a] ^ bits[b] for a, b in edges)
            counts[cross] += 1
            if sum(bits) == n // 2:
                balanced.append(cross)
        assert len(counts) == 2 ** (n - 1) and set(counts.values()) == {2}
        assert all(2 * sum(col) >= len(balanced) for col in zip(*balanced))
    assert trees == 125
    print("Five-vertex trees", trees)


def bands():
    # Use the signed DNF with an exact minterm for every true input.
    edges = list(neighbors(4))
    masks = range(16)
    functions = cells = 0
    for f in product((False, True), repeat=16):
        if any(f[x] and not f[y] for x, y in edges):
            continue
        functions += 1
        ones = [x for x in masks if f[x]]
        for k in range(6):
            prev = [s.bit_count() >= k for s in masks]
            for d in range(1, 5):
                cur = []
                for s in masks:
                    neg = sum(1 << i for i in range(4) if prev[s & ~(1 << i)])
                    signed = any(not (x & ~s) and (x | neg) == 15 for x in ones)
                    got = s.bit_count() >= k + d or (s.bit_count() >= k and signed)
                    assert got == (s.bit_count() + d * f[s] >= k + d)
                    cur.append(got)
                    cells += 1
                assert all(not cur[x] or cur[y] for x, y in edges)
                prev = cur
    assert functions == 168
    print("Monotone four-input predicates, simulated band cells", functions, cells)


def backwards(bits):
    # Insertion sort as a fixed comparator list. Recover each complement
    # using the original two inputs and the two available output signs.
    work = list(bits)
    history = []
    for i in range(1, len(bits)):
        for j in reversed(range(i)):
            x, y = work[j:j + 2]
            history.append((j, x, y))
            work[j:j + 2] = [x & y, x | y]
    score = sum(bits)
    assert work == sorted(bits)
    rev = [i < len(bits) - score for i in range(len(bits))]
    for j, x, y in reversed(history):
        nl, nh = rev[j:j + 2]
        rev[j:j + 2] = [nh or (y and nl), nh or (x and nl)]
    assert rev == [not x for x in bits]


def projection(mask):
    # Affine hulls of subsets of the four points of the binary plane.
    size = mask.bit_count()
    return min(3, size), mask if size <= 2 else 15


def rank_controls():
    masks = range(16)
    for width in range(9):
        for bits in product((0, 1), repeat=width):
            backwards(bits)
    cases = checks = 0
    windows = list(combinations_with_replacement(range(4), 2))
    for lo, hi in windows:
        d = hi - lo + 2
        h = d + 1
        rs = [max(0, min(d, projection(x)[0] - lo + 1)) for x in masks]
        for bit, polarity in product(range(4), range(2)):
            e = [int(0 < rs[x] < d and (projection(x)[1] >> bit & 1) == polarity)
                 for x in masks]
            assert all(rs[x] + e[x] <= rs[y] + e[y] for x, y in neighbors(4))
            for w in (1, 2, 3):
                labels = {}
                for x, y in product(masks, repeat=2):
                    W = h * (x.bit_count() + y.bit_count())
                    R = rs[x] + rs[y]
                    A = (W + w * R) // w
                    assert (W + w * (R + e[x])) // w == A + e[x]
                    high = A + int(rs[x] == d) + int(rs[y] == d)
                    nonlow = A + int(rs[x] >= 1) + int(rs[y] >= 1)
                    active = high == A and nonlow == A + 2
                    assert active == all(lo <= projection(z)[0] <= hi for z in (x, y))
                    u = x.bit_count() + 2 * y.bit_count()
                    score = A + high + nonlow + u // 4
                    labels[x | y << 4] = 4 * score + (0 if active else u % 4)
                    cases += 1
                for s, t in neighbors(8):
                    assert labels[s] <= labels[t]
                    checks += 1
    print("Shifted scores, comparable actual labels", cases, checks)


def recoding():
    # Truth tables for all 4 by 4 maps fixing the all-one vector.
    # One violation of a displayed equation is allowed for the deletion test.
    count = pivotal = cross = 0
    odd = [row for row in range(16) if row.bit_count() % 2]
    for rows in product(odd, repeat=4):
        table = [sum(((z & row).bit_count() % 2) << i for i, row in enumerate(rows))
                 for z in range(16)]
        if len(set(table)) < 16 or len({table[x] & 3 for x in range(4)}) < 4:
            continue
        count += 1
        cross += int(any(row & 12 for row in rows[:2]) and any(row & 3 for row in rows[2:]))
        witness = [set() for _ in range(9)]
        for xy, z in product(range(16), repeat=2):
            violation = (z ^ (xy | 12)) | ((table[z] ^ (xy | 3)) << 4)
            if violation.bit_count() <= 1:
                witness[violation.bit_length()].add(xy)
        assert witness[0] == {15}
        private_x = {z & 3 for z in range(16) if z & 12 == 12}
        private_y = {out >> 2 for out in table if out & 3 == 3}
        assert 0 in private_x and 0 in private_y
        for freed in witness[1:]:
            assert any(xy != 15 for xy in freed)
            pivotal += 1
    print("Recodings, nonzero blocks in both directions, pivotal rows", count, cross, pivotal)


def recovered_pairs(D):
    n = len(D)
    for k in range(n):
        D = [[D[i][j] and (D[i][k] or D[k][j]) for j in range(n)] for i in range(n)]
    R = [all(D[i][:i]) for i in range(n)]
    E = [[any(all(not R[s] or (D[i][s] and D[j][s]) for s in range(n) if s != q)
              for q in range(n)) for j in range(n)] for i in range(n)]
    assert all(E[i][j] != D[i][j] for i in range(n) for j in range(n))
    return E, sum(R)


def signed_rows():
    # Every combination of pin-zero, pin-one and free on a four-cycle.
    # Read the opposite permission to assert the absence of each lifted edge.
    edges = [(0, 2), (1, 2), (1, 3), (0, 3)]
    tables = {}
    for leaves in product((1, 2, 3), repeat=4):
        D = [[i != j for j in range(8)] for i in range(8)]
        for mask, (i, j) in zip(leaves, edges):
            for sign, bit in product(range(2), repeat=2):
                u, v = 2 * i + bit, 2 * j + (bit ^ sign)
                D[u][v] = D[v][u] = bool(mask & (1 << (1 ^ sign)))
        E, roots = recovered_pairs(D)
        ok = set()
        for bits in product((0, 1), repeat=4):
            truth = all(mask & (1 << (bits[i] ^ bits[j]))
                        for mask, (i, j) in zip(leaves, edges))
            lifted = [b ^ sign for b in bits for sign in (0, 1)]
            joint = all(not E[i][j] or lifted[i] == lifted[j]
                        for i in range(8) for j in range(i))
            assert joint == truth
            if truth:
                ok.add(bits)
        tables[leaves] = ok, roots
    for a, b in product(tables, repeat=2):
        if all(not (x & ~y) for x, y in zip(a, b)):
            assert tables[a][0] <= tables[b][0] and tables[a][1] <= tables[b][1]
    assert sum(not t[0] for t in tables.values()) == 8
    print("Signed row masks, contradictions", len(tables), 8)


def matching_truth(perms, deleted):
    # Compare projection by a table of disconnections with the definition
    # for all assignments of the six interface bits.
    n = 6
    rows = [(a, 3 + b) for perm in perms for b, a in enumerate(perm)]
    edges = [e for j, e in enumerate(rows) if not deleted >> j & 1]
    D = [[i != j and (i, j) not in edges and (j, i) not in edges for j in range(n)]
         for i in range(n)]
    E, roots = recovered_pairs(D)
    ok = set()
    for word in range(64):
        def equal(i, j):
            return ((word >> i) ^ (word >> j)) & 1 == 0

        truth = all(equal(i, j) for i, j in edges)
        projected = all(not E[i][j] or equal(i, j) for i in range(n) for j in range(i))
        assert projected == truth
        if truth:
            # Exposed a=x, d=1+y
            ok.add(word ^ 56)
    return {mask for mask in range(64) if any(not (xy & ~mask) for xy in ok)}, roots


def optional_layers():
    checks = strict = 0
    for ps in product(permutations(range(3)), repeat=2):
        cases = [matching_truth(ps, deleted) for deleted in range(64)]
        for x, y in neighbors(6):
            p, px = cases[x]
            q, qx = cases[y]
            assert p <= q and px <= qx <= px + 1
            if px == qx:
                assert p == q
            strict += (p != q)
            checks += 1
        for i in range(6):
            assert cases[63 - (1 << i)][0] != cases[63][0]
    i, c = (0, 1, 2), (1, 2, 0)
    private = matching_truth((i,), 0)[0] & matching_truth((c,), 0)[0]
    shared = matching_truth((i, c), 0)[0]
    assert shared == {x for x in range(64) if x & 7 == 7 or x & 56 == 56}
    assert (63 ^ 1 ^ 16) in private - shared
    print("Layer masks, adjacent deletions, strict changes", 36 * 64, checks, strict)
    print("Identity and cycle, private-only passes", len(private - shared))


def expanding_controls():
    # Two copies of the three-dimensional cube use distinct roles.
    # At width three deletion of a star can isolate one vertex.
    edges = list(neighbors(3))
    star = [sum(1 << j for j, e in enumerate(edges) if i in e) for i in range(8)]
    domains = [x for x in range(1 << len(edges)) if x.bit_count() <= 3]
    source = 1 << len(edges)

    def discrepancy(A):
        bits = source if A & 1 else 0
        for i in range(8):
            if A >> i & 1:
                bits ^= star[i]
        return bits

    image = {discrepancy(A): A for A in range(256)}
    assert len(image) == 256 and image[source] == 255
    marked = {b for b, A in image.items() if A.bit_count() <= 3 and b.bit_count() <= 3}
    while True:
        new = {a ^ b for a in marked for b in marked if (a ^ b).bit_count() <= 3}
        if new <= marked:
            break
        marked |= new
    assert all(image[x].bit_count() <= 3 for x in marked)
    assert all((source ^ discrepancy(A)) not in marked
               for A in range(256) if A.bit_count() <= 3)

    def giant(D):
        rest = set(range(8))
        while rest:
            part = {min(rest)}
            for _ in range(8):
                for j, (a, b) in enumerate(edges):
                    if not D >> j & 1 and (a in part or b in part):
                        part.update((a, b))
            if len(part) > 4:
                return part
            rest -= part
        raise AssertionError(D)

    defects = [[] for _ in range(8)]
    for assignment in range(1 << len(edges)):
        bad = [i for i in range(8)
               if (assignment & star[i]).bit_count() % 2 != int(i == 0)]
        if len(bad) == 1:
            defects[bad[0]].append(assignment)
    giants = {D: giant(D) for D in domains}
    projections = {}
    for D, G in giants.items():
        per_defect = [{word & D for word in defects[i]} for i in G]
        # Defect can be placed at any vertex of G, so it can avoid any three.
        assert len(G) >= 7 and per_defect[0]
        assert all(p == per_defect[0] for p in per_defect)
        projections[D] = per_defect[0]
    nested = 0
    for D, E in product(domains, repeat=2):
        if D & ~E:
            continue
        assert giants[E] <= giants[D]
        assert projections[D] == {y & D for y in projections[E]}
        nested += 1
    print("Cube discrepancy images, marked, defect domains, nested pairs",
          len(image), len(marked), len(domains), nested)


if __name__ == "__main__":
    bin_controls()
    forest_controls()
    bands()
    rank_controls()
    recoding()
    optional_layers()
    signed_rows()
    expanding_controls()
