"""Exact finite replay. Fixed four-bit example with Q=C_4, R=2 C_4.
Outside and remaining coordinates include all pairs. No solver or dependencies.
"""
from itertools import combinations, product

M, C, E = 7, 6, 2
B = [(i, j, i*j) for i, j in product(range(2), repeat=2)]
tag = (2, 1, 0)
U = [(a, b, a*b, i*a, i*b, j*a, j*b) for i, j, _ in B
     for a, b in product(range(2), repeat=2)]
zero = (0,)*7


def dot(x, y):
    return sum(i*j for i, j in zip(x, y, strict=True))


def add(*xs):
    return tuple(map(sum, zip(*xs, strict=True)))


def outside(indices):
    return add(*(B[i] for i in indices))


def radius(plus, minus):
    return M*(2*C + sum(plus) - sum(minus))


def simplex_twice(i, j, size=4):
    # Two vertices get equal weight. Return twice the actual column.
    return tuple(int(k == i) + int(k == j) for k in range(size))


def axes(n):
    return [tuple(sign * (i == j) for i in range(n)) for j in range(n)
            for sign in (-1, 1)]


# Every nonempty tied subset occurs because C_2 is a simplex.
def primary(indices):
    a, b, c, d = (int(i in indices) for i in range(4))
    return c-a, b-a, d-c-b+a


sets = [t for n in range(1, 5) for t in combinations(range(4), n)]
resets = [primary(t) for t in sets] + axes(3) + [(2, 1, -8), (1, 2, -8),
                                                 (100000, -12, -300000)]
other = [zero] + axes(7) + [(1, -2, 3, -4, 0, 8, 9), (1,)*7, (-1,)*7]
prices = [(w, other[i % len(other)]) for i, w in enumerate(resets)]
prices += [((0, 0, 0), z) for z in other] + [(w, zero) for w in resets]
prices += [(w, (0, 0, 0, -1, 1, 1, 0)) for w in resets]
prices = list(dict.fromkeys(prices))


def controls():
    totals = comparisons = 0
    for t in sets:
        v = [dot(primary(t), x) for x in B]
        assert tuple(i for i in range(4) if v[i] == max(v)) == t
    for w, z in prices:
        tau = M * sum(map(abs, z))
        # Independently evaluate the support by pairs of outside vertices.
        h = {(i, j): 2*dot(w, add(B[i], B[j]))
             + radius((i, i), (j, j))*sum(map(abs, z))
             for i, j in product(range(4), repeat=2)}
        shifted = [[2*(dot(w, x)+sign*tau*dot(tag, x)) for x in B]
                   for sign in (1, -1)]
        assert max(h.values()) == 2*C*tau + sum(map(max, shifted))
        losses = {}
        for t in sets:
            loss = max(h.values()) - max(h[i, j] for i, j in product(t, repeat=2))
            assert loss == sum(max(v) - max(v[i] for i in t) for v in shifted)
            losses[t] = loss
            totals += 1
        for a, b in product(sets, repeat=2):
            if max(a) < min(b):
                assert losses[a] + losses[b] >= 2*tau*(min(b)-max(a))
                comparisons += 1
    print("tied primary loss tests, ordered interval tests", totals, comparisons)


def col(point, original, triple, box, scalar):
    r, plus, minus = triple
    u, bound = box
    assert outside(r+plus+minus) == point[0]
    vector = original + (simplex_twice(*r) if scalar else (0,)*4)
    vector += simplex_twice(*plus) + simplex_twice(*minus)
    vector += tuple(2*(bound-sign*v) for sign in (1, -1) for v in u)
    vector += (2*scalar,)
    assert len(vector) == 43 and min(vector) >= 0
    return vector


def columns():
    corners = [zero, (1,)*7, (-1,)*7, (1,-1,1,1,-1,1,-1)]
    result, kinds, triple_by_total = {}, {}, {}
    count = separated = 0
    for x, y, i, j in product(range(4), repeat=4):
        # y, i, j can jointly win, including nontrivial outside ties.
        indices = (x, y, i, i, j, j)
        total = outside(indices)
        low, high = min(y, i, j), max(y, i, j)
        sep = x < low or x > high
        order = tuple(sorted(indices))
        # Outside barycentric masses are unique. To maximize the radius
        # assign the two greatest codes to plus, the least two to minus.
        triple = order[2:4], order[4:], order[:2]
        assert triple_by_total.setdefault(total, triple) == triple
        base = radius((i, i), (j, j))
        best = radius(triple[1], triple[2])
        assert best >= base + M*sep
        for a, b, corner in product(range(4), range(4), corners):
            p, v = 4*x+a, 4*y+b
            u = tuple(base*z for z in corner)
            rest = add(U[p], U[v], u)
            point = total, rest
            fits = max(map(abs, rest)) <= best-E
            assert not sep or fits
            if fits:
                candidate = col(point, (0,)*16, triple, (rest, best-E), 1)
                assert result.setdefault(point, candidate) == candidate
            elif point not in result:
                result[point] = col(point, simplex_twice(p, v, 16),
                                    ((x, y), (i, i), (j, j)), (u, base), 0)
            kinds.setdefault(point, set()).add(sep)
            count += 1
            separated += int(sep)
    mixed = sum(len(t) == 2 for t in kinds.values())
    ordinary = sum(v[-1] == 0 for v in result.values())
    assert mixed and ordinary and ordinary < len(result)
    print("witnesses, separated, sums, mixed, ordinary", count, separated,
          len(result), mixed, ordinary)
    return result


def row(w, z):
    norm = sum(map(abs, z))
    tau = M*norm
    r = [2*(dot(w, B[k//4])+dot(z, x)) for k, x in enumerate(U)]
    h = max(r)
    ys = [[2*(dot(w, x)+sign*tau*dot(tag, x)) for x in B] for sign in (0, 1, -1)]
    f = tuple(max(v)-x for v in (r, *ys) for x in v)
    f += tuple(max(0, sign*x) for sign in (1, -1) for x in z)
    f += (h-max(ys[0])+E*norm,)
    assert min(f) >= 0
    return f, h + max(ys[1]) + max(ys[2]) + 2*C*tau


def check():
    controls()
    cols = columns()
    readings = changes = 0
    for w, z in prices:
        f, h = row(w, z)
        previous = {}
        for (total, rest), v in cols.items():
            assert dot(f, v) == 2*(h-dot(w, total)-dot(z, rest))
            readings += 1
            if v[-1]:
                assert not any(v[:16])
                if total in previous:
                    u, old = previous[total]
                    assert old[:28] == v[:28]
                    delta = tuple(abs(a-b) for a, b in zip(u, rest))
                    assert sum(a*abs(b-c) for a,b,c in zip(f[28:42], v[28:42], old[28:42])) == (
                        2*dot(tuple(map(abs, z)), delta))
                    changes += 1
                previous[total] = rest, v
    print("rows, slack entries, fixed outside changes", len(prices), readings, changes)


if __name__ == "__main__":
    check()
