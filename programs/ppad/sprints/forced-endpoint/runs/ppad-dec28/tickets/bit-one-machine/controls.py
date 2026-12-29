"""Finite checks on fixed synthetic graphs and binary prediction trees."""

from itertools import accumulate, product
from math import comb

# All base proposals are identity except for the indicated directed edges.
# Specify the expected endpoints independently, excluding the known source.
BASES = (
    (((0, 1),), {1}, 0),
    (((0, 4), (5, 6)), {4, 5, 6}, 1),
    (((0, 4), (1, 2)), {1, 2, 4}, None),
)


def bits(n, w):
    return f"{n:0{w}b}"


def anchor_controls(m):
    # Complete check of the two fixed constant-map examples, at every vertex.
    zero = bits(0, m)
    for b, target in enumerate((bits(1, m), bits(1 << (m - 1), m))):
        vertices = [bits(x, m) for x in range(1 << m)]
        s = dict.fromkeys(vertices, target)
        p = dict.fromkeys(vertices, zero)
        assert {(x, s[x]) for x in vertices if p[s[x]] == x} == {(zero, target)}
        assert int(target[0]) == b


def graph_controls(m, edges, ends, colour):
    # m >= 5. Internal slot numbers start at zero. Names on paper start at one.
    y_size = 1 << (m - 5)
    width = m.bit_length()

    def vertex(u, tag=0, y=0, z=0):
        return bits(u, 3) + str(tag) + (bits(y, m - 5) if m > 5 else "") + str(z)

    def tables(reverse, dummy):
        base = list(range(8))
        for u, v in edges:
            if reverse:
                u, v = v, u
            base[u] = v
        rows = []
        for j in range(m):
            if j < 4:
                names = (0, 1, 2, 3)
                values = "".join(
                    (bits(u ^ 4 if tag else base[u], 3) + str(tag))[j]
                    for u in range(8) for tag in range(2)
                )
            elif j < m - 1:
                names = (0, 1, 3, j)
                values = "0001" * 4  # tag AND y_j
            else:
                names = (0 if reverse else dummy, 2, 3, 4)
                values = "0" * 16
            assert len(set(names)) == 4 and max(names) < m
            rows.append((names, values))
        return rows

    def print_rows(rows):
        return "".join("".join(bits(i + 1, width) for i in names) + values
                       for names, values in rows)

    def proposals(rows):
        return {
            x: "".join(tab[int("".join(x[i] for i in names), 2)]
                       for names, tab in rows)
            for x in (bits(i, m) for i in range(1 << m))
        }

    used = {v for e in edges for v in e}
    expected = {(vertex(u), vertex(v)) for u, v in edges}
    expected |= {(vertex(u), vertex(u)) for u in range(8) if u not in used}
    expected |= {(vertex(u, 1, y), vertex(u ^ 4, 1, y))
                 for y in range(y_size) for u in range(8)}
    zero = vertex(0)
    p = proposals(tables(True, 0))
    for dummy in (0, 1):
        succ = tables(False, dummy)
        s = proposals(succ)
        assert s == proposals(tables(False, 1 - dummy))
        assert p[zero] == zero != s[zero] and p[s[zero]] == zero
        assert {(x, y) for x, y in s.items() if p[y] == x} == expected
        ins = {y for _, y in expected}
        outs = {x for x, _ in expected}
        assert ins ^ outs == {zero} | {vertex(u) for u in ends}
        assert {u >> 2 for u in ends} == ({0, 1} if colour is None else {colour})
        printed = "1" * m + "0" + print_rows(succ) + print_rows(tables(True, 0))
        assert len(printed) == m + 1 + 2 * m * (4 * width + 16)
        offset = m + 1 + (m - 1) * (4 * width + 16)
        named = int(printed[offset:offset + width], 2) - 1
        assert named == dummy
        if colour == dummy:
            assert named == colour
        elif colour is not None:
            assert named != colour
        # A nonconstant tag column keeps this print distinct from both anchors.
        assert len(set(succ[3][1])) == 2


def trees(t):
    # A bit at each internal node. Nodes have heap indices starting at one.
    def err(code, u):
        node = 1
        mask = 0
        for j in range(t):
            y = (u >> j) & 1
            guess = (code >> (node - 1)) & 1
            mask |= (y ^ guess) << j
            node = 2 * node + y
        return mask

    words = range(1 << t)
    count = 1 << ((1 << t) - 1)
    for code in range(count):
        assert {err(code, u) for u in words} == set(words)
    # r shared bits fix the first r predictions. Remaining predictions are zero.
    for r in range(t + 1):
        tapes = range(1 << r)
        hist = [0] * (t + 1)
        for u in words:
            hist[min((u ^ a).bit_count() for a in tapes)] += 1
        for e, covered in enumerate(accumulate(hist)):
            assert covered <= (1 << r) * sum(comb(t, i) for i in range(e + 1))
            assert covered == (1 << r) * sum(comb(t - r, i) for i in range(e + 1))
        assert hist[0] == 1 << r
    # A predictor seeing the label itself collapses all the error patterns.
    assert {u ^ u for u in words} == {0}
    return count


def energy_checks():
    cases = 0
    for old in product(range(-2, 3), repeat=3):
        for guess in product((-1, 0, 1), repeat=3):
            dot = sum(a * b for a, b in zip(old, guess))
            true = -1 if dot >= 0 else 1
            new = [a + b * true for a, b in zip(old, guess)]
            assert sum(x*x for x in new) <= sum(x*x for x in old) + 3
            cases += 1
    return cases


if __name__ == "__main__":
    for m in range(5, 11):
        anchor_controls(m)
        for base in BASES:
            graph_controls(m, *base)
    print("36 fixed prints, both dummy names, 12 anchors, all vertices checked")
    print("causal prediction trees", [trees(t) for t in range(1, 5)])
    print("signed score updates", energy_checks())
