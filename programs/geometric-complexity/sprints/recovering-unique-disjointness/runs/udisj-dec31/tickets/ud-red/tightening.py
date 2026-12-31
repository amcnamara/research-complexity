"""Integer replay of triangular loads. Uses small insertion networks only."""
from itertools import combinations, product
from random import Random


def comparisons(n):
    return [(j - 1, j) for i in range(1, 2 * n) for j in range(i, 0, -1)]


def signed(q):
    return [a for x in q for a in (x, -x)]


def gates(n, width, tolerance):
    cs = comparisons(n)
    g = len(cs)
    # Linear forms on the prices followed by coefficients on earlier maxima.
    wires = [[sign * int(i == j) for j in range(n)] + [0] * g
             for i in range(n) for sign in (1, -1)]
    forms = []
    for h, (a, b) in enumerate(cs):
        forms.append((wires[a], wires[b]))
        low = [x + y for x, y in zip(wires[a], wires[b])]
        low[n + h] -= 1
        high = [0] * (n + g)
        high[n + h] = 1
        wires[a], wires[b] = low, high
    upper = [0] * g
    c = [0] * g
    reserve = 4 * g * (2 * tolerance + 1)
    for h in reversed(range(g)):
        d = sum(upper[j] * max(abs(x[n + h]) for x in forms[j])
                for j in range(h + 1, g))
        c[h] = 2 * width * (reserve + 2 * d)
        upper[h] = c[h] + d
    return forms, c, reserve


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def execution(forms, q):
    wires = signed(q)
    highs, gaps = [], []
    for arms, (a, b) in zip(forms, comparisons(len(q))):
        x, y = [dot(u, list(q) + highs) for u in arms]
        assert (x, y) == (wires[a], wires[b])
        z = max(x, y)
        highs.append(z)
        gaps.append((z - x, z - y))
        wires[a], wires[b] = min(x, y), z
    assert wires == sorted(signed(q))
    return highs, gaps


def assign(forms, c, W, m, minima, losses, rng=None, reserve=0):
    """m represents m/(2W). Minimum loads are imposed on both arms."""
    g = len(forms)
    n = len(forms[0][0]) - g
    z = [0] * n
    loads = [a * m // (2 * W) for a in c]
    p = [None] * g
    for j in reversed(range(g)):
        left, right = minima[j]
        available = loads[j] - left - right
        assert available >= reserve
        if losses[j][0] > losses[j][1]:
            add = 0
        elif losses[j][0] < losses[j][1] or rng is None:
            add = available
        else:
            add = rng.randrange(available + 1)
        p[j] = left + add, right + available - add
        for mass, arm in zip(p[j], forms[j]):
            if mass:
                for i, coeff in enumerate(arm[:n]):
                    z[i] += mass * coeff
                for h, coeff in enumerate(arm[n:n + j]):
                    loads[h] += mass * coeff
    return p, z


def replay(n, W, rng):
    forms, c, reserve = gates(n, W, 1)
    g = len(forms)
    # The first two neighbors of the pivot are free. Others can carry primary prices.
    primary = [0, 0] + [rng.randrange(-2, 3) for _ in range(n - 2)]
    top, priority = execution(forms, primary)
    zero = [(0, 0)] * g
    m0 = rng.randrange(2 * W - 1)
    columns = [assign(forms, c, W, m, zero, priority, rng)
               for m in (m0, m0 + 1, m0 + 2)]
    minima = [tuple(map(min, zip(*a))) for a in zip(*(p for p, z in columns))]
    p, z = columns[1]
    # The product replacement freezes all loads at any one fixed preimage.
    p2, z2 = assign(forms, c, W, m0 + 1, p, zero, rng)
    assert p2 == p and z2 == z
    gaps, gains = [], []
    for side in (0, 1):
        w = [0, 0] + [rng.randrange(-6, 7) for _ in range(n - 2)]
        w[side] = rng.choice([-7, -1, 1, 7])
        price = [100 * a + b for a, b in zip(primary, w)]
        high, gap = execution(forms, price)
        gaps.append(gap)
        p3, z3 = assign(forms, c, W, m0 + 1, minima, gap, reserve=reserve)
        assert dot(z, primary) == dot(z3, primary) == dot(c, top) * (m0 + 1) // (2 * W)
        for values, point in ((p, z), (p3, z3)):
            assert sum(dot(v, r) for v, r in zip(values, gap)) == (
                dot(c, high) * (m0 + 1) // (2 * W) - dot(point, price))
        gain = sum(dot((a - x, b - y), r)
                   for (a, b), (x, y), r in zip(p, minima, gap))
        assert dot(w, z3) - dot(w, z) == gain
        gains.append(gain)
    assert any(min(x, y) > 0 for a, b in zip(*gaps) for x, y in zip(a, b[::-1]))
    assert sum(gains) >= reserve


def adverse_orders():
    # Quarter-steps and a zero primary also test exact ties.
    n = 3
    forms, _, _ = gates(n, 2, 1)
    samples = [execution(forms, q)[1] for q in product(range(-4, 5), repeat=n)]
    labels = [signed(q) for q in product(range(-4, 5), repeat=n)]
    count = 0
    for a, b in combinations(range(len(labels)), 2):
        if not any(labels[a][i] - labels[a][j] >= 4 and labels[b][j] - labels[b][i] >= 4
                   for i, j in product(range(2 * n), repeat=2)):
            continue
        count += 1
        assert any(len(forms) * min(u, v) > 1 for l, r in zip(samples[a], samples[b])
                   for u, v in zip(l, r[::-1]))
    return count


if __name__ == "__main__":
    rng = Random(538)
    trials = 0
    for n, width in product(range(2, 6), (1, 3, 10, 1337)):
        for _ in range(32):
            replay(n, width, rng)
            trials += 1
    print("opposing signed orders", adverse_orders())
    print("tightened comparisons", trials)
