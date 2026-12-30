"""Finite tests of the split-graph proof. Run with python3 -B checks.py."""

from collections import Counter
from itertools import combinations, permutations, product

# Three clique vertices. Each nonempty subset occurs as a column.
r, m = 3, 7
d = m + r
A = [[((i + 1) >> j) & 1 for i in range(m)] for j in range(r)]
zero = [0] * m
rows = [zero, *A]
differences = [[x - y for x, y in zip(a, b)] for a, b in zip(A, rows)]
E = [tuple(int(i == j) for i in range(d)) for j in range(d)]


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def rank(vectors):
    """Exact elimination over the rationals, without division."""
    pivots = {}
    for v in vectors:
        v = list(v)
        for j in range(len(v)):
            x = v[j]
            if x:
                if j not in pivots:
                    pivots[j] = v
                    break
                p = pivots[j]
                v = [p[j] * a - x * b for a, b in zip(v, p, strict=True)]
    return len(pivots)


def distance(matrix):
    """Minimum support of a nontrivial real row combination."""
    columns = list(zip(*matrix, strict=True))
    n = len(columns)
    for k in range(n + 1):
        for kept in combinations(columns, n - k):
            if rank(kept) < len(matrix):
                return k
    raise AssertionError


# Enumerate indicators by testing every graph edge, independently of B_j.
vertices = []
for z in product((0, 1), repeat=d):
    if sum(z[m:]) <= 1 and all(not z[m+j] or not dot(a, z[:m]) for j, a in enumerate(A)):
        vertices.append(z)
assert len(vertices) == 152
supports = [tuple(i for i, a in enumerate(z) if a) for z in vertices]


def exposed(price):
    scores = [sum(price[i] for i in supp) for supp in supports]
    h = max(scores)
    return h, {vertices[i] for i, s in enumerate(scores) if s == h}


def by_cases(price):
    x, y = price[:m], (0, *price[m:])
    t = [max(xi, 0) for xi in x]
    base = sum(t)
    h, winners = base, [0]
    for j in range(1, r + 1):
        score = y[j] + sum(ti for ti, adj in zip(t, rows[j]) if not adj)
        winners = ([j] if h < score else winners + [j] if h == score else winners)
        h = score + max(0, h - score)
    face = set()
    for j in winners:
        choices = [(0,) if a or xi < 0 else (1,) if xi > 0 else (0, 1)
                   for xi, a in zip(x, rows[j])]
        tag = tuple(int(i == j) for i in range(1, r + 1))
        face.update(q + tag for q in product(*choices))
    return h, face


def gap_price(gaps):
    """Inverse triangular map. May prescribe any ties as well as strict gaps."""
    t = [max(0, g) for g in gaps[:m]]
    y, last = [0], 0
    for j, g in enumerate(gaps[m:]):
        y.append(y[-1] + dot(differences[j], t) + last - g)
        last = max(g, 0)
    return (*gaps[:m], *y[1:])


raw = E[:m] + [tuple((int(j > 0 and i == m+j-1) - int(i == m+j)) for i in range(d))
               for j in range(r)]
b = [[0] * d for _ in range(d)]
for j, a in enumerate(differences):
    b[m+j][:m] = a
    if j:
        b[m+j][m+j-1] = 1
c = [1-x for x in A[-1]] + [0, 0, 1]
linear = E[-1]
assert rank(raw) == d


def path(i, j, mask, stop):
    """Sum path weights from activation j into gap i, avoiding internal stops."""
    if not mask[j]:
        return 0
    return b[i][j] + sum(b[i][h] * mask[h] * path(h, j, mask, stop)
                         for h in range(j+1, i) if h not in stop and b[i][h])


def reverse(mask):
    delta = [0] * d
    for j in reversed(range(d)):
        delta[j] = mask[j] * (c[j] + sum(b[i][j] * delta[i] for i in range(j+1, d)))
    z = tuple(x + dot(delta, col) for x, col in zip(linear, zip(*raw)))
    return tuple(delta), z


def all_signs():
    values, edges = {}, Counter()
    for mask in product((0, 1), repeat=d):
        delta, z = reverse(mask)
        values[mask] = z
        gaps = [2*a - 1 for a in mask]
        assert exposed(gap_price(gaps))[1] == {z}
        for i in range(d):
            if not mask[i]:
                continue
            off = mask[:i] + (0,) + mask[i+1:]
            other = values[off]
            g = [raw[i][l] + sum(path(i, j, mask, ()) * raw[j][l] for j in range(i))
                 for l in range(d)]
            assert all(u - v == delta[i] * a for u, v, a in zip(z, other, g))
            tie = gaps.copy()
            tie[i] = 0
            assert exposed(gap_price(tie))[1] == {z, other}
            edges[int(z != other)] += 1
    assert set(values.values()) == set(vertices)
    print("strict signs", len(values), "single switches changing / hidden", edges[1], edges[0])
    return values


