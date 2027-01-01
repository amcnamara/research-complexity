"""Fixed r=3 geometry. Exercise two incident auxiliary chambers, not a full fan."""
from fractions import Fraction as F
from itertools import combinations, product

pairs = tuple(combinations(range(9), 2))
masks = tuple(combinations(range(9), 3))
inside = tuple(e for e in pairs if 8 not in e and e != (0, 1))
free = (0, 1, 4, 5, 6, 7)
extra = [tuple(sorted((2, 3, i))) for i in free] + [(2, 4, 5), (3, 4, 5)]
rays = [e + (8,) for e in inside] + extra
assert len(rays) == 35 and len(set(rays)) == 35


def pair_row(a):
    return tuple(int(i in a and j in a) for i, j in pairs)


basis = [(1,)*36] + [pair_row(a) for a in rays]


def coordinates(w):
    """Subtract the marker, then recover coefficients of the eight extra triples."""
    b = {e: F(v-w[0]) for e, v in zip(pairs, w)}
    h = [(sum(b[min(i, j), max(i, j)] for j in range(8) if i != j)
          - b[i, 8])/2 for i in range(8)]
    s = (2*h[2]+2*h[3]-sum(h[i] for i in free))/3
    p, q = h[2]-s, h[3]-s
    weights = [h[i]-(p+q if i in (4, 5) else 0) for i in free] + [p, q]
    first = [b[i, j]-sum(t for a, t in zip(extra, weights) if i in a and j in a)
             for i, j in inside]
    return [F(w[0])] + first + weights


def chart(c, side):
    """Sign + uses the zero endpoint, sign - the other endpoint of segment 36."""
    return c[:8]+[side*(c[8]-c[9]), c[9 if side == 1 else 8]]+c[10:]


def chart_rays(side):
    both = tuple(i+j for i, j in zip(basis[8], basis[9]))
    return basis[:8]+[basis[8 if side == 1 else 9], both]+basis[10:]


def check_words():
    for j, w in enumerate(basis):
        assert coordinates(w) == [int(i == j) for i in range(36)]
    # Test the defining loss, its corrected product, the erroneous display,
    # the pair reading and nonnegativity of all word factors in both charts.
    count = wrong = 0
    for s, t, *v in product((0, 1), repeat=11):
        b = {(i, j): 2*t*(1-s)+3*(s-t)*(v[i]+v[j])+6*v[i]*v[j]
             for i, j in pairs}
        assert sum(b.values()) >= 0
        for a in masks:
            j = sum(v[i] for i in a)
            g = t*(1-s)+(s-t)*j+j*(j-1)//2
            x = j+s-t
            assert g >= 0 and 2*g == x*(x-1)
            assert 6*g == sum(b[e] for e in combinations(a, 2))
            wrong += 2*g != x*(x+1)
            count += 1
    # The nonconstant chart rays are pure masks or the sum of two.
    print("pure word entries, discrepancies with the pinned product", count, wrong)


def probes():
    for i in range(84):
        yield "pure", [F(j == i) for j in range(84)]
    yield "center", [F(1, 84)]*84

    def near(d):
        # d records 35 coordinates, one-based. Remain inside the simplex.
        a = [F(4096-sum(d[1:]), 84*4096)]*84
        for j, r in enumerate(rays, 1):
            a[masks.index(r)] += F(d[j], 4096)
        assert min(a) > 0
        return a

    for j in range(1, 8):
        for side in (1, -1):
            d = [2]*36
            d[j], d[8] = 12, 2+side
            yield f"strict {side} {j}", near(d)
    for dx, dh in product((-2, -1, 0, 1, 2), repeat=2):
        d = [3]*36
        d[1], d[2], d[8] = 8+dx, 8-dx, 3+dh
        yield f"wall {dx} {dh}", near(d)
    for j in range(1, 36):
        d = [2]*36
        d[j] = -1
        yield "outside", near(d)


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b) if x and y)


# Segments [-t_i,0] in the directions reading c_1,...,c_35 and h=c_8-c_9.
# Use a lift with two endpoint slacks per segment.
length = [F(1, i+2) for i in range(36)]
M = 37
sides = (1, -1)
selector = [F(0 in a and 1 in a) for a in masks]


def aux_columns(side):
    # Row functions in each pair are the positive and negative parts.
    # Pay M times the deficit of one shifted point by its endpoint slacks.
    zero = [v for t in length for v in (0, M*t)]
    if side == -1:
        zero[-2:] = zero[-2:][::-1]
    columns = [zero]
    for i in range(1, 36):
        idx = {8: 36, 9: 9 if side == 1 else 8}.get(i, i)
        col = zero.copy()
        j = 2*(idx-1)
        if i == 8 and side == -1:
            j += 1
        col[j] += 1
        col[j ^ 1] -= 1
        assert min(col) >= 0 and col[j]+col[j ^ 1] == M*length[idx-1]
        columns.append(col)
    return columns


