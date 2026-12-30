"""Triangular rank witnesses at the common forward merge cut. No dependencies."""
from split import Graph, add, sub, lin, rank
from panels import prices, values


def merged(t):
    # One full group, all t markers. Physical indices start at zero.
    p = t-1
    g = Graph(2*t+2)
    mu = g.x[p+t]
    keys = g.x[p:p+t]+[lin((-i, mu)) for i in range(t)]

    def exchange(i, j):
        a, b = keys[i], keys[j]
        h = g.hinge(sub(a, b))
        keys[i], keys[j] = sub(a, h), add(b, h)
        return len(g.rows)-1, i, j, h

    # For finite tests only. AKS for the item sort in the asymptotic example.
    for e in range(1, t):
        for i in reversed(range(e)):
            exchange(i, i+1)
    order = [exchange(2*t-1-i, t+i) for i in range(t//2)]
    merge, selected = [], []
    s = t
    while s:
        for a in range(t//s):
            for b in range(s):
                i, j = a*s+b, t-s-a*s+b
                u = 2*s*a+b
                if s >= 2 and 2 <= j <= t-2:
                    selected.append((len(merge), i, j))
                merge.append(exchange(u, u+s))
        s //= 2
    cut = len(g.rows)
    tags = [sub(add(*keys[i+1:]), lin((2*t-1-i, keys[i]))) for i in range(2*t)]
    reverse = {}
    for f, i, j, h in reversed(order+merge):
        a, b = tags[i], tags[j]
        r = g.hinge(sub(sub(a, b), lin((2*t, h))))
        reverse[f] = len(g.rows)-1
        tags[i], tags[j] = add(b, r), sub(a, r)
    plus = g.hinge(mu)
    minus = sub(plus, mu)
    amounts = [sub(y, lin((i*(i+1)//2, plus), ((p-i)*(p-i+1)//2, minus)))
               for i, y in enumerate(tags[t:])]
    base = amounts[0]
    for i in range(1, t):
        base = g.larger(add(*g.x[:i], amounts[i]), base)
    edge = g.larger(g.x[-2], g.x[-1])
    g.finish(add(base, g.hinge(sub(edge, base))))
    return g, cut, [f for f, *_ in merge], reverse, selected


def difference(vec, steps):
    return [sum(c*v for c, v in zip(steps, z)) for z in zip(*vec)]


def check(t):
    p = t-1
    g, cut, merge, rev, selected = merged(t)
    # Both signs, arbitrary order and equalities.
    for mu in (-5, 0, 7):
        for offset in range(17):
            raw = [((i+offset)**2 % 13)-6 for i in range(g.d)]
            raw[p+t] = mu
            v = values(raw[p:p+t], mu, p)
            assert g.forward(raw)["answer"] == max(*raw[-2:],
                *(sum(raw[:k])+y for k, y in enumerate(v)))
    left, right, columns = [], [], set()
    for k, i, j in selected:
        # Three genuine arrays. No use of variable prices inside a tag gap.
        samples, gaps = [], []
        for u in (-1, 1, 3):
            x = [1-2*p]*i + [-2*j+u] + [-1]*(t-1-i)
            row = g.forward(prices(x, 2, [0]*t, 0))
            assert row["answer"] == 0
            samples.append(row["h"][:cut])
            gaps.append(row["s"][:cut])
        bend = difference(samples, (1, -2, 1))
        assert all(bend[f] == 0 for f in merge[:k])
        assert bend[merge[k]] == 1
        gap_bend = difference(gaps, (1, -2, 1))
        left.append((bend, gap_bend))

        # Cross the marker with a strict maximum at its own length.
        pairs = []
        for delta in (-1, 1):
            mu = 4*t
            x = [-p*mu+r+1 for r in range(i)] + [-j*mu+delta] + list(range(i+1-t, 0))
            assert len(x) == t and x == sorted(set(x))
            best = [0]+[2*t if r == j else -r for r in range(1, t)]
            w = prices(x, mu, best, 3*t)
            row = g.forward(w)
            assert row["s"].count(0) == 1 and row["answer"] == 3*t
            col = g.column(row)
            columns.add(col[0])
            assert col[1][rev[merge[k]]] >= 1
            if k == selected[0][0]:
                assert g.payments(row, col)[-1] == 0
            pairs.append(col)
        change = difference([b for v, a, b in pairs], (1, -1))
        assert all(change[rev[f]] == 0 for f in merge[:k])
        assert abs(change[rev[merge[k]]]) >= 1
        # Mixed difference of actual prefix payments. All pre-cut raw
        # arguments are affine in the three tested item prices. Hence the
        # bypass disappears. The remaining factor is the changing external
        # first load on h, less its internal couplings.
        load = difference([a for v, a, b in pairs], (1, -1))
        exterior = [0]*cut
        for l in range(cut, g.n):
            for f, coeff in g.c[l].items():
                if f < cut:
                    exterior[f] += coeff*change[l]
        right.append((load[:cut], change[:cut], [exterior[f] for f in merge]))
    assert len(selected) == (t-3)*(t.bit_length()-1)
    # Non-merge h are affine on each row triple.
    assert all(not any(v[:merge[0]]) for v, _ in left)
    vals = [[v[f] for f in merge] for v, _ in left]
    assert rank(vals) == len(selected)
    # Independently contract the two local slot losses, without the cut formula.
    matrix = []
    for (bend, gap), v in zip(left, vals):
        support = [f for f in range(cut) if bend[f] or gap[f]]
        line = []
        for a, b, exterior in right:
            total = sum((bend[f]-gap[f])*b[f]+bend[f]*(a[f]-b[f]) for f in support)
            assert total == sum(x*y for x, y in zip(v, exterior))
            line.append(total)
        matrix.append(line)
    observed = rank(matrix)
    assert observed >= 2*len(selected)-len(merge)-2*t
    print("width", t, "gates", g.n, "merge", len(merge), "pivots", len(selected),
          "visible used", len(columns), "mixed payment rank", observed)


if __name__ == "__main__":
    for size in (4, 8, 16, 32):
        check(size)
