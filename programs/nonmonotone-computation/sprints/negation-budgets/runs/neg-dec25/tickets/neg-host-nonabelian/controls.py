"""Finite controls for the noncommuting example. Run with Python 3.10+."""

from itertools import combinations, permutations, product


def permutations_on_three():
    """Compare actual moves to the ordered gauge in every two-by-two table."""
    group = list(permutations(range(3)))
    one = group[0]

    def mul(*xs):
        out = one
        for x in xs:
            out = tuple(out[i] for i in x)
        return out

    def inv(x):
        return tuple(x.index(i) for i in one)

    a, h = (1, 2, 0), (1, 0, 2)
    displaced = mul(inv(a), h, a)
    assert displaced not in {one, h} and mul(a, displaced, inv(a)) == h
    count = 0
    for table in product(group, repeat=4):
        def shift(s, t):
            return table[2 * s + t]

        # In y coordinates vertical moves are free. For two bits only
        # the rectangle at the opposite corner can be nonidentity.
        delta = mul(shift(0, 0), inv(shift(0, 1)), shift(1, 1), inv(shift(1, 0)))
        subgroup = {one, delta, mul(delta, delta)}
        todo = [(shift(0, 0), 0, 0)]
        seen = set()
        while todo:
            y, s, t = todo.pop()
            if (y, s, t) in seen:
                continue
            seen.add((y, s, t))
            todo.append((y, s, 1 - t))
            todo.append((mul(y, inv(shift(s, t)), shift(1 - s, t)), 1 - s, t))
        assert seen == {(mul(z, shift(s, 0)), s, t)
                        for z in subgroup for s, t in product(range(2), repeat=2)}
        count += 1
    return count


def dimension(d, m, enabled):
    """Every nonempty nonzero word is one monomial matrix unit."""
    support = set()
    for start in range(d):
        i, power = start, 0
        while i in enabled:
            power += int(i == d - 1)
            if power == m:
                break
            i = (i + 1) % d
            support.add((start, i, power))
    return 1 + len(support)  # The constant identity matrix is independent.


def selectors_and_paths(d):
    indices = set(range(d))
    top = (1 << d) - 1
    code = {u: i for i in indices for u in (1 << i, top ^ (1 << i))}
    assert len(code) == 2 * d
    for i in indices:
        for bit in (0, 1):
            assert {j for u, j in code.items() if (u >> i) & 1 == bit} == indices
        for u in range(1 << d):
            assert len({code[v] for v in (u, u ^ (1 << i)) if v in code}) <= 1
    axes = set(range(2 * d + 2))
    old = [axes - {i, i + d} for i in indices]
    for subset in combinations(axes, d - 1):
        assert any(mask.issuperset(subset) for mask in old)
    for m in (2, 3, 4, 8, 16):
        triangular = 1 + d * (d - 1) // 2
        assert dimension(d, m, indices) == triangular + (m - 1) * d * d
        for i in indices:
            assert dimension(d, m, indices - {i}) == triangular


def check_ports():
    """One name shared by four origins, with two points of each color."""
    steps = [p for p in permutations(range(4))
             if all(i == j or i % 2 != j % 2 for i, j in enumerate(p))]
    for word in product(steps, repeat=4):
        used = set()
        for start in range(4):
            p = start
            for index, step in enumerate(word):
                q = step[p]
                if p != q:
                    color = p % 2
                    assert color != q % 2
                    for endpoint in (p, q):
                        pair = endpoint, index, color
                        assert pair not in used
                        used.add(pair)
                p = q
    return len(steps) ** 4


def paths(k):
    """Check the local end signatures on an odd path for both input values."""
    for value in range(2):
        ends = set()
        for taken in product(range(2), repeat=2 * k + 1):
            if taken[0] > value:
                continue
            if all(x + y == 1 for x, y in zip(taken, taken[1:])):
                ends.add((taken[0], taken[-1]))
        assert ends == ({(0, 0), (1, 1)} if value else {(0, 0)})
    # With the first edge absent, all internal vertices attach at the right.
    assert len(range(1, 2 * k + 1)) % 2 == 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("two-by-two permutation tables:", permutations_on_three())
    for d in range(4, 9):
        selectors_and_paths(d)
    print("selector lines, old masks and monomial counts passed for d = 4..8")
    print("four-step port layouts:", check_ports())
    for k in range(8):
        paths(k)
    print("odd path signatures passed for lengths 1..15")
