"""Small controls for the wiring in (8) and the order of choices in (9)."""

from collections import Counter
from functools import cache
from itertools import product


def local_count(word):
    """Perfect matchings in one K_{2,2}, left rows in consecutive pairs."""
    return int(word & 9 == 9) + int(word & 6 == 6)


# Two logical K_{2,2}'s on names 0..3, private interiors 4..6, unused 7.
# The three points represent (x, 0) on the side-three torus. Distinct points
# here are adjacent by a shifted horizontal shear or its inverse.
POINT = (0, 1, 0, 1, 2, 2, 2, 2)
N = len(POINT)
ROUTES = ((0, 0), (0, 4, 1), (1, 5, 0), (1, 1),
          (2, 2), (2, 6, 3), (3, 2), (3, 3))
# In this small blueprint use cyclic shifts of the old indices, twice each.
COLORS = 2 * N
FULL = (1 << (2 * COLORS - 1)) - 1


@cache
def ways(path):
    """Count internal completions on the remaining vertices of a split path."""
    if not path:
        return 1
    first = path & -path
    second = first << 1
    return ways(path ^ first ^ second) if path & second else 0


def external():
    for flag, route in enumerate(ROUTES):
        if len(route) > 2:
            assert len(set(POINT[v] for v in route)) == len(route)
        for step, (u, v) in enumerate(zip(route, route[1:])):
            yield u, v, 1 << flag if step == 0 else 0, 0
    for u in range(4, N):
        yield u, u, 0, 0


def polynomial(extra=()):
    """Count all split matchings grouped by their required set of flags."""
    terms = Counter()
    edges = [*external(), *extra]
    assert len({(u, v, copy) for u, v, _, copy in edges}) == len(edges)
    # Left and right split paths each have ports in the even positions.
    paths = [FULL] * (2 * N)

    def visit(i, need):
        if i == len(edges):
            for path in paths:
                if not ways(path):
                    return
            terms[need] += 1
            return
        visit(i + 1, need)
        u, v, bit, copy = edges[i]
        color = (v - u) % N + N * copy
        port = 1 << (2 * color)
        assert paths[u] & paths[N + v] & port
        paths[u] ^= port
        paths[N + v] ^= port
        visit(i + 1, need | bit)
        paths[u] ^= port
        paths[N + v] ^= port

    visit(0, 0)
    return terms


def count(terms, word):
    return sum(k for mask, k in terms.items() if mask & word == mask)


def wiring():
    words = range(1 << 8)
    expected = [local_count(x & 15) * local_count(x >> 4) for x in words]
    terms = polynomial()
    assert [count(terms, x) for x in words] == expected
    # A free twin on logical name 0 bypasses its missing diagonal flag.
    twin = polynomial([(0, 0, 0, 1)])
    # Two unpinned cross edges join the components at the common point.
    cross = polynomial([(0, 2, 0, 0), (2, 0, 0, 0)])
    assert not expected[0x98] and count(twin, 0x98)
    assert not expected[0x88] and count(cross, 0x88)
    print("wiring", len(words), "terms", sorted(terms.items()),
          "false positives from twin and cross",
          *(sum(not expected[x] and bool(count(bad, x)) for x in words)
            for bad in (twin, cross)))


# Uniform draws. Four always reject (one with two live nested NOTs),
# four always accept, four compute the conjunction by a signed circuit.
LAW = ("zero",) * 3 + ("cancel",) + ("one",) * 4 + (0, 1, None, None)
BLOCKS = 12 * 2**2


def target(words):
    return all(local_count(x) for x in words)


def evaluate(kind, words, frozen=None):
    if kind in ("zero", "one"):
        return (), kind == "one"
    accept = target(words)
    if kind == "cancel":
        first = bool(words[0] & 1)
    else:
        first = accept and (kind is None or bool(words[kind] & 1))
    a = not (first if frozen is None else frozen[0])
    b = not (a if frozen is None else frozen[1])
    # a enters the second NOT and a majority with a repeated argument.
    out = a and b if kind == "cancel" else b or (accept and a + a + b >= 2)
    return (first, a), out


def at_block(top, i, z):
    words = top.copy()
    words[i] = z
    drops = guarded = plain = original = 0
    for kind in LAW:
        base, _ = evaluate(kind, top)
        query, real = evaluate(kind, words)
        signals, out = evaluate(kind, words, base)
        assert query <= base
        vote = out and all(x for x, old in zip(signals, base) if old)
        assert vote == (query == base and real)
        original += real
        drops += query < base
        guarded += vote
        plain += out
    assert original == (8 if target(words) else 4)
    return drops, guarded, plain


def votes():
    top = [15] * BLOCKS
    # Check the whole first two cubes with the others fixed to winners.
    for x, y in product(range(16), repeat=2):
        w = [x, y, *top[2:]]
        assert sum(evaluate(k, w)[1] for k in LAW) == (8 if target(w) else 4)
    maxima = []
    for i in range(BLOCKS):
        trials = [at_block(top, i, z) for z in range(16)]
        maximum, choice = max((trials[z][0], z) for z in range(16) if local_count(z))
        maxima.append(maximum)
        if maximum <= 1:
            break
        top[i] = choice
    assert maxima == [2, 1]
    win = min(v for z, (_, v, _) in enumerate(trials) if local_count(z))
    lose = max(v for z, (_, v, _) in enumerate(trials) if not local_count(z))
    leak = max(u for z, (_, _, u) in enumerate(trials) if not local_count(z))
    assert (win, lose, leak) == (7, 4, 7)
    print("out of", len(LAW), "worst winning drops", maxima,
          "min true positives", win, "max false positives", lose, "unguarded", leak)


if __name__ == "__main__":
    wiring()
    votes()
