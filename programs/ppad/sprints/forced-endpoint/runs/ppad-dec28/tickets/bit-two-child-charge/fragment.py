"""A physical print with locally tight incidences and a wrong blue answer."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import runpy


def controls():
    six = runpy.run_path(str(Path(__file__).resolve().parent.parent /
                             "bit-leading-length/six_check.py"))
    build = six["fixture"]()
    table = [six["bits"](v, 3) for v in (0, 4, 7, 3)]
    wanted = [table[i][r] for i, r in enumerate((0, 1, 2, 0))]
    pair = []
    for flip in (0, 1):
        circuit = list(build(table, [flip, 1, 2, 3], [2]*4, [0, 1, 2, 0], wanted))
        pair.append(circuit)
        fg = [six["proposals"](circuit, x) for x in range(8)]
        assert fg[0][0] and fg[0][1] == fg[fg[0][0]][1] == 0
        edges = {(x, f) for x, (f, _) in enumerate(fg) if fg[f][1] == x}
        path = six["PATH"][1-flip, 1, 1]
        assert edges == set(zip(path, path[1:]))
        assert path[-1] >> 2 == 1-flip
    red, blue = pair
    assert [i for i in range(len(red)) if red[i] != blue[i]] == [1024]
    assert red[1024][0] == blue[1024][0] and red[1024][1] ^ blue[1024][1] == 1
    return pair


def check():
    red, blue = controls()
    k, s = 11, len(red)
    w, m = k+3, 8*s
    assert s == 1 << k and m == 1 << w
    a, b, c, d = gates = tuple(range(1024, 1028))
    selectors = tuple(range(1980, 1984))
    # Entries 0 or 1 are constants. A signed literal is (gate,
    # argument, source column in big endian order, negate).
    def literal(g, arg, bank, negate=0):
        return tuple(map(int, f"{bank:03b}")) + tuple(
            (g, arg, j, negate) for j in range(k))

    def const(x):
        return tuple(map(int, f"{x:0{w}b}"))

    def record(side, i, left, right):
        return left, right, (int(side == 0 and i == 0),)*4

    zero = const(0)
    rows = [[record(r, x, zero, zero) for x in range(m)] for r in (0, 1)]
    for r, (duplicate, extra, inactive) in enumerate(((a, d, b), (c, b, d))):
        for g in gates:
            rows[r][s+g] = record(r, s+g, literal(g, 0, 0), literal(g, 1, 0, 1))
        for g in (duplicate, extra):
            rows[r][2*s+g] = record(r, 2*s+g, literal(g, 0, 0, 1), literal(g, 1, 0))
        # Opposite reader of this direction's paid rows.
        rows[1-r][3*s] = record(1-r, 3*s, const(2*s+duplicate), const(s+inactive))
        rows[1-r][3*s+1] = record(1-r, 3*s+1, const(2*s+extra), zero)

    for i, g in enumerate(selectors):
        r, arg = i//2, 1-i%2
        rows[1-r][4*s+i] = record(1-r, 4*s+i, literal(g, arg, 1), zero)
        for j in (5, 6):
            rows[r][j*s+i] = record(r, j*s+i, literal(g, arg, 0), zero)

    uses = Counter()
    total = 0
    for r, array in enumerate(rows):
        for x, (left, right, truth) in enumerate(array):
            assert truth == (int(r == 0 and x == 0),)*4
            assert len(left) == len(right) == w
            total += len(left)+len(right)+len(truth)
            for field in (left, right):
                for bit in field:
                    if type(bit) is tuple:
                        uses[bit[:3]] += 1
    assert total == 2*m*(2*w+4) and set(uses.values()) == {3}
    assert len(uses) == 12*k and uses[a, 1, k-1] == 3

    # Which names can point to the child banks? All bank-0 names,
    # even after changes to the ordinary gates, stay below s.
    def decode(field, source):
        x = 0
        for bit in field:
            if type(bit) is tuple:
                g, arg, j, sign = bit
                bit = ((source[g][arg] >> (k-1-j)) & 1) ^ sign
            x = 2*x + bit
        assert 0 <= x < m
        return x

    readers = [[name for left, right, _ in rows[r] for name in (left, right)
                if any(name[:3])] for r in (0, 1)]
    checks = 0
    for g0, g1 in product(permutations(gates, 2), repeat=2):
        trial = list(red)
        for i, g in enumerate(g0+g1):
            selector = selectors[i]
            left, right, tab = trial[selector]
            trial[selector] = (g, right, tab) if i%2 else (left, g, tab)
            assert g < selector
        for r, chosen in enumerate((g0, g1)):
            base, idle, spare = ((a, b, d), (c, d, b))[r]
            paid = [2*s+base, s+idle, 2*s+spare]
            names = Counter(decode(field, trial) for field in readers[1-r])
            assert names == Counter(paid+[s+g for g in chosen])
            # The unchosen maximum is the full row at s+g,
            # except at the inactive gate whose row is paid.
            assert {g for g in gates if s+g not in paid} == set(gates)-{idle}
            assert names[2*s+base] == 1
            assert names[s+idle] == 1+(idle in chosen)
        checks += 1
    # All truth bits force a single edge from zero to the red
    # label. The changed source position has no spare literal use.
    assert red != blue and rows[0][0][2] == (1,)*4
    print(total, "printed slots,", len(uses), "tripled positions,",
          checks, "joint injections, source colours red and blue, target always red")


if __name__ == "__main__":
    check()
