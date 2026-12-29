"""Small finite checks for bit-common-weight, using only the standard library."""

from itertools import combinations, product
from math import comb

# F4 = F2[w]/(w^2 + w + 1) encoded as a + 2 b for a + w b.
powers = (1, 2, 3)
times = tuple(tuple(0 if not i or not j else powers[(i + j - 2) % 3]
                    for j in range(4)) for i in range(4))


def rank4(rows):
    pivots = {}
    for row in rows:
        v = list(row)
        for j in range(len(v)):
            a = v[j]
            if not a:
                continue
            if j not in pivots:
                inverse = times[a][a]
                pivots[j] = [times[inverse][x] for x in v]
                break
            v = [x ^ times[a][y] for x, y in zip(v, pivots[j])]
    return len(pivots)


def two_labels():
    """Take all two-label centered trits and all common weights."""
    values = set()
    for a, b in product(range(3), repeat=2):
        q = ((0, a), (b, 0))
        price = support = decision = 9
        for u, v in product(range(4), repeat=2):
            g = ((1, u), (v, 1))
            lifted = [[g[x][y] if j == (i + q[x][y]) % 3 else 0
                       for y, j in product(range(2), range(3))]
                      for x, i in product(range(2), range(3))]
            ranks = []
            total = [[0, 0], [0, 0]]
            for f in range(3):
                matrix = [[times[g[x][y]][powers[f*q[x][y] % 3]]
                           for y in range(2)] for x in range(2)]
                ranks.append(rank4(matrix))
                assert ranks[-1] == 2 - (times[times[u][v]][powers[f*(a+b) % 3]] == 1)
                for x, y in product(range(2), repeat=2):
                    total[x][y] ^= matrix[x][y]
            assert total == [[1, u if not a else 0], [v if not b else 0, 1]]
            assert sum(ranks) == rank4(lifted)
            padded = [[g[x][y] if j == (i + q[x][y]) % 3 and k == h else 0
                       for y, j, k in product(range(2), range(3), range(3))]
                      for x, i, h in product(range(2), range(3), range(3))]
            assert rank4(padded) == 3 * sum(ranks)
            price = min(price, sum(ranks))
            support = min(support, rank4(total))
            if max(u, v) < 2 and (a or not u) and (b or not v):
                # Binary entries stay binary during this elimination.
                decision = min(decision, rank4(g))
        assert price == (3 if (a+b) % 3 == 0 else 5)
        assert support == (2 if a or b else 1)
        assert decision == (1 if a and b else 2)
        assert 2 <= support*decision and support <= price <= 3*support
        values.add((price, support, decision))
    print("Two labels, 144 lifts and padded lifts. (L,h,d) =", sorted(values))


def sum3(scales, rows):
    return tuple(sum(c*x for c, x in zip(scales, col)) % 3 for col in zip(*rows))


def quotient_and_center():
    """Overlapping d_i = e_i - e_0. Check a single center used at all 9 frequencies."""
    words = tuple(product(range(2), repeat=4))
    dirs = [(2, int(i == 1), int(i == 2), int(i == 3)) for i in range(1, 4)]
    for n in range(4):
        for subset in combinations(dirs, n):
            span = [sum3(c, subset) for c in product(range(3), repeat=n)] if n else [(0,)*4]
            assert len(set(span)) == 3**n
            image = {min(sum3((1, 1), (x, v)) for v in span) for x in words}
            assert len(image) * 8**n <= len(words) * 7**n

    identity = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    rotation = ((0, 1, 0, 0), (2, 0, 0, 0), (0, 0, 0, 1), (0, 0, 2, 0))
    matrices = [tuple(sum3(ab, pair) for pair in zip(identity, rotation))
                for ab in product(range(3), repeat=2)]
    choices = [set(sum3(d, m) for m in matrices) for d in dirs]
    assert all(len(s) == 9 for s in choices)
    # The center has zero first row, so the other rows are the specified images.
    total = 0
    sums = []
    for center in product(*choices):
        z = ((0,)*4,) + center
        rank_sum = 0
        for mat in matrices:
            residual = [sum3((1, -1), pair) for pair in zip(mat, z)]
            killed = sum(sum3(d, residual) == (0,)*4 for d in dirs)
            images = [sum3(word, residual) for word in words]
            size = len(set(images))
            assert size * 8**killed <= len(words) * 7**killed
            total += size
            # The phase uses y-x in place of y to keep the diagonal one.
            phase = [[powers[sum(c*(b-a) for c, a, b in zip(row, x, y)) % 3]
                      for y in words] for row, x in zip(images, words)]
            assert all(p[i] == 1 for i, p in enumerate(phase))
            r = rank4(phase)
            assert r <= size
            rank_sum += r
        sums.append(rank_sum)
    assert len(sums) == 9**3
    assert sum(sums) <= total
    assert total * 72**3 <= len(sums) * 9 * 16 * 71**3
    print("All 8 quotients and 729 centers. Aggregate rank and image count =", sum(sums), total)