def old_columns(scale):
    # Row functions are the original 84 mixture weights and eight old deficits.
    # Slots 0..6 are the first seven scores, 7 is a duplicate, 8 the mean,
    # 9 the second wall, 10 the eighth full score and 11 the strict loser.
    units = [[F(i == j) for j in range(8)] for i in range(8)]
    avg = [(x+y)/2 for x, y in zip(units[0], units[1])]
    second = [(x+y)/2 for x, y in zip(avg, units[-1])]
    reps = units[:7]+[units[0], avg, second, units[-1], avg]
    return [[scale if i == 11 else F(0)]*84+u for i, u in enumerate(reps)]


def check_chambers():
    cols = {side: aux_columns(side) for side in sides}
    lift = {side: chart_rays(side) for side in sides}
    scales = (F(1, 10**60), F(1), F(10**60))
    old = {scale: old_columns(scale) for scale in scales}
    # All sums are actual vertices. Each old point has a private invisible
    # singleton tag. Expose the auxiliary endpoint, then raise its old tag.
    rows = checks = smaller = wrong = ties = 0
    strict = set()
    for name, lam in probes():
        assert sum(lam) == 1 and min(lam) >= 0
        rows += 1
        w = [sum(t for a, t in zip(masks, lam) if i in a and j in a) for i, j in pairs]
        c = coordinates(w)
        assert c[0] == dot(selector, lam)
        h, avg = c[8]-c[9], (c[1]+c[2])/2
        scores = c[1:8]+[c[1], avg, avg-h, avg-2*h, avg-1]
        top = max(scores)
        exposed = {j for j, val in enumerate(scores) if val == top}
        assert 11 not in exposed and ((0 in exposed) == (7 in exposed))
        assert (9 in exposed) == (h == 0 and c[1] == c[2] == top)
        d = c[1:]+[h]
        signs = [z for v in d for z in (max(0, v), max(0, -v))]
        support = sum(t*max(0, -v) for t, v in zip(length, d))
        for side in sides:
            cf = chart(c, side)
            assert all(dot(cf, col) == y for col, y in zip(zip(*lift[side]), w))
            loss = support+(0 if side == 1 else length[-1]*h)
            assert (loss == 0) == (min(c[1:]) >= 0 and side*h >= 0)
            if loss == 0:
                assert min(cf) >= 0
                if 9 in exposed:
                    assert {0, 1, 8, 10} <= exposed
                    ties += 1
                # A full cell of the same auxiliary label contains each tie.
                covers = [*range(7), 0, 0, 0 if side == 1 else 10,
                          0 if side == 1 else 10, 0]
                assert all(covers[i] in exposed for i in exposed)
                if min(lam) > 0 and min(c[1:]) > 0 and side*h > 0:
                    distinct = exposed-{7}
                    if len(distinct) == 1:
                        strict.add((side, next(iter(distinct))))
            aux = [dot(signs, f) for f in cols[side]]
            assert aux[0] == M*loss
            assert all(aux[i] == cf[i]+M*loss for i in range(1, 36))
            if cf[8]+(M-1)*loss < 0:
                smaller += 1
            for scale in scales:
                u = [scale*(top-x) for x in scores]
                b = lam+u[:7]+[u[10]]
                assert len(b) == 92 and len(signs) == 72 and min(b+signs) >= 0
                for index, (deficit, z) in enumerate(zip(u, old[scale])):
                    assert min(z) >= 0 and dot(b, z) == deficit
                    # Only the marker uses an old nonzero word. Its old
                    # column is (z + selector) + (M-1)z, all others use Mz.
                    prior = M*dot(b, z)
                    total = M*(deficit+loss)
                    assert all(cf[i]+total == prior+aux[i]+(w[0] if i == 0 else 0)
                               and cf[i]+total >= 0 for i in range(36))
                    checks += 36
                    if index == 9 and side == 1 and name == "wall 0 1":
                        # Both charts have full cells containing the wall.
                        # Taking the other basis can break the fixed multiplier.
                        assert h > 0 and deficit == scale*h and loss == 0
                        bad = chart(c, -1)[8]+total
                        assert (bad < 0) == (M*scale < 1)
                        wrong += int(bad < 0)
    assert strict == {(s, i) for s in sides for i in range(7)} | {(-1, 10)}
    assert smaller and wrong == 1 and ties
    print("rows, strict full intersections, second-wall contacts", rows, len(strict), ties)
    print("shifted entries, smaller multiplier failures, switched-label failure",
          checks, smaller, wrong)


if __name__ == "__main__":
    check_words()
    check_chambers()
