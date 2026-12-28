"""Finite comparisons only. No construction search over test families."""
from itertools import combinations, product


def sets(n, upto):
    return [frozenset(s) for k in range(upto+1) for s in combinations(range(n), k)]


def charge(bits, levels, r):
    n, d = 2**bits, 2**levels
    assert 2*d <= n
    assert 2*19**24 < 20**24
    total = 0
    for i in range(levels):
        k = d >> i
        assert k >= 2 and k % 2 == 0
        blocks = r + 1 + 2*k*bits
        # Union over <= n^(2k) ordered pairs. Each block more than halves
        # the moment and failure can cost a factor 2^r.
        assert 2*k*bits + r - blocks == -1
        total += 24*blocks
    assert total == 24*(levels*(r+1)+2*bits*(2*d-2))
    return total, d*(r+1)


def projection(cells):
    return {z for z, _ in cells}


def position_checks():
    packed = {(0, c) for c in range(3)}
    split = {(c, c) for c in range(3)}
    assert len(packed) == len(split) == 3
    assert len(projection(packed)) == 1 and len(projection(split)) == 3
    a, b = ({(z, c) for z in range(3)} for c in range(2))
    assert not (projection(a)-projection(b)) and len(projection(a-b)) == 3


def selector():
    parts = [[i if i < 4 else 4 for i in range(8)],
             [i if i >= 4 else 3 for i in range(8)]]
    def singletons(s, part):
        return {i for i in s if sum(part[j] == part[i] for j in s) == 1}
    for s in sets(8, 6):
        assert singletons(s, parts[0]) | singletons(s, parts[1]) == s
    w = {0, 1, 2, 4, 5, 6}
    assert [len(singletons(w, p)) for p in parts] == [3, 3]


def pairs():
    # All three label names occupy one bucket.
    names = ["00", "11", "01"]
    def word(s):
        side = {(j, names[i][j]) for i in s for j in range(2)}
        return side | {(2, i) for i in s if len(s) >= 2}
    supports = sets(3, 2)
    words = [word(s) for s in supports]
    assert all(x != y for x, y in combinations(words, 2))
    # Mandatory 01 vs no mandatory label and optional 00, 11.
    assert word(set()) <= word({2}) <= word({0, 1})
    # Two disjoint edges in the positive test cannot be one threshold pool.
    all4 = sets(4, 4)
    target = [{0, 1} <= s or {2, 3} <= s for s in all4]
    for p, u in product(all4, range(6)):
        assert [len(p & s) >= u for s in all4] != target
    return len(supports), len(all4)*6


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    for dims in [(20, 15, 4096), (24, 12, 4096)]:
        cost, need = charge(*dims)
        assert cost < need
        print(dims, cost, "<", need)
    position_checks()
    selector()
    print("Position controls and 247 selector supports passed")
    count, tests = pairs()
    print(count, "exact words, one shared interval reply,", tests, "pool thresholds excluded")
