"""Replay the literal source in finite permutation groups, including adverse controls."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
import json

from plat import source, trace_weights


@cache
def mul(g, h):
    return tuple(g[i] for i in h)


@cache
def inv(g):
    return tuple(g.index(i) for i in range(len(g)))


def one(g):
    return tuple(range(len(g)))


def fold(start, elements):
    for g in elements:
        start = mul(start, g)
    return start


def power(g, k):
    return fold(one(g), [g if k >= 0 else inv(g)] * abs(k))


def evaluate(images, word):
    return fold(one(images[0]), (images[t - 1] if t > 0 else inv(images[-t - 1])
                                 for t in word))


def apply_words(images, words):
    return [evaluate(images, word) for word in words]


def relabel(g, images):
    return [mul(mul(g, x), inv(g)) for x in images]


def trace(g):
    return sum(i == x for i, x in enumerate(g))


def mates(size, caps):
    out = [None] * size
    for a, b in caps:
        out[a - 1], out[b - 1] = b - 1, a - 1
    assert None not in out
    return out


def tour(data, top):
    """Read every crossing and walk the closed diagram. Reject unmatched caps.

    Track physical strands through swaps. Store underpasses from top to bottom
    even on an upward arc. This does not use any ordinary-braid or seam shortcut.
    """
    size = data["strands"]
    up = mates(size, data["top_caps"])
    down = mates(size, data["bottom_caps"])
    signs = data["top_directions"]
    at = list(range(size))
    colors = [None] * size
    for i, g in enumerate(top):
        colors[2*i], colors[up[2*i]] = g, inv(g)
    factors = [[] for _ in at]
    writhe = 0
    for letter in data["crossings"]:
        j = abs(letter) - 1
        u, v = (j, j + 1) if letter > 0 else (j + 1, j)
        writhe += (1 if letter > 0 else -1) * signs[at[u]] * signs[at[v]]
        over = colors[v] if letter > 0 else inv(colors[v])
        factors[at[u]].append(over)
        colors[u] = mul(mul(inv(over), colors[u]), over)
        colors[u], colors[v] = colors[v], colors[u]
        at[u], at[v] = at[v], at[u]
    assert writhe == 10 * (data["n"] + 1)
    assert [signs[t] for t in at] == data["bottom_directions"]
    if any(colors[down[j]] != inv(colors[j]) for j in range(size)):
        return None
    exit_at = [None] * size
    for j, t in enumerate(at):
        exit_at[t] = j
    start = cursor = data["start_down"] - 1
    ident = one(top[0])
    raw = bad_order = ident
    seen = set()
    while cursor not in seen:
        back = at[down[exit_at[cursor]]]
        assert signs[cursor] == 1 and signs[back] == -1 and back not in seen
        seen.update([cursor, back])
        raw = fold(raw, factors[cursor])
        reverse = [inv(g) for g in reversed(factors[back])]
        assert fold(ident, reverse) == ident
        raw = fold(raw, reverse)
        # Wrong on purpose: invert each return letter but retain downward order.
        bad_order = fold(fold(bad_order, factors[cursor]), reversed(reverse))
        cursor = up[back]
    assert cursor == start and len(seen) == size
    return mul(raw, power(top[0], -writhe)), raw != bad_order


def check_action(data, cap):
    """Check substitutions, paths, oriented longitude, filling and every probe."""
    m = cap[0]
    top = apply_words(cap, data["summands_to_top"])
    assert apply_words(top, data["top_to_summands"]) == cap
    assert top[0] == m
    local = []
    for i, path in enumerate(data["paths"]):
        a, b = cap[2*i+1:2*i+3]
        assert power(a, 3) == power(b, 5) and mul(inv(a), power(b, 2)) == m
        local.append(mul(power(a, 3), power(m, -15)))
        port = path["front_port"]
        assert port == 4*i + 1
        assert relabel(evaluate(top, path["loops"]), [top[port // 2]]) == [m]
    assert apply_words(top, data["local_longitudes"]) == local
    lon, wrong_order = tour(data, top)
    assert lon == fold(one(m), local) == evaluate(top, data["longitude"])
    slope = mul(m, power(lon, 15))
    assert slope == evaluate(top, data["relator"])
    expected = local[:-1] + [mul(x, inv(y)) for x, y in combinations(local[:-1], 2)]
    probes = apply_words(top, [p["word"] for p in data["probes"]])
    assert probes == expected
    return top, slope == one(m), probes, wrong_order


def diagram(n):
    data = json.loads(json.dumps(source(n)))
    k = n + 1
    assert data["strands"] == 4*k + 2
    assert len(data["crossings"]) == len(data["longitude"]) == 30*k
    assert len(data["relator"]) == 1 + 450*k
    assert sum(len(p["word"]) for p in data["probes"]) == 3*n*n*(n + 9)
    indices = list(range(1, n+1))
    assert [p["indices"] for p in data["probes"]] == (
        [[i] for i in indices] + [list(ij) for ij in combinations(indices, 2)])
    return data


def run():
    if not __debug__:
        raise SystemExit("Use Python without -O")
    s5 = list(permutations(range(5)))
    unit = s5[0]
    doubles = [g for g in s5 if mul(g, g) == unit and trace(g) == 1]
    m = (1, 0, 3, 2, 4)
    two, three = diagram(1), diagram(2)
    diagram(8)

    # All exterior S5 pairs for the first factor. Include non-involutory
    # meridians, with the second factor cyclic on the same meridian.
    exterior = reverse_failures = 0
    choices = []
    for a, b in product(s5, repeat=2):
        if power(a, 3) != power(b, 5):
            continue
        mu = mul(inv(a), power(b, 2))
        extra = [power(mu, 5), power(mu, 3)]
        _, _, _, wrong = check_action(two, [mu, a, b] + extra)
        exterior += 1
        reverse_failures += wrong
        if mu == m:
            choices.append((a, b))
    assert exterior == 600 and reverse_failures > 0
    cyclic = (m, m)
    active = [p for p in choices if p != cyclic]
    assert cyclic in choices and len(active) == 8

    # Opposite direction, starting with the printed plat. Try every top
    # involution tuple at one fixed first double transposition, even bad caps.
    closed = set()
    for tail in product(doubles, repeat=4):
        top = [m, *tail]
        result = tour(two, top)
        if result is None:
            continue
        cap = apply_words(top, two["top_to_summands"])
        assert apply_words(cap, two["summands_to_top"]) == top
        assert (cap[1], cap[2]) in choices and (cap[3], cap[4]) in choices
        closed.add(tuple(cap))
    assert len(closed) == 81

    # Independent changes of the other factors by centralizer elements
    # should give actual different tuples, surviving global relabeling.
    first = active[0]
    cent = [u for u in s5 if mul(m, u) == mul(u, m)]
    assert len(cent) == 8
    assert {tuple(relabel(u, first)) for u in cent} == set(active)
    assert [u for u in cent if tuple(relabel(u, first)) == first] == [unit]

    counts = Counter()
    spoiled = 0
    for a, b, c in product(choices, repeat=3):
        top, filled, probes, _ = check_action(three, [m, *a, *b, *c])
        bits = tuple(int(t != cyclic) for t in (a, b, c))
        assert filled == (sum(bits) % 2 == 1)
        if not filled:
            continue
        x, y = bits[:2]
        counts[x, y] += 1
        assert probes == [power(m, x), power(m, y), power(m, x ^ y)]
        if x == y == 1:
            # Removing the path of factor two uses its local meridian.
            unbased = mul(probes[0], inv(top[2]))
            spoiled += trace(unbased) != trace(probes[2])
        traces = list(map(trace, probes))
        for u, v, w in [(0, 0, 0), (1, -1, 1), (1, 1, -2), (2**120, -7, -2**124)]:
            offset, coeff = trace_weights([u, v], [w])
            assert offset + sum(c*t for c, t in zip(coeff, traces, strict=True)) == (
                8 * (u*x + v*y + w*x*y))
    assert counts == {(0, 0): 8, (0, 1): 8, (1, 0): 8, (1, 1): 512}
    assert spoiled > 0
    pad = [m, *cyclic, *cyclic, *first]
    top, filled, probes, _ = check_action(three, pad)
    assert filled and probes == [unit] * 3
    for u in s5:
        assert check_action(three, relabel(u, pad))[0] == relabel(u, top)

    # On ten letters attach the sign of the meridional exponent on a
    # second coordinate. A centralizer exchange makes longitude order visible.
    def flip(g):
        return tuple(2*g[t//2] + 1 - t%2 for t in range(10))

    swap = (8, 1, 2, 9, 4, 5, 6, 7, 0, 3)
    mm = flip(m)
    p = [flip(g) for g in first]
    q = relabel(swap, p)
    assert mul(swap, mm) == mul(mm, swap)
    _, _, probes, _ = check_action(three, [mm, *p, *q, mm, mm])
    l1, l2 = probes[:2]
    assert mul(l1, l2) != mul(l2, l1)

    print(f"{exterior} exterior pairs, {reverse_failures} wrong-order failures")
    print(f"{len(doubles)**4} top tails, {len(closed)} full closures")
    print(f"Fixed-meridian filled counts {dict(sorted(counts.items()))}")
    print(f"{spoiled} failed unbased pairs, all relabelings of padding-only passed")
    print("Noncommuting ten-letter control passed")


if __name__ == "__main__":
    run()
