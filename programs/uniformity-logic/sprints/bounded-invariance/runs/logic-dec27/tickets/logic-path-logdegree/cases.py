"""Check every start on a qualifying graph and challenge individual guards."""
from witness import Gate, build, moving, relabel, stationary


def flip(g, i, j):
    assert i != j and (i in g[j]) == (j in g[i])
    g[i].symmetric_difference_update({j})
    g[j].symmetric_difference_update({i})


def evaluate(p, m, case, size=None, full=False, choice=None):
    a = p.layout
    g, key, roles = build(a, m, choice)
    if case == "tip":
        z = len(g)
        g.append(set())
        flip(g, z, key["arm", 4, a.longest-1])
    if case == "duplicate":
        z = len(g)
        g.append(set())
        for i in g[key[(0,)*a.h]]:
            flip(g, i, z)
    if case == "row":
        flip(g, key["I", 1], key["C", 1])
    if case == "signal":
        wire, = g[key["I", 0]].intersection(roles[a.wires[0]])
        flip(g, key["I", 1], wire)
    if case == "merge":
        flip(g, key[1, 0], key[(1,)])
        flip(g, key[0, 0], key[(1,)])
    if case == "carry":
        assert a.a == 2
        # Transpose targets of (m-1)->m and m->(m+1) on the second
        # row. Both target tiles are interior blank, degrees unchanged.
        for x in (m-1, m):
            for y in (0, 1):
                flip(g, key["x", x, 1, 1], key[y, 1, 1, 0])
    if size is None:
        size = len(g)+1
    deg = max(map(len, g))
    assert deg == m+3+(case == "duplicate")
    edges, labels = relabel(g, size, 31+size)
    starts = [key["I", i] for i in range(m)]
    fixed = [key["fixed"], key["arm", 0, a.p-1], key["arm", 0, a.p+1]]
    candidates = set(starts+fixed)
    samples = set(range(size)) if full else candidates | {
        len(g), key["center"], key["arm", 4, a.longest], key[()], key[(0,)*a.h]}
    yes, info = set(), {}
    for i in sorted(samples):
        v = labels[i]
        vals = p.m.read(edges, v)
        if vals[p.root]:
            assert vals[p.root] == 1 << v
            yes.add(i)
        if vals[p.frame]:
            assert vals[p.center] == 1 << labels[key["center"]]
            assert vals[p.I] == sum(1 << labels[u] for u in starts)
            assert vals[p.bonus] == sum(1 << labels[u] for u in fixed)
            if case != "duplicate":
                for r in a.roles:
                    assert vals[p.role[r]] == sum(1 << labels[u] for u in roles[r])
        if i in starts:
            info[starts.index(i)] = tuple(bool(vals[x]) for x in
                                         (p.frame, p.shape, p.letter, p.tiles))
        del vals
    assert yes <= candidates
    if case == "tip":
        assert not yes
    elif case == "duplicate":
        assert yes == candidates and deg > m+3
    elif case in ("row", "signal", "merge", "carry"):
        assert set(fixed) <= yes < candidates
        assert all(info[i][0] for i in info)
        if case in ("signal", "merge"):
            assert not info[0][2] and not info[1][2]
        if case == "carry":
            assert all(f and shape and tile for f, shape, _, tile in info.values())
            assert not info[m-1][2]
    elif case == "reject":
        assert yes == set(fixed)
        assert all(f and shape and letter and not tile for f, shape, letter, tile in info.values())
    else:
        assert yes == candidates
    print(case, "power, m, live, size, degree, sampled, votes, k",
          a.a, m, len(g), size, deg, len(samples), len(yes), size.bit_length(), flush=True)
    return deg <= size.bit_length() <= min(len(yes), size-len(yes))


if __name__ == "__main__":
    p = Gate(stationary(), 1)
    assert evaluate(p, 8, "every", 1024, True)
    for n in (1023, 1025, 2047, 2048):
        assert evaluate(p, 8, "round", n) == (1024 <= n < 2048)
    for test in ("tip", "duplicate", "row", "signal", "merge"):
        assert not evaluate(p, 8, test, 1024)
    # Small unpadded controls below are for sentence truth only.
    q = Gate(stationary(), 2)
    evaluate(q, 4, "double")
    evaluate(q, 4, "carry")
    r = Gate(moving(), 1)
    evaluate(r, 5, "return")
    evaluate(r, 5, "reject", choice={0: 1})
