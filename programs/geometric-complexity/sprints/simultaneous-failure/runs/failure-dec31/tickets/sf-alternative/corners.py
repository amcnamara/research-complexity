"""Finite tests of the inequalities in corners.md. Only integer and rational identities."""
from fractions import Fraction as Q
from itertools import product


def bits(n):
    return product((0, 1), repeat=n)


def gap(a, b, sign):
    return sign * a * (1 - b) + (1 - sign) * (1 - a) * b


def ray_test():
    count = 0
    for e, mask in product(product(range(2), repeat=2), bits(2)):
        h, k = e
        for s, x, y in product(bits(2), repeat=3):
            z = x[h] * y[k] - 2 * (sum(s) - 1) ** 2
            z -= sum(sj * (u * x[h] + (1 - u) * y[k])
                     for sj, u in zip(s, mask))
            if sum(s) != 1:
                assert z < 0
            else:
                j = s.index(1)
                assert -z == gap(x[h], y[k], mask[j])
                assert -z + gap(x[h], y[k], 1 - mask[j]) == (x[h] - y[k]) ** 2
            count += 1
    return count


def reveal(words, prefix=(), flags=()):
    """Generate the conditional fair-bit mixture of a uniform subset law."""
    j = len(prefix)
    if j == len(words[0]):
        yield prefix, flags, Q(1)
        return
    tails = [[w for w in words if w[j] == v] for v in (0, 1)]
    a = min(map(len, tails))
    for v, pool in enumerate(tails):
        for coin, mass in [(0, len(pool) - a), (1, a)]:
            if mass:
                for x, f, p in reveal(pool, prefix + (v,), flags + (coin,)):
                    yield x, f, p * Q(mass, len(words))


def betting_test():
    n = 3
    count = 0
    for chosen in bits(2 ** n):
        words = [w for w, selected in zip(bits(n), chosen) if selected]
        if not words:
            continue
        draws = list(reveal(words))
        for word in words:
            assert sum(p for x, _, p in draws if x == word) == Q(1, len(words))
        # A dash is a label absent from a product's column support.
        for wanted in product((-1, 0, 1), repeat=n):
            credit = gain = 0
            for x, flags, prob in draws:
                selected = [j for j in range(n) if flags[j] and wanted[j] >= 0]
                if all(x[j] == wanted[j] for j in selected):
                    gain += prob * 2 ** len(selected)
                if all(v < 0 or x[j] == v for j, v in enumerate(wanted)):
                    credit += prob * len(selected)
            assert gain == 1 and credit <= Q(1, 2)
            count += 1
    return count


def fourth_moments():
    count = 0
    edges = list(product(range(3), repeat=2))
    for chosen in bits(len(edges)):
        e = [pair for pair, flag in zip(edges, chosen) if flag]
        fourth = 0
        for x, y in product(bits(3), repeat=2):
            z = sum((2*x[h]-1)*(2*y[k]-1) for h, k in e)
            fourth += z**4
        assert fourth <= 9 * len(e)**2 * 64
        count += 1
    return count


def drift():
    count = 0
    for m in range(1, 17):
        for z in range(m + 1):
            for c in range(-z, z + 1):
                assert (2*c-z) * (4*m+c) <= 8*m*c
                count += 1
    return count


def coding():
    count = 0
    for m in range(1, 30):
        for step in range(1, m+2):
            for r in range(step):
                groups = {}
                for i in range(m+1):
                    code = tuple(i >= k for k in range(1, m+1) if k % step == r)
                    groups.setdefault(code, []).append(i)
                    count += 1
                assert max(map(len, groups.values())) <= step
    return count


def masks():
    # For one left label, thresholds in increasing order must be a prefix.
    count = coherent = 0
    for s in bits(8):
        count += 1
        coherent += all(a >= b for a, b in zip(s[::2], s[1::2]))
    assert coherent == 3**4
    return coherent, count


if __name__ == "__main__":
    print("ray words", ray_test())
    print("adaptive bets", betting_test())
    print("bipartite fourth moments", fourth_moments())
    print("drift steps", drift())
    print("threshold codes", coding())
    print("fixed payload order versus arbitrary arrays", masks())
