"""Exact four-position comparison. This is a control, not a circuit lower bound."""
from fractions import Fraction
from itertools import combinations, product


TARGET = (1, 2, 1, 2)  # 1 is the first output alone, 2 is the second.


def le(p, q):
    r, pair = p
    s, other = q
    return r < s or (r == s and pair & ~other == 0)


def weight(row):
    ok = [int(z == y) for (_, z), y in zip(row, TARGET)]
    return ok[0]+2*ok[1]+2*ok[2]+ok[3]


def profile_check():
    rows = list(product(product(range(2), range(4)), repeat=4))
    increasing = [r for r in rows if all(le(a, b) for a, b in zip(r, r[1:]))]
    assert max(map(weight, increasing)) == 4
    tight = [r for r in increasing if weight(r) == 4]
    groups = [[] for _ in range(3)]
    for r in tight:
        j, = [k for k in range(3) if r[k][0] < r[k+1][0]]
        hit = [int(z == y) for (_, z), y in zip(r, TARGET)]
        assert [hit[k]+hit[k+1] for k in range(3)] == [1+(k == j) for k in range(3)]
        groups[j].append(r)
    assert list(map(len, groups)) == [1, 4, 1]
    early, middle, late = groups
    for r in middle:
        for s in early+late:
            assert not all(le(a, b) for a, b in zip(r, s))
            assert not all(le(b, a) for a, b in zip(r, s))
    assert all(le(a, b) for a, b in zip(late[0], early[0]))
    for rows3 in product(*groups):
        for j, v in enumerate(TARGET):
            assert sum(r[j][1] == v for r in rows3) == 2
    print("all, increasing, tight by edge", len(rows), len(increasing), list(map(len, groups)))


def subset_gap(probabilities):
    return min(abs(sum(subset)-Fraction(1, 3))
               for k in range(len(probabilities)+1)
               for subset in combinations(probabilities, k))


def branch_check():
    # Both signs of the external choice may select the circuit.
    # Within the second branch the fair bit enters the guard positively.
    thirds = Fraction(1, 3), Fraction(2, 3)
    assert subset_gap(thirds) == 0
    success = []
    for j, color in enumerate(TARGET):
        good = 0
        for branch, mass in enumerate(thirds):
            values = []
            for z in (0, 1):
                if branch == 0:
                    r = j >= 2
                    answer = 1 if r else 2
                else:
                    r = j >= 3 or (z and j >= 1)
                    answer = 2 if r else 1
                values.append((r, answer))
                if answer == color:
                    good += mass/2
            assert le(*values)
        assert good == Fraction(2, 3)
        success.append(str(good))
    for h in range(5):
        assert subset_gap([Fraction(1, 2**h)]*(2**h)) == Fraction(1, 3*2**h)
    print("two branches, success by position", success)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to check the assertions.")
    profile_check()
    branch_check()
