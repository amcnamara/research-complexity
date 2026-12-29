"""Adverse fixtures for the initial graph bit. Only fixed synthetic patterns."""
from collections import Counter
from itertools import product


def length(x):
    return max(1, x.bit_length())


def p(n):
    return (n + 1).bit_length()


def fixture(rho, radius=0):
    scale = 1 << rho
    W = 72 * scale
    a = length(2 * W)
    i = a + length(W)
    first = i + 2  # constants 0 and 1, then the coordinate bits
    y = 2 + a
    rows = [(2 + rho + 7, 2 + rho + 6, "0100"),
            (2 + rho + 5, 2 + rho + 4, "1000"),
            (first, first + 1, "0001"),
            (first + 2, y + rho + 6, "0010"),
            (y, y + 1, "1001"),
            (first + 3, first + 4, "1110")]
    out = first + 5, y
    g = len(rows)
    w = (i + g + 1).bit_length()

    def wire(x):
        return format(x, f"0{w}b")

    data = "".join("1" * length(x) + "0" + bin(x)[2:] for x in (W // 2, 2, radius))
    data += "1" * i + "0" + "1" * g + "0"
    for j, (u, v, table) in enumerate(rows):
        assert 0 <= u < first + j and 0 <= v < first + j
        data += wire(u) + wire(v) + table
    data += "".join(map(wire, out))
    assert w == (2 * rho + 22).bit_length()
    assert len(data) == 4 * rho + 68 + 14 * w

    # Exhaust the seven used pins without evaluating any large board.
    for code, top, phase in product(range(16), range(2), range(4)):
        vals = {2 + rho + 4 + z: code >> z & 1 for z in range(4)}
        vals.update({y: phase & 1, y + 1: phase >> 1, y + rho + 6: top})
        for j, (u, v, table) in enumerate(rows):
            vals[first + j] = int(table[2 * vals[u] + vals[v]])
        got = 2 if vals[out[0]] else vals[out[1]]
        want = (0, 2, 2, 1)[phase] if code == 4 and not top else 2
        assert got == want
    return len(data), w


def incidence(cell):
    """Count oriented edges, independently of a cyclic-order predicate."""
    a, b, c, d = cell
    for tri in ((a, b, c), (a, c, d)):
        edges = tuple(zip(tri, tri[1:] + tri[:1]))
        pos, neg = edges.count((0, 1)), edges.count((1, 0))
        assert abs(pos - neg) == (len(set(tri)) == 3)
        if pos != neg:
            yield pos - neg


def small(rho, neutral=False):
    # The neutral variant tests only incidence and radius. The six-gate
    # template and its printed lengths apply to the original stripe.
    unit = 1 << rho
    W, S = 72 * unit, 36 * unit

    def row(y):
        if neutral and y >= 32 * unit:
            return {64: 0, 65: 1, 67: 1, 68: 0}.get(y // unit, 2)
        return (0, 2, 2, 1)[y % 4] if y < 64 * unit else 2

    def label(x, y):
        if y == 0:
            return {W - 1: 0, W: 1}.get(x, 2)
        return row(y) if 64 * unit <= x < 80 * unit else 2

    signed, votes = Counter(), Counter()
    for y in range(W):
        for x in range(2 * W):
            corners = (label(x, y), label(x + 1, y),
                       label(x + 1, y + 1), label(x, y + 1))
            for sign in incidence(corners):
                signed[x // S, y // S] += sign
                votes[int((x >= W) ^ (sign < 0))] += 1

    assert set(signed) == {(1, 0), (1, 1), (2, 0), (2, 1)}
    assert sum(signed.values()) == 1
    assert signed[1, 0] < 0 < signed[2, 0]
    if neutral:
        assert signed[1, 1] == signed[2, 1] == 0
        assert (votes[0], votes[1]) == (3, 16 * unit)
    else:
        assert signed[1, 1] < 0 < signed[2, 1]
        assert (votes[0], votes[1]) == (1, 32 * unit - 2)
        # Directly trace the actual projected ranks on the middle interval.
        # The connector is the first step whose high bit changes.
        used = lambda y: 4 * (y >> (rho + 6)) + y % 4
        stop = 64 * unit
        assert [used(i) for i in (1, stop - 1, stop, W - 1)] == [1, 3, 4, 7]
        selected = [1, 2, stop - 1, stop, stop + 1, stop + 2]
        assert all(used(y + 1) == used(y) + 1 for y in selected)
        assert [row(y) for y in selected] + [row(W - 1)] == [2, 2, 1, 2, 2, 2, 2]
        # Every physical stripe change lies outside these steps.
        assert not set(selected).intersection(range(3, stop - 1, 4))
        assert sum(1 for y in range(32 * unit, stop) if y % 8 == 3) == 4 * unit
    print("scale, neutral, zero, one", unit, neutral, votes[0], votes[1])


def margins():
    counts = Counter()
    for e in range(10, 19):  # index width before the jump
        for delta in (-12, -11):
            rho = (1 << (e - 1)) + delta
            N, w = fixture(rho)
            assert w == e + (delta == -11)
            assert fixture(rho, 1) == (N, w)
            # W = 72 * 2^rho, T = 32 * 2^rho - 1, e_minority = 1.
            # This stronger integer check does not need the deficit.
            assert N <= 6 * (rho + 3)
            for j, b in product(range(1, 7), (3, 4)):
                k = 3 * j // 2
                # A nonmonotone admissible deficit. No length is supplied.
                D = p(N) ** b // (1 if N % 3 == 0 else 4)
                u = 7 + 10 + 2 * p(N)
                B = (N - D) // (6 * j) - u
                if B <= 0 or (k + 1) * B <= rho + 8:
                    counts["below guards"] += 1
                    continue
                assert k * B <= rho + 2  # one explicit class beats every threshold
                assert k * B < rho + 8  # even j necessarily takes the short mode
                counts["ordinary" if j % 2 else "short"] += 1
    assert counts["short"] and counts["ordinary"]
    print("budget cases", sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for quad in product(range(3), repeat=4):
        list(incidence(quad))
    for rho in range(3):
        n, _ = fixture(rho)
        assert p(n) ** 3 >= n
        small(rho)
        small(rho, True)
    margins()
