"""Tiny structural tests for the lifted binary-register examples."""

from itertools import product


def moments(word):
    return tuple(a * b for j, a in enumerate(word) for b in word[j:])


def prices(weights):
    return tuple(
        -u * v * (1 if k == 0 else 2)
        for j, u in enumerate(weights)
        for k, v in enumerate(weights[j:])
    )


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def test():
    terminal = ((1, 1, 0), (1, 0, 1), (0, 0, 0))
    binary = tuple(product((0, 1), repeat=3))
    y = tuple(product((0, 1), repeat=4))
    patterns = [(i, z, moments(i + z)) for i, z in product(binary, y)]
    checks = masks = kills = covered = 0
    seen = set()
    for a in product(range(4), repeat=3):
        w = a + (-1, -2, -4, -8)
        normal = prices(w)
        # Perturb twice the square normal by the linear residual.
        dual = {}
        for i, z, col in patterns:
            residual = dot(w, i + z)
            val = dot(normal, col)
            assert val == -(residual**2)
            assert 2 * val + residual <= 0 and ((2 * val + residual == 0) == (val == 0))
            if val == 0:
                assert i not in dual
                dual[i] = z
            checks += 1
        assert len(dual) == len(binary)
        for i in terminal:
            assert (i, dual[i], moments(i + dual[i])) in patterns
            covered += 1
        seen.add(tuple(dual[i] for i in binary))
        # Test all moment rays, including endpoint and oversized indices.
        losses = []
        for i in terminal[:2]:
            g = dot(i, a)
            values, changed = [], []
            for t in range(9):
                row = i + (t, 0, 0, 0)
                val = dot(normal, moments(row))
                assert val == -((g - t) ** 2)
                values.append(val)
                changed.append(2 * val + g - t * t)
                masks += 1
            assert max(values) == 0 and values.index(0) == g
            losses.append(max(changed))
        if min(dot(i, a) for i in terminal[:2]) >= 2:
            assert max(losses) < 0
            kills += 1
    assert len(seen) == 64
    tests = ties = 0
    for p in range(1, 8):
        m = 2**p
        # Numerators of the three weights with common denominator m^2.
        scales = [(m * i, m * i - i * i, (m - i) ** 2) for i in range(m + 1)]
        assert all(min(h) >= 0 and sum(h) == m * m for h in scales)
        for j in range(2 * m + 1):
            u, v = m * j - m * m, m * m
            vals = [u * left + v * r for left, r, _ in scales]
            best = [i for i, z in enumerate(vals) if z == max(vals)]
            assert best == sorted({j // 2, (j + 1) // 2})
            if j % 2 == 0:
                assert vals[j // 2] == (j // 2) ** 2 * m * m
            ties += len(best) > 1
            tests += 1
    print(
        f"{len(seen)} faces, {checks} binary columns, {covered} pattern completions, {masks} moment rays, {kills} collapses, {tests} shadow samples, {ties} ties"
    )


if __name__ == "__main__":
    test()