def subspaces():
    """List the subspaces of F4^4 once by reduced row echelon bases."""
    for d in range(5):
        for pivots in combinations(range(4), d):
            free = [(i, j) for i, p in enumerate(pivots)
                    for j in range(p+1, 4) if j not in pivots]
            for entries in product(range(4), repeat=len(free)):
                basis = [[int(p == j) for j in range(4)] for p in pivots]
                for (i, j), a in zip(free, entries):
                    basis[i][j] = a
                span = {(0,)*4}
                for row in basis:
                    span = {tuple(x ^ times[c][y] for x, y in zip(v, row))
                            for v in span for c in range(4)}
                assert len(span) == 4**d
                yield d, span


def modulation():
    """Check (5) by maximizing independently over each normalized vector."""
    labels = tuple(product(range(2), repeat=2))
    diag = [tuple(powers[(a*x+b*y) % 3] for x, y in labels)
            for a, b in product(range(3), repeat=2)]
    orbits = [[tuple(tuple(times[z][w] for z, w in zip(v, phase)) for phase in diag)
               for v in product(range(4), repeat=4) if v[i] == 1] for i in range(4)]
    counts = [0]*5
    for d, span in subspaces():
        counts[d] += 1
        hits = sum(max(sum(vector in span for vector in orbit) for orbit in options)
                   for options in orbits)
        assert hits <= len(diag)*d
    assert counts == [1, 85, 357, 85, 1]
    print("Modulation, all subspaces by dimension =", counts)


def rank3(rows):
    pivots = {}
    for row in rows:
        v = [a % 3 for a in row]
        for j in range(len(v)):
            a = v[j]
            if not a:
                continue
            if j not in pivots:
                pivots[j] = [a*x % 3 for x in v]
                break
            v = [(x-a*y) % 3 for x, y in zip(v, pivots[j])]
    return len(pivots)


def encoder():
    """Projective ternary rows on four sites. Check the hit and span arguments."""
    code = [x for x in product(range(3), repeat=4)
            if next((a for a in x if a), 0) == 1]
    assert len(code) == 40
    for x in product(range(3), repeat=4):
        if any(x):
            support = [c for c in code if sum(a*b for a, b in zip(c, x)) % 3]
            assert len(support) == 27 and rank3(support) == 4
    # By symmetry choose the 2+2 split. Compute all mixed products once.
    blocks = [tuple((u[i]*v[j] + u[j]*v[i]) % 3
                    for i in (0, 1) for j in (2, 3))
              for u, v in product(code, repeat=2)]
    assert rank3(blocks) == 4
    hits = [sum(sum(a*b for a, b in zip(z, p)) % 3 != 0 for z in blocks)
            for p in product(range(3), repeat=4) if any(p)]
    assert 25*min(hits) >= 9*len(blocks)
    print("Encoder, least hit count out of 1600 =", min(hits))


def cycles():
    """Check the lossless deletion on all no-loop arrow maps for 3 and 5 slots."""
    count = 0
    for n in [3, 5]:
        for arrow in product(*([j for j in range(n) if j != i] for i in range(n))):
            count += 1
            seen = []
            j = 0
            while j not in seen:
                seen.append(j)
                j = arrow[j]
            cycle = seen[seen.index(j):]
            dropped = set(cycle[:2*(len(cycle)//2)])
            assert dropped and 2*len(dropped) >= len(cycle)
            # Equalities must propagate along every arrow of the chosen cycle.
            for eq in product((0, 1), repeat=n):
                if all(not eq[i] or eq[arrow[i]] for i in cycle):
                    assert sum(eq) % 2 == sum(eq[i] for i in range(n) if i not in dropped) % 2
    print("Cycle maps =", count)


def signed():
    for p in [1, 3, 9, 27, 81]:
        for diagonal in range(-15, 16, 2):
            shift = 243 + (-diagonal-1) % p
            for value in range(-240, 241):
                residue = comb(shift + value, p-1) % 3
                assert residue == int((value-diagonal) % p == 0)
                if residue and value % 2 == 0:
                    assert abs(value-diagonal) >= p

    # Two independent five-bit distances mod three. A reached block has distance 0 or 3.
    checks = 0
    for x in range(1 << 10):
        a, b = (x >> 5).bit_count(), (x & 31).bit_count()
        lift = (1-a)*(1-b)
        if a % 3 == 0 and b % 3 == 0:
            assert lift % 2 == (x == 0)
            assert (lift-1) % 3 == 0
            checks += x != 0
    assert checks == 120
    print("Signed binomials = 38480. Reached zeros per row at the two-block product =", checks)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    two_labels()
    quotient_and_center()
    modulation()
    encoder()
    cycles()
    signed()
