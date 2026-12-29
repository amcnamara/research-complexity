"""Finite checks for the price comparison. Positions are one-based, 0 is padding."""

from itertools import product

BITS = "01"


def rename(m, i, slot):
    # Map i to slot 1 or 2, fixing position 1 as well in the second case.
    assert 1 <= slot <= i <= m
    d = (m+1).bit_length()-1
    end = (1 << d)-1
    pi = list(range(m+1))
    if end < slot:
        assert m == 2 and slot == i == 2
        return tuple(pi)
    if i > end:
        width = end - slot + 1
        group = (i - end - 1) // width
        assert group < 2
        for j in range(width):
            high = end + 1 + group*width + j
            if high <= m:
                low = slot + j
                pi[low], pi[high] = high, low
    x = pi[i]
    pivot = 1 << (x.bit_length()-1)

    def swap(y):
        return y ^ (pivot | slot) if bool(y & pivot) != bool(y & slot) else y

    mask = swap(x) ^ slot

    def act(y):
        if y > end:
            return y
        z = swap(y)
        return z ^ mask if z & slot else z

    return tuple(act(y) for y in pi)


def names():
    cases = 0
    for m in list(range(1, 131)) + [253, 254, 255, 256, 257]:
        for slot in (1, 2):
            for i in range(slot, m+1):
                pi = rename(m, i, slot)
                assert pi[i] == slot and pi[:slot] == tuple(range(slot))
                assert sorted(pi) == list(range(m+1))
                cases += 1
    print("name permutations", cases)


def relabel(v, pi):
    a = ["?"] * len(v)
    for i, b in enumerate(v, 1):
        a[pi[i]-1] = b
    return "".join(a)


def printed(s):
    # Test tables in a full fixed-width layout on three-bit graphs.
    m = len(next(iter(s)))
    names = tuple(range(1, m+1))
    return tuple((names, "".join(s[v][j] for v in sorted(s))) for j in range(m))


def move(rows, pi):
    temp = {}
    for i, (ns, table) in enumerate(rows, 1):
        temp[pi[i]] = (tuple(pi[j] for j in ns), table)
    return tuple(temp[j] for j in sorted(temp))


def evaluate(rows, v):
    return "".join(t[int("".join(v[i-1] for i in ns), 2)] for ns, t in rows)


def check_graph(extra):
    v = [f"{i:03b}" for i in range(8)]
    s, p = {x: x for x in v}, {x: x for x in v}
    for a, b in [(0, 4)] + extra:
        s[v[a]], p[v[b]] = v[b], v[a]
    for i in range(1, 4):
        for slot in range(1, min(i, 2)+1):
            pi = rename(3, i, slot)
            for f in [s, p]:
                rows = move(printed(f), pi)
                for x in v:
                    assert evaluate(rows, relabel(x, pi)) == relabel(f[x], pi)
    return {x for x in v[1:] if (p[s[x]] == x) != (s[p[x]] == x)}


def examples():
    assert check_graph([(4, 1), (1, 2), (2, 5), (3, 6), (6, 3)]) == {"101"}
    assert check_graph([(4, 1), (1, 2), (3, 6), (6, 3)]) == {"010"}
    assert check_graph([(2, 3)]) == {"100", "010", "011"}
    reds = check_graph([(5, 6)])
    assert reds == {"100", "101", "110"}
    merged = "1" + "".join(str(int(any(y[j] == "1" for y in reds))) for j in [1, 2])
    assert merged == "111" and merged not in reds
    print("permuted graph fixtures 4, spurious combined word", merged)


def all_two_bit():
    # All raw proposals, including nonreciprocal ones, full truth tables.
    maps = list(product(range(4), repeat=4))
    source = unique = red = loop_fills = 0
    for s in maps:
        for p in maps:
            if p[0] or not s[0] or p[s[0]]:
                continue
            source += 1
            outgoing = {v for v in range(4) if p[s[v]] == v}
            incoming = {v for v in range(4) if s[p[v]] == v}
            ends = (outgoing ^ incoming) - {0}
            if len(ends) != 1:
                continue
            unique += 1
            t, = ends
            assert t in incoming and t not in outgoing
            red += t >= 2
            for bit in BITS:
                if t >= 2 and int(bit) != t % 2:
                    continue
                assert ((2 + int(bit)) in ends) == (t >= 2)
            f = [s[u] if u in outgoing else 0 if u in incoming else u for u in range(4)]
            g = [p[u] if u in incoming else u for u in range(4)]
            loop_fills += len(set(range(4)) - (outgoing | incoming))
            assert f[t] == g[0] == 0
            assert all(f[u] and g[f[u]] == u for u in range(4) if u != t)
            assert all(g[v] != t and f[g[v]] == v for v in range(1, 4))
    print("source-valid, unique, red among unique, filled isolates",
          source, unique, red, loop_fills)


if __name__ == "__main__":
    assert __debug__
    names()
    examples()
    all_two_bit()
