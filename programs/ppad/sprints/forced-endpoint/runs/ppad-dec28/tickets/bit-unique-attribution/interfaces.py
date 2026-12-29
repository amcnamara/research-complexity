"""Finite examples distinguishing the source list and the two uniqueness domains."""

from itertools import product


def rows(width, edges):
    """Write reciprocal arrows with self defaults. Check the strict source."""
    size = 1 << width
    succ = list(range(size))
    pred = list(range(size))
    for i, j in edges:
        assert i != j and succ[i] == i and pred[j] == j
        succ[i], pred[j] = j, i
    assert pred[0] == pred[succ[0]] == 0 and succ[0] != 0
    return list(zip(succ, pred))


def solutions(table):
    """Read the literal disjunction, counting each name once."""
    return {i for i, (s, p) in enumerate(table)
            if table[s][1] != i or (i != 0 and table[p][0] != i)}


def sources(table):
    return {i for i, (s, p) in enumerate(table)
            if table[s][1] == i and table[p][0] != i}


def source(x):
    width = max(4, (4 * len(x) + 1).bit_length())
    t = 1 << (width - 1)
    arrows = [(0, t)] + [(t + 2*i + 1, t + 2*i + 2)
                         for i, on in enumerate(x) if on]
    return t, rows(width, arrows)


def target(x, extra):
    width = (2 * (5 + 2 * extra) - 1).bit_length()
    z = 1 << (width - 1)
    a, b, ra, rb = range(z + 1, z + 5)
    if x[0]:
        arrows = [(0, ra), (ra, a)]
    elif x[1]:
        arrows = [(0, rb), (rb, b)]
    else:
        arrows = [(0, z)]
    if x[0] and x[1]:
        arrows += [(rb, b)]
        arrows += [(z + 5 + 2*i, z + 6 + 2*i) for i in range(extra)]
    return z, a, b, ra, rb, rows(width, arrows)


def check(m, extra):
    cube = list(product((0, 1), repeat=m))
    units = [tuple(int(i == j) for j in range(m)) for i in range(m)]
    t, base = source(cube[0])
    assert solutions(base) == {t} and sources(base) == {0}
    for i, x in enumerate(units):
        _, table = source(x)
        u = t + 2*i + 1
        assert sources(table) == {0, u}
        assert solutions(table) == {u, u+1, t}
        assert {j for j in range(len(base)) if table[j] != base[j]} == {u, u+1}

    for x in cube:
        _, graph = source(x)
        assert len(solutions(graph)) == 1 + 2*sum(x)
        assert len(sources(graph)) == 1 + sum(x)
        assert all(j >= t for j in solutions(graph))
        z, a, b, ra, rb, out = target(x, extra)
        for i, name, prev in [(0, a, ra), (1, b, rb)]:
            # Both compositions at name depend only on its switch.
            assert out[name] == (name, prev if x[i] else name)
            assert out[prev][0] == (name if x[i] else prev)
            assert (name in solutions(out)) == bool(x[i])
        if x[0] and x[1]:
            assert len(solutions(out)) == 3 + 2*extra
        else:
            assert solutions(out) == {a if x[0] else b if x[1] else z}
        assert all(j >= z for j in solutions(out))

    truth = units[2]
    known = {}
    repaired = list(truth)
    names = set()
    for i, name in enumerate((a, b)):
        ref = units[i]
        assert all(ref[j] == bit for j, bit in known.items())
        assert name in solutions(target(ref, extra)[-1])
        assert i not in known and truth[i] != ref[i]
        known[i] = truth[i]
        repaired[i] = ref[i]
        names.add(name)
    hybrid = solutions(target(repaired, extra)[-1])
    assert sum(repaired) == 3 and len(solutions(source(repaired)[1])) == 7
    assert names <= hybrid and len(hybrid) == 3 + 2*extra
    print(f"switches={m} padding={extra} settings={len(cube)} "
          f"paid names={len(names)} hybrid names={len(hybrid)}")


if __name__ == "__main__":
    assert __debug__, "Assertions must be enabled"
    assert solutions([(1, 0), (1, 1)]) == {0}
    for m, extra in product((3, 5), (0, 4)):
        check(m, extra)
