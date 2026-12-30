"""Small exact tests of the local equation count. No third-party modules."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from random import Random

rng = Random(253)

def reduce_rows(rows, n):
    """Reduced rows with the first n columns used for pivots."""
    a = [list(map(Q, row)) for row in rows]
    piv = []
    for c in range(n):
        h = len(piv)
        i = next((i for i in range(h, len(a)) if a[i][c]), None)
        if i is None:
            continue
        a[h], a[i] = a[i], a[h]
        s = a[h][c]
        a[h] = [x/s for x in a[h]]
        for j, row in enumerate(a):
            if j != h and row[c]:
                a[j] = [x-row[c]*y for x, y in zip(row, a[h], strict=True)]
        piv.append(c)
    return a, piv


def kernel(rows, n):
    a, piv = reduce_rows(rows, n)
    result = []
    for h in range(n):
        if h in piv:
            continue
        x = [Q(i == h) for i in range(n)]
        for row, i in zip(a, piv):
            x[i] = -row[h]
        result.append(x)
    return result


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def test_equations(t, p, q, trials):
    # Work on (X, B, C), with column j in the proof indexed from zero.
    d = t*(q-1)
    bins = list(range(q-1))
    assigned = errors = corrections = nonzero_skips = missing = 0

    def make_row(u, h):
        # Differences across adjacent c columns are a dense Vandermonde row.
        c = [[0]*q for _ in range(t)]
        b = [[rng.randrange(-4, 5) for l in range(p)] for i in range(t)]
        for j in reversed(bins):
            for i in range(t):
                c[i][j] = c[i][j+1] + (h+1)**(j*t+i)
        x = [[-sum(c[i][j] if u[i][l] <= j else b[i][l] for i in range(t))
              for j in range(q)] for l in range(p)]
        return x, b, c

    def test(f, u, l, j):
        x, b, c = f
        return x[l][j] + sum(c[i][j] if u[i][l] <= j else b[i][l] for i in range(t))

    for trial in range(trials):
        u = [[rng.randrange(q+1) for _ in range(p)] for _ in range(t)]
        h = d-trial % (t+1)
        # A block contains an exact relation and a possible wrong relation
        # on a single left label. Their difference is a pure raw row.
        rows = []
        for a in range(h):
            x, b, c = make_row(u, a)
            wrong = [row[:] for row in x]
            wrong[rng.randrange(p)][rng.randrange(q)] += 1
            rows.append(((wrong, b, c), (x, b, c)))
        left = rng.sample(range(p), p//2)
        batch = sorted(set(range(p))-set(left))
        # Choose the first row passing the prefix. Both have identical J.
        # If both pass, they span the same one-dimensional projected space.
        chosen = [next(f for f in pair if all(test(f, u, l, j) == 0
                  for l in left for j in range(q))) for pair in rows]
        proj = [[f[2][i][j]-f[2][i][j+1] for j in bins for i in range(t)] for f in chosen]
        _, cols = reduce_rows(proj, d)
        assert len(cols) == h
        # A decomposition with a nonsingular minor for each column group.
        match = next(m for m in permutations(range(h))
                     if all(len(reduce_rows(
                       [[proj[m[z]][c] for c in cols if c//t == j]
                        for z, c0 in enumerate(cols) if c0//t == j], cols_in_j)[1]) == cols_in_j
                       for j in bins
                       for cols_in_j in [sum(c//t == j for c in cols)]))
        assigned += 1
        ids = {j: [match[z] for z, c in enumerate(cols) if c//t == j] for j in bins}
        assert sorted(sum(ids.values(), [])) == list(range(h))
        V = {j: kernel([proj[a][j*t:(j+1)*t] for a in ids[j]], t) for j in bins}
        V[-1] = V[q] = []
        assert sum(map(len, V.values())) == d-h
        missing += d-h
        spaces = {}
        faults = {}
        for l in batch:
            spaces[l, -1] = spaces[l, q] = []
            faults[l, -1] = faults[l, q] = 0
            for j in bins:
                keep = []
                for a in ids[j]:
                    f = chosen[a]
                    if any(test(f, u, l, r) for r in range(q)):
                        errors += 1
                        continue
                    x, b, c = f
                    skip = sum((c[i][j+1]-b[i][l])*(u[i][l] == j+1) for i in range(t))
                    nonzero_skips += int(skip != 0)
                    row = proj[a][j*t:(j+1)*t]
                    assert dot(row, [int(u[i][l] <= j) for i in range(t)]) == (
                        x[l][j+1]-x[l][j]+skip)
                    keep.append(row)
                spaces[l, j] = kernel(keep, t)
                faults[l, j] = len(ids[j])-len(keep)
        for step in range(1, q+1):
            for off in range(step):
                kept = [-1]+[j for j in bins if j % step == off]+[q]
                for j, r in zip(kept, kept[1:]):
                    # Work with the indicator of j < position <= r.
                    common = reduce_rows(V[j]+V[r], t)[1]
                    for l in batch:
                        aug = spaces[l, j]+spaces[l, r]
                        dim = len(reduce_rows(aug, t)[1])
                        order = common+[i for i in range(t) if i not in common]
                        piv = reduce_rows([[v[i] for i in order] for v in aug], t)[1]
                        assert len(piv) == dim
                        assert [order[i] for i in piv[:len(common)]] == common
                        assert len(piv)-len(common) <= faults[l, j]+faults[l, r]
                        corrections += 1
    assert min(errors, nonzero_skips, missing) > 0
    print("assignments, errors, bin repairs, nonzero corrections, missing", assigned, errors,
          corrections, nonzero_skips, missing)


def test_blocks():
    # Test (18)-(19) on all subcollections of six small blocks with
    # overlapping rank directions. A maximum score can tie.
    n = 6
    blocks = [[[rng.randrange(-1, 2) for _ in range(5)]
                for _ in range(1+i%3)] for i in range(n)]
    blocks[1] = blocks[0]+blocks[0]
    blocks[5] = blocks[4]+blocks[0]
    sizes = list(map(len, blocks))
    sets = [frozenset(s) for k in range(n+1) for s in combinations(range(n), k)]
    r = {s: len(reduce_rows([v for i in s for v in blocks[i]], 5)[1]) for s in sets}
    w = {s: sum(sizes[i] for i in s) for s in sets}
    tests = 0
    for den in range(1, 7):
        for num in range(1, 2*den+1):
            score = {s: den*r[s]-num*w[s] for s in sets}
            best = max(score.values())
            for s in sets:
                if score[s] != best:
                    continue
                assert num*w[s] <= den*r[s]
                loss = 0
                for i in range(n):
                    rank = r[s | {i}]-r[s]
                    assert den*rank <= num*sizes[i]
                    loss += rank
                assert den*(r[s]+loss) <= den*r[sets[-1]]+num*w[sets[-1]]
                tests += 1
    print("maximizing block collections", tests)


def test_substitution():
    # Gates 1 and 3 are removed, numbered from zero. The raw
    # principal matrix on 0,2,4 is zero. The remaining matrix
    # has rank two when both removed hinges are strictly positive.
    n = 5
    N = [[int(i == j+1) for j in range(n)] for i in range(n)]
    cases = 0
    for gaps in product((-2, 0, 1), repeat=n):
        actual = [max(0, x) for x in gaps]
        w = [x-dot(row, actual) for row, x in zip(N, gaps)]
        for b, c in product((0, 1), repeat=2):
            if any(gaps[i] and (gaps[i] > 0) != bit for i, bit in [(1,b),(3,c)]):
                continue
            # Either bit at a zero gives its value. Only strict
            # elimination is automatically valid for derivatives.
            s = [w[0], w[2]+b*(w[1]+actual[0]), w[4]+c*(w[3]+actual[2])]
            assert s == list(gaps[::2])
            assert all(N[i][j] == 0 for i in range(0,n,2) for j in range(0,n,2))
            cases += 1
    print("conditional word checks", cases)


if __name__ == "__main__":
    test_equations(2, 4, 4, 60)
    test_equations(3, 5, 3, 60)
    test_blocks()
    test_substitution()
