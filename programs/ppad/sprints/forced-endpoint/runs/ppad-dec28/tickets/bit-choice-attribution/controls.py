"""Small incidence, transcript and price checks. No selector or list routine."""

from itertools import combinations, product
from math import comb


def arrows(width, succ, pred):
    words = tuple(product(range(2), repeat=width))
    return {(x, succ(x)) for x in words if pred(succ(x)) == x}


def graph_controls():
    # Every output depends on at most one input.
    edges = arrows(3, lambda x: (1, x[1], 1), lambda x: (x[1], x[1], 0))
    assert edges == {((0, 0, 0), (1, 0, 1)), ((1, 1, 0), (1, 1, 1))}
    E = set().union(*edges) - {(0, 0, 0)}
    projected = tuple(min(x[j] for x in E) for j in range(3))
    assert projected == (1, 0, 0) and projected not in E
    assert all(x[0] for x in E)
    families = []
    for j in (0, 1):
        trial = arrows(4, lambda x: (1, x[1], x[1], x[1] * j),
                       lambda x: (x[1], x[1], 0, x[1] * j))
        assert trial == {((0, 0, 0, 0), (1, 0, 0, 0)),
                         ((1, 1, 0, j), (1, 1, 1, j))}
        S = set().union(*trial) - {(0, 0, 0, 0)}
        assert {max(x[-1], y[-1]) for x, y in combinations(S, 2)} == {j}
        families.append(S)
    pairs = [set(product(S, repeat=2)) for S in families]
    assert all(len(p) == 9 for p in pairs)
    assert pairs[0] & pairs[1] == {((1, 0, 0, 0),) * 2}
    # A constant head with constant predecessor zero realizes any nonzero
    # singleton, including words absent from a fixed proper proposal list.
    for y in product(range(2), repeat=4):
        if any(y):
            assert arrows(4, lambda _: y, lambda _: (0,) * 4) == {((0,) * 4, y)}
    return len(E), len(pairs[0])


def signs():
    # Two forms of the same identity, including every legal mixed bit.
    cases = 0
    for t in range(1, 9):
        for bits in product(range(2), repeat=t):
            sums = [0, 0]
            for indices in product(range(2), repeat=t):
                exponent = sum(x * y for x, y in zip(bits, indices))
                sums[sum(indices) % 2] += (-1) ** exponent
            for reply in set(bits):
                lhs = (-1) ** reply * sums[1]
                assert lhs == sums[0] == (1 << (t-1)) * (len(set(bits)) == 1)
                cases += 1
    return cases


def masks():
    # Each argument is an abstract key. Compare the column incidence sets.
    cases = 0
    for words in combinations(range(8), 3):
        for subset in (1, 2, 4, 7):
            # The odd subsets include singleton and three-word cases.
            for keys in product(range(3), repeat=3):
                if len(set(keys)) != 3:
                    continue
                active = [(x, k) for i, (x, k) in enumerate(zip(words, keys))
                          if (subset >> i) & 1]
                for j in range(3):
                    group = {k for x, k in active if x >> j & 1}
                    assert all((k in group) == bool(x >> j & 1) for x, k in active)
                cases += 1
    return cases


def menus():
    # At each successful position, the union of all menu lists must hit
    # some true symbol. Some positions may supply no hit.
    cases = 0
    for p in range(1, 5):
        for size in (1, 2, 3):
            for incidence in product(range(1 << size), repeat=p):
                good = sum(row != 0 for row in incidence)
                counts = [sum((row >> j) & 1 for row in incidence) for j in range(size)]
                assert size * max(counts) >= good
                cases += 1
    # The two possible constant transcripts cover each separate question
    # but neither can match both required bits.
    target = (0, 1)
    candidates = [(0, 0), (1, 1)]
    assert all(any(c[j] == target[j] for c in candidates) for j in range(2))
    assert target not in candidates
    return cases


def tower_above(n):
    bits = 1
    while (1 << bits) <= n:
        bits *= 2
    return bits


def parameters():
    cases = 0
    for m in [2, 3, 4, 7, 10, 31, 64, 255, 4096, 1 << 20, 1 << 48, 1 << 96]:
        for r in range(1, 2 * m.bit_length() + 1):
            # Price of the two list stages, with numbers of symbols only.
            w = 1
            while True:
                D = 2 * r * tower_above(w)
                q = 1 << tower_above(64 * D * 16 ** (r-1))
                if (1 << w) > 4 * m * r ** 3 * q:
                    break
                w *= 2
            assert w < 128 * (r + m.bit_length())
            assert q <= (256 * r * w * 16 ** (r-1)) ** 2
            # Packed columns, with no trial over any word or field element.
            mu = tower_above(m * r * r)
            H = (m - 1) * comb(r, 2) + 1
            assert H <= m * r * r < (1 << mu)
            h = 1
            while True:
                k = 2 * r * mu * (1 + (m + h - 1) // h)
                if 1 << h >= 64 * k * 4 ** (r-1):
                    break
                h += 1
            assert (1 << h) >= m and (1 << h) < 256 * k * 4 ** (r-1)
            cases += 1
    return cases


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    print("endpoints, product", graph_controls())
    print("sign cases", signs(), "column cases", masks())
    print("incidence patterns", menus(), "parameter pairs", parameters())