def tree(values):
    reps = {(0,) * d}
    counts = []
    for i in reversed(range(d)):
        leaves = set()
        old = {values[m] for m in reps}
        for off in reps:
            new = off[:i] + (1,) + off[i+1:]
            if values[new] != values[off]:
                assert values[new] not in old
                step = tuple(x-y for x, y in zip(values[new], values[off]))
                assert rank([step, raw[i]]) == 1
                leaves.add(new)
        reps |= leaves
        assert len({values[m] for m in reps}) == len(reps)
        counts.append(len(leaves))
    assert len(reps) == len(vertices)
    print("tree edges by reverse step", counts)


def simplex_masks():
    basis = (1,) * d
    selected = range(m, d)
    # The all-active gaps in raw coordinates include the consecutive tag basis.
    tag_rows = [[int(h <= j) for h in range(r)] for j in range(r)]
    gap_rows = [a + tag for a, tag in zip(A, tag_rows)]
    print("minimum payload / full raw support", distance(A), distance(gap_rows))
    assert distance(A) == 4 and distance(gap_rows) == 5
    assert distance([gap_rows[0], A[0] + tag_rows[1]]) == 1
    assert min(sum(x == 1 for x in a) for a in differences) == 2
    for j in selected:
        for i in range(m):
            assert path(j, i, basis, ()) == A[j-m][i]
            assert path(j, i, basis, selected) == differences[j-m][i]
    assert any(path(j, i, basis, selected) and not path(j, i, basis, ())
               for i in range(m) for j in selected)
    # Hitting a line, a plane with a pure independent direction, and a
    # two-dimensional clique subspace. Rank equality tests over the reals.
    v = (1, -1, 0)
    u = (0,) * m + v
    i = next(i for i, t in enumerate(zip(*A)) if dot(v, t))
    spaces = [[u], [u, E[i]], [E[m], E[m+1]]]
    hits = [0] * len(spaces)
    for bits in product((0, 1), repeat=m):
        gaps = tuple(2*x-1 for x in bits) + (0,) * r
        price = gap_price(gaps)
        h, face = exposed(price)
        assert h == sum(bits) and len(face) == r+1
        base = bits + (0,) * r
        W = [tuple(x-y for x, y in zip(z, base)) for z in face if z != base]
        assert base in face and rank(W) == r
        for j, a in enumerate(A):
            assert tuple(-x*y for x, y in zip(bits, a)) + E[m+j][m:] in W
        for j, space in enumerate(spaces):
            if rank(W + space) < r + len(space):
                hits[j] += 1
    print("simplex masks", 2**m, "hits for three test spaces", hits)
    # Last space hits if the mask uses at most one of 3 nonzero column types
    # projected onto the first two rows. Each occurs twice, plus a free bit.
    assert hits == [2**(m-4), 2**(m-3), 2 * (1 + 3 * 3)]


def balanced():
    """Two pairs of options, then compare winners. Price all four options
    in every order, subtracting the baseline from each score."""
    records = set()
    for bits in product((0, 1), repeat=m):
        x = tuple(2*v - 1 for v in bits)
        for scores in permutations(range(4)):
            y = tuple(dot(a, bits) + s - scores[0] for a, s in zip(A, scores[1:]))
            h, face = exposed(x + y)
            assert len(face) == 1 and h == sum(bits) + max(scores) - scores[0]
            left = int(scores[0] < scores[1])
            right = 2 + int(scores[2] < scores[3])
            pick = int(scores[left] > scores[right])
            records.add((1-left, 3-right, pick))
            # Root gap L-R has coefficients +1,-1 on the two child
            # activations. The readout is the right score plus root activation.
            downstream = (pick, 1-pick, 1)
            assert sum(downstream) == 2
            winner = left if pick else right
            assert winner == scores.index(max(scores))
            flipped = (1-left if pick else right, left if pick else 5-right,
                       right if pick else left)
            assert tuple(int(f != winner) for f in flipped) == downstream
            if all(bits):
                vectors = [[y-x for x, y in zip(rows[a], rows[b])]
                           for a, b in ((0, 1), (2, 3), (left, right))]
                assert distance(vectors) == 4
    assert len(records) == 8
    print("balanced mask/order tests", (2**m)*24, "internal records", len(records))


def orientations():
    """Test all sets of reversed input signs relative to the observed mask.
    Nonzero differences of the masks only scale the unit columns by ±1."""
    tested = 0
    for changed in product((0, 1), repeat=m):
        for switches in product((0, 1), repeat=r):
            leader, vectors = 0, []
            for j, switch in enumerate(switches, 1):
                xcols = [(a-b)*z for a, b, z in zip(rows[j], rows[leader], changed)]
                tags = [int(leader < h <= j) for h in range(1, r+1)]
                vectors.append(xcols + tags)
                if switch:
                    leader = j
            for size in range(1, r+1):
                for subset in combinations(vectors, size):
                    assert distance(subset) <= sum(changed) + r // size
                    tested += 1
    print("reorientation support tests", tested)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    simplex_masks()
    tree(all_signs())
    balanced()
    orientations()
    for w in product((-1, 0, 1), repeat=d):
        assert by_cases(w) == exposed(w)
    print("ternary prices including all ties", 3**d, "vertices", len(vertices))
