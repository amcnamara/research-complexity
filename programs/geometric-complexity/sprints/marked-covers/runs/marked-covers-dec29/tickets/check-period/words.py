"""Compare literal entry words with each internal cut of a deleted S4 period."""

from itertools import product

from example import P, inv, mul, one


def power(w, n):
    if n < 0:
        return [-letter for letter in reversed(w)] * (-n)
    return w * n


def spell(t):
    """Generate both port labels and raw downward prefixes in entry letters."""
    j, odd = divmod(t, 2)
    right = power([1, 2], j)
    left = power(right, -1)
    parts = ([2], [-2, 1, 2]) if odd else ([1], [2])
    labels = [left + part + right for part in parts]
    paths = [power([1], -j) + [2] * odd + right, power([2], -j) + right]
    assert all(len(w) <= 4 * abs(j) + 3 for w in labels)
    assert all(len(w) <= 3 * abs(j) + 1 for w in paths)
    return labels, paths


def read(letters, pair):
    value = one
    for letter in letters:
        g = pair[abs(letter) - 1]
        value = mul[value][g if letter > 0 else inv[g]]
    return value


def erase(pair, sign, length):
    """Record each underpass on its physical strand, with no closed formulas."""
    labels = list(pair)
    names = [0, 1]
    steps = [[one, one] for _ in range(length)]
    ports = [labels.copy()]
    for factors in steps:
        under = int(sign < 0)
        over = 1 - under
        x, y = labels[under], labels[over]
        z = y if sign > 0 else inv[y]
        factors[names[under]] = z
        labels[under] = mul[mul[inv[z]][x]][z]
        names.reverse()
        labels.reverse()
        ports.append(labels.copy())
    assert names == [0, 1] and labels == list(pair)

    # Independent scans in each physical direction.
    down = [[one, one]]
    for step in steps:
        down.append([mul[a][b] for a, b in zip(down[-1], step)])
    up = [[one, one]]
    for step in reversed(steps):
        up.append([mul[a][inv[b]] for a, b in zip(up[-1], step)])
    up.reverse()
    assert up[0] == down[-1] == [one, one]
    _, end = spell(sign * length)
    for i in range(length + 1):
        colors, paths = spell(sign * i)
        assert [read(w, pair) for w in colors] == ports[i]
        for strand, w in enumerate(paths):
            assert read(w, pair) == down[i][strand]
            assert read(power(end[strand], -1) + w, pair) == up[i][strand]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to check assertions")
    group = [i for i, g in enumerate(P) if g[4] == 4]
    assert len(group) == 24
    for pair in product(group, repeat=2):
        for sign in (1, -1):
            erase(pair, sign, 24)
    print("Checked", 2 * len(group)**2 * 25, "pair, direction and cut choices")
