"""Boundary tags, every visible column for a small chain and fixed slot loads."""
from itertools import product, permutations
from split import Graph, add, sub, lin, rank


def thresholds(g, x, mu, p):
    keys = list(x)+[lin((-t, mu)) for t in range(p+1)]
    size = len(keys)
    stages = []
    # Insertion layout for small exact tests. The asymptotic proof uses AKS.
    for end in range(1, size):
        for j in reversed(range(end)):
            a, b = keys[j:j+2]
            h = g.hinge(sub(a, b))
            keys[j:j+2] = sub(a, h), add(b, h)
            stages.append((j, h))
    tags = [sub(add(*keys[i+1:]), lin((size-1-i, keys[i]))) for i in range(size)]
    for j, h in reversed(stages):
        a, b = tags[j:j+2]
        dif = sub(a, b)
        v = sub(dif, g.hinge(sub(dif, lin((size, h)))))
        tags[j:j+2] = sub(a, v), add(b, v)
    plus = g.hinge(mu)
    minus = sub(plus, mu)
    return [sub(y, lin((t*(t+1)//2, plus), ((p-t)*(p-t+1)//2, minus)))
            for t, y in enumerate(tags[len(x):])]


def chain(p, q):
    g = Graph(p+q+3)
    out = thresholds(g, g.x[p:p+q], g.x[p+q], p)
    base = out[0]
    for t in range(1, p+1):
        base = g.larger(add(*g.x[:t], out[t]), base)
    edge = g.larger(g.x[-2], g.x[-1])
    g.finish(add(base, g.hinge(sub(edge, base))))
    return g


def values(x, mu, p):
    return [sum(max(y+mu*t, 0) for y in x) for t in range(p+1)]


def prices(x, mu, best_by_length, edge):
    h = values(x, mu, len(best_by_length)-1)
    diff = [a-b for a, b in zip(best_by_length, h)]
    assert diff[0] == 0
    return [b-a for a, b in zip(diff, diff[1:])]+x+[mu, edge, edge]


def tag_row(g, p, lam, scale, distinct):
    x = [scale*(1-2*a)+(j+1 if distinct else 0) for j, a in enumerate(lam)]
    w = prices(x, 2*scale, [0]*(p+1), 0)
    row = g.forward(w)
    assert row["answer"] == 0
    for t in range(p+1):
        for y in product((0, 1), repeat=len(lam)):
            score = sum(w[:t])+sum(b*(a+2*scale*t) for a, b in zip(x, y))
            assert score <= 0
            assert (score == 0) == (y == tuple(int(t >= a) for a in lam))
    return row


def visible(g, p, q):
    """Represent every open sign cell. Anchor prices realize each record high."""
    cols = {}
    for mu in (q+1, -q-1):
        markers = sorted(-i*mu for i in range(p+1))
        for label_pos in permutations(range(p+q+1), q):
            x = [0]*q
            for j, pos in enumerate(sorted(label_pos)):
                gap = pos-j
                origin = markers[gap-1] if gap else markers[0]-(q+1)
                x[label_pos.index(pos)] = origin + 1 + j
            for bits in product((0, 1), repeat=p):
                best = [sum(max(0, a) for a in x)]
                for i, take in enumerate(bits, 1):
                    best.append(max(best)+(i if take else -i))
                w = prices(x, mu, best, max(best)+1)
                row = g.forward(w)
                assert row["answer"] == w[-1]
                # Only endpoint equality remains as a zero comparison.
                assert row["s"].count(0) == 1
                col = g.column(row)
                assert col[0][-2:] == (0, 0)
                cols.setdefault(col[0], col)
    return list(cols.values())


def traces(p, q):
    g = chain(p, q)
    cols = visible(g, p, q)
    for distinct, scale in [(False, 1), (True, 100003)]:
        rows, sets = [], set()
        for lam in product(range(1, p+1), repeat=q):
            row = tag_row(g, p, lam, scale, distinct)
            rows.append(row)
            loss = [row["q"]-sum(x*y for x, y in zip(c[0], row["w"])) for c in cols]
            assert min(loss) == 0
            trace = tuple(i for i, x in enumerate(loss) if x == 0)
            sets.add(trace)
            if distinct:
                origin = cols[trace[0]][0]
                differences = [[x-y for x, y in zip(cols[i][0], origin)] for i in trace[1:]]
                assert rank(differences) == p
                for z in differences:
                    assert all(z[p+j] == z[a-1] for j, a in enumerate(lam))
                assert rank(z[:p] for z in differences) == p
        assert len(sets) == p**q
        ranks, b = g.cut_ranks(rows, cols)
        assert ranks[-1] >= q
        print("p,q,perturbed", p, q, distinct, "gates", g.n, "columns", len(cols),
              "traces", len(sets), "load dim", b, "peak,final", max(ranks), ranks[-1])


def grid(p, q):
    g = chain(p, q)
    count = 0
    for raw in product((-1, 0, 1), repeat=p+q+3):
        x = raw[p:p+q]
        y = max(sum(raw[:t])+z for t, z in enumerate(values(x, raw[p+q], p)))
        assert g.forward(raw)["answer"] == max(y, *raw[-2:])
        count += 1
    print("all signed price tests including ties", count)


if __name__ == "__main__":
    grid(2, 2)
    traces(2, 2)
    traces(3, 3)
