"""Finite checks for the packed register and the change of representation."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def rank(rows):
    """Fraction-free elimination. Entries may also be exact Fractions."""
    basis = {}
    for row in rows:
        for i in range(len(row)):
            value = row[i]
            if not value:
                continue
            if i not in basis:
                basis[i] = row
                break
            pivot = basis[i]
            row = tuple(x * pivot[i] - value * y for x, y in zip(row, pivot))
    return len(basis)


def subsets(items):
    items = tuple(items)
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def columns(rows):
    return list(zip(*rows))


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def check_register():
    # Two retained bits, eight register bits. The gap table only reads
    # x, y, xy, xU, yU, U^2. The last three are linear price families.
    p, n, k = 2, 10, 20
    assert (n * k).bit_length() == n - p
    # On arbitrary prices use the x and y products with the low register
    # bit for the two cross readings, and that bit's single for U^2.
    raw = [(1, 0, 0, 0, 0, 0), (-2, 0, 0, 0, 0, 0),
           (0, 1, 1, 0, 0, 0), (1, 2, 0, 1, -1, 0),
           (0, 0, 1, -2, 0, 1), (0, -1, 0, 1, 0, 1)]
    deps = [(), (1,), (0, 0), (1, -1, 0), (0, 0, 1, -2), (0, 0, -1, 0, 2)]
    gates = range(len(raw))
    unit = [tuple(int(i == j) for i in gates) for j in gates]
    atoms = [(unit[j], tuple(unit[j][i] - (deps[i][j] if i > j else 0)
                             for i in gates)) for j in gates]
    samples = []
    for a, b in product(range(k), repeat=p):
        assert a + b < 2 ** (n - p)
        # Coefficients in increasing powers of epsilon on the interior
        # curve (epsilon, epsilon^2) of the open price perturbation.
        prices = [(-a*a, -b*b, -2*a*b, 2*a, 2*b, -1),
                  (a, 0, b, -1, 0, 0), (0, b, a, 0, -1, 0)]
        rhs = [tuple(dot(row, price) for row in raw) for price in prices]
        gaps = []
        chosen = {}
        for i in gates:
            gap = tuple(rhs[t][i] + sum(v * gaps[j][t] for j, v in enumerate(deps[i])
                                        if chosen.get(j) == 1) for t in range(3))
            gaps.append(gap)
            if any(gap):
                chosen[i] = int(gap > (0, 0, 0))
        for t in range(3):
            assert tuple(sum(atoms[j][s][i] * gaps[j][t] for j, s in chosen.items())
                         for i in gates) == rhs[t]
        samples.append((rhs[1:], set(chosen)))

    credits = {}
    higher = 0
    for group in subsets(gates):
        outside = [col for j in gates if j not in group for col in atoms[j]]
        base = rank(outside)
        image = outside + columns(raw)
        image_rank = rank(image)
        d = rank(outside + columns(raw)[:3]) - base
        ranks = [rank(outside + test) - base for test, _ in samples]
        r = max(ranks)  # k > p, so a nonzero minor cannot vanish everywhere
        assert d <= comb(r + 1, 2)
        assert ranks.count(r) * k >= (k - r) * len(samples)
        for support in subsets(group):
            found = False
            for slots in product((0, 1), repeat=len(support)):
                used = [atoms[j][s] for j, s in zip(support, slots)]
                meet = rank(outside + used) + image_rank - rank(image + used) - base
                if meet >= r:
                    found = True
                    break
            if found:
                break
        assert found
        cost = len(support)
        higher += int(cost > r)
        for rho, (_, active) in zip(ranks, samples):
            if rho == r:
                assert cost <= len(active.intersection(group))
        credits[group] = (k - r) * cost
    # All triples with common fractional weight 1/10.
    load = comb(len(raw) - 1, 2)
    target = sum(credits[group] for group in combinations(gates, 3))
    assert max(len(s) for _, s in samples) * k * load >= target
    assert higher
    print("register", len(samples), "trials", len(credits), "groups",
          higher, "costs above rank", "packed credit", Fraction(target, k * load))


def check_changes():
    d = 6
    t = d - 2
    h = [[Fraction(1, i + j + 1) for j in range(t)] for i in range(t)]
    cases = 0
    # For every possible small intersection with the 4t positions, use
    # only columns for which neither of the duplicate sources was touched.
    for touched in subsets(range(4*t)):
        if len(touched) > t:
            break
        rows = {i % t for i in touched if i >= 2*t}
        avail = set(range(t)) - {i % t for i in touched if i < 2*t}
        assert rank([[h[i][j] for j in avail] for i in rows]) == len(rows)
        cases += 1
    for w in product((-1, 0, 1), repeat=d):
        u, v = [max(0, x) for x in w[:2]]
        z = [max(0, u - (j + 1)*v) for j in range(t)]
        other = [max(u - j*v, 0) for j in range(1, t + 1)]
        shifted = (*w[:2], *(w[2+i] + dot(h[i], z) - dot(h[i], other) for i in range(t)))
        assert tuple(max(x, 0) - max(-x, 0) for x in shifted) == w
    directions = [[k**i for i in range(d)] for k in range(1, 2*d + 1)]
    for chosen in combinations(directions, d):
        assert rank(chosen) == d
    print("changes", cases, "small sets", 3**d, "price tests", comb(2*d, d), "lift bases")


if __name__ == "__main__":
    check_register()
    check_changes()
