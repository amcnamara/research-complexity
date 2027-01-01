"""Exact local counterexample and checks of finite overlap arguments."""
from itertools import combinations, permutations, product
from math import comb
from cube import bits, g, masks

# For the control d and e count masks containing the two variable labels.
# Scores, losses and coefficients here are multiplied by twice total weight.
def coefficients(d, e):
    scores = (0, -d + 3 * e, -4 * d + 4 * e)
    t0, t1, t2 = (max(scores) - z for z in scores)
    h = min(t0, t1)
    c = (h, h, t1, t0 - h, t1 - h, t2)
    assert min(c) >= 0
    return scores, c


def factors(special, z):
    return tuple(map(int, (
        special and z == 0,
        not special and z in (0, 1),
        special and z == 1,
        z == 0,
        not special and z == 1,
        z == 2,
    )))


def replay_table():
    # r = 2, pin 0, common anchor mask (0,1), variable labels 2 and 3.
    # Every pure row and each two-mask mixture with denominator 4.
    rows = list(masks(2))
    words = []
    for s, t, v in product((0, 1), (0, 1), bits(6)):
        hits = [sum(p * q for p, q in zip(a, v)) for a in rows]
        losses = [t * (1 - s) + (s - t) * j + comb(j, 2) for j in hits]
        assert all(h == g(s + 1 - t + j) for h, j in zip(losses, hits))
        flag = (s, t) == (0, 1) and v == (1, 0, 0, 0, 0, 0)
        words.append((flag, [g(s+1-t+j) for j in hits], losses))
    checked = 0
    for i, j in combinations(range(len(rows)), 2):
        for w in range(5):
            d, e = (w * rows[i][p] + (4 - w) * rows[j][p] for p in (2, 3))
            scores, c = coefficients(d, e)
            offset = {(flag, z): sum(x * y for x, y in zip(c, factors(flag, z)))
                      for flag in (False, True) for z in range(3)}
            for flag, direct, losses in words:
                target = 2 * (w * losses[i] + (4 - w) * losses[j])
                pure = 2 * (w * direct[i] + (4 - w) * direct[j])
                for z in range(3):
                    got = pure + offset[flag, z]
                    assert got == target + max(scores) - scores[z]
                    checked += 1
    print(f"{checked} entries at r=2 (pure endpoints repeated)")


def replay_path():
    # s on the chord takes values 0,1/8,...,1.
    wins = []
    for w in range(9):
        scores, c = coefficients(8 - w, w)
        wins.append(tuple(i for i, z in enumerate(scores) if z == max(scores)))
    assert wins == [(0,), (0,), (0, 1), (1,), (1,), (1,), (1, 2), (2,), (2,)]
    _, c_left = coefficients(1, 0)
    _, c_right = coefficients(0, 1)
    old = {i for i, (a, b) in enumerate(zip(c_left, c_right)) if a and b}
    assert old == {2}
    payments = [tuple(w * (x - y) for w, x, y in zip(
        c_right, factors(True, z), factors(False, z))) for z in range(3)]
    assert [v[:3] for v in payments] == [(1, -1, 0), (0, -1, 1), (0, 0, 0)]
    for a, b in zip(payments, payments[1:]):
        delta = [x - y for i, (x, y) in enumerate(zip(a, b)) if i not in old]
        assert min(delta) >= 0 or max(delta) <= 0
    assert payments[0][0] > 0 > payments[0][1]
    print("two adjacent changes, one old index, no opposite fresh pair on one edge")


def check_prefixes():
    # Use all six singleton columns on six labels against all
    # two-element rows, testing the binary-prefix partition itself.
    rows = list(combinations(range(6), 2))
    rectangles = entries = 0
    for order in permutations(range(6)):
        lengths = [min(order.index(i) for i in row) for row in rows]
        family = {}
        for row, length in zip(rows, lengths):
            for j in range(length):
                bit = (j ^ length).bit_length() - 1
                key = bit, j >> (bit + 1)
                family.setdefault(key, set()).add((row, order[j]))
        for a, cells in family.items():
            rs, cs = map(set, zip(*cells))
            assert len(cells) == len(rs) * len(cs)
            assert all(c not in row for row, c in cells)
            for b, other in family.items():
                if a != b and a[0] == b[0]:
                    assert all(row not in rs and c not in cs for row, c in other)
            rectangles += 1
            entries += len(cells)
        assert sum(map(len, family.values())) == sum(lengths)
    print(f"{rectangles} prefix rectangles with {entries} total entries")


if __name__ == "__main__":
    replay_table()
    replay_path()
    check_prefixes()
