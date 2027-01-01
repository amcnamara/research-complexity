"""Checks for the variable-pair family of pairs.md."""
from itertools import combinations, product


def h(u, b, x):
    return u*b+(1-u)*x-b*x


def active(edge, signs, col):
    i, eps, pair = col
    j, l = edge
    a, b = pair
    return h(signs[i], int((j == a) == eps), int((l != b) == eps))


def rectangles():
    t, m = 2, 2
    edges = list(product(range(m), repeat=2))
    rows = list(product(edges, product((0, 1), repeat=t)))
    columns = list(product(range(t), (0, 1), edges))
    assert all(active(e, u, (i, u[i], e)) for e, u in rows for i in range(t))
    # For a given column subset it suffices to keep every row
    # positive on all those columns.
    supports = [sum(active(e, u, c) << j for j, (e, u) in enumerate(rows))
                for c in columns]
    hits = [sum(int(c == (c[0], u[c[0]], e)) << j
                for j, (e, u) in enumerate(rows)) for c in columns]
    best = 0
    for mask in range(1, 1 << len(columns)):
        chosen = [i for i in range(len(columns)) if mask >> i & 1]
        common = (1 << len(rows))-1
        for i in chosen:
            common &= supports[i]
        used = len({columns[i][0] for i in chosen})
        n = sum((hits[i] & common).bit_count() for i in chosen)
        assert n <= 2*used*(1 << (t-used)) <= (1 << t)
        best = max(best, n)
    return mask, best


def compensation():
    m = 3
    edges = list(product(range(m), repeat=2))
    count = tied = other = 0
    # Four-bit address cuts distinguish any two edges. A final
    # full set always remains unused for two-edge support.
    pools = [[e for z, e in enumerate(edges) if (z >> bit) & 1 == side]
             for bit in range(4) for side in (0, 1)] + [edges]
    for support in combinations(edges, 2):
        chosen = {next(i for i, pool in enumerate(pools)
                       if set(pool).intersection(support) == {e}): e for e in support}
        assert len(chosen) == 2
        for b in product((0, 1), repeat=m):
            for x in product((0, 1), repeat=m):
                for wl, wr in ((1, 1), (2, 3)):
                    weights = dict(zip(support, (wl, wr), strict=True))
                    for i, pool in enumerate(pools):
                        peak = max(weights.get(e, 0) for e in pool)
                        for q in pool:
                            loss = 3*(peak-weights.get(q, 0))
                            if not loss:
                                tied += sum(weights.get(e, 0) == peak for e in pool) > 1
                            else:
                                other += 1
                            if i not in chosen:
                                assert loss >= 0
                                continue
                            e = chosen[i]
                            j, l = e
                            a, c = q
                            for u in (0, 1):
                                terms = (h(u, b[a], x[c]), int(j != a)+u*(b[j]-b[a]),
                                         int(l != c)+(1-u)*(x[l]-x[c]),
                                         int(e != q)+b[a]*x[c]-b[j]*x[l],
                                         2*int(e != q)-int(j != a)-int(l != c))
                                assert min(terms) >= 0
                                assert weights[e]*sum(terms) == weights[e]*h(u, b[j], x[l])+loss
                                count += 1
    return count, tied, other


if __name__ == "__main__":
    print("rectangle choices, max tests per rectangle", *rectangles())
    print("payments, tied coordinates, losing coordinates", *compensation())
